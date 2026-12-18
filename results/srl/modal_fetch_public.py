"""Stage 1, step 3 of fast-genetics/skills issue 113: put the public data on a Modal volume.

For every row of data_sources.tsv it reads the column `fetch`:
  yes     the whole file at `url` is downloaded
  region  only the SRL region (chromosome 16, 1 Mb each side of the variant, GRCh38) is read from
          the tabix-indexed file at `url`; the whole files are tens of gigabytes and only this
          region is used
Files go into the Modal volume `fg-srl-public`, under <id>/<file name>, and checksums.tsv
(sha256, bytes, date) is written at the top of the volume. A file that is already there with the same size is skipped, so
the job can be run again after a failure.

Run:      modal run results/srl/modal_fetch_public.py
Look:     modal volume ls fg-srl-public
Table:    modal volume get fg-srl-public checksums.tsv results/srl/checksums.tsv

Needs MODAL_TOKEN_ID and MODAL_TOKEN_SECRET in the environment. All data are public.
"""
import csv, os
import modal

HERE = os.path.dirname(os.path.abspath(__file__))
VOLUME = "fg-srl-public"

app = modal.App("fg-srl-fetch-public")
vol = modal.Volume.from_name(VOLUME, create_if_missing=True)
image = modal.Image.debian_slim().apt_install("curl", "ca-certificates").pip_install("pysam")
CHROM, START, END = "16", 3_206_754, 5_206_754  # rs58255304 at 4,206,754, 1 Mb each side


def sources():
    with open(os.path.join(HERE, "data_sources.tsv")) as f:
        return [r for r in csv.DictReader(f, delimiter="\t") if r["fetch"] in ("yes", "region") and r["url"].startswith("http")]


def record(row, path):
    import hashlib, datetime
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 24), b""):
            h.update(block)
    return {"id": row["id"], "file": path[len("/data/"):], "bytes": os.path.getsize(path), "sha256": h.hexdigest(),
            "url": row["url"], "fetched": datetime.date.today().isoformat()}


@app.function(image=image, volumes={"/data": vol}, timeout=6 * 3600, max_containers=4, retries=2)
def fetch(row: dict) -> dict:
    import subprocess, gzip, time
    name = row["url"].rstrip("/").split("/")[-1].split("?")[0]
    folder = f"/data/{row['id']}"
    os.makedirs(folder, exist_ok=True)
    if row["fetch"] == "region":
        import pysam
        path = f"{folder}/{name.replace('.tsv.gz', '')}.chr{CHROM}_{START}_{END}.tsv.gz"
        for attempt in range(8):
            try:
                t = pysam.TabixFile(row["url"])
                header, rows = list(t.header), list(t.fetch(CHROM, START, END))
                t.close()
                break
            except Exception:
                if attempt == 7:
                    raise
                time.sleep(10 * (attempt + 1))
        if not header:  # eQTL Catalogue files keep the column names in an unmarked first line
            out = subprocess.run(f"curl -fsSL --retry 8 --retry-all-errors -r 0-65535 '{row['url']}' | gzip -dc 2>/dev/null | head -1",
                                 shell=True, capture_output=True, text=True).stdout.rstrip("\n")
            header = [out] if out else []
        with gzip.open(path, "wt") as f:
            f.write("\n".join(header + rows) + "\n")
    else:
        path = f"{folder}/{name}"
        # -C - resumes a partial file; the servers drop long transfers now and then
        subprocess.run(["curl", "-fsSL", "--retry", "8", "--retry-all-errors", "--retry-delay", "10",
                        "-C", "-", "-o", path, row["url"]], check=True)
    vol.commit()
    return record(row, path)


@app.function(image=image, volumes={"/data": vol})
def write_checksums(rows: list) -> None:
    old = {}
    if os.path.exists("/data/checksums.tsv"):
        with open("/data/checksums.tsv") as f:
            old = {r["file"]: r for r in csv.DictReader(f, delimiter="\t")}
    old.update({r["file"]: r for r in rows})
    with open("/data/checksums.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, ["id", "file", "bytes", "sha256", "url", "fetched"], delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(old[k] for k in sorted(old))
    vol.commit()


@app.local_entrypoint()
def main():
    rows = sources()
    print(len(rows), "files to fetch")
    done = [r for r in fetch.map(rows, return_exceptions=True)]
    ok = [r for r in done if isinstance(r, dict)]
    for r in done:
        if not isinstance(r, dict):
            print("FAILED:", r)
    write_checksums.remote(ok)
    print(len(ok), "of", len(rows), "fetched")

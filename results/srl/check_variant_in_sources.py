#!/usr/bin/env python3
"""Stage 1, step 3 of fast-genetics/skills issue 113: is the SRL frameshift in each open file?

For every harmonised GWAS Catalog file in data_sources.tsv (rows with fetch = yes whose url ends
in .h.tsv.gz) it reads the rows at the frameshift rs58255304 (chr16:4206754, GRCh38) and at its
closest neighbour rs9924822 (chr16:4207285) through the tabix index, without downloading the file,
and writes variant_in_sources.tsv. Effects are given per copy of the broken allele: the reference
allele TC for the frameshift, and T for rs9924822 (the allele that travels with it).

Needs pysam. Run: python3 results/srl/check_variant_in_sources.py
"""
import csv, os, subprocess, sys, time
import pysam

HERE = os.path.dirname(os.path.abspath(__file__))
SITES = {"rs58255304": (4206754, "TC"), "rs9924822": (4207285, "T")}  # position, broken or linked allele


def region(url, start, end, tries=8):
    for i in range(tries):
        try:
            t = pysam.TabixFile(url)
            header, rows = list(t.header), list(t.fetch("16", start - 1, end))
            t.close()
            return header, rows
        except Exception as e:  # the server drops connections now and then
            err = e
            time.sleep(10 * (i + 1))
    raise err


def first_line(url):
    cmd = f"curl -fsSL --retry 8 --retry-all-errors -r 0-65535 '{url}' | gzip -dc 2>/dev/null | head -1"
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.rstrip("\n")


out = []
with open(os.path.join(HERE, "data_sources.tsv")) as f:
    sources = [r for r in csv.DictReader(f, delimiter="\t") if r["fetch"] == "yes" and r["url"].endswith(".h.tsv.gz")]
for s in sources:
    header, rows = region(s["url"], 4206754, 4207285)
    cols = (header[-1] if header else first_line(s["url"])).lstrip("#").split("\t")
    ix = {c: i for i, c in enumerate(cols)}
    recs = [r.split("\t") for r in rows]
    for rsid, (pos, broken) in SITES.items():
        hit = [r for r in recs if r[ix["base_pair_location"]] == str(pos)
               and broken in (r[ix["effect_allele"]], r[ix["other_allele"]])]
        if not hit:
            out.append([s["id"], s["what"], rsid, "no", "", "", "", ""])
            continue
        r = hit[0]
        beta, se = float(r[ix["beta"]]), float(r[ix["standard_error"]])
        if r[ix["effect_allele"]] != broken:
            beta = -beta
        freq = r[ix["effect_allele_frequency"]] if "effect_allele_frequency" in ix else ""
        if freq and r[ix["effect_allele"]] != broken:
            freq = f"{1 - float(freq):.4f}"
        out.append([s["id"], s["what"], rsid, "yes", f"{beta:.6g}", f"{se:.6g}", r[ix["p_value"]], freq and f"{float(freq):.4f}"])
    print(s["id"], "done", file=sys.stderr)
    time.sleep(2)

with open(os.path.join(HERE, "variant_in_sources.tsv"), "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["source_id", "trait", "variant", "present", "beta_per_broken_copy", "se", "p_value", "broken_allele_frequency"])
    w.writerows(out)

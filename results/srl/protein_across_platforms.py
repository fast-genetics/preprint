#!/usr/bin/env python3
"""Stage 1 of fast-genetics/skills issue 113: does the SRL frameshift change the protein, and do
different ways of measuring the protein agree?

Reads three variants from every open sarcalumenin protein study in data_sources.tsv and writes
protein_across_platforms.tsv, one row per study and variant:

  rs58255304  the frameshift; effect per copy of the broken allele (reference, TC)
  rs9924822   its closest neighbour (r2 >= 0.99); effect per copy of T, the allele that travels
              with the broken allele
  rs11640587  the lead protein variant reported by deCODE; effect per copy of C

Betas are in each study's own units (standard deviations of the normalised protein level).
Needs pysam and curl. Run: python3 results/srl/protein_across_platforms.py
"""
import csv, os, subprocess, sys, time
import pysam

HERE = os.path.dirname(os.path.abspath(__file__))
# variant: (GRCh38 position, GRCh37 position, allele the effect is given for)
SITES = {"rs58255304": (4206754, 4256755, "TC"), "rs9924822": (4207285, 4257286, "T"), "rs11640587": (4214222, 4264223, "C")}
# study id: (technology, sample, how to read it)
STUDIES = {
    "GCST90570758": ("mass spectrometry, long-form peptides", "plasma", "stream37"),
    "FinnGen_SomaScan_10940_25": ("SomaScan aptamer 10940-25", "plasma", "finngen"),
    "GCST90617127": ("SomaScan aptamer 10940-25", "plasma", "harmonised"),
    "GCST90608737": ("SomaScan aptamer 10940-25", "plasma", "harmonised"),
    "GCST90421274": ("SomaScan aptamer 10940-25", "cerebrospinal fluid", "harmonised"),
}


def region(url, start, end, tries=8):
    for i in range(tries):
        try:
            t = pysam.TabixFile(url)
            header, rows = list(t.header), list(t.fetch("16", start - 1, end))
            t.close()
            return header, [r.split("\t") for r in rows]
        except Exception as e:  # the servers drop connections now and then
            err = e
            time.sleep(10 * (i + 1))
    raise err


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout


def rows_for(url, how):
    """Yield (position_grch38_or_37, effect_allele, other_allele, beta, se, p, n) near SRL."""
    if how == "harmonised":
        header, recs = region(url, 4206754, 4214222)
        cols = (header[-1] if header else sh(f"curl -fsSL --retry 8 --retry-all-errors -r 0-65535 '{url}' | gzip -dc 2>/dev/null | head -1").strip()).lstrip("#").split("\t")
        ix = {c: i for i, c in enumerate(cols)}
        for r in recs:
            p = r[ix["p_value"]] if "p_value" in ix else f"{10 ** -float(r[ix['neg_log_10_p_value']]):.3g}"
            yield int(r[ix["base_pair_location"]]), r[ix["effect_allele"]], r[ix["other_allele"]], float(r[ix["beta"]]), float(r[ix["standard_error"]]), p, r[ix["n"]] if "n" in ix else ""
    elif how == "finngen":  # CHR POS ID REF ALT ALT_FREQ BETA SE T_STAT P N; effect allele is ALT
        _, recs = region(url, 4206754, 4214222)
        for r in recs:
            yield int(r[1]), r[4], r[3], float(r[6]), float(r[7]), r[9], r[10]
    elif how == "stream37":  # whole file, GRCh37, no index: keep chromosome 16 near SRL
        import tempfile
        with tempfile.TemporaryDirectory() as d:  # to a file first: a retry in the middle of a pipe corrupts the stream
            sh(f"curl -fsSL --retry 8 --retry-all-errors -C - -o {d}/f.gz '{url}'")
            out = sh(f"gzip -dc {d}/f.gz | awk -F'\\t' '$1==16 && $2>=4256000 && $2<=4265000'")
        for line in out.splitlines():
            r = line.split("\t")  # chromosome position effect other beta se eaf p variant_id n ...
            yield int(r[1]), r[2], r[3], float(r[4]), float(r[5]), r[7], r[9]


with open(os.path.join(HERE, "data_sources.tsv")) as f:
    src = {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}
out = []
for sid, (tech, sample, how) in STUDIES.items():
    s = src[sid]
    recs = list(rows_for(s["url"], how))
    for rsid, (p38, p37, allele) in SITES.items():
        pos = p37 if how == "stream37" else p38
        hit = [r for r in recs if r[0] == pos and allele in (r[1], r[2])]
        if not hit:
            out.append([sid, s["source"], tech, sample, s["n"], rsid, allele, "not in file", "", ""])
            continue
        _, ea, _, beta, se, p, n = hit[0]
        if ea != allele:
            beta = -beta
        out.append([sid, s["source"], tech, sample, n or s["n"], rsid, allele, f"{beta:.4g}", f"{se:.4g}", p])
    print(sid, "done", file=sys.stderr)

with open(os.path.join(HERE, "protein_across_platforms.tsv"), "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["source_id", "study", "technology", "sample", "n", "variant", "effect_given_for_allele", "beta", "se", "p_value"])
    w.writerows(out)

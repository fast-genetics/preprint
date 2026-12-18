#!/usr/bin/env python3
"""Stage 1, steps 1 and 2 of fast-genetics/skills issue 113: the SRL frameshift and its neighbours.

Makes three tables next to this file, from public services only:

  variant.tsv                 the variant, its alleles and how effects are reported
  frequency_by_ancestry.tsv   gnomAD v4.1 allele and genotype frequencies
  neighbours.tsv              variants linked to it (r2 >= 0.6 within 500 kb) in four 1000 Genomes
                              groups, with what each one does

Sources: gnomAD API (dataset gnomad_r4), Ensembl REST (GRCh38; LD from 1000 Genomes phase 3).
Run: python3 results/srl/make_variant_tables.py
"""
import csv, json, os, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RSID = "rs58255304"
GNOMAD_ID = "16-4206754-TC-T"
ENSEMBL = "https://rest.ensembl.org"
GROUPS = ["EUR", "AFR", "EAS", "SAS"]
R2_MIN, WINDOW_KB = 0.6, 500


def call(url, body=None, tries=6):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json", "Accept": "application/json"})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except Exception as e:  # public services drop connections now and then
            err = e
            time.sleep(5 * (i + 1))
    raise err


def write(name, header, rows):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows), "rows", file=sys.stderr)


def variant_table():
    v = call(f"{ENSEMBL}/variation/human/{RSID}")
    m = v["mappings"][0]
    write("variant.tsv", ["field", "value"], [
        ["rsid", RSID],
        ["build", m["assembly_name"]],
        ["chromosome", m["seq_region_name"]],
        ["position_vcf", GNOMAD_ID.split("-")[1]],
        ["ref_vcf", GNOMAD_ID.split("-")[2]],
        ["alt_vcf", GNOMAD_ID.split("-")[3]],
        ["ensembl_location", m["location"]],
        ["ensembl_alleles_forward_strand", m["allele_string"]],
        ["gene", "SRL (ENSG00000185739), minus strand"],
        ["broken_allele", "reference (TC): the extra base that shifts the frame of the long form"],
        ["intact_allele", "alternate (T): the one-base deletion that restores the frame"],
        ["effects_reported_per_copy_of", "the broken (reference) allele; flip the sign of a beta given for the alternate allele"],
    ])


def frequency_table():
    q = """{ variant(variantId:"%s", dataset: gnomad_r4){
      genome{ populations{ id ac an homozygote_count } }
      exome{ populations{ id ac an homozygote_count } } } }""" % GNOMAD_ID
    v = call("https://gnomad.broadinstitute.org/api", {"query": q})["data"]["variant"]
    rows = []
    for kind in ("genome", "exome"):
        pops = [p for p in v[kind]["populations"] if ":" not in p["id"] and "_" not in p["id"] and p["id"] not in ("XX", "XY") and p["an"] > 0]
        total = {"id": "all", "ac": sum(p["ac"] for p in pops), "an": sum(p["an"] for p in pops),
                 "homozygote_count": sum(p["homozygote_count"] for p in pops)}
        for p in [total] + sorted(pops, key=lambda p: -p["an"]):
            n = p["an"] // 2
            hom_intact = p["homozygote_count"]
            het = p["ac"] - 2 * hom_intact
            hom_broken = n - het - hom_intact
            rows.append([kind, p["id"], n, f"{1 - p['ac'] / p['an']:.4f}", hom_broken, het, hom_intact, f"{100 * hom_broken / n:.1f}"])
    write("frequency_by_ancestry.tsv",
          ["gnomad_v4_set", "group", "people", "broken_allele_frequency", "two_broken_copies", "one_broken_copy", "no_broken_copy", "percent_two_broken_copies"], rows)


def neighbours_table():
    r2 = {}
    for g in GROUPS:
        for x in call(f"{ENSEMBL}/ld/human/{RSID}/1000GENOMES:phase_3:{g}?r2={R2_MIN}&window_size={WINDOW_KB}"):
            r2.setdefault(x["variation2"], {})[g] = float(x["r2"])
    ids = sorted(r2)
    info = call(f"{ENSEMBL}/variation/homo_sapiens", {"ids": ids})
    rows = []
    for i in ids:
        v = info.get(i, {})
        m = next((m for m in v.get("mappings", []) if m["seq_region_name"] == "16"), {})
        rows.append([i, m.get("start", ""), m.get("allele_string", ""), v.get("var_class", ""), v.get("most_severe_consequence", "")]
                    + [f"{r2[i][g]:.3f}" if g in r2[i] else "" for g in GROUPS])
    rows.sort(key=lambda r: -max(float(x) for x in r[5:] if x))
    write("neighbours.tsv", ["rsid", "position_grch38", "alleles", "class", "most_severe_consequence"] + [f"r2_{g}" for g in GROUPS], rows)


if __name__ == "__main__":
    variant_table()
    frequency_table()
    neighbours_table()

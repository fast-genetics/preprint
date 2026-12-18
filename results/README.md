# Results

Small tables (TSV) that the paper and the figures read. There are none yet: they come from the
systematic benchmarks, [issue 99](https://github.com/fast-genetics/skills/issues/99), after the
versions of the tools are frozen
([issue 104](https://github.com/fast-genetics/skills/issues/104)).

Tables are made by a script, never by hand. For each one, add a line here:

| Table | What it holds | Tool and version | Original and version | Made by (script and commit) | Date |
|---|---|---|---|---|---|
| [srl/variant.tsv](srl/variant.tsv), [srl/frequency_by_ancestry.tsv](srl/frequency_by_ancestry.tsv), [srl/neighbours.tsv](srl/neighbours.tsv) | The `SRL` frameshift rs58255304 ([issue 113](https://github.com/fast-genetics/skills/issues/113)): its alleles, its frequency in gnomAD v4.1, and the variants linked to it in 1000 Genomes | none (public services: gnomAD, Ensembl) | none | `srl/make_variant_tables.py` | 2026-12-18 |
| [srl/variant_in_sources.tsv](srl/variant_in_sources.tsv) | Is the `SRL` frameshift, or its closest neighbour rs9924822, in each open harmonised file, and with what effect per broken copy | none (read from the GWAS Catalog files through their index) | none | `srl/check_variant_in_sources.py` | 2026-12-18 |
| [srl/protein_across_platforms.tsv](srl/protein_across_platforms.tsv) | The effect of the `SRL` frameshift, its closest neighbour and the deCODE lead variant on sarcalumenin, in every open protein study: mass spectrometry and SomaScan, plasma and cerebrospinal fluid | none (read from the public files) | none | `srl/protein_across_platforms.py` | 2026-12-18 |

Raw output stays outside this repository.

`srl/data_sources.tsv` is not a result: it lists the public files the `SRL` analysis reads, and
`srl/modal_fetch_public.py` copies them to a Modal volume and writes their checksums.

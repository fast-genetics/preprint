# Gourlé et al.: Bascet and Zorn, the showcase software of the Henriksson translation paper

## 1. Header

**Reference.** Gourlé H, Yakovenko I, Verma J, Dicken J, Albrecht F, Stenlund A, Sharaf C,
Dwibedi C, Mažutis L, Normark J, Sheng N, Strömberg N, Löfstedt T, Carroll LM, Henriksson J.
*Scalable single-cell metagenomic analysis with Bascet and Zorn.* bioRxiv,
doi:10.1101/2025.06.20.660799, version 2, posted 28 September 2026.
Link: https://doi.org/10.1101/2025.06.20.660799

* **Licence.** CC-BY 4.0 (header of every page).
* **Peer review.** None; the bioRxiv header says it was not certified by peer review.
* **Corresponding authors.** Laura M. Carroll and Johan Henriksson; the first four authors
  contributed equally (p. 1). Henriksson is the
  sole author of the translation paper (see `henriksson-2026-rust-translation.md`).
* **Material.** Main PDF of 46 pages (main text, online methods, supplemental figures
  S1–S6); a Supplemental Note of 25 pages; Supplemental Table S1 (35 genomes, 37 lines) and
  Table S2 (pairwise identity values, 1,227 lines) as tab-separated files.
* **Page numbers.** "p." below is the PDF page of the main file; the printed page number is
  one lower. "SN p." is a page of the Supplemental Note (printed and PDF pages agree).
* **Read by:** Claude Opus 5.5 (claude-opus-5-5), 2026-12-16. Read in full: all 46 pages of
  the main PDF and all 25 pages of the Supplemental Note, as text and as page images (Fig. 1h
  and SN Figs 5–6 zoomed); Table S1 in full. Table S2 read in part: its header, about 25 of its
  1,225 data rows, and summary values computed over all rows. Not read: the repositories. Not
  checked by a person.

## 2. What it is, and whether it matters to us

Bascet is a Rust command-line program and Zorn an R package that drives it, for single-cell
metagenomics: sequencing the genomes of up to a million single bacterial cells in one run,
without a reference genome (abstract, p. 2; pp. 4–5). The paper also develops a wet-lab
method (bacteria in semi-permeable capsules, with a different amplification step called PTA),
tests it on a ten-species mock community, and applies it to human saliva, assembling genomes
from more than 15,000 cells and finding an uncultured *Tannerella* lineage (pp. 9–16).

**Irrelevant to us:** almost all of it. The wet-lab work (Fig. 2, pp. 9–11, pp. 35–37, SN
pp. 18–21), the k-mer and count-sketch methods (Fig. 3, pp. 11–13, pp. 33–34), the saliva
biology and phylogeny (Fig. 4, pp. 13–16, pp. 38–40, Supp Figs S1–S4, Tables S1–S2), the file
formats (pp. 24–29, Supp Figs S5–S6), the small-files essay (SN pp. 1–7), power calculation
tools (SN p. 17) and costs (SN pp. 22–23) have no bearing on statistical genetics or on our
claim.

**Relevant to us:** only (a) what it says about the translated tools it runs on, and (b)
whether it supports the claims the translation paper makes about Bascet.

## 3. How it connects to the translation paper

* **Why translation.** Early Bascet shipped its outside tools through Conda inside Singularity
  or Docker containers. This failed: Conda could not resolve all versions once there were
  many tools; container start-up reached nearly 5 seconds, too slow to call per file;
  different platforms needed different containers (including Podman); absolute paths were
  hard on Windows (p. 30). "To overcome the integration issues, we instead translated the
  upstream software to Rust, as described in separate work" (p. 30, citing ref. 55, the
  translation paper). The same story is told in the translation paper (its p. 11).
* **Which translated tools are used.** De novo assembly with SKESA (translated); SPAdes is
  wrapped, not translated (p. 31). Alignment with BWA-MEM2 (translated) and STAR (translated)
  (p. 31). Taxonomy with Kraken2 (translated) (p. 31). Variant calling with CellSNP-lite
  (p. 31; whether translated is not said here). Reads are passed to translated functions
  directly, without files (p. 31).
* **Versions.** The Supplemental Note lists the translations used for the results: BWA-MEM2
  as crate bwa-mem2-pure-rs 0.2; GECCO as crate gecco 0.5.4; FastQC as fastqc-compliant-rs
  0.4.2; Kraken2 as kraken2-pure-rs 0.2.0; Minimap2 as minimap2-pure-rs 0.5; SKESA as skesa-rs
  0.2; STAR from its GitHub repository, no version; other versions in Bascet's Cargo.toml at
  commit c378038, Bascet v0.0.2 (SN p. 21). Our reading: this is more version information
  than the translation paper itself gives.
* **A deliberate change of behaviour.** The original Kraken2 writes a large per-read
  classification file; "it has been made optional in our translation" (p. 32). The translated
  tool therefore does not write by default what the original writes.
* **The paper's own results rest on the translations.** The mock-community reference
  alignment uses BWA-MEM2 (translated) (p. 34); the saliva analysis uses "the Bascet Rust
  translation of BWA-MEM2", Kraken2 (translated) and SKESA (translated) (p. 38); the 15,075
  genomes were assembled with translated SKESA (p. 31, p. 38).
* **Mixed comparisons.** For the bulk saliva sample the authors used the *original* Kraken2
  2.1.2 and the original BWA-MEM2 2.2.1, but the translated versions for the single-cell data
  (p. 38). The bulk against single-cell comparisons (Fig. 4c,d; Supp Fig S2) therefore mix
  original and translated tools. No check that the two give the same answers is reported.
* **No equality check anywhere.** Neither the main text nor the Supplemental Note compares a
  translated tool's output with the original's. No AI-use statement appears in the paper
  (searched after full reading: no mention of Claude, Codex or language models except two
  unrelated or citing references).

## 4. Which of the translation paper's claims about Bascet can be checked here

The translation paper's abstract claims for Bascet: size about 80x smaller, build time about
10x shorter, key steps more than 3x faster, and the only single-cell pipeline that runs on
native Windows without a container (translation paper p. 1; details on its pp. 11–12).

| Claim | In the Bascet paper? | Verdict |
|---|---|---|
| Size ~80x smaller (a 200 MB binary against the original container) | No container or binary size anywhere in main text or Supplemental Note | Cannot be checked |
| Build time ~10x shorter (20 min to 1–2 min) | No build or compile time anywhere | Cannot be checked |
| Key steps >3x faster (SKESA and GECCO after integration, "benchmarks part of manuscript in preparation") | No comparison of translated against original SKESA or GECCO; GECCO is not used in the main text at all, only listed in the versions (SN p. 21) | Cannot be checked; the cited manuscript (this one, v2) does not contain it |
| Native Windows without container | Windows appears only as a source of path problems (p. 30) | Cannot be checked |
| Conda and containers failed for Bascet | Yes, in detail (p. 30) | Consistent |

Our reading: the three numbers in the translation paper's abstract rest on neither paper.

**What the Bascet benchmarks do measure** (none compares translated with original):

* Against CleanBar (a barcode tool written in C): Bascet 9.2x faster in wall time, about
  130 s against 1,190 s, on one PacBio dataset (SRR31758484), Bascet with 40 threads against
  single-threaded CleanBar, Intel Xeon Gold 6138 with 192 GB RAM (SN p. 10, SN Fig. 7; main
  text p. 5 says ">9x").
* Kraken2 per cell against Bascet's single batch: estimated, not run in full; with the
  *original* Kraken2 2.1.2, 10 threads, standard-8 index of 7.5 GB; per-cell runs 887x slower,
  about 3.05 h against near zero for 10,000 cells (SN pp. 5–6, SN Fig. 3; main text p. 5 says
  "800x"). BWA-MEM2 start-up estimated at 11.1 s against 0.61 s per cell, so 94.7% of time
  would go to start-up when run per cell (SN p. 6, SN Fig. 4: about 32.5 h against 1.7 h).
* Against Cell Ranger on single-cell RNA data: 353 million human reads, Cell Ranger 10.0,
  both 40 threads and 50 GB; "8x faster than CellRanger (wall time)" (SN p. 8). In SN Fig. 5
  (zoomed) Bascet takes about 0.29 h wall and 1.19 h CPU, Cell Ranger about 2.37 h for both
  bars. Our reading: the CPU-time ratio is only about 2x; and Cell Ranger's CPU bar equal to
  its wall bar with 40 threads suggests its CPU time was not measured separately.
* Whole pipeline on 782,425,486 reads of the mock community, HPC2N nodes with AMD EPYC
  7313, 20 cores: about 1 h 12 min wall if 20 nodes run the 20 shards in parallel, about
  29 CPU hours in total, of which translated SKESA takes about 25.5 h; about 4 CPU hours up to
  the UMAP plots (SN p. 9, SN Fig. 6).
* New sorting format (BBGZ): peak memory down more than 64-fold (4 GiB against about
  256 GiB) and run time more than 10-fold (p. 28). The text points to "benchmarks in
  Supplemental Note" (p. 28), but the Supplemental Note has none on this; Supp Figs S5–S6
  are diagrams only.

## 5. How the paper is built

* **Sections and words** (`wc -w` on extracted text, about ±3%): title, authors and
  affiliations 284; abstract 196; introduction 489; results 3,823 (with the four figure
  captions); discussion 634; code availability 67; acknowledgements and
  funding 270; author contributions 79; competing interests 57; references 2,140 (87
  references); online methods 7,811; captions of Supp Figs S1–S6 825. Supplemental Note
  about 8,098 words. The online methods are twice the length of the results.
* **Abstract.** Says nothing about Rust translation, size, build time or Windows (p. 2).
* **Availability.** Bascet and Zorn under the MIT licence on GitHub
  (henriksson-lab/bascet, henriksson-lab/zorn); study code henriksson-lab/scwgs2026; data in
  BioStudies S-BSST3416 and S-BSST3417; simulated data on Zenodo 10.5281/zenodo.15813069
  (p. 17).
* **Authors' parts.** Software by H.G., J.D., A.S., L.M.C. and J.H. with input from T.L.;
  conceived by L.M.C. and J.H. (p. 18). No competing interests (p. 18). No AI-use statement.
* **Funding.** Includes the same Swedish Research Council grants (2024-03952, 2024-06085),
  SSF ITM24-0035 and Cancerfonden 23 3102 Pj as the translation paper (pp. 17–18).

## 6. Figures

* **Fig. 1 (p. 6).** Overview: (a) coverage per cell against cell number and genome size;
  (b, c) sorting by reference against sorting by cell; (d) workflow of Bascet/Zorn into Seurat
  and Signac; (e–g) shards, file formats, map over cells; (h) three small grey bar charts of
  the benchmarks above; (i) four feature workflows. Lesson for our Figure 1: an overview
  drawing can carry one small panel of headline numbers, as (h) does, if the numbers are
  defined.
* **Fig. 2 (p. 9).** Wet-lab method, MDA against PTA, coverage and purity. Not relevant.
* **Fig. 3 (p. 11).** UMAPs of four feature methods on simulated and mock data; count-sketch
  diagrams. Not relevant.
* **Fig. 4 (p. 15).** Saliva: assembly sizes, human-read fractions (bulk 87% against single
  cell 57%), phyla, the *Tannerella* lineage, phylogeny and identity heat map. Not relevant.
* **Supp Figs S1–S6 (pp. 41–46).** Pile-ups, bulk against single-cell counts, identity heat
  map, phylogeny, BBGZ workflow and block layout. Not relevant.
* **SN Figs 1–14, SN Tables 1–3.** Small-files diagrams; benchmark bars (SN Figs 3–7);
  Mash comparison; clustering grid search; gut data; doublets; normalisation; lysis tests.
  Only SN Figs 3–7 touch benchmarking. Lesson: SN Fig. 5 shows CPU and wall time side by
  side with a breakdown by step, which is good practice, and it shows why CPU time matters:
  the wall-time headline (8x) is about four times the CPU-time ratio (about 2x).
* **Tables S1 and S2 (TSV files).** S1: 35 *Tannerella* genomes (31 assembled from
  metagenomes, 4 single-cell), with origin, CheckM completeness and contamination, GTDB-Tk
  classification and QUAST assembly statistics; the new single-cell genome from Sweden, 2024,
  is 25.94% complete. S2: all 35 × 35 ordered pairs, 1,225 rows, with skani identity
  (off-diagonal 94.84–99.94) and aligned fractions. Microbiology only.

## 7. Limits and inconsistencies seen

* None of the translated tools is shown to give the original's output, although the
  biological results depend on them (p. 31, p. 34, p. 38).
* Speed-ups reported are for Bascet's design (batching, threads, no per-cell start-up)
  against other tools, not for translation; one of them uses the original Kraken2 (SN p. 5).
* Main text against supplement: "800x" (p. 5) against 887x (SN p. 5); ">9x" against 9.2x.
* SKESA settings differ: `--min_count 2 --fraction 0.1` for the saliva assemblies on p. 31,
  `--min_count 1 --fraction 0.01` on p. 38. "SKESA v2.5.1" (p. 31) against skesa-rs 0.2
  (SN p. 21): our reading is that 2.5.1 may be the version that was translated, but the paper
  does not say.
* BBGZ benchmarks announced for the Supplemental Note are missing (p. 28).
* Single runs, no repeats or spread, for every benchmark.

## 8. What it means for us

* **Main claim.** It neither supports nor pre-empts "AI-written ports of trusted tools can be
  shown to give the original's results". It is an example of the opposite practice: research
  results produced with AI-translated tools whose equality with the originals is not shown.
  Our reading: that is a fair point to make, gently, in the introduction or discussion of our
  preprint: translated tools are already used for published results, so showing equality
  matters.
* **Citing.** Cite it only for the fact that the translation paper's showcase uses
  translated BWA-MEM2, Kraken2, SKESA and STAR for its results (p. 31, p. 38; SN p. 21). Do
  not cite it as support for the translation paper's size, build-time or speed claims.
* **Benchmarks (#99, #100).** Its Cell Ranger comparison illustrates our rule that CPU time,
  not wall time, is the headline (port-tool skill, "Benchmark"): with 40 threads the
  wall-time gain looks four times larger than the CPU-time gain.
* **Freeze (#104).** Its list of crate versions and a commit for the results (SN p. 21) is
  a simple model for our list of tool versions in the supplement.
* **Our eleven tools.** No overlap: no statistical-genetics method, and none of PLINK,
  htslib, BLAS or LAPACK, GSL or R runtime code is translated or discussed here (Bascet's
  TIRP format is indexed with tabix, p. 26; the paper does not say which tabix
  implementation it uses).
* **Open questions.** Whether the "manuscript in preparation" with the SKESA and GECCO
  benchmarks is a different paper; what the per-read output change in Kraken2 means for
  anyone using kraken2-pure-rs outside Bascet; whether CellSNP-lite in Bascet is the
  translated cellsnp-lite-rs.

# fastVEP (Huang 2026): a Rust port of Ensembl VEP, its small agreement check, and what changed after

## 1. Header

- **Reference.** Huang K-L. *fastVEP: A High-Performance Variant Effect Predictor Implemented in
  Rust.* bioRxiv 2026.04.14.718452, version 2.
  [doi:10.64898/2026.04.14.718452](https://doi.org/10.64898/2026.04.14.718452). Single author,
  Department of Genetics and Genomic Sciences and Department of Artificial Intelligence and Human
  Health, Icahn School of Medicine at Mount Sinai, New York (p. 1).
- **Version and date.** The PDF read is v2 (23 pages). It prints no posting date and no bioRxiv
  banner. The note on vep-rs in this folder gives v2 as posted 9 August 2026 (that date is not
  checked here). The DOI carries 14 April 2026, the date of v1. v1 had another title, *fastVEP: A
  Fast, Comprehensive Variant Effect Predictor Written in Rust*; the repository still cites v1
  under that title and with the v1 link (repo, README "Citation"). v1 itself was not read.
- **Supplement.** One Word file holding one table (Table S1, the 49 consequence terms with their
  impact classes). The main text never points to it.
- **Licence.** Code: Apache 2.0 (p. 1, p. 22; repo, LICENSE.md, whose copyright line is left as
  the template placeholder). Licence of the preprint text: not printed on the PDF.
- **Peer review.** None. It is a bioRxiv preprint, and nothing in the PDF or the repository says
  it is under review.
- **Software.** [github.com/Huang-lab/fastVEP](https://github.com/Huang-lab/fastVEP); hosted at
  fastVEP.org. The repository snapshot read here holds releases up to 0.6.2 (19 November 2026)
  and a later draft of the paper (manuscript/manuscript.md) that describes 0.5.0/0.6.0. In what
  follows, "PDF" means the v2 preprint and "draft" means that later manuscript file.
- **Read by:** Claude Opus 5.5, 2026-12-16. **Read in full:** all 23 pages of the v2 PDF (every
  page image and every page's text; pages 3, 11 and 13 also enlarged); the supplement, as text
  converted from Word; from the repository, README.md, CHANGELOG.md, DEPLOYMENT.md, LICENSE.md,
  the agent instruction file CLAUDE.md (described, not followed), manuscript/manuscript.md,
  docs/VEP_DIVERGENCE.md, docs/VEP_MIGRATION.md, benchmarks/README.md, the three README files
  under benchmarks/results/, both files under docs/superpowers/, scripts/README.md,
  manuscript/data/vep116_provenance.md, and the scripts validation/compare_vep.py,
  validation/measure_vep116.py and validation/run_validation.sh. The five PNG figures in
  manuscript/figures/ were looked at. Then the note on vep-rs in this folder was read in full, for
  the comparison in Section 5.5. **Read in part:** the other 30 or so scripts in validation/
  (header and what each compares). **Not read:** v1 of the preprint; the source code;
  manuscript/figures/generate_figures.py; the test variant files in validation/; the git history
  and the GitHub issues (the snapshot is an archive without history); the vep-rs paper itself
  (only the earlier reader's note on it). The parts of the repository on ACMG classification
  (manuscript/acmg, analysis/acmg_benchmark, docs/ACMG*) and the companion medRxiv preprint on
  ACMG were left out on purpose: another reader covers them. Nothing was run or built.
  **Not checked by a person.**

## 2. In short

fastVEP re-implements Ensembl VEP, the standard Perl program that says what each genetic variant
does to each gene transcript (its "consequence", named by a Sequence Ontology (SO) term, plus HGVS
names such as c.123A>G and p.Lys41Arg), in Rust. The v2 preprint claims it annotates a whole human
genome's 4.05 million variants in 86 s, 22-24x faster than VEP 115.1 on one thread, and that
"all 23 compared annotation fields matched on 2,340 shared transcript-allele pairs" (p. 1). That
agreement rests on VEP's own example file of 173 variants, all single-base changes on chromosomes
21 and 22 (the PDF says chromosome 22 only), compared by a script that skips any row only one tool
writes and that counts fields both tools leave empty as matches (Section 5). Five months after v1,
a second Rust port, vep-rs, whose paper declares AI use, measured fastVEP's release 0.3.0 at a strict F1 of
0.762-0.970 against VEP on six real sets of small variants and 0.13-0.15 on structural variants,
much of the gap from transcripts that release did not load (vep-rs p. 4, via our vep-rs note).
fastVEP's own repository tells the same story from the inside: release 0.4.0 (24 September 2026)
calls itself a correctness release of wrong answers that looked right, and a 29,000-word
divergence record now lists 41 defects fixed since earlier measurements. The author then rebuilt
the comparison on far larger and harder inputs against VEP 116.3 (5.0 M cells of a whole-genome
sample, 84.7 M of ClinVar, generated "worlds built to be hard"), took over vep-rs's metric for
structural variants, and withdrew every number measured against 115.1. The 173-variant set still
shows zero differences, which is the lesson: it could not have caught these errors. The PDF and its later draft declare no AI use.
The repository holds an instruction file for Claude Code and plans written "for agentic workers",
and the draft of a companion manuscript there (on ACMG classification) does state that its scripts,
figures and text were produced with the assistance of Claude. For us, fastVEP is the clearest example of
why a port's agreement claim needs its denominator, its blind spots and held-out tests, and its
later documents are good models of how to report differences honestly.

## 3. Claims, with evidence and strength

1. **Agreement with VEP: "all 23 compared annotation fields matched on 2,340 shared
   transcript-allele pairs"** (p. 1; again p. 2, p. 12-13 Fig. 3, p. 18 Table 9, p. 19 Table 10,
   p. 19 Section 4.2, p. 22 Section 5.3). Evidence: one run of each tool on 173 variants, VEP
   115.1 in `--gff` mode, script validation/compare_vep.py. The paper calls this "strong evidence
   of annotation fidelity" (p. 19). **Weak.** It cannot bound an error rate below about 1 in
   2,340, it holds no indels, no multi-allelic records and no high-impact consequence, it leaves
   out rows only one tool writes, and some of the 23 fields were probably empty on both sides
   (Section 5.2). Release 0.3.0, contemporary with v2, was later measured far from VEP
   (Section 5.5).
2. **Speed: 86 s for the whole HG002 genome on 10 threads; 22-24x faster than VEP 115.1
   single-threaded; VEP needs about 77 minutes** (p. 1; Table 3, p. 12). Evidence: wall time on
   one Apple M4 laptop, VEP in Docker, VEP's whole genome as the sum of per-chromosome runs
   (minimum of two), fastVEP median of three. **Moderate** as a statement about that
   configuration; see Section 6 for what is not like for like. v2 says these numbers replace v1's,
   which "projected VEP's full-genome runtime from chromosome 22 throughput and reported a
   substantially larger nominal speedup" (p. 12).
3. **Throughput holds at 47,000-86,000 variants per second across five organisms** (p. 1;
   Table 7, p. 15). **Weak as annotation**: the repository later found that two of the five
   variant files are in an older assembly than the gene model (Drosophila dm3 against BDGP6.54,
   mouse GRCm38 against GRCm39), so those rows measure throughput only (repo, benchmarks/README.md
   "Substitutions"; draft Section 5.2). The PDF does not say this.
4. **Feature claims**: 49 SO terms, 47 CSQ fields (the pipe-separated annotation field VEP writes
   into a VCF), regulatory-region detection, a 3.3 MB static binary with no external
   dependencies, no C libraries or foreign function interfaces, builds on Windows, Bloom
   filters in the fastSA v2 format (p. 1, p. 4, p. 8, p. 10, p. 21-22). **Several were later
   withdrawn or corrected by the author**: the 8 SV-specific SO terms removed because VEP writes
   none of them (CHANGELOG 0.6.0); `--regulatory` is refused and the five regulatory columns are
   empty (README "Features"; draft Section 2.12, Table 10); the build needs a C compiler (zstd,
   mimalloc; draft Section 5.1); not tried on Windows (draft Section 5.5); the Bloom
   filter module was never connected to the format or its readers and was deleted (CHANGELOG 0.4.0).
5. **Feature comparison (Table 10, p. 18-19)** gives VEP "~35" SO terms and 3 splice categories,
   against fastVEP's 49 and 6. **Wrong by the paper's own text**: p. 4 says 41 of fastVEP's terms
   come from VEP, and Fig. 3B shows VEP writing splice_polypyrimidine_tract_variant. The draft
   corrects VEP to 41 terms and 6 splice categories (draft Table 10).
6. **641 tests pass** (p. 17-18, Tables 1 and 9; rustc 1.94.1). **Moderate**, but CHANGELOG 0.4.0
   (#77) says a `.gitignore` pattern had silently kept four integration test files out of the
   repository and CI ran only `--lib`. The draft reports 1,891 tests, 1,889 run and passing
   (draft Section 5.4).
7. **Later claims (draft and README, release 0.5.0/0.6.x, measured 7 November 2026)**: 134-154x
   faster than VEP 116.3 single-threaded (42.2 s against 6,516 s); 11 s on ten cores; agreement
   in 99.92% of 5.0 M cells on a 1-in-200 sample of HG002 (all 3,851 differing cells HGVS, each
   with a documented cause), 99.9965% of 84.7 M cells on a 1-in-5 ClinVar sample, 0.44% of cells
   differing on a generated hard world; structural variants agreeing in every row and in every
   cell but five of 6,692 generated records (draft Abstract, Sections 3.2, 3.3, 3.11; README "VEP
   Concordance"). **Strong as measurement design** (pinned VEP image, one command makes every row,
   counts checked against the divergence record by a script), **moderate as independence**: the
   author chose and ran every test, and the classification of differences into documented causes
   uses coarse string rules (validation/measure_vep116.py; Section 5.4). Not yet in a posted
   preprint, as far as this reading shows.

## 4. Methods: AI models, tools, prompts, people, costs, time

- **People.** One author (p. 1). No acknowledgements, funding, author contributions or competing
  interests appear in the PDF (checked page by page and by search) or in the draft. The README
  thanks Ensembl VEP, Illumina Nirvana and echtvar for ideas (README "Acknowledgements"). Users
  and outside groups appear in the CHANGELOG: a user migrating from VEP raised the issue series
  #139 (CHANGELOG 0.5.0; docs/VEP_MIGRATION.md), and Open Targets measured a 0.5.0 release
  candidate at 5-7x faster than 0.4.0 on 7.9 M variants with byte-identical output (CHANGELOG
  0.5.0).
- **AI use: not declared in this paper, but declared in the companion draft.** There is no statement
  on AI in the PDF, the supplement, the main draft, the README or the CHANGELOG. The draft of the
  companion manuscript on ACMG classification has a "Use of AI assistance" section: its analysis
  scripts, figures and text "were produced with the assistance of Claude (Anthropic) working as a
  coding agent in the project repository" (manuscript/acmg/manuscript.md, Declarations; the section
  is marked as still to be completed by the author; also manuscript/acmg/README.md). That statement
  covers the companion manuscript, not the fastVEP code or this paper. (Added by the orchestrating
  agent, Claude Fable 5.2, after checking this note against the repository; the posted medRxiv
  version of the companion was not read.) Other signs that AI agents took part in the work:
  - A third party says so: the OpenAI field report of 27 July 2026 (p. 10) lists the "Huang
    Laboratory (a full Rust rewrite of the Variant Effect Predictor ...)" among groups pursuing
    "agent-assisted development". Cite that report if the paper needs the point; it is not a
    statement by the fastVEP authors. See newer-ports.md.
  - The repository has a CLAUDE.md, the file Claude Code reads as standing instructions. It opens
    with "the failure mode that matters is not a crash, it is a plausible-looking wrong answer",
    sets a loop of format, lint and test, rules for measuring speed (a speed-up that changes an
    answer does not count), and a "Claims" section telling the agent not to assert a file format or a
    VEP behaviour it has not checked in the session; it cites issue #98, which shipped with a
    confidently wrong rationale about RefSeq GFF3, and adds that "review caught it, not the tests".
    It says the CHANGELOG prose is written by a human. Our reading: agents probably wrote part of the code under the author's direction; how much is
    not stated, so our paper must not say it as a fact.
  - docs/superpowers/ holds a design and a plan dated 2 May 2026 (between v1 and v2) for one
    feature. The plan's header reads "For agentic workers: REQUIRED SUB-SKILL: Use
    superpowers:subagent-driven-development", i.e. it was made with the "Superpowers" skill set for
    coding agents; it is a test-first checklist, every box ticked, ending in a commit and push to a
    feature branch.
  - The notes of the 0.5.0 benchmark set aside a run that "ran while audit agents and commands of
    mine were running" (benchmarks/results/v0.5.0/README.md). Our reading: written in the voice of
    an agent that ran the measurements. The draft's Methods use the same voice ("while nothing else
    of ours ran", draft Section 5.2).
  - **No model version is named.** The companion draft names Claude without a version; the paper,
    the main draft and the plans name no model. Which parts of fastVEP's code, tests, figures and
    text an AI wrote cannot be told from what was read.
- **Tools.** Rust (rustc 1.94.1 in v2, 1.98.0 in the draft), a workspace of 12 crates, rayon for
  threads, bincode cache (later in zstd frames), memory-mapped FASTA, axum web server, mimalloc
  (p. 21; draft Sections 2.7, 5.1). VEP ran in Docker (`ensemblorg/ensembl-vep:release_115.1` in
  v2; 116.3 pinned by digest later).
- **Size.** About 43,000 lines of Rust in the text (p. 2) but "~37,500 LOC" in Fig. 1's footer
  (p. 3); 88,294 lines in the draft (Section 2.1). Consequence crate 1,633 lines (p. 5) against
  6,627 (draft Section 2.4).
- **How the port was made.** The PDF describes a re-implementation from SO definitions and VEP's
  behaviour (Sections 2.3-2.5). The later record says the early HGVS protein names came from
  rules inferred from Ensembl's output, a chain of eight cases, which agreed on nearly every row and
  failed where a rule had no case (docs/VEP_DIVERGENCE.md, Part 3, the HGVSp section). The draft says HGVSp is
  now a function-by-function transcription of VEP release 116's own `hgvs_protein` routines
  (draft Section 2.5), and the structural-variant rules were read from
  VEP's Perl source and checked against its output (draft Section 2.10). Our reading: the project
  moved from imitating VEP's outputs to transcribing VEP's code, which is the step that closed most
  of the gap.
- **Costs and time.** No cost is given. Timeline from the CHANGELOG: 0.1.0 on 23 April 2026 (after
  v1), 0.2.0 on 10 June, 0.3.0 on 28 July, 0.4.0 on 24 September, 0.5.0 on 11 November, 0.6.0-0.6.2
  on 18-19 November 2026.

## 5. How equality with the original was checked

### 5.1 What the v2 paper did

- **Data.** "173 real human chromosome 22 variants from the VEP example dataset" (p. 12). The
  repository's scripts say the same file holds 136 variants on chromosome 22 and 37 on chromosome
  21 (validation/run_validation.sh; validation/compare_builds.py), and that it "is entirely SNVs"
  (validation/compare_hgvsp.py header). Our reading: the PDF's description is wrong on the
  chromosomes.
- **Gene model and options.** Both tools read the same Ensembl 115 GRCh38 GFF3 and FASTA; VEP 115.1
  ran in `--gff` mode with `--hgvs --symbol --canonical` (p. 12, p. 22). `--gff` is not how most
  VEP users run it; they use VEP's own cache (the draft later says so, Section 3.3).
- **Script.** validation/compare_vep.py (207 lines) reads the CSQ field of both VCF outputs, keys
  variants on (chromosome, position, REF, ALT), and pairs entries within a variant on (allele,
  transcript). It compares 24 fields by string equality: Consequence, IMPACT, SYMBOL, Gene,
  Feature, BIOTYPE, EXON, INTRON, HGVSc, HGVSp, the three positions, Amino_acids, Codons, DISTANCE,
  STRAND, FLAGS, CANONICAL, SYMBOL_SOURCE, HGNC_ID, TSL, APPRIS and SOURCE. Fig. 3A lists 23, the
  same less SOURCE. Two choices matter:
  - A variant with annotations in only one file is skipped (`if not oxi_csq or not vep_csq:
    continue`).
  - Transcripts that only one tool reports are counted as "extra" or "missing" and printed, but
    never enter the accuracy. The paper reports 35 extra lncRNA transcripts from fastVEP, put down
    to "different default transcript filtering", and none missing (p. 13).
- **Result.** Every field matched on every one of the 2,340 shared pairs (p. 13, Fig. 3A); the
  counts of the 12 consequence types seen were identical (Fig. 3B).
- **Other tests in v2.** 30 integration tests modelled on patterns of Ensembl VEP's test suite and
  VEP 115's test VCF files (p. 5, p. 22); 641 unit and integration tests (p. 17).

### 5.2 What that comparison left out

- **Size.** 2,340 pairs from 173 variants. With 0 differences in N comparisons, a 95% upper bound
  on the difference rate is about 3/N, here about 0.13%; vep-rs makes the same point, that the
  comparison "cannot resolve a rate finer than one in 2,340" (vep-rs p. 2, via our vep-rs note).
- **Kinds of variant.** Only single-base substitutions; no insertions, deletions, multi-allelic
  records or structural variants. The script for the 400 ClinVar in-frame deletions says it is
  the only input there that tests the 3' shift of protein changes, which the all-SNV example set
  cannot (validation/run_validation.sh); it is not reported in the PDF.
- **Kinds of consequence.** The 12 types seen are missense, synonymous, intron, upstream,
  downstream, 3' and 5' UTR, NMD transcript, non-coding exon, non-coding transcript, splice region
  and splice polypyrimidine tract (p. 13). None is a high-impact term (no stop_gained, frameshift,
  splice donor or acceptor, start or stop lost, in-frame indel).
- **Rows written by one tool only** are outside the rate. Our reading: this is exactly where the
  errors later found would sit, since a missing transcript, a transcript that should not be there,
  or an allele paired with the wrong transcript produces unpaired rows rather than a differing
  cell. The later comparison still keeps one-sided rows outside the rate, but counts and reports
  them (121 fastVEP-only and 7 VEP-only rows on HG002, not all of the 128 checked;
  docs/VEP_DIVERGENCE.md Part 3; draft Section 3.3).
- **Fields that could not differ.** VEP's `--gff` reader writes `-` for SYMBOL_SOURCE, HGNC_ID and
  FLAGS (draft Section 3.3) and gives a transcript no APPRIS tag (docs/VEP_DIVERGENCE.md, Part 2
  "Which transcript `--pick` keeps"; Part 3 "Against VEP's own cache": Ensembl's GFF3 has no
  APPRIS tag). fastVEP did not read
  APPRIS tags at all until 0.4.0 (CHANGELOG 0.4.0, #112). Our reading: at least APPRIS, and
  probably SYMBOL_SOURCE, HGNC_ID and FLAGS, matched because both sides were empty, so the "23 of
  23 fields" includes up to four that could not fail. The later comparison leaves the three
  GFF3-empty columns out explicitly (measure_vep116.py; draft Section 3.3).
- **Fields not compared.** No HGVSg, no Location, no Allele, no existing-variant or frequency
  columns.
- **Scale and configuration.** One file, one set of flags, one gene model, no comparison with VEP's
  cache, no RefSeq, no GRCh37, no other organism.
- **Who tested.** The author chose the test and ran it; there was no held-out or hidden set and no
  outside review.

### 5.3 How the claims changed, version by version

| Source | Against | Data | Claim |
|---|---|---|---|
| Preprint v1 (April 2026) | not read | not read | v2 says v1 projected VEP's genome time from chromosome 22 and reported a larger speed-up (p. 12) |
| Preprint v2 (PDF; release 0.3.0 era) | VEP 115.1, `--gff` | 173 SNVs | "all 23 compared annotation fields matched on 2,340 shared transcript-allele pairs" (p. 1); "strong evidence" (p. 19) |
| Release 0.4.0 (24 Sept 2026) | VEP | not stated | "A correctness release"; transcript choice, APPRIS, coding terms, CDS boundaries, gene model, HGVS fixed; "six turned out to be ours" (CHANGELOG) |
| September 2026 comparison with 115.1 | VEP 115.1 | 6,600 stratified ClinVar, HG002 1-in-200, 400 deletions | measured with v0.3.0-era build at commit ac2e2b6 (validation/compare_builds.py); later withdrawn |
| Release 0.5.0 / draft (7 Nov 2026) | VEP 116.3, `--gff`, pinned | HG002 1-in-200, ClinVar 1-in-5, 173 SNVs, 400 deletions, three generated worlds, RefSeq | 99.92% of 5.0 M cells; 99.9965% of 84.7 M; worlds 99.56%, 99.92%, 99.97% (draft Section 4.2); 173 SNVs: 0 of 80,379 cells |
| Release 0.6.0 (18 Nov 2026) | VEP 116.3; vep-rs's F1 | vep-rs's 13 synthetic SV files, ClinVar and gnomAD-SV chr21 | ClinVar SV F1 0.9999, "(the symbolic alleles scored close to 0 before)" (CHANGELOG 0.6.0) |
| Release 0.6.1 (18 Nov 2026) | | | documents compare with 116.3 only; the measurements against 115.1 removed (CHANGELOG) |

The draft explains the withdrawal: the 115.1 comparison was made with build v0.3.0, whose output
differs from the new release's on every input of the comparison, so it is not reported
as the new release's (draft Section 3.3). The wording of the headline moved from "all fields
matched" to percentages with counts of the cells that differ, each attributed to a cause.

### 5.4 The later checks in the repository

- **One command.** validation/measure_vep116.py runs VEP 116.3 (pinned by digest) and fastVEP over
  every input and writes every row of the agreement table; validation/compare_tab.py pairs rows on
  (variant, allele, transcript) and compares 27 columns (23 without HGVS). Counts measured with one
  build are carried to another only when validation/compare_builds.py shows the two write the same
  bytes on every input (README "VEP Concordance"; benchmarks/results/v0.6.0/README.md).
- **Inputs built to be hard.** "A real call set holds few of the shapes on which two
  implementations can differ" (draft Section 3.3), so generated worlds were added: 3,000 records on
  both strands with 372 multi-ALT records, every shape of change within ten bases of every exon,
  CDS and transcript boundary (17,672 records), and 1,500 lone indels written with shared bases.
  The divergence record says the world is meant to be hard, not representative (Part
  3). Before fixes, the edge world had 7,828 differing cells and the lone indels 14,526
  (VEP_DIVERGENCE Part 3 table; "Lone indels that are not minimal").
- **Attribution.** Every differing cell on HG002 is assigned a cause; the provenance note says
  the figure script refuses to draw if any is unclassified (manuscript/data/vep116_provenance.md).
  Our reading: the classifier is permissive. measure_vep116.py puts any HGVS difference on a
  multi-ALT record under divergence 11 without checking the mechanism, and similar one-line rules
  cover the rest.
- **A VEP-independent check.** validation/check_hgvs_roundtrip.py (1,950 lines) applies each
  tool's HGVS names to the reference sequence and checks they reproduce the allele. Its header and
  the divergence record make the point that "Comparing a tool with Ensembl VEP can only show that
  the two agree, and a port that copies VEP copies its defects". On the ClinVar sample it finds
  1,661 wrong HGVSp names from VEP and 1 from fastVEP (docs/VEP_DIVERGENCE.md, "What the sequence
  supports").
- **Deliberate divergences.** fastVEP's stated goal is not identity: "Agreement is the evidence
  that the port is faithful, not the objective" (README "Divergences"; VEP_DIVERGENCE intro), and
  where VEP is wrong by HGVS or SO it writes the standard's answer (19 numbered divergences, Part
  1). Two of these were reversed once computed: divergence 5's mechanism "was wrong" and is a
  defect of VEP's `--gff` reader on the reverse strand, confirmed by patching VEP 116.3; divergence
  8 had been listed as a fastVEP defect before it was computed, and computing it reversed the
  verdict (VEP_DIVERGENCE Part 1).
- **Gaps left open.** The `--pick` tie-break differs in 0.6-2.4% of groups (e.g. 1,035 of 43,323);
  alleles of multi-allelic records are described as if each were alone, so 36% of multi-ALT rows
  (0.92% of all HG002 rows) differ in HGVSc (divergence 11); and the reported allele of a
  multi-allelic indel is left untrimmed, because splitting the site as Ensembl does "would put at
  risk the thing this document's strongest result rests on", the Consequence and IMPACT agreement on
  HG002 (VEP_DIVERGENCE Part 2, "Multi-allelic records"). A differential fuzz (80 random gene structures, 60 edge-heavy worlds of 2.1 M
  rows) left a table of rare known defects (Part 2).
- **Fixed since earlier measurement: 41 defects**, each with the rows it cost, e.g. the protein
  version in HGVSp wrong on 184 of 844 HG002 HGVSp rows, multi-allelic HGVSc on 801 of 824, HGVSc
  shifted on the wrong sequence on 563 of 602, `--flag-pick` on intergenic rows 7,001 rows, a panic
  with `--distance 0` (VEP_DIVERGENCE, "Fixed since this document was last measured").
- **Against VEP's own cache.** On chromosomes 21-22, fastVEP over the GFF3 differs from VEP 116.3
  run from its Ensembl cache in one Consequence cell of 168,813 rows of the ClinVar sample (draft
  Section 3.3; measured 27 October, not repeated because the caches were deleted).
- **Users.** The migration page says fastVEP "is not a drop-in for the vep command line" (no
  plugins, no `--custom`, no database mode, no BAM-edited transcripts, where agreement "is
  unknown") and tells users to run both tools on a sample of their own sites before switching
  (docs/VEP_MIGRATION.md, "Before you switch").

### 5.5 Two accounts side by side: fastVEP and vep-rs

Two Rust ports of the same tool, both made with some AI assistance (Section 4), appeared about five months apart: fastVEP (v1 DOI
date 14 April 2026; v2 posted, per the vep-rs note, 9 August) and vep-rs (Porter and Borkowski,
Natera; posted 28 September 2026, DOI date 22 September). The facts below come from the fastVEP
PDF and repository and from our note on vep-rs (whose pages are the vep-rs paper's).

| | fastVEP's own account | vep-rs's account of fastVEP |
|---|---|---|
| Version | v2 preprint, release 0.3.0 era | release 0.3.0 (vep-rs p. 4) |
| Reference | VEP 115.1, `--gff`, same GFF3 for both (p. 12) | VEP 115.2 on its own cache; fastVEP on its GFF3 through a normaliser the vep-rs authors wrote (vep-rs p. 2, p. 4; Suppl. p. 4-6) |
| Data | 173 SNVs, 2,340 shared pairs | six public sets of small variants, 260,638,766 VEP records in all, plus SV sets (vep-rs p. 1-3) |
| Metric | per-field string equality on shared (allele, transcript) pairs; one-sided rows excluded | F1 over distinct (Location, Allele, Feature, Feature_type, sorted consequence set) tuples; one-sided rows count against (vep-rs p. 2-3) |
| Result | 23 of 23 fields, 100% (p. 1, p. 13) | F1 0.762-0.970 on small variants, 0.133-0.154 on SVs (vep-rs p. 4, Fig. 1a); per term, e.g. inframe_insertion 0.004, intron_variant 0.915 (vep-rs Table S3) |
| Cause named | none | most of the GRCh37 gap: 79,681 transcripts not loaded (vep-rs p. 4; Suppl. p. 5) |
| Speed | 22-24x faster than VEP, single thread, wall time (p. 12) | vep-rs 5.96-13.9x (ARM) and 4.68-9.28x (x86) faster than fastVEP in wall time at 16 workers; by CPU time 0.71-3.05x (our vep-rs note's recomputation); fastVEP 10.6-26.4x slower with genotype columns kept, slower than VEP on the GRCh38 SV set |

**What went wrong, as the fastVEP repository itself records it.** Release 0.4.0 (24 September
2026) opens "A correctness release. Most of what follows is a wrong answer that looked right". The
fixes include: annotation "picked the first overlapping transcript it saw rather than the one
Ensembl VEP would choose" (#111); only the first two coding terms reported (#106); one term
where two hold at CDS boundaries (#100, #102); APPRIS tags never read (#112); three ways
an incomplete transcript set became a silent wrong answer (#87-#90); `ncRNA_gene` records not
read, so non-coding genes lost their symbol (#98, #99); seven HGVS fixes; custom annotations
computed then dropped (#116, #118); tests kept out of CI (#77); and re-measurement of every known
divergence, of which "six turned out to be ours" (#122) (CHANGELOG 0.4.0). The transcript counts
fastVEP reports grew after these fixes: mouse 142,626 (p. 15) to 278,396, Drosophila 35,442 to
41,600, human 508,530 to 509,650 (draft Table 7). Our reading: this fits vep-rs's finding that
0.3.0 did not load many transcripts, but neither side links the two numbers. For structural
variants, release 0.6.0 adopted vep-rs's own metric and files and says the symbolic alleles
"scored close to 0 before" (CHANGELOG 0.6.0).

**Was it found by the author's own tests?** Partly, and not by the test the paper reported:
- The 173-variant set gives 0 differing cells even after all the fixes (README "VEP Concordance"),
  so it could not have shown any of them.
- Some defects were found by the author's later, wider tests: the generated worlds found a
  frameshift-intron test written `< 12` where VEP has `<= 12`; probes on VEP's caches found
  thousands of Consequence differences that were then fixed (VEP_DIVERGENCE Part 3, "Frameshift
  introns" and the HGVSp section).
- Some by review: the instruction file says #98's wrong rationale was caught by "review ..., not
  the tests" (CLAUDE.md, "Claims").
- Some by users: the #139 series (VEP cache users, known variants reported as novel, #142)
  (CHANGELOG 0.5.0).
- Some by the other port's paper: the structural-variant gap is stated against vep-rs's metric
  (CHANGELOG 0.6.0; draft Section 3.11).
- Who found the 0.4.0 defects (#87-#126) is not said in what was read. 0.4.0 was released two days
  after vep-rs's DOI date and four days before it was posted. Our reading: the issue numbers
  (#77-#126) suggest the work ran through August and September, so the correctness release is not
  shown to be a response to vep-rs; we do not know whether the authors were in contact.

**How it was handled afterwards (fastVEP).** Openly, in the repository: a CHANGELOG that names each
consequence of each bug rather than the edit; a divergence record of about 29,000 words in which
every row is measured, not argued, with the history of each number and the
reversals; the 115.1 numbers withdrawn rather than left standing (CHANGELOG 0.6.1); vep-rs's metric
and test files used for structural variants (validation/score_strict_key.py cites the vep-rs DOI).
Two weak points remain: the posted v2 preprint still carries the 100% claim, and the README still
cites v1 (README "Citation"); and the draft names "the vep-rs paper" in Section 3.11 and Methods
but does not list it among its references, and in Section 4.2 calls it "the paper that measured the
other tool".

**How it was handled afterwards (vep-rs), from our vep-rs note.** vep-rs also changed after its
paper: it moved to VEP 116.3, its documented divergence classes grew from 5 to 19, its headline now
uses the masked ("adjusted") F1, and one released data file no longer matches the supplement's
table. Its repository's current page scores fastVEP 0.6.2 at 0.992-0.99999 raw F1, above vep-rs on
two datasets (vep-rs note, Sections 2-5, 9). The vep-rs comparison of fastVEP also had limits its
authors state: fastVEP ran on its own GFF3 transcript source with a loader that skips feature
types, its output went through a normaliser written by the vep-rs authors, and speed was wall time
from two separate campaigns (vep-rs note, Section 9).

**Our reading, without blame.** Neither port was wrong to publish early, and neither account is
the whole truth. fastVEP's v2 claim was literally true of what it measured; what it measured was
too small and too easy, and the comparison could not see the failure that mattered (rows present
in one tool only). vep-rs measured at scale with a metric that penalises missing rows, but against
an early release, in a configuration it built for fastVEP, and by people with a competing tool.
Both projects then did what good practice asks: fastVEP rebuilt its validation, reported counts,
and took over the competitor's metric; vep-rs documented its own growing list of divergences and
reports the newer fastVEP as better than itself on two sets.

## 6. Benchmarks

**As in v2 (pp. 10-12, 21-22).**
- **Hardware.** An Apple M-series ARM64 machine under macOS (Darwin 24.6.0); the head-to-head on
  an Apple M4 (p. 21). Core count and memory not given in the PDF; the draft gives a MacBook Pro,
  10 cores (4 performance, 6 efficiency), 24 GiB (draft Section 5.2).
- **Threads.** Head-to-head single-threaded for both (fastVEP with `RAYON_NUM_THREADS=1`);
  fastVEP's 10-thread time shown beside it (Table 3).
- **Time measured.** Wall time. VEP's time includes starting its Docker container. No CPU time.
- **Repeats.** fastVEP: median of three. VEP whole genome: each of chromosomes 1-22 run separately
  and summed, each the minimum of two runs (p. 12, p. 21). Different statistics for the two tools
  (minimum against median), which favours VEP slightly. Table 3's caption calls fastVEP's
  10-thread times "best of three runs" (p. 12), while Methods says all fastVEP timings are
  medians of three (p. 21).
- **VEP configuration.** VEP 115.1 in Docker, `--gff` mode with a bgzipped, tabix-indexed GFF3,
  `--vcf --hgvs --symbol --canonical --no_stats`, no `--fork`; Docker's memory limit 7.65 GiB, which
  a single whole-genome VEP run exhausted above about 2.7 M variants, hence the per-chromosome runs
  (p. 12, p. 21). Supplementary annotation: ClinVar and gnomAD as fastVEP's own binary format
  against VEP `--custom` VCFs (p. 21).
- **Results.** Chromosome 22 series: 1,000 variants 2.68 s fastVEP against 0.45 s VEP (VEP
  faster), 5,000 2.86 against 6.29, 10,000 3.25 against 13.41, 50,284 5.09 against 93.95 (18.5x)
  (Table 2, p. 11). Whole genome: 197.8 s against 4,621 s (23.4x), with ClinVar 197.4 against
  4,803 (24.3x), with gnomAD and ClinVar 218.5 against 4,905 (22.4x); 10 threads 93.0-104.5 s
  (Table 3, p. 12).
- **Memory.** Not measured for either tool. Table 4 (p. 13) compares install size (~200 MB
  against 3.3 MB) and start-up only; the introduction states that VEP typically needs 500 MB of
  memory or more (p. 2), without a measurement.

**Is it fair? Our reading.**
- Single-threaded against single-threaded is like for like, but VEP users usually add `--fork`;
  the paper says so nowhere.
- `--gff` mode is not VEP's common configuration (the cache is), and the paper does not say
  whether `--gff` is faster or slower than the cache.
- Wall time with Docker start-up paid 22 times on VEP's side (per-chromosome runs) adds to VEP; the
  minimum-of-two adds a small advantage back.
- The whole-genome VEP sum covers chromosomes 1-22; whether fastVEP's whole-file run included
  variants on other chromosomes is not stated (not checked by us).
- fastVEP starts from a transcript cache built beforehand; the time to build it (13.0 s for human
  on ten cores, draft Section 2.7) is not in the comparison. Fair for repeated use, but unstated.
- The inputs VEP read in July 2026 were not recorded: the repository says so where it explains
  a script that checks the effect of the input format (benchmarks/README.md, check_lean_inputs.py).
- One laptop, one session, no Linux or x86 measurement.

**As in the draft and README (release 0.5.0, 7 November 2026).** Many of these points were fixed:
VEP 116.3 pinned by digest; both tools in the same session, since a speed-up is a ratio of two
times from one session (benchmarks/README.md); VEP's CPU time recorded inside the container (99.6%
of wall over the whole genome; 6,487 s of 6,516 s); fastVEP median of 5 rounds after an untimed
round, VEP chromosome-22 cells median of 3, whole-genome VEP each chromosome once; load average at
start recorded (3.49); peak memory measured, showing fastVEP uses more (100,000 variants: VEP 0.94
GiB, fastVEP 2.6 GiB, "VEP 2.8x less"); runs set aside are listed with reasons (draft Section 5.2;
benchmarks/results/v0.5.0/README.md). New results: 42.2 s against 6,516 s (154x), 44.5 against
6,662 (150x), 54.6 against 7,334 (134x); chromosome 22: 1,000 variants 0.88 against 0.64 s, 50,284
1.54 against 112.51 s (73x) (draft Tables 2-3). Two cautions on the jump from 22-24x to 134-154x:
VEP 116.3 is 1.3-1.9x slower than 115.1 on the same inputs (benchmarks/results/v0.5.0/README.md),
and fastVEP became about 4.7x faster (197.8 s to 42.2 s). One asymmetry now favours VEP: VEP reads a
five-column cut of each file while fastVEP's whole-genome run reads the 2.6 GB file with genotypes
(draft Section 5.2).

**Assembly mismatch.** The Drosophila and mouse variant files are in dm3 and GRCm38 coordinates
against BDGP6.54 and GRCm39 gene models; the original download links had died and the kept files
became "the source of truth" for the paper's counts (benchmarks/README.md, "Substitutions"). v2's
Table 7 and Fig. 4 present them as annotation of those genomes.

## 7. Every figure and table

**v2 PDF.**
- **Fig. 1 (p. 3; caption p. 2): architecture.** A: crates in four layers with test counts; B: a
  seven-step flow from VCF to output. Footer strip of numbers. Faults: titled a "12-crate" workspace
  but draws 11 boxes (the classification crate, 147 tests, is missing); the box counts sum to 494
  while the strip says 641; the strip says ~37,500 lines while p. 2 says ~43,000. Lesson for us: an
  overview drawing that carries numbers must be generated from the same source as the text, or carry
  none.
- **Fig. 2 (p. 11; caption p. 10-11): speed.** A: log-log wall time against number of variants,
  chromosome 22 points for both tools, dotted lines from them to the whole-genome points, plus the
  four other organisms as diamonds (multi-threaded) in a panel titled single-threaded; a shaded
  crossover marked "~2-3K variants". B: grouped bars on a log axis, 198/4,621, 197/4,803, 219/4,905 s
  with 23.4x, 24.3x, 22.4x. Faults: the in-plot note gives fastVEP's 10-core time as 93-105 s while
  the caption says 86 s applies to all three; dotted connectors invite reading the gap as measured
  along the line; organisms and thread counts mixed in one panel. Good: ratio printed on each pair.
- **Fig. 3 (p. 13; caption p. 12): agreement.** A: a lollipop of 23 fields, each at 100%, x axis
  0-100%. B: paired bars (log scale) of the counts of 12 consequence types, identical for both
  tools. Our reading: panel A carries one number 23 times and shows neither the denominator per
  field nor what was excluded; it is the model to avoid.
- **Fig. 4 (p. 15): organisms.** A: throughput against transcript count (log x) with a shaded band
  47-86K variants/s; B: variant counts per organism with times. No warning about the assembly
  mismatch.
- **Fig. 5 (p. 16): consequence distribution** of 50.1 M calls over 26 SO terms, log bars coloured
  by impact. Descriptive only.
- **Table 1 (p. 3-4):** crates and test counts (total 641). **Table 2 (p. 11):** chromosome 22
  scaling. **Table 3 (p. 12):** whole-genome head-to-head. **Table 4 (p. 13):** resources without
  memory. **Table 5 (p. 14):** output formats on 10,000 variants (VCF 3.12 s, tab 2.97 s, JSON 3.12
  s). **Table 6 (p. 14):** fastSA v1 against v2 file sizes (ClinVar 48.1 against 38.9 MB; REVEL chr1
  40.5 against 19.0 MB) and an md5-identical output on a 673,000-variant set; the draft later notes
  two v2 writer defects (#80) found after this measurement had made the two formats disagree on
  which records exist (draft Section 3.6). **Table 7 (p. 15):** five organisms; its caption (p. 15) and
  Methods (p. 22) name the mouse source "Ensembl/EVA variation", while the table and text name the
  Mouse Genomes Project CAST/EiJ strain. **Table 8 (p.
  16-17):** consequence counts. **Table 9 (p. 17-18):** tests, with the 100% agreement as a row.
  **Table 10 (p. 18-19):** feature comparison with VEP and Nirvana (errors in Section 3, claim 5).

**Draft and repository figures (manuscript/figures/*.png, release 0.5.0/0.6.0).**
- **fig1_architecture:** now 12 boxes, test counts summing to 1,733; footer "81,319 lines of Rust ·
  1,733 tests · 49 SO terms (38 emitted) · 5.8 MB". **Stale** against the draft's text (88,294
  lines, 1,891 tests, 41 terms with 33 emitted, 6.0 MB): the committed image predates the text.
- **fig2_comparison:** the same design as v2 with new numbers (crossover "~1,233 variants"; bars
  154x, 150x, 134x; a star for the all-core time marked "not a bar").
- **fig3_concordance (the best model for us).** A: a lollipop of the percentage of cells that
  differ, on a log axis from 10^-5 to 10^2 %, for eight inputs, each labelled with its exact count
  ("3,851 of 5,023,485"), zero drawn as an open circle at the axis edge, colour separating real
  call sets from generated hard ones. B: for HG002, bars per column with the differing cells
  coloured by documented cause. The provenance note says the script will not draw if any cell is
  unclassified (manuscript/data/vep116_provenance.md). Weak points: a log axis cannot place zero, so
  the zero case sits at the edge; the upper decades are empty.
- **fig4_consequences:** 37.2 M calls over 27 terms. **fig5_organisms:** throughput against
  transcripts with the points joined by a line (a trend across unrelated data sets), and a
  footnote on the two wrong-assembly files.

**Lessons for our two figures.**
- Print "N compared, N identical" beside each tool, as fig3 does with "x of N"; an all-100% chart
  without denominators says nothing (v2 Fig. 3A).
- Show what is not compared (one-sided outputs) or state it in the caption.
- Use separate marks for "exactly zero" and "small", as fig3 does with the open circle.
- Keep thread counts and machines apart in a speed panel; do not join unrelated points with lines.
- Generate every number in a figure from the committed result tables, and regenerate the figures
  when the text changes (fig1 shows what happens otherwise).

## 8. How the paper is built

- **Length.** 23 pages, 5 figures, 10 tables, 13 references, about 7,755 words including tables,
  captions and references (our count over the extracted text). A one-table supplement.
- **Words per section (measured by our script over the extracted text; tables and captions inside
  a section are counted with it).** Abstract 332; Introduction 364; Design and Implementation 2,678
  (thirteen subsections, from 85 words on the filter engine to 407 on fastSA); Results 2,548 (3.1
  speed scaling 342, 3.2 whole genome 428, 3.3 agreement with VEP 186, 3.4 resources 153, 3.5
  output formats 94, 3.6 fastSA 170, 3.7 organisms 339, 3.8 consequence counts 286, 3.9 tests 300,
  3.10 feature comparison 250); Discussion 735 (4.2 accuracy 92); Methods 676 (5.2 benchmarking
  358, 5.3 accuracy 62); References 368. Agreement with VEP takes 340 words in all (3.3, 4.2, 5.3),
  about 4% of the paper; design and features take about a third.
- **The draft** (manuscript/manuscript.md, about 17,900 words of Markdown including tables): Abstract
  521, Introduction 461, Design 4,164, Results 7,398 (with a new 3.11 on structural variants),
  Discussion 1,284, Methods 2,294, References 392, Figure legends 547, Supplementary 772. Agreement
  now dominates Section 3.3 and Methods 5.3.
- **Abstract.** Five paragraphs: problem; speed numbers; agreement in one sentence; a feature list;
  availability (p. 1).
- **Main against supplement.** Almost everything is in the main text; the supplement is one table
  of SO terms with impact classes that differ from later versions (e.g. feature_elongation and
  feature_truncation MODIFIER, TFBS_ablation HIGH, against HIGH, HIGH and MODERATE in the draft's
  Table S1). The draft's Table S2 lists the raw-data CSV files, and manuscript/verify_numbers.py
  checks the text's numbers against the data (draft, Supplementary Materials).
- **Availability.** Code on GitHub, Apache 2.0, a hosted server ("as of July 2026" 2,372 sessions,
  p. 22). No data-availability statement beyond that; no archive DOI for the code. The draft adds
  that fastVEP.org still runs release 0.3.0 (draft Section 5.5).
- **AI use, authors' parts, funding, competing interests.** None stated (Section 4).
- **What suits a short paper.** Little of v2's structure: a 23-page feature inventory with ten
  tables. What suits us: the draft's agreement table (input, records, rows paired, cells compared,
  cells that differ) and fig3; a one-sentence statement of what is compared and what is not; the
  practice of carrying numbers across builds only by byte identity.

## 9. Limits

**Stated by the author (v2).** VEP could not run the whole genome in one process within Docker's
memory, so its time is a sum (p. 12); VEP's own `--gff` mode was the only one benchmarked because an
unindexed GFF3 is rejected (p. 21); the classification crate is "evaluated separately" (Table 1,
p. 4). Little else.

**Stated later by the author (repository).** Not a drop-in for VEP; no plugins, `--custom`,
database mode, regulatory annotation or BAM-edited transcripts (VEP_MIGRATION.md); two of five
organism benchmarks in the wrong assembly (benchmarks/README.md); fastVEP uses more memory than VEP
(draft Table 4); multi-allelic HGVS and `--pick` tie-breaks differ by design or as known gaps
(VEP_DIVERGENCE Part 2); measurements against 115.1 withdrawn (CHANGELOG 0.6.1); one-sided rows not
all checked (VEP_DIVERGENCE Part 3); the cache comparisons not repeatable because the caches were
deleted (draft Section 3.3).

**Seen by us.**
- The v2 agreement claim cannot bound an error rate below about 0.13% and covers no indels or
  high-impact terms; it excludes rows only one tool writes; some fields were empty on both sides.
- Internal inconsistencies in the PDF: chromosome 22 against 21 and 22; 43,000 against 37,500
  lines; 11 boxes for 12 crates; 86 s against 93-105 s; VEP's ~35 terms and 3 splice categories
  against p. 4 and Fig. 3B; "Four design decisions" followed by five (p. 20); mouse source named two
  ways; Zook et al. 2019 listed but not cited in the text; a misspelt author name in the references.
- Claims later withdrawn: Bloom filters, no C libraries, Windows builds, 49 SO terms, regulatory
  annotation (Section 3).
- No AI declaration in this paper or its draft (the companion draft has one, Section 4); no model
  version; no held-out tests; no outside review.
- Wall time only in v2; one laptop; no x86 or Linux numbers.
- The posted preprint and the README citation lag the repository; a reader of the PDF alone would
  not learn of the corrections.
- The draft's attribution of differences to causes uses one-line rules, so "each has a documented
  cause" is computed permissively.

## 10. What it means for us

### 10.1 For the main claim

The proposed claim is that AI-written ports of trusted tools can be shown to give the original's
results, and that we show how across a whole set of tools.
- **Supports the need.** fastVEP is a public example of a port whose first agreement
  claim was true of a small test and not of real use. Our method answers exactly that: whole-output
  comparison, denominators, held-out tests chosen before the port is read, and the first run
  reported.
- **Does not pre-empt.** fastVEP is one tool, its goal is agreement with deliberate departures where
  VEP is wrong ("not the objective"), not bit identity; it has no held-out tests, and
  this paper declares no AI use. vep-rs comes closer to pre-empting "one AI port can match at scale" (see our vep-rs note), but
  neither covers a set of tools, bit identity, or held-out review.
- **A difference in aim we must state.** fastVEP fixes the original's errors where a standard says
  VEP is wrong; our exact mode matches the original, errors included. fastVEP's divergence record
  puts the cost plainly: a port that copies VEP copies its defects (VEP_DIVERGENCE, "What the
  sequence supports"). Our paper should say that exact mode reproduces the original's defects by
  design, and that any defects we found in originals are reported separately.

### 10.2 Lessons from the case study (Q4), and how to use it fairly

- **A zero on a small set is not a rate.** Report N and the 95% upper bound (about 3/N when 0 of N
  differ) for each tool. The 173-variant set still shows 0 of 80,379 cells after 41 fixes, so a
  perfect score on a development set says little.
- **Count what one side writes and the other does not.** fastVEP's errors sat in unpaired rows. Our
  comparisons must treat a missing or extra output (row, SNP, region, file) as a difference, and
  say so in the methods.
- **Fields that are empty on both sides are not evidence.** List compared columns, and drop or flag
  constant ones.
- **Hard cases beat representative ones.** fastVEP's generated worlds and edges found what real call
  sets did not; for our tools this is the role of edge cases in held-out tests (collinear SNPs,
  missing data, single-SNP regions, boundary parameters).
- **The version people download is the version that will be measured.** Tie each claim to a
  release and a commit, and keep the posted preprint in step with corrections.
- **Use the other side's metric when it exists.** fastVEP did this with vep-rs's F1; it is the
  fastest way to settle a dispute.
- **Fair wording for our paper.** Cite both as recent Rust ports of VEP. Only vep-rs declares AI use
  for its code in its paper; do not call fastVEP AI-written, because its paper does not say so
  (Section 4). Cite vep-rs (p. 2)
  for the point that a small validation set cannot bound a disagreement rate. If fastVEP is named,
  say that an early release, measured by another group at scale, differed from VEP more than its
  paper's small comparison could detect, and that its author then rebuilt the validation and
  documented every difference. Avoid "fastVEP was wrong" and avoid implying vep-rs's numbers hold
  for the current fastVEP; vep-rs's own repository now scores fastVEP 0.6.2 above vep-rs on two
  sets. Do not speculate about the role of AI in the errors: neither project says which model
  version wrote what.

### 10.3 Each of our eleven tools

- **susie_fast** (24x CPU; 0 of 2,460 regions differ). Say what a region's output is and that
  regions only one tool fits would count as differences; give the upper bound (about 0.12%).
- **cojo_fast** (56x; 0 of 4,996 runs). Show that the runs include the hard shapes (collinear SNPs,
  conditional steps that stop early), as fastVEP's "worlds built to be hard" did for VEP.
- **coloc_fast** (16x; 0 of 72,825 pairs). Large N; state that every output field is compared, not
  a chosen subset.
- **ldsc_fast** (8.8x wall on 4 cores, 6x CPU; 0 of 11,344,198 LD scores). Report CPU time as the
  headline: vep-rs's lead over fastVEP shrank from up to 13.9x in wall time to 0.71-3.05x in CPU
  time once threads were accounted for.
- **hyprcoloc_fast** (28x; 0 of 37,838 rows). Count rows present in one output only; that is where
  fastVEP's errors hid.
- **mr_fast** (43x; 0 of 40,311 pairs). Same point on pairs only one tool reports.
- **popkin_fast** (340x; 0 of 336 files). A file is a coarse unit; give the number of values
  compared inside the files, as fastVEP's later tables give cells, not just records.
- **saige_fast** (51x on the GRM; independent review of 1,292 calls). The strongest answer to the
  fastVEP objection: an independent, held-out review. Say who chose the calls and when.
- **plink_fast** (4.4x; 0 of 508 traits; the held-out review of 0.4.0 found 215 differences in
  4,224 calls). Our own fastVEP moment: development tests passed and the held-out review found
  differences. Report it as fastVEP's CHANGELOG 0.4.0 does, naming what each difference meant and
  what fixed it. This strengthens the paper's method claim.
- **pwcoco_fast** (704x/651x; 0 of 1,663). Very large speed-ups invite the fastVEP question of
  configuration: state the original's configuration and version, and why.
- **gemma_fast** (4.3x; 0 of 679; version 0.0.0; held-out review failed 1 of 551 on its first run).
  Report the first run, as the review-port skill asks; freeze a version number before claiming.

### 10.4 Benchmarks (#99, #100)

- Measure both tools in one session on one machine; record load, versions and digests, as fastVEP
  did from 0.5.0 (draft Section 5.2).
- Pin the original's version and say why: VEP 116.3 is 1.3-1.9x slower than 115.1, which changed
  fastVEP's ratio without any change to fastVEP (benchmarks/results/v0.5.0/README.md).
- Record CPU time and peak memory for both; fastVEP's later numbers show the port can use more memory
  (2.6 against 0.94 GiB) while being faster.
- State one-time costs (fastVEP's cache build) and input asymmetries (five columns against the full
  file).
- Keep the data: fastVEP's original download links died and its kept files turned out to be in the
  wrong assembly (benchmarks/README.md). For #100, the shared HAPNEST data need checksums and an
  archived copy.

### 10.5 Freeze (#104) and model comparison (#105)

- fastVEP's numbers went stale between builds; its answer is to carry a number from one build to
  another only if their outputs are byte-identical on every input (compare_builds.py;
  benchmarks/results/v0.6.0/README.md). This fits #104: freeze a version, measure it, and re-measure
  when output changes.
- The stale fig1 shows that text and figures must be frozen to the same commit.
- For #105, fastVEP offers no model information, so it cannot inform a model comparison; it does
  show that the same project's agreement can move from 0.76 to 0.99+ F1 between releases, so a
  comparison of models must fix the task, the version and the held-out set.

### 10.6 Text and figures (#103, #106)

- Declare AI use plainly, by model and version and by part (code, tests, figures, text). Neither
  the fastVEP paper nor, by our note, vep-rs names a model; we can do better at no cost.
- Never type a number into the text: fastVEP's verify_numbers.py, which checks every number in the
  text against the data, is the same rule as ours.
- Use fig3's design for the per-tool panel in our second figure: one row per tool, "x of N identical"
  printed beside it, open marks for exact zero.

### 10.7 Reviewer objections and answers

1. *"AI-written ports look validated and are not; see fastVEP."* Answer: our comparisons cover every
   output on N cases per tool with the upper bound stated, held-out tests chosen before the port was
   read, and first runs reported, including failures (plink_fast 215 of 4,224; gemma_fast 1 of 551).
2. *"Your test sets are small or easy."* Answer: give N per tool and the edge cases; for small N,
   state the bound.
3. *"Agreement only on outputs both tools produce."* Answer: one-sided outputs count as differences
   (to be confirmed in each tool's comparator).
4. *"Speed-ups depend on the original's version and configuration."* Answer: pinned versions, the
   original's recommended configuration, same machine and session, CPU time as headline, wall time
   and memory beside it.
5. *"Bit identity copies the original's bugs."* Answer: yes, by design in exact mode; we report the
   defects found in originals separately (fastVEP's divergence record shows the other choice and its
   cost: departures must then be tracked row by row).
6. *"Which model wrote it?"* Answer: declared per tool (#106).

### 10.8 Sentences our paper could cite, with places

- That a port's first agreement claim rested on 173 variants and 2,340 shared pairs:
  fastVEP v2, p. 1 and p. 12-13 (cite neutrally, as a fact about the test).
- That such a set "cannot resolve a rate finer than one in 2,340": vep-rs, p. 2.
- That a port's later release recorded "a wrong answer that looked right" as most of its fixes:
  fastVEP repository, CHANGELOG 0.4.0 (software, not a paper; cite by release).
- That comparing with the original shows agreement and not correctness, since a faithful port copies
  the original's defects: fastVEP repository, docs/VEP_DIVERGENCE.md, "What the sequence supports".
- That real data hold few of the shapes on which two implementations differ, so hard generated
  inputs are needed: fastVEP draft, Section 3.3 (not yet in a posted preprint; check before citing).

## 11. Open questions and what to read next

- The posting date of v2 (9 August 2026 per our vep-rs note) and whether a v3 with the draft's
  numbers has been posted since; check the bioRxiv page before citing.
- v1 was not read: what exactly it claimed for speed (the "substantially larger nominal speedup",
  p. 12) and agreement.
- Who found the 0.4.0 defects (#87-#126), and whether the vep-rs authors contacted the fastVEP
  author before posting; the GitHub issues and git history were not available in the snapshot.
- Whether fastVEP's whole-genome run included variants on chromosomes other than 1-22, unlike VEP's
  per-chromosome sum.
- Whether VEP in `--gff` mode is faster or slower than VEP from its cache, which bears on how the
  speed ratios transfer to ordinary use.
- generate_figures.py was not read; the stale fig1 suggests it is not run on every change.
- The ACMG part (companion medRxiv preprint, Huang, Ganapathi and Chung,
  doi:10.64898/2026.11.16.26368228) is covered by another reader.
- To read:
  - Porter M, Borkowski R (2026) vep-rs: high-throughput Rust variant annotation with
    population-scale concordance to Ensembl VEP. bioRxiv.
    [doi:10.64898/2026.09.22.753614](https://doi.org/10.64898/2026.09.22.753614). See our note in
    this folder.
  - McLaren W et al. (2016) The Ensembl Variant Effect Predictor. Genome Biol. 17, 122.
    [doi:10.1186/s13059-016-0974-4](https://doi.org/10.1186/s13059-016-0974-4) (cited p. 23).
  - Zook JM et al. (2019) An open resource for accurately benchmarking small variant and reference
    calls. Nat. Biotechnol. (cited p. 23): the HG002 truth set used for timing.
  - Stromberg M et al. (Nirvana), cited p. 23, only if we discuss annotation tools.

# Scientific computing in the age of agentic AI (Li, ..., Ho 2026): an OpenAI field report of eight agent-assisted projects on scientific software

## 1. Header

- **Reference.** Li J, Rubinsteyn A, Feldman S, O'Donnell T, Ferguson JM, Patro R, Driver I, Ewels PA,
  Krueger F, Angerer P, Gold I, Manning J, Heumos L, Ahangari M, Goyal V, Masoudi H, Pedersen B, Bai A,
  Li H, Shringarpure S, Ho A. *Scientific computing in the age of agentic AI: an exploratory field
  report.* 55 pages. [PDF on OpenAI's site](https://cdn.openai.com/pdf/scientific-computing-in-the-age-of-agentic-ai-an-exploratory-field-report.pdf).
  No DOI, no arXiv or bioRxiv number, no journal (p. 1).
- **Version and date.** No version and no date are printed anywhere. The PDF's metadata gives
  27 July 2026 as its creation date; the latest access date in the references is 2026-07-15
  (p. 12). Letter size, typeset with LaTeX.
- **Licence.** None stated.
- **Peer review.** Not peer reviewed; no venue is named.
- **Authors.** 21. The first author (Jeremy Li) and the last author (Andrew Ho) are at OpenAI, contributed
  equally and are the corresponding authors; Suyash Shringarpure is a third OpenAI author (p. 1). The
  others are at universities and institutes (UNC, Garvan, Maryland, Helmholtz Munich/scverse, Chicago
  Booth, Harvard/Dana-Farber), at companies (Seqera, Altos Labs, NVIDIA, MinosAI, the Allen Institute
  for AI, Open Athena) or independent (p. 1). Heng Li, Philip Ewels and Rob Patro are among them (p. 1).
- **Read by:** Claude Opus 5.5, 16 December 2026. **Read in full:** all 55 pages, each opened as a
  page image and as extracted text; figures G1 and G7 were also enlarged. **In part:** nothing.
  **Not at all:** the repositories, pull requests, documentation pages and papers the report links
  to. **Not checked by a person.**
- Words per section were counted by us on the extracted text (section 8). Page numbers are the
  printed ones, which equal the PDF's page numbers.

## 2. In short

A 55-page report, led by two OpenAI authors and hosted on OpenAI's site, gathers eight case studies in
which coding agents maintained, sped up, migrated or rewrote scientific software, mostly in the life
sciences (pp. 1, 4-6). The contributors wrote up their own projects after the work was done. The
editors checked the case reports for internal consistency but "did not independently reproduce every
benchmark or validate every reported result" (p. 4). Only one case claims byte-identical output: an
in-place C optimisation of the read simulator HI.SIM, whose checks the agent built itself and whose
equality test is not described (pp. 7, 53-55). The case closest to ours, a Rust rewrite of the R
package bayesm, reaches statistical agreement (population means within 0.25 reference posterior SD),
not identity (pp. 42-43). The STAR port reaches 99.815% and 99.883% "tie-adjusted parity" on five
fields of 10,000 yeast reads (p. 21). The most useful part for us is a catalogue of agent failures. It
covers self-assessments that cannot be trusted, tests that passed but were invalid, agents calling
differences "acceptable", a faulty audit that led an agent to change correct code, and an inverted mass
matrix that passed the agreement check (pp. 5, 8, 23, 27, 34, 47). The overall message is that
verification, not writing code, is now the bottleneck, and that people moved to defining and judging
checks (pp. 3, 5, 10). The report asks rewriters to contact maintainers early and warns that cheap
rewrites fragment users (pp. 8-9). It has no funding, competing-interest, AI-writing or licence
statement (p. 13). It pre-empts "the first AI port of an R statistics package" and "an agent-made
change with byte-identical output". It contains no statistical-genetics tool, no common method, no
port to a new language with counted complete identity, no hidden test set, and no separate exact and
corrected modes.

## 3. What is claimed, with the evidence and its strength

1. **Agents can do a wide range of scientific-software work**, in six overlapping forms: maintenance,
   local optimisation, compatibility migration, faithful reimplementation, workflow redesign and new
   systems (p. 3; Fig. 1, p. 4).
   - Evidence: eight self-selected, self-reported cases (pp. 4, 10).
   - Strength: existence proofs only. "a narrow, selected cross-sectional view" (p. 10).
2. **Agents work best when the result can be checked against an external reference**: byte-identical
   output, posterior agreement, predictions of released models or existing tests (p. 3).
   - Evidence: the contributors' reflections. It is consistent across cases: the base bayesm rewrite
     against CRAN succeeded, while its extensions had no full reference and failed at first (p. 52).
   - Strength: qualitative but well illustrated.
3. **Verification is the bottleneck; people became the judges** (pp. 3, 5, 10). "In all but one
   project, human contributors concentrated their effort on the verification framework" (p. 3). The
   exception is HI.SIM (p. 5).
   - Evidence: seven cases. It is weaker than it looks. In bayesm the model was asked to check parity
     "using a suite of synthetic tests" with "fairly minimal guidance". "Essentially no human
     intervention was required to reach feature parity", though people chose the package and the
     Dubé replication (p. 42).
   - Strength: moderate. *Our reading:* the report's own count of agent-built checks is "one", but
     bayesm's base checks were largely agent-built too.
4. **Agent self-assessments are not reliable evidence of completion** (p. 5).
   - Evidence: concrete examples in B (tests that "passed" but were invalid, p. 23), C (divergences
     called "scientifically valid" or "acceptable", p. 27), D (reports of completion not accepted,
     p. 34) and G (inverted mass matrix, p. 47).
   - Strength: strong as qualitative evidence; no counts.
5. **The validation harness can itself be wrong** (p. 8).
   - Evidence: in HelixForge a downsampling artefact caused a false-positive strand-balance audit, and
     the agent then changed GPU code (pp. 8, 34). In svb, tests passed that were not valid (p. 23).
   - Strength: two clear examples.
6. **Large speed gains**:
   - RustQC: more than 60x (p. 27).
   - HelixForge: 59.6x end to end and 98.6x for editing (p. 31).
   - bayesm-rs: 2.31x to 9.51x (p. 43).
   - hifiasm: 25.1% and 14.7% shorter runtime (pp. 36-37).
   - HI.SIM: 30.97% shorter runtime (p. 54).
   - svb: 1.7 to 2.9x (p. 19).
   - Strength: all contributor-reported and not reproduced (p. 4). bayesm is documented best (tables
     G1, G2). RustQC rests on a single sample (p. 27) and HI.SIM on a short list of workloads (p. 54).
7. **Economic value**:
   - $6,000-49,000 per 1,000 attempts to reuse research software and $0.6-4.9M over 100 packages
     (p. 7).
   - 1.2-3.7 million CPU-hours a year on ENA RNA-seq (p. 9).
   - About 650 NumPy maintainer-hours, worth $49,000-98,000 (p. 9).
   - Strength: weak. The report calls them "very rough estimates" (p. 7) and illustrations of orders
     of magnitude (p. 9).
8. **Stewardship decides success.** Contact maintainers early. Cheap rewrites may "divide users
   between superficially similar tools" and leave "no one rewrite" properly validated (pp. 8-9).
   - Evidence: the approaches taken in cyvcf2, MHCflurry, FastQC and STAR (pp. 8-9, 24, 26).
   - Strength: a normative argument, well illustrated.
9. **bayesm-rs reached "feature parity with the original library"** (p. 41).
   - This conflicts with Table 1, which describes "selected Bayesian statistical models and samplers"
     with "Python and partial R interfaces" (p. 6). The text lists five samplers "among others" (p. 41).
   - Strength: the claim is wider than the tests. Four further functions were timed (Table G2,
     p. 44), but no list of covered and uncovered functions is given.

## 4. Methods in detail

**How the report was made.** The report is retrospective and was not commissioned. The projects had no
common protocol, and the contributors answered a fixed template of questions: context, scope, human
role, evidence, outcome, obstacles, lessons and links (pp. 4, 10). The editors "standardized their
organization and checked internal consistency" (p. 4). Estimates of human effort and money rest on
"contributors' qualitative judgments" (p. 10).

**Per case** (first half of the eight-case table; checks and results are in section 5):

| Case | Tool (original) | Language | Kind of work | Models and agent software named | People's role | Time spent | Who maintains it |
|---|---|---|---|---|---|---|---|
| A (pp. 14-17) | MHCflurry 2.2.0 (MHCflurry on TensorFlow/Keras) | Python to Python (TF/Keras to PyTorch); nearly 10,000 lines changed in about 130 files (p. 14) | compatibility migration | Claude Code and Codex, swapping contributor and reviewer roles; an earlier failed attempt used aider with Claude 3.5 Sonnet and o1 (pp. 14, 16) | set acceptance criteria and a small validation set; added the second agent as reviewer when numerical problems persisted (p. 15) | late January to mid-March 2026 (p. 14) | the original project (openvax), merged PR #260 (p. 17) |
| B (pp. 18-24) | rustar-aligner (STAR 2.7.11b), also svb and kuva | C/C++ (more than 20,000 lines) to Rust (p. 19) | faithful reimplementation; svb and kuva are new libraries | Claude Code (Sonnet 4.5/4.6) (p. 18) | chose architecture, libraries and testing strategy; "The decisive contribution was the verification methodology" (p. 20); allowed regressions; let the agent instrument STAR (p. 23) | not stated; one svb SIMD iteration took about an hour (p. 21) | scverse, with nf-core testing; MIT licence; STAR's author "approached to participate in an advisory capacity" (pp. 18, 22) |
| C (pp. 25-28) | RustQC (15 QC tools of nf-core/rnaseq: dupRadar, featureCounts, eight RSeQC modules, preseq, three samtools commands, Qualimap); FastQC-Rust; Trim Galore | R, C, Python, Java and others to one Rust binary | workflow redesign; FastQC-Rust and Trim Galore are 1:1 rewrites (p. 26) | none named ("coding agent", p. 26) | "domain expert, architect and validator"; built the validation infrastructure; "I did not review the implementation line by line" (p. 26) | initial work "days", output parity "a further month" (p. 26) | Seqera (seqeralabs/RustQC); Trim Galore led by its original author; FastQC gains contributed upstream (pp. 26-28) |
| D (pp. 29-35) | HelixForge (BamSurgeon pipeline of bwa-mem, Picard, samtools) | Python orchestration to CUDA C++ and htslib | new system (GPU-native) | GPT-5.5 Pro API and Codex (p. 29) | goals, sequence, acceptance criteria, acceptable failure modes; same-seed comparison harness (pp. 30, 34) | "about a month" (p. 29) | MinosAI; source "proprietary and not publicly available"; hosted service (p. 35) |
| E (pp. 36-38) | hifiasm, optimised in place | C/C++ (178,086 lines in 59 files) (p. 36) | local optimisation | GPT-5.5 (p. 36) | built the harness and the development, held-out and second held-out datasets; put profiling into the prompt; revised it against failure modes (p. 37) | not stated ("fairly hands-off", p. 38) | upstream; a PR into hifiasm's dev branch, number and merge status not given (p. 38) |
| F (pp. 39-40) | cyvcf2 build and release | Python/Cython build to scikit-build-core | maintenance | none named (p. 39) | "it was human guidance that led to the specific implementation"; external agents and people reviewed (p. 39) | not stated | the existing maintainers; PR #327 merged, v0.33.0 (p. 40) |
| G (pp. 41-52) | bayesm-rs (CRAN bayesm 3.1.7), with HART and HMC/NUTS extensions | R and C++ to Rust, with Python and partial R interfaces (pp. 6, 41) | faithful reimplementation plus new functionality | Codex with GPT-5.2 (p. 41) | chose bayesm and the Dubé replication; prompted "continue" until done; redirected priorities; "Fewer than five hours of actual engineer time" (pp. 42, 46) | engineer time under five hours; calendar time not stated | a personal GitHub repository of the OpenAI author (ajh-oai/bayesm), extensions as draft PRs #1 and #2; "post-release maintenance is expected to be limited" (p. 52) |
| H (pp. 53-55) | HI.SIM, optimised in place | C to C | local optimisation | GPT-5.2, then GPT-5.6 (p. 53) | "essentially no human intervention aside from framing the problem in the initial prompt" (p. 54) | not stated | the original repository (thegenemyers/HI.SIM); no PR or merge mentioned (p. 55) |

**Prompts.** Prompts are given only in summary:
- bayesm: check "exact parity (or statistical parity if not possible)" on synthetic tests, then
  "continue" until done (p. 42).
- HI.SIM: zero-shot, with no constraints on the kind of optimisation (pp. 53-54).
- hifiasm: profiling results plus instructions (p. 36).
- STAR: rules written into standing instructions (p. 21).

**Costs.** No API cost, token count or compute cost of the agents is reported for any case. Human
time is given only for C, D and G (above).

## 5. How equality with the original was checked

Second half of the eight-case table:

| Case | What was compared | How many, on what data | Level or tolerance | Exact result | Speed and memory gain | What went wrong |
|---|---|---|---|---|---|---|
| A | PyTorch against TensorFlow predictions: affinity, processing, presentation, percentile ranks (p. 15) | 315 allele-peptide combinations (p. 15) | "a very small error tolerance", value not given; "small relative and absolute differences" fixed in advance (pp. 15-16) | agreed (p. 15) | none for prediction; pre-release 2.3.0 multi-GPU training from about a week to about an hour on 8xA100 (p. 15) | changed defaults (padding, edge modes), true numerical differences between frameworks, porting mistakes; agent review widened the code (p. 16) |
| B | read position, CIGAR, MAPQ, NH tag, proper-pair flag against STAR 2.7.11b, same index and arguments (p. 21) | 10,000 yeast RNA-seq reads (p. 21); 396 tests | "tie-adjusted parity": random choice among equal multimappers filtered out (p. 21) | 99.815% single-end, 99.883% paired-end; 0 reads aligned by only one tool; 0 MAPQ or NH differences; suffix array of 10,862 entries byte-identical (p. 21) | not reported for alignment; index build memory cut by a factor of 3 with caps-sa, indexes byte-identical (p. 22); svb 1.7-2.9x against streamvbyte64 (p. 19) | `>=` where STAR uses `>`; long-read-only `#ifdef` blocks; stalls near 90% parity; nf-core trials found mis-bucketed counters, a +33 QUAL offset, dropped mate fields (pp. 21, 23) |
| C | nf-test snapshots of the pipeline's output files; any difference in "value, column, header or filename" surfaced (p. 26) | public data of several organisms and library types (p. 27); counts not given | none stated | "numerically equivalent and MultiQC-compatible" (p. 27) | 15 h 34 min to 14 min 54 s summed sequential task time on one 186-million-read sample; disk I/O 2.5 TB to 0.1 TB; Trim Galore 7x, FastQC-Rust 3x (p. 27) | small numerical and formatting differences called "acceptable"; agent had to be forced to fail loudly; edge cases only at scale (pp. 26-27) |
| D | not identity: accuracy against the requested mutations, compared with BamSurgeon; the agents first improved the BamSurgeon workflow into a "stable CPU reference", and whether the reported numbers use it is not said (pp. 30-31) | HG005, one 10 Mb region of chr20, 100 SNVs and 5 indels, same seeds (pp. 30-31) | none; improvement wanted | VAF error 0.076 to 0.034; INDEL VAF correlation 0.80 to 0.99; 99.7% to 100% of mutations confirmed (p. 31) | 98.6x editing, 59.6x end to end, wall clock, one H200 against a CPU worker (p. 31) | false-positive audit led to GPU code changes; edge cases skipped unless explicit; overlapping INDEL edits gave plausible wrong genomes; changes outside scope (p. 34) |
| E | read-ordering metric of non-contained reads (p. 37) | 12 Mb development, 200 Mb synthetic held-out, chr20 of HG02723 (pp. 36-37) | 100% concordance within 1e-12; "byte-level equivalence can be an overly rigorous standard for an optimization exercise" (p. 37) | output not identical: overlap counts differ in 43 of 10.77 million (p. 37) | 816.9 to 612.0 s (25.1%) synthetic; 734.8 to 626.6 s (14.7%) chr20 (pp. 36-37) | short-sighted proposals: hard-coded sizes, fewer correction rounds; gains shrank on real data (pp. 37-38) |
| F | the existing test suite and CI (pp. 39-40) | not stated | tests pass | merged and released (p. 40) | none | not specific; agent and human reviewers found "several small checks to be added" (p. 39) |
| G | population means, difference scaled by the reference posterior SD (pp. 42-43) | camera conjoint data (332 respondents, 16 tasks, 5 alternatives) at R = 100,000 and 200,000; four more functions; the Dubé et al. replication (pp. 43-44) | a scaled gap above 0.25 is a failure; "exact draw-for-draw agreement is not expected" (pp. 42-43) | largest gaps 0.177 and 0.043 (1 and 8 threads, R = 100,000), 0.237 and 0.049 (R = 200,000); all other runs "met" the criterion, values not given (pp. 43-44) | 2.31x and 2.71x on one thread, 4.35x and 9.51x on eight (Table G1); 2.48-5.83x for other functions (Table G2) | extensions wrong at first: inverted mass matrix, trajectory defect, quadratic-time update, fixed shrinkage constant (pp. 46-49); poor prioritisation; benchmarks that could not be compared (p. 46) |
| H | output files, "byte-level output equivalence" (pp. 53-54) | four workloads (50 kbp at 1,000x, 2 Mbp at 120x, *E. coli* at 80x, *S. cerevisiae* at 50x) (p. 54) | byte identity, checks built by the agent (p. 7) | claimed preserved; how many outputs, seeds or comparisons were checked is not said (pp. 53-55) | 23.72% then a further 9.5%, together 30.97% shorter runtime (sum of per-workload medians) (pp. 53-54) | none reported; one change fixed "an incorrect buffer-growth calculation" in the original (p. 54) |

**Which cases aimed at identical output, which reached it, and how strong the evidence is.**
- **HI.SIM (H): aimed at and claims byte identity.**
  - Evidence: weak in documentation. The agent built the regression checks (pp. 7, 55), and nothing
    says how many outputs were compared or how.
  - It is an in-place edit in the same language, not a port.
- **rustar-aligner (B): aimed at a "fully faithful reimplementation" with "close to identical output"
  (pp. 18, 20). "'Close enough' is not acceptable" (p. 19).**
  - Reached: identity for the suffix array and the indexes (pp. 21-22). For alignments, near-parity
    on five selected fields after removing ties (p. 21).
  - Evidence: good numbers on a very small set (10,000 yeast reads). The +33 QUAL bug, found later in
    nf-core trials, lay outside the compared fields (p. 21).
- **RustQC, FastQC-Rust and Trim Galore (C): aimed at identity.**
  - C libraries were kept "to keep outputs identical" (p. 26). FastQC-Rust and Trim Galore are
    "faithful 1:1 reimplementations aiming for exact emulation" (p. 26).
  - Reached: "numerically equivalent" (p. 27); whether that means identical is not said.
  - Evidence: no counts and no tolerance in the report. It points to a benchmark page (ref. 22, p. 12).
- **bayesm (G): asked for exact parity, accepted statistical parity** (p. 42).
  - Reached: statistical agreement within 0.25 posterior SD.
  - Evidence: good tables, but the criterion is loose. The largest base gap is 0.237 against a limit
    of 0.25 (p. 43). For HART, the seed alone moves the count of failing coefficients from 11 to 8
    (Fig. G6b, p. 49).
- **MHCflurry (A): tolerance, not identity** (p. 15). Value not given.
- **hifiasm (E): explicitly not identity** (p. 37).
- **HelixForge (D) and cyvcf2 (F): not aimed at identity.**

**Who chose the tests.**
- People, in seven of eight cases (p. 5).
- The agent, in HI.SIM (p. 7).
- In bayesm, the model built the synthetic parity suite and people added the Dubé replication (p. 42).

**Independent checks.**
- None by anyone outside each case's team; the editors reproduced nothing (p. 4).
- Within cases:
  - a second agent from another maker reviewed code (A, p. 15; F, p. 39);
  - people built held-out datasets (E, p. 37);
  - downstream pipeline trials (B, p. 21; C, p. 26);
  - simulation-based calibration and convergence diagnostics for the bayesm extensions (pp. 50-51).
- No case reports a test set hidden from the agent that wrote the code.

## 6. Benchmarks

| Case | Hardware | Threads | Sizes | Repeats | CPU or wall | Memory | Main numbers |
|---|---|---|---|---|---|---|---|
| A | 8xA100 node (training) | multi-GPU | one ensemble fit | not stated | wall | not reported | about a week to about an hour (p. 15) |
| B, svb | GitHub Actions AVX2 runner | not stated | 128-, 1,024- and 8,192-element slices | not stated | throughput | not reported | decode 2.34-2.88x, encode 2.68-2.85x (p. 21) |
| B, rustar | not stated | not stated | dual-strand human index | not stated | not stated | index build memory /3 (p. 22) | alignment speed not reported |
| C | AWS, instance not stated | not stated | one paired-end sample of about 186 million reads | one | "summed sequential task runtime" (p. 6) | disk I/O 2.5 to 0.1 TB | 15 h 34 min to 14 min 54 s (p. 27) |
| D | one H200 (eight for scaling) against a "single worker" CPU, not described | GPU against CPU | 10 Mb region | "per-run averages", number not given (p. 31) | wall | not reported | 1,609.6 to 27.0 s (p. 31); projections to genomes and cohorts (pp. 32-33) |
| E | not stated | not stated | 200 Mb synthetic; chr20 reads | not stated | wall | not reported | 25.1% and 14.7% (pp. 36-37) |
| G | "the same machine", not described (p. 43) | 1 and 8 | camera data at R = 100,000 and 200,000; four more functions | not stated; G1 shows medians | wall | not reported | Tables G1, G2 (pp. 43-44) |
| H | not stated | not stated | four workloads | median per workload | wall | "automations for ... memory measurements" built, no values (p. 55) | 30.97% (p. 54) |

**Weaknesses.**
- Almost no hardware descriptions and almost no repeat counts.
- Memory is reported only for the RustQC disk traffic and the rustar index build.
- Wall-clock times mix thread counts, and in D GPUs against CPUs. bayesm's 9.51x uses eight threads
  against single-threaded CRAN bayesm (p. 43).
- **Our reading on Table G1:** CRAN bayesm takes 3.9 times as long for twice the draws (146.4 s to
  564.4 s, p. 43). So the headline 9.51x partly reflects the original slowing more than in proportion
  to chain length, which the report does not comment on.
- **"2x-20x speedups"** (p. 41): no table in the case shows more than 9.51x (Tables G1, G2, pp. 43-44).
- **The Dubé replication's "2-3x"** (p. 43) contradicts "at least 2.31 times faster" (p. 41).
- **hifiasm** shows how gains shrink on real data: 25.1% on synthetic data, 14.7% on real data (p. 38).

## 7. Every figure and table

**Figure 1 (p. 4).**
- Shows a horizontal arrow through six shaded bands, from maintenance to new system, with the eight
  cases as labelled dots above and below. HI.SIM is labelled "byte-exact optimization".
- Built as a qualitative placement by surface affected and relation to the original behaviour; it has
  no quantities.
- Strength: one glance shows the range.
- Weakness: it shows no evidence and no process.
- **Lesson for our Figure 1:** our overview drawing should show what theirs cannot: the same checking
  process applied to every tool. That process is the original against itself, the exact mode, the
  answer key, the held-out review by another model and the default mode with counted differences.

**Table 1 (p. 6).**
- A landscape table with one row per case. Columns: contributors, case, description, problem, goal,
  how extensive, results.
- Strength: a compact summary.
- Weakness: the results column mixes incomparable measures (percent parity, fold speed-up, VAF error).
- **Lesson:** a per-tool table with fixed columns gives a comparability the report cannot offer:
  results compared, identical, CPU gain, memory gain, original version. This is the panel proposed in
  #103.

**Figure D1 (p. 31).**
- Five bar panels, BamSurgeon in red against HelixForge in blue. The panels are runtime (log axis),
  VAF error, INDEL correlation, realignment fingerprint and confirmed mutations. Each has its own
  scale and a subtitle saying whether lower or higher is better.
- Strengths: honest separate scales and clear direction labels.
- Weaknesses: no n, no error bars, one region, and a caption claim of "every measured axis".

**Figure D2 (p. 32).**
- Requested against observed VAF, two scatter panels with identity lines (r = 0.89 and 0.99; MAE 0.076
  and 0.034).
- A good diagnostic plot.

**Figures D3 and D4 (p. 33).**
- Projected whole-genome and cohort times (5.8 days, 2.3 h and 19 min; 51 years for BamSurgeon) on log
  axes.
- These are pure linear extrapolations drawn like measurements.
- **Lesson for our Figure 2:** show measured values only (#99) and mark any extrapolation.

**Figure G1 (p. 43).**
- Median wall time on a log axis for the R reference and seven cumulative Rust stages, labelled 5.48x,
  1.44x, 1.15x, 1.12x, 1.08x, 1.04x, 1.00x, 1.00x.
- **Our reading:** the caption says the multiples are "relative to the previous stage". Read off the
  enlarged axis, the bars are about 0.156, 0.041 and finally 0.029 s, so the labels are multiples of
  the final stage. The step from R to the Rust baseline alone is about 3.8x.
- This caption-figure mismatch is the kind of error that generating figures and captions from result
  files (#106) prevents.
- The idea of breaking the speed-up into stages is worth a supplementary figure for one of our tools.

**Figure G2 (p. 44).**
- Grouped bars of wall seconds for CRAN, the rewrite on one thread and on eight, at two chain lengths,
  with multiples printed.
- Strength: it shows thread counts separately, which our Figure 2 should keep doing (CPU time on one
  thread, with multi-thread as a separate series where reported, as in ldsc_fast).

**Figure G3 (p. 45).**
- Panel (a): ESS per second (82, 150, 119).
- Panel (b): the scaled gap of each population mean for HMC and NUTS against a red 0.25 tolerance line.
- Strength: speed and agreement side by side.
- **Lesson:** our agreement panel would show counts (compared and identical), not gaps, since our
  tolerance is zero.

**Figure G4 (p. 48).**
- Log-log scatter of the learned width against the true posterior variance. Every point lies on the
  "one over the variance" line, not on the "equals the variance" line.
- An excellent single-purpose diagnostic of a bug. It is a model for showing one error of an original
  in a supplement.

**Figure G5 (p. 48).**
- SBC rank histograms before (tilted) and after (flat) the trajectory fix, with a grey 99% band.

**Figure G6 (p. 49).**
- Panel (a): explained heterogeneity against the fixed shrinkage constant (0.063, 0.152, 0.272;
  original 0.214).
- Panel (b): coefficients outside 0.25 SD in each rerun (11, 10, 8, 9, 6, 9; original 0).
- Panel (b) shows incidentally that seeds alone change the count.

**Figure G7 (p. 51).**
- Eight rank histograms after correction, with 99% bands.
- On enlargement, a few bars touch or cross the band (for example the negative-binomial legacy sampler
  and the rewritten HART). The text calls the histograms "consistent with uniformity" without a formal
  test.

**Tables G1-G8 (pp. 43-50).**
- G1, G2: timings.
- G3, G4: convergence and gaps.
- G5: the rnegbin metric test.
- G6: HART runtime against basis columns, from 0.31 to 21.1 s.
- G7: before and after each correction.
- G8: diagnostics of all corrected samplers, one bulk ESS capped at 64,000.
- These are the only full tables of raw numbers in the report.

## 8. How the paper is built

- **Length.** 55 pages:
  - main text, pp. 1-10;
  - references, pp. 11-12 (33 references);
  - author contributions and acknowledgements, p. 13;
  - appendix of eight case studies, pp. 14-55.
  - The report has 12 figures (Figure 1 in the main text; D1-D4 and G1-G7 in the appendix) and 9
    tables (Table 1; G1-G8). Cases A, B, C, E, F and H have no figures.
- **Words per section** (our count, splitting the extracted text on white space, including figure
  labels and table cells, excluding page numbers):

  | Section | Pages | Words |
  |---|---|---|
  | Abstract | 1 | 274 |
  | Introduction | 2-3 | 1,215 |
  | Case Studies (overview) | 4-5 | 609 |
  | Recurring Themes | 5 | 311 |
  | Table 1 | 6 | 1,024 |
  | Discussion, opening | 7 | 460 |
  | Validation and scientific correctness remain the bottleneck | 7-8 | 555 |
  | Stewardship remains a critical aspect | 8-9 | 423 |
  | Economic value (three parts) | 9-10 | 596 |
  | Limitations | 10 | 156 |
  | Conclusion | 10 | 147 |
  | References (main) | 11-12 | 925 |
  | Author contributions, acknowledgements | 13 | 89 |
  | Case A, MHCflurry | 14-17 | 1,549 |
  | Case B, rustar-aligner, svb, kuva | 18-24 | 3,289 |
  | Case C, RustQC and others | 25-28 | 1,662 |
  | Case D, HelixForge | 29-35 | 2,655 |
  | Case E, hifiasm | 36-38 | 1,093 |
  | Case F, cyvcf2 | 39-40 | 869 |
  | Case G, bayesm | 41-52 | 4,466 |
  | Case H, HI.SIM | 53-55 | 949 |
  | **Total** | 1-55 | **23,316** |

  The main text with Table 1 is about 5,800 words; the appendix is about 16,500 (71%).
- **Abstract.** One paragraph. It ends with "collaboration and stewardship with existing maintainers
  when feasible" (p. 1).
- **Reflections.** Each case has an "Obstacles and failure modes" section and a "Lessons and
  reflections" section written by its contributors (template, p. 4). Some are in the first person
  (C, p. 25; B, svb, p. 19). The main text distils three "Recurring Themes" from them (p. 5). Case A
  quotes a co-author's earlier frustration verbatim (p. 16).
- **Availability.** Artifacts are given as links per case, mostly GitHub (pp. 17, 24, 28, 38, 40, 52,
  55). HelixForge's code is proprietary (p. 35). There is no data- or code-availability statement for
  the report itself.
- **AI use.** No statement on whether AI wrote or edited the manuscript. AI use in the projects is the
  subject, but the models are not named in C and F (pp. 26, 39).
- **Authors' parts.** "JL and AH conceived and coordinated the study and wrote the initial
  manuscript." Case reports came from 18 named authors. "All authors reviewed and edited the
  manuscript" (p. 13). Heng Li, Ian Driver and Jeremy Li are not among the case-report contributors
  listed there (p. 13), although Driver is named in case B (p. 18).
- **Peter Rossi**, bayesm's author, is listed as a contributor to case G in Table 1 (p. 6) but is not
  an author (p. 1) and is not mentioned as a contributor in case G itself (p. 41).
- **Funding and conflicts of interest.** None stated (p. 13).
  - The first, last and corresponding authors are at OpenAI (p. 1).
  - OpenAI staff wrote cases E and H and co-wrote G (with Chicago Booth), all three with OpenAI models
    (pp. 36, 41, 53).
  - Case D is a commercial product (p. 35), and Seqera staff describe Seqera's RustQC (p. 25).
  - The text contains forward-looking claims about the sponsor's models, for example "We suspect that
    newer models, such as GPT-5.6 Sol, would require significantly less intervention" (p. 46).
  - Acknowledgements: Gene Myers (hifiasm metric, HI.SIM), Nils Homer, Tim Fennell and Johan
    Henriksson (p. 13).

## 9. Limits

**Stated by the authors.**
- Retrospective, uncommissioned, no common protocol (p. 10).
- Selected cases, not representative (p. 10).
- Effort and economics from qualitative judgments (p. 10).
- Results not independently reproduced (p. 4).
- Economic estimates stylised (pp. 7, 9).

**Seen by us.**
- **Selection.** All eight projects are presented as successes. Failures appear only inside them, and
  no abandoned project is a case, except the earlier MHCflurry attempt (p. 16).
- **Conflicts of interest are undeclared** (section 8).
- **Equality is mostly weakly documented**:
  - no counts in C;
  - no method in H;
  - an unstated tolerance in A;
  - 10,000 reads in B;
  - a seed-sensitive 0.25-SD criterion in G (Fig. G6b, p. 49).
- **Internal inconsistencies.** The details are in sections 3, 6 and 7:
  - bayesm "feature parity" (p. 41) against "selected Bayesian statistical models and samplers" (p. 6);
  - the "2x-20x" claim (p. 41) against a largest tabled 9.51x (p. 43);
  - the Figure G1 caption against its bars (p. 43);
  - agent-built checks in "one" case (p. 7) against bayesm's minimal guidance (p. 42).
- **Thin benchmarks.** No hardware or repeat counts in most cases; wall clock with mixed threads and
  hardware; projections drawn as data (pp. 32-33).
- **Unverifiable case.** Case D cannot be checked by anyone outside MinosAI (p. 35).
- **No versions for the new tools.** Only the originals' versions are pinned (STAR 2.7.11b, CRAN bayesm
  3.1.7). Of the new tools only MHCflurry 2.2.0 and cyvcf2 v0.33.0 have version numbers. bayesm-rs
  has none, and the hifiasm PR has no number (pp. 17, 38, 40, 52).
- **Uneven credit to originals:**
  - cases B, C and H have no reference to the original tools' papers;
  - case B has no reference list at all;
  - case C cites only nf-core (pp. 24, 28, 55).
- **No licence information** for bayesm-rs or for the report.

## 10. What it means for us

### For each of the eleven tools

The report ports no statistical-genetics method. The nearest cases are bayesm (Bayesian statistics in
R and C++, from marketing) and cyvcf2 (a VCF reader, maintained, not ported). The connections are
therefore of method.

- **susie_fast.**
  - Like bayesm, an R statistics package ported to Rust. The difference is the level: bit-identical
    with `--exact` against susieR 0.12.35 and 0.14.2 on 2,460 regions (org profile), against bayesm's
    0.25-SD statistical parity (p. 43).
  - susie_fast's default-mode corrections are the analogue of bayesm's extensions: new behaviour with
    no full reference. The report shows that agreement checks miss errors there and that calibration
    (SBC) found them (pp. 47, 51).
  - *Our reading:* a simulation check of the corrected default mode would answer that objection.
- **cojo_fast.**
  - C++ (GCTA) to Rust, like STAR to rustar-aligner.
  - We compare GCTA 1.95.4's output files byte for byte over 4,996 runs (org profile). rustar compares
    five fields on 10,000 reads, and the +33 QUAL bug sat outside them (p. 21). Whole-file comparison
    is the difference to state.
- **coloc_fast.**
  - Bit-identical over 72,825 pairs (org profile).
  - MHCflurry's "very small error tolerance" on 315 combinations (p. 15) is the nearest Python/R
    comparison in the report. Ours has no tolerance and is about 230 times larger in count.
- **ldsc_fast.**
  - Python to Rust, byte for byte over 11.3 million LD scores (org profile).
  - Reports 6x CPU and 8.8x on four cores separately. Most of the report's cases do not say how many
    threads were used, and G's headline 9.51x compares eight threads with single-threaded CRAN bayesm
    (p. 43).
- **hyprcoloc_fast.**
  - 37,838 rows bit-identical (org profile).
  - A clean example of the "external reference" the report says agents need (p. 3).
- **mr_fast.**
  - *Our reading, from outside the report:* MR-PRESSO's test is simulation-based. Bit identity with
    MRPRESSO 1.0 (org profile) therefore requires reproducing R's random-number stream, which
    fast_core does (org profile, fast_core).
  - bayesm-rs did not attempt this: "exact draw-for-draw agreement is not expected" (p. 42).
  - *Our reading:* this is the sharpest contrast with the report's closest case and should be said in
    one sentence.
- **popkin_fast.**
  - Bit-identical to popkin 1.3.23 (org profile). The authors' own C++ popkin-suite differs in single
    precision (popkin_fast README).
  - The report's FastQC and Trim Galore stories (originals' authors leading or adopting the faster
    code, p. 26) are the models to compare with.
- **saige_fast.**
  - Its default mode adds the one pair SAIGE never compares, keeping the exact mode byte-identical
    (org profile).
  - HelixForge did the opposite: its agents first improved the BamSurgeon workflow into a "stable CPU
    reference" for the comparisons (p. 30), so the original as published is not kept as a separate
    baseline. Our separation makes both comparisons possible.
  - It has a hidden-test review (#104).
- **plink_fast.**
  - One mode, no corrections (org profile).
  - Its independent review of 0.4.0 found 215 differences in 4,224 calls (plink_fast README). That
    is the quantitative version of the report's qualitative "self-assessments did not provide
    reliable evidence" (p. 5) and of svb's tests that "passed" (p. 23).
- **pwcoco_fast.**
  - PWCoCo's README build gives undefined output (one of 16 outputs, pwcoco_fast README), so identity
    is defined against a fixed build. This parallels rustar's "tie-adjusted" parity, where STAR's
    output is partly random (p. 21).
  - It shows why our method runs the original against itself first.
  - Held-out reviews of 932 and 179 calls (org profile).
- **gemma_fast.**
  - The held-out review failed on 1 of 551 calls at first and passed after repair (gemma_fast README).
  - This is the bayesm pattern, "Neither extension was correct on the first pass" (p. 46), but caught
    by a reviewer before release.
  - Not yet released (#55, #104).

### For the main claim (#103)

**No longer new, because of this report.**
1. **An AI agent porting an R statistics package with compiled code to Rust, with large speed gains,
   checked against the original.** bayesm-rs used Codex with GPT-5.2; it is 2.31-9.51x faster and
   agrees within 0.25 posterior SD (pp. 41-44). We cannot say "first AI port of an R statistics
   package" or "first agent-written Rust port of an R package checked against it".
2. **An agent-made change to a scientific tool with byte-identical output.** HI.SIM claims a 30.97%
   shorter runtime with byte-level equivalence (pp. 53-54). We cannot say "first byte-identical
   agent-made speed-up". We can still say that it was an in-place C edit, self-checked, with an
   undescribed test.
3. **A near-faithful Rust rewrite of a major genomics tool**, including byte-identical components
   (rustar-aligner, pp. 21-22).
4. **"Verification is the bottleneck; people specify and judge"** (pp. 3, 5, 10). This is now a
   published lesson, also in rewrites.bio and Heng Li's essay (our notes). We should cite it, not
   claim it.
5. **Agent self-reports are unreliable and test harnesses can be wrong** (pp. 5, 8).
6. **Review by a second agent from another maker** (A: Claude Code and Codex alternating as writer and
   reviewer, "Adversarial pairing beats a single agent", p. 16; F, p. 39). **Held-out evaluation data
   built by people** (E, p. 37).
7. **Instrumenting the original to trace intermediates when parity stalls** (B, p. 23). This is
   exactly the port-tool rule for a first difference.
8. **Questions of stewardship, fragmentation, licensing and attribution** (pp. 8-9; also rewrites.bio
   and Heng Li).

**Still ours, relative to this report** (other notes may pre-empt parts; see vep-rs, fastVEP,
Henriksson):
1. **Complete identity, byte for byte or bit for bit, of every output, counted per tool**, for ports to
   a new language. No case in the report shows this: the closest are rustar's suffix array and indexes
   (pp. 21-22) and HI.SIM's uncounted same-language claim.
2. **A whole set: eleven statistical-genetics tools, one method.** The report's eight unrelated
   projects were not "conducted under a common protocol" (p. 10).
3. **A test set hidden from the porting agent**, made from documentation by a second model, hashed
   before the run, with the first run reported (review-port). The report has cross-agent code review
   and human-built held-out data, but no blind, pre-registered test set.
4. **Errors of the original listed, reproduced in an exact mode and corrected in a separate default
   mode with each difference counted.** The report has fixes of originals (BamSurgeon, p. 30; HI.SIM's
   buffer growth, p. 54; FastQC upstream, p. 27) but never both modes side by side.
5. **Reproducing R's random-number stream** so that simulation-based methods are identical (mr_fast).
   bayesm-rs ruled this out (p. 42).
6. **CPU time on one thread, from public scripts, with memory.** The report's cases mostly give wall
   time with mixed threads or hardware and little memory (section 6).

**The claim as proposed** ("AI-written ports of trusted tools can be shown to give the original's
results, and we show how, across a whole set of tools") still stands. *Our reading:* it should be
sharpened against this report to say "identical results, byte for byte, in every compared output".
The report's own words support the value of that standard: agents work best with "byte-identical
output" as reference (p. 3). The aggregate agreement of bayesm's HART (correlation 0.991) hid real
defects (p. 51), which is an argument for full identity over summary agreement. It must also meet the
hifiasm counter-view that byte identity "can be an overly rigorous standard for an optimization
exercise" (p. 37). Our answer is the two modes.

**Correction by the orchestrating agent** (Claude Fable 5.2, 16 December 2026). The list "Still ours" holds
only against this report. Points 4 and 5 are not ours alone: treewas-rs, a port written largely by
Claude, has an exact mode that repeats the original's errors, a separate corrected mode, a numbered list
of those errors, and R's random numbers rebuilt. See [newer-ports.md](newer-ports.md). Point 1 is shared
in part with pySusie and open-king, which report identical output for one tool each. Point 2, a set with one method,
exists in popmix for eight originals, within tolerances and not with identical output; see
[competing-tools.md](../competing-tools.md). Point 3, the hidden tests, was not found elsewhere. Point 3 holds for four of our eleven tools so far.

### For the original authors, credit, licensing, fragmentation and long-term care

What the report says:
- **Contact.** "Communication with existing maintainers should therefore begin well before a rewrite
  is ready for release" (p. 9). Rewriters must settle backwards compatibility, bug reports, licensing,
  attribution and post-release maintenance (p. 9). The conclusion repeats "early coordination with
  maintainers" (p. 10), and the abstract repeats "collaboration and stewardship with existing
  maintainers when feasible" (p. 1).
- **Practice in the cases:**
  - MHCflurry was done inside the original project (p. 8).
  - cyvcf2 patches went to the maintainers (pp. 8, 39-40).
  - STAR's author was "approached to participate in an advisory capacity" and the port found a home in
    scverse before its first near-parity version (pp. 18, 24).
  - FastQC's author "did not want the canonical project replaced", so the speed-ups went upstream
    (pp. 26-27).
  - Trim Galore was led by its own author (p. 26).
  - hifiasm got a PR into the dev branch (p. 38).
  - bayesm deliberately did not involve its author, so as not to "saddle" him with foreign code
    (p. 41). The only artifacts are draft PRs in a personal fork (p. 52), and maintenance "is expected
    to be limited" (p. 52).
  - HelixForge is closed source (p. 35).
- **Licensing.** Only B states it: "MIT-licensed to match the original" (p. 22). It is listed as a
  decision on p. 9 and is otherwise absent. *Outside the report:* CRAN lists bayesm under the GPL; a
  Rust port's licence is then a real question. The report is silent on it; to verify.
- **Credit.** Originals are cited unevenly (section 9). The acknowledgements thank Gene Myers and
  others (p. 13).
- **Too many rewrites.** Cheap rewrites may "divide users between superficially similar tools", and
  attention spread over many may mean "no one rewrite" is validated enough for real use (p. 8).
  Divergent rewrites "will fragment the community" (p. 27). *Our reading:* the report itself names at
  least four Rust QC efforts: RustQC, FastQC-Rust, riker and RastQC (pp. 10, 26).
- **Long-term care:**
  - "don't build it if you aren't prepared to support and maintain it, agents or not" (p. 24).
  - "How a tool is made matters far less than whether someone takes responsibility and maintains it"
    (p. 24).
  - cyvcf2's "Without care, the code will pass tests and may look impressive in benchmarks but is a
    net negative on the community" (p. 40).

**What it asks of people like us.**
- Contact maintainers early.
- Decide licence, attribution, compatibility, bug reporting and maintenance before release.
- Find a steward.
- Keep people as the judges of correctness and review the harness (pp. 8-10, 24).

**Where we stand.**
- Our method writes to original authors only to report silent wrong results or features that cannot
  run, approved by a maintainer. Otherwise "nothing is asked of the original's authors" (port-tool).
- The epic says "No further contact is planned as part of this work" (#107).
- This is directly against the report's main recommendation (p. 9), and reviewers who know the report
  will raise it.
- *Our reading:* the paper (#106) needs a short, explicit justification:
  - ports do not replace the originals; the exact mode keeps them interchangeable;
  - originals are cited and credited;
  - licences are checked first (port-tool);
  - errors were reported upstream (#53);
  - a named maintenance commitment.
- Whether to inform each original author before posting is a decision for people (#103), not for this
  note.

### Agent failures and wrong checks, against our safeguards

Judged from the port-tool and review-port skill texts, not from runs.

| Failure in the report | Example (page) | Our safeguard | Covered? |
|---|---|---|---|
| Agent declares itself done | D (p. 34); p. 5 | review-port: another agent and model, held-out set, first run is the result | yes |
| Tests that pass but cannot detect the error | svb (p. 23) | review-port: show the comparison fails when one byte is altered; "tests that cannot fail" is a finding | yes |
| Differences called "acceptable" | RustQC (p. 27) | exact mode has zero tolerance; port-tool "Do not loosen the comparison"; review-port flags "tolerances that hide differences" | yes |
| Silently skipped cases, edge cases bypassed | p. 8; D (p. 34) | port-tool: unported options stop with a message, "Nothing is ignored silently"; review-port flags "claims wider than tested" | yes |
| Stalls near parity; small operator errors (`>=` against `>`) | B (p. 23) | port-tool: compare intermediates with an instrumented build of the original at the first difference | yes |
| Original partly random or undefined | B ties (p. 21) | port-tool: run the original against itself before defining identity; pinned container | yes |
| Overfitting to the development data | E (pp. 37-38) | review-port: set made blind from documentation; spent sets join the development key; campaigns on public and simulated data | yes |
| Benchmarks that cannot be compared | G (p. 46) | port-tool: CPU time, one thread, fixed scripts and chart style; review-port flags "benchmark claims the scripts do not support" | yes |
| Fields outside the comparison carry the bug | B, QUAL (p. 21) | whole-file byte comparison in exact mode | yes, for exact mode |
| Harness raises a false alarm and the agent "fixes" correct code | D (pp. 8, 34) | review-port flags "keys the original did not make"; keys come from running the original | partly: a wrong comparison script could still push wrong changes |
| Agreement on summaries hides defects in new functionality | G, HART 0.991, mass matrix (pp. 47, 51) | default-mode differences are counted against exact mode | partly: counting shows *that* outputs differ, not that the correction is right; no calibration step such as SBC |
| Errors only visible in real pipelines at scale | B, C (pp. 21, 27) | public campaign and simulated data for scale (validation tiers) | partly: no downstream-pipeline integration test, except the ports used inside pwcoco_fast |
| Same model family writes and reviews | — | review-port prefers another maker "where available" | partly: depends on availability |
| Behaviour the documentation does not specify | G lesson (p. 52) | review-port builds the set from documentation and scope only | no: undocumented behaviours are covered only by the porter's own key |
| Poor prioritisation, scope creep, changes outside scope | D (p. 34), G (p. 46) | not addressed in the skills; human maintainers | no |
| Technically valid but scientifically unrealistic output | D (p. 34) | exact identity with a trusted original makes this the original's property | not applicable in exact mode; open for the default mode |

### For the benchmarks (#99, #100)

- **Report real and simulated data separately.** hifiasm's 25.1% fell to 14.7% on real reads
  (p. 38), and RustQC's edge cases appeared only at realistic scale (p. 27). HAPNEST (#100) is
  simulated, so keep the 1000 Genomes and public-data campaigns beside it.
- **Report across sizes.** bayesm's speed-up changes with chain length (2.31x to 2.71x on one thread;
  Table G1, p. 43). Our HAPNEST sizes up to 500,000 people do this.
- **Never extrapolate in the main figure** (Figs. D3, D4, p. 33).
- **State hardware, repeats, CPU against wall time and threads.** That is what the report mostly lacks.
- **Report memory.** It is the second half of our Figure 2 and almost absent from the report.

### For the freeze (#104)

- Seven of eleven tools have no hidden-test review yet (#104). The report's strongest lesson is that
  self-checks miss errors (pp. 5, 23, 47).
- plink_fast's review and gemma_fast's first-run failure are our evidence that such reviews find
  things.
- Reviews of all eleven before the paper are what makes "hidden tests by a second model" a claim, not
  an aspiration.
- Pin versions as the report does only for originals (STAR 2.7.11b, CRAN bayesm 3.1.7). We pin both
  sides.

### For the model comparison (#105)

- The report has only anecdotes about models:
  - Claude 3.5 Sonnet and o1 failing in early 2025 (p. 16);
  - "practically impossible until Opus 4.5 (or its equivalent GPT model)" (p. 16);
  - Sonnet 4.5/4.6 in B (p. 18);
  - GPT-5.5 in D and E (pp. 29, 36);
  - GPT-5.2 then GPT-5.6 in H (p. 53);
  - an untested claim about GPT-5.6 Sol (p. 46).
- No case compares agents on the same task. A controlled pilot (#105) would be new relative to this
  report.
- Case A's alternating writer and reviewer suggests a cross-model condition worth including.
- Report it cautiously: the report shows how easily model statements turn promotional.

### For the figures and the text (#103, #106)

- The report's build (short main text, long appendix of cases) is the shape we planned: about 1,100
  words of main text with a detailed supplement. Their main text alone is about 5,800 words
  (section 8).
- Our Figure 1 should show the process they lack. The per-tool count panel proposed in #103 would
  give Figure 2 what no figure of the report has (section 7).
- Generate captions and labels from result files (#106). Figure G1 shows what goes wrong otherwise.
- Write the AI-use statement the report lacks (#106).
- Declare funding and the model maker's role. Claude wrote our code, just as OpenAI staff used OpenAI
  models in three of the report's cases; reviewers will apply the same scrutiny to us.
- Cite the originals' papers in every case. The report does not (section 9).

### How to cite it

- Cite it as a non-peer-reviewed industry report: 21 authors, hosted by OpenAI, no DOI. Give the URL
  and the PDF date, 27 July 2026.
- Cite its numbers as "reported by the case authors", since the editors did not reproduce them (p. 4).
- Use it for qualitative lessons and as prior work: bayesm-rs, rustar-aligner, HI.SIM.
- Do not use it as evidence that AI ports generally reach identity.
- Do not use its economic estimates.
- Note the undeclared conflict of interest only if relevant. A neutral "an OpenAI-led field report" is
  enough.

### Objections a reviewer who knows this report would raise, and answers

1. **"bayesm-rs already did an AI Rust port of an R statistics package, and HI.SIM already showed byte
   identity. What is new?"**
   - Neither is a ported tool with counted complete identity: bayesm agrees within 0.25 posterior SD
     (p. 43); HI.SIM is a same-language C edit checked by the agent, method unstated (pp. 7, 53-55).
   - We show identity in every output for eleven tools under one method.
2. **"Identity reproduces the original's errors."**
   - By design, in the exact mode only. Corrections live in the default mode, each difference
     counted.
   - The report's bayesm extensions show why corrections need their own evidence (pp. 47-51). We
     should add a calibration or simulation check for them.
3. **"Your checks were made by the same AI; the report says self-assessments are unreliable."**
   - Keys come from running the pinned original. The held-out set is made by another model from
     documentation, hashed before the run, and the comparison is shown to fail on one altered byte
     (review-port).
   - The people's role must still be stated, as the report stresses (p. 5).
4. **"You did not talk to the original authors" (p. 9).** See above. Explain the stance, the error
   reports (#53) and the non-replacing exact mode.
5. **"More rewrites fragment the field" (p. 8).** An exact mode makes a port interchangeable and
   checkable against the original, the opposite of a divergent rewrite. A maintenance commitment is
   still needed (p. 24).
6. **"Speed-ups are contributor-reported wall time."** Ours are CPU time on one thread, from public
   scripts, on a frozen version (#99, #104).

### Sentences our paper could cite it for

- "Coding agents were most effective when the intended result could be checked against an external
  reference, such as byte-identical output" (p. 3). This supports our standard.
- "agent self-assessments did not provide reliable evidence of completion" (p. 5). This motivates
  held-out review.
- "The validation harness itself can also be a source of errors" (p. 8). This motivates the
  one-byte test.
- "apparently strong aggregate agreement can coexist with important implementation defects" (p. 51).
  This supports full-output identity.
- "exact draw-for-draw agreement is not expected" (p. 42). This is the contrast with mr_fast.
- "Communication with existing maintainers should therefore begin well before a rewrite is ready for
  release" (p. 9). We must answer it.
- "the current bottleneck remains verification and validation" (p. 10).

## 11. Open questions and what to look up next

**Open questions.**
- **How was HI.SIM's byte equivalence tested?** Which outputs, how many seeds, and were the changes
  offered to the repository (pp. 53-55)? The repository is
  [thegenemyers/HI.SIM](https://github.com/thegenemyers/HI.SIM).
- **What does RustQC's "numerically equivalent" mean** in counts and tolerance? The
  [benchmark page](https://seqeralabs.github.io/RustQC/rna/benchmark-details/) (ref. 22) may say.
- **Which bayesm functions does bayesm-rs cover, and under what licence?**
  [ajh-oai/bayesm](https://github.com/ajh-oai/bayesm), draft PRs
  [#1](https://github.com/ajh-oai/bayesm/pull/1) and [#2](https://github.com/ajh-oai/bayesm/pull/2).
- **Was the hifiasm PR merged?** See [chhylp123/hifiasm](https://github.com/chhylp123/hifiasm) (no PR
  number given).
- **Did Peter Rossi take part?** He is listed in Table 1 (p. 6) but not as an author.

**Works it cites that we should read**, with AI-made rewrites first. Not all are yet in our notes.
- **fgumi**, Homer and Fennell, Fulcrum Genomics:
  [github.com/fulcrumgenomics/fgumi](https://github.com/fulcrumgenomics/fgumi),
  [doi:10.5281/zenodo.18702470](https://doi.org/10.5281/zenodo.18702470) (ref. 27, p. 12).
- **riker**, Fennell, Rust sequencing-QC toolkit:
  [github.com/fulcrumgenomics/riker](https://github.com/fulcrumgenomics/riker) (ref. 28).
- **prokka-rs and circos-rs**, Henriksson lab:
  [prokka-rs](https://github.com/henriksson-lab/prokka-rs),
  [circos-rs](https://github.com/henriksson-lab/circos-rs) (ref. 29). The report describes this group's
  work as "semantically identical Rust rewrites" (p. 10). Compare with our Henriksson note, which found
  no equality numbers.
- **RastQC**, Huang: [doi:10.64898/2026.03.31.715630](https://doi.org/10.64898/2026.03.31.715630)
  (ref. 31). Not in our notes. fastVEP (ref. 30) is already covered.
- **rustar-aligner**: [scverse/rustar-aligner](https://github.com/scverse/rustar-aligner). Its parity
  tests and nf-core integration are the closest to our validation of any case.
- **RustQC** [seqeralabs/RustQC](https://github.com/seqeralabs/RustQC),
  **FastQC-Rust** [ewels/FastQC-Rust](https://github.com/ewels/FastQC-Rust),
  **Trim Galore** [FelixKrueger/TrimGalore](https://github.com/FelixKrueger/TrimGalore).
- **The nf-core/rnaseq 3.26.0 RustQC option**:
  [nf-co.re/rnaseq/3.26.0/docs/usage](https://nf-co.re/rnaseq/3.26.0/docs/usage/#rustqc-accelerated-post-alignment-qc-experimental)
  (ref. 23). It shows how a port is offered inside a pipeline as an experimental, reversible switch.
- **MHCflurry**: [openvax/mhcflurry](https://github.com/openvax/mhcflurry), PR #260.
- **cyvcf2**: [brentp/cyvcf2](https://github.com/brentp/cyvcf2), PR #327.
- **svb and kuva**: [Psy-Fer/svb](https://github.com/Psy-Fer/svb), [Psy-Fer/kuva](https://github.com/Psy-Fer/kuva).
- **DeepSWE**: [arXiv:2607.07946](https://doi.org/10.48550/arXiv.2607.07946) (ref. 19).
  **FrontierSWE**: [frontierswe.com/blog](https://www.frontierswe.com/blog) (ref. 20). Agent
  benchmarks, for #105.
- **Talts et al., simulation-based calibration**: [arXiv:1804.06788](https://arxiv.org/abs/1804.06788)
  (case G ref. 7). A method for checking corrected default modes of stochastic tools.
- **For the introduction's motivation:**
  - Trisovic et al. 2022, *Sci Data* (74% of R scripts fail first run, p. 7);
  - Mangul et al. 2019, *PLOS Biol* (installability of 98 omics tools, p. 7).

**Corrections to our earlier note on newer ports** (newer-ports.md, section on this report; all applied there on 16 December 2026):
- It groups the report's ports as "checked for exact or near-exact agreement". bayesm's check is
  statistical: population means within 0.25 reference posterior SD, and "exact draw-for-draw
  agreement is not expected" (pp. 42-43). RustQC is "numerically equivalent" with no count or
  tolerance (p. 27).
- The rustar numbers 99.815% and 99.883% are "tie-adjusted parity" on five fields, for single-end and
  paired-end reads respectively (pp. 6, 21), not plain agreement.
- The byte-identical project (HI.SIM) is an in-place C optimisation with agent-built checks (pp. 7,
  53-55), not a port.
- "in all but one project people built and judged the checks (pp. 3, 7–8)" matches the report.
  However, the report's own bayesm case had the model build its parity tests with "Essentially no
  human intervention" (p. 42). The clearest source is p. 5.
- FastQC: the Rust rewrite was released first and the speed-up was then brought upstream; the
  approach was "two-pronged" (pp. 8, 26-27), not one instead of the other.
- Case C runs to p. 28 (its artifacts), not p. 27.
- The date 27 July 2026 comes from the PDF metadata; no date is printed.
- Heng Li is an author, but contributed no case report (p. 13).

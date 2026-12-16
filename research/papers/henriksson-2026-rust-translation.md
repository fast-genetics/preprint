# Henriksson 2026: AI translation of bioinformatics software to Rust, guided by static analysis

## 1. Header

**Reference.** Henriksson J. *Static analysis-guided agentic AI translation enables Rust as a
full stack bioinformatics language.* arXiv:2608.13029v1 [q-bio.GN], 2026.
Link built from the identifier, not opened: https://arxiv.org/abs/2608.13029v1

* **Author.** One author, Johan Henriksson, Umeå University (Department of Molecular Biology,
  Umeå Centre for Microbial Research, Integrated Science Lab, SciLifeLab) (p. 1).
* **Version and date.** Version 1. The PDF prints no date and no arXiv stamp. Our reading:
  the identifier 2608.x points to August 2026. The Bascet paper cites it as "arXiv
  [q-bio.GN] (2026)" (Bascet ref. 55; Bascet supplement ref. 41).
* **Licence.** Not stated in the PDF.
* **Peer review.** None. It is a preprint.
* **Companion paper.** The showcase software, Bascet, has its own preprint (Gourlé et al.,
  bioRxiv 10.1101/2025.06.20.660799 v2). See the separate note `henriksson-bascet-zorn.md`.
* **Read by:** Claude Opus 5.5 (claude-opus-5-5), 2026-12-16. Read in full: all 30 pages,
  as text and as page images, including Table 1 (p. 19) and the whole guide with its prompts
  (pp. 20–30). Figure 2 was also zoomed and every bar value transcribed. Not read: the
  repositories, the benchmark data repository and the crates (no web access was used).
  Not checked by a person.

**Where the five set questions are answered.** (1) Is equality with the original shown, and
what does Figure 2 rest on: section 5 and section 6. (2) Errors that remained, audits that
missed errors, tests written by AI, biased benchmarks, p-values: section 9.1. (3) Which
packages touch statistical genetics or our tools' foundations, and the full list of
packages: section 10.1. (4) The prompts against our `port-tool` skill: section 10.3.
(5) Cost, time, models and people: section 4.1.

## 2. In short

The paper reports that one researcher, using Codex (GPT-5.4 and GPT-5.5) and Claude Code
(Opus 4.7) over 11 weeks, translated about 35 bioinformatics packages and libraries into
Rust (p. 3, p. 9, Table 1 on p. 19). Most were C, C++, Java, Perl or Python tools for
sequencing, imaging and compression. The method is a set of prompts (pp. 20–30) and three
home-made checking tools: a call-graph and complexity comparator (CCC), a hasher of each
function's inputs and outputs (tracehash), and a lock-stepped debugger pair (gdbtv)
(pp. 6–7, Fig. 1). The core rule is one original function to one Rust function, so that the
translation can be audited (pp. 3–4). The paper asks for "identical output" in its main
prompt (p. 21) but reports no equality result: no count of runs compared, no level
(bytes, bits or a tolerance), and no result for any single package. Figure 2 gives speed
and memory ratios for 30 packages, which the caption calls "best-effort" and
"qualitative", from benchmarks chosen by the AI agents and run on one machine (pp. 8–9).
The author says plainly that translation bugs are still expected (p. 9), that audits and the
checking tools did not remove all errors (pp. 7–8), that AI-written tests are largely
insufficient (p. 13), that Claude often wrote biased benchmarks (p. 8), and that some
p-values came out different from the original's (p. 12). The showcase is Bascet, which now
uses translated BWA-MEM2, Kraken2, SKESA, STAR and others; the size, build-time and speed
gains claimed for it in the abstract are not shown in this paper or in Bascet's own preprint
(p. 1, p. 11, p. 12; see the Bascet note). Our reading: this is the closest published work
to ours and the one a reviewer will name first. It shows that large-scale AI translation is
possible, but it does not show that the translations give the original's results, which is
exactly what we claim and can show.

## 3. Claims, with evidence and strength

| Claim (place) | Evidence in the paper | Strength |
|---|---|---|
| Agentic AI plus static analysis can translate legacy bioinformatics code to Rust (abstract, p. 1) | 35 packages listed (Table 1, p. 19); 30 benchmarked (Fig. 2, p. 9) | Shown that code was produced and runs; not shown that it is correct |
| About 40 attempts, 35 packages "tested, benchmarked" and ready for early adopters; bugs still expected (p. 9) | No test results reported; 7 of the 35 in Table 1 are absent from Fig. 2 | Weak for "tested"; candid about bugs |
| Bascet size reduced ~80x, build time ~10x, key steps >3x faster (abstract, p. 1) | Size: one sentence, "200mb - 80x smaller than the original container" (p. 11). Build: "from 20min to about 1-2 min" (p. 11), i.e. 10–20x. Speed: SKESA and GECCO over 3x faster after integration, "benchmarks part of manuscript in preparation" (p. 12) | Not shown. No numbers, method or data for any of the three in this paper; Bascet's own preprint has none either (Bascet note) |
| Bascet is the only single-cell pipeline that runs on native Windows without a container (abstract; p. 11 says "first single-cell toolkit") | Assertion only (p. 11) | Unsupported; also "only" (p. 1) against "first" (p. 11) |
| Rust translations match or beat the originals' speed in most cases (p. 10, Discussion p. 13) | Fig. 2a: 20 of 30 above 1.0x, 1 at 1.00x, 9 below; caption says qualitative | Weak, by the author's own caption |
| Memory can be reduced (p. 13) | Fig. 2b: 19 of 28 below 1.0, 1 at 1.00, 8 above | Weak, same reasons |
| Tools CCC, tracehash, gdbtv help find translation errors (pp. 6–7) | Fig. 1 shows toy examples, not results; agents used CCC and tracehash on their own, never gdbtv (p. 7); tools "insufficient to remove all translation errors" (p. 7) | Descriptive; no measurement of benefit |
| Translation removes the need for Conda and containers (p. 11) | Narrative of Bascet's problems (p. 11; also Bascet p. 30) | Plausible, not measured |
| Floating-point errors were resolved (p. 13) | No data; p. 12 says p-values differed during validation; SIMD had to be left out (p. 13) | Unsupported and in tension with p. 9 ("bugs still expected") |
| At least three bugs were found in the original programs (p. 13) | Kinds named (broken dependency, use-after-free, unhandled corner case); programs not named | Anecdotal |
| Large-scale refactoring is now possible "at a limited budget" (p. 1) | Three subscriptions over 8–11 weeks (p. 3); no money amounts | Plausible, not quantified |

## 4. Methods in detail

### 4.1 Models, time, cost and the people's part (set question 5)

* **Models.** At the start, mainly Claude Code with Opus 4.7. Then Codex (20% GPT-5.4, 80%
  GPT-5.5) became the primary choice, "especially during the early critical stages". At the
  time of writing GPT-5.5 in Codex is the default and Claude is used for difficult problems
  and for all graphical-interface work, from screenshots of the original (p. 3). The author
  warns the study is not a comparison of models, because versions changed during the work
  (p. 3). The guide says the author could not make Claude follow the prompts and advises
  not to use Claude for the early stages (p. 20). Claude was used to resolve problems Codex
  could not, for optimisation (p. 4), for debugging with `/loop`, and to save tokens in the
  debug phase (p. 28). Codex was found more conservative, better at fixing, and to raise
  fewer false alarms in audits (p. 4, p. 7); it is less inclined to start parallel
  sub-agents without being told (p. 9).
* **Time.** 11 weeks in all (p. 3). Examples: jpegxr (C++, 31,000 lines) took 10 hours and
  15 million tokens in Codex for a first, non-idiomatic translation, then about 8 hours of
  Claude and 40 minutes of Codex (700,000 tokens) to make it idiomatic (p. 5); with the
  latest prompts it was "translated and verified" in under 20 hours (p. 9). BWA-MEM2 took
  weeks, mostly validation and optimisation (p. 9). A parallel Codex audit of VTK took about
  4 days (p. 8). Updating the openslide and minibwa translations to newer upstream versions
  took less than an hour (p. 14).
* **Cost.** One Claude Max 20x subscription for 11 weeks and two Codex Pro subscriptions for
  8 weeks, with up to about 90% of each plan's limit used (p. 3). No money amounts and no
  total token counts are given.
* **People.** One author directed all work. Human parts named in the paper: writing and
  choosing prompts (pp. 3, 20–30); "some degree of user input" in choosing benchmarks
  (p. 8); manual reminders when progress stalled (p. 6); manual audit of code that leaks
  memory on purpose (p. 10); checking the high-level API and README by hand (p. 27); writing
  the whole text, with no AI editing (p. 8); polishing AI-drafted figures in Inkscape
  (p. 8). Users sent bug reports and test data, and Heng Li is thanked for "testing, input
  and benchmarking" (p. 15). Nobody independent of the author is reported to have checked
  any translation.

### 4.2 Choice of targets

Three groups (p. 3): microbial and sequencing tools upstream of Bascet; imaging and spatial
omics software; and upstream libraries, mainly compression and file formats. About 40
were attempted (p. 9). Two attempts at BLAST failed because of build-time code generation,
mixed C and C++, the preprocessor and templates (p. 10).

### 4.3 The translation rules

The principles used "for all later translations (the majority)" (pp. 3–4): each original
function becomes one Rust function; no extra functions; the logic of each function is kept;
the file and directory layout follow the original; first a scaffold of empty stubs for every
function and structure, with names mapped to Rust style. The stated purpose is a
conservative translation that can be audited later (p. 4). Constructors and destructors
were exempted (p. 7).

Seven idealised steps (p. 4): (1) static analysis and scaffold; (2) complete translation;
(3) tests on synthetic data, compared with the original's output; (4) tests on real data,
compared with the original's output; (5) benchmarking and speed-up; (6) clean-up specific
to the source language; (7) idiomatic Rust interface and optional features.

Translated C comes out as non-idiomatic, unsafe Rust that calls the C library directly; a
separate pass makes it idiomatic without losing speed or memory (p. 4, p. 10, pp. 29–30).

### 4.4 Errors seen in plain AI translation (p. 5)

The author lists the errors that made the checking tools necessary: comparisons swapped
(a<b written as b>a) and branches reordered; wrong variable types, causing overflow; changed
order of operations, giving different floating-point answers; algorithms replaced by naive
ones; a similar but wrong function called; helper functions added that lead to designs that
cannot be extended; SIMD (vector instructions) left out. Prompts asking for a word-for-word
translation were "ineffective for Claude, and mostly insufficient for Codex" (p. 5).

### 4.5 The checking tools (pp. 6–7, Fig. 1, Table 1)

All three were written with Claude ("vibe coded") and parse code with Tree-sitter (p. 6).

* **CCC (code complexity comparator)** compares the call graph of the original and the
  translation, and for each function the types, constants and strings, cyclomatic
  complexity (number of independent paths) and logical expressions. It needs a mapping
  file between original and Rust names, written by the AI or guessed (p. 6). The guide also
  uses a count of binary operations per function to flag simplified maths (p. 23).
* **tracehash** records a hash of each function's inputs and outputs and the number of
  calls, in both programs, so the first function whose output differs can be found; it
  assumes pure functions and can also write unhashed values (p. 6).
* **gdbtv** runs the two programs side by side in two debuggers and stops at the first
  differing argument, akin to a bisimulation check (p. 7). Neither Claude nor Codex used it
  without being told (p. 7).

Agents used CCC and tracehash on their own once told where they were (p. 7). Translation
ran bottom-up along CCC's call graph with parallel agents (p. 7).

### 4.6 Audits (pp. 7–8, p. 28)

Agents miss problems in large code bases unless audits are systematic. The prompt keeps a
file `TOAUDIT.md` with one checkbox per source file; each file must pass two audits in a row
with no complaint, checking that every original function has one Rust function and that no
logic was dropped (p. 7, p. 28).

### 4.7 Benchmarking method (p. 8)

All benchmarks were chosen by Claude or Codex, with some steering by the author. Prompts
were like "Compare speed, RSS, parity to original code on realistic data", "Test on larger
real data", "Test on 100M reads", "ensure that the comparison is fair", and warm up the Java
virtual machine first. Final runs were made with Codex because Claude "frequently
generated biased benchmarks". One machine: Intel Xeon Gold 6138 at 2.00 GHz with 192 GB
RAM; various thread counts and input sizes; real data for most final runs (p. 8).

### 4.8 AI in writing the paper (p. 8)

A section of its own: Codex computed three numbers quoted in the text (61 microbial tools;
about 2,000–3,500 transitive dependencies; 700,098 lines of Rust in the benchmarked
repositories), and the prompts are given. Figures were drafted by Claude and finished in
Inkscape. The text was not edited by AI (p. 8).

## 5. How equality with the original was checked (set question 1)

**Short answer: for none of the packages is equality with the original reported.** What
the paper says, and where:

* **Intended check.** Steps 3 and 4 of the method compare the translation's output with
  the original's, on synthetic and then real data (p. 4). The main prompt asks for a
  "faithful (identical output)" translation and to prioritise real data in tests (p. 21).
  One benchmark prompt asks for "parity to original code on realistic data" (p. 8).
* **What is reported.** Nothing measured. There is no table or figure of comparisons; no
  number of runs, inputs or options compared; no statement of what "identical" means
  (files byte for byte, numbers bit for bit, or within a tolerance); no list of data sets;
  no per-package pass or fail; no statement of which program versions were compared. Table 1
  (p. 19) gives only names, links and citations. The word "verified" is used once, for
  jpegxr, with no detail (p. 9).
* **What is admitted.** Bugs are "still expected to be present" (p. 9); the checking tools
  and systematic audits did not remove all errors, which surfaced on real data (pp. 7–8);
  p-values differed "to some degree" from the original's during validation (p. 12); in
  forks, the README should say that "behavior can be expected to deviate" (p. 26).
* **Who chose the tests.** The AI agents wrote the tests and chose the benchmark data, with
  the author steering (p. 8, p. 20, p. 23). No held-out tests and no independent checker are
  mentioned anywhere.
* **Deliberate differences.** Where speed would change floating-point results (SIMD),
  speed was given up (p. 13). Some translations keep higher memory use to stay faithful
  (p. 10). In Bascet, Kraken2's per-read output was made optional in the translation (Bascet
  p. 32, PDF page), so the translated program does not by default write what the original
  writes.
* **Independent check.** The only outside party named is Heng Li, for "testing, input and
  benchmarking" (p. 15); what he tested is not said.

Our reading: "tested" in this paper means that the author and the agents compared outputs
during development until they were satisfied, not that a reader can see the result. The
repositories may hold tests and README benchmarks (the guide asks for a speed and memory
ratio in each README, p. 26), but the paper does not summarise them and we did not open
them.

**What Figure 2 rests on.** One machine (p. 8); benchmarks picked by the agents, different
for each package (caption, p. 9); final runs by Codex (p. 8); "various" thread counts and
input sizes, not reported per package (p. 8); no number of repeats, no spread, no statement
whether time is CPU or wall time; data said to be in a public repository
(github.com/henriksson-lab/paper_rust_translation1, p. 14) and a file `benchmarks.csv`
listing the repositories (p. 8, which calls the benchmark figure "Figure 1"; it is
Figure 2). The figure shows speed and memory only; it carries no information on
correctness, although the author says the benchmarks' main purpose was regression, "to
check if algorithms have not been translated properly" (p. 8).

## 6. Benchmarks

* **Hardware.** Intel Xeon Gold 6138, 2.00 GHz, 192 GB RAM (p. 8). One machine.
* **Threads.** Varied; not given per package (p. 8). The guide asks to test with 1 thread
  and with 20–40 or more (p. 25).
* **Sizes and data.** Varied; real data "for most" final runs; examples of prompts ask for
  100 million reads (p. 8). Not given per package.
* **Repeats, spread.** Not stated.
* **CPU or wall time.** Not stated. Speed is "x original" (Fig. 2a).
* **Memory.** Peak resident memory (RSS) as Rust divided by original (Fig. 2b).
* **Numbers (Fig. 2a, speed, 30 packages, bars capped at 10x).** bioformats 44.43;
  openslide 9.34; circos 7.43; deconwolf 3.32; hdf5 2.69; hmmer 2.60; vireoSNP 2.15; star
  1.78; prodigal 1.56; cellsnp-lite 1.50; fast_matrix_market 1.41; fastqc 1.40; minibwa
  1.31; bwa-mem2 1.31; diamond 1.25; crfsuite 1.22; minimap2 1.15; lz4 1.10; kraken2 1.06;
  skesa 1.03; htslib 1.00; zstd 0.98; muscle 0.98; clic 0.94; liblbfgs 0.92; blosc2 0.90;
  libsais 0.82; gecco 0.81; vtk 0.77; mdbtools 0.59. Our count: 20 faster, 1 equal, 9
  slower; our median about 1.24x.
* **Numbers (Fig. 2b, peak memory ratio, 28 packages; no bar for bwa-mem2 or liblbfgs).**
  clic 1.61; hmmer 1.60; deconwolf 1.48; lz4 1.39; blosc2 1.31; zstd 1.15; libsais 1.14;
  cellsnp-lite 1.10; skesa 1.00; prodigal 0.98; minimap2 0.97; minibwa 0.96; circos 0.96;
  crfsuite 0.95; mdbtools 0.88; gecco 0.79; diamond 0.69; vireoSNP 0.67; hdf5 0.64;
  fast_matrix_market 0.64; muscle 0.61; openslide 0.59; star 0.51; htslib 0.44; kraken2
  0.26; fastqc 0.18; bioformats 0.15; vtk 0.13. Our count: 19 lower, 1 equal, 8 higher; our
  median about 0.92.
* **The author's reading** (p. 10): C and C++ needed the most work to reach parity (SKESA,
  compression libraries); Python and R packages that call C or C++ gain case by case; Java
  gains most but "is not strictly comparable" because of the virtual machine's warm-up;
  several Rust versions use more memory, left as is to stay faithful and safe.
* **Weaknesses.** Benchmarks chosen and run by AI (p. 8), with the author reporting bias by
  one of the two models; a different benchmark per package (caption, p. 9); no repeats or
  spread; no CPU/wall distinction; thread counts and sizes unreported; the biggest gain
  (bioformats, 44x, Java) is the one the author calls not strictly comparable (p. 10).
  Our reading: the speed-ups are modest for C and C++ (median near 1x), which fits our own
  rule that tools already tuned for speed by specialists are poor targets (port-tool skill,
  "Choose the target": PLINK, bcftools, REGENIE). Translation alone did not make htslib,
  zstd, lz4, blosc2 or libsais faster.

## 7. Every figure and table

**Figure 1 (p. 6), "Development of static analysis support tools".** Four schematic panels:
(a) CCC call-graph comparison, original against Rust, an extra edge marked "extra in Rust"
and a missing one "missing in Rust"; (b) CCC complexity comparison, cyclomatic complexity 3
against 2, one branch missing; (c) a tracehash table of function, input hash and output
hash, with one output mismatch in a function `score_pair`; (d) gdbtv, two lock-stepped
debuggers stopping at an argument that differs (gap 4 against 5). Built as vector graphics
drafted by Claude and finished in Inkscape (p. 8). Good: clear, one idea per panel, red for
the difference. Bad: toy examples only; no real case and no measurement of how often each
tool caught an error. Lesson for our Figure 1 (overview drawing): a four-panel schematic of
the checking chain works; show a real example (a real first difference found and fixed)
rather than an invented one.

**Figure 2 (p. 9), "Best-effort estimates" of speed (a) and memory (b).** Two horizontal bar
charts, sorted, coloured by source language (C, C++, Java, Perl, Python), a dashed line at
1.0, value printed at each bar end; speed bars capped at 10x (bioformats 44.43 marked). Built
from the AI-run benchmarks (p. 8). Good: every value printed; sorted; language colouring
shows where gains come from. Bad: panel (a) is "higher is better" and panel (b) "lower is
better", so the eye reads them in opposite directions; two packages missing from (b); no
repeats, no CPU/wall, no data sizes; the caption itself says the values are qualitative.
Lessons for our Figure 2 (speed and memory): use one direction for both (for example "times
less CPU time" and "times less peak memory"), one measurement protocol for all tools, state
threads and machine in the caption, and add what this figure lacks: a correctness panel
(runs compared, runs identical, per tool), as proposed in issue #103.

**Figure 3 (p. 12).** (a) "Traditional packaging", a Docker container holding Linux, a Conda
environment and Bascet, against "Translation enabled Cargo packaging", one static binary;
(b) timelines of load program, load database, parse input, process, store output, for
"typical software", "naive use" (everything repeated per call) and "as crate" (loading done
once). Schematic, no numbers. Good: makes the argument for library-level reuse in one
glance. Lesson: if our overview drawing argues that batch modes save repeated work, a
timeline like panel (b) says it quickly.

**Table 1 (p. 19), "Developed static analysis software, and translated software".** Two
columns, category and linked name with citation. Static tools: CCC, Tracehash-rs, gdbtv.
Translated, 35 in five groups (full list in section 10.1). No column for original version,
source language, size, validation, data, status or result. Contradictions: blast-rs is
listed although p. 10 says both BLAST attempts failed; minibwa-rs and mdbtools-pure-rs are
in Fig. 2 but not in Table 1; blast-rs, prokka-rs, ncbi-amrfinderplus-rs, micromanager-rs,
itk-rs, cellpose-rs and YOLOv11-rs are in Table 1 but not in Fig. 2, although p. 9 calls all
35 "tested, benchmarked"; jpegxr, the worked example (pp. 4–5, 9), is in neither. Lesson for
our supplement: a per-tool table with original version, our version, runs compared, runs
identical and where the evidence lives would answer what this table cannot.

## 8. How the paper is built

* **Length.** 30 pages: main text pp. 1–15, references pp. 16–18 (54 references; refs
  32–54 are cited only from Table 1), Supplemental Material p. 19 (Table 1), and the guide
  pp. 20–30.
* **Words per section** (counted with `wc -w` on the extracted text, which includes page
  numbers, so about ±3%): abstract 181; Introduction 679; Materials and Methods 2,298
  (including the Fig. 1 caption and quoted prompts); Results 1,801 (including the Fig. 2
  and 3 captions); Discussion 892; Code availability 37; Competing interests 9;
  Acknowledgements 75; References 1,068; Table 1 97; Guide 3,660. Main text, Introduction to
  Discussion, about 5,670 words.
* **Order.** Introduction, then Materials and Methods before Results (pp. 3–8), then Results
  (pp. 9–13) and Discussion (pp. 13–14). Results has four headed parts: translation is
  possible for most but not all software (p. 9, which also holds the paragraphs on C code
  and on BLAST, p. 10); translation removes the need for Conda and containers and increases
  portability (p. 11); performance improves mainly for linked libraries (pp. 11–12);
  floating-point handling is hazardous (p. 12).
* **Abstract.** One paragraph, no numbers except the three Bascet gains (p. 1).
* **Main against supplement.** The main text argues and gives the summary figure; the
  supplement is the operational part: the tools table and an 11-page practical guide with
  all prompts in blue, notes in black and warnings in red (pp. 20–30).
* **Availability.** Each package and tool in its own repository (Table 1); benchmark data
  in github.com/henriksson-lab/paper_rust_translation1; updates in
  github.com/henriksson-lab/rustification (p. 14). No archive with a DOI, no versions or
  commits for the packages in this paper. (The Bascet supplement gives crate versions for
  seven of them; see the Bascet note.)
* **AI use statement.** A Methods section of its own (p. 8, see 4.8).
* **Authors' parts.** Single author; no contribution statement. "The authors declare no
  conflict of interest" (p. 15), plural for one author.
* **Funding.** Swedish Research Council 2024-03952 and 2024-06085; Swedish Foundation for
  Strategic Research ITM24-0035; Swedish Cancer Society 23 3102 Pj; computing at HPC2N
  (p. 15).

## 9. Limits

### 9.1 Stated by the author (set question 2, with exact places)

* **Errors that remained.** "translation bugs are still expected to be present but we
  already use the code in production" (p. 9). The checking tools "turned out insufficient
  to remove all translation errors" (p. 7). Translation introducing bugs "does happen, and
  a new cycle of software testing will be required" (p. 13). Both models added code that
  deliberately "forgets" memory (a leak), so a manual audit is still needed (p. 10). The
  guide warns that Codex may make up for an error in one function by adding errors in
  another (p. 24), that the one-to-one mapping "tends to glide" (p. 24), and that
  "The LLM is very fallible" (p. 27).
* **Audits that missed errors.** Agents "may also miss problems during one audit session"
  (p. 7). The four-day systematic Codex audit of VTK "did not remove all errors, as revealed
  by testing on real data" (p. 8). Hence the rule of two clean audits in a row per file
  (p. 7, p. 28).
* **Tests written by AI.** "the tests generated by agentic AIs are largely insufficient"
  (p. 13); real data is essential (p. 13). The guide: the model adds many tests "of limited
  value" (p. 20); asking what is left to do can yield a flood of trivial tests, and a test
  that repeats real data ten times is a bad test (p. 23).
* **Biased benchmarks.** All benchmarks were chosen by Claude or Codex; "Codex was used for
  the final benchmarking of each program as Claude frequently generated biased benchmarks"
  (p. 8). Single benchmarks "should not be interpreted as definite" (p. 8); Figure 2 "must
  be interpreted qualitatively" (caption, p. 9). The kind of bias is not described.
* **P-values not reproduced exactly.** Precise floating point plus imprecise translation
  gave "p-values differing to some degree from the original code" (p. 12); the small
  differences grew into different orders of result lists (for example gene lists) and
  results dropped or kept at p-value cut-offs (p. 12). HMMER is named as especially hard
  (p. 12); the packages with differing p-values are not named. The text then states that
  all floating-point errors "are resolved in the translation", at the cost of leaving out
  SIMD (p. 13). The Discussion returns to "the challenges in precise p-value reproduction",
  worse on GPUs, and suggests moving away from p-value cut-offs (p. 14; the sentence is
  garbled in the source).
* **Other stated limits.** Prompts may carry assumptions from the author's own workspace
  and need independent testing (p. 3); not a model comparison (p. 3); metaprogramming
  (BLAST, C++ templates) defeats the one-to-one rule (pp. 10–11); idiomatic Rust can cost
  memory (p. 13); supply-chain risk when updating (p. 14).

### 9.2 Seen by us

* No equality result of any kind, for any package (section 5).
* No held-out tests and no reviewer independent of the author and his agents.
* Benchmarks heterogeneous, AI-chosen, unrepeated, on one machine (section 6).
* Inconsistencies: 35 "tested, benchmarked" (p. 9) against 30 in Fig. 2a and 28 in Fig. 2b;
  blast-rs in Table 1 against "neither resulted in a useful product" (p. 10); Fig. 2
  packages not in Table 1 (minibwa, mdbtools); "Figure 1" for the benchmark figure (p. 8);
  "only" (p. 1) against "first" (p. 11) for Windows; build time "~10x" (p. 1) against
  "20min to about 1-2 min" (p. 11); floating-point operations called "not commutative" with
  an example of associativity (p. 12); "All floating point errors are resolved" (p. 13)
  against p-value differences (p. 12) and expected bugs (p. 9); "The authors" for one author
  (p. 15).
* The abstract's three Bascet numbers are not supported in the paper, and the ">3x" is
  deferred to a "manuscript in preparation" (p. 12) although the Bascet preprint it cites
  already exists and does not contain it (Bascet note).
* Our reading: the one-to-one rule makes audit possible but is a means, not a proof; the
  paper never reports what audits or tracehash found, how many errors, or how many remained
  at the end.

## 10. What it means for us

### 10.1 Table 1 and our tools (set question 3)

**All 35 translated packages in Table 1 (p. 19).**
Alignment, search, multiple alignment: blast-rs, diamond-rs, bwa-mem2-pure-rs,
minimap2-pure-rs, star-rs, muscle-rs, hmmer-pure-rs.
Annotation, variants, assembly, quality control: kraken2-pure-rs, prodigal-rs, prokka-rs,
gecco-rs, skesa-rs, vireoSNP-rs, cellsnp-lite-rs, fastqc-compliant-rs,
ncbi-amrfinderplus-rs.
Visualisation and file or image input/output: circos-rs, bioformats-rs, htslib-rs,
vtk-pure-rs, openslide-pure-rs.
Microscopy, electron microscopy, machine learning: micromanager-rs, clic-rs, itk-rs,
cellpose-rs, deconwolf-rs, YOLOv11-rs.
Compression, formats, numerics, machine-learning primitives: hdf5-pure-rs, blosc2-pure-rs,
lz4-pure-rs, zstd-pure-rs, libsais-rs, fast_matrix_market-rs, crfsuite-compliant-rs,
liblbfgs-compliant-rs.
Also in Fig. 2 only: minibwa-rs, mdbtools-pure-rs. Static tools: CCC, Tracehash-rs, gdbtv.

**Which touch statistical genetics or what our eleven tools build on.**

* **htslib-rs** is the one direct overlap: HTSlib is the C library behind samtools,
  bcftools and tabix (BGZF compression, tabix and CSI indexes, VCF/BCF). Fig. 2: speed
  1.00x, memory 0.44x. Our tools read bgzip-compressed, tabix-indexed tables (coloc_fast;
  cojo_fast's batch mode and susie_fast's pipeline, which take their tabix reader from
  `fast_core`), and
  saige_fast reads bgzip VCF with a `.csi` index with its own code and links no htslib
  (saige_fast README, input formats). The paper does not say which parts of htslib were
  translated or how they were checked.
* **zstd-pure-rs** (speed 0.98x, memory 1.15x): saige_fast reads BGEN layout 2 compressed
  with zlib or zstd (saige_fast README, input formats).
* **vireoSNP-rs and cellsnp-lite-rs**: genotype-based demultiplexing of pooled single-cell
  data and SNP pile-up per cell. Genetics, but not statistical genetics of populations; no
  overlap with our tools.
* **liblbfgs-compliant-rs** (an L-BFGS optimiser) and **fast_matrix_market-rs** (sparse
  matrix files) are numerical; none of our README excerpts names them.
* **None** of the 35 touches PLINK, BLAS or LAPACK, GSL, the R runtime, GCTA, SAIGE, GEMMA,
  LDSC or any R or Python statistics package used by our tools. No regression, mixed model,
  fine-mapping or colocalisation method is among them.

### 10.2 Tool by tool

* **susie_fast** (susieR, R): no overlap. Lesson from p. 12: the p-value and ordering
  problems the paper could not fully avoid are the ones our bit-identity claim says we did
  avoid; say how (summation order, R's long-double sums, glibc maths through `fast_core`).
* **cojo_fast** (GCTA-COJO, C++): no overlap. We reproduce even the original's error
  messages (README: 222 runs where GCTA stops, cojo_fast stops with the same message);
  nothing like this in Henriksson.
* **coloc_fast** (coloc, R): reads bgzip and tabix tables; htslib-rs is the only related
  package, and we do not use it.
* **ldsc_fast** (LDSC, Python with NumPy, SciPy, pandas): Henriksson translated Python
  packages (vireoSNP, gecco, cellpose, YOLOv11) without equality results; his guide's advice
  to establish the input data types first when translating Python or R (p. 21) matches
  our practice of following NumPy's and pandas' own arithmetic.
* **hyprcoloc_fast** (hyprcoloc, R): no overlap.
* **mr_fast** (TwoSampleMR, MR-PRESSO, PLINK 1.9 clumping): PLINK is not in Henriksson's set.
* **popkin_fast** (popkin, R): the guide's audit of f32 against f64 types (p. 23) is the same
  issue as the single-precision popkin-suite differences our README reports (0.023 at
  20,000 simulated people): a change of float width changes results.
* **saige_fast** (SAIGE, C++ and R): closest overlap through htslib-rs and zstd-pure-rs (file
  readers), but our readers are our own and checked against SAIGE's behaviour.
* **plink_fast** (PLINK 1.9 and 2 LD work): not in Henriksson's set. His C and C++ results
  (median near 1x for libraries tuned for speed) support our rule that a whole-PLINK
  translation is a poor target, and that gains come from batching many runs.
* **pwcoco_fast** (PWCoCo, C++): no overlap.
* **gemma_fast** (GEMMA, C++ with OpenBLAS, LAPACK, GSL): none of these libraries is in
  Henriksson's set. His finding that SIMD reorders floating-point operations and had to be
  left out (p. 13) is the same issue we handle by pinning OpenBLAS's Haswell kernels on one
  thread for the exact mode (gemma_fast README).

### 10.3 His prompts against our port-tool skill (set question 4)

| Question | Henriksson's prompts and guide | Our port-tool and review-port skills |
|---|---|---|
| Identical output? | Asked for in words: "faithful (identical output)" (p. 21); no definition of identical, no platform, no tolerance; forks warned that behaviour may deviate (p. 26) | Defined: exact mode identical on Linux x86-64, files byte for byte or numbers bit for bit, no tolerance; other platforms within a stated tolerance (port-tool, "Pin the original and what 'reproduced' means") |
| How is it checked? | AI-written tests plus real data chosen with the agents (pp. 20, 23, 27); CCC, tracehash, audits | Answer key built from the original's outputs before the port (port-tool, "Build the answer key before the port"); a held-out set made and hashed by a reviewer on another model, first run reported whatever happens (review-port, "Who reviews", "The verdict: run it once") |
| Performance? | "Always prioritize correctness over speed" (p. 24); compare speed and memory with the original; no heuristics; 1 and 20–40+ threads (p. 25); README ratio, "Ensure fair comparison" (p. 26) | Speed-ups that change one bit are reverted or moved to the default mode (port-tool, "Speed-ups that keep the result"); CPU time as headline, one thread, same machine, totals over the whole campaign, scaling, fixed chart style (port-tool, "Benchmark") |
| One function to one function? | Central rule, for auditability (pp. 3–4, 21, 24) | Not required; we require the original's arithmetic in its order, operation for operation (port-tool, "The exact port, operation for operation"), and keep the original's interface |
| Deliberate changes | Some made silently (Kraken2 per-read output optional, Bascet p. 32) | Only in the default mode, each correction documented; the exact mode keeps the original's behaviour, including its errors |
| Upstream | Inform the original developer before forking, cite them, mark as not the original (p. 26) | Licence checked first; errors found in the original reported upstream (port-tool, "Reporting an error to the original") |

**What we could adopt.**
1. A function-level trace comparison like tracehash, as a standard tool for the step our
   skill already asks for ("find the first number that differs and compare the
   intermediate quantities with an instrumented build of the original", port-tool step 5).
2. CCC-style structural checks as an aid for reviewers: missing branches, constants, and
   a count of arithmetic operations per function to flag simplified maths (p. 6, p. 23).
3. An audit of number types (f32 against f64, integer widths) as a named review item
   (p. 23).
4. The rule that a translation much faster than the original is suspect until shown
   complete: "if your code is too fast, maybe it doesn't do all that it should?" (p. 20).
5. Benchmarks at 1 thread and at many threads (p. 25), next to our one-thread headline.
6. A per-file audit checklist with two clean passes in a row (p. 7, p. 28) for large ports.
7. His role observations (Codex conservative early; Claude better at hard bugs; Claude's
   benchmarks biased) as hypotheses for the model comparison in issue #105.

**What we do that it lacks.** A definition of equality with a reference platform; counted
comparisons per tool, with the original's own run-to-run behaviour checked first; exact and
default modes with documented corrections; answer keys built before porting and held-out
sets made by a reviewer on another model, with a hashed manifest, a test that the comparison
can fail, and the first run reported; reproduction of the original's error messages;
pinning of the original's version and of what its numbers depend on (BLAS, maths library,
R or Python version); shared, tested runtime routines (`fast_core`); a fixed benchmark
protocol in CPU time; licence check first.

### 10.4 The main claim

Proposed claim: "AI-written ports of trusted tools can be shown to give the original's
results, and we show how, across a whole set of tools."

* **Pre-empts?** No. Henriksson shows AI translation at scale but explicitly does not show
  equality, expects bugs, and reports non-reproduced p-values (pp. 9, 12, 13). The "can be
  shown" part of our claim is not done there.
* **Supports.** It establishes that AI translation of whole bioinformatics code bases is
  practical with current models and modest cost (p. 3, p. 9), and that the obstacles are
  exactly the ones our method addresses: AI tests insufficient (p. 13), audits miss errors
  (p. 8), floating-point order changes results (p. 12), AI benchmarks biased (p. 8).
* **Weakens?** Only if a reader takes "35 packages tested" (p. 9) at face value. Our text
  should state the difference without overstatement: his paper reports no equality numbers;
  ours reports them per tool.
* **Scope difference.** His set is sequencing, imaging and libraries; ours is statistical
  genetics, where p-values and their exact reproduction matter most (he names p-value
  reproduction as an open challenge, p. 14).

### 10.5 Issues

* **#99 and #100 (benchmarks after the freeze; HAPNEST simulated data).** Avoid what makes
  his Fig. 2 weak: one protocol for all tools; state machine, threads, repeats, CPU and
  wall time, and data sizes; say who chose the cases (people or agents). His use of one
  machine for everything is fine if stated. The 1-thread and many-thread check (p. 25) can
  be a supplementary panel.
* **#104 (freeze).** He gives no versions in this paper; the Bascet supplement gives crate
  versions and a commit (Bascet note). Our freeze should list each tool's version and commit
  and the original's version, and keep the review evidence (for the tools without a
  held-out review yet: susie, cojo, coloc, ldsc, hyprcoloc, mr, popkin).
* **#105 (model comparison).** He refuses to compare models (p. 3) but gives qualitative
  role observations (pp. 3–5, 7–8, 20). A controlled comparison with fidelity levels would
  fill a gap he names.
* **#103 and #106 (figures and text).** Figure lessons in section 7. For the AI-use
  statement, his p. 8 section is a model of openness (prompts for every AI-computed number;
  who drafted figures; whether AI edited text). Cite him in the introduction as the closest
  prior work, with his own limits in his words.

### 10.6 Reviewer objections and answers

* *"Henriksson already translated 35 tools with AI; what is new?"* Equality, defined and
  counted per tool, checked on held-out sets by a reviewer on another model; he reports no
  equality result and expects bugs (pp. 9, 13).
* *"AI-written tests are insufficient (Henriksson p. 13)."* Agreed; our answer keys come
  from the original program's own outputs, and the held-out sets are made by a reviewer that
  did not port.
* *"AI-chosen benchmarks can be biased (p. 8)."* Our protocol is fixed in advance and the
  same for all tools; say who chose the benchmark cases and give totals over whole
  campaigns, not best cases.
* *"Floating-point makes exact reproduction impossible (p. 12)."* We show bit identity on a
  stated platform by keeping the original's order of operations and maths library, and say
  where identity holds only under conditions (one BLAS thread, pinned kernels).
* *"Identity on test cases does not prove equivalence."* True; he points to equivalence
  proofs as future work (p. 13, ref. 21). Our evidence is coverage: options, unusual
  inputs, error paths, held-out sets.
* *"Speed gains from translation are small (his median near 1x)."* Our gains come mainly
  from batching and avoiding repeated work, as his Fig. 3b argues too; state per tool where
  the gain comes from.

### 10.7 Citable sentences (exact places)

* "translation bugs are still expected to be present but we already use the code in
  production" (p. 9).
* "Codex was used for the final benchmarking of each program as Claude frequently
  generated biased benchmarks." (p. 8)
* "the tests generated by agentic AIs are largely insufficient" (p. 13).
* "systematic audits did not remove all errors, as revealed by testing on real data" (p. 8).
* "p-values differing to some degree from the original code" (p. 12).
* "this study should not be seen as a comparison of specific agentic models" (p. 3).
* "The aim is to create a faithful (identical output) rust translation" (p. 21).
* "Agentic AI has not been used to edit the text in any way." (p. 8)

## 11. Open questions, what to look up, works to read

* **Look up (needs web access, not done here):** the benchmark repository
  (github.com/henriksson-lab/paper_rust_translation1) for the actual benchmark commands,
  sizes, threads and any parity columns; the rustification repository for updates; the
  READMEs and test suites of htslib-rs and zstd-pure-rs (what was compared, at what level);
  the arXiv page for the date, licence and any later version.
* **Questions for the author** (if we contact him, which his own guide recommends towards
  original developers, p. 26): which packages produced the differing p-values; how many
  errors tracehash and the audits found; what "parity" meant in the benchmark prompt; what
  the bias in Claude's benchmarks was.
* **Works cited there worth reading:** ref. 21, Naumann et al. 2020 on relational Hoare
  logic (equivalence proofs); ref. 45, Bonfield et al. 2021 on HTSlib; the rewrites.bio
  site cited on p. 14; ref. 6 on energy use of languages (Marini 2024, arXiv 2501.14776),
  if we discuss energy; ref. 19, the Bascet preprint (read; see the companion note).

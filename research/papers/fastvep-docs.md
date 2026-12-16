# fastVEP behind the papers: the ACMG manuscript, its number checks, its review rounds and its run records

Companion to [fastvep.md](fastvep.md), which covers the fastVEP preprint, the main draft and the core
documents of the repository. This note covers the parts that note left out on purpose: the second
manuscript in the repository (on ACMG/AMP classification), the scripts that tie its numbers,
tables and figures to data files, the benchmark records behind it, the review rounds with a
clinical geneticist, and the other documents. It repeats nothing that fastvep.md says unless a point
needs it, and then says so.

## 1. Header

- **What was read.** The repository [github.com/Huang-lab/fastVEP](https://github.com/Huang-lab/fastVEP),
  the same snapshot as fastvep.md (releases up to 0.6.2). Main object: the draft
  `manuscript/acmg/manuscript.md`, *Iterative incorporation of ACMG/AMP and ClinGen SVI guidance
  into an open-source variant classifier: expert review, how thresholds were chosen, and
  discordance with ClinVar 2-star+ classifications*, by Mythily Ganapathi, Wendy Chung and
  Kuan-lin Huang (corresponding). fastvep.md gives a posted medRxiv version of it
  (doi:10.64898/2026.11.16.26368228); that posted version was **not read** here, and the draft may
  differ from it.
- **Version and date.** The draft describes classifier v38 (fastVEP release 0.5.0, tag of 11
  November 2026) against v37; its last recorded event is a ruling of 10 November 2026
  (`manuscript/acmg/README.md`, "Decisions that are the author's"). It still has placeholders (Section 4).
- **Licence.** Code Apache 2.0 (fastvep.md). No licence for the text is stated in the files read.
- **Peer review.** None. A draft with open placeholders; the README calls the reviews in it
  "audits" by subagents (Section 4.2).
- **Read by:** Claude Opus 5.5, 2026-12-16. Not checked by a person.
  **Read in full:** every Markdown file of `manuscript/acmg/` (`manuscript.md`, 1,522 lines;
  `README.md`), `manuscript/acmg/verify_numbers.py` (2,104 lines), `generate_figures.py` (1,203),
  `build_tables.py` (496) and `build_supplement.py` (356); `manuscript/verify_numbers.py` (589) and
  `manuscript/figures/generate_figures.py` (484); all nine PNG figures of `manuscript/acmg/figures/`
  were looked at. Every Markdown file of `analysis/acmg_benchmark/`: `README.md`, `STATUS.md`,
  `METHODS.md`, `RUN_VERSIONS.md` (1,843 lines), `notes/` (two files), `scripts/README.md`, and
  under `results/` the README files of `v1`, `v7`, `v8`, `v37`, `v37_manuscript`, `v38_v0.5.0` and
  `complete_databases`, the review notes of `v7`, `v8`, `v23`, `v26` (two) and `v37`,
  `v37/summary.md`, `v38_family_vs_v37.md` and `complete_vs_april_databases.md`. The header
  (docstring or leading comments) of each of the 37 scripts of `scripts/` (28) and `scripts/sa_sources/` (9).
  Every Markdown file of `docs/` that fastvep.md had not covered: `ACMG.md`, `ACMG_SETUP.md`,
  `ACMG_EXPERT_REVIEW_ROUND2.md`, `API.md`, `RELEASING.md`, `SA_DATABASES.md`,
  `STRUCTURAL_VARIANTS.md`, `SUPPLEMENTARY_ANNOTATIONS.md`, `presentation/README.md`, and the text
  of the 33 slides and speaker notes of `presentation/fastvep-deck.html` (its scripts, styles and
  icons not read). The CI workflows `ci.yml`, `pages.yml` and `release.yml`. No crate has a README
  file (checked).
  **Read in part:** of the small result tables, only `manuscript/acmg/data/review_rounds.csv`,
  `change_ledger.csv` and `results/v37_manuscript/binaries.tsv` were opened (in full).
  **Not read:** the other data files of `manuscript/acmg/data/` (about 160) and the other result
  tables under `analysis/acmg_benchmark/results/`; the bodies of the scripts beyond their headers.
  Variant files (VCF and similar) in the repository were not opened, by rule.
  Nothing was run or built.
  **Coverage check** by the orchestrating agent, Claude Fable 5.2: about 50 lines of the files listed
  as read in full had not been opened by the reader (36 of them in `RUN_VERSIONS.md`). They were read
  afterwards and change nothing in this note.

## 2. In short

The repository holds a second, very long draft (about 42,000 words) on how fastVEP's ACMG/AMP
classifier was built over 38 benchmark runs against 673,660 ClinVar 2-star+ variants, reviewed by one
clinical geneticist who is an author, and measured. Its main lesson is that agreement with ClinVar
stopped showing the work: it stayed near 77.5-77.6% for 23 runs while contradictions fell from 94 to
49, so the authors count severe errors (opposite-direction calls) beside agreement. The draft states
that its scripts, figures and text were produced with Claude as a coding agent, and that the author
"has not yet reviewed them in full" (Declarations, a placeholder). Every check of the text recorded
in the README was done by subagents; the checks by people still missing are listed there. Its most
useful part for us is the machinery that ties every number in the text to a data file:
`verify_numbers.py` finds each sentence by a unique phrase and recomputes every number in it, tables
are generated between markers, the supplement workbook is built from the text's own table list, and
figures read only data files. The benchmark records (`RUN_VERSIONS.md`) show how to keep many runs
honest: a provenance file per run, a table of binaries by hash, a refusal to reuse output made by
anything else, full reruns compared file by file, and sections that say what was not repeated.
The review notes show how a reviewer's time was spent: only contradictions, ranked, with each
earlier ruling carried onto its row, and every question framed as a decision with its measured cost;
where a fix was fitted to reviewed cases, the records say so. For our eleven tools and main claim
little is new beyond the fastvep.md note, but three points are: the original itself may not be
repeatable (VEP wrote different rows for some structural variants in each of three runs), documented
differences can be tested to still differ, and 17 of the 64 recorded changes were "wiring defects"
(an input or criterion inert or misread) that no error message showed (Sections 5 and 10.1).

## 3. Claims, with evidence and strength

Only the headline claims of the ACMG draft; fastvep.md covers the annotation paper.

- **Agreement on the tuning set.** v38 agrees with ClinVar 2-star+ class for 64.1% and in direction
  for 79.3% of 673,660 variants, with 51 opposite-direction calls (0.0076%) (draft, Abstract and
  Section 3.5). Strength: in-sample; every threshold was tuned on this set, which the draft says
  in the same sentence of the Conclusions-style summary (`verify_numbers.py` anchor "On the 673,660
  ClinVar 2-star+ variants on which every threshold was tuned").
- **Out of sample.** On the 116,078 variants new in the October 2026 release, agreement in direction
  is 72.6% and the opposite-direction rate is 2.3 times the April rate (interval 1.2-3.8) (Abstract;
  Section 3.7). Strength: the only held-out set; the draft itself notes that 98.1% of the new
  variants were already in ClinVar in April at a lower review status (Section 3.7), so the hold-out is
  partly leaky; the kinds of new contradictions were "defined after the April residual was seen"
  (Section 3.7).
- **The aggregate stopped rewarding the work.** Agreement stayed in a narrow band from v13 to v37
  while contradictions fell (Section 4.1, "The aggregate stopped rewarding the work"; Figure S1).
  Strength: good; it is read from the stored matrices of the runs, though v2-v6 are figures
  recorded at the time and their denominators could not be checked (Section 3.1).
- **Simple rules agree more.** Three simple rules reach 85.6% agreement in direction at many times
  the contradictions (Abstract; Figure S4). Strength: good and a useful warning about any
  agreement-only score.
- **What review found.** Review of discordant calls first identified 30 of the 64 changes (47%);
  the largest class (21 of 64) was a guideline condition a criterion had left out (Abstract;
  Section 3.2). Strength: weak to moderate; the ledger and its classes "are our own coding" and
  "have not been coded independently" (draft, Section 4.4; README).
- **The reviewer sided with ClinVar on 29 of 48** remaining contradictions she saw (Abstract;
  Section 3.6). Strength: one reviewer, not blind, an author.

## 4. Methods: AI use, people, checks, time (question 1)

### 4.1 What the project states about AI, where and in which words

- **ACMG draft, Declarations** (a placeholder in square brackets): the analysis scripts, figures and
  text "were produced with the assistance of Claude (Anthropic) working as a coding agent", in the
  project repository, "and the author has not yet reviewed them in full" (`manuscript/acmg/manuscript.md`,
  Declarations). The whole paragraph is marked "[To be completed by the author.]".
- **ACMG README**, list of decisions left to the author, item 2 "Disclosure of AI assistance":
  "The scripts, the figures and the text were produced with Claude working as a coding agent in this
  repository." It adds that Declarations holds a placeholder for the author's statement.
- **No model or version is named** anywhere in the files read; "Claude" only.
- **What these statements cover.** Only the ACMG manuscript and its scripts. As fastvep.md
  reports, the fastVEP paper, the main draft, README and CHANGELOG state nothing on AI. A statement
  about the ACMG manuscript is not a statement about the fastVEP code or the annotation paper, and
  should not be cited as one.
- **The agent's voice in the records.** Our reading: several records are written in the first
  person by the agent. `RUN_VERSIONS.md` says a timing run was discarded because "a search of the file
  system of mine ran during the one-thread measurement", and that run times of 8 November are not
  timings because "a statistics script of mine ran beside some of them" (sections "Release 0.5.0
  reproduces v38" and "The family v38"). The notes to the reviewer (round 6, round 7) are written as
  "I" and "we" to "you"; whether the author sent them as written is not recorded. The benchmark
  README says "the runs between reviews are ours, not hers". A user guide is also in the first person
  ("a file I could not fetch"; "I did not verify an upstream distribution against the parser";
  `docs/SA_DATABASES.md`), with no name for the "I".

### 4.2 Which checks were done, and by whom

The README section "What was verified against sources, and by whom" lists every check. All are by
subagents, and for each the README says that findings "were checked against the code and the data
before they were acted on" or were "recomputed":

1. References and PMIDs against PubMed and Crossref (one year corrected; one citation form not
   verifiable because a site was down).
2. Every statement about what a guideline says, against the full text of each source (PVS1 read a
   second time, BP7 a third time).
3. Three audits: the numbers; the claims against the code and documents; the argument "as a peer
   reviewer would read it". Findings listed one by one (for example, 104 omitted ClinGen curations,
   not 112). The peer-review audit asked for in-sample and hold-out figures to be separated, a
   baseline curve and tests of proposed changes on untouched variants; the README lists what was
   done and what was "Not done".
4. A fourth audit of only the changed sentences ("Every one of its thirteen main points held when we
   recomputed it").
5. A fifth audit of those corrections (five points).
6. Two audits on 4 November 2026 of the v38 sections: one of the code diff, one of "logic,
   consistency and honesty".
7. Two audits on 8 November 2026: one sentence by sentence against the data, and one that tried to
   break the number guard by changing each number of a checked sentence (a mutation test). It found
   that "the 1 of `PVS1` passed for a count spelled 'one'" and a typed 4,616 that was v37's number.

Our reading: this is a careful chain, but it is machine checking of machine work. The README never
claims otherwise.

Other records describe checks in the same way. The plan answering the second review round says
"Every claim marked verified below was reproduced by running `fastvep annotate --acmg --pick`" on the
variants of the reviewer's file, and is written in the first person ("I also confirmed")
(`docs/ACMG_EXPERT_REVIEW_ROUND2.md`). The slide deck's README says "independent reviewers audited
every claim of every slide and of every note ... recomputed every number and ran the commands again",
and two later reviews "found no wrong number" (`docs/presentation/README.md`, "What was checked"); it
does not say whether these reviewers were people or agents. Our reading: in context they are
probably agents, but that is not stated.

**Continuous integration runs none of the manuscript checks.** The CI workflow runs only `cargo fmt
--check`, `clippy` with warnings as errors and `cargo test --workspace`; no Python script, no
`verify_numbers.py`, no `build_tables.py --check` (`.github/workflows/ci.yml`). The manuscript checks
are run by hand.

### 4.3 Which checks by people are recorded, and which are missing

Recorded: the reviewer's rulings in rounds 1, 2 and 6 (returned workbooks), and three calls of round
7 ruled on 10 November 2026 (README, decisions); W.C. advised on a subset (draft, Section 2.4). Of six
rounds, "three of which returned rulings" (deck, notes of slide 17). In round 2 the reviewer's colour
key gave: ClinVar right 59, fastVEP right 2, both wrong 8, needs literature 1, not colour-coded 52
(`docs/ACMG_EXPERT_REVIEW_ROUND2.md`). The data table of the rounds holds only rounds 1, 2 and 6, with
101, 122 and 64 rows, of which 97, 76 and 64 carry a verdict (`manuscript/acmg/data/review_rounds.csv`).
Round 5's workbook "went out and came back unmarked", so its rows are recorded as "seen, not ruled on"
rather than "never seen" (header of `scripts/07_build_round6_table.py`).
The ethics paragraph says the reviewer is an author, the workbooks are not public, and the draft
paraphrases rather than quotes her rulings (Declarations, "Ethics").

Stated as missing:

- the author's own review of scripts, figures and text in full (Declarations);
- author contributions "[To be confirmed by all authors.]"; funding and competing interests are
  placeholders (Declarations; README item 3);
- the title and abstract "should be read by the author before submission" (README item 4);
- the reviewer confirming the coding of rounds 2 and 6; a comparison with another tool; the
  filtering allele frequency in the per-variant tables (README, "Not done");
- independent coding of the 64-change ledger (README; draft Section 4.4);
- not re-verified: PS1 splice strength grades against the code, and the claim that VEP and fastVEP
  agree on each annotation difference the ledger mentions (README).

A small inconsistency: the README says the manuscript "does not reproduce" the reviewer's notes, and
the rulings files hold "our coding of the text and not the text"; but the round-7 note in the
benchmark directory quotes her notes word for word on several rows
(`analysis/acmg_benchmark/results/v37/MD_REVIEW_ROUND7.md`), and a per-variant table of her first
round carries a "Reviewer note" column with her notes (`notes/what_changed_and_held.md`); the user
guide quotes her for three entries of the frequency-exception list (`docs/ACMG.md`, "Curated
frequency-exception list"). The statement is about the manuscript, so it is not false, but the
repository does publish some of her words.

A second small inconsistency: the draft lists the authors as Ganapathi, Chung and Huang, while the
user guides cite the preprint as "Huang, Ganapathi and Chung 2026, medRxiv" (`docs/ACMG.md`,
`docs/ACMG_SETUP.md`). The reference list of `docs/ACMG.md` also gives it another title,
"Transparent Implementation and Benchmarking of ACMG/AMP Variant Classification in fastVEP", where the
draft is titled "Iterative incorporation of ACMG/AMP and ClinGen SVI guidance into an open-source
variant classifier ...". The posted title and author order were not checked.

### 4.4 Time and cost

"37 numbered benchmark runs in 24 weeks" (21 April to 6 October 2026; Introduction, computed by
`verify_numbers.py`). One benchmark run takes about 35 seconds on a ten-core laptop (25 s to annotate,
11 s to score; benchmark README). The draft's timing is release 0.5.0 alone on 7 November 2026: 25.3 s
on all cores, 74 s on one thread (Section 2.9; `RUN_VERSIONS.md`). No money, token or hours-of-person
cost is stated anywhere read.

## 5. Equality checking

Not the subject of this draft (classification against ClinVar is agreement with a reference, not
equality with an original). One part does check equality: the annotation-layer rounds compared every
changed call with real Ensembl VEP 115.1 on the same GFF3 and FASTA. The IMPACT tier matched VEP in
5 of 243 changed calls before and 243 of 243 after (`results/v23/MD_REVIEW.md`), and 276 of 290 in the
next round, the 14 left being one deliberate divergence with its cost stated (34 ClinVar-pathogenic
calls would move if fastVEP copied VEP; `results/v26/MD_REVIEW.md`). fastvep.md covers the later
VEP 116.3 comparison.

Two equality practices in the other documents are new beside fastvep.md. Structural variants are held
to VEP 116.3 cell by cell on a fixed fixture and then on generated inputs, "a world that nothing was
fitted to": eight further random seeds, 139,860 rows, where every cell matches except one documented
divergence (`docs/STRUCTURAL_VARIANTS.md`, Section 12). And a change to the classifier is shown not to
touch the annotation by hashing the whole output over HG002 with the ACMG columns removed
(`RUN_VERSIONS.md`, "v36 to v37").

Points from the documents read in full that matter for an equality claim:

- **The original may not be deterministic.** For breakends whose mate is on another contig, VEP wrote
  a different set of rows in each of three runs (68,938, 68,846 and 68,880 rows), and its rows also
  depend on which records are read in the same buffer; with a buffer of one record the two tools agree
  on every single breakend of the file. fastVEP writes one fixed set and says so ("Rows that VEP does
  not write the same way twice are written one way"; `docs/STRUCTURAL_VARIANTS.md`, Section 10). Our
  reading: before claiming bit-identity, run the original several times and with its batching
  settings varied; where it is not repeatable, equality has to be defined against something else.
- **Known differences are tested to still differ.** The golden test names the five cells where
  fastVEP departs on purpose (`KNOWN`) and "asserts they still differ" (same file, Section 10), so a
  documented divergence cannot quietly change.
- **Odd behaviour of the original is kept, with an option for the other reading.** A section lists
  "VEP rules that are kept" that "look wrong, or surprising", because "the rows are to be VEP's"; the
  reading the VCF specification gives is behind a flag (`--sv-insertion-as-point`), measured on a real
  sample (same file, Section 11).
- **A third, independent computation settles a disagreement.** For 34 deletions where the tools
  disagreed with an earlier version, the 3' shift "was recomputed directly from the FASTA, independently
  of both tools" (`RUN_VERSIONS.md`, v27). A test fixture of real ClinGen rows takes its expected values
  from the source file by rules "repeated here on purpose so that the expectation is independent of
  the Rust" (header of `scripts/sa_sources/make_clingen_parse_fixture.py`); an edge case of indel
  placement was found "by comparing the placement with a brute-force oracle" (`docs/ACMG.md`,
  limitation 19).
- **Compare whole real inputs, not samples, across two paths that should agree.** The tool's own two
  database formats were run over the full ClinVar release and compared record by record; this found
  records silently dropped (a warning no logger displayed) and a lookup that returned "an arbitrary
  member" of a run of equal keys, which showed as different REVEL scores (`docs/SUPPLEMENTARY_ANNOTATIONS.md`,
  "v1/v2 record fidelity"). Equality claims there carry their tolerance: byte-identical for most
  sources, frequencies to a fixed step of 5e-7 (same file).

## 6. Benchmarks, and how versions were tracked over many runs (question 4)

**One record per version.** `analysis/acmg_benchmark/RUN_VERSIONS.md` has a section per numbered
version (v1 to v38) saying what changed and its measured effect; early on, two tick tables list
which databases and which fixes each version had ("SA stack per run", "Code fixes per run"). The
benchmark README tells the developer to "Record what changed, and its measured effect" there, and
says that "A variant of a run is a run of its own, so it gets its own version name".

**A provenance file per run.** `run_benchmark.sh` writes `run_provenance.txt` beside each run: the
flags, the SHA-256 of the binary and of every configuration file, the inputs by name and size (not
content), and the commit of the checkout with its number of uncommitted files. It reuses an
annotated file only when the same binary, flags, configuration and inputs made it, and otherwise stops
with exit code 3 (benchmark README, "Running it"). The commit of the checkout is not the commit of the
binary, so a separate table, `results/v37_manuscript/binaries.tsv`, ties each binary hash to what it
was built from and the number of runs it made; `verify_numbers.py` fails if a hash in a provenance
file is missing from the table, if a listed hash made no run, or if a count differs (function
`binaries()`).

**Binaries are named, not assumed.** Every manuscript run takes its binary from an environment
variable; the scripts refuse to make a run named `v37_...` with the v38 binary, after the checkout's
own binary was once silently used (benchmark README; `RUN_VERSIONS.md`, "The full rerun of 4 November
2026"). A build script makes each binary from a clean export in its own target directory and checks
that each patched build contains its patch marker. This came from a pitfall: Cargo judged a patched
tree "fresh" by file times and gave the unpatched binary, which a build time of 0.18 seconds exposed
(same section).

**Full reruns, compared file by file.** On 4 November 2026 every run of the manuscript was made again
from clean binaries "to check that the numbers do not depend on how the runs were made". 149 runs
agreed in every scored file and 46 annotated files record by record; of 89 data files two differed
(provenance and seven new rows), and the figures were byte for byte the same. A script
(`16_compare_runs.py`) writes the comparison to `rerun_comparison.csv`. The same was done for release
0.5.0 (42 of 42 runs identical) and for the tag against its release candidate (every one of 673,660
calls the same; 550 mitochondrial records differ in one criterion's firing, explained). (All in
`RUN_VERSIONS.md`, sections from "The full rerun" to "The databases of the paper's runs".)

**Each rerun section has the same headings:** What was done, What was checked, What was found, What
was not repeated, What was deleted afterwards, and A note on dates (provenance in UTC; the text uses
New York dates, and one section that uses UTC says so). Outputs of the first set (more than 8 GB) were
deleted only after the comparison showed they were reproduced, and outputs that nothing reproduces
were kept.

**Determinism checks.** The statistics script was run under two hash seeds and wrote identical files;
figures are byte for byte the same on a rerun; a database writer that iterated a hash map was changed
to write in sorted order (benchmark README; `RUN_VERSIONS.md`). A second invocation of the run script
"makes nothing" (idempotence; "The family v38", What was checked).

**Old and new version side by side ("twins").** Every data file that describes the final classifier
exists twice, `_v37` and `_v38`. All scripts take `--base v37` or `--base v38`; under the old base
`verify_numbers.py` fails exactly on the sentences whose numbers the new version changed, which the
README calls "its list of them and not a fault of the data". The two families are the same list of
96 runs, so that a pair `v37_x` and `v38_x` "differs in the classifier and in nothing else"
(`results/v37_manuscript/README.md`). `results/v38_family_vs_v37.md`, written by a script from the
scored files, sets each pair side by side, and its Section 9 lists what the paper would say under the
old version: numbers from the two `--dump` files of `verify_numbers.py` set side by side, tables from
`build_tables.py --base v37 --check`, the workbook and figures from their scripts with `--base v37`,
and the claims whose truth or wording changes "listed by hand from a reading of the sentences around
those numbers". **Contradiction between two records:** that file says 202 of 531 checks give another
value (529 of 2,039 values), 12 claims, 5 of 7 tables, 18 of 26 workbook sheets and 7 of 9 figures
differ (Summary and Section 9.4); `RUN_VERSIONS.md` (section "The family v38") cites the same file
for 159 of 439 checks (427 of 1,723 values). Our reading: the guard grew after the run record was
written and the record was not updated.

**A baseline re-run before each round.** "v36 is not a change": master was re-run at the start of
round 6 and was byte-identical to v35, "so a difference below is a difference this round made"
(`RUN_VERSIONS.md`, "v36 to v37"). The same section checks that the changes left the annotation
untouched: the output over the 4,048,342 variants of HG002, without the two ACMG columns, hashes to
the same value as master's.

**Gaps in provenance, stated.** The environment variable that selects a patched build's setting "is
not in the provenance file. It is in the `environment` column of `run_matrix.tsv`, which is the only
record of it"; the provenance's commit and count of uncommitted files describe the checkout that ran
the harness, which "says nothing about the classifier" (`results/v37_manuscript/README.md`). Two
round-6 runs (`v37_adtag`, `v37_moi_global`) came from "a locally patched build of `fastvep` that is
not in this repository" and have no provenance file (`results/v37/README.md`).

**A silent input loss, found late.** The SpliceAI and PhyloP databases of April 2026 lacked 8.2% and
8.3% of the values the source file carries, in 14 batches that stop part-way, because the extraction
script "ignored the exit status of `tabix` and sent its messages to /dev/null". Rebuilt from the whole
file, the results moved (+5,705 exact calls under v38, and opposite-direction calls from 48 to 51), and
the paper's runs use the complete build. The record separates what is shown from what is inferred:
"The pattern is what a stream that ends early gives, and it is not a record of a stream that did"
(`results/complete_vs_april_databases.md`; `results/complete_databases/README.md`). The 72 rebuilt
files are tied to the host that built them only by their SHA-256 sums, and a script stops if one
differs (same README).

**Honest marking of old runs.** Versions 1 to 36 were not rerun (their binaries were not kept); the
trajectory table has a column saying "of the time" for them and "final" for v37 and v38, and Figure
S1 draws them differently (open markers for v1, reconstructed from documentation, and v2-v6, recorded
at the time; diamonds for the final runs) (`generate_figures.py`, `figS1_trajectory`). The draft says
"We could not check the denominators of v2 to v6" (Section 3.1).

**Weak spots in the early records.** v1's raw outputs were overwritten and its matrix reconstructed;
v3 "overwritten before being preserved" (`RUN_VERSIONS.md`, v9 section). The early tables were not
regenerated and disagree: v7 has 311 opposite-direction calls in "Headline metrics per run" and 313 in
the v8 review note, STATUS.md and the draft; the v7 review note says both 101 and 112; `METHODS.md`
still says 345 and that the classifier agrees "~99.95 % of the time" when it commits to a direction
(section "Interpretation (v6)"), while its own v7 table a few sections later gives 313 of 673,660, and
it gives 774 calls for removing the allele-number floor where the draft gives 684 for v38 (Table 3;
`METHODS.md`, criteria section; our reading: a number of an older, unnamed version). The v7 README reports the opposite-direction rate as "0.0%", down
0.005 points from v1, although v7's 313 calls (0.046%) are about ten times v1's rate: rounding to one
decimal turned a rise into a reported fall (`results/v7/README.md`; `notes/universe_concordance_v7_vs_v8.md`).
`METHODS.md` handles its stale body with a note at the top ("A note on the word 'truth'"; its benchmark
sections "describe the benchmark as it stood at v7") instead of rewriting it. A review export
was silently capped at 10,000 rows, so the reviewer's first workbook held only chromosomes 1 to 5
(`results/v8/MD_REVIEW.md`).

**The held-out set** is a later ClinVar release (4 October 2026), so the split was made by ClinVar's
calendar and not chosen by the authors; held out by variant, not by gene (draft, Sections 2.8, 3.7).
Changes proposed after the April work were tested on it before being recommended (Section 3.7, "These
are seven runs on one set of variants").

## 7. Figures and tables of the ACMG draft

Nine figures, all drawn by `manuscript/acmg/generate_figures.py` from `data/` (checked by looking at
each PNG and reading the script):

- Fig 1, thresholds on the benign side (trade-off curves through the default point), PM2 threshold
  by combining rule, BS2 carrier threshold. Fig 2, where ClinVar classes fall on the points scale;
  Likely-pathogenic cutoff (real runs); table against points on the benign side. Fig 3, ablations in
  three blocks (switches, one source removed, measured departures), four columns of change. Fig 4,
  five-tier confusion matrix with opposite cells outlined, and the same by row and by column. Fig 5,
  by consequence and review status, and recall in April against October strata with exact binomial
  intervals. S1, the trajectory of 38 runs with numbered change markers. S2, the ledger of 64 changes
  by class and by how each was found. S3, the reviewer's rulings by round and on the 51 remaining
  calls. S4, agreement against contradictions for versions, runs and simple rules.
- **Design rules in the script** that suit our two figures: every label that names a ClinVar class
  says "ClinVar 2-star+", and a footnote under each figure says which records and release; ordered
  classes use a diverging scale matched in lightness on both sides; groups that are not classes use
  greys; the default setting is a filled black marker and alternatives are open; a percentage axis
  stops at 100; a value that rounds to zero is never printed "-0.00"; S4 uses an axis that is linear
  below 10 and logarithmic above, so zero ("every variant VUS") can be placed.
- **Tables 3-9** are generated (Section 8.2). Supplementary Tables S1-S9 and Appendix Tables A1-A16
  are the data files themselves, gathered into one workbook.

## 8. How the paper is built

### 8.1 Size and shape

Words per section of `manuscript/acmg/manuscript.md`, measured with `wc`-style counts on the
Markdown (headings included in their section): Abstract 262 (the guard counts 250 between the heading
and the keywords line), Introduction 1,666, Methods 7,949, Results 20,962, Discussion 4,816,
Conclusions 542, Data and code availability 1,185, Figure legends 836, Supplementary materials 1,406,
Appendix 1,055; about 41,900 words in the file. The longest subsections are 3.8 (4,916 words, what v38
changed) and 3.3 (4,675, thresholds). One sentence per line. Our reading: this is far too long for a
journal, and the length comes from stating every number with its denominator and every limit beside
its claim; the README itself lists the title and abstract as still to be read by the author.

### 8.2 How every number is tied to a data file (question 2)

The chain is: scored runs, then one statistics script (`13_manuscript_stats.py`) writes about 90 small
CSV files into `manuscript/acmg/data/`, then the text is written by hand, then four scripts check or
build everything else, in this order (benchmark README, step 7):

```
13_manuscript_stats.py            # data/*.csv from the runs
generate_figures.py               # figures from data/ only
build_tables.py --write / --check # tables between markers
build_supplement.py --write / --check
verify_numbers.py                 # every number in the prose
```

**`verify_numbers.py`, the core.** Its docstring calls it "the bridge". How it works, precisely enough
to rebuild:

1. **Find the sentence by an anchor.** The text has one sentence per line. A check names a phrase
   that must occur in exactly one line; zero or several matches is a failure, so "an edit that moves or
   rewords a claim shows up as an anchor that no longer matches and not as a silent pass" (docstring).
2. **Recompute each value from the data and look for it in that line.** `fact(anchor, *values)`;
   a value may be a tuple of acceptable spellings (for example "8" or "eight").
3. **Match a number only as a whole number.** `has()` uses look-behind and look-ahead so that "1" does
   not match inside "124", "2.4", "PM2", "v38", "4e-5", a hash or "8%". The docstring lists the false
   passes this fixed; the mutation-test audit found the "1 of PVS1" case (Section 4.2). The older
   checker of the main paper (`manuscript/verify_numbers.py`) uses plain substring matching and has
   this weakness.
4. **Format exactly as the text does.** Helpers for thousands separators and percentages that round
   half up (a comment notes that Python's `round()` rounds to even), points, scientific notation, and
   small counts as words.
5. **Turn qualitative words into conditions.** A word such as "almost flat", "every cell", "exactly
   the sum" or a date is emitted only if the data make it true, and otherwise the value is `"?"`,
   which can never match, so the check fails. The docstring of one group says each claim the data
   decide is "a condition and not a typed word".
6. **Check invariants with assertions,** such as that two tables count the same firings, that each run
   was made by the binary of its kind, that 42 repeated runs have the same binary hash and identical
   matrix cells, and that dates converted from UTC to New York are the stated date.
7. **Check facts about the repository,** not only data: line counts and test counts of the
   classification crate at the tagged commit (via `git show`), short hashes of tags, an ancestry check,
   the versions of Python packages from the running environment, and that every file named in "Data and
   code availability" exists among tracked files.
8. **Check the document's structure.** Figures 1-5 and S1-S4 cited in order and all defined; fewer
   than ten supplementary tables; every data file named by exactly one supplementary or appendix table;
   the workbook not stale; the abstract at most 250 words.
9. **Report and fail.** A check that raises an error is "a failure, not a skip"; the script prints the
   count of values found and each failure, and exits 1. `-v` prints passes; `--dump FILE` writes every
   check (line, anchor, values) as JSON; `--base v37` checks the old version's files.
10. **Say what is not checked.** Wording, dates, constants of the code, counts typed from the project
    record, the reviewer's remarks and statements about the code are listed as unchecked
    (`manuscript/acmg/README.md`; docstring).

**Tables.** `build_tables.py` writes each numeric table between two HTML comments,
`<!-- table:NAME:begin -->` and `<!-- table:NAME:end -->`; `--write` replaces the blocks and `--check`
exits non-zero if any block differs from what the data now say, "which is how a stale number is
caught". Even the typed claims of a table (a knee, a range, a flat sweep) are computed by rules
(docstring). Text tables are not generated.

**Supplement.** `build_supplement.py` reads which data files belong to which supplementary table from
the text itself ("not repeated here, so the workbook cannot disagree with it") and stops if a file is in
no table, in two, or missing; cells keep the text of the file; `--check` compares the workbook. After
writing, it reads the workbook back and fails if it "does not read back as what was meant", and a cell
that starts with "=" is stored as text, never as a formula (function `main` and `put`).

**Upstream of the data files.** Each intermediate step checks that it reproduces the one before: the
per-variant table "stops if ... the resulting matrix is not the run's own" (header of
`scripts/12_per_variant_table.py`: "A table that cannot reproduce the published matrix is not a table
of the published run"); run-to-run comparisons are written by a script because "numbers typed in by
hand from console output drift" (`09_compare_runs.py`); and the count of criteria the benchmark can
apply (15 of 28) is checked against the engine's own output on every 40th record (`18_criteria_status.py`).
Some table functions also stop if a matrix does not sum to the number of records (`build_tables.py`,
`table_decomposition`).

**Figures.** Both figure scripts read only data files; the main paper's script records that labels
"that used to be typed here" are now computed, and so are axis limits. Our reading: the ACMG figure
script still types some values: an annotation on Figure S1 ("v1: 51.0% of all records (54.7% of the
627,376 it annotated)"), the list of change labels, default thresholds placed as constants, and the
total 673,660; nothing checks figure text. fastvep.md noted a stale fig1 in the main paper; the main
figure script computes its labels, so a stale figure means the script was not rerun, not that numbers
were typed.

**What is typed by hand and admitted.** `change_ledger.csv` and `round6_rulings.tsv` "are typed from
the project's record" (benchmark README). The inputs are dated releases that the download scripts do
not pin, so "A rerun on other releases of them is a rerun of the method and not of the paper's
numbers" (same).

**For our Quarto paper** (our proposal, not the project's): Quarto can read numbers directly with
inline code, which is stronger than checking typed numbers. Where we keep typed numbers (for example
after the humanizer pass), the fastVEP guard is a good model: one sentence per line; a table of
checks of (anchor phrase, list of values recomputed from `results/`); whole-number matching; condition
strings for words like "all", "none", "identical"; table blocks between markers rebuilt by script;
a structure check (figures and tables cited in order, every results file used once); a `--dump` of all
checks for review; exit non-zero in CI. The humanizer diff rule in our AGENTS.md is then checkable by
running the guard before and after.

## 9. Limits

- **Of the material.** A draft, not a paper: placeholders for AI use, contributions, funding and
  competing interests. All checks are by subagents; the author has not reviewed it in full by its own
  statement. Single reviewer, an author, not blind, shown only opposite-direction calls with both calls
  visible (draft Section 2.4). In-sample tuning on the whole reference set.
- **Of this reading.** The posted medRxiv version was not read; the comparison of draft and posted
  text is open. Most of the small data and result tables were not opened (Sections 1 and 11), so
  numbers quoted here come from the texts that cite them, not from the tables. The scripts were not
  run, so claims that checks pass are the project's. One count (the ledger tally in Section 10.1) is
  ours, made by counting rows of `change_ledger.csv`.

## 10. What it means for us

### 10.1 Our eleven tools and the main claim

Little is new. The ACMG work is a classifier tuned against a reference, not a port, so its agreement
numbers say nothing about bit-identical ports. The equality points are in Section 5; these carry over
as well:

- **Unit tests on inputs the pipeline never produces pass while the feature is dead.** A list of nine
  exceptions "had never matched" because tests fed bare `c.` names and the pipeline emits names with a
  transcript prefix, and the benchmark could not see it because every cell of the matrix was identical
  (`RUN_VERSIONS.md`, v18). For our ports: compare through the real binary on the original's real
  output, not only on unit inputs.
- **A flat sweep may mean the setting reaches nothing.** The draft's v38 change came from a threshold
  whose sweep was flat because the input it read (disease names) reached few genes (draft Section 3.8).
- **Missing inputs do not fail; they change answers.** "An incomplete `--sa-dir` does not produce an
  error"; a missing REVEL database "turns pathogenic missense variants into VUS", so the setup guide
  ends with a check that annotates eight known variants and exits non-zero when a source answers
  nothing ("A zero is the signal") (`docs/ACMG_SETUP.md`). The same kind of failure happened twice in
  the project: the database extraction that ignored `tabix`'s exit status (Section 6), and a web
  library that missed every indel in every allele database while the benchmark, which never calls that
  library, could not see it (`RUN_VERSIONS.md`, v38, "One lookup of the supplementary databases"). For
  our ports: check that every input file was read to its end, and test every entry point (command
  line, library, wrapper), not only the one the benchmark uses.
- **Most defects were wiring, not logic.** The draft's ledger of 64 recorded changes counts 17
  "wiring defects, in which a criterion or an input was inert, misread or fed the wrong field" (draft,
  Section 3.2). By our tally of `manuscript/acmg/data/change_ledger.csv`, these were found by the first
  run (5), expert review (4), code audit (3), the benchmark aggregate (2), regressions (2) and
  discordance mining (1). Examples: a converter whose output was "a database containing nothing,
  which then annotates nothing, which then classifies everything as VUS" (`docs/ACMG_SETUP.md`);
  an exclusion that "this document described ... and the pipeline never set the field, so the
  exclusion did not exist" (`docs/ACMG.md`, "BP7 and the exon edge"). Two guards answer this kind of
  defect: configuration keys are checked on load, because the classifier "has included three separate
  criteria that never fired, and each was invisible" without such an objection (`docs/ACMG.md`,
  "Configuration File"); and a test removes each input source in turn and fails if a criterion not
  listed under that source changes, so the documented list "cannot drift from the criteria" (it found
  one the documents had missed; `docs/ACMG.md`, "Missing sources"). Our reading: for our ports, a
  test that ties each documented option or input to the output it changes would catch the same class.

### 10.2 Benchmarks (#99, #100)

Copy the provenance file per run (binary hash, flags, configuration hashes, input sizes, commit,
uncommitted count) and the refusal to reuse output from another binary. Mark runs made while the
machine was busy as "not timings" and time separately, alone, as the project does (draft Section 2.9;
`RUN_VERSIONS.md`; `results/v38_family_vs_v37.md`, Section 9.1). Three more practices fit #99/#100:

- **Paired rounds, and a claim only beyond the noise.** A branch was timed against master in three
  paired rounds on an idle machine; "the rounds differ from one another by more than the branch
  differs from master, so there is no measurable change" (`RUN_VERSIONS.md`, "v36 to v37",
  Performance).
- **Count instructions as well as seconds.** The structural-variant speed section reports the
  instructions a run retires, which "no other load on the machine moves", beside wall time, and checks
  that the shipped binary does the same work as the timed build (`docs/STRUCTURAL_VARIANTS.md`,
  Section 13).
- **Write down what each field of a run record does not mean** ("Things to know when reading the
  provenance files", `results/v37_manuscript/README.md`), and where a setting is recorded only once.

### 10.3 Freeze (#104)

Our final versions table should add, per tool: binary or package hash, built-from commit, and the runs
it made, checked by script against the provenance files (as `binaries()` does). If a result-changing
error is fixed after the freeze, rerun everything and publish the file-by-file comparison and a "What
was not repeated" list, in the fixed headings above. Before a fix round, re-run the frozen version
and show it is byte-identical to the last run, so that every difference belongs to the round ("v36 is
not a change"). If our paper's numbers live in result tables, the `--base` mechanism shows what a
re-benchmark changes in the text: run the number guard on the old and the new tables and compare the
two dumps sentence by sentence; claims whose truth changes still need a person to read them
(`results/v38_family_vs_v37.md`, Section 9). The release machinery adds small freeze rules: pin the
build images (an unpinned runner moved and the archive needed a newer C library), and check on a tag
that the binary reports the tag's version and that the archive matches its checksum
(`.github/workflows/release.yml`; `docs/RELEASING.md`). The release workflow also runs each Linux
archive "as a user would" inside the oldest system the release claims to support (Rocky Linux 9,
glibc 2.34), because a binary linked against a newer library "builds and packs without a word"
(`release.yml`, comment of the step "Check the tarball"). For frozen binaries built with patches or
options, build each from a clean export of its commit in a target directory of its own and check that
each build contains what it must and lacks what it must not: otherwise a build tool that judges
freshness by file times can give "a run of the unpatched classifier under the patched one's name"
(header of `scripts/build_manuscript_binaries.sh`).

### 10.4 Model comparison (#105) and hidden-test reviews (question 3)

For the run table: name every run once and never reuse a name for a variant; record provenance
automatically; keep "of the time" and "final" apart; keep old and new versions of every result file as
twins so a script can list what changed.

What the review rounds teach our hidden-test reviews:

- **Show the reviewer only what needs judgement, ranked, with everything needed on the row.** The
  queues held only contradictions, ranked by evidence quality and extremity, with 43 columns of
  annotation and a ready question per row (`results/v7/MD_REVIEW.md`); later rounds sorted changed
  calls into buckets with a "Needs review?" column (`results/v23/MD_REVIEW.md`).
- **Carry earlier rulings onto their rows and say which rows are new.** Round 2 tagged rows as
  reviewed before or new and carried the reviewer's reasons forward; round 6 said "4 of the 64 you have
  never been sent, 47 you were sent without ruling on, 13 carry your ruling"
  (`results/v8/MD_REVIEW.md`; `results/v26/MD_REVIEW_ROUND6.md`). Later rounds appended the current
  call to the reviewer's own returned workbook, "leaving her notes, her colour coding and her row
  order untouched", and kept one note per row, since one column per table sent would be "three copies
  of the same sentence pretending to be a history" (headers of `scripts/05_append_current_calls.py`
  and `06_build_round5_table.py`). A round that came back unmarked is recorded as "seen, not ruled on"
  (`07_build_round6_table.py`).
- **Count what nobody reviewed.** "Every difference between these versions is in variants she never
  saw"; 53-70% of each version's error set had been reviewed by nobody (`RUN_VERSIONS.md`, "What the
  medical-geneticist review can and cannot settle"). A silent cap meant the first workbook covered
  chromosomes 1-5 only. For us: report the share of a port's differences that a reviewer actually saw,
  and check the export is complete.
- **Overfitting to reviewed cases.** The project's rules: never move a threshold to repair one variant;
  the exception list was not extended to hide the residual, because then it "would no longer be a
  statement about the classifier"; a fix tuned on reviewed cases "could not be tested on it", so
  proposed changes were run on the later release; a label guard was declined because it was written
  to repair two variants seen (draft Sections 3.6, 4.4; README decisions). The records also say when
  a fix was fitted anyway: two guards removed all six harmed variants, "but both were chosen after the
  six were found, so the zero is a fit to them and not a measure of safety", and the six were to be
  kept as "regression cases" (`RUN_VERSIONS.md`, v38, BS2 guards); the rule finally shipped in v38
  "was written after the two were seen", which the user guide says in the same sentence
  (`docs/ACMG.md`, limitation 20); and a replay script's header says that a guard chosen after seeing
  the harmed variants "is fitted to those variants, and the table says how many that was"
  (`scripts/10_replay_bs2_guards.py`). Our reading: this matches the review-port rule that a held-out
  set is spent once used; our reviews should record which cases any fix was tuned on, say so next to
  the result, and score fixes only on cases not yet seen.
- **Reference labels can share inputs with the tool.** The project states that ClinVar's labels rest
  partly on the same gnomAD frequencies the classifier reads, so "a frequency threshold tuned against
  ClinVar is partly fitted to its own input. The curve's shape is the useful output, not its absolute
  level" (`docs/ACMG.md`, PM2 section; the same caveat heads `03_evaluate_concordance.py`,
  `09_compare_runs.py` and `sweep_acmg_thresholds.py`).
- **Blinding.** None: the reviewer saw both calls. The draft states this as a limit (Section 2.4);
  the deck puts it as "the expert is one reviewer, who saw both calls" (slide 28). The draft adds
  that she supplied two inputs to the classifier (a published exception table and three allele
  names), "so they were a contributor as well as an evaluator" (Section 2.4). Our hidden-test
  reviews are by a second model on a sealed set, which already avoids this; a reviewer who also
  supplies fixes should be named as such.
- **Reproduce each reviewer claim before acting on it, and mark it so.** The round-2 plan marks as
  verified only what was reproduced by running the tool on the reviewer's variants, and reproducing
  her cases found three defects she "could not have seen" (`docs/ACMG_EXPERT_REVIEW_ROUND2.md`). For
  us: a hidden-test finding becomes a fix only after the failing case is run again by script.
- **Say what you will not do, and why.** The same plan has a table "What we will not do, and why"
  (for example, no literature mining, because "a wrong PMID in a clinical report is worse than no
  evidence"). And some residual cases "need evidence", "neither a threshold nor a rule"
  (`RUN_VERSIONS.md`, "What the rest of the 49 need").
- **Keep expert-ruled cases as a separate test set.** Rows where the reviewer judged both the tool and
  the reference wrong were not chased; the plan asks for her calls on them "so they can be held as a
  small expert-adjudicated test set independent of ClinVar" (`docs/ACMG_EXPERT_REVIEW_ROUND2.md`).
  Our reading: this is the same idea as our sealed hidden tests, applied after the fact.
- **Count what a review round cost as well as what it fixed.** Round 6 changed 2,052 calls, 1,202
  toward ClinVar and 776 away, and its section has a paragraph "What it costs" (`RUN_VERSIONS.md`).
- **Frame each question as a decision with its measured cost.** "Above 3e-3, then, a rule would
  correct 17 calls and miss 8 diagnoses. Is that a trade you would make" (`results/v37/MD_REVIEW_ROUND7.md`).
  Every unchanged row has its reason stated.

### 10.5 Text and figures (#103, #106) (question 5)

Practices worth copying from how the author writes about errors and limits:

- **State a rise in errors plainly, next to the claim.** "The opposite-direction count rose from 46 to
  64, and that needs saying plainly rather than buried", followed by: the framing "is not an excuse
  for the six new ones, which are itemised below" (`results/v26/MD_REVIEW_ROUND6.md`).
- **Report both versions of a number when one is partly circular,** and lead with the honest one:
  "Publish the leave-one-out number as the headline" (`RUN_VERSIONS.md`, "The v9 honesty correction").
- **Correct earlier claims in place,** saying they were wrong: "an earlier claim here that this was the
  weakest threshold was based on firing counts and was wrong" (`RUN_VERSIONS.md`, "Threshold sweeps").
- **Say which sources were not checked:** Walker 2023 quoted "from the preprint because we could not
  check the published text"; "(we have not checked this against a source)" (`results/v37/MD_REVIEW_ROUND7.md`).
  The user guide does the same for a constant: the PhyloP threshold "is from the first commit with no
  source recorded" (`docs/ACMG.md`, limitation 21).
- **Record a result because it was wrong or disappointing.** Run sections open with "Recorded here
  because the sample result was quoted before it was confirmed" (v12) and "recorded here because it went
  backwards" (v28), and a change that gained little is reported as "essentially nothing on the headline,
  and that is the honest headline" (v15; all `RUN_VERSIONS.md`). A defect that survived "four review
  rounds" is explained by where it hid (a command-line-only gap; v13).
- **Let a script refuse to write what the data contradict.** The comparison report asserts its few
  typed statements and "does not write a document that the data contradict" (header of
  `scripts/20_compare_families.py`); the criteria-status table stops without writing if the engine's
  output disagrees with the status the text states (`18_criteria_status.py`).
- **Say what was not done, in lists,** after every check (README; `RUN_VERSIONS.md` rerun sections).
- **Watch the vocabulary.** The project moved from "truth" and "false benign" (early review notes) to
  "reference" and "reference-discordant", and its README forbids the older words. We should likewise
  avoid calling an original's output "truth".
- **Separate what a record shows from what it suggests.** "The pattern is what a stream that ends
  early gives, and it is not a record of a stream that did" (`results/complete_vs_april_databases.md`).
- **Say when the data do not decide.** "The data does not pick a value by itself", followed by the
  reason the default was chosen (`docs/ACMG.md`, "Choosing the BS2 prevalence threshold"); a gap
  "open by decision, not oversight" (same file, Limitations, item 13).
- **Give every number of a talk its source.** The deck's README has a table from each slide's
  number to the file and line it comes from, at a named commit, a list of every command shown with
  what it printed, "What is not in the deck, and why", and a list of what to check again if the
  manuscript changes (`docs/presentation/README.md`). We could keep the same for slides of our paper.
- **Declare AI use** by model and part; the project names only "Claude", and its statement is still a
  placeholder. We can do better at no cost (as fastvep.md says).

### 10.6 Reviewer objections and answers

1. *"Your checks are AI checking AI."* Answer: say which checks are by people (the comparison with
   the original is mechanical and needs no judgement; the hidden-test reviews are by a second model;
   a person checks a sample), unlike the ACMG draft, where every audit was a subagent.
2. *"Numbers in the text may be stale."* Answer: no number typed by hand; a guard as in Section 8.2.
3. *"Your reviews were tuned to the cases reviewed."* Answer: held-out set made before reading,
   spent once; fixes scored on unseen cases only.

### 10.7 Sentences our paper could cite, with places

All from a draft in a software repository; check the posted medRxiv version before citing.

- That agreement with a reference can stop showing progress while severe errors fall: ACMG draft,
  Section 4.1 ("The aggregate stopped rewarding the work"), Figure S1.
- That simple rules reach higher agreement than a careful classifier by accepting many more
  contradictions: ACMG draft, Abstract and Figure S4.
- That the draft discloses its scripts, figures and text as produced with Claude as a coding agent and
  not yet reviewed in full by the author: ACMG draft, Declarations (placeholder; cite only if the
  posted version keeps it).

## 11. Open questions, and what is still unread

- Does the posted medRxiv version keep the AI statement, name a model, and state which parts the
  author reviewed?
- Was the reviewer's round-7 note sent as written, and did the author edit the agent's notes before
  they went out?
- Answered: `verify_numbers.py` and the other manuscript checks are not run in continuous
  integration; the CI workflow runs only `cargo fmt`, `clippy` and `cargo test` (Section 4.2).
- The round-2 plan proposed recording the eight rows where the reviewer judged both ClinVar and
  fastVEP wrong as exclusions and reporting concordance "with and without them"
  (`docs/ACMG_EXPERT_REVIEW_ROUND2.md`, Section 6). We did not find such a figure in the draft; was it
  dropped, or is it in a data file we did not open?
- Which of the three records is right about the number guard's size (Section 6, the contradiction
  between `RUN_VERSIONS.md` and `results/v38_family_vs_v37.md`)? Only a run of the script would say.
- **Still unread (assigned):** of "the small result tables that the manuscript reads", all but three
  (Section 1): about 160 files of `manuscript/acmg/data/` and the result tables under
  `analysis/acmg_benchmark/results/` (run matrices, run tables, per-run CSV and TSV files). The
  scripts of `analysis/acmg_benchmark/scripts/` were read only to the end of their header, as
  assigned. The deck's scripts and styles were not read (its text and notes were). Everything else
  assigned was read in full (Section 1).

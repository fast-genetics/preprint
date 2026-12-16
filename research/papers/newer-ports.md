# Other recent ports, above all in statistical genetics (search of 16 December 2026)

The last point of issue 102: "a search for anything newer, above all in statistical genetics".

**Written by:** Claude Fable 5.2 (claude-fable-5-2), 16 December 2026.
**Not checked by a person.**

**What was read**
- In full: the README of flashlocus, pySusie, ldsR2 and treewas-rs, the validation page of treewas-rs, the Badread blog post.
- In part: the README and preprint source of ldsc-rs, the validation and differences pages of pySusie, the README of open-king, the modes page and the first part of the differences page of treewas-rs, and the OpenAI field report. That report has since been read in full; see [field-report-openai.md](field-report-openai.md), which also corrected this note.
- Nothing was installed, run or recomputed. Every number below is the authors' own.

**How it was searched.** Web search (seven queries) and GitHub repository search (about fifty queries, most for Rust).
GitHub search matches names and descriptions only, so ports with other wording, in other languages or without a public repository are missed.
"Not found" below means not found by this search.

## In short

1. **Rust ports of the same originals as three of our tools exist, and their authors report identical or nearly identical results.** They are flashlocus (susieR and coloc), pySusie (susieR) and ldsc-rs and ldsR2 (LDSC).
2. Several are only days or weeks old. The field is moving while we write, so this search must be repeated just before posting.
3. One port in a neighbouring field, treewas-rs, says openly that an AI model wrote it and that it was tested against the original in R.
4. So we must not claim to be the first to port a statistical-genetics tool with AI, nor the first to show identical results for one.
5. **treewas-rs already has several parts of our design, for one tool:** a mode that repeats the original's errors, a mode that corrects them, a numbered list of 13 errors with patches for the original, R's random numbers rebuilt bit for bit, and a correction offered to the authors of one original. None of these parts alone is new in our paper.
6. What we did not find anywhere: identical output shown for a whole set of such tools, and hidden tests by a second model that has not seen the port's own tests. popmix applies one method to eight originals, within tolerances; see [competing-tools.md](../competing-tools.md).

## The ports

| Port | Original | First commit or creation | What it reports about agreement | Does it say AI wrote it? |
|---|---|---|---|---|
| [flashlocus](https://github.com/huulocmedvnu/flashlocus) 0.3.1 | susieR 0.14.2 (`susie_rss`), coloc 5.2.3 (`coloc.bf_bf`), LD as in PLINK 1.9 | 31 October 2026 | Inclusion probabilities: largest difference 6e-8 on 200 simulated and 3e-5 on 396 real loci. coloc: 27,159 pairs, same pairs and lead variants, largest PP.H4 difference 5e-12. LD: largest difference 4.4e-16 on 396 windows | Nothing found in its documents |
| [pySusie](https://github.com/michael-denyer/pySusie) 0.3.0 | susieR 2.0.0 | 7 December 2026 | Aims for "bit-identical outputs" against pinned R builds, one each for Linux x86-64 and macOS arm64, with nightly random tests | The documents do not say. The repository has instructions for coding agents |
| [ldsc-rs](https://github.com/sharifhsn/ldsc) 0.5.0 | LDSC (Python) | 19 February 2026 | README: no difference with `--python-compat` on 18,627 variants of chromosome 22; regression identical for the same LD scores. Preprint text: per-variant LD scores correlate at 0.993 over 1.66 million variants in the mode tested there; standard errors differ by up to 4% | Not in the README or the preprint text. 97 of the last 100 commits have an AI co-author line |
| [ldsR2](https://github.com/Ararder/ldsR2) 0.5.1 | LDSC and the author's own ldsR | 4 December 2026 | "match ... to machine precision" (README; its methods page was not read) | Nothing found in the README |
| [open-king](https://github.com/Broccolito/open-king) 0.1.2 | KING 2.3.2 (relatedness) | 14 August 2026 | "All 480 captured reference invocations reproduce exactly, across 876 output files" | Not in the README. 58 of the last 100 commits have an AI co-author line |
| [treewas-rs](https://github.com/MrTomRod/treewas-rs) 1.1.1 | treeWAS (R; association in microbes) | 3 December 2026 | 280 random datasets against a patched R version: 274 identical within a relative 1e-9, 6 differ only in p-values at ties, 0 mismatches | Yes: "written largely by an LLM (Claude) under human direction, using the R package as an oracle" |
| [rust-fastqtl](https://github.com/huangnengCSU/rust-fastqtl) | FastQTL | 20 February 2026 | No comparison; its known differences "have **not** been benchmarked" | Yes: "Reimplemented by: GPT-5.3-codex and Claude-sonnet-4.6" |

Other finds, seen only as a search entry: `leohscl/ldsc-rust` (July 2025), `wjwei-handsome/ldscrs` (November 2024), `rlucas585/plink_rust` (February 2026), the crate `gsem-ldsc`.
**Superseded by a wider search on the same day:** [competing-tools.md](../competing-tools.md) adds prusie (susieR), fastMR (TwoSampleMR, in C++), JanusX (mixed models as in GEMMA) and empiROAR (a relationship matrix in SAIGE's format, LD clumping). For GCTA-COJO, hyprcoloc, popkin and PWCoCo still no port by others was found.

**Do not write that a project is AI-written unless it says so itself.** A co-author line in a commit shows that a tool was used, not how much of the work it did.

**Do not cite their numbers as checked.** We ran none of these tools.

## treewas-rs: the closest to our design

From its modes, differences and validation pages:
- **`upstream-r`** repeats the known errors of the published R package, to compare with published results. **`reference-r`** gives the results of a corrected R version, bit for bit except for continuous phenotypes. **`native`**, the default, uses its own random numbers and can differ from R.
- Every corrected error has a patch for the R package, so the corrected behaviour is also checked against R and not only against the port itself. **Our corrections have no such second check as a rule; it is worth copying.** The field report makes the same point: agreement with the original cannot show that a correction is right.
- It ran the published version and the corrected version of the original on 280 random datasets each.
- Two corrections were offered to the authors of phangorn, a package that treeWAS uses, as a pull request (open on 3 December 2026).
- Both R modes are planned to be removed in version 2.0.0. An exact mode is therefore not a promise for ever; our paper should say whether ours is.
- Differences from us: one tool; no hidden tests by a second model found in what we read; larger inputs are "not compared with R".

## What each means for us

- **susie_fast.** flashlocus ports the same susieR version (0.14.2). It reports small differences, where we report the same bits. pySusie ports 2.0.0, which susie_fast does not, and has strong tests: two pinned platforms, nightly random inputs and automated rules against arithmetic that changes the last bits.
- **coloc_fast.** flashlocus ports `coloc.bf_bf` of the same version (5.2.3) and compares 27,159 pairs.
- **ldsc_fast.** Two other Rust ports. ldsc-rs has a preprint text in its repository ("March 2026"). The README gives a bioRxiv citation with a note to add the DOI "after submission", and no posted preprint was found. Its faster default deliberately differs from the original, with a switch for agreement; our tools also separate an exact mode.
- **popkin_fast.** open-king is a related tool with a different method, not a port of popkin. It is a good example of honest reporting: it shows the analyses in which it needs 7 to 55 times more CPU time than KING.
- **plink_fast.** flashlocus compares its LD with PLINK 1.9 and PLINK 2 but does not port clumping.
- **All.** A user will ask why to choose ours. For the paper, a short supplementary table "Other ports of the same tools" would be fair and would answer it. A direct comparison of speed and agreement on the same data would be stronger, and is a question for issues 99 and 104.

## Two further sources worth citing

### OpenAI field report (PDF created 27 July 2026; no date is printed)

Li J, Rubinsteyn A, Feldman S, and others. *Scientific computing in the age of agentic AI: an exploratory field report.* 55 pages. [PDF](https://cdn.openai.com/pdf/scientific-computing-in-the-age-of-agentic-ai-an-exploratory-field-report.pdf)

- Eight case studies of coding agents on scientific software. Heng Li, Philip Ewels and Rob Patro are among the authors; the first and last authors are at OpenAI.
- **It is the broadest earlier work of this kind that we know of, and must be cited.** How closely agreement was checked differs by case: rustar-aligner against STAR on five fields of 10,000 yeast reads (99.815% for single-end and 99.883% for paired-end reads, after ties were set aside, p. 21); RustQC, called "numerically equivalent" without a count (p. 27); a Rust port of the R package bayesm, which agrees statistically, with means within 0.25 posterior standard deviations (pp. 42–43); and HI.SIM, changed in place in C and not a port, with byte-identical output as its target (pp. 53–55).
- **On checking:** agents work best "when the intended result could be checked against an external reference, such as byte-identical output" (p. 3). It warns that the checking code also needs review by people (p. 8).
- **On people:** in all but one project people built and judged the checks (pp. 3, 7–8). Our paper must say plainly who did this in our case.
- **On the original authors:** "Communication with existing maintainers should therefore begin well before a rewrite is ready for release" (p. 9). This bears directly on the open point between issues 59 and 107.
- **On too many ports:** it warns that cheap rewrites may divide users "between superficially similar tools" (p. 8). The table above shows this happening in our field.
- **On rewrites.bio:** Philip Ewels (Seqera) writes that his work on RustQC "led me to create rewrites.bio" (p. 25). This names the person behind the manifesto, which the website does not.
- He also reports that the original author of FastQC did not want the project replaced by a Rust version. The Rust version was released first; the speed gain was then also brought to the original in Java (pp. 8, 26–27).

### Badread (15 December 2026)

Wick R. *Badread: Python-to-Rust AI rewrite.* [Blog post](https://rrwick.github.io/2026/12/15/badread-rust.html)

- An author rewrites his own simulator of long reads with GPT-6.3 Astra in Codex.
- Version 0.5.0 gives exactly the same reads as the Python version for the same seed. The random-number generators of Python and NumPy had to be rebuilt for this. It is 11.6 times faster on one thread.
- Version 0.6.0 then drops exact agreement for fixes and more speed (20.6 times on one thread, 122 times on eight).
- **This is our design of an exact mode and an improved mode, done as two releases.** It supports the argument that exactness comes first and improvement second.
- He relied mostly on "exact-same-output tests", and calls unreviewed AI code "reckless, especially for scientific code".

## Proposals for people

1. **Issue 103:** word the claim around the set and the method, not around being first. For example: "We port eleven statistical-genetics tools with one method, and show for each how far its results are identical to the original's."
2. **Issue 103:** decide whether other ports of the same tools appear in the main text, in a supplementary table, or both. Leaving them out would be a serious gap.
3. **Issues 99 and 104:** decide whether flashlocus, pySusie and ldsc-rs are included in the benchmark as competitors.
4. **Issue 106:** repeat this search in the week before posting.
5. **Timing:** flashlocus says it has an accompanying manuscript, and ldsc-rs has a preprint text. Posting early has some value.

## Open

- The validation pages of ldsc-rs, ldsR2, pySusie and open-king should be read in full before any sentence about them enters the paper.

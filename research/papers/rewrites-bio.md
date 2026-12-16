# rewrites.bio: "A manifesto for bioinformatics" (principles for rewriting bioinformatics tools with AI)

## 1. Header

**Reference.** rewrites.bio. *A manifesto for bioinformatics: principles for rewriting bioinformatics tools with AI.* Website, https://rewrites.bio. The page says "Built by Seqera" and points to its source at github.com/seqeralabs/rewrites.bio (p. 17). Accessed 16 December 2026.

- **Authors.** No person is named anywhere on the 17 pages. The only maker named is the company Seqera ("Source on GitHub · Built by Seqera · Contributions welcome", p. 17). Nobody signs or endorses it: there is no list of signatories, supporters or organisations.
- **Version and date.** None on the page: no date of writing, no version number, no "last updated". What we read is a browser print (Chrome, A4, 17 pages) made on 16 December 2026 at 11:59.
  - Our reading: it existed before the Henriksson preprint (arXiv 2608.13029, so probably August 2026), which cites it (that paper's p. 14; see our note henriksson-2026-rust-translation.md). The AI Rewrite Dilemma of 17 April 2026 does not mention it. When it was first published, and whether it changed since, cannot be said from the print; the repository answers it (below).
- **Licence.** None stated on the page. The GitHub repository has the MIT licence.
- **What the GitHub repository adds.** (Added by the orchestrating agent, Claude Fable 5.2, 16 December 2026, from the GitHub repository.)
  - First commit 17 February 2026, under the name "RiiR.bio", renamed the same day. The release v1.0.0 (commit 3e8c179, 2 April 2026) says "Initial release of rewrites.bio on April 1st 2026".
  - So it was public before The AI Rewrite Dilemma (17 April 2026) and is not an answer to it.
  - Nearly all commits are by Phil Ewels; Edmund Miller and Angel Pizarro contributed, and some commits are by a coding agent ("Cursor Agent"). This is the commit record, not a statement of authorship.
  - In the OpenAI field report of 27 July 2026 (p. 25), Philip Ewels of Seqera writes that his work on RustQC "led me to create rewrites.bio". See newer-ports.md.
  - The page text was changed after v1.0.0 (for example on 21 and 30 May 2026). The latest commit we saw is e4177a3 of 16 June 2026. We read the print, not the text of v1.0.0.
- **How to cite.** The page gives no citation format, no DOI and no archived version. See section 10, "How to cite it".
- **Peer review.** None; a website.
- **How places are cited in this note.** "p. N" is a page of the 16 December 2026 print (the footer reads "https://rewrites.bio N/17"). Section numbers (§2.2 etc.) are the page's own and will survive another print; page numbers may not.

**Read by:** Claude Opus 5.5 (claude-opus-5-5), 16 December 2026.
- **Read in full**: all 17 pages, each as an image and as text. The four link targets in the PDF were extracted: rewrites.bio, the GitHub repository, seqera.io, and a "RustQC benchmark details" page.
- **Print faults, handled:**
  - On pp. 2, 3, 6, 9, 11, 12, 15 and 16, the first line(s) of text sit under the site header in the image. They were read from the text layer.
  - Pages 5 and 8 are mostly blank, and two drawings are cut across pages (pp. 4–5, 7–8).
  - Two interactive parts appear as still images: a "drag to swap" puzzle (p. 14) and a badge picker (p. 17).
- **Not read:** the linked RustQC benchmark page and any later version of the site. The reader did not go to the web; the orchestrating agent looked up the history, licence and contributors of the GitHub repository afterwards.
- **Checked by a person:** no.

## 2. In short

1. rewrites.bio is a one-page website of principles for people who rewrite bioinformatics tools with AI coding assistants. It calls itself "a suggestion" (p. 1) and ends: "These principles are a starting point, not a checklist" (p. 17).
2. Its case runs as follows (pp. 1–3):
   - AI makes rewrites possible "in days rather than years" (p. 1). Faster tools save compute, emissions and researchers' time.
   - But "Cheap code is not the same as correct code" (p. 2). A rewrite that silently gives different results "poisons every analysis built on it" (p. 2).
3. It rests on three commitments (§2, pp. 3–6): credit the original authors; emulate the original exactly; be transparent about AI.
4. Planning advice (§3, pp. 6–9): think big about architecture, but build in small steps, each checked against the original.
5. Building advice (§4, pp. 9–12): validate and benchmark on real data, build only the features that are needed and fail loudly on the rest, pin the original's version and document everything in the repository.
6. Stewardship (§5, pp. 12–16): name a responsible person, set up governance before release, keep file-level compatibility, release as open source after checking licences, and report bugs upstream with care. It says "Do not automate bug reports" and "Never use AI-generated test cases as evidence" (p. 16).
7. It gives one real example, RustQC, built by the same company: a 10 GB BAM in 00:14:54 against 15:34:00 for "Traditional tools" (p. 2). No other rewrite is named, and none is in statistical genetics.
8. The page itself gives no authors, date, licence or citation format (the repository gives the last three in part, see the Header), and no evidence beyond the RustQC box. Its weight is that of a community guideline (cited at least by Henriksson 2026), not of a study.
9. For us it is the closest thing to a standard that reviewers will hold our ports to. We meet its central demand (exact emulation, shown on large public data) more strictly than it asks. We fall short on:
   - its AI-disclosure detail;
   - a CHANGELOG.md;
   - one tool without a named responsible person;
   - platform claims;
   - and above all its rules on upstream bug reports, which ours break in two points.

## 3. Claims, with evidence and strength

| # | Claim (place) | Evidence on the page | Strength |
|---|---|---|---|
| C1 | AI assistants make it possible to rewrite established tools "in days rather than years"; "A wave of rewrites is coming" (p. 1) | None given | Assertion. The Dilemma independently says hours to days for one tool (its p. 1) |
| C2 | Speed matters at scale: "Ten wasted minutes per sample is decades of compute, annually" (nf-core/rnaseq on millions of samples, p. 1). Rewrites 10–50× faster "can save hundreds of tonnes of emissions" (p. 2) | No source for either number | Assertion, plausible arithmetic, no citation |
| C3 | RustQC: per sample on a 10 GB BAM, 15:34:00 for "Traditional tools" against 00:14:54. At 100,000 samples a year: 63× faster, 1.5 million CPU-hours saved, 98% less energy, about 150 t CO₂e (p. 2) | A box with a link to "RustQC benchmark details" (not read) | Our check: 56,040 s / 894 s = 62.7, consistent with "63x". "Traditional tools" is a sum over several tools (the Dilemma calls RustQC a rewrite of "multiple tools", its p. 1). The tool is the site maker's own product |
| C4 | "Fast code is now cheap. Scientific insight, validation, and trust are not." (p. 2) | — | Framing |
| C5 | AI code is "fluent and fast, but confidently wrong in ways that are easy to miss" (p. 2). "AI agents are unreliable for correctness" (p. 9) | No examples | Assertion. Our own records support it (section 10) |
| C6 | Risks: correctness, attribution, fragmentation. Fragmentation means competing rewrites with different behaviour, and abandoned projects that "block better alternatives" (pp. 2–3) | — | Argument |
| C7 | "The existing tools are correct, and that correctness is hard-won" (p. 3) | — | Premise. §5.4 itself expects rewriters to find bugs in the originals (p. 15), so the premise means trusted, not free of errors (our reading) |
| C8 | Identical outputs give "zero migration cost": a pipeline swaps tools with a one-line change and can roll back (p. 14) | — | Argument; sound |

## 4. Methods

Not applicable as a study. The page does not say how the principles were drawn up, who wrote them, or whether anyone was consulted. It invites discussion and contributions on GitHub (p. 17).

## 5. How equality with the original was checked

Not applicable: no rewrite is validated here. The page instead defines what equality should mean (§2.2, p. 4):
- deterministic tools: "byte-for-byte identical output files";
- floating-point tools: results within an acceptable precision "(defined by scientists, not convenience)";
- "Everything counts: header formats, column ordering, file naming, summary statistics".

The page does not deal with an original that is not deterministic itself. The output may change with threads, BLAS kernels or compiler settings, or depend on memory left unset. Our tools had to solve this:
- by pinning a reference build;
- and by running the original against itself (cojo_fast, coloc_fast, popkin_fast, pwcoco_fast and saige_fast VALIDATION).

That goes beyond the manifesto.

## 6. Benchmarks

Only the RustQC box (C3). For other people's benchmarks it asks for documented hardware, dataset, exact commands and output comparison. "Speed claims need evidence", and variation across data types should be shown (§4.1, p. 10).

## 7. Every figure and table

The page has 14 drawings; none is a data figure except the RustQC box.

| Page | Drawing | What it shows | Comment, and lesson for our two figures |
|---|---|---|---|
| p. 2 | RustQC box | Two clock times and four derived savings | Bold numbers with a link to the method. One measured pair is turned into yearly savings by assumption. Lesson: in Fig. 2, keep measured values apart from extrapolations, or leave extrapolations out |
| p. 4 | Citation diagram | "Your paper" → uses → fastalign-rs (rewrite) → built on → slowalign (original, DOI placeholder). A solid orange arrow is "Required citation" to the original; a dashed grey one is "Optional citation" to the rewrite | Clear, and the most quotable picture. Lesson: Fig. 1 can show "cite the original" in the same way. Our READMEs already say so in words (section 10) |
| pp. 4–5 | Puzzle pieces | Labels: good rewrite, exact same shape, fits; bad rewrite, close but wrong shape, does not fit | Decorative |
| p. 6 | README example, "AI Assistance Disclosure" | A model text naming the AI tools, the validation against "mytool v1.0", and the split: "The AI generated the implementation; humans defined the validation criteria and verified the results" (p. 6). Two badges, and a link to VALIDATION.md | A template. It asks more than our READMEs give (section 10, item R10) |
| pp. 7–8 | Before/after architecture | Twelve tools each reading one input, against a single pass | Decorative |
| p. 9 | Iteration loop | 01 pick one function → 02 write rewrite → 03 compare outputs, with a red "Mismatch" loop back to 02 and a green "Match → next function" | The core of our method too. Lesson: our Layout B for Fig. 1 (see tooluniverse.md) has the same loop, "until identical" |
| p. 10 | "Validation coverage" grid | Rows: organisms, platforms, hardware, edge cases. Each cell marked "tested" (green) or "not yet" (grey) | The best model for us. Lesson: the identity panel proposed for Fig. 2 (issue 103) could be such a grid. Rows: the 11 tools. Columns: answer key, public data, original against itself, held-out review, review by another maker's model, other platforms. Cells: tested / not yet. It shows the gaps honestly in one look |
| p. 11 | "Scope Definition — samtools rewrite (example)" | Four commands in scope; four out, each with a reason | The same idea as our AGENTS.md table "What of the original is here, and what is not" |
| p. 12 | Version timelines | Three tools with versions; a vertical line marks the version validated | Lesson: put the original's version next to each tool in Fig. 2 or its caption |
| p. 13 | Governance list | Before release: CONTRIBUTING.md, CHANGELOG.md, versioned tags. Ongoing: triage, re-validate, expand benchmarks, review PRs | A checklist (item R28) |
| p. 14 | "drag to swap" puzzle | Original and rewrite as interchangeable pieces | Interactive; decorative in print |
| p. 15 | "Open source" box | Transparency, continuity, accessibility, reproducibility ("Pinned versions require access to the source") | — |
| p. 16 | "Before Reporting a Bug Upstream" flowchart | Reproducible with the original? → verified with real data? → can you explain why? → report upstream. Each "No" branches to "Fix in your rewrite", "Verify first" or "Understand first" | Decision rules (items R32–R36) |
| p. 17 | Badge | "rewrites.bio | responsible rewrite", with copyable Markdown | Self-applied; nobody checks it |

## 8. How the page is built

- **Structure:** a title block and five numbered sections with 14 subsections:
  - §1 Introduction: 1.1 The opportunity, 1.2 The risk;
  - §2 Philosophy: 2.1–2.3;
  - §3 Planning: 3.1–3.2;
  - §4 Building: 4.1–4.3;
  - §5 Stewardship: 5.1–5.4;
  - then a closing line and the badge.
- **Length:** about 1,970 words. This is our count on the text layer, without page headers and footers, and includes the words inside drawings.

| Section | Words (approx.) |
|---|---|
| Title block | 48 |
| 1.1 The opportunity | 142 |
| 1.2 The risk | 129 |
| 2 Philosophy (lead) | 9 |
| 2.1 Credit the original authors | 106 |
| 2.2 Emulate exactly | 81 |
| 2.3 Be transparent about AI | 156 |
| 3 Planning (lead) | 27 |
| 3.1 Think big | 140 |
| 3.2 Work small | 103 |
| 4 Building (lead) | 29 |
| 4.1 Test and benchmark with real data | 110 |
| 4.2 Build only what you need | 155 |
| 4.3 Pin versions and document | 104 |
| 5 Stewardship (lead) | 33 |
| 5.1 Maintain and govern | 123 |
| 5.2 Preserve compatibility | 97 |
| 5.3 Release as open source | 153 |
| 5.4 Contribute upstream responsibly | 228 |

- **Style:** short imperative headings, bold lead words, call-out boxes, one pull quote: "The question is not whether it will happen, but whether it will happen well." (p. 3).
- **AI use, funding, conflicts:**
  - The page does not say whether AI helped write it.
  - No funding is stated.
  - Seqera, the maker, also makes RustQC, the only example (our reading: a mild conflict of interest that is not declared).
- **Typo:** "likw #aarch64" (p. 7).

## 9. Limits

**Stated**
- A "suggestion" (p. 1) and "a starting point, not a checklist", which "Every rewrite will weigh … differently" (p. 17).
- "Output comparison catches what you tested, not what you haven't" (p. 6).

**Seen (our reading)**
- **Who stands behind it.** The page names no authors, date, version or licence. The repository has a history, a release and a licence, but no statement of authorship, so it should not be cited as the view of named people.
- **Evidence.** One example from the maker's own product, and unsourced numbers (C2).
- **Written for sequencing pipelines.** Organisms, platforms, library preps, BAM files, nf-core, MultiQC.
  - Nothing on statistical methods: summary statistics, LD panels, random-number streams, BLAS-dependent linear algebra, R packages that return objects rather than files.
  - "Synthetic data … insufficient for validation" (p. 10) is argued from sequencing error profiles. In statistical genetics, simulation is a standard and partly necessary check.
- **No place for an original that is wrong.** §2.2 says changed outputs make "a different tool" (p. 4). §5.4 expects bugs to be found (p. 15). The page never says what a rewrite should do with an error it has found: reproduce it, fix it, or both behind a switch. Our two modes are one answer. The manifesto does not consider it.
- **Two principles collide, and the page does not say which wins.** "Emulate exactly" (§2.2) and "Never ignore: silently dropping flags or producing wrong output breaks trust" (§4.2, p. 11) conflict when the original itself ignores an option silently. Several of our exact modes face exactly this (section 10, item R22).
- **Tension inside §3.** "Think big" (fold neighbouring steps into one pass, p. 7) works against byte-identical intermediate outputs. The page only warns against an "unvalidatable monolith" (p. 7).
- **Not addressed:** nondeterministic originals (section 5); how to name a rewrite; how long a maintainer must commit; what to do when the original's authors object.

## 10. What it means for us

### Q1. Every principle, guideline, checklist item and requirement, with its page

Items are numbered R1–R37 for the table below. Quotes are only the decisive words.

**§1 and the opening of §2 (pp. 2–3)**, the three duties a rewrite inherits: "to match outputs exactly, to credit the work they stand on, and to be honest about what they have and have not validated" (p. 3). They are spelled out in R1–R13.

**§2.1 Credit the original authors (pp. 3–4)**
- R1. Make credit visible in the README and documentation (p. 3).
- R2. Credit them in papers and preprints (p. 3).
- R3. Credit them in downstream reports that use the rewrite's results (p. 3).
- R4. Keep a credits page with citations, DOIs, author lists and versions (p. 3).
- R5. Users who cite the rewrite should know to cite the original too. The original is a "Required citation", the rewrite an "Optional citation" (pp. 3–4).

**§2.2 Emulate exactly (p. 4)**
- R6. Same results. A rewrite that changes outputs, "even as "improvements", is a different tool", and cannot inherit the original's validation (p. 4).
- R7. Deterministic tools: byte-for-byte identical output files (p. 4).
- R8. Floating-point tools: within a precision "defined by scientists, not convenience" (p. 4).
- R9. "Everything counts": headers, column order, file names, summary statistics (p. 4).

**§2.3 Be transparent about AI (p. 6)**
- R10. Say when AI wrote the code. In the README and any paper, name the AI tools: "which were used and what role they played" (p. 6).
- R11. State the verification: how outputs were validated, against which version, on which data (p. 6).
- R12. State the gaps: where coverage is thin (p. 6).
- R13. "Commit to ongoing validation as new use cases emerge" (p. 6).
- The model README section (p. 6) adds that validation was "not by manual code review alone", and the role split quoted in section 7. It also offers two badges. These are an example, not a rule.

**§3 Planning (pp. 6–9)**
- R14. Think big: consider folding in upstream and downstream steps, sharing intermediates in memory, other hardware. GPU/TPU "only with robust validation". No "unvalidatable monolith" (p. 7).
- R15. Work small: tight loops, each step validated against the original before moving on. Start with the simplest function that produces testable output (p. 9).

**§4.1 Test and benchmark with real data (p. 10)**
- R16. Validate on real data; synthetic data are "insufficient for validation" (p. 10).
- R17. Test diversity: organisms, platforms, library preps (p. 10).
- R18. Test edge cases: empty files, single-read files, very large files (p. 10).
- R19. Document benchmarks so anyone can reproduce them: hardware, dataset, exact commands, output comparison. Show variation across data types (p. 10).

**§4.2 Build only what you need (p. 11)**
- R20. Audit usage and define the scope (p. 11).
- R21. "Fail loudly": an unsupported feature gives a clear error that points to the original (p. 11).
- R22. "Never ignore": no silently dropped flags, no wrong output (p. 11).

**§4.3 Pin versions and document (pp. 11–12)**
- R23. Every equivalence claim names the original's exact version (p. 11).
- R24. Document in the repository, "not a blog post": the versions validated against, the exact command lines, and the data (datasets, methodology and date) (pp. 11–12).
- R25. Have a policy for new upstream versions and tell users (p. 12).

**§5.1 Maintain and govern (p. 13)**
- R26. Someone is responsible, and this is visible before release (p. 13).
- R27. Ongoing: triage issues, re-validate when the original updates, expand benchmarks, review PRs and grow contributors (p. 13).
- R28. Governance before release: "CONTRIBUTING.md, CHANGELOG.md, versioned tags, changelogs, and a commitment to acknowledge issues" (p. 13).

**§5.2 Preserve compatibility (p. 14)**
- R29. Same file names, formats and parsing, so the rewrite is a drop-in that can be rolled back (p. 14).

**§5.3 Release as open source (pp. 14–15)**
- R30. Release as open source; closing the source "extracts value without contributing back" (p. 14).
- R31. "Check licenses before you start". Copyleft needs compatible licensing; whether a rewrite is a derived work depends on jurisdiction, so "err on the side of caution" (p. 15).

**§5.4 Contribute upstream responsibly (pp. 15–16)**
- R32. Before filing, "Verify manually with the original tool on clean, well-understood data" (p. 15).
- R33. Rule out your reimplementation, malformed input or a misread spec (p. 16).
- R34. "Never use AI-generated test cases as evidence" (p. 16).
- R35. "Do not automate bug reports". Maintainers are mostly volunteers, and a "firehose of issues burns out people" (p. 16).
- R36. The bar for filing: you "fully understand the problem yourself", you have a minimal reproducible example using the upstream tool, and you have considered contributing a fix. The flowchart adds "Verified with real data?" (p. 16).

**Closing (p. 17)**
- R37. Optional: add the "responsible rewrite" badge.

### Q1. Our organisation against each item

**What the verdicts mean**
- **All:** met by all eleven tools.
- **Some:** met by the tools named.
- **Not met:** met by none.
- **Not decidable:** our documents do not show it either way.

**What was read**
- For every tool: README, VALIDATION, BENCHMARKS and AGENTS.md; for pwcoco_fast also CORRECTIONS.
- The organisation's CONTRIBUTING and the port-tool and review-port skills.
- Issues 51, 53, 59, 98–107 of the skills repository.

**What was not read:** the docs/<TOOL>_NOTES.md files, the docs/releases/ files and the pull requests.

**A skill rule alone was never counted as "met".**

| # | Item (page) | Verdict | Evidence |
|---|---|---|---|
| R1 | Credit in README and docs (p. 3) | **All** | Each README, "Upstream and licence": the original, its version, its authors by name ("and colleagues" for some), its licence and the files ported. THIRD_PARTY.md for other code followed |
| R2 | Credit in papers and preprints (p. 3) | **Not decidable yet** | Our paper is not written. Issue 106 has the unticked step "Cite the original methods and tools, and thank their authors" |
| R3 | Credit in downstream reports (p. 3) | **All, with stale versions in some** | Each README, "How to cite", gives a copy-ready sentence for a methods section that names the original and its version. Stale: hyprcoloc_fast's sentence names v0.1.1 although the README describes v0.1.2 behaviour; ldsc_fast's names v0.1.2 although docs/releases/v0.1.3.md is listed; plink_fast's names v0.3.0 although its README reports fixes in 0.4.1; gemma_fast has a vX.Y.Z placeholder (no release). saige_fast's set-test sentence cites a 2022 paper that its own reference list lacks |
| R4 | Credits page with citations, DOIs, authors, versions (p. 3) | **All** (in the README, not a separate page) | READMEs, "How to cite" (papers with DOIs) and "Upstream and licence" (authors, versions) |
| R5 | Users told to cite the original (pp. 3–4) | **All** | "How to cite" in each README lists the original's papers first. pwcoco_fast README: "Please cite their paper, not this repository". The organisation's profile asks users to cite the original methods. Issue 59 still lists as unticked "the guidance to confirm with the original while the tools gain trust (#52)"; no README has it. The nearest is gemma_fast: "Until there is a release, use GEMMA itself for results you will publish" |
| R6 | Changed outputs make a different tool (p. 4) | **Some** | Met without any switch: plink_fast (one mode, no corrections, README) and popkin_fast (default equals exact wherever popkin returns numbers, README/VALIDATION). The other nine change outputs in their default mode on purpose and give the original only with `--exact`. Every difference is named and counted (README "Errors of the original that are fixed here"; pwcoco_fast CORRECTIONS) |
| | | | **Furthest from R6:** pwcoco_fast's default is a different method (cojo_fast and coloc_fast), recommended to "Most people" (README). It changes conclusions at H4 ≥ 0.8 in 5 of 1,063 and 2 of 600 pairs. mr_fast's default includes four "choices of method, decided by the maintainer" (README). gemma_fast's default speed-ups change last digits within set bounds, and a p-value near a threshold "can land on its other side" (README) |
| R7 | Byte-for-byte for deterministic output (p. 4) | **All, in exact mode on the Linux x86-64 reference, with named exceptions** | VALIDATION of each tool. Exceptions: cojo_fast (three undefined columns and the .log wording); gemma_fast (the sign of NaN in all-NaN multivariate runs); saige_fast (model file compared as an uncompressed R stream). Identity holds against a pinned reference build where the original varies: susie_fast (reference BLAS), saige_fast (one thread, Haswell kernels), pwcoco_fast (build A, because the README build has 16 possible outputs) |
| R8 | Precision "defined by scientists" (p. 4) | **All for exact mode (no tolerance is used). Not decidable where tolerances are used** | Exact modes require the same bits. Tolerances exist in three places: other platforms within 1e-9 (CONTRIBUTING, a rule of the maintainers); gemma_fast's default-mode bounds (VALIDATION); hyprcoloc_fast's default bound of 1e-9 (VALIDATION). None comes with a stated scientific reason |
| R9 | Headers, column order, file names, summaries (p. 4) | **Some** | Programs whose files are reproduced byte for byte: cojo_fast, ldsc_fast, plink_fast, gemma_fast, saige_fast, pwcoco_fast (`--exact`) (READMEs, VALIDATION) |
| | | | Ports of R packages (susie_fast, coloc_fast, hyprcoloc_fast, mr_fast, popkin_fast) compare the returned numbers bit for bit. Their R wrappers return the original's objects (READMEs). Their command-line tables are the port's own format, so for file layout the item does not apply as written |
| R10 | AI tools named, with "what role they played" (p. 6) | **Some** | Ten READMEs carry one line: "Written by Claude (Anthropic's AI model) under the direction of" a maintainer. No model version, no split of roles, nothing on what the person did |
| | | | Only pwcoco_fast's README names models and roles: port by Claude Opus 5.5; answer key and benchmarks by Claude Sonnet 5.5; orchestration by Claude Fable 5.2 |
| | | | saige_fast's VALIDATION names the porting and reviewing models for each review. plink_fast's and gemma_fast's VALIDATION leave the model names "for the maintainer to add" |
| R11 | Verification stated (p. 6) | **All** | README validation table plus docs/VALIDATION.md in each tool, naming the original's version and the data |
| R12 | Gaps stated (p. 6) | **All in the text; contradicted by badges in three** | Examples: susie_fast (campaign not rerun after the move to fast_core); cojo_fast (one correction not rerun on the public campaign "by decision of the maintainer"); coloc_fast and hyprcoloc_fast (other platforms not run); gemma_fast ("Not done yet"); ldsc_fast ("What was and was not run"); mr_fast ("What not to claim"); plink_fast (LD matrix on synthetic data only); pwcoco_fast ("What is not tested"); saige_fast ("Not measured: … real biobank data") |
| | | | Seven READMEs show a "platform-Linux \| macOS \| Windows" badge. For popkin_fast, saige_fast and pwcoco_fast the same READMEs say the other platforms were not run, only compile-checked. susie_fast and cojo_fast ran them for earlier versions only. In mr_fast the README says the bundled cases run on the three other platforms at every release, and AGENTS.md says no workflow runs there. In plink_fast, AGENTS.md says no release without them, yet 0.2.1 was released without them |
| R13 | Ongoing validation (p. 6) | **Some** | Ten AGENTS.md files say that CI runs the bundled answer key on Linux for each pull request; pwcoco_fast's AGENTS.md has no such statement. Public campaigns are rerun by hand, and not always: susie_fast's campaign was run with v2.0.0 and not rerun in full after the fast_core move; cojo_fast's missing-p correction was not rerun (VALIDATION) |
| R14 | Think big (p. 7) | **Some** (optional item) | susie_fast folds plink2's LD step in; mr_fast folds clumping in; saige_fast writes its matrix for four other programs; batch modes for many pairs, regions or traits in coloc_fast, hyprcoloc_fast, plink_fast, pwcoco_fast and mr_fast (organisation profile, READMEs) |
| R15 | Work small, each step validated (p. 9) | **Not decidable** | The port-tool skill prescribes an operation-for-operation port against an answer key built first. The tools' files show the resulting keys, not the order of work |
| R16 | Real data for validation (p. 10) | **All, with named parts on synthetic or bundled data only** | Public campaigns on 1000 Genomes, GTEx/eQTL Catalogue, GWAS Catalog, GEUVADIS and others, in every VALIDATION. Issue 51: identity rests on bundled and public data, simulated data serve time and memory |
| | | | Exceptions: plink_fast's LD matrix "on synthetic data only" (organisation profile); mr_fast's multivariable analysis and LD matrix on bundled cases only (VALIDATION); saige_fast has no real biobank data (BENCHMARKS) |
| R17 | Diversity (p. 10) | **Not decidable as written** | The item names organisms, platforms and library preps. Our analogues (ancestries, kinds of summary statistics, sizes) are documented per tool but not to a shared standard. Issue 100 plans European and African cohorts |
| R18 | Edge cases: empty, single-record, very large (p. 10) | **Some** | Damaged and unusual input appears in every answer key (VALIDATION) |
| | | | Empty inputs are shown in cojo_fast, coloc_fast, mr_fast, saige_fast, plink_fast and pwcoco_fast VALIDATION. They are not found in susie_fast, ldsc_fast, hyprcoloc_fast, popkin_fast or gemma_fast; gemma_fast lists its missing input classes under "Not done yet" |
| | | | Very large: saige_fast (to 400,000/800,000 people, partly estimated) and plink_fast (8.55 million variants) |
| R19 | Benchmarks reproducible; variation shown (p. 10) | **All** | Each BENCHMARKS names the machine, data, scripts or commands, threads and what ran at the same time. Each tool says where the original is good enough or the gain is small: e.g. susie_fast README, cojo_fast and coloc_fast BENCHMARKS, ldsc_fast and hyprcoloc_fast "When the gain is worth having", plink_fast "Where it is not faster" |
| R20 | Audit usage; scope defined (p. 11) | **All** | Each AGENTS.md opens with "What of the original is here, and what is not", with reasons |
| R21 | Fail loudly on unsupported features (p. 11) | **All, except where an exact mode copies the original's silence (R22)** | Unported options stop with a message and status 2: cojo_fast, mr_fast, gemma_fast, plink_fast, popkin_fast and saige_fast (AGENTS.md/README). susie_fast: an unknown argument stops the R call. coloc_fast, ldsc_fast and hyprcoloc_fast reject wrong command lines with status 2. pwcoco_fast stops in default mode only (see R22) |
| R22 | Never ignore silently (p. 11) | **Some** | Exact modes that reproduce the original's silence: pwcoco_fast `--exact` ignores unknown options as PWCoCo does (AGENTS.md); ldsc_fast accepts `--pickle` and `--return-silly-things` and does nothing, as the original (AGENTS.md); gemma_fast reproduces GEMMA's silent skipping of an option without a value (AGENTS.md); saige_fast gives partial results with exit status 0 on a truncated VCF/SAV, and uses HDS "without a word", as SAIGE (README) |
| | | | Our own silent faults, later fixed and disclosed: ldsc_fast make-annot 0.1.0–0.1.2; hyprcoloc_fast matrix names before 0.1.2; cojo_fast `--resume` before 2.2.2; saige_fast 0.11.0 ("An incomplete VCF row ended a scan silently", VALIDATION). By design every exact mode also reproduces the original's known wrong results, and documents them as corrections of the default mode. plink_fast has no default mode and reproduces PLINK's documented `--indep-pairphase` error above 256 variants (AGENTS.md). Our reading: this follows §2.2; the real conflict with R22 is the silent ignoring of options and input listed above. No silent behaviour of this kind was found for susie_fast, coloc_fast, mr_fast or popkin_fast (within what was read) |
| R23 | Exact original version named (p. 11) | **All** | READMEs: susieR 0.14.2/0.12.35, GCTA 1.95.4, coloc 5.2.3, CBIIT/ldsc commit 128f996, hyprcoloc 0.0.2 (commit), TwoSampleMR 0.7.14 + MRPRESSO 1.0, popkin 1.3.23, SAIGE 1.5.1/1.5.3, PLINK v1.90b7.2 and plink2 2.0.0-b.1.4, PWCoCo 1.1.1 (commit), GEMMA 0.98.5 |
| R24 | Versions, commands, data with date, in the repository (pp. 11–12) | **Some** | Versions and commands: all (VALIDATION "how to repeat it"; container recipes). Dates of the validation runs: saige_fast, plink_fast, gemma_fast and pwcoco_fast give them; ldsc_fast, susie_fast and mr_fast one or a few; cojo_fast, coloc_fast, hyprcoloc_fast and popkin_fast none in VALIDATION (popkin_fast's only date there is that of a popkin-suite commit) |
| R25 | Upstream-update policy, told to users (p. 12) | **Some** | susie_fast: `--susier-version` selects one of two releases; a new release "can be added beside" (AGENTS.md). plink_fast: stays on v1.90b7.2 now that PLINK 1.9 has left beta (v1.9.0–v1.9.2), and says "Tell the user which version a result matches" (README, AGENTS.md). For the others only the organisation's CONTRIBUTING (linked from every README) says a new upstream version is added beside the existing one |
| R26 | Responsible person visible before release (p. 13) | **Some (ten of eleven)** | Ten READMEs name the maintainer who directed the work; CONTRIBUTING says "that person answers for it". Two different maintainers are named, one for seven tools and one for three (mr_fast, plink_fast, gemma_fast). pwcoco_fast's README names models and an orchestrating session but no person |
| R27 | Triage, re-validate, expand, review PRs (p. 13) | **Not decidable** | Processes exist (issues in the skills repository, PR rules in CONTRIBUTING). No document states a commitment of time or a period of maintenance |
| R28 | CONTRIBUTING.md, CHANGELOG.md, versioned tags, changelogs, acknowledging issues (p. 13) | **Some parts** | CONTRIBUTING.md: all (linked from each README). CHANGELOG.md: none, by design: release notes are one file per version in docs/releases/ (AGENTS.md "Releasing", port-tool step 9). Versioned tags: tools with releases (CI tags on merge); gemma_fast has none (0.0.0). "Commitment to acknowledge issues": not found in any tool file |
| R29 | Drop-in compatibility (p. 14) | **Some** | Same command lines and files: cojo_fast ("Replace gcta64 by cojo_fast in your command and nothing else changes"), ldsc_fast, plink_fast, gemma_fast, saige_fast and pwcoco_fast `--exact` (READMEs). R-package ports are drop-in only through their R wrappers (susie_fast, coloc_fast, hyprcoloc_fast, mr_fast; popkin_fast reads the same filesets) |
| R30 | Open source (p. 14) | **All** | GPL-3.0-or-later; mr_fast GPL-3.0-only because MR-PRESSO is GPL-3 only (README) |
| R31 | Licences checked; copyleft compatible (p. 15) | **All for the outcome; "before you start" not decidable** | Each README, "Upstream and licence", states the original's licence and the port's. Whether this was checked before the work began is shown only by the skill |
| R32 | Verify manually with the original (p. 15) | **Not met** | Issue 53, decided 10 December 2026: the agent runs the example on the pinned original, and "The report claims no check by a person" |
| R33 | Rule out own fault, bad input, misread spec (p. 16) | **Not decidable** | Each error is recorded with a reproduction on the original in the NOTES files (marks named in AGENTS.md); we did not read them. susie_fast's coverage error is "shown with a 20-line script" (VALIDATION) |
| R34 | No AI-generated test cases as evidence (p. 16) | **Not met as worded** | Issue 53: the examples in our reports are written by an AI model and run on the original. Our reading: the evidence is the original's own output, but the case is AI-made, and the item allows no exception |
| R35 | Do not automate bug reports (p. 16) | **Partly** | Issue 53: "A maintainer of the organisation approves each report; the agent then files it from the maintainer's own GitHub account". Only silent wrong results and features that cannot run are reported. Each tool's reports go out together, by decision: "They are not spaced out: an error that is known and held back keeps giving wrong results to the original's users" (issue 53). On 15 December 2026, 17 issues and one comment went to eight projects; SAIGE received five issues and the comment. pwcoco_fast has no reporting statement in any document read, and is not in issue 53's lists |
| R36 | Understand it yourself; minimal example on the upstream tool; consider a fix (p. 16) | **Partly** | Issue 53 requires:<br>- a minimal example "on synthetic or public data that needs the original only", run on the pinned version;<br>- a check of the original's current source and issue tracker first;<br>- a suggested fix, folded below;<br>- AI authorship stated at the top.<br>Understanding the problem yourself is done by the model, not by a person (R32) |
| R37 | Badge (p. 17) | **None** | No document mentions rewrites.bio. The badge is optional and self-applied |

**Summary of the table** (our reading)
- **Strong, and beyond the manifesto:** R7 (exactness against a pinned reference, with the original run against itself) and R11, R19, R20, R21, R23.
- **Gaps that a reader of rewrites.bio will see:**
  - the AI disclosure (R10);
  - one tool with no responsible person (R26);
  - platform badges (R12);
  - silent behaviour kept for the sake of exactness (R22);
  - CHANGELOG (R28);
  - upstream reporting (R32, R34, R35).
- **The real conflict is R6.** Our default modes are, in the manifesto's words, different tools. Our answer is the exact mode plus a counted list of every difference. That answer is good, but the paper must say it plainly.

### Q1. What we should change before the freeze, ranked

A proposal for the maintainers. Issue 104 already lists 1 and part of 4.

1. **Held-out reviews for the seven tools without one:** susie_fast, cojo_fast, coloc_fast, ldsc_fast, hyprcoloc_fast, mr_fast, popkin_fast (issue 104). Where possible the reviewer should be a model of another maker.
   - Why another maker: saige_fast had six held-out reviews by Claude models, each with its findings fixed. The GPT-6 review of 0.11.0 then ran small further checks beyond its frozen set. They found silent wrong results, among them "The model used sex instead of disease" (150 of 321 responses changed by a quoted separator), and a validator that "returned success after printing a difference" (VALIDATION, "Independent review of 0.11.0").
   - This is the manifesto's "confidently wrong" (p. 2) in our own records.
2. **Bring the AI statement of every README to the level of §2.3 (R10, R26).**
   - Which model or models wrote the port, the answer key and the benchmarks, and which reviewed it.
   - What the person did.
   - Where the gaps are, one line pointing to them.
   - pwcoco_fast must name the person who directed it.
   - plink_fast and gemma_fast must fill in the missing model names in VALIDATION.
3. **Make the platform claims true (R12).**
   - Replace the "Linux | macOS | Windows" badge on popkin_fast, saige_fast and pwcoco_fast, and check it on susie_fast, cojo_fast, mr_fast and plink_fast.
   - Settle the mr_fast README/AGENTS contradiction and plink_fast's rule against its practice.
   - The ldsc_fast VALIDATION says the organisation stopped such runs; the badges should say so too.
4. **Decide how our upstream reports relate to §5.4 (R32, R34, R35), and write the decision down.**
   - Options: a person reproduces each example by hand before filing, or the paper says openly that the reports were written and run by an AI model and approved, not verified, by a maintainer.
   - Finish pwcoco_fast's marks (issue 104) and gemma_fast's.
   - Issue 53 decided to file each tool's reports together, not spaced out, so that known errors are not held back. The paper can give that reason in answer to the "firehose" warning.
5. **List, in each README, the silent behaviour that `--exact` keeps for exactness (R22):** pwcoco_fast (unknown options), ldsc_fast (`--pickle`, `--return-silly-things`), gemma_fast (option without a value), saige_fast (truncated VCF/SAV, HDS). Whether a warning can be added without breaking identity is for people to decide.
6. **Make the defaults clear at the top of each README (R6).** Only `--exact` (and plink_fast; popkin_fast where popkin returns numbers) gives the original's results; the default is a corrected, named variant. This matters most in pwcoco_fast and mr_fast.
7. **Fix the cite sentences (R3):**
   - hyprcoloc_fast, ldsc_fast and plink_fast name old versions;
   - saige_fast cites a paper missing from its list;
   - gemma_fast needs its first release.
   - Add issue 59's guidance to confirm results with the original while trust is built, if people still want it.
8. **Dates of validation runs in VALIDATION** for cojo_fast, coloc_fast, hyprcoloc_fast and popkin_fast (R24).
9. **One sentence per README on what happens when the original releases a new version (R25).** PLINK 1.9 leaving beta is the live case.
10. **CHANGELOG (R28):** either a short CHANGELOG.md that points to docs/releases/, or one line in CONTRIBUTING saying that docs/releases/ is the changelog. Cheap; it removes an easy objection.
11. **Empty-input cases** in the answer keys of susie_fast, ldsc_fast, hyprcoloc_fast, popkin_fast and gemma_fast (R18). Low.

Not a freeze item, but before posting: the short note to each original's authors (issue 59, unticked). Issue 107 says "No further contact is planned". The two issues disagree; see the Dilemma note.

### Q2. Who, when, licence, citation, examples, and what it says on each topic

- **Who wrote it, when, signatories, licence, citation:** see the Header. In short: the page names only "Built by Seqera", with no signatories and no citation format. The repository shows the first release on 1 April 2026 and the MIT licence.
- **Example rewrites named:**
  - one real one, RustQC (p. 2), Seqera's own;
  - invented ones: "fastalign-rs" built on "slowalign" (p. 4) and "mytool" (pp. 6, 11);
  - a samtools rewrite as a scope example (p. 11);
  - pipelines named, not rewrites: nf-core/rnaseq (p. 1) and MultiQC (p. 14).
  - **None is in statistical genetics.**
- **AI disclosure:** §2.3 (p. 6): say so in the README and any paper, with tools and roles, verification and gaps. Correctness "is determined by output comparison, not by who wrote the code - but users should know how it was built".
- **Credit to the original authors:** §2.1 (pp. 3–4): everywhere, with the original as the required citation. "This is how science tracks provenance" (p. 3).
- **Naming a rewrite:** not addressed. The invented example's name, fastalign-rs, carries no trace of slowalign. It warns only that "Compatible with mytool" is "meaningless" as a claim (p. 11).
  - Our reading: our names (`<original>_fast`) keep the provenance in the name. Henriksson's guide, by contrast, asks that a port be marked as not the original (see that note).
- **Versioning:** pin the original's version for every claim; have and announce an upstream-update policy (§4.3). Versioned tags and changelogs (§5.1). A "Validated vs mytool v1.0" badge (p. 6).
- **Validation:** §2.2 (definition), §3.2 (each step against the original), §4.1 (real data, edge cases), §4.3 (pinned versions, commands, data, dates), §2.3 ("Commit to ongoing validation").
- **Upstream contribution:** §5.4: careful, manual, never automated, with minimal examples and a fix if possible.
- **Maintenance:** §5 and §5.1. A rewrite "is not a one-time act"; you "owe" users continued correctness as upstream evolves, transparent governance and "responsible engagement with the original projects" (p. 12). Plus compatibility (§5.2) and open source so users "can fork if the project is abandoned" (p. 15).
- **Publication:** credit in "Papers and preprints" (p. 3); AI disclosure in "any paper" (p. 6). Validation records belong "in the repository (not a blog post)" (p. 11). Nothing on whether or how to publish a paper about a rewrite.

### For each of the eleven tools (one line each)

- **susie_fast:** strong on R7, R16, R23 and R25 (`--susier-version`). Gaps: AI line only (R10), no held-out review, campaign not rerun after the fast_core move (R13), no empty-input case shown.
- **cojo_fast:** strongest drop-in (R29) and an original-against-itself check. Gaps: AI line only, no held-out review, no dates in VALIDATION.
- **coloc_fast:** 72,825 public pairs. Gaps: AI line only, no held-out review, no dates, platforms not run since 0.1.2.
- **ldsc_fast:** byte-for-byte; a port bug disclosed. Gaps: accepts two options that do nothing (R22), stale cite sentence, no held-out review.
- **hyprcoloc_fast:** gaps: stale cite sentence, no dates, no held-out review.
- **mr_fast:** gaps: default includes method choices by a maintainer (R6), platform contradiction (R12), no held-out review.
- **popkin_fast:** cleanest on R6 (default = exact where popkin returns numbers). Gaps: platform badge (R12), no held-out review, no run dates (R24).
- **saige_fast:** the most reviewed tool, including a review by another maker's model. Gaps: silent partial results kept as in SAIGE (R22), platform badge.
- **plink_fast:** one mode (R6 met); several held-out reviews. Gaps: model names missing, stale cite sentence, the LD matrix validated on synthetic data only (R16).
- **pwcoco_fast:** best AI disclosure (R10) but no responsible person (R26). Default is a different method (R6); `--exact` ignores unknown options (R22); platform badge; no reporting statement (R35); no CI statement in AGENTS.md (R13).
- **gemma_fast:** honest "Not done yet" list. Gaps: unreleased (R28, R3), model names missing, default changes last digits (R6).

### For the main claim

The proposed claim (issue 103): "AI-written ports of trusted tools can be shown to give the original's results, and we show how, across a whole set of tools".
- It answers the manifesto's central worry ("Cheap code is not the same as correct code", p. 2) with exactly the evidence the manifesto asks for: output comparison against a pinned version on real data (§2.2, §4.1, §4.3).
- The manifesto's sentence "Correctness is determined by output comparison, not by who wrote the code" (p. 6) is the premise of our claim. We can cite it.
- **Limits:**
  - The claim holds for `--exact` (and plink_fast's single mode), not for the default modes (R6).
  - Its strength differs between tools with and without held-out reviews.

### For the issues

- **#99/#100 (systematic benchmarks, HAPNEST data).**
  - Issue 100 plans simulated genotypes as the input of the "systematic benchmarks and validation" after the freeze. Read against §4.1 ("insufficient for validation", p. 10), the paper should keep the identity counts on bundled and real public data (issue 51) and use the simulated cohorts for time, memory and scaling. Otherwise it should say plainly which counts come from simulated data.
  - HAPNEST builds people from real haplotypes. That meets the spirit of the manifesto's objection, which is about generated sequencing errors, but not its letter.
- **#104 (freeze):** items 1–11 above. Issue 104's "most severe errors … reported" should add pwcoco_fast and gemma_fast, and record how §5.4 is answered.
- **#105 (model comparison):**
  - The manifesto's "AI agents are unreliable for correctness" (p. 9) is the hypothesis that the pilot measures.
  - The pilot's held-out scoring is the manifesto's §2.3 caution ("catches what you tested, not what you haven't", p. 6) turned into an experiment.
- **#103/#106 (outline and writing):**
  - The AI-use statement of the paper should follow §2.3: which models, which roles, what people did, how it was verified, and the gaps.
  - The paper should cite every original paper (§2.1). The eleven "How to cite" sections give 25 distinct DOIs; see phenoscanner-v2.md for the budget.
  - The "Validation coverage" grid (p. 10) is a good model for the proposed identity panel.

### Objections a reviewer who knows rewrites.bio would raise, with honest answers

1. **"Your default modes change outputs; by §2.2 they are different tools."**
   - Answer: true, and on purpose. `--exact` gives the original's files or bits; the default fixes named errors.
   - Every difference is counted against `--exact` (READMEs; pwcoco_fast CORRECTIONS: 0 unexplained of 818).
   - The identity claim is made for `--exact` only.
2. **"Synthetic data are not validation."**
   - Answer: identity rests on bundled cases and public real data (issue 51; every VALIDATION).
   - The named exceptions (plink_fast's LD matrix, mr_fast's multivariable analysis, saige_fast at biobank scale) are stated as limits.
3. **"Your bug reports were drafted by an AI, use AI-made examples, and claim no human check."**
   - Answer: each was approved by a maintainer, run on the pinned original, limited to silent wrong results or features that cannot run, and labelled as AI-written (issue 53).
   - We do not meet "verify manually" (R32) and should say so, or change the practice.
4. **"The AI disclosure is one line."**
   - Answer: today, yes, except pwcoco_fast (models and roles), saige_fast (reviews) and the review sections of plink_fast and gemma_fast.
   - Change item 2 fixes this.
5. **"Who will maintain eleven tools?"**
   - Answer: two named maintainers, release and review rules (CONTRIBUTING), CI on every pull request, and new upstream versions added beside old ones.
   - No time commitment is documented (R27). The honest answer is that we cannot promise more than the open-source licence allows: anyone can fork (§5.3).
6. **"Platforms are claimed but not tested."**
   - Answer: correct for some badges. Fix before the freeze (item 3).
7. **"Exactness means little if the original is not deterministic."**
   - Answer: we measured the original against itself and pinned a reference. Examples:
     - GCTA: 160 of 4,600 repeated runs differ only in undefined columns (cojo_fast VALIDATION);
     - SAIGE: 4 of 22 runs on AVX-512 differ below 1e-4 (saige_fast VALIDATION);
     - PWCoCo's README build: 16 possible outputs (pwcoco_fast VALIDATION).
   - This goes beyond what the manifesto asks.

### How to cite it

**What we found.** It is a website without named authors or a DOI. Its repository has a release (v1.0.0, 1 April 2026), later changes, and the MIT licence.

**Suggested form** (to be confirmed by a person):

> Seqera. rewrites.bio: a manifesto for bioinformatics. Principles for rewriting bioinformatics tools with AI. First released 1 April 2026. https://rewrites.bio (source: https://github.com/seqeralabs/rewrites.bio, commit [commit]), accessed [date].

**Permanent copy.** The text names none: no DOI, no Zenodo record, no archived snapshot. Two possible stable references:
- a commit of the GitHub repository at the date we cite (available; the latest we saw is e4177a3);
- a web-archive snapshot of the same date (not checked).

Before quoting, compare the quote with that commit, because the wording has changed over time.

Our own PDF print may not be put into the repository: the preprint's AGENTS.md forbids copied text of other papers.

### Sentences our paper could cite, with exact place

| Quote | Place | For which point of ours |
|---|---|---|
| "Cheap code is not the same as correct code." | §1.2, p. 2 | Why proof of identity is needed |
| "AI-generated implementations are fluent and fast, but confidently wrong in ways that are easy to miss." | §1.2, p. 2 | Why a held-out review by a second model is part of the method |
| "A rewrite that silently produces different results poisons every analysis built on it." | §1.2, p. 2 | Why exact mode exists and why silent faults are the reporting threshold |
| "A rewrite that changes outputs, even as "improvements", is a different tool." | §2.2, p. 4 | Why corrections live in a separate default mode, and the exact mode reproduces the original |
| "byte-for-byte identical output files" / precision "defined by scientists, not convenience" | §2.2, p. 4 | Our definition of identity, which is stricter for floating point (same bits) |
| "Correctness is determined by output comparison, not by who wrote the code" | §2.3, p. 6 | The premise of the main claim |
| "Output comparison catches what you tested, not what you haven't." | §2.3, p. 6 | Limits; held-out sets |
| "Every equivalence claim is implicitly about a specific version." | §4.3, p. 11 | Pinned originals and version-stamped cite sentences |

## 11. Open questions and what to read next

- **The GitHub repository seqeralabs/rewrites.bio:** answered for dates, licence and contributors (see the Header). Open: whether the quotes above are word for word in the commit that we cite.
- **The RustQC benchmark page:** only if we compare our benchmark reporting with theirs.
- **Whether Seqera or the site lists rewrites that follow it:** a possible place for our tools after the preprint. People decide whether to add the badge (R37). It is self-applied, so it adds no evidence.
- **For people to decide (from the table):**
  - whether reports upstream should be checked by hand (R32);
  - whether exact modes should warn where the original is silent (R22);
  - whether to add a CHANGELOG.md (R28).
- **Not read by us:** the NOTES files of each tool, the docs/releases/ files and the pull requests. They would settle R13, R27, R28 and R33 more firmly.

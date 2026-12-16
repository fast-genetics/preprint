# ToolUniverse (Nature Methods Correspondence, its Supplementary Information, the arXiv preprint and Supplementary Data 1)

## 1. Header

**Reference.** Gao S, Zhu R, Sui P, Kong Z, Aldogom S, Huang Y, Noori A, Shamji RMAV, Parvataneni K, Tsiligkaridis T, Zitnik M. ToolUniverse: an open platform for democratizing AI scientists. *Nature Methods* (Correspondence), 2026. https://doi.org/10.1038/s41592-026-03412-3

- **Version and date.** The PDF carries an online-publication stamp of 7 December 2026; its text layer still reads "Published online: xx xx xxxx" (Corr. p. 3). No volume or page numbers are given.
- **Peer review.** Yes. The journal names the reviewers: Timo Lassmann, who co-reviewed with Kevin Chen, and Martin Zhang (Corr. p. 3).
- **Supplementary Information.** 43 PDF pages, printed S1 to S42, marked "In the format provided by the authors and unedited". It holds Supplementary Notes 1 to 9, Supplementary Figures 1 to 9, Supplementary Tables 1 to 5 and 14 supplementary references.
- **Supplementary Data 1.** A spreadsheet with two worksheets, "Identity inventory" and "Tool mapping" (SI p. S41). We read both as tab-separated text.
- **Preprint.** arXiv:2509.23426v3 [cs.AI], 7 August 2026, 46 pages (arXiv v3 p. 1). The earlier versions v1 and v2 were not in the material and were not read.
- **Licence.**
  - Code: Apache License 2.0 (Corr. p. 3).
  - Release: v1.3.1, archived at https://doi.org/10.5281/zenodo.21121729 (Corr. p. 3).
  - Counts: they refer to a "July 2026 snapshot", repository commit a8a1e297d15f0bb09656e227d7cedf8f15110236 (Corr. p. 3).
  - Article: no licence is stated on the pages read.
- **How places are cited in this note.**
  - "Corr. p. N" is a page of the journal Correspondence (3 pages).
  - "SI p. SN" is a printed page of the journal Supplementary Information.
  - "arXiv v3 p. N" is a PDF page of the preprint. Its supplement pages are printed S1 to S38, so S-number = PDF page − 8.
  - "Data 1, Identity inventory" and "Data 1, Tool mapping" are the two worksheets.

**Read by:** Claude Opus 5.5 (claude-opus-5-5), 16 December 2026.
- **Read in full**, every page image and every page text:
  - the Correspondence, 3 of 3 pages;
  - the journal Supplementary Information, 43 of 43 pages;
  - the arXiv v3 preprint, 46 of 46 pages.
- **Figure 1** was rendered at 220 dpi and inspected panel by panel, in both its journal version and its preprint version.
- **Identity inventory**: read in full, 167 rows.
- **Tool mapping**:
  - The header and every row about genetics or statistics were read, about 130 rows.
  - All 2,777 rows were counted by script.
  - The remaining roughly 2,650 rows (drug labels, protein databases and the like) were not read one by one.
- **Not read:** the ToolUniverse code repository (another note covers it), arXiv v1 and v2, and the cited works.
- **Not checked by a person.**

## 2. In short

1. ToolUniverse is an open-source Python platform that gives AI agents ("AI scientists") one standard way to find, call, combine, create and improve scientific tools.
2. Each tool has a natural-language description, a typed schema for inputs and outputs, and one call format, whether it is a database query, a machine-learning model or a script.
3. The journal version reports 2,777 tools as of July 2026, plus over 130 "scientific skills" (Corr. p. 1).
4. The supplement says plainly what that count means:
   - 2,777 distinct names stand for 454 upstream API or service entries and 167 software, model or method identities.
   - Of the 167, 41 are methods that ToolUniverse re-codes itself (SI p. S41, Table 5).
   - "Registration and static code inspection do not establish runtime availability or algorithmic equivalence" (SI p. S41).
5. Correctness rests on a review whose form depends on where a tool comes from, ending in expert review of input–output traces (SI p. S13). No counts, tolerances or comparisons with original software are reported.
6. The one quantitative test is an accuracy benchmark (SI pp. S14–S16), with and without ToolUniverse:
   - Claude Code with Claude Opus 4.8 rises from 56.7 to 78.3 on LAB-Bench DbQA (60 items).
   - Codex with GPT-5.5 rises from 81.1 to 92.8 on DbQA (mean of three runs).
   - Both also improve on SeqQA (70 items) and beat the reported Biomni scores.
7. No speed, memory, token or cost figures appear anywhere.
8. **Genetics in ToolUniverse** (Data 1):
   - Mostly look-ups: GWAS Catalog, Open Targets, gnomAD, LDlink, FinnGen and PheWeb.
   - A few local re-implementations: coloc.abf, three MR estimators, Wakefield ABF fine-mapping, a "simplified" FST, an HWE test and S-PrediXcan.
   - LDSC as a remote service whose "deployment availability is not tested".
   - Nothing for SuSiE, COJO, HyPrColoc, PWCoCo, popkin, SAIGE, PLINK, GEMMA or MR-PRESSO.
9. **As a model for our paper**, the Correspondence:
   - has an 803-word main text in 7 paragraphs with no headings;
   - has one dense, flat, two-level overview figure and a 334-word caption;
   - sends nearly every claim to a ~13,500-word supplement.
10. **The arXiv v3 we received is not a "long preprint".** It already has the short form: a 952-word main text and the same supplement minus Table 5.

## 3. What is claimed, claim by claim

| # | Claim | Where | Evidence offered | Strength |
|---|---|---|---|---|
| C1 | AI scientists are mostly bespoke and hard to reuse because tools and data lack standard interfaces | Corr. p. 1, para 1 | References 2 and 3 (Boiko 2023; Swanson, Virtual Lab 2025) | Framing, argued not measured |
| C2 | ToolUniverse holds 2,777 tools as of July 2026 | Corr. p. 1; SI p. S30, Table 2 | Table 2: direct enumeration of the main branch on 7 July 2026, one primary category per tool. The sum checks: 89+45+179+4+16+3+7+2,421+9+4 = 2,777. Commit given (Corr. p. 3) | Strong as a count of names. Table 5 and Data 1 show what a "tool" is (C3) |
| C3 | The tools represent "454 upstream API or service entries and 167 distinct software packages ... models or methods" | Corr. p. 1; SI p. S41, Table 5 | Table 5; Data 1 lists all 167 identities and maps all 2,777 names | Strong and unusually careful. The main-text wording ("software packages") is looser than the table's ("software, model or method identities"). See section 5 |
| C4 | Each tool implements an AI–tool interaction standard (description, typed schema, back-end-agnostic call) | Corr. p. 1; SI pp. S2–S3, Supp. Figs 3–6 | Schema description and one example (ChEMBL similarity search) | Design statement, plausible |
| C5 | Six modules: Manager, Finder, Caller, Composer, Discoverer, Optimizer | Corr. p. 1; Fig. 1b–g; SI pp. S3–S8 | Descriptions, code examples (Supp. Figs 7–9) | Descriptive |
| C6 | "We benchmark Tool Finder's three search strategies and interchangeable open and hosted embedding encoders", adding good encoders as options | Corr. p. 1; also arXiv v3 p. 2 | **None in the supplement.** Note 3.2 describes the methods only (SI pp. S4–S5); no Finder results anywhere | Unsupported in the material read |
| C7 | With ToolUniverse, an agent or language model outperforms the same agent without it and a purpose-built biomedical agent (Biomni) | Corr. p. 1; SI pp. S14–S16, Supp. Fig. 2 | LAB-Bench DbQA (60) and SeqQA (70) items; two agent settings; Codex 3 runs, Claude 1 | Moderate. Small item sets; conditions differ in prompt as well as tools; two scores cannot be single-run fractions of the stated item counts; Biomni numbers are taken from its paper (section 6) |
| C8 | The improvement is "a general property of ToolUniverse" and does not depend on the model or framework | SI p. S14 | Two settings (Claude Code/Opus 4.8; Codex/GPT-5.5) | Weak: two settings are a small basis for "general" |
| C9 | ToolUniverse "verifies, logs and governs tools", confirming "through test cases and input–output trace review that each functions as described before use" | Corr. p. 1; SI p. S13 | Process description in Note 7, with one example per provenance class | Weak as evidence: no numbers. Contrast with Table 5 and with Data 1, where the column runtime_execution_tested is False for all 167 identities |
| C10 | Community tools and skills need protocol conformance, typical- and edge-case tests, expert review of input–output traces and quality thresholds | Corr. p. 1; SI p. S13 | Policy statement | Policy, not result |
| C11 | Skills run end-to-end analyses from one plain-language request, "with every number traceable to the tool that produced it" | SI pp. S11–S13; case studies SI pp. S17–S23 | Worked examples (TP53 sequence; DESeq2 on the airway data) and three case studies from "live tool executions" | Illustrative. No comparison of these numbers with an independent analysis is shown |
| C12 | The platform supports reproducibility (versioned tools, audit logging) and safety (human-in-the-loop oversight) | Corr. p. 1; SI pp. S22–S23 | Feature statements | Descriptive |
| C13 | Two uses: training models by reinforcement learning (ATHENA, TxAgent) and extending existing agents (Virtual Lab, Medea, GeneAgent) | Corr. p. 1; SI p. S10 | Citations to the authors' and others' work | Cited, not shown here |

Two self-limiting statements carry much weight and should be cited exactly:
- "ToolUniverse orchestrates rather than certifies" (SI p. S23).
- It "does not by itself certify scientific correctness, and the scientist remains in the loop" (SI p. S23).

## 4. Methods in detail

**The platform** (SI Notes 1–3, pp. S1–S8)
- **Tool Manager** registers local tools with a decorator `register_tool` (Supp. Fig. 7). It registers remote tools through MCP (the Model Context Protocol, a standard by which AI clients call external tools).
  - The text names the remote decorator `register_remote_tool` (SI pp. S3–S4).
  - Supp. Fig. 8 shows code using `register_mcp_tool` (SI p. S27).
  - The preprint has the same mismatch (arXiv v3 SI pp. S4 and S26).
- **Tool Finder** uses three strategies (SI pp. S4–S5):
  1. Keyword search: TF-IDF (a word-weighting score) with stop words, suffix rules and bonus weights for name and phrase matches.
  2. In-context search by a language model, which is given the tool list.
  3. Embedding search with a fine-tuned GTE-Qwen2-1.5B model, trained on pairs of synthetic queries and tool descriptions.
- **Tool Caller** works through four interfaces: Python, the ToolUniverse API, MCP and HTTP (Corr. p. 1; SI p. S5). It validates arguments against the schema, then dispatches to the tool's `run()` method (Supp. Fig. 6).
- **Tool Composer** has a `compose()` function that chains tools in sequence, in parallel or in loops (SI p. S5). The example (Supp. Fig. 9) runs three literature searches (Europe PMC, OpenAlex, PubTator3) and passes the results to a summarising agent.
- **Tool Discoverer** (SI pp. S6–S7) is an agentic workflow with three parts:
  - SpecificationGenerator, ImplementationGenerator and QualityEvaluator.
  - It searches GitHub, PyPI and existing tools for reference implementations, then writes a tool definition and code.
  - It scores the result 0–10 on five dimensions, with "a target minimum of 9/10 for deployment-oriented settings" (SI p. S7).
  - "Limited human intervention" refers to the generation loop and "does not bypass human review" (SI p. S6).
- **Tool Optimizer** (SI pp. S7–S8) uses LLM agents to rewrite tool and parameter descriptions:
  - A TestCaseGenerator, a DescriptionAnalyzer and a DescriptionQualityEvaluator, scoring six criteria 0–10.
  - It stops at a threshold "typically 8.0/10" or after a default 3 rounds.

**How AI is used, as the paper describes it**
- AI agents generate new tools (Discoverer) and rewrite descriptions (Optimizer).
- "Automated optimizer and checker tools" test each tool on generated sample inputs before expert review (SI p. S13).
- There is no statement of how much of the 2,777 tools or 130 skills was written by AI models or by people.
- There is no statement of AI use in writing the paper, in the Correspondence or in the preprint.
- The author contributions list only human roles. Nine co-authors "contributed to checking individual tools, conducting human expert review of input–output traces, and assisting with tool implementation" (Corr. p. 3).
- *Our reading:* given the Discoverer and the size of the catalogue, AI-generated tool code is probably common, but the paper does not quantify it.

**Building AI scientists** (SI Note 4, pp. S8–S10)
- Install with `pip install tooluniverse`, connect a model, then instruct it.
- Configuration examples are given for the Claude desktop app and for Gemini CLI, both through MCP. Supp. Fig. 1 shows a "Claude Sonnet 4" chat with a ToolUniverse connector badge "2000+".
- Specialised agents (TxAgent, GeneAgent, SpatialAgent) can use it at inference time or as a reinforcement-learning environment (SI p. S10).

**Skills** (SI Note 6, pp. S11–S13; Table 4, pp. S32–S40)
- 130 named workflows (our count of Table 4: 130), in 11 groups.
- Who wrote them, and how they are tested, is not stated beyond the general policy of Note 7.

**People's part, costs, time.** The only description of people's work is the author-contributions line above. No person-hours, compute costs, API or token costs or wall time are reported for building, reviewing or benchmarking.

## 5. How equality with the original was checked

**In the fast-genetics sense (a port compared with its original, number by number): not done and not claimed.** What the material does say:

- **Provenance-based review** (SI Note 7, p. S13). Four steps:
  1. Automated validation on generated typical and edge inputs.
  2. Human review whose form depends on provenance:
     - Wrappers of authoritative data sources: the review checks that ToolUniverse "returns the same records as the original source". Example: the openFDA tools.
     - Tools backed by a peer-reviewed method: the review confirms the tool "reproduces the published behavior on reference inputs". Example: Boltz-2 docking.
     - Developer-maintained models: joint evaluation with the developers. Example: ESM Cambrian with EvolutionaryScale.
     - All other tools, including in-house calculators: experts review "representative input-output traces". Examples: enzyme-kinetics and statistical-test utilities.
  3. Decision.
  4. Maintenance and bug reports.
- **What is not given:**
  - how many tools went through which path;
  - which reference inputs were used;
  - what "reproduces" means (equal, within a tolerance, or plausible);
  - who chose the tests;
  - results or failures;
  - any released record of the reviews.
- **The counting audit** (SI p. S41, Table 5; Data 1). Done for the journal at commit a8a1e297. It separates:
  - 156 identities with computation interfaces: 115 third-party implementations and 41 "locally implemented named analyses";
  - 11 that only query precomputed outputs (for example PINNACLE and Transcriptformer, "without implying inference execution");
  - 163 package-information entries that "do not establish execution";
  - 31 remote registrations (26 distinct models or methods).
- **Its key sentence:** "Registration and static code inspection do not establish runtime availability or algorithmic equivalence" (SI p. S41).
- **In the Identity inventory:**
  - The column runtime_execution_tested is False for all 167 identities (our script count).
  - Every local re-implementation of a published method carries the note "Named published method implemented in ToolUniverse; does not establish integration of the original software package". Examples: coloc.abf, Wakefield ABF, GSEA, GSVA, S-PrediXcan, Nei-Gojobori dN/dS, decoupleR ULM.
  - Every clinical score carries "no clinical validation or execution validation is claimed".
- **The genetics re-implementations** (Data 1, Identity inventory):

| Method in ToolUniverse | Identity, coverage mode | Tool name | Note in the inventory |
|---|---|---|---|
| coloc.abf | METHOD, local re-implementation | `Coloc_abf_test` | does not establish integration of the original software package |
| IVW, MR-Egger, weighted-median MR | METHOD ×3, local re-implementation | `MR_estimate` | one wrapper returns all three published estimators; Wald ratio and heterogeneity helpers not counted |
| Wakefield ABF fine-mapping | METHOD, local re-implementation | `Finemap_credible_set` | does not establish integration of the original software package |
| FST | METHOD, local re-implementation | `PopGen_fst` | "Simplified FST estimator" ... "without evidence of the full original estimator or package integration" |
| Hardy–Weinberg test | METHOD, local re-implementation | `PopGen_hwe_test` | generic note (named analysis implemented in ToolUniverse) |
| S-PrediXcan | METHOD, local re-implementation | `SPrediXcan_associate` | does not establish integration of the original software package |
| Fixed-effect and DerSimonian–Laird meta-analysis | METHOD ×2, local re-implementation | `MetaAnalysis_run` | generic note |
| LDSC (h2, rg) | SOFTWARE, remote implementation | `run_ldsc_heritability`, `run_ldsc_genetic_correlation` | "Configured remote compute implementation is present; deployment availability is not tested" |
| inbreeding, haplotype count, `Statistics_test`, `expression_anova_per_gene` | no identity (Tool mapping: OTHER_BUILTIN_COMPUTATION) | as named | "Custom workflow/general calculation; not automatically an integration of software referenced in its name" |

- **No comparison** of any of these with the original software (R coloc, TwoSampleMR, ldsc, the Weir–Cockerham estimator and so on) is reported anywhere in the material read.
- **Independent checks.** The reviewers asked for the coverage table: "as the reviewers requested" (SI p. S30). Table 5 and Data 1 are absent from arXiv v3 (arXiv v3 p. 9 lists Tables 1 to 4 only), so they were added between v3 and publication.
  - *Our reading:* the very careful hedging in Table 5 and Data 1 looks like a response to review. The paper does not say so for Table 5.

## 6. Benchmarks

**There is no speed or memory benchmark.** ToolUniverse makes no performance claims. The one benchmark measures task accuracy (SI Note 8, pp. S14–S16; arXiv v3 SI pp. S15–S16).

- **Tasks.** Two LAB-Bench subtasks (Laurent et al. 2024):
  - DbQA: database questions, 60 items.
  - SeqQA: sequence questions, 70 items.
  - These are the items Biomni released, with Biomni's option construction and scoring "without modification". The authors say their reconstruction reproduces Biomni's items and gold answers "item for item" (SI p. S14).
- **Systems.**
  - Claude Code with Claude Opus 4.8, with and without ToolUniverse.
  - Codex with GPT-5.5, with and without; each question goes to a fresh Codex process.
  - Biomni: its reported accuracies, not re-run.
  - In the Codex setting the ToolUniverse condition gets "the same tool-use instruction" and the baseline gets "only the benchmark prompt" (SI p. S14). So the two conditions differ by an instruction as well as by tools. The Claude prompts are not described.
- **Repeats.** Codex: three independent runs per condition, mean ± sample SD. Claude and Biomni: point estimates (Supp. Fig. 2 caption, SI p. S16).
- **Results** (SI pp. S14–S15):

| | DbQA (60) | SeqQA (70) |
|---|---|---|
| Biomni (reported) | 74.4 | 81.9 |
| Claude Code, Opus 4.8 | 56.7 | 94.3 |
| Claude Code + ToolUniverse | 78.3 (+21.6) | 99.5 (+5.2) |
| Codex, GPT-5.5 (mean of 3) | 81.1 | 91.4 |
| Codex + ToolUniverse (mean of 3) | 92.8 ± 1.0 (+11.7) | 96.2 ± 1.6 (+4.8) |

- **SDs.** Codex SDs are "at most 3.5 points", and 1.0 on DbQA with ToolUniverse (SI p. S15).
- **Refusals.** The Claude model refuses some questions on safety grounds and these count as wrong in both conditions (SI p. S15). The number of refusals is not given.
- **Not reported:**
  - hardware, dates and harness versions;
  - prompts (beyond the sentence above) and temperature;
  - tokens, cost and wall time;
  - which tools the agents called;
  - per-item results;
  - any statistical test.
- **What our arithmetic shows.**
  - With 60 and 70 items, a single run can only score multiples of 1/60 (1.67 points) or 1/70 (1.43 points).
  - 56.7 = 34/60, 78.3 = 47/60 and 94.3 = 66/70 fit.
  - The Codex means fit three-run totals: 146/180, 167/180, 192/210, 202/210.
  - But **99.5 on 70 items is not possible for one run**: 69/70 = 98.6 and 70/70 = 100. The caption says the Claude values are point estimates.
  - **Biomni's 74.4 and 81.9 are not fractions of 60 or 70 either.**
  - *Our reading:* these may be averages over runs, or the denominators may differ. The paper does not explain, so the evidence is weaker than it looks.
- **What the benchmark is said to evaluate.** Note 8 says it evaluates the "higher-level modules (Tool Composer, Tool Discoverer, and Tool Optimizer)" (SI p. S14).
  - *Our reading:* the design varies only the presence of the whole toolset. It does not isolate those modules.

## 7. Every figure and table

### Main Figure 1 (Corr. p. 2): "ToolUniverse platform"

**Placement and size**
- The figure fills the full page width and about the top 56% of page 2.
- The caption runs below it in two columns: 334 words, 178 for panel a and 156 for b–g and the abbreviations.
- About 150 words of text sit inside the figure (our count).

**Panel a** (the top band, about 38% of the figure height). Read left to right.
- **Three pale-blue blocks** (fill about #CEEDFC) stand in one row, each with a bold black heading above it.
  1. **"Scientific tools"** (about 31% of the figure width). Ten white boxes with thin grey-blue outlines (about #8B96AD), in staggered rows of 3-2-3-2: Visualization, Agents, Scientific packages / ML models, Feedback and safety / Datasets, Automation, Experiments / Workflows, Search embeddings.
  2. **"Scientific skills"** (about 33% of the width). Ten boxes, also 3-2-3-2: Genomics, Metabolomics, Proteomics / Immunology, Clinical medicine / Multiomics, Transcriptomics, Pharmacology / Small molecule chemistry, GWAS/genetics.
  3. After a gap, **"AI scientists"** (about 19% of the width). Four full-width boxes stacked: Hypothesis generation, Experimental design, Data analysis, Evidence synthesis.
- **Below the first two blocks** sits the ToolUniverse logo: a "T" glyph and a wordmark with a blue-to-purple gradient. Under it is a white box listing the six modules in two columns of three.
- **The arrows** are dark slate-navy (about #3D4E6A) with rounded elbows.
  - They run from the tools block down and right into the module box, and from the skills block down and left into it.
  - From the module box an arrow runs right to a white box: "Large language models, reasoning models, general and domain-specialized AI agents, and agent teams".
  - From that box an arrow goes right and up into the AI scientists block.
  - Together the arrows draw a U: collections feed the platform, the platform feeds the models, the models become AI scientists.

**Panels b–g** (3 rows × 2 columns). Every panel uses one grammar:
- input at the left (a white box or plain text), then an arrow;
- a pale-blue module block with a bold title and white sub-boxes inside, then an arrow;
- an output box.

The six panels:
- **b, Tool finder:** "Tool request" → [Keyword search / LLM-based search / Embedding search] → "Tools".
- **c, Tool caller:** "Interaction protocol" → [a box "MCP / SDK", an arrow, then a plain list "API, LLM, Database, ML model, ...."] → "Results".
- **d, Tool manager:**
  - Two inputs under bold labels: "Remote" (MCP tools) and "Local" (Specification and code).
  - Inside: Remote tool registration / Local tool registration.
  - Outputs: Registered remote tool / Registered local tool.
- **e, Tool composer:**
  - "Existing tools", a box with three gears (green about #60BC55, blue about #4D97CD, pink about #D2749B).
  - Inside: a column of the three gears, then a small graph of gears joined by arrows.
  - Output: "Composed tool".
- **f, Tool discoverer:** "Tool requirement" → [two curved arrows cycling between "Specification" and "Code", above a straight arrow labelled "Multi-agent system"] → "New tool".
- **g, Tool optimizer:** "Tool specification" → [a cycle "Tool results" → "New specification" → "Test cases"] → "New tool specification".

**Style**
- The only pictures are the logo and the gears. There are no numbers, no data and no company logos.
- One fill colour, white, one arrow colour and one sans-serif face. Labels are one to four words.
- The caption carries everything else:
  - the counts (2,777 tools, over 130 skills);
  - the model names (GPT, Claude, Gemini, DeepSeek);
  - one sentence per panel;
  - pointers to Supplementary Table 1, Table 4 and Notes 4, 8 and 9.
- The caption says Notes 8 and 9 hold "a quantitative evaluation". Note 9 is the qualitative case studies.

**The preprint's version** (arXiv v3 p. 5, caption on p. 6) has the same content and layout in the authors' own style:
- **Panel a:**
  - Three large circles with purple-to-blue gradient outlines.
  - The categories are pastel tilted ellipses packed like bubbles, with the group title in bold in the middle.
  - Words are hyphen-broken inside the bubbles ("Metabolo mics", "Immun ology", "Transcript omics", "Pharma cology").
  - Line-drawn robot scientists fill the AI-scientists circle.
  - Four company logos (OpenAI, Anthropic, Gemini, DeepSeek) sit above "LLM, reasoning model, agent".
  - The arrows are thin grey and rounded.
- **Panels b–g:**
  - Rounded purple-blue frames with a white title tab cut into the top edge.
  - Grey pill-shaped sub-boxes; thick translucent lavender band arrows in and dark purple block arrows out.
  - Many icons: thought cloud, magnifier, database, laptop, brain, MCP logo, terminal, hammers, clipboards, code window, chain link and gears.
  - Panel c includes a JSON snippet.
- **Caption:** "2,700 scientific tools and 130 research skills" (arXiv v3 p. 6).
- *Our reading:* the journal redrew the figure flat and single-coloured and removed the logos, illustrations and most icons. The redrawn version is easier to read and prints better.

**What it does well, for a collection**
- It shows categories, not members: 2,777 tools become 10 labels and 130 skills become 10.
- It shows the flow from collection through method to users in one glance.
- It repeats one grammar six times, so the reader learns it once.
- It keeps numbers out of the drawing and in the caption.
- It separates the "what" (panel a) from the "how" (b–g).

**What it does badly**
- Nothing in it shows that the tools work or how they were checked. Correctness appears only as the box "Feedback and safety".
- The category boxes are not proportional: "Datasets" stands for 2,421 tools, "Visualization" for 3 (SI p. S30).
- Panel c's list ending in "...." is vague.

### Supplementary figures

- **Supp. Fig. 1** (SI p. S9): two screenshots.
  - (a) The Claude desktop app: model selector "Claude Sonnet 4", connectors menu with "tooluniverse" boxed in black, badge "2000+".
  - (b) Gemini CLI answering which kinase target suits triple-negative breast cancer, with a call to an Open Targets tool; the result shown in the screenshot includes EFO_0005537.
  - Good: it proves the thing runs in real clients. Bad: the screenshots are small and dated (2000+ against 2,777 in the text).
- **Supp. Fig. 2** (SI p. S16): grouped bar chart in two panels.
  - Panels: LAB-Bench DbQA and SeqQA. Five bars each: Biomni grey; Claude solid blue; Claude + ToolUniverse hatched blue; Codex solid orange; Codex + ToolUniverse hatched orange.
  - Values printed above the bars; error bars (SD) for Codex only.
  - Truncated y-axes: 40–100 and 75–100. The caption says so: "Each panel's vertical axis begins above zero".
  - Good: values printed, matched pairs side by side, the hatching rule is explained. Bad: the truncated axes make +5 points on SeqQA look as large as +22 on DbQA.
  - Lesson for our Fig. 2: print the values, state the axis, keep each port next to its original as they keep each agent next to its baseline.
- **Supp. Fig. 3** (SI p. S24): the tool-description schema as a framed text box with a pale-yellow title tab (Name, Description, Parameters with name, type, description and required, Return schema).
- **Supp. Fig. 4** (SI p. S25): JSON of `ChEMBL_search_similar_molecules`.
- **Supp. Fig. 5** (SI p. S25): the interaction schema (name; arguments with values).
- **Supp. Fig. 6** (SI p. S25): Python `run()` of that tool.
- **Supp. Fig. 7** (SI p. S26): `register_tool` decorator code.
- **Supp. Fig. 8** (SI p. S27): `register_mcp_tool` code. The text calls it `register_remote_tool`.
- **Supp. Fig. 9** (SI p. S28): `compose()` code for the literature example.
- Figs 3–9 are code or text shown as pictures. They are useful as exact interface documentation.

### Supplementary tables

- **Table 1** (SI p. S29): the 10 tool categories with a one- or two-sentence definition and examples each.
- **Table 2** (SI p. S30): number of tools per category with three example tool names each.
  - ML models 89; Agents 45; Scientific packages 179; Automation 4; Workflows 16; Visualization 3; Feedback and safety 7; Local and remote datasets 2,421; Search and embeddings 9; Experimentation 4; total 2,777.
  - Enumerated from the main branch on 7 July 2026.
- **Table 3** (SI pp. S31–S32): coverage by 20 data-modality or application areas.
  - A tool can be in several, so the column sums to 3,103 (our sum agrees).
  - "Genetic variation, GWAS & population genetics" has 184 tools (gnomAD, GWAS Catalog, ClinVar). The largest area is "Drugs & pharmacology" with 474.
  - "Assignments were generated programmatically from each tool's resource and description" (SI p. S32).
- **Table 4** (SI pp. S32–S40): the 130 skills in 11 groups. Our count per group: genomics, sequences and variants 19; GWAS, population and statistical genetics 12; transcriptomics and functional genomics 12; proteomics, structure and design 16; metabolomics, lipidomics and enzymology 6; chemistry 12; drug development 12; clinical, translational and safety 15; immunology and infectious disease 7; multi-omics and systems 10; cross-cutting 9.
  - Genetics-relevant skills (SI pp. S33–S34, S40):
    - `tooluniverse-gwas-finemapping` ("SuSiE, FINEMAP" and Open Targets L2G);
    - `-mendelian-randomization`, `-polygenic-risk-score`;
    - `-population-genetics` (gnomAD and 1000 Genomes frequencies, HWE, Fst);
    - `-population-genetics-1000genomes`;
    - `-gwas-snp-interpretation` (LD and haplotype context), `-gwas-study-explorer` (meta-analyses), `-gwas-trait-to-gene`, `-phewas`;
    - `-meta-analysis`, `-statistical-modeling`.
  - One skill, `tooluniverse-product-safety-surveillance`, has an empty description (SI p. S38).
- **Table 5** (SI p. S41): counting granularity. See section 5. The journal adds it; it is not in the preprint.
- **Three unnumbered tables:**
  - the worked examples, 4 rows (SI p. S12);
  - ADMET-AI predictions for ML216, 7 rows (SI p. S19);
  - BCG-CORONA tests, 3 rows (SI p. S22).

### Supplementary Data 1 (two worksheets; read as text)

- **Identity inventory.** 167 rows, 11 columns:
  - id, display name, kind, notes, sub-methods, in_computation_count, coverage modes, number of tool definitions, tool names, implementation evidence (source file paths), runtime_execution_tested.
  - A source line names the commit.
  - Our counts:
    - kinds: SOFTWARE 84, METHOD 44, MODEL 39;
    - in_computation True 156 / False 11, matching Table 5;
    - coverage modes (several per row): hosted computation 77, local method re-implementation 41, remote implementation 23, local package 16, software information 13, precomputed-output query 12, scientific data SDK 1;
    - runtime_execution_tested False in all 167.
- **Tool mapping.** 2,777 rows, 8 columns: tool name, implementation class, source group, canonical ids, coverage modes, disposition, definition path, note.
  - Our counts by disposition:
    - data retrieval or resource helper 2,190 (79%);
    - mapped to a canonical identity 270;
    - package information 163;
    - infrastructure or orchestration 109;
    - other built-in computation 42;
    - composing existing tools 3.
  - Other counts:
    - 2,344 rows have no coverage mode;
    - 646 source groups, the largest being FDA drug labels at 156 and Open Targets at 61;
    - 638 implementation classes, the largest being a generic REST class at 274.
  - *Our reading:* about four in five "tools" are calls that fetch records from a web service or database.

## 8. How the paper is built

**Correspondence**
- Three pages, no abstract (the Correspondence format), no section headings. The body opens with a large initial capital.
- **Main text:** 803 words (our script on the PDF text) in 7 paragraphs, all on page 1 in three columns:
  1. The problem: 161 words.
  2. What ToolUniverse is, and the count: 72.
  3. The interaction standard and the counting sentence: 119.
  4. The six modules and the two benchmark claims: 130.
  5. The two uses (reinforcement learning; extending agents): 90.
  6. Skills, then verification and governance: 136.
  7. Outlook and the contribution rules: 95.
- Each paragraph ends with pointers. There are 13 bracketed references to Supplementary Notes or Tables, plus Tables 2 and 3 named in the running text, and 2 to Fig. 1.
- **Page 2:** Figure 1 and its 334-word caption.
- **Page 3:**
  - Data availability, 80 words: sources listed with the code; results from live tool executions.
  - Code availability, 85 words: Apache 2.0, semantic versioning, v1.3.1 on Zenodo, snapshot commit, Supplementary Data 1, pip, MCP connector.
  - Author list and affiliations.
  - References: 9 (Gao 2024 Cell; Boiko 2023 Nature; Swanson 2025 Nature; Wang 2023 Nature; Huang 2026 Science (Biomni); Gao 2026 arXiv 2606.28692 (ATHENA); Sui 2026 bioRxiv (Medea); Wang 2025 Nat Methods (GeneAgent); Tang 2025 Nat Commun, on the risks of AI scientists).
  - Acknowledgements; author contributions, 44 words; funding, 154 words (NSF, ARPA-H, foundations, pharmaceutical companies, Kempner, and the AURORA project of Cancer Grand Challenges).
  - Competing interests (none) and peer-review information.
  - No statement on AI use.
- **Supplementary Information:** S1–S42. Approximate words per note (raw counts including captions and code):
  - Notes: 1 overview 529; 2 standard 456; 3 modules 2,638; 4 building AI scientists 782; 5 tool types 589; 6 skills 527; 7 evaluation 516; 8 benchmark 904; 9 case studies 2,762.
  - Supp. Figs 3–9: 347. Tables 1–4: 2,879. Table 5: 260. References: 268 (14 entries).
  - In all, about 13,480 words.

**arXiv v3 against the Correspondence: what was kept, moved, dropped or added**
- **The same skeleton.**
  - v3's main text has 952 words in the same 7 paragraphs: 171/96/113/204/111/145/112 (arXiv v3 pp. 1–3).
  - The figure is on p. 5 with its caption on p. 6.
  - 22 references, main and supplement merged (pp. 7–8).
  - The SI runs pp. 9–46, about 13,030 words.
- **Shortened.** The text lost 149 words (16%), mostly from the modules paragraph (204 → 130).
- **Changed.** "More than 2,700 scientific tools as of July 2026" (arXiv v3 p. 1) became "2,777 tools as of July 2026" (Corr. p. 1). v3's own Table S2 already says 2,777 (arXiv v3 SI p. S29).
- **Added in the journal:**
  - the counting sentence with 454 and 167 (Corr. p. 1);
  - Supplementary Table 5 and Supplementary Data 1;
  - the snapshot commit and the Zenodo DOI in the text (v3 cites Zenodo as reference 10);
  - author contributions (absent in v3);
  - peer-review information;
  - the AURORA/Cancer Grand Challenges funding line;
  - a separate 14-entry supplementary reference list (v3 references 11–22 plus GeneAgent and Biomni again);
  - the phrase "as the reviewers requested" before Table 3 (SI p. S30).
- **Changed in the supplement** (our sentence-level script comparison):
  - Note 8 was retitled from "Quantitative Evaluation of ToolUniverse on End-to-End Tasks" to "Benchmarking ToolUniverse". Its numbers are unchanged.
  - **One case-study value changed.** v3 says the oxytocin receptor's ChEMBL activities reach "single-digit nanomolar potency (Ki as low as 3.2 nM)" (arXiv v3 SI p. S20). The journal says "picomolar potency (Ki as low as 0.025 nM across 811 measurements)" (SI p. S20). Both are presented as live tool output; the change is not explained.
  - The opening of Note 2 was reworded.
  - Note 3.1 lost its pointer to Supp. Fig. 8.
  - Labels changed from "Figure S1" to "Supplementary Figure 1".
  - Everything else matches word for word, apart from hyphenation and page breaks.
- **Not knowable from our material.** Issue #102 calls the arXiv paper the "long preprint". Version 3 is already the short version: it contains Table S3, which the journal says reviewers requested, so v3 was posted during or after review. What v1 (September 2025) and v2 contained, and how a long paper became this one, cannot be said from what was read.

**Lessons for a three-page text with a long supplement** (our reading)
1. **Shape.** About 800–950 words in seven paragraphs, without headings. Each paragraph makes one point and ends with its supplement pointer.
2. **Counts.** Give the exact count with a dated, hashed snapshot and a rule for what is counted. In this case the reviewers pushed for it.
3. **Hedging.** Precise limits ("do not establish ... equivalence") cost one sentence and pre-empt the reviewer. Put them in the supplement, with the main text pointing there.
4. **Availability.** State version, DOI, commit, licence, install command and agent interface.
5. **Main-text claims.** Every quantitative claim in the main text needs its numbers in the supplement. C6 (the Tool Finder benchmark) shows what happens otherwise.
6. **Authors' roles.** The author-contributions line says who checked what. Ours should say which person and which model did what.

## 9. Limits

**Stated by the authors**
- ToolUniverse "orchestrates rather than certifies" and does not "by itself certify scientific correctness" (SI p. S23).
- Results are bounded by the underlying databases and models; machine-learning outputs are estimates (SI p. S23).
- Quantitative results need judgment, for example the direction of an odds ratio, "reported as 0.65 or its reciprocal 1.53" (SI p. S23).
- Registration and inspection do not establish runtime availability or algorithmic equivalence (SI p. S41).
- Precomputed-output tools are counted "without implying inference execution" (SI p. S41).
- Truncated axes in Supp. Fig. 2 (SI p. S16).
- Claude refusals lower the Claude scores (SI p. S15).

**Seen by us**
1. No evidence for the Tool Finder benchmark claimed in the main text (C6).
2. No numbers for the tool review (how many tools, by whom, results), against "each functions as described before use" (Corr. p. 1). The released inventory records no runtime test.
3. Local re-implementations of published genetics methods are offered with no comparison against the original software. For FST the inventory itself says the estimator is "simplified".
4. The benchmark:
   - two small item sets;
   - one run for Claude;
   - an extra instruction in the treated Codex condition;
   - Biomni's numbers not re-run;
   - two numbers that cannot be single-run fractions of the stated item counts;
   - "general property" from two settings;
   - no costs or tokens.
5. A live-execution result changed between versions without comment (Ki 3.2 nM → 0.025 nM).
6. Internal mismatches:
   - `register_remote_tool` in the text against `register_mcp_tool` in Supp. Fig. 8;
   - "2000+" in the screenshot against 2,777;
   - v3 text "more than 2,700" against its own Table S2 at 2,777;
   - Note 9 called "quantitative" in the figure caption;
   - "167 distinct software packages" in the main text against 84 software, 39 models and 44 methods in the inventory.
7. In the journal's counting sentence, "as of July 2026" sits between "software packages" and "models or methods" (Corr. p. 1). It looks like an editing slip.
8. No statement on AI use in writing or in building the tools. The relation between release v1.3.1 and commit a8a1e297 is not stated.

## 10. What it means for us

### For each of the eleven tools

The only direct links are methods that both projects offer to users or agents. Where ToolUniverse has a method, it is either a look-up of precomputed results or a re-implementation without a reported check against the original. Where we port a method, our documents report a comparison with the pinned original.

| Tool | What ToolUniverse has for the same method (Data 1) | What our documents say |
|---|---|---|
| **susie_fast** | No SuSiE identity. Fine-mapping is Wakefield ABF, re-implemented locally (`Finemap_credible_set`), plus look-ups of precomputed credible sets: `OpenTargets_get_credible_set_detail`, `..._study_credible_sets`, `..._variant_credible_sets`, `FinnGen_get_variant_finemapping`, `GTEx_get_finemapping_and_independent_eqtl`. The skill `tooluniverse-gwas-finemapping` names "SuSiE, FINEMAP" (SI p. S33) | Bit-identical to susieR 0.12.35 and 0.14.2 with `--exact`; 2,460 regions and 1,408 synthetic fits (org profile, table). *Our reading:* the skill probably reads precomputed SuSiE results rather than running SuSiE. The repository note should check |
| **cojo_fast** | Nothing (no COJO, no conditional analysis) | GCTA 1.95.4 output byte for byte, 4,996 runs (org profile) |
| **coloc_fast** | `Coloc_abf_test`: coloc.abf, local re-implementation, "does not establish integration of the original software package". `OpenTargets_get_credible_set_colocalisation` (look-up). `ChIPAtlas_get_colocalization` is a different concept | Exact mode identical to coloc 5.2.3 on 525 bundled calls and on 72,825 public GWAS–eQTL pairs; also `coloc.susie` on 182 public pairs (coloc_fast VALIDATION, "Results"). Our scope is wider: `finemap.abf`, `coloc.bf_bf`, `coloc.susie`, `sensitivity` (coloc_fast AGENTS.md, Part 1) |
| **ldsc_fast** | `run_ldsc_heritability`, `run_ldsc_genetic_correlation`: remote implementation, "deployment availability is not tested". `EpiGraphDB_get_genetic_correlations` (look-up) | Byte-identical to CBIIT/ldsc on 88 LD-score files (11.3 M SNPs), 64 `--h2` files, 23 `--rg` files, munging and annotations (ldsc_fast VALIDATION, "Results"). One binary, no server needed |
| **hyprcoloc_fast** | Nothing | hyprcoloc 0.0.2, 37,838 result rows (org profile) |
| **mr_fast** | `MR_estimate`: IVW, MR-Egger and weighted median, local re-implementation. `OpenGWAS_get_mr_instruments`, `EpiGraphDB_get_mendelian_randomization` (look-ups). Skill `tooluniverse-mendelian-randomization` (SI p. S34). No MR-PRESSO, no harmonisation, no clumping | 17 methods of TwoSampleMR `mr()`, sensitivity analyses, harmonisation, multivariable MR, MR-PRESSO and PLINK clumping, identical to the originals on bundled keys and public campaigns. The default mode is held to the exact mode on 40,311 pairs (mr_fast VALIDATION, tiers 1–2 and step 7) |
| **popkin_fast** | `PopGen_fst`: "Simplified FST estimator" without evidence of the full estimator. `PopGen_inbreeding` (custom calculation) | Kinship, inbreeding, FST and pairwise FST bit-identical to popkin 1.3.23 (popkin_fast README, lines 3 and 127; org profile) |
| **saige_fast** | Nothing: no GRM, no mixed models | SAIGE 1.5.1 sparse GRM, byte-identical with `--exact`, 291 runs (org profile) |
| **plink_fast** | No PLINK. LD comes from web services (`EnsemblLD_get_ld_pairwise`, `_region`, `_variants`; `LDlink_get_proxies`). VCF summaries through bcftools (`VCF_count_variants`, `VCF_normalize`, `VCF_summary_stats`). HWE test re-implemented (`PopGen_hwe_test`) | PLINK 1.9 and plink2 clumping, LD and pruning, byte for byte, 508 traits (org profile). HWE testing is not in plink_fast's listed scope |
| **pwcoco_fast** | Nothing | PWCoCo 1.1.1 byte for byte with `--exact`, 1,663 runs (org profile) |
| **gemma_fast** | Nothing: no linear mixed models | 0 of 679 outputs differ, v0.0.0 unreleased (org profile) |

Also relevant:
- **Look-up resources.** GWAS Catalog (13 tools in the source group "gwas"), GWAS summary statistics, PGS Catalog (4), PheWeb PheWAS (BioBank Japan, TPMI, UKB-TOPMed), Genebass, gnomAD, IGSR (1000 Genomes) and S-PrediXcan (re-implemented).
- **Package-information entries** for pysam, cyvcf2, statsmodels, scipy and lifelines, which "do not establish execution" (SI p. S41).

### For the main claim

The claim: AI-written ports of trusted tools can be shown to give the original's results, and we show how, across a whole set of tools.

- **Supports the need.** ToolUniverse's own supplement concedes that registering or wrapping a method does not establish "algorithmic equivalence" (SI p. S41). It also lists 41 locally re-coded methods, including coloc.abf and three MR estimators, none checked against the original in the material. That is exactly the gap our claim addresses.
- **Does not pre-empt us.**
  - ToolUniverse makes no equivalence claim for any tool, reports no speed-ups, and gives no comparison count.
  - Its verification is qualitative and by provenance (SI p. S13).
- **What we can say that ToolUniverse cannot:**
  - For each tool, the number of results compared with the pinned original and how many were identical, at the level of bits or bytes.
  - A named list of every deliberate difference (the default mode).
  - A second-model held-out review. As of 16 December 2026 this exists for 4 of 11 tools (saige, plink, pwcoco, gemma), per issue #104.
  - Measured speed and memory.
- **Where ToolUniverse is ahead.** It shows agents using the tools: a benchmark and screenshots in real clients. We say our tools are documented for agents (AGENTS.md) but have not shown an agent using them.

### For the benchmarks (#99, #100)

- **Not a model.** ToolUniverse reports no hardware, time or memory at all, so its benchmark design is not a model for #99.
- **What to copy:**
  - Report run counts and spread: Codex 3 runs with mean ± SD (SI p. S15).
  - Print values on the bars (Supp. Fig. 2).
  - State the axis start.
- **What to avoid:**
  - unpaired conditions (an extra instruction);
  - numbers a reader cannot reconstruct from item counts.
  - We should give counts as k of n alongside percentages.
- **#100 (simulated data).** No parallel. ToolUniverse uses public items and public data only.

### For the freeze (#104)

- ToolUniverse anchors every count to one commit and dates it (7 July 2026), and cites a release with a DOI (Corr. p. 3; SI p. S30). Our freeze table (tool, version, commit, original's version) is the same idea and should be cited the same way in the availability statement.
- ToolUniverse leaves unclear whether release v1.3.1 equals the counted commit. We should state for each tool that the benchmarked binary is the released one.

### For the model comparison (#105)

- ToolUniverse used the same two harnesses we pilot, Claude Code and Codex, but for a different question: whether tool access raises answer accuracy, not which model writes a correct port.
- **Lessons:**
  - Name model and harness versions.
  - Give several runs per condition, for every condition (Claude had one).
  - Count refusals separately rather than only scoring them as wrong.
  - Report tokens, cost and wall time, which ToolUniverse omitted.
- **Placement.** Like ToolUniverse, put this in the supplement, with one main-text sentence.

### For the figures and the text (#103, #106)

- **Text.** About 800–950 words fits the ToolUniverse shape. Our planned ~1,100 words can carry one more paragraph than theirs, for example the per-tool proof of identity. Keep their habit of a supplement pointer at each paragraph's end.
- **AI use.** We will state that an AI model wrote the code and the text. ToolUniverse states neither, so we differ visibly; the statement needs to be exact about roles.
- **Figure 1, two layouts.** *Our proposal*, using the ideas of ToolUniverse Fig. 1: categories not members, one flow from collection to method to users, one repeated panel grammar, flat colours, numbers in the caption.

**Layout A: "originals → method → users", the ToolUniverse skeleton**
- **Panel a (top 35–40%)**, three blocks with bold headings:
  1. **"Trusted originals"** (left, about 35% wide). Eleven white boxes in staggered rows, each naming the original: susieR, GCTA-COJO, coloc, LDSC, hyprcoloc, TwoSampleMR + MR-PRESSO, popkin, SAIGE (sparse GRM), PLINK 1.9/2, PWCoCo, GEMMA. Optionally grouped under small task labels: fine-mapping and conditioning; colocalisation; heritability and genetic correlation; causal inference; relatedness and kinship; LD.
  2. **The method** (centre). The fast-genetics name above a white box listing the steps in two columns: pin the original; answer key from the original; exact port; improved mode; public validation; held-out review by another model. Beside it, a box "AI model (Claude), directed by two maintainers" feeds in, as ToolUniverse's model box does.
  3. **"Ports in use"** (right). Stacked boxes: people and scripts; pipelines; AI agents (AGENTS.md); and, if #58 is done, "analyses that were too costly".
- **Arrows:** originals → method box → users, in one dark colour, drawing the same U.
- **Panels b–g** (3 × 2), each "input → pale block → output":
  - b, **Answer key:** original pinned in a container → [synthetic cases / public data / hard cases] → stored outputs, every bit and message.
  - c, **Exact port:** original's source and answer key → [operation for operation in Rust / shared fast_core library] → exact mode.
  - d, **Comparison:** exact-mode output and answer key → [files byte for byte / numbers bit for bit / messages and exit status] → identical, or a named difference.
  - e, **Improved mode:** exact mode → [named corrections / speed-ups that keep the result] → default mode, every difference counted.
  - f, **Held-out review:** port and its interface documents only → [another model of another maker / fresh inputs / manifest hash posted first] → first-run result.
  - g, **Release:** → [binary / container / AGENTS.md / DOI] → a tool people and agents can run.
- **Style:** one pale fill, white boxes, one arrow colour, no logos, about 150 words inside, all numbers in Fig. 2 and the caption.

**Layout B: "the check is the figure"**
- **Across the top:** one port's life as a horizontal chain of five or six boxes: original → answer key → exact port → comparison → improved mode → review and release. A curved arrow runs from "comparison" back to "exact port", labelled "until identical", like ToolUniverse's optimizer cycle in panel g.
- **Below it:** a words-only grid with the 11 tools as rows and three columns: what it replaces, the level of identity (bits / bytes / output files), whether a held-out review exists. No numbers; Fig. 2 carries them.
- **At the right:** a narrow stacked block "Who runs them" (people, pipelines, AI agents), playing the part of ToolUniverse's "AI scientists" block.
- **A thin strip at the bottom** shows the three roles in words: "people direct · an AI model writes · a second model reviews". This marks the difference from ToolUniverse, which shows AI only as the user of tools.

### Objections a reviewer who knows ToolUniverse would raise, and answers

1. **"Agents can already call coloc, MR and LDSC through ToolUniverse; why ports?"**
   - ToolUniverse's coloc.abf and MR estimators are local re-implementations, flagged as not establishing integration of the original (Data 1).
   - Its LDSC is a remote registration whose deployment is "not tested".
   - No comparison with the originals is reported.
   - Our ports cover the original's wider scope (coloc.susie, MR-PRESSO, munging, h2/rg/cts) and are checked against the pinned originals. They could also be registered as ToolUniverse tools; see next point.
2. **"Your tools are said to be for agents. Where is an agent using them?"**
   - ToolUniverse shows an accuracy gain on 130 items and real-client screenshots.
   - We should show at least one agent run from AGENTS.md in the supplement, or soften the agent wording.
   - *Our reading:* registering one or two ports in ToolUniverse through its decorator or MCP (Supp. Figs 7–8) would be cheap and would answer this directly. It would also make our ports callable on their platform.
3. **"Your evidence is answer keys you built yourselves."**
   - ToolUniverse leans on expert review of traces.
   - Our answer is the held-out review by a second model on inputs the porter never saw (review-port skill, steps 1–4).
   - It exists for only 4 of 11 tools as of 16 December 2026 (#104). The paper must say exactly which tools have it.
4. **"What exactly is a 'tool' and how much of the original did you port?"**
   - Reviewers made ToolUniverse count identities and publish a mapping (SI pp. S30, S41).
   - We should give, per tool, which functions or commands of the original are ported and which not (the "What of the original is here, and what is not" table of each AGENTS.md), as a supplementary table.
5. **"Platforms."**
   - Identity is shown on Linux x86-64. Other platforms are compile-checked or were run once on early versions (coloc_fast VALIDATION, "Platforms"; ldsc_fast VALIDATION, "Platforms").
   - State this plainly, as ToolUniverse states what registration does not prove.
6. **"Model comparison: one run per model?"**
   - ToolUniverse ran Codex three times. #105 should run each model–task pair more than once and report the spread, tokens and cost.

### Sentences our paper could cite ToolUniverse for (with exact place)

1. For the problem: AI scientists "are bespoke and difficult to reuse because they lack standardized interfaces for tools and data" (Corr. p. 1, paragraph 1).
2. For scale and interface: ToolUniverse exposes 2,777 tools through one AI–tool interaction standard and MCP (Corr. p. 1; SI p. S30, Table 2).
3. For the gap we fill: "Registration and static code inspection do not establish runtime availability or algorithmic equivalence" (SI p. S41, Table 5 legend).
4. For the platform's role: it "orchestrates rather than certifies" (SI p. S23).
5. For the value of tools to agents: equipping Claude Code or Codex with ToolUniverse raised LAB-Bench DbQA accuracy from 56.7 to 78.3 and from 81.1 to 92.8 (SI pp. S14–S16, Supp. Fig. 2).
6. For how such platforms check tools: by provenance, ending in expert review of input–output traces (SI p. S13, Note 7).

**A fair sentence about ToolUniverse for our paper** (*our proposal*): "Platforms such as ToolUniverse make thousands of scientific tools callable by AI agents through one interface. They check them by expert review and state that registration does not establish algorithmic equivalence (Gao et al. 2026, Supplementary Table 5). Our ports address that complementary question for a set of statistical-genetics tools: whether a faster implementation gives the original's results."

## 11. Open questions and what to read next

**To look up**
- **arXiv:2509.23426 v1 and v2.** What the long version contained, and whether it had a Tool Finder benchmark (claim C6) that was later cut. This is needed to answer #102's question "what the long preprint had and what the short version kept".
- **The ToolUniverse repository at commit a8a1e297** (the other note):
  - the code of `Coloc_abf_test`, `MR_estimate`, `Finemap_credible_set`, `PopGen_fst`, `PopGen_hwe_test` and the LDSC remote tool;
  - whether any tests compare them with R coloc, TwoSampleMR or ldsc;
  - what the `tooluniverse-gwas-finemapping` skill actually runs for "SuSiE";
  - how a tool is registered by MCP, to judge the effort of registering a fast-genetics binary.
- **Biomni** (Huang K et al., Science 2026, eadz4351). How its 74.4 and 81.9 were computed (runs, items), to understand the Supp. Fig. 2 arithmetic.
- **LAB-Bench** (Laurent JM et al., arXiv:2407.10362, 2024). The tasks and scoring.
- **Tang X et al., Nat Commun 16, 8317 (2025).** On the risks of AI scientists; ToolUniverse cites it for safety (Corr. p. 1). Possibly relevant to our framing of trust.
- **ATHENA** (Gao S et al., arXiv:2606.28692, 2026) and **TxAgent** (Gao S et al., arXiv:2503.10970, 2025). The ToolUniverse group's agents trained on the platform. They are relevant if we argue that agents need trusted, fast tools.
- **Medea** (Sui P et al., bioRxiv 2026, doi 10.64898/2026.01.16.696667), **Virtual Lab** (Swanson K et al., Nature 646, 716–723, 2025) and **GeneAgent** (Wang Z et al., Nat Methods 22, 1677–1685, 2025). Agents that integrate ToolUniverse.

**Open questions for us**
- Should we register some ports as ToolUniverse tools before the preprint, as a concrete "agents can use them" demonstration? *Our proposal:* one or two (coloc_fast, mr_fast), in the supplement.
- Do we report counts per tool as "k of n identical" in the style of ToolUniverse's Table 2 plus Table 5, that is one count table plus one table defining the unit counted?
- How exactly should the AI-use statement read, given that ToolUniverse sets no precedent?

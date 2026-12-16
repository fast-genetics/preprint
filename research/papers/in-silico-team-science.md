# Agentic AI and the rise of in silico team science in biomedical research (Nature Biotechnology Perspective)

## 1. Header

**Reference.** Li B, Saini AK, Hernandez JG, Moore JH. Agentic AI and the rise of in silico
team science in biomedical research. *Nature Biotechnology* **44**, 711–725 (2026).
https://doi.org/10.1038/s41587-026-03035-1

* **Article type.** Perspective (p. 711). It reports no new data.
* **Dates.** Received 21 July 2025; accepted 29 January 2026; published online 24 February
  2026; issue of May 2026 (p. 711).
* **Authors.** Four, at Cedars-Sinai Medical Center, Los Angeles. The first three
  contributed equally; Jason H. Moore is the corresponding author (p. 711).
* **Peer review.** Yes. The journal thanks "the anonymous reviewers" (p. 725).
* **Licence.** Not open access. "Springer Nature or its licensor ... holds exclusive rights
  to this article"; © Springer Nature America, Inc. 2026 (p. 725).
* **Funding.** US National Institutes of Health grants R01 LM010098, R01 LM014572, P30
  AG094848 and U01 AG066833 (p. 725).
* **Competing interests.** None declared (p. 725).
* **How places are cited.** "p. N" is the journal page, 711 to 725. The PDF page is the
  journal page minus 710.

**Read by:** Claude Opus 5.5 (claude-opus-5-5), 16 December 2026.
* **Read in full:** all 15 pages, as page images and as text, including Figs 1–3, Table 1
  and all 163 references. Fig. 2 was re-rendered at 220 dpi to check its small text.
* **Not read:** the cited works (no web access).
* **Not checked by a person.**

**Where the set questions are answered.**
1. What it claims on agents in biomedical research, validation, reproducibility, trust,
   oversight, cost and responsibility: section 3 and section 4.2.
2. Examples in genetics or genomics, and whether any used statistical-genetics tools:
   section 4.3.
3. What agents need from software: section 4.4.
4. One model checking another: section 4.5.
5. Argued against shown: section 3.
6. What to cite, and where it would be decoration: sections 10.6 and 10.7.
7. The main claim, and a better way to say why checked tools matter: sections 10.2
   and 10.3.
8. Figures: section 7.
9. Cited works: section 11.

## 2. In short

1. A review for a biomedical readership. It defines an agent as one or more models that act
   autonomously toward human-set goals, and "agentic AI" as several agents working together
   on a shared aim (p. 711).
2. Its structure (pp. 711–721):
   * three "key algorithms": language models, reinforcement learning, evolutionary
     algorithms;
   * seven characteristics of an agent: reasoning, verifying, reflection, planning, tool
     use, memory, communication;
   * biomedical applications and benchmarks;
   * five challenges: data, privacy and security, cost, fairness, reliability;
   * opportunities, a three-step recipe for building an agent system, and future
     prospects.
3. The title's image is a research team made of agents (supervisor, programmer, data
   analyst, critic, literature reviewer, domain expert) working with human researchers
   (Fig. 1, p. 712).
4. On autonomy (p. 720):
   * Full autonomy is not appropriate for high-stakes biomedical work.
   * Agents "can be granted high autonomy for well-defined, rule-based processes" but
     should consult humans where judgement is needed. The authors call this "adaptive
     autonomy".
5. Humans stay responsible for scientific validity, ethics and cost (p. 721).
6. It names **PLINK** three times (pp. 714, 717, 719):
   * as a tool agents must be able to use;
   * as an example of specialised software "rarely used outside the field" that "may lack" enough
     online resources, for which dedicated code-writing benchmarks are needed;
   * as a target for training specialised coding agents.
7. It recommends picking tools from hubs such as BioContextAI or ToolUniverse (p. 719).
8. It never asks whether those tools, or code written by agents, give correct results.
9. Every number in it comes from cited work. Its strongest claim, that agents rival human
   performance (abstract, p. 711; Fig. 2 caption, p. 716), sits beside its own example
   where they do not (p. 714).

*Our reading:* useful to us for one premise. Biomedical agents are expected to run
specialised statistical-genetics software such as PLINK on researchers' behalf, and that
software is hard for them. It offers nothing on validation of software, and nothing on
AI-written tools.

## 3. Claims, with evidence and strength

| # | Claim (place) | Evidence in the paper | Strength |
|---|---|---|---|
| C1 | Agent systems are "capable of rivaling human performance" in literature review, hypotheses, data analysis and interpretation (abstract, p. 711; Fig. 2 caption, p. 716) | None shown. On p. 714 the paper itself says agents "have not yet surpassed human researchers in domain-specific reasoning". It cites PubMedQA: best model 68% accuracy against 78% for humans (ref. 39) | Weak, and contradicted inside the paper |
| C2 | Hallucination can be reduced "but not eliminate[d]" because language models are probabilistic (p. 713) | Refs 13, 14 | Cited; uncontroversial |
| C3 | Verifying is "not generative". It is labour-intensive and "requires substantial high-quality human labeling" (p. 714) | Math-Shepherd as a case where proofs can be checked automatically (ref. 41) | Argued, with one cited example |
| C4 | Tool use distinguishes agents from traditional AI. Biomedical research "requires proficiency in specialized bioinformatics tools such as PLINK" (p. 714) | Refs 54–58 (PLINK, scikit-learn, TPOT, Hetionet) | Argued |
| C5 | Specialised packages such as PLINK "are rarely used outside the field and may lack adequate online resources", so dedicated benchmarks of domain code-writing and tool use are needed (p. 717) | None beyond the claim | Argued; plausible. Directly relevant to us (section 10) |
| C6 | Multi-agent systems beat single agents in some scenarios (p. 720) | Refs 158 (science tests) and 92 (hypotheses judged on newness) | Cited, no numbers given |
| C7 | Agents can take high autonomy for well-defined, rule-based processes but should seek human feedback for judgement ("adaptive autonomy", p. 720) | Argument; agents propose "infeasible experimental designs" and show "problematic and deceptive behaviors" (ref. 6) | Argued. A position |
| C8 | Humans remain necessary "for oversight, feedback and necessary intervention to ensure scientific validity" (p. 721) | Argument | Argued. A position |
| C9 | Productivity evidence for generative AI is "mixed and inconclusive" (p. 719) | Second-hand, from refs 150 and 151:<br>• 15–30% gains in field experiments<br>• a randomised trial in which experienced developers took 19% longer, against expected speed-ups of 20–40% | Cited data, second-hand |
| C10 | Virtual Lab designed 92 new nanobodies for SARS-CoV-2 variants (p. 717) | Ref. 59 | Cited result |
| C11 | Community-built agent systems' "transparency, open access, ethical alignment and strict regulatory compliance ... hold the key to public trust" (p. 720) | Argument | Argued |

## 4. Methods in detail, and answers to the set questions

There are no methods: it is a Perspective. This section answers the set questions with the
paper's own words and pages.

### 4.1 Its framework

**Three algorithms** (pp. 713–714):
* Large language models, which are probabilistic and hallucinate (p. 713).
* Reinforcement learning, including "RL with verifiable rewards" when intermediate steps can
  be checked "through objective tests (for example, ground-truth validation)" (p. 713).
* Evolutionary algorithms, used among other things for code-generating agents (p. 713).

**Seven characteristics**, each with a toy example of multiplying 2 × 3 × 4 (Table 1,
p. 714; text pp. 713–715):
* **Reasoning.**
* **Verification**: "Are all intermediate steps satisfied".
* **Reflection**: "I got 2 × 3 × 4 = 26, but another expert agent got 24".
* **Planning**: its last step is "use a calculator to verify the answer".
* **Tool use**: "Write a Python code to generate the answer".
* **Memory.**
* **Communication**, through a JSON message.

**Applications**, each with named systems (pp. 715–717):
* literature review;
* hypothesis generation, including POPPER, which rejects a hypothesis if any of its
  sub-hypotheses is shown false (p. 716);
* experimental design;
* data analysis;
* the end-to-end research cycle.

**Benchmarks** (p. 717): general, scientific-coding and biomedical suites, and the call for
domain-specific ones (C5).

**Five challenges** (pp. 717–718): data; privacy and security; cost, energy and hardware;
fairness; reliability.

**Opportunities** (pp. 718–719): knowledge bases; biomedical programming; ethical alignment;
interaction with user devices.

**A three-step recipe** for building an agent system (p. 719):
1. Define the goal and subtasks.
2. Identify the minimal functional requirements.
3. Improve and benchmark iteratively, for example "retrieving publicly available tools from
   biomedical MCP hubs such as BioContextAI or ToolUniverse".

### 4.2 What it claims on the set topics

* **Agents in biomedical research.**
  * They automate key research steps and are no longer limited to tool-like uses (p. 717).
  * They should become collaborators rather than assistants (p. 717; Fig. 2 caption,
    p. 716).
  * Many demonstrations are preprints or technical reports, not peer-reviewed studies
    (p. 712).
* **Validation.**
  * "Real-world validation" is listed as a step of research (p. 711).
  * Verification is the second characteristic: not generative, labour-intensive, needing
    human labels (p. 714).
  * RL with verifiable rewards uses "ground-truth validation" (p. 713).
  * POPPER validates hypotheses by falsification (p. 716).
  * BioContextAI gives access to "validated scientific sources" (p. 715).
  * **Nothing on validating the software that agents run, or the code they write.**
* **Reproducibility.** One mention. Training models on public databases such as the GWAS
  Catalog and GenBank "promotes transparency, reproducibility and broader accessibility"
  (p. 718). Nothing on reproducing analyses.
* **Trust.**
  * Patient trust can be lost through privacy breaches (p. 718).
  * Public trust rests on community systems' transparency and openness (p. 720).
  * Nothing on trusting computed results.
* **Human oversight.**
  * Adaptive autonomy (p. 720).
  * Humans for "oversight, feedback and necessary intervention to ensure scientific
    validity" (p. 721).
  * Humans should keep meaningful autonomy, to avoid depending too much on agents (p. 719).
  * Interactive, human-in-the-loop frameworks are a future need (Fig. 2, p. 716).
  * Users can interrupt or correct intermediate outputs in one planning framework (p. 715).
* **Cost.**
  * Training is costly. Inference energy depends on model size: codellama-7b uses less
    energy per token than codellama-70b (refs 129, 130).
  * Longer responses cost more energy. Carbon and water footprints are open problems
    (p. 718).
  * Cost and energy in the end require human oversight (p. 721).
  * **Nothing on the compute cost of the analyses agents run.**
* **Responsibility.**
  * Agents "do not eliminate a researcher's responsibility for a thorough literature review"
    (p. 715).
  * Humans remain "irreplaceable for enforcing ethical guardrails and ensuring responsible
    deployment" (p. 721).
  * Ambiguous roles and responsibilities are a cause of multi-agent failure (p. 718, ref.
    141).
  * Nothing on who answers for code or results an agent produces.

### 4.3 Examples in genetics or genomics, and statistical-genetics tools

The examples:
* functional genomics: BioDiscoveryAgent designs gene-perturbation experiments (pp. 717,
  719; Fig. 3, p. 720);
* genetic editing: CRISPR-GPT (p. 719; Fig. 3);
* spatial genomics: SpatialAgent (p. 719; Fig. 3);
* single-cell RNA-seq methods: TusoAI refines denoising methods (p. 717);
* virtual cell models from single-cell multi-omics: CellForge generates model architectures
  and executable code (p. 717);
* a biomedical knowledge graph from 34 million PubMed abstracts (iKraph, p. 716);
* genomic data as an example of high dimension, often millions of single-nucleotide
  polymorphisms (p. 718);
* the GWAS Catalog and GenBank as public training data (p. 718);
* preliminary investigations in large biobanks, as a future use (p. 719).

**Statistical-genetics tools.**
* PLINK (ref. 54, Chang et al. 2015) is the only one named, on three pages (pp. 714, 717,
  719).
* The paper describes no system that ran PLINK, or any fine-mapping, colocalisation,
  heritability, Mendelian randomisation or mixed-model tool.
* The words "statistic" and "statistical" do not occur in the main text (our search of the
  text).
* *Our reading:* the gap between the call for agents to master PLINK and any example of an agent
  doing so is exactly where our `AGENTS.md` files and checked tools sit.

### 4.4 What agents need from software, according to the paper

* **Proficiency.** Agents need to master specialised tools, and to decide how and when to
  use them (p. 714).
* **A route to the tools.** Running "bioinformatics and data analysis tools on behalf of
  researchers" is the purpose of tool use (p. 715).
* **Documentation and benchmarks.** Specialised packages such as PLINK "may lack adequate
  online resources", so benchmarks of "domain-specific code-writing and tool use" are
  needed (p. 717).
* **Training.** Opportunity lies in "training specialized AI agents for coding and software
  development geared toward biomedical research, including domain-specific tools (for
  example, PLINK)" (p. 719).
* **Standard access.** MCP gives "structured, standardized access to validated scientific
  sources" (p. 715). Tool hubs (p. 719).
* **Better use of tools.** "Optimization of the use of domain-specific tools" is a future
  avenue for data analysis and end-to-end work (Fig. 2, p. 716).
* **Not mentioned:**
  * speed or memory of the tools;
  * determinism or identical results;
  * correctness of the tools themselves;
  * versions;
  * documentation written for agents.

### 4.5 One model checking the work of another

What the paper says:
* Fig. 1 gives a "critic" agent whose characteristic is "verifying" (p. 712).
* Table 1 illustrates reflection with "another expert agent got 24" (p. 714).
* It describes Self-Refine as relying "on other LLMs to provide feedback" (p. 714). The
  cited title is "Self-refine: iterative refinement with self-feedback" (ref. 44, p. 722).
  *Our reading:* the description does not match the title; Self-Refine is known as one
  model critiquing itself.
* CRITIC critiques with "external tools, such as knowledge bases and computational
  programs" (p. 714).
* RL "with AI feedback" is mentioned (p. 713).
* Hypothesis refinement may need "expert and critic agents" (p. 720).
* POPPER falsifies AI-generated hypotheses (p. 716).

What it does not say:
* No evidence that a second model catches errors the first missed.
* Nothing on using a model of another maker.
* Nothing on shared blind spots, or on keeping the checker blind to the first model's tests.

*Our reading:* our `review-port` rule ("two sessions of one model share their blind spots";
review-port SKILL, "Another model") and our first-run results are concrete where this paper
is schematic. Two examples:
* The plink_fast held-out review of 0.2.1 found one wrong `.ld` file and five exit statuses
  that were not PLINK's (plink_fast README).
* The independent review of plink_fast 0.4.0 found 215 differences in 4,224 calls (plink_fast
  README, "Is it really the same?").

## 5. How equality with the original was checked

Does not apply: the paper ports and compares nothing. Its idea of verification is checking
reasoning steps against facts or labels (p. 714). Using an existing program's outputs as
the labels is never discussed.

## 6. Benchmarks

Does not apply: the paper runs none. What it says about benchmarks matters for issue #105:
* General coding benchmarks exist, citing AlphaCode, SWE-bench, ScienceAgentBench and
  SciCode (refs 108–111).
* But "there is a need for benchmark suites specifically tailored to programming tasks in
  biomedical research", because packages like PLINK are niche (p. 717).
* LAB-Bench and AstaBench are "preliminary efforts" (p. 717).
* "More expert-curated, domain-specific benchmarks" are needed (p. 717).
* Benchmarks "can only be provided by domain experts" (p. 721).

*Our reading:* the #105 model comparison is such a benchmark, built from real
statistical-genetics programs with answers made by the originals. That is a point to make
in its supplement section.

## 7. Every figure and table

**Fig. 1 (p. 712), "Human versus agentic AI research teams and the characteristics of
role-playing AI agents in biomedical research."**
* **What it shows.**
  * Panel a, two side-by-side boxes:
    * left, a human team on a beige ground: clinician, clinical coordinator, domain expert,
      other experts, principal investigator, machine-learning specialist, data analyst, lab
      specialist;
    * right, an agent team on a blue-grey ground: human researchers, literature-review
      agent, critic agent, domain-expert agents, supervisor agent, programmer agent,
      data-analyst agent, more agents;
    * each team has a central loop labelled "Iterative discussion and experimentation".
  * Panel b: seven role boxes, each with coloured tags for its characteristics. For example
    the programmer has planning and tool use; the critic has reasoning and verifying.
* **How built.** Flat vector icons: grey human silhouettes, simple robots. No data.
* **Good.**
  * The side-by-side comparison makes the thesis visible at once.
  * Tags with one colour per characteristic make panel b scannable.
* **Bad.** Human researchers appear inside the agent team, but how they relate to the agents
  is not drawn.
* **Lesson for our Fig. 1.** A side-by-side strip of who does what can show the roles in a
  port at a glance:
  * the two maintainers direct and approve;
  * model A ports;
  * model B makes the hidden set and reviews;
  * the original provides the answer key.
* **The difference to show.** In this figure the critic is a role on the same team. In ours,
  the reviewer is kept blind to the porter's tests and runs on another model. Drawing a
  wall between the two would make that point.

**Table 1 (p. 714), "Comparison of agentic AI characteristics with the task of solving
mathematical multiplication (2 × 3 × 4)."**
* **What it shows.** Seven rows: characteristic, one-line description, example.
* **Good.** A single toy task makes seven abstract words concrete.
* **Note.** The planning row ends by using "a calculator to verify the answer". *Our
  reading:* even the toy example hands the arithmetic to a tool for checking. That is the
  intuition behind our paper, unremarked.

**Fig. 2 (p. 716), "Applications of agentic AI systems in various biomedical research
tasks."**
* **What it shows.** A grid of 5 rows (literature review, hypothesis generation,
  experimental design, data analysis, end-to-end investigation) and 3 columns:
  * a human query, such as "Analyze the experimental data on disease xyz";
  * the agent's current response, as a cartoon (document, pipeline arrow, two-bar chart);
  * "Future avenues for improvement", as bullets. For data analysis, for example:
    "Optimization of the use of domain-specific tools".
* **How built.** About 256 words inside the figure and a 109-word caption (our counts).
* **Good.** A words-only grid is readable and keeps one structure across rows.
* **Bad.**
  * The two-bar "Data visualization" cartoon looks like data and is not.
  * The caption claims agents rival human performance in all five tasks, which the figure
    does not show.
  * The caption defines SMK, MSK and VTV (amino-acid triplets) that appear only in Fig. 3.
    We checked the 220-dpi render: an editing slip.
  * A stray dot follows "Here is the summary".
* **Lesson for our Fig. 1.** A tool-by-row grid (11 rows: what it replaces, level of
  identity, review status) is a proven, readable layout. The ToolUniverse note's "Layout B"
  proposes the same. Check every caption term against the figure.

**Fig. 3 (p. 720), "Examples of agentic AI systems in various biomedical research
domains."**
* **What it shows.** 5 rows: functional genomics, genetic editing, drug discovery, spatial
  genomics, proteomics. Each row has a scenario in words on the left and a small flow on
  the right. For example:
  * previous perturbation results → expert system → new round of perturbation;
  * three datasets → research-assistant system → gene panel;
  * proteins listed as "SMK...", "MSK...", "VTV...".
* **Good.** A consistent left-scenario, right-flow grammar.
* **Bad.** Cartoon results (a bar chart, three proteins) again look like outputs.
* **Lesson.** Same as Fig. 2. If our overview shows example outputs, show real ones, such
  as a real first difference found and fixed, or label them as schematic.

## 8. How the paper is built

* **Length.** 15 pages: text pp. 711–721; references pp. 721–725 (163 entries); back matter
  p. 725.
* **Words per section.** Counted on the reading-order text extracted from the PDF. Page
  headers and footers are removed. Figure and table text is counted apart. Counts are about
  ±5%.

  | Part | Words |
  |---|---|
  | Abstract | 125 |
  | Introduction (no heading) | 501 |
  | Key algorithms driving agentic AI | 915 |
  | Agentic AI characteristics (without Table 1) | 1,642 |
  | Current biomedical applications | 763 |
  | Biomedical benchmark suites | 373 |
  | Challenges for biomedical applications | 1,309 |
  | Opportunities | 635 |
  | Creating agentic AI systems for biomedical research | 340 |
  | Future prospects | 792 |
  | Main text, together | 7,270 |
  | Captions: Fig. 1, Fig. 2, Fig. 3 | 145, 109, 97 |
  | Table 1 | 190 |
  | References | 4,334 |
  | Back matter | 198 |

* **Abstract.** One paragraph with no numbers. It promises "three key algorithms and seven
  foundational building-block characteristics" (p. 711).
* **Availability.** No data or code; a Perspective.
* **AI use.** No statement on whether AI was used in writing.
* **Author contributions** (p. 725). J.H.M. conceived and supervised; B.L. wrote the first
  draft; all authors wrote, revised and approved. *Our reading:* a short, clear format that
  our author-roles line could follow, adding which model did what.
* **Self-citation.** At least two works by the authors' group:
  * the Tree-based Pipeline Optimization Tool (ref. 57, by Hernandez, Saini, Ghosh and
    Moore, three of this paper's four authors);
  * centralized and federated models for clinical data (ref. 140, with Moore).
* **Reference errors.** In 11 references, the volume editors are printed as the authors:
  refs 11, 27, 29, 33, 39, 41, 51, 75, 85, 116 and 161. Examples:
  * ref. 11, BERT, under "Burstein, J., Doran, C. & Solorio, T. (eds)";
  * ref. 75, ChatDev, under "Ku, L.-W., Martins, A. & Srikumar, V." with no "eds".
  * *Our reading:* the true first authors are, for example, Devlin (BERT), Jin (PubMedQA),
    Qian (ChatDev) and Wadden (SciFact). This is from general knowledge, not checked.
  * Anyone who cites PubMedQA, Math-Shepherd, ADaPT, ChatDev, MedAgents, SciFact or
    EvoAgent should not copy these references from this paper.

## 9. Limits

### 9.1 Stated by the authors

* The field is early. Many demonstrations are preprints or technical reports (p. 712).
* Inference-time techniques "do not guarantee robust reasoning" (p. 714).
* Agents have not surpassed human domain reasoning (p. 714).
* The security of MCP for sensitive data is "an open question" (p. 715).
* Memory alone does not reduce hallucination (p. 715).
* Biomedical benchmarks are "still in the early stages" (p. 717).
* Agents lack understanding of physical constraints and may propose infeasible designs
  (p. 720).

### 9.2 Seen by us

* The headline claim, rivalling human performance (pp. 711, 716), is contradicted by the
  paper's own example (p. 714).
* All evidence is second-hand. No result is shown in a figure; all three figures are
  cartoons.
* Self-Refine is described as using "other LLMs" against its cited title, "self-feedback"
  (pp. 714, 722).
* The Fig. 2 caption defines abbreviations used only in Fig. 3 (pp. 716, 720).
* 11 references have editors printed as authors (section 8).
* "Reliability" is one paragraph on failure categories of multi-agent systems (p. 718).
  Nothing on whether outputs are correct, numerically or scientifically.
* Tool hubs are recommended (p. 719) without asking whether the tools they hold match the
  original software. The ToolUniverse note shows that ToolUniverse itself says
  registration does "not establish ... algorithmic equivalence" (ToolUniverse note,
  section 5).

## 10. What it means for us

### 10.1 For each of the eleven tools

The paper names none of our tools or their originals except PLINK. Facts about our tools
are cited from their own documents; links are *our reading*.

| Tool | Link to the paper | Use for us |
|---|---|---|
| **susie_fast** | None (no fine-mapping anywhere) | — |
| **cojo_fast** | None | — |
| **coloc_fast** | None | — |
| **ldsc_fast** | Genomic data with millions of single-nucleotide polymorphisms (p. 718) | Its validation covers 11.3 million LD scores (org profile). Only a generic link |
| **hyprcoloc_fast** | None | — |
| **mr_fast** | PLINK, indirectly: mr_fast reproduces PLINK 1.9 clumping (org profile). The GWAS Catalog as public data (p. 718) | Weak |
| **popkin_fast** | Reads a PLINK fileset (org profile) | Weak |
| **saige_fast** | Large-scale biobanks (p. 719); reads a PLINK fileset (org profile) | saige_fast builds the relationship matrix for 400,000 people in 4.6 minutes on 32 threads (org profile). Biobank-scale analyses by agents need tools that scale. Generic |
| **plink_fast** | **PLINK is the paper's example of a specialised tool agents must master (p. 714) and of niche software that "may lack adequate online resources" (p. 717)** | The strongest link. plink_fast gives PLINK 1.9's and plink2's files byte for byte for its scope (org profile) and comes with an `AGENTS.md` written for agents. That answers the "lack adequate online resources" point for the part of PLINK it covers |
| **pwcoco_fast** | None | — |
| **gemma_fast** | None (no mixed models) | — |

### 10.2 For the main claim

The claim (issue #103): "AI-written ports of trusted tools can be shown to give the
original's results, and we show how, across a whole set of tools."

* **Supports the premise, not the claim.**
  * Agents are expected to run specialised tools on researchers' behalf (pp. 714–715).
  * PLINK-like software is hard for them (p. 717).
  * Human oversight is needed for validity (p. 721).

  All three make checked, documented tools more valuable. Nothing in the paper concerns
  AI-written ports.
* **Reframes it in two useful ways** (*our reading*):
  1. **Adaptive autonomy** (p. 720). The paper allows high autonomy for "well-defined,
     rule-based processes". A port with a trusted original is about as well-defined as a
     programming task can be: the answer to every call is fixed in advance by the original.
     That is why an AI model can be given the porting and still be held to account. People
     keep the judgements the paper reserves for them: what to port, what counts as a
     correction, what to report upstream (port-tool SKILL, "Ask for guidance";
     CONTRIBUTING).
  2. **Verification without human labels.** The paper says verifying "requires substantial
     high-quality human labeling" (p. 714). It praises cases where steps "can be verified
     through objective tests (for example, ground-truth validation)" (p. 713). For a port,
     the original program provides the ground truth for any input, at no labelling cost.
     That is our organisation's "An established method that is made faster can be checked
     against itself" (org profile, "Why").
* **Weakens?** No. A reviewer might use the "Biomedical programming" paragraph against us:
  AI programming ability "may not easily translate to biomedical research" (p. 719). Our
  evidence is the answer: eleven ports, with per-tool comparisons against their originals
  (READMEs).
* **Pre-empts?** No.

### 10.3 A better way to say why checked tools matter now that agents run analyses

*Our proposal*, in four steps from this paper:
1. Agents will run specialised analysis tools for researchers (p. 715).
2. Those tools are niche and may be poorly documented online (p. 717; the paper says "may").
3. Models are probabilistic and their errors cannot be eliminated (p. 713).
4. So the reliable part of an agent's analysis is the tool, if the tool is right and the
   agent can use it correctly.

Our ports add both halves of step 4: shown to be right against the original, and
documented in `AGENTS.md` for agents. The step from 3 to 4 is ours, not the paper's.

### 10.4 Issues

* **#99 (benchmarks).** The paper's cost section concerns model training and inference
  energy (p. 718), not the compute of the analyses agents run. *Our reading:* an agent's
  analysis costs model tokens plus tool compute. Our ports cut the second, but the paper
  gives no split to cite.
* **#100 (HAPNEST simulated data).** The paper's privacy section lists GDPR and HIPAA limits
  on patient-level data (p. 718). *Our reading:* simulated genotypes let answer keys and
  validation sets be published without these limits. One sentence in our supplement could
  say so; citing this paper for it would be decoration.
* **#104 (freeze).** Nothing.
* **#105 (model comparison).**
  * The paper calls for "dedicated benchmark datasets ... to evaluate domain-specific
    code-writing and tool use", naming PLINK (p. 717).
  * The #105 pilot is such a benchmark. This is the one place where citing p. 717 carries
    an argument rather than decoration.
  * The randomised trial in which experienced developers took 19% longer (ref. 151, cited
    p. 719) is a caution against claims of developer speed-up. #105 should report time and
    cost, not assume gains.
* **#103 (figures and text).** Figure lessons are in section 7.
* **#106 (AI-use statement).** The paper has none, so it is no model. Its author-roles line
  is a model (section 8).

### 10.5 Objections a reviewer could raise from this paper, and answers

1. **"Agents should not have full autonomy in high-stakes biomedical work (p. 720), yet an AI
   model wrote your tools."**
   * The model worked on a well-defined task with a fixed standard.
   * People directed the work and answer for it: the README names them (CONTRIBUTING).
   * People approve scope decisions and upstream reports (port-tool SKILL; CONTRIBUTING).
   * Results are checked against the original, not taken on trust.
2. **"Scientific validity needs human oversight (p. 721)."**
   * The method's validity is inherited from the original, which people already trust.
   * What needs checking is only whether the port reproduces it. That check is mechanical
     and published.
3. **"AI coding ability may not transfer to biomedical software (p. 719)."**
   * Our eleven tools are the counter-example, with per-tool counts of results compared and
     identical (READMEs; org profile).
4. **"A critic agent already does what your second-model review does (Fig. 1)."**
   * A critic inside the same team shares context and blind spots.
   * Our reviewer is a different model, never sees the porter's tests, and posts a hash of
     its set before the run (review-port SKILL).
   * **Be exact:** this exists for 4 of 11 tools on 16 December 2026 (#104).

### 10.6 Sentences our paper could cite, with exact place

1. For the premise that agents must use niche statistical-genetics software:
   * "Biomedical research requires proficiency in specialized bioinformatics tools such as
     PLINK" (p. 714);
   * such packages are "rarely used outside the field and may lack adequate online
     resources" (p. 717).
2. For why a well-defined task can be delegated: agents "can be granted high autonomy for
   well-defined, rule-based processes, such as customizing standardized data analysis
   pipelines" (p. 720).
3. For the need of domain benchmarks of code-writing (#105 supplement): "dedicated benchmark
   datasets are required to evaluate domain-specific code-writing and tool use" (p. 717).
4. For model errors that cannot be removed: techniques "can reduce but not eliminate LLM
   hallucinations" (p. 713).
5. For human responsibility: agents "rely on human researchers for oversight, feedback and
   necessary intervention to ensure scientific validity" (p. 721).

**Where citing would be decoration only.**
* General statements that agents will transform biomedical research (abstract, p. 711).
* Any claim about agents rivalling humans (C1, contradicted inside the paper).
* Privacy, fairness or energy.
* Anything about verification or a second model checking. The paper has no evidence there,
  and our own reviews are stronger.

### 10.7 Recommendation

**Cite in the supplement. One main-text citation is defensible, for one premise only.**
* **The premise.** Agents are expected to run specialised software such as PLINK, which is niche and may be thinly documented online (sentence 1, pp. 714 and 717). Keep the
  paper's "may": it offers no evidence for this.
* **Why it is the best source for that premise.**
  * It is peer-reviewed and biomedical.
  * It names PLINK, a tool we port.
* **When to leave it out of the main text.** If the introduction already cites ToolUniverse
  for the point that agents call scientific tools, this paper adds little there, and the main-text slot
  is better spent on the originals.
* **In the supplement**, it earns citations in:
  * the model-comparison section (sentence 3);
  * the paragraph on how people and models divide the work (sentence 2).
* **Never cite it for** validation, reproducibility or correctness. It has nothing on them.

**Connection to the other notes.**
* The paper sends readers to ToolUniverse for tools (p. 719). The ToolUniverse note
  records that ToolUniverse re-implements coloc.abf and three MR estimators without any
  reported comparison with the originals (ToolUniverse note, section 5).
* The paper's "Biomedical programming" paragraph (p. 719) hopes for agents trained to write
  biomedical software. Henriksson's preprint shows AI translation of bioinformatics code at
  scale, but reports no equality result (Henriksson note, section 5).
* Our paper sits where these two meet: tools an agent can call, written by AI, shown equal
  to the originals.

## 11. Open questions and works to read

**Open questions**
* Do Biomni or Virtual Lab, the end-to-end systems cited here, call PLINK or other
  statistical-genetics tools in practice? If so, which versions, and is anything checked?
  This would show whether agents already run PLINK in practice.
* Does ScienceAgentBench or BioDiscoveryAgent include statistical-genetics tasks? That would
  tell #105 whether a benchmark like ours exists.

**Works cited in the paper that bear on AI-written scientific software, checking by a
second model, or agents using statistical tools.** Full references as printed in the
paper; **not opened by us**. Several are printed with editors as authors (section 8); the
form below is the paper's.
* Chang CC et al. Second-generation PLINK: rising to the challenge of larger and richer
  datasets. *GigaScience* 4, 7 (2015). (ref. 54)
  * The paper's only statistical-genetics tool.
* Chen Z et al. ScienceAgentBench: toward rigorous assessment of language agents for
  data-driven scientific discovery. ICLR 2025, 96934–96990. (ref. 110)
  * Agents writing analysis code.
* Tian M et al. SciCode: a research coding benchmark curated by scientists. NeurIPS 2024
  Datasets and Benchmarks Track, 30624–30650. (ref. 111)
* Laurent JM et al. LAB-Bench: measuring capabilities of language models for biology
  research. arXiv:2407.10362 (2024). (ref. 117)
  * Also used by ToolUniverse; see that note.
* Bragg J et al. AstaBench: rigorous benchmarking of AI agents with a scientific research
  suite. arXiv:2510.21652 (2025). (ref. 118)
* Turcan A, Huang K, Li L, Zhang MJ. TusoAI: agentic optimization for scientific methods.
  arXiv:2509.23986 (2025). (ref. 100)
  * Agents writing and refining scientific methods.
* Tang X et al. CellForge: agentic design of virtual cell models. arXiv:2508.02276 (2025).
  (ref. 99)
  * Agents generating executable model code.
* Liu S et al. DrugAgent: automating AI-aided drug discovery programming through LLM
  multi-agent collaboration. 2nd AI4Research Workshop (2024). (ref. 97)
  * A coder agent that "executes and debugs the code" (p. 717).
* Huang K et al. Biomni: a general-purpose biomedical AI agent. bioRxiv
  https://doi.org/10.1101/2025.05.30.656746 (2025). (ref. 101)
* Swanson K, Wu W, Bulaong NL, Pak JE, Zou J. The Virtual Lab of AI agents designs new
  SARS-CoV-2 nanobodies. *Nature* 646, 716–723 (2025). (ref. 59)
  * Has a critic agent.
* Huang K et al. Automated hypothesis validation with agentic sequential falsifications.
  ICML 2025, PMLR 267, 25372–25437. (ref. 94, POPPER)
  * Agents checking agents' hypotheses.
* Gou Z et al. CRITIC: large language models can self-correct with tool-interactive
  critiquing. ICLR 2024, 57734–57811. (ref. 43)
  * Checking a model's output with external tools.
* Madaan A et al. Self-refine: iterative refinement with self-feedback. NeurIPS 2023,
  46534–46594. (ref. 44)
* Pan MZ et al. Why do multiagent systems fail? ICLR 2025 Workshop on Building Trust in
  Language Models and Applications. (ref. 141)
* Becker J, Rush N, Barnes E, Rein D. Measuring the impact of early-2025 AI on experienced
  open-source developer productivity. arXiv:2507.09089 (2025). (ref. 151)
  * The 19% slower trial.
* Gao S et al. Empowering biomedical discovery with AI agents. *Cell* 187, 6125–6151 (2024).
  (ref. 162)
* Kuehl M et al. BioContextAI is a community hub for agentic biomedical systems. *Nature
  Biotechnology* 43, 1755–1757 (2025). (ref. 82)
  * An MCP hub of "validated scientific sources" (p. 715); what "validated" means there is
    worth checking.
* Gao S et al. Democratizing AI scientists using ToolUniverse. arXiv:2509.23426 (2025).
  (ref. 153)
  * The journal version is covered by the ToolUniverse note.

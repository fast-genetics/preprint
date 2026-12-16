# Externalization in LLM Agents: a survey of memory, skills, protocols and the harness

## 1. Header

**Reference.** Zhou C, Chai H, Chen W, Guo Z, Shan R, Song Y, Xu T, Yang Y, Yu A, Zhang W,
Zheng C, Zhu J, Zheng Z, Zhang Z, Lou X, Zhang C, Fu Z, Wang J, Liu W, Lin J, Zhang W.
*Externalization in LLM Agents: A Unified Review of Memory, Skills, Protocols and Harness
Engineering.* arXiv:2604.08224v1 [cs.SE], 2026.
Link built from the identifier, not opened: https://arxiv.org/abs/2604.08224v1

* **Authors.** 21. Shanghai Jiao Tong University, Sun Yat-Sen University, Shanghai Innovation
  Institute, Carnegie Mellon University and OPPO. Eleven authors are marked as equal
  contributors; the corresponding authors are Jun Wang, Weiwen Liu, Jianghao Lin and Weinan
  Zhang (p. 1).
* **Version and date.** Version 1. The arXiv stamp reads 9 April 2026; the document itself
  is dated 10 April 2026 (p. 1).
* **Licence.** Not stated in the PDF.
* **Peer review.** None. It is a preprint.
* **Kind of paper.** A survey and position paper. It reports no experiment and no data of its
  own. All of its figures are concept drawings.
* **How places are cited.** "p. N" is the PDF page. The main text is pp. 1–44, with a table of
  contents on pp. 2–3. The references are pp. 45–54. There is no appendix.

**Read by:** Claude Opus 5.5 (claude-opus-5-5), 16 December 2026.
* **Read in full:** all 54 pages, both as page images and as text, including the eight
  figures and the whole reference list.
* **Not read:** the cited works and the arXiv abstract page (no web access).
* **Not checked by a person.**

**Where the set questions are answered.**
1. The framework, in the paper's words with pages: section 2 and section 4.1.
2. Where our skills, answer keys, hidden-test review, `AGENTS.md` files and tools fit:
   section 4.2.
3. Does it say that agents should rely on checked tools instead of computing themselves:
   section 4.3.
4. Evaluation, governance, skill quality, and skills or tools written by AI: section 4.4.
5. Which claims are argued and which are shown: section 3.
6. What to cite, and where citing would only be decoration: sections 10.6 and 10.7.
7. The main claim: section 10.2.
8. Figures: section 7.
9. Cited works: section 11.

## 2. In short

1. The paper argues that LLM agents now improve less by changing model weights than by
   moving work out of the model into external structures that persist, can be inspected and
   can be reused. It calls this move "externalization" (p. 5).
2. It names three such structures and one layer that joins them (p. 6):
   * **Memory** holds state across time.
   * **Skills** hold procedural know-how.
   * **Protocols** fix how the agent talks to tools, other agents and users.
   * **The harness**, the runtime around the model, joins the three. It is "not a fourth kind
     of externalization" (p. 6).
3. Each structure answers one weakness of the bare model (p. 5):
   * Memory answers continuity: the model forgets between sessions.
   * Skills answer variance: long procedures are "rederived rather than executed
     consistently".
   * Protocols answer coordination: free-form tool calls are brittle.
4. **Skills** are discussed at most length (pp. 16–24, about 5,200 words). In the paper's
   sense a skill is a file such as `SKILL.md` or `AGENTS.md` that packs a procedure, decision
   rules and "normative constraints" (pp. 17, 21).
5. It is frank that skills do not by themselves make an agent reliable (pp. 21–22).
6. It ends with an agenda (pp. 40, 42–44):
   * treat evaluation as built-in "quality infrastructure";
   * govern changes with review gates, provenance, rollback and regression tests;
   * measure what the harness contributes, by ablation and by swapping the model under a
     fixed harness.
7. Every claim is argued. Its numbers and findings are second-hand, cited from other papers.
8. Statistical genetics, biomedicine and scientific software appear only through two
   citations to the ToolUniverse group (p. 26) and one generic example: a data-analysis
   report built from cleaning, statistics, plotting and narrative skills (p. 20).
9. It never asks whether the tools an agent calls give correct results.

*Our reading:* the paper is useful to us as vocabulary, not as evidence. It gives names
for what our organisation already does:
* the `port-tool` and `review-port` skills, and each tool's `AGENTS.md`, are "authored
  skills";
* the tools are the "executable operations";
* answer keys and held-out reviews are externalized evaluation (p. 40) and "regression
  testing" (p. 42).

It also names the gap we fill. It treats the tools as given and asks only how agents should
find, call and govern them. Whether an AI-written tool computes the right numbers is outside
its frame.

## 3. Claims, with evidence and strength

| # | Claim (place) | Evidence in the paper | Strength |
|---|---|---|---|
| C1 | Agent progress increasingly comes from relocating cognitive burdens out of the model into persistent, inspectable, reusable structures (pp. 1, 5, 44) | Narrative history from weights to context to harness (pp. 7–11); Fig. 2 shows "themes" by year with no counts (p. 7) | Argued. A framing, not a finding |
| C2 | Memory, skills and protocols each answer one weakness of the bare model: continuity, variance and coordination (p. 5) | Conceptual; cites Norman, Kirsh, Clark and Chalmers on cognitive artifacts (pp. 5–6, 23–24, 29, 34–35) | Argued. Section 4.7 says outright it is "primarily theoretical rather than directly empirical" (p. 23) |
| C3 | Skills turn generation into composition: the agent "assembles behavior from pre-validated components" (p. 6) | Conceptual; examples are named systems (Voyager, Claude Code's skill system, SOP agents) (pp. 18–21) | Argued. "Pre-validated" is asserted; how a skill is validated is not discussed |
| C4 | Skills carry governance as well as capability, through normative constraints such as testing requirements and evidence that must be produced before completion (p. 17) | Conceptual | Argued. Matches our practice closely (section 4.2) |
| C5 | Skill externalization "does not guarantee reliability" (p. 21) | Second-hand: SkillProbe on mismatches between what a skill says and what it does (Guo 2026); SkillsBench, where skill utility varies widely across domains and model–agent settings (Li 2026c); a large-scale study of vulnerabilities in public skills (Liu 2026); direct evidence on context-dependent degradation called limited (pp. 21–22) | Moderate, as a pointer to others' data. No numbers are quoted |
| C6 | Protocols "make correct interaction easier and incorrect interaction harder" and enforce rules "rather than relying on the model to self-police" (pp. 25, 29) | Conceptual; surveys MCP, A2A, ACP, ANP, A2UI, AG-UI, UCP and AP2 (pp. 26–27) | Argued |
| C7 | Externalized constraints give "deterministic enforcement at the interface level", unlike the probabilistic shaping of fine-tuning (pp. 38–39) | Conceptual | Argued. It is about enforcing rules, not about numerical results |
| C8 | The harness can be described along six dimensions: loop and control flow, sandboxing, human oversight and approval gates, observability, configuration and policy, and context budget (pp. 31–33) | Description of Codex and Claude Code, which converge on similar structures (p. 33) | Descriptive. The authors call it "a synthesis of recurring patterns ... rather than a closed definition" (p. 30) |
| C9 | Self-reinforcing loops between memory, skills and protocols can amplify errors that no single module's checks catch (p. 37) | Conceptual | Argued |
| C10 | Current benchmarks under-measure what the harness contributes. The field "will continue to attribute to model intelligence what is partly an achievement of externalization design" (pp. 43–44) | None. It proposes transferability (swap the model), maintainability, recovery, context efficiency and governance quality as measures, with ablation and cross-model tests (p. 43) | Argued; an agenda |

## 4. Methods in detail

There are no methods in the experimental sense. The paper is a literature review organised
around one idea, so this section gives the framework and answers the set questions.

### 4.1 The framework, in the paper's words

**The central thesis** (p. 5). Externalization is "the progressive relocation of cognitive
burdens from the model's internal computation into persistent, inspectable, and reusable
external structures". The authors call it "the transition logic" behind recent advances in
memory, skills, protocols and harness engineering.

**The three mismatches** of a bare model, each answered by one structure (p. 5):
* continuity, answered by memory;
* variance, answered by skills;
* coordination, answered by protocols.

**The four claims** that organise the paper (p. 7):
1. Memory externalizes the agent's state across time and turns long-horizon continuity into
   selective retrieval.
2. Skills externalize procedural expertise and turn implicit know-how into explicit, reusable
   guidance.
3. Protocols externalize interaction structure and turn ambiguous communication into
   machine-readable contracts.
4. Harness engineering unifies these into one runtime with constraints, observability,
   feedback loops and control points.

**What each structure does to the task** (p. 6; Conclusion p. 44):
* memory turns recall into recognition, or retrieval;
* skills turn generation into composition;
* protocols turn ad hoc coordination into structured exchange.

**The harness** is "the runtime environment within which these forms of externalization
operate and interact" (p. 6). It is not a fourth form.
* The term is taken from OpenAI's Codex engineering discussions (p. 30).
* Its parts are memory and project context, reusable skills, "protocolized interfaces for
  deterministic interaction with tools and services" and runtime infrastructure (p. 31).
* Fig. 7 (p. 30) draws six dimensions around the model, each with three keywords:
  * memory;
  * skills;
  * protocols ("deterministic interfaces, structured invocation, schema contracts");
  * permission (sandboxing, file-system isolation, network limits);
  * control (recursion bounds, cost ceilings, timeouts);
  * observability (logs, traces, metrics).

**History** (Section 2, pp. 7–11). Capability was first sought in weights (scaling,
alignment), then in context (prompting, chain of thought, retrieval), and now in
infrastructure ("evaluators, test harnesses, and approval loops", p. 10).

**Skills in detail** (Section 4, pp. 16–24)
* **Definition.** Expertise is "a repeatable way of carrying out a task under recurring
  assumptions and constraints" (p. 17).
* **The boundary** between tools, protocols and skills (p. 17; repeated on p. 25): tools
  expose operations, protocols govern how operations are described and invoked, and skills
  encode how a class of tasks should be executed with them.
* **Three components** (p. 17):
  * the operational procedure, the task skeleton;
  * decision heuristics;
  * normative constraints: "testing requirements, scope limits, access restrictions,
    traceability expectations". Once externalized, these constraints can "require
    intermediate validation, or define evidence that must be produced before completion".
    This makes skills "carriers of governance as much as carriers of capability".
* **Specification** (p. 19). A skill file "resembles API documentation more than API
  implementation". It should give five kinds of information:
  1. capability boundaries;
  2. scope of applicability;
  3. preconditions;
  4. execution constraints;
  5. examples together with counterexamples.
* **Loading.** Skills are discovered from registries and loaded step by step, as in Claude
  Code's skill system (pp. 19–20).
* **Binding to tools** (p. 20): "Tools therefore provide the executable operations;
  protocols govern how those operations are described and invoked; skills provide the
  higher-level strategy".
* **Composition** (p. 20). A data-analysis report can be composed of skills for data
  cleaning, statistical analysis, visualisation and narrative. This is the only statistics
  example in the paper.
* **Acquisition**, four routes (p. 21):
  1. **Authored**: "SKILL.md, AGENTS.md, project-level instruction files, or organizational
     SOP templates". The most common and stable route. A failure seen in use becomes "a
     clarified procedure or an added constraint".
  2. **Distilled** from past runs.
  3. **Discovered** by exploration, as Voyager does with self-verification.
  4. **Composed** from other skills.

  In a mature system, "memory provides the evidence, evaluators decide what merits
  promotion" (p. 21).
* **Boundary conditions** (pp. 21–22). Skills can fail in four ways:
  * through semantic misalignment between what a skill says and what it does;
  * through staleness and poor portability across models and settings;
  * through unsafe composition and prompt injection hidden in skill files;
  * through context-dependent degradation.

  A skill "is not a self-sufficient module that remains stable once written" (p. 22).
* **Governance in the harness** (p. 23). Permission checks, approval gates, audit logs and
  rollback "are not part of the skill artifact itself; they are properties of the harness
  environment in which the skill runs".

**Protocols** (Section 5, pp. 24–29) cover four things (pp. 24–25):
* the invocation grammar;
* lifecycle semantics;
* permission and trust boundaries ("what evidence must be produced");
* discovery metadata.

MCP is the main agent–tool protocol. "ToolUniverse and related systems extend this logic
with more specialized tool schemas and interaction conventions" (p. 26, citing the
ToolUniverse and TxAgent preprints).

**Cross-cutting analysis** (Section 7, pp. 35–39)
* Six flows link the three modules (Fig. 8, pp. 35–37).
* "Protocol-level validation therefore acts as a boundary check that is independent of the
  skill's own correctness" (p. 36).
* Tool results must be normalised into memory so that reasoning can rely on "verified
  external state rather than on reconstructed or hallucinated assumptions" (p. 37).
* A trade-off section asks where each burden should live, by update rate, reuse,
  governance needs and cost (p. 38).

### 4.2 Where our skills, answer keys, reviews, `AGENTS.md` files and tools fit

*Our reading* throughout this table: the paper never discusses our work. The mapping is
ours, made with the paper's own terms and pages.

| Our artefact (where it is described) | Place in the framework | Fit, and where it strains |
|---|---|---|
| `port-tool` and `review-port` skills (fast-genetics/skills) | **Authored skills** (p. 21). All three components are present (p. 17). The procedure is the steps from answer key to release. The decision heuristics are how to choose a target and its scope. The normative constraints include the answer key built before the port, and the first run of a held-out set taken as the result | Close fit. Our skills are mostly normative constraints, the "evidence that must be produced before completion" (p. 17). **Strain:** the paper says governance controls are properties of the harness, "not part of the skill artifact itself" (p. 23), and that protocols enforce rules "rather than relying on the model to self-police" (p. 25). Our skills are read and obeyed by the porting agent. The enforcement is outside it: CI on the bundled keys, the reviewer on another model, and the maintainers |
| "Ask for guidance" stops in `port-tool`; maintainers' approval before an error is reported upstream (CONTRIBUTING) | **Human oversight and approval gates**: escalation triggers that halt "and request human input when specific risk signals are detected" (p. 32) | Good fit. The paper treats the level of autonomy as a setting of the harness, per task and per tool (p. 32) |
| Each tool's `AGENTS.md`, which begins "What of the original is here, and what is not" (all eleven), and `CLAUDE.md` pointing to it | **An authored skill or instruction file**: the paper names `AGENTS.md` (p. 21). Also **capability and discovery metadata**, which the agent reads before it acts (pp. 25, 28) | Close fit. "What of the original is here, and what is not" is the paper's first two items of a good skill specification: capability boundaries and scope of applicability (p. 19). `port-tool` says usage is "written once, in `AGENTS.md`", with no separate usage skill (port-tool SKILL, section 10, "README and AGENTS.md") |
| The tools themselves (one binary each, exact mode and default mode) | **Executable operations**: "tools expose operations" (p. 17); "Tools therefore provide the executable operations" (p. 20). Fig. 7 puts "deterministic interfaces" under protocols (p. 30) | The paper's "deterministic" means a fixed call format and enforceable rules. It does not mean reproducible numbers. **The paper never asks whether a tool's results are right.** That is the gap our exact mode fills |
| Stored answer keys from the original; bundled cases run in CI | **Normative constraints** ("testing requirements", p. 17). **Regression testing** as governance infrastructure (p. 42). **Evaluation as "externalized quality infrastructure rather than as a post-hoc measurement"** (p. 40) | Good fit to p. 40 and p. 42. The paper gives no example of such infrastructure. Ours is one, in a domain it never mentions |
| Held-out review on hidden tests, made by a second model of another maker where available; manifest hash posted before the run; first run reported (review-port SKILL) | **Externalized evaluation and verification** (p. 40). **Mandatory review gates** and **provenance tracking** (p. 42). "Self-refine loops that separate generation from critique" (p. 40) | Partial. The paper's only generation-and-critique example is Self-Refine, in which one model critiques itself. **It never discusses a different model checking the first, nor shared blind spots between sessions of one model.** Our rule that "two sessions of one model share their blind spots" (review-port SKILL, "Another model") goes beyond it |
| The public skills repository, forked and maintained across tools | **Shared skills**: "public capability units that can be reused, forked, and maintained across agents" (p. 43) | Fit. The paper warns of drift and low-quality artefacts in shared ecosystems (p. 43) |
| Model comparison, unaided against the `port-tool` skill (issue #105, arms 1 and 2) | **Ablation studies** "that remove individual harness components", and **cross-model transfer tests** "that hold the harness constant while varying the base model" (p. 43) | Close fit. The paper proposes this design and reports none. Issue #105 says the difference between the arms is "what the skill is worth" |
| Freeze table of tool, version, commit and original's version (issue #104) | Provenance and versioning (p. 38); deterministic rollback (p. 42) | Fit. *Our proposal:* the paper's warning that skills go stale (p. 22) suggests also recording which version of the `port-tool` skill each port was made with |

### 4.3 Does it say an agent should rely on checked, deterministic tools instead of computing itself?

**Short answer: not in those terms.** No sentence says that numerical or scientific work
should go to verified tools because a model computes unreliably. The paper also never asks
whether the tools are correct. The sentences that come closest are these:

1. **Routing to the best substrate** (p. 41). "Externalization resolves this tension by
   routing each class of cognitive work to the substrate best suited for it". In the
   digital case the execution modules are "tool calls and code interpreters". The reason
   given is the clash between slow deliberation and fast, reactive execution. It is about
   speed and latency, not correctness.
2. **Verified state over reconstruction** (p. 37). Tool results are normalised so that later
   reasoning can rely on "verified external state rather than on reconstructed or
   hallucinated assumptions". This is the nearest sentence to our argument. It assumes the
   tool's output is the verified thing.
3. **Composition over improvisation** (p. 6). The agent "assembles behavior from pre-validated
   components rather than improvising each step de novo". This is said of skills, not of
   computational tools. "Pre-validated" is not explained.
4. **Deterministic enforcement** (pp. 38–39). Fine-tuning gives "probabilistic behavioral
   shaping", whereas externalized constraints give "deterministic enforcement at the
   interface level". Then: "the more consequential the agent's actions, the stronger the
   case for making the governing logic explicit and inspectable" (p. 39).
5. **The variance problem** (p. 5): "Long multi-step procedures are often rederived rather
   than executed consistently". And on p. 24: "LLMs are often not especially reliable at
   reproducing long multi-step procedures in a stable and repeatable manner".

**The counterweight** (p. 39). For "ultra-fast, low-variance, or purely semantic tasks", the
model's own knowledge "remains substantially simpler and often more reliable".

*Our reading:* sentences 2, 4 and 5 together give the argument. A model re-derives long
procedures unreliably. Fixed, inspectable external procedures remove that variance, and
the more consequential the action, the stronger the case. A statistical-genetics tool is
the extreme case: the whole procedure is fixed in code and its output is the "verified
external state". The paper stops there, and our paper starts there. If the tool is itself
written by an AI model, the state is only "verified" once the tool has been shown to give
the trusted original's results.

### 4.4 Evaluation, governance, skill quality, and skills or tools written by AI

**Evaluation**
* Most evaluation today lives in the model's reasoning or in benchmarks run after the fact.
  The paper proposes making evaluation criteria, rubrics and verification procedures
  runtime parts of the harness (p. 40).
* It names two early signs: "verifiability-first" engineering (Zhu and Lu 2026) and
  self-refine loops (Madaan et al. 2023) (p. 40).
* Benchmarks of task completion under fixed prompts systematically under-measure the
  infrastructure (p. 43).
* Proposed measures (p. 43):
  * transferability: swap the model and keep the harness;
  * maintainability;
  * recovery robustness;
  * context efficiency;
  * governance quality.
* Proposed strategies (p. 43): ablation, cross-model transfer tests, and long-horizon
  metrics of success, cost and drift.

**Governance**
* Governance should be designed into the harness, not added afterwards (p. 42). Its parts:
  "Mandatory review gates for critical updates, provenance tracking for memory and skill
  changes, deterministic rollback mechanisms, and regression testing" (p. 42).
* A system's quality is judged also by how transparently and reversibly it works (p. 43).
* Security threats grow as human supervision weakens (p. 42):
  * memory poisoning;
  * malicious skill injection;
  * protocol spoofing.
* Shared infrastructure amplifies these problems. Version control, permission audits,
  provenance and rollback become part of institutional design (p. 43).

**Skill quality**
* Skills do not guarantee reliability (p. 21). The four failure kinds are in section 4.1.
* Skills stay trustworthy only if their real execution histories are continuously written
  back into memory (p. 36).
* Validated skill combinations can be promoted to new skills (p. 21). Skills that are
  repeatedly validated come to work like institutions (p. 43).
* How a skill is validated is never specified beyond "evaluators decide what merits
  promotion" (p. 21).

**Skills or tools written by AI**
* Skills that are distilled from past runs or discovered by exploration are AI-made skills
  (p. 21).
* Self-evolving harnesses are discussed (pp. 41–42). Humans still revise memory policies,
  skills and execution logic in most systems. One route is program synthesis: "the model
  proposes patches after a failed trajectory, and sandboxed tests validate them before
  deployment" (p. 42).
* An adaptive harness that drifts without governance can add failure modes faster than it
  removes old ones (p. 42).
* **Nothing is said about AI-written scientific tools, or about checking AI-written code
  against a reference implementation.** Tool creation appears only in one cited title,
  OpenEarth-agent, "from tool calling to tool creation" (reference on p. 54). That work is
  shown in Fig. 1 (p. 4) and cited on p. 38 for another point: one-off behaviour may not
  justify the cost of externalization. Tool creation itself is not discussed.

## 5. How equality with the original was checked

Does not apply: the paper ports nothing and compares nothing. What it does say about
verification is in section 4.4. The nearest idea to ours is regression testing as
governance (p. 42), with no example from science.

## 6. Benchmarks

Does not apply: there are no speed, memory or accuracy measurements. What the paper says
benchmarks should measure (transferability, ablation, cross-model tests; p. 43) bears on
the design of issue #105 and is used in section 10.4.

## 7. Every figure and table

There are eight figures and no tables. All are concept drawings with no data.

**Fig. 1 (p. 4), "Externalization as the organizing principle of LLM agent design."**
* **What it shows.** Three bands:
  1. The human arc of externalization: thought, language, writing, printing, computing.
     Arrows are labelled spoken words, written symbols, mass-produced text and digital
     data.
  2. The agent arc: weights, then memory, skills and protocols, then the harness, labelled
     "externalized agency".
  3. A literature landscape on a blue ribbon running weights → context → harness. Dashed,
     coloured boxes hold the names of works, many with company or university logos.
     ToolUniverse and TxAgent sit in the tool and protocol box.
* **Good.** The two parallel arcs give the thesis in one glance.
* **Bad.** The landscape band is a dense collage of names and logos. It is unreadable at
  page size and implies a completeness the text does not claim.
* **Lesson for our Fig. 1.** One analogy band can carry the thesis, for example "trusted
  original → AI-written port → checked against the original". Leave out logos and lists of
  works.

**Fig. 2 (p. 7), "Community theme evolution across three capability layers."**
* **What it shows.** Nested rounded boxes: weights inside context inside harness. Each holds
  topic words, such as RLHF and fine-tuning in weights, RAG and chain of thought in context,
  and MCP, skills, A2A and orchestration in the harness. Above them, a 2022–2026 timeline of
  arrows that grow longer.
* **Bad.** It looks like a data chart but holds no counts. *Our reading:* a reviewer would
  ask what the arrow lengths measure.
* **Lesson.** Do not draw anything in our overview that a reader could take for data.

**Fig. 3 (p. 9), "Externalization architecture of a harnessed LLM agent."**
* **What it shows.**
  * The harness, in yellow, sits at the centre with dashed orbits.
  * Three coloured circles surround it, each with its sub-parts:
    * memory, blue: working context, semantic, episodic and personalised memory;
    * skills, green: operational procedure, normative constraints, decision heuristics;
    * protocols, pink: agent–user, agent–agent, agent–tool.
  * Operational elements sit on the orbit: sandbox, sub-agent orchestration,
    observability, compression, evaluator and approval loop.
* **Good.**
  * One colour per concept, kept in later figures (Figs 5–8).
  * Which part lives where can be read at a glance.
* **Lesson for our Fig. 1.** Give each role one colour and keep it across both figures. For
  example, reuse our fixed chart colours: original grey #898781, exact mode light blue
  #7fb2ee, default mode blue #2a78d6 (port-tool SKILL, "The charts"). Then the overview drawing
  and the gains chart share one key.

**Fig. 4 (p. 12), "Memory as externalized state."**
* **What it shows.** A left-to-right flow under chevrons: raw context → memory content →
  memory architectures → harness integration. Icons stand for the kinds of memory; boxes
  stand for the architectures; a loop returns to the agent core.
* **Good.** The chevrons give the reading order.
* **Bad.** There are too many small boxes.

**Fig. 5 (p. 16), "Skills as externalized expertise."**
* **What it shows.** Four columns under chevrons:
  1. Acquisition: authored, distilled, discovered, composed.
  2. The skill artefact:
     * procedures, drawn as a chain A→B→C;
     * heuristics, drawn as a branching tree;
     * constraints, drawn as a shield;
     * a manifest of capabilities, preconditions and scope.
  3. Activation: registry, discovery, progressive disclosure, composition, context.
  4. Runtime: tools, APIs, files, agents, protocols.
* Red warning triangles mark where things fail: semantic mismatch, context degradation,
  unsafe composition, staleness.
* **Good.** Failure points are drawn on the pipeline itself.
* **Lesson for our Fig. 1.** Draw the port's life as a chain, and mark on the chain where
  each check sits: answer key, comparison, held-out review. Use one symbol for "checked
  here", as this figure uses one for "can fail here".

**Fig. 6 (p. 25), "Protocols as externalized interaction."**
* **What it shows.**
  * Upper band, a chevron sequence: isolated model calls → hard-coded APIs → standardised
    protocols → an "agentic web".
  * Lower band: the harness with three boxes, Interact, Perceive and Collaborate.
* **Note.** Plain history, no data.

**Fig. 7 (p. 30), "The harness as cognitive environment."**
* **What it shows.** A ring of six coloured sectors around the "Foundation Model (Agent
  Core)": memory, skills, protocols, permission, control, observability. Each sector has
  exactly three keywords.
* **Good.** A strict grammar: six sectors, three words each.
* **Lesson.** If our overview has a panel per tool or per step, give every panel the same
  number and kind of items.

**Fig. 8 (p. 35), "Couplings among memory, skills, and protocols."**
* **What it shows.** A triangle (skills at the top, memory and protocols below) with the
  harness at the centre. Six labelled arrows carry the flows: experience distillation,
  execution recording, capability invocation, capability generation, strategy selection
  and result assimilation.
* **Good.** Every arrow is named.
* **Lesson.** Label our arrows with what flows: "outputs of the original", "port",
  "hidden calls", "first-run result".

**Overall lessons for our two figures** (*our reading*)
1. All eight figures are drawings, and the paper is honest that it has no data. Our Fig. 1
   can be a drawing, but our claim needs data. The per-tool "compared / identical" panel
   proposed in issue #103 belongs in Fig. 2 or in the caption, not in the drawing.
2. The most reusable devices are three:
   * one colour per role, kept across figures (Fig. 3);
   * a lifecycle chain with marks where checks sit (Fig. 5);
   * labelled arrows (Fig. 8).
3. Avoid the logo collage (Fig. 1, lower band) and charts without data (Fig. 2).

## 8. How the paper is built

* **Length.** 54 pages: abstract p. 1; contents pp. 2–3; main text pp. 4–44; references
  pp. 45–54.
* **Words per section.** Counted with `wc -w` on the extracted text, by section heading.
  Figure captions, text inside figures and page numbers are included, so the counts are
  about ±5%.

  | Part | Words |
  |---|---|
  | Abstract | 230 |
  | 1 Introduction | 1,867 |
  | 2 Background: from weights to context to harness | 2,027 |
  | 3 Externalized state: memory | 2,769 |
  | 4 Externalized expertise: skills | 5,203 |
  | 5 Externalized interaction: protocols | 2,780 |
  | 6 Unified externalization: harness engineering | 3,398 |
  | 7 Cross-cutting analysis | 2,318 |
  | 8 Future discussion | 3,024 |
  | 9 Conclusion | 257 |
  | Sections 1–9 together | 23,643 |
  | References | 6,146 (about 204 entries, our count) |

* **Structure.** Each module section (3, 4, 5) follows the same order: what is
  externalized, how, in the harness, and finally "as cognitive artifact".
* **Abstract.** One paragraph with no numbers. It states the thesis, the four-part
  framework and the open problems in evaluation and governance (p. 1).
* **Availability.** No code or data; none needed.
* **AI use.** No statement.
* **Author parts.** No contribution statement beyond the equal-contribution marks (p. 1).
* **Funding.** No acknowledgements and no funding statement.
* **The reference list has duplicates** (pp. 45–54):
  * the same Ehtesham et al. survey (arXiv:2505.02279) three times;
  * Du et al. (arXiv:2603.07670) twice;
  * Xu and Yan (arXiv:2602.12430) twice;
  * Yang et al.'s protocol survey twice;
  * SWE-agent twice;
  * chain-of-thought (Wei et al.) twice;
  * Anthropic's MCP announcement twice;
  * Google's A2A twice.

## 9. Limits

### 9.1 Stated by the authors

* Section 4.7 is "primarily theoretical rather than directly empirical" (p. 23).
* The harness definition is "a synthesis of recurring patterns ... rather than a closed
  definition" (p. 30).
* Externalization has costs (p. 39):
  * latency;
  * context overhead;
  * "lost in the middle" effects;
  * for some tasks the model alone is simpler and "often more reliable".
* Skills do not guarantee reliability; direct evidence on degradation in context is
  limited (pp. 21–22).
* Self-evolving systems can drift (p. 42).

### 9.2 Seen by us

* No data of its own. Cited findings are given without numbers, for example SkillsBench
  (p. 22) and the vulnerability study (p. 22).
* "Pre-validated components" (p. 6) and "verified external state" (p. 37) are used without
  saying who validates or verifies, or how.
* "Deterministic" is used for interfaces and enforcement (pp. 30, 31, 38, 39), never for
  computed results.
* No discussion of the correctness of tools, of numerical reproducibility, or of scientific
  software. Biomedicine enters only through ToolUniverse and TxAgent (p. 26).
* Generation and critique are illustrated only by Self-Refine (p. 40). Its title, as given
  in the reference list, is "iterative refinement with self-feedback" (p. 49): one model
  critiquing itself. The case of a second, independent model is not discussed.
* Duplicated references (section 8).
* Most authors are at Shanghai Jiao Tong University and four are at OPPO (p. 1). The worked
  systems are general-purpose coding agents, Codex and Claude Code (pp. 33–34). Scientific
  agents are absent.

## 10. What it means for us

### 10.1 For each of the eleven tools

The paper names none of our tools, their originals, or any statistical-genetics method.
What follows is the framework applied to each tool; *our reading* throughout. Facts about
our tools are cited from their own documents.

| Tool | Where it sits | What the paper adds or asks |
|---|---|---|
| **susie_fast** | Executable operation (p. 20). `AGENTS.md` as capability description (p. 19) | No held-out review yet (issue #104). In the paper's terms, the mandatory review gate (p. 42) is missing for this tool |
| **cojo_fast** | Same | Same gap (#104) |
| **coloc_fast** | Same | Same gap (#104) |
| **ldsc_fast** | Same | Same gap (#104) |
| **hyprcoloc_fast** | Same | Same gap (#104) |
| **mr_fast** | Same. Its scope spans several originals (TwoSampleMR, MR-PRESSO, PLINK 1.9 clumping; org profile) | Closest to the paper's composition example: an analysis report composed of skills (p. 20). Same review gap (#104) |
| **popkin_fast** | Same | Same review gap (#104) |
| **saige_fast** | Same | Has an independent review, 1,292 calls (saige_fast README, headline table). Fits "review gates" (p. 42) |
| **plink_fast** | Same | The independent review of 0.4.0 found 215 differences in 4,224 calls; 0.4.1 fixed 19 clumping results and two invalid-input checks (plink_fast README, "Is it really the same?"). This is the "regression testing" and "review gate" of p. 42, with numbers the paper never has |
| **pwcoco_fast** | Same | Has a held-out review (#104) |
| **gemma_fast** | Same | A review by an independent agent failed on 1 of 551 calls in its first run and passed after repairs (gemma_fast README, opening summary and validation table). This is an example of reporting the first run, which the paper's criterion of transparency and reversibility (p. 43) favours |

### 10.2 For the main claim

The claim (issue #103): "AI-written ports of trusted tools can be shown to give the
original's results, and we show how, across a whole set of tools."

* **Supports, as background.** The paper argues that reliability now comes from external,
  inspectable artefacts rather than from the model (pp. 5, 44). Our claim is a concrete case:
  the trust in an AI-written port does not come from the model but from external
  artefacts. These are the answer key made by the original, the bundled cases in CI, and
  the hidden set made by a second model.
* **Reframes, usefully.** *Our reading:* the paper's own agenda item, "treat evaluation as
  externalized quality infrastructure rather than as a post-hoc measurement" (p. 40), is
  what our method does for code. The answer key is built before the port, and the verdict
  comes from a set the porter never saw.
* **Weakens nothing directly.** A reviewer could use p. 21 ("does not guarantee
  reliability") and p. 22 (utility varies by model) to ask what our skills are worth. The
  answer is that our claim does not rest on the skill. It rests on comparison with the
  original. What the skill is worth is a separate question (#105).
* **Pre-empts nothing.** No AI-written tool, no comparison with an original, no numbers.

### 10.3 A better way to say why checked tools matter now that agents run analyses

*Our proposal*, built from the paper's sentences:
1. A model does not carry out long procedures the same way twice (pp. 5, 24).
2. Moving the procedure into a fixed external tool removes that variance. The agent then
   reasons from "verified external state" instead of reconstructing it (p. 37).
3. The more consequential the action, the stronger the case (p. 39).
4. But the external tool is only "verified" if it is right. When the tool itself is
   written by an AI model, rightness has to be shown, and for a port the trusted original
   gives the standard to show it against.

Step 4 is ours; the paper stops at step 3. Our organisation profile says it as "An
established method that is made faster can be checked against itself" (org profile, "Why").

### 10.4 Issues

* **#99 (benchmarks) and #100 (HAPNEST simulated data).** Nothing in the paper bears on
  them.
* **#104 (freeze).** Provenance, versioning and rollback (pp. 38, 42) support the freeze
  table. *Our proposal:* record the version of the `port-tool` skill each port was made
  with, since the paper warns that skills go stale (p. 22).
* **#105 (model comparison).**
  * The paper's p. 43 gives the vocabulary for the design and one sentence to cite in its
    supplement section:
    * arm 1 against arm 2 is an "ablation" of a harness component;
    * running several models under the same task card is a "cross-model transfer test".
  * Its claim that the field over-credits model intelligence (p. 44) is the question
    arm 2 answers for porting.
  * SkillsBench (Li et al. 2026c, cited p. 22; not opened) measures skill utility across
    settings. It is the nearest prior design and should be read before #105 is written up.
* **#103 (figures and text).** Figure lessons are in section 7. For the text, see 10.6.
* **#106 (AI-use statement).** The paper has none, so it is no model.

### 10.5 Objections a reviewer could raise from this paper, and answers

1. **"Skills do not guarantee reliability (p. 21); why should a skill-driven port be
   trusted?"**
   * Trust does not come from the skill. It comes from the original's outputs, compared
     without tolerance in exact mode, and from a hidden set made by another model.
   * The skill only makes the work repeatable.
2. **"Your skill's rules are self-policed by the agent (p. 25)."**
   * The checks that decide are outside the porting agent:
     * CI on bundled answer keys;
     * a reviewer on another model, with a hashed manifest posted before the run and the
       first run recorded (review-port SKILL);
     * maintainers who approve upstream reports (CONTRIBUTING).
   * **Be exact about coverage:** hidden-test reviews exist for 4 of 11 tools on
     16 December 2026 (#104).
3. **"Is the result due to the model or to your scaffolding (p. 44)?"**
   * Issue #105 separates these: unaided against with the skill.
   * Until it reports, the paper should not claim that the skill is what made ports
     correct.
4. **"Shared skills drift and can be low quality (p. 43)."**
   * Our skills are versioned in a public repository.
   * *Our proposal:* tie each port to a skill commit (#104).

### 10.6 Sentences our paper could cite, with exact place

Sentences 1–3 carry points we need. Sentence 4 is an analogy for the supplement. Sentence 5
would decorate unless the text argues about stakes.

1. For the model comparison design (supplement): measures should include "cross-model
   transfer tests that hold the harness constant while varying the base model" and
   "ablation studies that remove individual harness components" (p. 43).
2. For framing `AGENTS.md` and skills as a known practice (supplement): authored skills come
   as "SKILL.md, AGENTS.md, project-level instruction files, or organizational SOP
   templates" (p. 21).
3. For why checked external tools matter (supplement, or the main text if the argument of
   10.3 is used):
   * long procedures "are often rederived rather than executed consistently" (p. 5);
   * external results let reasoning rely on "verified external state rather than on
     reconstructed or hallucinated assumptions" (p. 37; said of storing tool outputs in memory, not of
     checking tools, so quote it only for that).
4. For the governance analogy (supplement): "Mandatory review gates ..., provenance tracking
   ..., deterministic rollback mechanisms, and regression testing" (p. 42).
5. For high stakes: "the more consequential the agent's actions, the stronger the case for
   making the governing logic explicit and inspectable" (p. 39).

**Where citing would be decoration only.**
* Any citation for "agents use tools" or "agents use MCP". ToolUniverse (another note)
  covers that with data.
* Any citation for "skills are useful". The paper has no data.

### 10.7 Recommendation

**Cite in the supplement, not in the main text.**
* The paper is an unreviewed survey with no data, from general-purpose agent research. It
  has nothing on scientific software or correctness.
* Our ~1,100-word main text cannot spend a reference on vocabulary.
* In the supplement it earns one citation in two places:
  * the description of the skills and `AGENTS.md` (sentence 2);
  * the design of the model comparison (sentence 1).
* If the main text explains why checked tools matter (10.3), do not rest it on the p. 37 sentence.
  In its place that sentence is about storing tool outputs in the agent's memory, so "verified" there
  does not mean that the tool was checked. ToolUniverse serves better: it has data and is in the same
  field. (Corrected by the orchestrating agent, Claude Fable 5.2, after reading p. 37.)

**Connection to the other notes.**
* ToolUniverse appears in this paper only as an example of specialised tool schemas
  (p. 26; Fig. 1). The ToolUniverse note shows that its own supplement says registration
  does "not establish ... algorithmic equivalence" (ToolUniverse note, section 5). That is
  the same blind spot as here: the tool layer is assumed correct.
* Henriksson's AI translation paper finds that "the tests generated by agentic AIs are
  largely insufficient" (Henriksson note, section 9.1). That tempers this paper's hope that
  "sandboxed tests validate" AI-proposed patches (p. 42).
* Our answer keys from the original program, and the second-model hidden sets, answer
  both.

## 11. Open questions and works to read

**Open questions**
* Does the "verifiability-first" framework (Zhu and Lu 2026) say anything about checking
  AI-written code against a reference? It is the paper's only pointer to verification as
  design.
* Is our split, with governance written in the skill text and enforcement outside the agent
  (section 4.2, first row), a weakness to fix? For example, a CI gate could refuse a merge
  without a first-run record. Or is it enough to state it?

**Works cited in the paper that bear on AI-written scientific software, checking by a
second model, or agents using statistical tools.** Full references as printed in the
paper; **not opened by us**.
* Gao S, Zhu R, Sui P, Kong Z, Aldogom S, Huang Y, Noori A, Shamji R, Parvataneni K,
  Tsiligkaridis T, Zitnik M. Democratizing AI scientists using ToolUniverse.
  arXiv:2509.23426, 2025.
  * An earlier version of the paper in the ToolUniverse note, which another reader read.
* Gao S, Zhu R, Kong Z, Noori A, Su X, Ginder C, Tsiligkaridis T, Zitnik M. TxAgent: an AI
  agent for therapeutic reasoning across a universe of tools. arXiv:2503.10970, 2025.
  * Agents calling biomedical tools.
* Li X, Chen W, Liu Y, Zheng S, Chen X, He Y, Li Y, You B, Shen H, Sun J, et al.
  SkillsBench: benchmarking how well agent skills work across diverse tasks.
  arXiv:2602.12670, 2026.
  * What a skill is worth; nearest design to #105 arm 2.
* Hsiao V, Roberts M, Smith L. Procedural knowledge improves agentic LLM workflows.
  arXiv:2511.07568, 2025.
  * Cited for process-level failures: skipped steps, misordered operations (p. 17).
* Ling G, Zhong S, Huang R. Agent skills: a data-driven analysis of Claude skills for
  extending large language model functionality. arXiv:2602.08004, 2026.
  * Skill quality in practice.
* Guo Z, Chen Z, Nie X, Lin J, Zhou Y, Zhang W. SkillProbe: security auditing for emerging
  agent skill marketplaces via multi-agent collaboration. arXiv:2603.21019, 2026.
  * Agents auditing skills: one model checking another's artefact.
* Liu Y, Wang W, Feng R, Zhang Y, Xu G, Deng G, Li Y, Zhang L. Agent skills in the wild: an
  empirical study of security vulnerabilities at scale. arXiv:2601.10338, 2026.
  * Relevant because our skills are public.
* Madaan A, Tandon N, Gupta P, Hallinan S, Gao L, Wiegreffe S, Alon U, Dziri N, Prabhumoye S,
  Yang Y, Gupta S, Majumder BP, Hermann K, Welleck S, Yazdanbakhsh A, Clark P. Self-Refine:
  iterative refinement with self-feedback. 2023. https://arxiv.org/abs/2303.17651
  * One model critiquing itself: the contrast to our second-model rule.
* Zhu L, Lu Q. Verifiability-first AI engineering in the era of AIware: a conceptual
  framework, design principles, and architectural patterns for scalable verification. 2026
  (dated 7 January 2026; no venue or identifier given in the reference).
* Chen M, Tworek J, Jun H, et al. Evaluating large language models trained on code. 2021.
  https://arxiv.org/abs/2107.03374
  * HumanEval: AI-written code judged by tests. Cited by the paper among the sources for
    normative constraints (p. 17).
* Lee WY. Capable but unreliable: canonical path deviation as a causal mechanism of agent
  failure in long-horizon tasks. arXiv:2602.19008, 2026.
  * Why long procedures drift.
* Nandi S, Datta A, Nama R, et al. SOP-bench: complex industrial SOPs for evaluating LLM
  agents. 2026. https://arxiv.org/abs/2506.08119
  * Agents following written procedures.

None of the roughly 200 references is about statistical genetics, numerical
reproducibility, or porting or translating scientific code (our check of pp. 45–54).

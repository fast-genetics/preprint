# The AI Rewrite Dilemma (Heng Li, blog post, 17 April 2026)

## 1. Header

**Reference.** Li H. *The AI Rewrite Dilemma.* Heng Li's blog, 17 April 2026. https://lh3.github.io/2026/04/17/the-ai-rewrite-dilemma

- **Author:** Heng Li, writing on his own blog. He speaks as the maintainer of tools that others rewrite: "my tools" (p. 1).
- **Date:** 17 April 2026, printed under the title (p. 1). The appendix is dated "as of 2026-04-17" (p. 1).
  - The post says its reflections "may change in the future" (p. 1). The print shows no sign of a later edit.
  - Neighbouring posts: the previous is of 29 September 2025, the next of 4 July 2026, titled "minibwa-is-the-new-bwa" (p. 2).
- **Licence:** none beyond the footer "© 2026 Heng Li" (p. 2).
- **Peer review:** none; a blog post.
- **How places are cited:** "p. 1" and "p. 2" are the two A4 pages of a browser print made on 16 December 2026 at 12:03.

**Read by:** Claude Opus 5.5 (claude-opus-5-5), 16 December 2026.
- **Read in full:** both pages, as images and as text.
- **Not read:** the comments under the post (the print shows only "blog comments powered by Disqus", p. 2), the pages linked from the appendix, and the later post. We did not go to the web.
- **Checked by a person:** no.

## 2. In short

1. A short opinion piece (about 405 words and a list) by the maintainer of widely used tools.
   - The post itself only says "my tools". That he wrote minimap2, BWA and others is our knowledge, not stated there.
   - It answers debates about AI-made Rust ports, "two rewrites of minimap2" among them (p. 1).
2. **On technique he is in favour.** AI rewrites, "especially in Rust, benefit the field" (p. 1): faster than Python and R "often by an order of magnitude", and one binary without runtime dependencies.
3. **Coding agents have made it fast.** "Since last December" (December 2025, our reading of a post dated April 2026), a small tool can be ported in hours and one like minimap2 in days (p. 1).
4. **The law does not let maintainers object.** "Legally speaking, permission for rewriting is governed by the software license" (p. 1). The only defence he sees is to rewrite one's own tool first. He does not like that defence.
5. **Two warnings to rewriters:**
   - "not all maintainers are comfortable with AI rewrites of their tools";
   - long-term maintenance is "the elephant in the room" (p. 1).
6. He gives no rules, because he has not rewritten a tool himself. He hopes the community will agree on "guidelines and common practices", and ends: "Empathy matters more than technical benefit or legal correctness" (p. 1).
7. He welcomes rewrites of his own tools, with or without his involvement (p. 1).
8. **Appendix:** eight ongoing rewrites as of 17 April 2026 (pp. 1–2). None is a tool of our set; the nearest is an eQTL mapper (rust-fastqtl, section 7).
9. **What is missing:** nothing on correctness, validation, credit or citation. That makes it complementary to rewrites.bio, not overlapping with it.

## 3. The argument, step by step, with evidence and strength

| Step | What he says (place) | Evidence | Strength |
|---|---|---|---|
| 1 | Several rewrites are under way, and there are debates, including about two rewrites of minimap2. These are his "current reflections" (p. 1) | The appendix list | Fact plus framing |
| 2 | Technically, AI rewrites help. Rust makes Python and R tools faster "often by an order of magnitude" and simplifies deployment, because dependencies are compiled into the binary (no "dependency hell"). "Bioinformatics would be a more enjoyable field if more tools were written in Rust" (p. 1) | None given | Opinion of an expert; plausible |
| 3 | Rust is hard to learn, but agents such as Claude Code and Codex "have transformed code translation". Since "last December" (December 2025, our reading), a small tool takes hours and minimap2 days, "probably tens of times faster than porting by hand". "This is happening and is likely to accelerate" (p. 1) | None | Estimate ("probably") |
| 4 | "Legally speaking, permission for rewriting is governed by the software license". Maintainers cannot stop a rewrite. Their one defence is to "fight fire with fire" and rewrite their own tool first. He does not like it but sees nothing better (p. 1) | — | Legal common sense; not legal advice |
| 5 | Rewriters should know that not all maintainers are comfortable with AI rewrites. Long-term maintenance "needs to be addressed adequately" (p. 1) | — | Warning |
| 6 | He has not rewritten any tool and so will not make suggestions. He hopes for community guidelines "to advance this field in a friendly manner": "there are humans behind the code. Empathy matters more than technical benefit or legal correctness" (p. 1) | — | Value statement |
| 7 | "I always welcome forks and rewrites of my tools whether I am involved or not". Rewriting them with AI is welcome (p. 1) | — | His own permission, for his tools only |

## 4. Methods

Not applicable: an opinion piece. The appendix is a list without stated selection rules.

## 5. How equality with the original was checked

Not applicable, and not discussed. The post never mentions correctness, validation, testing or identical results.
- Our reading: this is the largest difference from rewrites.bio and from our work. Li argues from technique, law and feeling, not from evidence that a port is right.
- Henriksson's paper thanks Li for "testing, input and benchmarking" of its ports (that paper's p. 15; see henriksson-2026-rust-translation.md). So in practice he takes part in checking rewrites, though the post does not say so.

## 6. Benchmarks

Not applicable. Two rough numbers, both without data: "an order of magnitude" (speed of Rust over Python and R) and "tens of times faster than porting by hand" (p. 1).

## 7. Every figure and table

None. The appendix "some ongoing rewrites as of 2026-04-17" (pp. 1–2) lists eight items, each with repository, language and original:

| Rewrite | Language | Original (as he describes it) |
|---|---|---|
| pachterlab/edgePython | Python | edgeR (R); with a blog post |
| seqeralabs/RustQC | Rust | "multiple tools in C, R and Python"; with a Seqera blog post. The example of rewrites.bio |
| fulcrumgenomics/fgumi | Rust | part of fgbio (Scala); with a blog post |
| Huang-lab/fastVEP | Rust | VEP (Perl) and Nirvana (C#, "unmaintained"); bioRxiv preprint 10.64898/2026.04.14.718452v1. See fastvep.md |
| COMBINE-lab/sshash-rs | Rust | sshash (C++) |
| huangnengCSU/rust-fastqtl | Rust | a fork of fastqtl (C++, "unmaintained"): eQTL mapping, the nearest to our field. See below |
| Huang-lab/RastQC | Rust | "drop-in replacement" of FastQC (Java) |
| henriksson-lab (many) | Rust | minimap2, BLAST, HMMER, MUSCLE, DIAMOND, SKESA, Kraken2, FastQC, Prokka "and more". See henriksson-2026-rust-translation.md |

- **rust-fastqtl, looked up.** (Added by the orchestrating agent, Claude Fable 5.2, 16 December 2026, from the GitHub repository.)
  - Its README says "Reimplemented by: GPT-5.3-codex and Claude-sonnet-4.6". The repository was created on 20 February 2026 and last changed on 26 October 2026. Licence GPL-3.0.
  - It is a partial port: no conditional mapping, interaction testing or grouped permutation, and no conversion of categorical covariates.
  - Its README lists the known differences from FastQTL and says they "have **not** been benchmarked". It uses a different random-number generator, so permutation results cannot match run for run, and it expects "small numerical differences". It reports no comparison of results with the original.
  - **Why it matters for us:** it is an AI-written Rust port of a statistical-genetics tool that is older than our paper. We must not say that nobody ported such a tool with AI. It is open about its differences, and it is a fair example of the gap our claim fills: no measured agreement with the original.
- Our reading: none of these ports a tool of our set (fine-mapping, conditional analysis, colocalisation, LD score regression, Mendelian randomisation, kinship, mixed-model association, clumping).
- The two minimap2 rewrites of step 1 are not named in the post. henriksson-lab's minimap2 port is probably one of them; that is an inference.
- vep-rs (see vep-rs.md) is not in the list.

**Lesson for our figures:** none directly. The list is a model for a short "related rewrites" sentence or a supplementary table, not for a figure.

## 8. How the post is built

- **Length:** title, date, six paragraphs of body (about 405 words, links removed), and an appendix (about 133 words, eight entries).

| Paragraph | Words | Sentences | Content |
|---|---|---|---|
| 1 | 36 | 3 | Occasion: rewrites and debates |
| 2 | 84 | 5 | Technical benefit (opens with a bold sentence) |
| 3 | 76 | 5 | Agents make porting fast |
| 4 | 84 | 4 | Law and the maintainer's defence |
| 5 | 94 | 7 | Comfort, maintenance, guidelines, empathy |
| 6 | 31 | 2 | His own tools are open to rewrites |

- **References:** none; only links (to Wikipedia on dependency hell, Claude Code, Codex, and the appendix repositories).
- **AI use, funding, conflicts:** not stated. Li maintains tools that are being rewritten, so he writes as an interested party, and says so.

## 9. Limits

**Stated**
- "current reflections, which may change in the future" (p. 1).
- "I haven't rewritten any tools. Without direct experience, I am not in a position to make suggestions" (p. 1).

**Seen (our reading)**
- One person's view, without evidence. The speed claims are rough estimates.
- Nothing on whether rewrites give the original's results. A reader could come away thinking that only feelings, law and maintenance are at stake.
- The appendix is a snapshot "as of 2026-04-17", with no stated rule for inclusion.
- The comments, which may hold the debate he refers to, were not read.

## 10. What it means for us

### Q3. What it asks of the authors of rewrites

- **Be aware** that not all maintainers are comfortable with AI rewrites of their tools (p. 1).
- **Address long-term maintenance "adequately"** (p. 1).
- **Work with the community** on "guidelines and common practices on tool rewriting", "in a friendly manner" (p. 1).
- **Put empathy first:** "Empathy matters more than technical benefit or legal correctness" (p. 1).
- **What it does not ask:** permission, notice to the original authors, citation, validation, or any specific practice.

### Q3. What it says about the original authors, credit, citations and maintenance

- **Original authors:**
  - They cannot stop a rewrite if the licence allows it.
  - Their only defence is to rewrite their own tool first, which he dislikes.
  - Some are uncomfortable with AI rewrites; "there are humans behind the code" (p. 1).
  - For his own tools he welcomes rewrites "whether I am involved or not" (p. 1).
- **Credit and citations:** nothing explicit. Our reading: "humans behind the code" and empathy point towards recognition, but the post sets no rule for citing the original.
- **Maintenance:** named as "the elephant in the room that needs to be addressed adequately" (p. 1). He gives no answer.

### Q3. Objections that hit our organisation, with the honest answer from our documents

1. **"The authors of the originals may not be comfortable with AI ports of their tools. Did you ask them?"**
   - No. Our documents show no request for permission and no notice to any original's authors.
   - The organisation's plan for wider promotion (issue 59) has an unticked item: "The authors of each original, before anything public: a short note with what was found and a link".
   - The preprint epic (issue 107) says the most severe errors are reported to the authors (issue 53) and "No further contact is planned as part of this work". The two issues disagree. People should settle this before the preprint is posted.
   - The contact so far: 17 issues and one comment filed in eight projects on 15 December 2026 (issue 53). Each was written by an AI model, approved by a maintainer, and states "The report claims no check by a person". For several groups this will be their first sight of our port.
   - Our reading: Li's point and rewrites.bio's §5.4 (see rewrites-bio.md) together make a short, human-written note to each group before posting the strongest answer we could give.
2. **"Is it legal?"**
   - Yes, as far as our documents show. Every README states the original's licence and the port's ("Upstream and licence"). The ports are GPL-3.0-or-later, or GPL-3.0-only for mr_fast because MR-PRESSO is GPL-3 only (mr_fast README).
   - The port-tool skill stops before a tool with no licence or an academic-only licence.
   - Li calls this the minimum, not the answer ("Empathy matters more than … legal correctness").
3. **"Who maintains eleven ports for the long term?"**
   - **What exists:**
     - Ten READMEs name the maintainer who directed the work, two different people in all. pwcoco_fast names none.
     - CONTRIBUTING sets release and review rules; CI runs the answer key on every pull request (AGENTS.md of ten tools).
     - New versions of an original are added beside the old ones, not in their place (CONTRIBUTING; susie_fast `--susier-version`).
   - **What is missing:**
     - No document states a period or level of maintenance.
     - When an original moves on, the port stays on its pinned version and says so. plink_fast stays on PLINK v1.90b7.2 although PLINK 1.9 has since left beta (v1.9.0–v1.9.2), and two clumping options changed in v1.9.1 (plink_fast README). Users of the newest original therefore cannot swap in the port without care.
   - **The honest answer:** the GPL lets anyone fork, and each port documents enough to be re-validated. We cannot promise more.
4. **"You compete with the authors' own work."**
   - The "fight fire with fire" case already exists in our set:
     - susieR's authors have an unreleased rewrite, 2.0.0, which susie_fast does not port; "a released version can be added beside" (susie_fast AGENTS.md);
     - popkin's first author wrote popkin-suite in C++. popkin_fast compares itself with it and has a section "Where popkin-suite is the better choice" (popkin_fast BENCHMARKS).
   - Every tool also says when the original itself is good enough (e.g. "For one call, coloc is as good", coloc_fast BENCHMARKS).
   - This is the respectful position. The paper should keep it.
5. **"Empathy: a burst of AI-written issues is a burden on volunteers."**
   - The reporting rule limits reports to silent wrong results and features that cannot run, and each is approved by a person (issue 53).
   - But SAIGE received five issues and a comment on one day. A maintainer may read that as the "firehose" rewrites.bio warns about (its p. 16).
   - Issue 53 decided not to space them out: "an error that is known and held back keeps giving wrong results to the original's users".
   - Honest answer: few reports per project, each labelled as AI-written, each approved, filed together for that reason. Whether a human note should come first is for people to decide.

### Q3. Where the Dilemma and rewrites.bio agree and differ

| Point | The AI Rewrite Dilemma | rewrites.bio | Agree? |
|---|---|---|---|
| Rewrites are coming fast | Hours to days per tool; "likely to accelerate" (p. 1) | "in days rather than years"; "A wave of rewrites is coming" (its p. 1) | Yes |
| Technical benefit | Speed, and deployment as one binary (p. 1) | Compute, emissions, researchers' time (its pp. 1–2) | Yes, with different reasons |
| Correctness | Not mentioned | Central: "Cheap code is not the same as correct code" (its p. 2); exact emulation (its §2.2) | rewrites.bio only |
| Credit and citation | Not mentioned | Required: cite the original (its §2.1) | rewrites.bio only |
| AI disclosure | Not mentioned | Required (its §2.3) | rewrites.bio only |
| Licence | The legal basis; maintainers cannot stop rewrites (p. 1) | "Check licenses before you start"; derived-work status depends on jurisdiction; "err on the side of caution" (its p. 15) | Both: Li treats it as settled, rewrites.bio as a risk to check |
| Original authors' feelings | Central: comfort, empathy, "humans behind the code" (p. 1) | Indirect: attribution keeps the incentives alive (its p. 2); maintainers are volunteers, so "Do not automate bug reports" (its p. 16) | Same concern, different weight |
| Maintenance | "the elephant in the room" (p. 1), no answer | §5 Stewardship: a responsible person, governance, re-validation (its pp. 12–13) | Same concern; rewrites.bio answers it |
| Competing rewrites | Two of minimap2; maintainers may rewrite their own tools (p. 1) | "Fragmentation": competing rewrites with different behaviour; abandoned projects (its p. 3) | Same concern |
| Guidelines | Hopes the community will write some (p. 1) | Is such a set, "a starting point, not a checklist" (its p. 17) | rewrites.bio was released on 1 April 2026, before Li's post of 17 April, so it is not an answer to it. Neither cites the other. Our reading: it is one set of the kind Li hopes for |
| Point of view | A maintainer of originals | A maker of rewrites (Seqera, RustQC) | Complementary |

### For each of the eleven tools

- The post concerns all eleven equally: each ports someone else's tool. None ports one of Li's tools, so his personal welcome does not cover us.
- The maintainers whose comfort is at stake are those named in our READMEs' "Upstream and licence":
  - susieR (Wang, Zou and colleagues);
  - GCTA (Jian Yang and colleagues);
  - coloc (Wallace and colleagues);
  - ldsc (Bulik-Sullivan and Finucane; the Python 3 version by CBIIT);
  - hyprcoloc (Foley and Staley);
  - TwoSampleMR (Hemani and colleagues) and MR-PRESSO (Verbanck);
  - popkin (Ochoa and Storey);
  - SAIGE (Wei Zhou and colleagues);
  - PLINK (Purcell and Chang);
  - PWCoCo (Robinson and colleagues);
  - GEMMA (Zhou and Stephens; maintained by Prins and others).
- How each of them sees AI ports is unknown.

### For the main claim and the issues

- **Main claim.** The Dilemma leaves correctness out entirely. Our claim, that AI-written ports "can be shown to give the original's results", fills exactly the gap a maintainer would care about most. We can say so without overstating: Li does not raise correctness, so we should not claim he does.
- **#103/#106 (writing):**
  - The introduction can cite the Dilemma for three points: maintainers' discomfort, maintenance, and the speed of AI porting. Then rewrites.bio for the correctness standard.
  - The acknowledgements, and the note to the original authors (issue 59), are where empathy shows.
- **#104 (freeze):** nothing new beyond rewrites-bio.md items 4 and the note to authors.
- **#105 (model comparison):** Li's estimate of "hours" to "days" per port can be checked against the time and cost the pilot will measure. Our documents read here record no hours per port.
- **#99/#100:** not affected.

### Sentences our paper could cite, with exact place

| Quote | Place | For which point of ours |
|---|---|---|
| "From a purely technical standpoint, I believe AI rewrites, especially in Rust, benefit the field." | p. 1, paragraph 2 | Motivation; why Rust and single binaries |
| a developer "could port a small tool in hours or one of medium complexity (e.g. minimap2) in days" | p. 1, paragraph 3 | Rewrites are now cheap; hence the need for proof |
| "Legally speaking, permission for rewriting is governed by the software license." | p. 1, paragraph 4 | Licence checks in every README |
| "not all maintainers are comfortable with AI rewrites of their tools" | p. 1, paragraph 5 | Why we credit and inform the original authors |
| "The long-term maintenance is also the elephant in the room" | p. 1, paragraph 5 | Our maintenance model and its limits |
| "Empathy matters more than technical benefit or legal correctness." | p. 1, paragraph 5 | Tone of the paper and of upstream reports |
| Appendix "some ongoing rewrites as of 2026-04-17" | pp. 1–2 | Related rewrites; one for eQTL mapping (rust-fastqtl), none of a tool in our set |

### How to cite it

Suggested form (to be confirmed by a person):

> Li H. The AI Rewrite Dilemma. Heng Li's blog. 17 April 2026. https://lh3.github.io/2026/04/17/the-ai-rewrite-dilemma (accessed [date]).

**Permanent copy.** The text names none (no DOI, no archive link).
- Our reading: the footer says the site is built with Jekyll, and the address is on github.io. The post's source is therefore probably in a public GitHub repository, and a commit there could serve as a fixed copy. Not checked.
- A web-archive snapshot is the other option. Also not checked.

## 11. Open questions and what to read next

- **The comments under the post** (Disqus): they may contain the "debates" and maintainers' views, which would be useful for the introduction. A web visit is needed.
- **The next post, "minibwa-is-the-new-bwa"** (4 July 2026): its title suggests that Li made a new version of one of his own tools. If so, it is a case of the maintainer's defence he describes. Not read; the title alone proves nothing.
- **Whether Li has written on rewrites since** (any update of the post, or a talk).
- **Whether rewrites.bio was written in answer to this post:** answered, no. It was released on 1 April 2026 (see rewrites-bio.md).
- **For people:** whether a note to the original authors goes out before the preprint (issue 59 against issue 107).

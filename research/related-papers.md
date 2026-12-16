# Related papers: what is published, and what ours can add

*Written by Claude Fable 5.2 on 16 December 2026 for
[issue 102](https://github.com/fast-genetics/skills/issues/102), from the detailed notes in
[`papers/`](papers/). Not checked by a person.*

Start here, then open the detailed note of a paper. Each detailed note gives page numbers, checks
of the numbers, every figure and table, and what the paper means for each of our eleven tools.
The detailed notes were written by Claude Opus 5.5 readers, one document group each; the
orchestrating agent checked that the pages were opened and tested main claims against the sources.

## What it comes down to

1. **We cannot claim to be first** at porting a tool with AI and showing that it matches.
   vep-rs did it for one large tool. Rust ports of susieR, coloc and LDSC by others exist, and
   some report identical or nearly identical results.
2. **What we did not find elsewhere:** identical output shown for a whole set of tools, and hidden
   tests by a second model. Sets exist: popmix covers eight originals with one method, within
   tolerances. Identical output, a separate mode with corrections, and a list of the original's
   errors exist for single tools; [treewas-rs](papers/newer-ports.md) has all three.
   See [competing-tools](competing-tools.md).
3. **The hidden tests are the weak spot of that claim today.** Four of the eleven tools have them.
   The claim holds only once the other seven do ([issue 104](https://github.com/fast-genetics/skills/issues/104)).
4. **Say how much was compared, next to every "identical".** fastVEP's first claim of full
   agreement was true for 173 variants and did not hold on real data.
5. **Reviewers will measure us against [rewrites.bio](papers/rewrites-bio.md)** and the
   [OpenAI field report](papers/field-report-openai.md): credit, openness about AI, real data,
   contact with the original authors, long-term care.

## The papers at a glance

| Work | Main claim | How equality with the original was checked | Length, figures, tables | What it leaves open for us |
|---|---|---|---|---|
| [Henriksson 2026](papers/henriksson-2026-rust-translation.md) (preprint) | AI agents, guided by tools that compare code structure, can translate about 35 bioinformatics packages to Rust | Asks for identical output but reports no result on equality for any package; expects that errors remain | 15 pages of text and a 15-page supplement and reference part; 3 figures, 1 table | Proof of equal results, tool by tool; fixed rules for benchmarks |
| [vep-rs](papers/vep-rs.md) (preprint), [its repository](papers/vep-rs-docs.md) | A Rust port of Ensembl VEP agrees with it at population scale | 260.6 million records, five fields per row; all but 3,169 agree; differences sorted into documented classes | 8 pages and a 20-page supplement; 1 figure | Only one tool, no hidden tests, not every field, no independent review |
| [fastVEP](papers/fastvep.md) (preprint), [its repository](papers/fastvep-docs.md) | A Rust version of VEP is 22 to 24 times faster and matches on all compared fields | 173 variants in the paper; later versions of the repository test far more and list 41 defects fixed | 23 pages; 5 figures, 10 tables | Shows why the size and the blind spots of a comparison must be stated |
| [Field report](papers/field-report-openai.md) (OpenAI and others) | Coding agents are useful for scientific software; checking and long-term care are the open problems | Different for each of eight cases: statistical agreement, 99.8% on five fields, or identical bytes for one program changed in place | 55 pages; 12 figures, 9 tables | One common method over a set of tools |
| [Other recent ports](papers/newer-ports.md) | Ports of susieR, coloc, LDSC, KING, treeWAS and FastQTL | From no comparison to identical bits | Repositories | Identical output across a set; hidden tests |
| [Competing tools and collections](competing-tools.md) | empiROAR, popmix and JanusX are whole collections; prusie and fastMR compete with single tools of ours | From "highly concordant" to stated tolerances | Two papers, the rest repositories | Identical output; the steps after a GWAS |
| [ToolUniverse](papers/tooluniverse.md) (Nature Methods), [its code](papers/tooluniverse-code.md) | One platform gives AI agents 2,777 scientific tools | States that registration does not establish "algorithmic equivalence" | 3 pages, 803 words, 1 figure; supplement of about 13,500 words | Ports with proven results that such a platform could offer |
| [rewrites.bio](papers/rewrites-bio.md) (website) | Principles for rewriting tools with AI | Asks for identical output, shown on real data | 17 printed pages | Ports that follow such rules and show it |
| [The AI Rewrite Dilemma](papers/ai-rewrite-dilemma.md) (blog) | AI rewrites help the field, but maintainers may be uncomfortable and upkeep is unsolved | Not mentioned | About 400 words | Correctness |
| [PhenoScanner V2](papers/phenoscanner-v2.md) (Bioinformatics) | A larger database of genetic associations | Not applicable | 3 pages, 1,083 words, no figure or table | Our model for length only |
| [Externalization in LLM agents](papers/externalization-llm-agents.md) (preprint, review) | Agents improve by moving memory, skills and protocols out of the model | Not asked | 54 pages | Whether the tools that agents call are right |
| [In silico team science](papers/in-silico-team-science.md) (Nature Biotechnology, perspective) | Teams of AI agents will take part in biomedical research | Not asked | 15 pages, 3 figures, 1 table | The same; it names PLINK as software that agents must be able to use |
| [Bascet and Zorn](papers/henriksson-bascet-zorn.md) (preprint) | Software for single-cell metagenomics; the example in Henriksson 2026 | Not shown for the translated parts | 46 pages | Not needed for our paper |

## The argument these papers suggest

For the introduction, to be decided in [issue 103](https://github.com/fast-genetics/skills/issues/103):

1. AI agents increasingly run specialised software such as PLINK (Nature Biotechnology).
2. The platforms that give them tools say openly that they do not establish that a re-coded
   method equals the original (ToolUniverse). We found real differences when we read the code of
   three of its methods next to coloc and TwoSampleMR
   ([details](papers/tooluniverse-code.md)).
3. AI now makes rewriting cheap (Henriksson, Heng Li, the field report), but "Cheap code is not
   the same as correct code" (rewrites.bio).
4. Some ports show agreement, each for one tool and in its own way (vep-rs, flashlocus, treewas-rs).
5. We apply one method to eleven tools, and show for each how far the results are identical.

A maintainer decided on 16 December 2026 to present fast-genetics as the most comprehensive collection
of ports of individual, widely used tools, unlike toolkits for a whole workflow. How well the sources
support that is in [competing-tools](competing-tools.md).

Wording that the sources support: "a whole set of statistical-genetics tools", "one method",
"identical in exact mode for every case compared". Wording they do not support: "first",
"unlike previous ports", "proves".

## What it means for each tool

| Tool | Main points from the reading |
|---|---|
| susie_fast | prusie is the strongest competitor (14,157 genes, susieR 0.16.6). flashlocus ports the same susieR version as ours and pySusie a newer one. Needs a hidden-test review. ToolUniverse has no SuSiE |
| cojo_fast | No other port found. Needs a hidden-test review |
| coloc_fast | flashlocus ports the same coloc version. ToolUniverse's own version uses other defaults, so its results can differ from coloc's. Needs a hidden-test review |
| ldsc_fast | ldsc-rs and ldsR2 are other Rust ports. Needs a hidden-test review |
| hyprcoloc_fast | No other port found. Needs a hidden-test review |
| mr_fast | fastMR (C++) is a competitor. ToolUniverse's MR-Egger p-value uses another distribution than TwoSampleMR. The default mode holds four choices of method, which the text must name. Needs a hidden-test review |
| popkin_fast | No other port of popkin found; open-king is a neighbour for relatedness. Needs a hidden-test review |
| saige_fast | empiROAR computes the same kind of matrix with other values. The most reviewed tool; a review with a model of another maker found errors that earlier reviews had missed |
| plink_fast | empiROAR and PLINK 2 itself are competitors. PLINK is the one original that the general papers name. Its failed first review is worth showing |
| pwcoco_fast | Its default mode is another method than the original's, which the text must say. The README names no responsible person |
| gemma_fast | JanusX reports up to 19x over GEMMA. No release yet. Its failed first review is worth showing |

## What should change before the freeze

The reasons are in the notes named. People decide; nothing here has been done.

- Hidden-test reviews for the seven tools without one, if possible with a model of another maker ([rewrites-bio](papers/rewrites-bio.md), section 10).
- The number of results compared, and a check that missing or extra results count as differences, in all eleven tools ([fastvep](papers/fastvep.md), sections 5 and 10).
- For every correction: why the original is wrong, how often it matters on stated data, and a test that fails when the text no longer fits the tool ([vep-rs-docs](papers/vep-rs-docs.md), section 10).
- For every correction, where possible, a patch of the original that gives the corrected result, so that the correction is checked against something other than the port ([newer-ports](papers/newer-ports.md), treewas-rs; [field-report-openai](papers/field-report-openai.md), section 10).
- For each original: is its output the same when it is run twice, with other numbers of threads or other batches? Where it is not, say what "identical" refers to ([fastvep-docs](papers/fastvep-docs.md), section 5; [rewrites-bio](papers/rewrites-bio.md), section 10).
- A record for every benchmark run: checksum of the program, version, options, inputs ([fastvep-docs](papers/fastvep-docs.md), sections 6 and 10).
- The statement on the use of AI in each README: which models did what, and what people did ([rewrites-bio](papers/rewrites-bio.md), item R10).
- Platform badges that claim no more than was run ([rewrites-bio](papers/rewrites-bio.md), item R12).

## For writing the paper

- **Length:** a proposed budget of 1,100 words in eight paragraphs is in [phenoscanner-v2](papers/phenoscanner-v2.md), section 10. With two figures it comes to about four pages, not three.
- **Figure 1:** what makes the ToolUniverse overview work is described in [tooluniverse](papers/tooluniverse.md), section 7.
- **Numbers:** read every number from a file in `results/`. After the humanizer, check the text with a script that finds each sentence and recomputes its numbers. fastVEP has such a script, described closely enough to rebuild in [fastvep-docs](papers/fastvep-docs.md), section 8.2.
- **Use of AI:** name the models, what each did, and what people checked.

## Open questions for people

1. **Answered on 16 December 2026:** the claim rests on being the most comprehensive set, not on being first. The exact sentence is open (issue 103).
2. **Answered on 16 December 2026:** yes, the closest competitors go into the benchmarks. The list is in [competing-tools](competing-tools.md).
3. **Not decided, leaning to no:** do the authors of the originals get a note before the preprint is posted? Issue 59 plans one; issue 107 says no further contact is planned.
4. Our reports of errors were written by an AI model and state that no person checked them. rewrites.bio asks for checks by hand. Does the practice change, or does the paper state it?
5. Do simulated genotypes serve only for time and memory, with identity shown on real data? rewrites.bio would not accept synthetic data as proof. (issue 100)

## How it was read

- All papers in the list of issue 102, and four more that a maintainer added, were read on every page, as text and as image. The field report was found by our own search.
- Of the three code repositories, the documents were read and the code only in part. Each note lists what was not read.
- The search for newer work covers GitHub and the web on 16 December 2026. It has to be repeated just before posting.

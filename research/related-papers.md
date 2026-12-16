# Related papers

*Started by Claude Fable 5.2 on 16 December 2026. Not checked by a person. Not finished: this is
the output of [issue 102](https://github.com/fast-genetics/skills/issues/102), which lists what
to read and what to write down.*

## Overview

| Paper | Why it matters to us | State |
|---|---|---|
| [Henriksson 2026](https://arxiv.org/abs/2608.13029) | AI translation of bioinformatics software to Rust; the closest to ours | read in parts, below |
| [ToolUniverse, Nature Methods 2026](https://www.nature.com/articles/s41592-026-03412-3) ([long preprint](https://arxiv.org/abs/2509.23426)) | our model for style: a short paper with one strong figure | to read; the journal page could not be opened by the agent |
| [PhenoScanner V2, Bioinformatics 2019](https://academic.oup.com/bioinformatics/article/35/22/4851/5522366) | our model for length | structure below |
| [rewrites.bio](https://rewrites.bio/) | guidelines for rewriting bioinformatics tools | to read |
| [fastVEP](https://www.biorxiv.org/content/10.64898/2026.04.14.718452v1) | one rewritten tool as a preprint | to read |
| [The AI Rewrite Dilemma](https://lh3.github.io/2026/04/17/the-ai-rewrite-dilemma) | how maintainers see rewrites | summary below |
| newer work in statistical genetics | has someone done the same? | to search |

## Henriksson 2026

*The abstract and the parts on validation, benchmarks, results and discussion were read, not the
whole paper.*

- **Claim:** AI agents, helped by tools that compare the structure of the code, can translate old
  bioinformatics software to Rust.
- **Scale:** about 40 attempts, of which 35 packages were brought to a usable state.
- **Equality with the original:** the aim is identical output, checked by comparing with the
  original on real data. The author writes that systematic checks of the code did not find all
  errors and that translation errors are still expected.
- **Benchmarks:** chosen by the AI agents and different for each package. The author asks that
  they are read as a general picture only.
- **AI models:** Claude and Codex were both used, with remarks on their strengths, but not
  compared in a controlled way. The cost is given as subscriptions over some weeks.
- **Main figures and tables:** three figures (the supporting tools; speed and memory of the
  translations; how the parts are packaged) and one table (the translated software).
- **What it leaves open:** a systematic proof, tool by tool, that the results are the original's,
  and benchmarks on the same data with fixed rules.

## PhenoScanner V2

- An Applications Note on pages 4851 to 4853, so three pages. Very roughly 1,100 words of main
  text (an estimate) and 13 references.
- Sections: Introduction, Materials and methods, Results, Conclusion.
- Its figures and tables were not visible to the agent.

## The AI Rewrite Dilemma (blog of Heng Li, April 2026)

- AI makes rewriting tools much faster and open licences allow it, but not every maintainer is
  comfortable with it, and who maintains the new version is an open question.
- The list of rewrites at the end names none of the tools we ported.

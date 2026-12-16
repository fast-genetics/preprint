# fast-genetics/preprint (notes for AI agents)

This repository holds the content of the fast-genetics preprint. What is planned, decided and
still to do is in the issues of `fast-genetics/skills`: read the epic,
[issue 107](https://github.com/fast-genetics/skills/issues/107), before starting work. Do not
file issues here.

## Where things go

| What | Where |
|---|---|
| Decisions and tasks | the issues in `fast-genetics/skills` |
| Text of the paper and references | `paper/` |
| What was found out by reading or testing | a note in `research/`, with a line in `research/README.md` |
| Figures and the scripts that draw them | `figures/` |
| Result tables the paper reads | `results/` |

When a task is finished, its output goes here and the issue gets a link to it.

## Rules

* **The content is planned by people.** Do not add a claim, a section or a figure that the
  outline in [issue 103](https://github.com/fast-genetics/skills/issues/103) does not have.
  Propose it there.
* **Never type a result into the text.** Numbers come from the tables in `results/`.
* **Never edit a result table by hand.** Run the script that makes it. See `results/README.md`.
* **Say what is checked.** Every research note says who wrote it, when, and whether a person
  has checked it. Do not use an unchecked note as the only source of a claim in the paper: open
  the source itself.
* **References must be real.** Open every paper before citing it.
* **One sentence per line** in the `.qmd` files, so that changes are easy to review.
* **After the humanizer** has been run over a text, compare it with the version before: no
  number, citation or claim may have changed.
* **Plain words.** Explain a technical term when it first appears, or leave it out.
* **Charts** follow the organisation's style: step 8 of the
  [`port-tool` skill](https://github.com/fast-genetics/skills/blob/main/plugins/fast-genetics/skills/port-tool/SKILL.md).

## What must not be added

* **PDFs or copied text of other papers.** Link to them and summarise.
* **Large files,** such as genotypes or raw benchmark output. Write down where they are, how
  they were made, and their checksums.
* **Hidden tests of the model comparison**
  ([issue 105](https://github.com/fast-genetics/skills/issues/105)). They stay private until the
  results are published.
* **Anything restricted or private.** This repository is public with its whole history. The
  rules in
  [`AGENTS.md` of fast-genetics/skills](https://github.com/fast-genetics/skills/blob/main/AGENTS.md)
  ("What must never be written here") apply to every file, commit and pull request.

## Changes

The rules for pull requests are in
[CONTRIBUTING.md](https://github.com/fast-genetics/skills/blob/main/CONTRIBUTING.md). Before a
pull request, run `quarto render paper` and check that it finishes without warnings.

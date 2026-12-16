# The fast-genetics preprint

**Work in progress.** Nothing here is final. Numbers and claims can still be wrong or change.

This repository holds the text, the figures, the results and the background research of a
short preprint about [fast-genetics](https://github.com/fast-genetics): faster versions of
widely used statistical-genetics tools that are checked against the original's results.

| Folder | Holds |
|---|---|
| [`paper/`](paper) | the text and the supplement, written in [Quarto](https://quarto.org) |
| [`research/`](research) | notes on related papers, methods and rules, with their sources |
| [`figures/`](figures) | the scripts and the finished figures |
| [`results/`](results) | small tables of results that the paper is built from |

**Plan and tasks** are not kept here. They are in the issues of `fast-genetics/skills`, starting
from the epic, [issue 107](https://github.com/fast-genetics/skills/issues/107).

## Build the paper

Install [Quarto](https://quarto.org/docs/get-started/) (tested with 1.11.9), then:

```bash
quarto render paper
```

This writes a PDF and a Word file of the paper and of the supplement to `paper/_build/`.
LaTeX is not needed. If the build stops with "database is locked", the folder is on a network
drive that Quarto cannot use: build from a copy on a local disk.

## Licence

Not chosen yet. It is decided before the preprint is posted
([issue 106](https://github.com/fast-genetics/skills/issues/106)).

# Other fast versions of our originals: who to compare with

*Written by Claude Fable 5.2 on 16 December 2026 for
[issue 99](https://github.com/fast-genetics/skills/issues/99) and
[issue 103](https://github.com/fast-genetics/skills/issues/103). Not checked by a person.
All numbers are the authors' own; we ran none of these tools.*

A maintainer decided on 16 December 2026 that the closest competitors go into our benchmarks, and
that the paper presents fast-genetics as the most comprehensive set. This note says who the
competitors are and what that second claim can rest on.

## In short

1. **Seven of our eleven tools have at least one competitor.** None was found for GCTA-COJO,
   hyprcoloc, popkin and PWCoCo.
2. **The strongest single competitor is prusie** (SuSiE): 200 GWAS regions and 14,157 genes against
   susieR 0.16.6, on one thread, with public scripts.
3. **Three projects are collections, but of another kind:** empiROAR, popmix and JanusX are
   toolkits that a user moves a whole analysis to. fast-genetics keeps the single tools that
   people already use, and makes each one faster.
4. **No collection found covers our field:** the steps after a GWAS (fine-mapping, conditional
   analysis, colocalisation, Mendelian randomisation, genetic correlation).

## For each of our tools

"Include" is a proposal for the benchmarks.

| Our tool | Competitor | Language | What it reports | Proposal |
|---|---|---|---|---|
| susie_fast | [prusie](https://github.com/LucaJiang/prusie) 0.3.1 | Rust, Python | 42.9x (GWAS) and 26.6x (genes) less time than susieR 0.16.6. Largest difference of an inclusion probability: 4.05e-8 and 2.4e-4. Same credible sets in every case | **Include first** |
| | [flashlocus](https://github.com/huulocmedvnu/flashlocus) | Rust, Python | See [newer-ports](papers/newer-ports.md) | Include |
| | [pySusie](https://github.com/michael-denyer/pySusie) | Rust, Python | Aims for identical bits; see [newer-ports](papers/newer-ports.md) | Include |
| coloc_fast | flashlocus | Rust, Python | `coloc.bf_bf` only; largest PP.H4 difference 5e-12 | Include |
| ldsc_fast | [ldsc-rs](https://github.com/sharifhsn/ldsc) | Rust | Identical in one mode on chromosome 22; see [newer-ports](papers/newer-ports.md) | Include |
| | [ldsR2](https://github.com/Ararder/ldsR2) | Rust, R | "Machine precision" | Include |
| | [gsem](https://github.com/PoHsuanLai/gsem) 0.2.0 | Rust, R, Python | A port of GenomicSEM with its own LDSC step, 6x faster than the one in GenomicSEM; checked within a tolerance | Optional: its original is another tool |
| mr_fast | [fastMR](https://github.com/gushamilton/fastMR) 0.1.4 | **C++**, R | 20 to 227x faster than TwoSampleMR 0.7.9; estimates agree within 1e-10; results that rest on random draws differ (p-values by up to 0.27), because it draws its own random numbers | **Include** |
| | [biox](https://github.com/biox-dev/biox-rs), [duckdb-ml](https://github.com/alitrack/duckdb-ml), empiROAR `mr` | Rust | duckdb-ml says it is validated against TwoSampleMR and marks its MR-PRESSO as only similar; no comparison seen for biox; empiROAR calls its own experimental | Leave out |
| saige_fast | [empiROAR](https://github.com/empirico-oss/empiROAR) `grm` | Rust, Python | Writes SAIGE's format, but says that the values "need not match" SAIGE's | Supplement, with a check of how far the values differ |
| plink_fast | empiROAR `ld`, `ld-prune`, `ld-clump` | Rust, Python | LD pruning 51x and windowed LD 4.6x faster than PLINK 2 | Supplement |
| | PLINK 2 itself | C++ | Its own `--clump` and LD commands | Include: the obvious question of a reviewer |
| gemma_fast | [JanusX](https://github.com/FJingxian/JanusX) `lmm` | Rust, Python | Up to 19x faster than GEMMA (abstract of its paper); "high concordance" | Supplement |
| cojo_fast, hyprcoloc_fast, pwcoco_fast | None found | | | |
| popkin_fast | No port by others. The authors' own C++ popkin-suite exists | C++ | Already compared in our README | Keep |

**Different versions of the originals.** prusie is compared with susieR 0.16.6 and fastMR with
TwoSampleMR 0.7.9; ours are compared with susieR 0.12.35 and 0.14.2 and with TwoSampleMR 0.7.14. The
speed-up factors of two projects therefore cannot be set side by side. Only a run on the same machine, the
same data and one thread can. A reviewer will also ask whether susie_fast gives the results of the
current susieR; this is a question for the freeze
([issue 104](https://github.com/fast-genetics/skills/issues/104)).

**Expect to lose some comparisons on speed.** Several competitors do not need identical bits and are
free to reorder the arithmetic. prusie's factors are larger than the 24x that our README gives.
The paper should show such results and say what identity costs.

## Collections

| | fast-genetics | [empiROAR](https://github.com/empirico-oss/empiROAR) 0.3.0 | [popmix](https://github.com/trianglegrrl/popmix) 1.1.1 | [JanusX](https://github.com/FJingxian/JanusX) 2.0.1 |
|---|---|---|---|---|
| Field | Steps after a GWAS, relatedness, mixed models | Running GWAS in biobanks | Population genetics, ancient DNA | GWAS and breeding |
| Originals it stands in for | 12 (PLINK counted once) | PLINK, KING, REGENIE, METAL in its own table | 8, in its own list | GEMMA and rMVP are named in its abstract |
| Form | One program per original, used in its place. Command-line tools keep their commands; several R packages can be replaced from within R | One toolkit with its own file format | One library and program with its own commands | One toolkit with its own commands |
| Agreement with the originals | Identical bits or bytes in exact mode | "highly concordant" with REGENIE; SAIGE values need not match | Stated tolerances, 1e-4 to 1e-12, per analysis | "high concordance" |
| Errors of the originals | Listed; corrected by default, repeated in exact mode | Not seen | Listed (18); corrected by default, repeated with `--compat` | Not seen |
| Tests by a second model that the author did not see | 4 of 11 tools | Not seen | Not seen | Not seen |
| Publication | None yet | [bioRxiv, December 2026](https://www.biorxiv.org/content/10.64898/2026.12.11.773385v1) | Zenodo record | [The Plant Journal 2026](https://doi.org/10.1111/tpj.71105) |
| Use of AI | Written by Claude, stated | The repository has instructions for coding agents; no statement seen | Written with Claude, stated in `PROVENANCE.md` | Nothing seen |

**popmix is the closest to our method.** It first reproduces the original, then corrects it, keeps a
numbered list of the errors, and can switch each correction off. It does this for eight originals.
So "one method across a whole set of tools" is **not** ours alone, as earlier notes here said.

## What "most comprehensive" means here

**Decided by a maintainer on 16 December 2026:** the collections above fill another niche. They are
fast workflows from start to end. fast-genetics takes individual tools that are already very widely
used and ports only these. "Comprehensive" means how many such tools are covered, not how many steps of an
analysis.

How well the sources support this:
- **empiROAR and JanusX:** clearly another niche. empiROAR needs the genotypes in its own format, and
  its relationship matrix need not match SAIGE's.
- **popmix:** partly. It also is one program with its own commands, but it checks itself against eight
  originals and can repeat their errors. It covers population genetics, where only popkin_fast and
  plink_fast come close. The paper should name it.
- **Ports of single tools** (prusie, fastMR, ldsc-rs and others) are in our niche, each with one or two
  originals. They are the real comparison.

What a reviewer can still ask:
- **"Why these tools?"** The citation counts below answer it. "Widely used" is supported for the
  set. PWCoCo is the one to word with care: its own preprint has 45 citations.
- **"Why not REGENIE, BOLT-LMM, METAL or MAGMA?"** They are widely used single tools that we do not have.
  "The most comprehensive collection we know of" is safe; "comprehensive" alone is not.
- **"Thoroughly evaluated"** needs the hidden tests for the seven tools that lack them
  ([issue 104](https://github.com/fast-genetics/skills/issues/104)).

**Citations of the originals** (OpenAlex, 16 December 2026; found by title; Google Scholar usually counts
more; look them up again before posting):

| Original | Paper | Citations |
|---|---|---|
| PLINK 1.9 and 2 | Chang 2015 | 13,365 |
| MR-PRESSO | Verbanck 2018 | 8,642 |
| TwoSampleMR | Hemani 2018 | 8,261 |
| GCTA | Yang 2011 | 8,120 |
| LDSC | Bulik-Sullivan 2015 | 5,706 |
| coloc | Giambartolomei 2014 | 4,443 |
| GEMMA | Zhou 2012 | 3,767 |
| GCTA-COJO | Yang 2012 | 1,788 |
| SAIGE | Zhou 2018 | 1,452 |
| susieR | Wang 2020; Zou 2022 for summary statistics | 1,283; 494 |
| HyPrColoc | Foley 2021 | 605 |
| popkin | Ochoa 2021 | 100 |
| PWCoCo | Robinson 2022, preprint; Zheng 2020, which our README cites with it | 45; 836, most of them probably not for the tool |

A proposal for the wording, for people to decide in issue 103:

> Other projects offer fast workflows that replace a whole analysis. fast-genetics instead takes
> individual, established tools and makes each one faster, with an exact mode that reproduces the
> original's results. To our knowledge it is the most comprehensive collection of this kind.

**For the benchmarks** this means: the ports of single tools belong next to ours in the main
comparison. empiROAR and JanusX can go into the supplement.

## Ports outside our originals

They show how crowded the field is. None is needed in the benchmarks.

| Port | Original | What it reports |
|---|---|---|
| [SwiftLD](https://github.com/joe-b-christensen/swiftld) (C) | VCFtools LD | Identical bytes in 167,749 tests, 826x faster; built with Claude Opus 5.5. A [bioRxiv preprint](https://doi.org/10.64898/2026.11.04.760946) of November 2026, and the closest in kind to ours for one tool |
| [vcftools-rs](https://github.com/realwalju/vcftools-rs) | VCFtools statistics | Identical bytes, 6 to 10x on one core; written with Claude, stated |
| [rustvtests](https://github.com/zhanxw/rustvtests) | rvtests | Same account as the original. Agreement to five decimal places |
| [gsem](https://github.com/PoHsuanLai/gsem), [genomicsem](https://github.com/sharifhsn/genomicsem) | GenomicSEM | Within a tolerance; the second says it is not thoroughly tested |
| [admixtools-rs](https://github.com/PrecaireBorealis/AdmixTools-3) | ADMIXTOOLS qpWave, qpAdm | Identical on its stored example, 13 to 18x |
| [rustyseer](https://github.com/necoli1822/rustyseer) | pyseer | Differs on purpose in places |
| [psmc-rs](https://github.com/larryivan/psmc-rs) | PSMC | Same curves; [preprint](https://doi.org/10.32942/x2p97k) of November 2026 |
| [xpclrs](https://github.com/RenzoTale88/xpclrs) | XP-CLR | "near identical"; [preprint](https://doi.org/10.64898/2026.02.27.708459) of February 2026 |
| [schnelLFMM](https://github.com/kdm9/schnelLFMM) | LFMM2 | A new approach, not a faithful port |
| [g](https://github.com/kirilledition/g) | REGENIE step 2 | Not released yet; some comparisons not complete |
| [open-king](https://github.com/Broccolito/open-king), [treewas-rs](https://github.com/MrTomRod/treewas-rs), [rust-fastqtl](https://github.com/huangnengCSU/rust-fastqtl) | KING, treeWAS, FastQTL | See [newer-ports](papers/newer-ports.md) |

Seen and set aside, because they are small, new methods or not yet working: `leohscl/ldsc-rust`,
`wjwei-handsome/ldscrs`, `rlucas585/plink_rust`, `causalpathlab/sparse-bayes`,
`Changsheng0727/rustgwas`, `jakobrichert/openblup`, `SauersML/gnomon`, `WWz33/reed`,
`Kuteliyafuka/GSSA`, `bpwhite/crvscience-labs`, `AliiReezaa/mr-studio` (source not public).

## How the search was done

- **GitHub repositories:** about 65 search words (the originals' names, methods, related tools) limited
  to Rust; about 45 again without that limit, with the word "rust"; and six topics.
- **GitHub code:** about 30 function and tool names inside Rust files. This found empiROAR.
- **crates.io:** 19 search words.
- **Literature:** Europe PMC, for Rust software and for "byte-identical" or "drop-in replacement" in genetics.
- **Read:** the READMEs of about 35 candidates in full or by search words; prusie's accuracy and
  performance pages in large part; the web summary of empiROAR's preprint in large part; only the
  abstracts of the JanusX paper and the SwiftLD preprint.

**Limits.**
- GitHub's search shows at most 50 hits per query here, and misses repositories with a poor description.
- Only Rust was searched for systematically. fastMR (C++) and SwiftLD (C) were found by chance, so
  there may be more in C++, Julia, Python with JAX, or for GPUs.
- The preprint of empiROAR, the JanusX paper and the SwiftLD preprint have to be read before they are cited.
- The search has to be repeated just before posting. At least nine of the projects named here were
  first published in October, November or December 2026.

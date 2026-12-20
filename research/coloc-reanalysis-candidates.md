# Which published study to rerun with pwcoco_fast: the literature review

*Written by Claude Fable 5.2 on 18 December 2026 for
[issue 58](https://github.com/fast-genetics/skills/issues/58) (example B of the preprint). Screening
and detailed reading were done by Claude Opus 5.5 readers with fixed forms; the orchestrating agent
checked the main numbers against the papers and their supplementary files, and says below which
ones. Not checked by a person.*

**The question.** Many published studies test whether a disease association and a molecular
association (gene expression, splicing, protein or metabolite levels) share one causal variant,
with the R package `coloc`. In its usual form `coloc` assumes one causal variant per trait in the
region. PWCoCo removes that assumption by first separating the signals in a region (conditional
analysis) and then running `coloc` on each pair of separated signals; it is much slower. Our
`pwcoco_fast` gives the same results as PWCoCo at a fraction of the computing time. Example B is to
take one published study that used the usual `coloc` at scale, rerun it with `pwcoco_fast` and an
LD reference from INTERVAL, and report which published colocalisations are gained and lost. This
note says which study to take.

## What it comes down to

**Decision (Nick Hirschmueller, 20 December 2026):** study A (Reales et al. 2026) is the main
example. Only the part of it that fits a British LD reference is rerun: the European GWAS against
the European expression data sets, about 72,000 tests with about 1,000 published colocalisations.
The Japanese expression study and the non-European GWAS are left out.

1. **Three studies are worth a rerun; people have to choose between them.** All three ran the usual
   `coloc` with stated settings, on public summary statistics, in mainly European data.

   | | Study | Why | Main weakness |
   |---|---|---|---|
   | A | [Reales et al., *PLoS Genetics* 2026](papers/coloc-reanalysis/reales-2026-eqtl-gwas-coloc-evaluation.md): 25 disease GWAS against 101 expression data sets | Every test is listed with all five probabilities (checked: 221,993 rows), the code is public, and the paper has one headline number to re-measure: 34% of 832 GWAS regions colocalise. From the group that wrote `coloc`; they write themselves that allowing several causal variants "is likely to discover more colocalisations" | 45% of the tests use a Japanese expression study. The part that fits a British LD reference is about 72,000 tests and about 1,000 published colocalisations |
   | B | [Cuomo et al., *Nature* 2026 (TenK10K)](papers/coloc-reanalysis/cuomo-2026-tenk10k.md): expression in 28 immune cell types of 1,925 people against 60 traits | The largest: 60,458 published colocalisations and probably more than a million tests, so computing time is the real obstacle. 44 of the traits are UK Biobank White British GWAS. The authors found a second signal for 40% of genes and did not use it; a reviewer called the one-variant analysis "fairly outdated" | The supplement lists only the colocalising pairs. A 626 MB archive on Zenodo probably holds all tests, but nobody has opened it yet. The expression effects come from a count model, which conditional analysis does not strictly assume |
   | C | [Tambets et al., *HGG Advances* 2024](papers/coloc-reanalysis/tambets-2024-interval-pqtl-eqtl.md): INTERVAL plasma proteins against 131 expression data sets | The protein data ARE INTERVAL, so our LD reference is the same people. It has an answer key: a colocalisation is right when the expression gene is the gene that codes the protein. Gains can therefore be scored as right or wrong | Only colocalising pairs are listed (4,890), and the number of tests is not stated, so the tested pairs must be rebuilt from the code. The authors already ran the fine-mapping version of `coloc` on the same pairs; "more colocalisations" is not new here |

2. **Recommendation: A as the main example, C as the check on correctness.** A is the only study
   that combines a complete list of tests with many independent GWAS regions, and everything needed
   was verified. C answers the question A cannot: whether the added colocalisations are true.
   B becomes the better main example if its Zenodo archive holds every test, because then the
   size itself makes the case for a fast tool. That one check decides between A and B.

3. **The size of the change is known roughly, and it is modest.** Six published comparisons of
   one-variant against several-variant colocalisation exist, each on a few hundred to a few
   thousand pairs: the number of colocalisations rises by about 16% to 37%. Two of them report
   losses as well: 48 gained against 22 lost, and 474 gained against 45 lost. Our text must cite
   them. What we can add is the same measurement at 50 to 500 times their size, from public
   summary statistics alone, and what it cost to compute.

4. **A complete list of tests is rare, and it decides usability.** Of 68 strong candidates, 13 list every tested pair in a table of the supplement; the others list only the colocalising ones. With hits only, losses
   can be counted but gains cannot be placed against what the authors saw.

5. **Many papers did not make the shortlist for a reason that helps our case.** They ran `coloc`
   only on a handful of results chosen beforehand, which is small enough that speed never mattered.
   The studies where it matters are the large resources, and those are the ones above.

## What was searched and read

The starting point was every paper that cites the `coloc` method paper (Giambartolomei et al. 2014),
collected from Europe PMC and OpenAlex: **4,610 papers**.

| Step | Papers |
|---|---|
| Citing papers found | 4,610 |
| Full text obtained (PubMed Central, preprint servers, open publisher pages) | 3,301 |
| Read in full text by a screening reader, with a fixed form of 19 fields | 1,976 |
| of these: strong candidate / possible / no | 68 / 434 / 1,474 |
| Read by title and abstract only, because no full text could be obtained | 1,267 |
| of these: worth getting / maybe / no | 29 / 66 / 1,172 |
| Read in full with all supplementary files, by one reader each, with a fixed form of 14 points | 17 |

Full texts were ranked automatically before reading (how often colocalisation, molecular data and
mapping software are mentioned), and readers took them in batches of 40.

**Not read by a reader, and why:**

- 269 papers that Europe PMC or the journal labels as reviews, editorials or corrections.
- 519 full texts in which the automatic step found no colocalisation analysis (146) or no
  molecular data (373).
- About 480 full texts ranked low that mention colocalisation fewer than 15 times. About 60 of
  them are earlier preprint versions of papers that were read in their published form. The 255
  low-ranked papers with 15 or more mentions were all read as a test of the ranking: none was a
  strong candidate.
- 98 papers from before 2018, the agreed start year.
- 50 preprints could not be downloaded after three slow passes (the server limits automated
  requests); they were judged by their abstract.

**Three errors in the process were found and repaired during the work.** OpenAlex labels many
research papers as "review"; 134 full texts had been set aside for that reason and were then read
(6 strong). 167 papers had a PubMed Central copy that was not fetched because their identifier was
stored in another format; 149 were then read (4 strong). 215 papers had fallen between the
full-text and the abstract rounds and were then read by abstract.

The verdict and the reasons for every paper read are in
[coloc-reanalysis-screening.tsv](coloc-reanalysis-screening.tsv) (one row per paper).

## What a candidate had to offer

1. The usual `coloc` (one causal variant per trait), stated in the methods.
2. Between GWAS and molecular data: expression, splicing, protein, metabolite or similar.
3. At scale: about a thousand tested pairs or more.
4. Full summary statistics public on both sides, without an application.
5. Mainly European ancestry, so that LD from INTERVAL fits. `coloc` itself uses no LD, but the
   conditional step uses one LD reference for both data sets. British data fit best (UK Biobank,
   INTERVAL, Fenland, EPIC-Norfolk); Finnish and Icelandic data fit less well.
6. Results per pair in the paper, ideally for every tested pair and not only for the hits.

## The studies read in full

Each line links to the detailed note, which gives quotes, settings, counts recomputed from the
supplementary files, the state of every data link, and what could not be checked.

| Study | Data | Verdict of the reader | Results listed | Note |
|---|---|---|---|---|
| [PLoS genetics 2026](papers/coloc-reanalysis/reales-2026-eqtl-gwas-coloc-evaluation.md), [doi](https://doi.org/10.1371/journal.pgen.1012141) | 22 disease GWAS x 101 expression data sets | good | all (221,993 rows) | Main candidate A |
| [Nature 2026](papers/coloc-reanalysis/cuomo-2026-tenk10k.md), [doi](https://doi.org/10.1038/s41586-026-10721-2) | Expression in 28 immune cell types (1,925 people) x 60 traits | good | hits (60,458); all tests probably on Zenodo, not opened | Main candidate B |
| [HGG advances 2024](papers/coloc-reanalysis/tambets-2024-interval-pqtl-eqtl.md), [doi](https://doi.org/10.1016/j.xhgg.2024.100348) | INTERVAL plasma proteins x 131 expression data sets | good | hits (4,890) | Candidate C: LD from the same people, answer key |
| [Nature communications 2025](papers/coloc-reanalysis/elgarwany-2025-macromap-sqtl.md), [doi](https://doi.org/10.1038/s41467-025-61669-2) | Splicing in stimulated macrophages (British donors) x 22 immune disease GWAS | good, provisional | all tests said to be on a public file server, not reached | 1,558 GWAS regions; about 190 donors per condition; six older chip-based GWAS |
| [Nature communications 2025](papers/coloc-reanalysis/panousis-2025-macromap-eqtl.md), [doi](https://doi.org/10.1038/s41467-025-61670-9) | Expression in the same macrophages x 83 GWAS | good with caveats, provisional | hits (18,946); all tests in one Zenodo file, not opened | Loose baseline: no filter on genes, every GWAS entered as case-control, GWAS list in the supplement disagrees with the code |
| [Nature genetics 2024](papers/coloc-reanalysis/burren-2024-telomere-length.md), [doi](https://doi.org/10.1038/s41588-024-01884-7) | Telomere length (UK Biobank) x UK Biobank plasma proteins | good | all (2,905) | Both sides British; small; two regions (SH2B3, ABO) carry most results; code not public |
| [Nature genetics 2024](papers/coloc-reanalysis/western-2024-csf-pqtl.md), [doi](https://doi.org/10.1038/s41588-024-01972-8) | Spinal-fluid proteins x Alzheimer's disease | good | all (2,477) | One GWAS; over half of the 97 colocalisations are distant effects in the APOE region |
| [eLife 2021](papers/coloc-reanalysis/anisul-2021-interval-pqtl-covid.md), [doi](https://doi.org/10.7554/elife.69719) | INTERVAL plasma proteins x 7 COVID-19 outcomes | good, sparse | all (22,092) | LD from the same people on the protein side, but only 9 colocalising pairs and 115 pairs with a signal in both |
| [Cell reports 2021](papers/coloc-reanalysis/dantonio-2021-covid-eqtl.md), [doi](https://doi.org/10.1016/j.celrep.2021.110020) | COVID-19 outcomes x 69 expression data sets | good for a subset | all (518,556) | Only 24 regions and 16 overlapping GWAS; European part 193,448 tests, 224 colocalisations |
| [Nature genetics 2021](papers/coloc-reanalysis/schwartzentruber-2021-alzheimer.md), [doi](https://doi.org/10.1038/s41588-020-00776-w) | Alzheimer's disease x 109 expression data sets | good, as a reference | all (24,872), ordinary and conditioned | A published before-and-after; only 36 regions; some data moved or under controlled access |
| [American journal of human genetics 2024](papers/coloc-reanalysis/broadaway-2024-liver-eqtl.md), [doi](https://doi.org/10.1016/j.ajhg.2024.07.017) | Liver expression x 29 GWAS | good, as a reference | supplement not on disk | A published before-and-after with conditioning on both sides |
| [Nature communications 2025](papers/coloc-reanalysis/plasma-metabolome-2025-ukb-nmr.md), [doi](https://doi.org/10.1038/s41467-025-62126-w) | UK Biobank blood metabolites x 2,179 FinnGen endpoints | usable with caveats | hits (151,660) | About 33 million tests by our estimate, none listed; Finnish disease side; no code |
| [Nature metabolism 2023](papers/coloc-reanalysis/koprulu-2023-epic-norfolk-olink.md), [doi](https://doi.org/10.1038/s42255-023-00753-7) | EPIC-Norfolk plasma proteins x traits in OpenGWAS | usable with caveats | hits (1,110) | Number of tests not stated; 1,180 people |
| [PLoS genetics 2020](papers/coloc-reanalysis/vogelezang-2020-childhood-bmi.md), [doi](https://doi.org/10.1371/journal.pgen.1008718) | Childhood BMI x GTEx | usable with caveats | all (7,389), without gene names | No code; 48 of 65 colocalisations at one region |
| [Nature genetics 2023](papers/coloc-reanalysis/deklein-2023-metabrain.md), [doi](https://doi.org/10.1038/s41588-023-01300-6) | Brain expression x 31 brain-related GWAS | usable with caveats | all (1,531), one probability each | Pairs chosen by another method first; region not stated |
| [medRxiv 2021](papers/coloc-reanalysis/interval-pqtl-lung-function-preprint-2021.md), [doi](https://doi.org/10.1101/2021.01.11.21249617) | INTERVAL plasma proteins x lung function and COPD | usable with caveats, weak | supplement not on disk | Never published; every protein tested in every GWAS region; COPD data need an application |
| [Computational and structural biotechnology journal 2024](papers/coloc-reanalysis/gonzalez-2024-gwas2eqtl.md), [doi](https://doi.org/10.1016/j.csbj.2024.11.019) | 127 expression data sets x 417 GWAS | not usable | no probabilities in the supplement | Each region was cut to the few genome-wide significant variants before coloc |

### A. Reales et al. 2026 in more detail

- **What they did.** `coloc.abf` with prior p12 = 5e-6, for 25 GWAS (14 of immune-mediated diseases in the main analysis), in the cis window of each expression data
  set around each gene, for genes with a significant expression association and regions with a
  genome-wide significant GWAS association. No selection by another method beforehand.
- **What is published.** Supplementary table S4 lists 221,993 rows (201,526 distinct tests) with
  the number of variants, all five posterior probabilities, the best variant, the region and both
  identifiers. Recounted by the orchestrating agent: 4,756 rows above 0.8, 3,227 above the authors'
  threshold of 0.88, and **191,131 rows (86%) in which `coloc` says "two different variants"**
  (H3 above 0.8). That last group is where separating signals can change the answer.
- **Their own words** on the choice: "Colocalisation with coloc can be run in two modes: either
  under a single causal variant assumption or allowing for multiple causal variants by fine mapping
  with SuSiE first. The former approach is computationally faster, and avoids the need to carefully
  match reference LD matrices to each GWAS and eQTL dataset, while the latter is likely to discover
  more colocalisations."
- **Data, checked on 18 December 2026.** The expression data are in the eQTL Catalogue and eQTLGen.
  The main European GWAS are in the GWAS Catalog today: inflammatory bowel disease, Crohn's disease
  and ulcerative colitis (GCST004131 to GCST004133), adult- and childhood-onset asthma (GCST007799,
  GCST007800), lupus (GCST003156), type 2 diabetes (GCST006867), depression (GCST005839), and
  Addison's disease, type 1 diabetes, myocardial infarction, osteoarthritis and Alzheimer's family
  history under the links of their table S2. Not usable as linked: multiple sclerosis (the link is
  a spreadsheet of top results), thyroid disease (a web form) and two Japanese GWAS (dead links).
- **What a rerun needs.** Repeat their one-variant run first and compare with S4. Allele
  frequencies are missing in several GWAS files and must come from the LD reference. eQTLGen gives
  only test statistics, from which effect sizes must be derived. Leave out the Japanese expression
  study and the non-European GWAS. Compare per test, not per region: the authors assigned tests to
  regions partly by eye.

### B. Cuomo et al. 2026 in more detail

- **What they did.** `coloc.abf` 5.2.3 with default priors (stated only in their reply to a
  reviewer), in the gene body plus 100,000 base pairs on each side, for every gene with a
  significant expression association in a cell type (154,932 gene and cell-type pairs) against each
  of 60 traits wherever the window holds a genome-wide significant GWAS variant. The number of
  tests is not stated.
- **What is published.** Supplementary table 6: 60,458 colocalising rows (lowest probability 0.80).
  The Zenodo record 10.5281/zenodo.18221260 holds `coloc_100kb.zip` (626 MB) and the expression
  summary statistics for all variants (16.6 GB). The code writes one result per test without a
  filter, so the archive very probably holds every test. **Zenodo refused automated requests from
  our machine, so this was not confirmed.**
- **Fit.** 44 traits are UK Biobank White British GWAS. Several disease GWAS mix ancestries and
  would be left out.
- **Caution.** The expression effects come from a count model (SAIGE-QTL). Conditional analysis
  assumes a linear model. The authors raise the same point for fine-mapping.

### C. Tambets et al. 2024 in more detail

- **What they did.** The INTERVAL plasma protein data (3,301 people, SomaLogic), reanalysed and
  deposited in the eQTL Catalogue, against 131 expression data sets, with three methods through one
  workflow: `coloc.abf`, `coloc.susie` and CLPP. Priors p1 = p2 = 1e-4, p12 = 5e-6.
- **What is published.** Hits only: 4,890 for `coloc.abf` and 8,501 stated (8,083 listed) for
  `coloc.susie` (row counts checked). Precision and recall against the answer key: `coloc.abf`
  48.1% and 44.1%; `coloc.susie` on the first signal 45.1% and 46.3%.
- **What a rerun needs.** The tested pairs must be rebuilt from rules that are in the code but not
  in the paper. The files of the eQTL Catalogue release they used must be taken, not the current
  one.

## Published measurements of the same effect

These are the comparisons our text must cite and our number will be measured against.

| Study | Compared | Result | Checked |
|---|---|---|---|
| [gpu-coloc, *PLoS Genetics* 2026](https://doi.org/10.1371/journal.pgen.1012209) | Fine-mapped against one-variant, FinnGen and metabolite GWAS against the eQTL Catalogue | "~18%" more colocalising GWAS regions, ">50%" more distinct colocalising signals. Needs fine-mapping results that the data producers published | quote read |
| [Broadaway et al., *AJHG* 2024](papers/coloc-reanalysis/broadaway-2024-liver-eqtl.md) | `coloc` on conditioned signals (both sides) against ordinary statistics, liver expression against 29 GWAS | 1,164 ordinary colocalisations; conditioning gains 474 and loses 45 ("37% more") | quotes read |
| [Schwartzentruber et al., *Nature Genetics* 2021](papers/coloc-reanalysis/schwartzentruber-2021-alzheimer.md) | The same, GWAS side only, at the 10 Alzheimer's regions with several signals | 72 to 98 colocalisations among 3,678 pairs tested both ways: 48 gained, 22 lost | recounted from their table |
| [Gudjonsson et al., *Nature Communications* 2022](https://doi.org/10.1038/s41467-021-27850-z) | Conditional colocalisation at 549 regions with several protein signals | 178 colocalisations, 51 of them missed by the ordinary analysis | quote read |
| [bioRxiv 2024, 10.1101/2024.10.14.617627](https://doi.org/10.1101/2024.10.14.617627) | `coloc`, `coloc` with SuSiE, and PWCoCo on 589 pairs | 109, 127 and 126 colocalisations | read |
| [*BMC Medicine* 2025, 10.1186/s12916-025-04527-8](https://doi.org/10.1186/s12916-025-04527-8) | PWCoCo on 517 pairs, type 1 diabetes against immune-cell expression | 97 colocalising genes: 75 with ordinary statistics, 22 more after conditioning | read |
| [Tambets et al. 2024](papers/coloc-reanalysis/tambets-2024-interval-pqtl-eqtl.md) | `coloc.susie` against `coloc.abf`, INTERVAL proteins against expression | 8,501 against 4,890 colocalisations; precision does not improve | quotes and row counts |
| [Western et al., *Nature Genetics* 2024](papers/coloc-reanalysis/western-2024-csf-pqtl.md) | The same, spinal-fluid proteins against Alzheimer's disease | 98 against 87 colocalising proteins | reader only |

Studies that already used PWCoCo cannot serve as targets, but show where it is in use: the paper
that introduced the approach ([Zheng et al., *Nature Genetics* 2020](https://doi.org/10.1038/s41588-020-0682-6)),
the [PWCoCo software preprint](https://doi.org/10.1101/2022.08.08.503158), and the INTERVAL
expression and splicing study ([*Nature Genetics* 2025](https://doi.org/10.1038/s41588-025-02096-3)).
About fifteen further papers in the screening table used it, most on a few dozen to a few hundred
pairs.

**A rough sense of the computing cost.** In our own benchmark PWCoCo 1.1.1 needed 6.0 hours of
processor time for 600 pairs and `pwcoco_fast` 31 seconds, with a small LD reference of 633 people.
At that rate study A (72,000 pairs) would cost about 720 processor-hours with PWCoCo and about one
with `pwcoco_fast`; a million pairs would cost about 10,000 hours against 14. A reference of tens of
thousands of people changes both numbers; the real ones come from the run.

## All strong candidates

"Listed" says what the largest results table in the supplement holds, from an automatic check of
the table (number of rows and lowest probability): **all** means every tested pair, **hits** means
only pairs above a threshold.

| Paper | Molecular data | GWAS | Listed | Read in full |
|---|---|---|---|---|
| [Expanded chromatin accessibility mapping explains genetic variation …](https://doi.org/10.1016/j.ajhg.2026.01.003) (American journal of human genetics 2026) | liver chromatin accessibility QTL (caQTL), own ATAC-seq (175 of 189 livers, RASQUAL); … | 18 public liver-related GWAS (sources in supplement) incl. GLGC lipids (5 traits, … | supplement not on disk |  |
| [Shared proteomic landscape between arteriosclerosis and …](https://doi.org/10.1093/cvr/cvag095) (Cardiovascular research 2026) | plasma pQTL, UKB-PPP (Olink, 2,923 proteins) and deCODE (SomaScan, 4,719 proteins), … | public GWAS of arterial stiffness index, CAC, cIMT, carotid plaque, PAD, and 8 CVD events … | no results table recognised |  |
| [Single-cell transcriptome-wide Mendelian randomization during CD4+ T …](https://doi.org/10.1038/s42003-026-09941-z) (Communications biology 2026) | single-cell eQTL of CD4+ T-cell activation, 46 cell-state/time profiles (119 Europeans, … | Alzheimer disease (Bellenguez, GCST90027158; Wightman proxy-free for validation) and MDD … | all (12,541) |  |
| [Optimized post-GWAS analysis identifies therapeutic targets for …](https://doi.org/10.1038/s43856-026-01599-2) (Communications medicine 2026) | plasma pQTL deCODE (4,899 aptamers) and UKB-PPP (2,937 proteins), eQTLGen blood eQTL … | FinnGen R11 ET (1,171 cases) and PV (1,084 cases), 4 other blood disorders; public PLT, … | small or partial table |  |
| [Hemispheric Asymmetry in the Genetic Overlap between Schizophrenia …](https://doi.org/10.34133/cbsystems.0451) (Cyborg and bionic systems (Washington, D.C.) 2026) | brain cortex cis-eQTL, BrainMeta v2 (Qi et al. 2022; 2,865 samples, 2,443 European … | public SCZ GWAS (PGC, European) and 240 white-matter DTI GWAS (5 parameters x 48 tracts; … | hits (3,262) |  |
| [The Role of Programmed Cell Death-Related Genes in Asthma, Chronic …](https://doi.org/10.2147/copd.s561510) (International journal of chronic obstructive pulmonary disease 2026) | blood mQTL (Hatton et al., 3,701 Europeans), eQTL eQTLGen, plasma pQTL deCODE … | asthma (UK Biobank, Lee lab) and subtypes (FinnGen R11), COPD (GBMI) and smoking … | no results table recognised |  |
| [Integrative post-GWAS analysis prioritizes immune regulatory pathways …](https://doi.org/10.1016/j.jtauto.2026.100399) (Journal of translational autoimmunity 2026) | eQTL, GTEx v8 whole blood (n = 670) and spleen (n = 227), full nominal statistics from … | own SLE GWAS meta-analysis of FinnGen R12 and Bentham et al. (8,417 cases, 354,277 … | small or partial table |  |
| [Cerebrospinal Fluid Genetics Enhance Risk Stratification in Bipolar …](https://doi.org/10.1002/mco2.70629) (MedComm 2026) | CSF pQTL (Western et al. 2024, 1,786 proteins, n = 3,107) and CSF mQTL (Wang et al. 2024, … | bipolar disorder GWAS (PGC, O'Connell et al. 2025, European) | all (1,819) |  |
| [Cell-type-resolved genetic variation shapes inflammatory bowel …](https://doi.org/10.1038/s41586-026-10627-z) (Nature 2026) | single-cell eQTL and interaction eQTL, 2.2 M cells, 86 cell types/9 populations, blood + … | IBD, CD, UC GWAS (de Lange 2017; GCST004131-3) | small or partial table |  |
| [Genetic variants shape single-cell chromatin accessibility and …](https://doi.org/10.1038/s41586-026-11173-4) (Nature 2026) | scATAC-seq caQTL, 28 PBMC cell types, 1,042 donors (TenK10K), own data; eQTL from TenK10K … | 16 complex diseases, 25 blood serum markers and 19 blood counts (traits of Margoliash et … | small or partial table |  |
| [Rare and common genetic variants shape single-cell immune gene …](https://doi.org/10.1038/s41586-026-10721-2) (Nature 2026) | single-cell cis-eQTL, 28 immune cell types (~17,674 eGenes), own data (TenK10K phase 1, … | 16 public disease GWAS (AD, asthma, breast/lung/prostate cancer, lymphoma, COVID-19, CD, … | hits (60,458) | [note](papers/coloc-reanalysis/cuomo-2026-tenk10k.md) |
| [Genetic analysis of circulating metabolic traits in 619,372 …](https://doi.org/10.1038/s41586-026-10532-5) (Nature 2026) | own NMR metabolite GWAS (249 traits, EstBB + UKB, meta_EUR n=599,249) vs public eQTL/sQTL … | up to 7,228 public GWAS (Pan-UKBB, FinnGen r12, MVP, FinnGen+MVP+UKBB), CAD (Aragam … | hits (28,429) |  |
| [Analysis of whole genome sequencing and plasma metabolomics unveil …](https://doi.org/10.1038/s41467-026-74781-8) (Nature communications 2026) | plasma NMR metabolite QTL, 313 traits (Nightingale), own WGS GWAS of UK Biobank (up to … | 2,440 FinnGen R11 disease endpoints | hits (27,284) |  |
| [Partitioned polygenic scores show mechanistic heterogeneity in type 2 …](https://doi.org/10.1038/s41467-025-67449-2) (Nature communications 2026) | eQTL: GTEx v8 48 tissues and TIGER pancreatic islets (public); ABOS liver (372 Europeans, … | public T2D GWAS (Mahajan 2018) and SBP GWAS (Warren/Evangelou, UKB + ICBP) as lead GWAS … | hits (6,321) |  |
| [Design and interpretation of eQTL-GWAS colocalisation studies: …](https://doi.org/10.1371/journal.pgen.1012141) (PLoS genetics 2026) | eQTL, 101 blood and immune-cell eQTL datasets from 12 studies (mostly eQTL Catalogue … | 22 public GWAS: 14 immune-mediated disease GWAS (AITD, atopic dermatitis, asthma incl. … | all (221,993) | [note](papers/coloc-reanalysis/reales-2026-eqtl-gwas-coloc-evaluation.md) |
| [Genetic analyses prioritize a candidate peripheral …](https://doi.org/10.1186/s10194-026-02494-w) (The Journal of Headache and Pain 2026) | blood eQTL eQTLGen; blood mQTL (GoDMC / Brisbane-Lothian); plasma pQTL deCODE and … | 5 public migraine GWAS: FinnGen R12 MIGRAINE and MIGRAINE_TRIPTAN, GCST90043743, … | all (2,087) |  |
| [Dependence-aware aggregation maps shared genetic architecture across …](https://doi.org/10.64898/2026.11.24.26368884) (medRxiv 2026) | cis-eQTL, GTEx v8 via eQTL Catalogue: heart LV, atrial appendage, aorta, coronary artery, … | 16 Pan-UK Biobank cardiovascular traits (European-ancestry fields), public | supplement not on disk |  |
| [Integrating Single-Cell Transcriptome-Wide Mendelian Randomization …](https://doi.org/10.1002/advs.202507451) (Advanced science (Weinheim, Baden-Wurttemberg, Germany) 2025) | dynamic single-cell CD4+ T-cell activation eQTL (Soskic et al., 119 Europeans, 11,021 … | 6 public cancer GWAS (breast, lung, ovarian, prostate, cervical from IEU OpenGWAS; … | all (3,438) |  |
| [Multiomic analyses direct hypotheses for Creutzfeldt-Jakob disease …](https://doi.org/10.1093/brain/awaf032) (Brain : a journal of neurology 2025) | brain eQTL: 6 AMP-AD bulk regions, 4 GTEx v8 brain regions, 8 brain cell types (Bryois), … | sCJD GWAS (4,110 cases, 13,569 controls; GCST90001389) | hits (90) |  |
| [Multiomic QTL mapping reveals phenotypic complexity of GWAS loci and …](https://doi.org/10.1016/j.xgen.2025.100775) (Cell genomics 2025) | eQTL, caQTL and haQTL in iPSCs, iPSC-derived cardiac (CVPC) and pancreatic (PPC) … | 15 public GWAS (10 Pan-UKB traits, EGG birth weight and childhood obesity, MAGIC fasting … | no results table recognised |  |
| [Integrated genomic analysis and CRISPRi implicates EGFR in …](https://doi.org/10.1038/s44400-025-00049-5) (NPJ dementia 2025) | eQTL, GTEx v8 13 brain tissues (all GTEx tissues in Suppl. Data 8-11), public; MetaBrain, … | AD GWAS Bellenguez 2022 stage 1 (788,989 people), GWAS Catalog GCST90027158 | small or partial table |  |
| [Potentially causal associations between placental DNA methylation and …](https://doi.org/10.1038/s41467-025-57760-3) (Nature communications 2025) | placental cis-mQTL (214,830 CpGs), 368 INMA fetal placentas, own data | PGC GWAS of BIP, MDD and SCZ (plus 7 other neuropsychiatric GWAS for SMR) | hits (916) |  |
| [Splicing QTL mapping in stimulated macrophages associates low-usage …](https://doi.org/10.1038/s41467-025-61669-2) (Nature communications 2025) | sQTL (intron usage) and eQTL in iPSC-derived macrophages, 24 conditions (MacroMap), … | 22 immune-mediated disease GWAS from the GWAS Catalog | no results table recognised | [note](papers/coloc-reanalysis/elgarwany-2025-macromap-sqtl.md) |
| [Gene expression QTL mapping in stimulated iPSC-derived macrophages …](https://doi.org/10.1038/s41467-025-61670-9) (Nature communications 2025) | eQTL and response eQTL, iPSC-derived macrophages, 209 HipSci lines (NIHR Cambridge … | 83 public GWAS (GWAS Catalog and UK Biobank): immune, blood, cardiovascular, … | hits (18,946) | [note](papers/coloc-reanalysis/panousis-2025-macromap-eqtl.md) |
| [Genetic architecture of plasma metabolome in 254,825 individuals.](https://doi.org/10.1038/s41467-025-62126-w) (Nature communications 2025) | NMR plasma metabolites (249 measures + 64 ratios, Nightingale), own GWAS in UK Biobank … | 2,179 FinnGen R10 disease/trait endpoints, public | hits (151,660) | [note](papers/coloc-reanalysis/plasma-metabolome-2025-ukb-nmr.md) |
| [Cell state-dependent allelic effects and contextual Mendelian …](https://doi.org/10.1038/s41588-024-02050-9) (Nature genetics 2025) | single-nucleus cell-type cis-eQTL (8 cell types, 13,939 eGenes), 391 brains (full) and … | 41 public neurological, psychiatric, behavioural and brain-structure GWAS (Supplementary … | small or partial table |  |
| [Single-cell genetics identifies cell-type-specific effector genes …](https://doi.org/10.1101/2025.08.28.25334614) (medRxiv 2025) | single-cell eQTL, 28 PBMC cell types, 12,266 eGenes, TenK10K phase 1 (1,925 Europeans, … | 100 public European GWAS (69 diseases, 31 biomarker traits; Supplementary Table 2) | supplement not on disk |  |
| [Impact of rare and common genetic variation on cell type-specific …](https://doi.org/10.1101/2025.03.20.25324352) (medRxiv 2025) | single-cell eQTL (SAIGE-QTL), 28 PBMC cell types, common eGenes FDR<5%, TenK10K phase 1 … | 16 public disease GWAS (IBD, CD, UC, SLE, RA, T1D, MS, AD, PD, asthma, IgAN, COVID-19, … | supplement not on disk |  |
| [Mechanistic Heterogeneity in Type 2 Diabetes and Hypertension …](https://doi.org/10.1101/2025.03.02.25323190) (medRxiv 2025) | eQTL, GTEx v8 48 tissues and TIGER pancreatic islets (public), ABOS liver (372 Europeans, … | lead GWAS per cluster: T2D (Vujkovic 2020) and SBP (Evangelou 2018), public | supplement not on disk |  |
| [Long-read proteogenomics to connect disease-associated sQTLs to the …](https://doi.org/10.1016/j.ajhg.2024.07.003) (American journal of human genetics 2024) | sQTL (intron junctions), GTEx v8, 49 tissues, public | eBMD GWAS (Morris et al. 2019, UK Biobank, 1,103 loci; GEFOS 2018 release) | supplement not on disk |  |
| [Liver eQTL meta-analysis illuminates potential molecular mechanisms …](https://doi.org/10.1016/j.ajhg.2024.07.017) (American journal of human genetics 2024) | liver eQTL, own meta-analysis of 4 microarray datasets (1,183 European donors; 6,564 … | 29 public GWAS (GLGC lipids, MAGIC glycaemic, liver enzymes, CRP, CAD, T2D, BP, BMI/WHR, … | supplement not on disk | [note](papers/coloc-reanalysis/broadaway-2024-liver-eqtl.md) |
| [Pleiotropic expression quantitative trait loci are enriched in …](https://doi.org/10.1016/j.csbj.2024.11.019) (Computational and structural biotechnology journal 2024) | eQTL, 127 eQTL Catalogue datasets (grouped into 35 tissue/cell groups), public | 417 European OpenGWAS disease/physiological trait GWAS (n >= 10,000; >= 2,000 cases), 293 … | no results table recognised | [note](papers/coloc-reanalysis/gonzalez-2024-gwas2eqtl.md) |
| [Extensive co-regulation of neighboring genes complicates the use of …](https://doi.org/10.1016/j.xhgg.2024.100348) (HGG advances 2024) | cis-eQTL from 131 eQTL Catalogue datasets (public); cis-pQTL INTERVAL SomaScan 3,301 … | none; plasma protein levels (INTERVAL pQTL) are the second trait | hits (4,890) | [note](papers/coloc-reanalysis/tambets-2024-interval-pqtl-eqtl.md) |
| [Multi-Omics Integration Analysis Pinpoint Proteins Influencing Brain …](https://doi.org/10.3390/ijms25179223) (International journal of molecular sciences 2024) | brain pQTL, ROSMAP dPFC (376 people, 1,475 cis-heritable proteins); plasma pQTL, ARIC … | UK Biobank brain-imaging GWAS: 110 DTI parameters (33,292) and 101 ROI volumes (19,629), … | hits (758) |  |
| [Proteogenomic analysis of human cerebrospinal fluid identifies …](https://doi.org/10.1038/s41588-024-01972-8) (Nature genetics 2024) | CSF pQTL, SomaScan 7k (7,008 aptamers, 6,361 proteins), 3,506 Europeans (Knight-ADRC and … | public AD GWAS (largest available, including proxy cases) | all (2,477) | [note](papers/coloc-reanalysis/western-2024-csf-pqtl.md) |
| [Genetic architecture of telomere length in 462,666 UK Biobank …](https://doi.org/10.1038/s41588-024-01884-7) (Nature genetics 2024) | plasma pQTL, UKB-PPP Olink 2,923 assays (discovery + replication, ~34k), public | own telomere length GWAS (UK Biobank WGS, 462,666; NFE ancestry used) | all (2,905) | [note](papers/coloc-reanalysis/burren-2024-telomere-length.md) |
| [Sex-specific genetic architecture of blood pressure.](https://doi.org/10.1038/s41591-024-02858-2) (Nature medicine 2024) | GTEx v8 arterial eQTLs (aorta, tibial, coronary), combined-sex and sex-stratified, public | own sex-stratified and combined UKB GWAS of SBP, DBP, PP (174,664 per sex); 20 CVD GWAS … | small or partial table |  |
| [COLOCdb: a comprehensive resource for multi-model colocalization of …](https://doi.org/10.1093/nar/gkad939) (Nucleic acids research 2024) | 13 xQTL types (eQTL, sQTL, pQTL, mQTL, caQTL, apaQTL, metaQTL ...) from 188 public … | 3,189 public GWAS (UK Biobank fastGWA 1,317, FinnGen r9 699, GWAS Catalog, PGC, Biobank … | no results table recognised |  |
| [Circulating pancreatic enzyme levels are a causal biomarker of type 1 …](https://doi.org/10.1101/2024.08.08.24311619) (medRxiv 2024) | plasma cis and trans pQTL, UKB-PPP Olink, 2,922 proteins, 35k, public; GTEx eQTL for the … | own T1D GWAS re-meta-analysis excluding UKB (17,497 cases, 139,588 controls) | supplement not on disk |  |
| [Blood cell traits' GWAS loci colocalization with variation in PU.1 …](https://doi.org/10.1016/j.xgen.2023.100327) (Cell genomics 2023) | PU.1 ChIP-seq binding QTL in LCLs, 49 European 1000 Genomes individuals, re-mapped by the … | 28 UK Biobank blood cell traits (GeneATLAS; Vuckovic et al.), public | all (1,621) |  |
| [Fine mapping spatiotemporal mechanisms of genetic variants underlying …](https://doi.org/10.1038/s41467-023-36638-2) (Nature communications 2023) | cardiac gene and isoform eQTLs (primary + conditional) from 966 RNA-seq samples (GTEx … | 5 Pan-UK Biobank cardiac traits (pulse rate, QRS duration, pulse pressure, atrial … | small or partial table |  |
| [Brain expression quantitative trait locus and network analyses reveal …](https://doi.org/10.1038/s41588-023-01300-6) (Nature genetics 2023) | brain cortex cis-eQTL, MetaBrain Cortex-EUR meta-analysis (n=2,683), own | 31 public brain-related GWAS (21 diseases, 2 quantitative traits, 8 brain volumes) | all (1,531) | [note](papers/coloc-reanalysis/deklein-2023-metabrain.md) |
| [DNA methylation QTL mapping across diverse human tissues provides …](https://doi.org/10.1038/s41588-022-01248-z) (Nature genetics 2023) | DNA methylation QTL (EPIC), 9 tissues, 987 samples/424 GTEx donors, own; GTEx v8 eQTL | 87 public GWAS (Barbeira et al. harmonised set) | small or partial table |  |
| [Genetic studies of paired metabolomes reveal enzymatic and transport …](https://doi.org/10.1038/s41588-023-01409-8) (Nature genetics 2023) | plasma and urine metabolite QTL, 1,916 metabolites (1,299 mQTLs), own data (GCKD, ~4,900 … | 2,942 UK Biobank biomarkers and phecode diseases (30 biomarkers own BOLT-LMM; SAIGE … | hits (10,596) |  |
| [Proteogenomic links to human metabolic diseases.](https://doi.org/10.1038/s42255-023-00753-7) (Nature metabolism 2023) | plasma cis-pQTL, 2,923 proteins (Olink Explore 1536 + Expansion), own data (EPIC-Norfolk, … | OpenGWAS database traits (thousands of public GWAS, incl. UK Biobank); GWAS Catalog for … | hits (1,110) | [note](papers/coloc-reanalysis/koprulu-2023-epic-norfolk-olink.md) |
| [Colocalization of blood cell traits GWAS associations and variation …](https://doi.org/10.1101/2023.03.29.534582) (bioRxiv 2023) | PU.1 binding QTL (1,497 significant bQTLs) from ChIP-seq of 49 European LCLs with 1000 … | 28 UK Biobank blood cell traits (public: GeneATLAS and Vuckovic et al. UKB summary … | supplement not on disk |  |
| [Long-read RNA-seq atlas of novel microglia isoforms elucidates …](https://doi.org/10.1101/2023.12.01.23299073) (medRxiv 2023) | microglia eQTL and sQTL (isoform, junction, event types incl. novel long-read isoforms), … | Alzheimer's disease (Bellenguez 2022) and Parkinson's disease (Nalls 2019), public | supplement not on disk |  |
| [Genetic determinants of blood gene expression and splicing and their …](https://doi.org/10.1101/2023.11.25.23299014) (medRxiv 2023) | whole-blood cis-eQTL (17,233 genes) and cis-sQTL (29,514 events), own data (INTERVAL … | 20 FinnGen R9 circulatory-related diseases (>=1,000 cases each); COVID-19 HGI | supplement not on disk |  |
| [Harnessing tissue-specific genetic variation to dissect putative …](https://doi.org/10.1016/j.ajhg.2021.12.013) (American journal of human genetics 2022) | eQTL: brain meta-analysis of GTEx v7, CMC, ROSMAP (Qi et al., n = 1,194) and subcutaneous … | BMI GWAS (GIANT + UKB, Yengo et al.) supplemented with UKB-only BMI GWAS, public | supplement not on disk |  |
| [Immune disease variants modulate gene expression in regulatory CD4+ …](https://doi.org/10.1016/j.xgen.2022.100117) (Cell genomics 2022) | Treg cell eQTL plus H3K27ac, H3K4me3 and ATAC chromatin QTL, own data (124 donors, … | public GWAS of 14 immune-mediated diseases (ALL, AS, AST, CEL, CD, IBD, MS, PBC, PS, RA, … | hits (167) |  |
| [A genome-wide association study of serum proteins reveals shared loci …](https://doi.org/10.1038/s41467-021-27850-z) (Nature communications 2022) | serum pQTL, custom Novartis SomaScan (~5,000 SOMAmers; 2,112 proteins with study-wide … | 81 public GWAS of diseases and clinical traits (n > 10 k, mainly European) | hits (4,101) |  |
| [ELF5 is a potential respiratory epithelial cell-specific risk gene …](https://doi.org/10.1038/s41467-022-31999-6) (Nature communications 2022) | plasma pQTL, Fenland, SomaScan v4 (4,775 targets, 10,708 people) and Olink (1,069 … | COVID-19 HGI release 6: A2, B1, B2, C2 | small or partial table |  |
| [Genetic control of RNA splicing and its distinct role in complex …](https://doi.org/10.1038/s41588-022-01154-4) (Nature genetics 2022) | brain cortex cis-sQTL (THISTLE; LeafCutter+QTLtools) and cis-eQTL, 2,865 samples from … | 12 public brain-related GWAS (IQ, EA, smoking, neuroticism, age at menarche, SCZ, AD, PD, … | no results table recognised |  |
| [Genetic analysis of the human microglial transcriptome across brain …](https://doi.org/10.1038/s41588-021-00976-y) (Nature genetics 2022) | microglia eQTL and sQTL, own data (MiGA, 4 brain regions + mashR/METASOFT meta-analysis); … | public GWAS: AD (4 studies), PD, SCZ, BD, MS; loci: 37 AD, 71 PD, 104 SCZ, 29 BD, 137 MS | hits (1,187) |  |
| [Deciphering osteoarthritis genetics across 826,690 individuals from 9 …](https://doi.org/10.1016/j.cell.2021.07.038) (Cell 2021) | eQTL, GTEx v7 48 tissues, public; plasma pQTL (MR hits only) | own GWAS meta-analysis of 11 OA phenotypes (826,690 people, 177,517 cases) | no results table recognised |  |
| [SARS-CoV-2 susceptibility and COVID-19 disease severity are …](https://doi.org/10.1016/j.celrep.2021.110020) (Cell reports 2021) | eQTL, GTEx v7 48 tissues (all SNP-gene tests) and 21 blood cell-type datasets from the … | COVID-19 HGI freeze 5: 16 meta-analyses of 4 phenotypes (A2, B1, B2, C2), European and … | all (518,556) | [note](papers/coloc-reanalysis/dantonio-2021-covid-eqtl.md) |
| [Population-scale single-cell RNA-seq profiling across dopaminergic …](https://doi.org/10.1038/s41588-021-00801-6) (Nature genetics 2021) | single-cell eQTL, 14 cell-type/condition contexts of iPSC-derived midbrain neurons (215 … | 25 public neurodegenerative/neuropsychiatric/behaviour GWAS (Supplementary Table 8) | hits (2,462) |  |
| [Genome-wide meta-analysis, fine-mapping and integrative …](https://doi.org/10.1038/s41588-020-00776-w) (Nature genetics 2021) | eQTL, 109 datasets: GTEx (49 tissues), 57 eQTL Catalogue datasets, brain cortex … | own AD GWAS meta-analysis (Kunkle + UKB proxy), 37 loci | all (24,872) | [note](papers/coloc-reanalysis/schwartzentruber-2021-alzheimer.md) |
| [Mapping the proteo-genomic convergence of human diseases.](https://doi.org/10.1126/science.abj1541) (Science (New York, N.Y.) 2021) | plasma pQTL, SomaScan v4 4,775 protein targets, own data (Fenland, n=10,708); GTEx v8 … | thousands of phenotypes from IEU OpenGWAS plus in-house curated GWAS | no results table recognised |  |
| [A proteome-wide genetic investigation identifies several …](https://doi.org/10.7554/elife.69719) (eLife 2021) | plasma pQTL, INTERVAL SomaScan (Sun et al. 2018), public | 7 COVID-19 HGI release 4 (Oct 2020) meta-analyses | all (22,092) | [note](papers/coloc-reanalysis/anisul-2021-interval-pqtl-covid.md) |
| [Integrative Omics Reveal Novel Protein Targets For Chronic …](https://doi.org/10.1101/2021.01.11.21249617) (medRxiv 2021) | plasma pQTL, INTERVAL SomaScan (3,248 pQTL sets / 2,995 proteins, n=3,301), public | UKB/SpiroMeta FEV1 and FEV1/FVC (n=400,102) and ICGC COPD (35,735 cases / 222,076 … | supplement not on disk | [note](papers/coloc-reanalysis/interval-pqtl-lung-function-preprint-2021.md) |
| [Novel loci for childhood body mass index and shared heritability with …](https://doi.org/10.1371/journal.pgen.1008718) (PLoS genetics 2020) | eQTL, GTEx v7 all tissues, public | own childhood BMI GWAS meta-analysis (61,111 children) | all (7,389) | [note](papers/coloc-reanalysis/vogelezang-2020-childhood-bmi.md) |
| [Cell type-specific genetic regulation of gene expression across human …](https://doi.org/10.1126/science.aaz8528) (Science (New York, N.Y.) 2020) | cell-type interaction eQTL/sQTL and standard eQTL/sQTL, GTEx v8 (7 cell types, many … | 87 public harmonised and imputed GWAS (Barbeira et al.) | no results table recognised |  |
| [Atlas of genetic effects in human microglia transcriptome across …](https://doi.org/10.1101/2020.10.27.356113) (bioRxiv 2020) | microglia eQTL and sQTL (METASOFT meta-analysis over 4 brain regions, 255 samples/100 … | public full GWAS of Alzheimer's disease (4 studies), Parkinson's disease, schizophrenia, … | supplement not on disk |  |
| [An integrative multi-omics analysis of 16 autoimmune diseases and …](https://doi.org/10.1101/2020.11.27.20235663) (medRxiv 2020) | immune-cell eQTL, BLUEPRINT (3 cell types) and DICE (15 cell types); eQTLGen whole blood … | 16 public GWAS (12 autoimmune, 4 cancer outcomes; UKB/OpenGWAS and consortia, … | supplement not on disk |  |
| [Inferring the Molecular Mechanisms of Noncoding Alzheimer's …](https://doi.org/10.3233/jad-190568) (Journal of Alzheimer's disease : JAD 2019) | eQTL, GTEx 44 tissues, public | IGAP stage 1 late-onset Alzheimer GWAS, 19 tag regions | no results table recognised |  |
| [Systematic genetic analysis of the MHC region reveals mechanistic …](https://doi.org/10.7554/elife.48476) (eLife 2019) | eQTL in iPSCs, 56 MHC eGenes, 419 donors (iPSCORE + HipSci), own data | 4,083 UK Biobank GWAS (Neale lab) | small or partial table |  |
| [INFERNO: inferring the molecular mechanisms of noncoding genetic …](https://doi.org/10.1093/nar/gky686) (Nucleic acids research 2018) | eQTL, GTEx v6p 44 tissues, public | PGC schizophrenia (36,989 cases, 113,075 controls) and IIBDGC European IBD GWAS, public | hits (9,084) |  |

## What people still need to look at

1. **The Zenodo archive of study B** (record 10.5281/zenodo.18221260, file `coloc_100kb.zip`):
   does it hold every tested pair with its probabilities? This decides between A and B.
2. **The Zenodo file of Panousis et al. 2025** (record 10.5281/zenodo.10797132, one file of
   738 MB): the same question for the macrophage expression study.
3. **The results folder of El Garwany et al. 2025** on the Sanger Institute's public file server
   (named in the paper's data availability statement): is there a folder with the colocalisation
   results of all tests? The server could not be reached from our machine.
4. **Supplementary tables S2 to S10 of Broadaway et al. 2024** (one spreadsheet on the journal's
   site, which refuses automated downloads), if we want to recount their comparison.
5. **Papers that could only be judged by abstract.** 29 look worth getting and
   66 are unclear; they are the rows with "title and abstract" and the verdicts "get"
   and "maybe" in the screening table. None is needed for the choice above. The 29 to get
   (most are behind a paywall or on a preprint server that refuses automated downloads):

| Paper | Why it was flagged |
|---|---|
| [The epigenomic landscape of primary tissues in osteoarthritis.](https://doi.org/10.1016/j.ard.2026.01.020) (Annals of the rheumatic diseases 2026) | New genome-wide mQTL maps in several joint tissues colocalised with OA GWAS. |
| [Integrative analysis of immune-cell eQTLs and Mendelian randomization …](https://doi.org/10.1016/j.cancergen.2026.09.007) (Cancer Genetics 2026) | Immune-cell eQTL MR across five resources (DICE, eQTLGen, OneK1K, Soskic, TenK10K) against European FinnGen R12 breast cancer; 516 gene-cell-type associations assessed by colocalisation or LD … |
| [Integrating multi-omic QTLs and predictive models reveals regulatory …](https://doi.org/10.1016/j.xgen.2026.101430) (Cell Genomics 2026) | New multi-omic QTL maps in CD4+ T cells colocalised with immune-related GWAS loci; ancestry not stated. |
| [Obesity- and age-dependent genetic regulation of the plasma proteome in …](https://doi.org/10.1016/j.xgen.2026.101457) (Cell Genomics 2026) | New paediatric pQTL map (177 proteins, 3,853 Danish children) followed by colocalisation with tissue eQTLs and MR/colocalisation with cardiometabolic outcomes. |
| [Genetics‐First Multi‐Omic Triangulation Prioritizes Druggable Targets for …](https://doi.org/10.1111/dom.71557) (Diabetes Obesity and Metabolism 2026) | Druggable-genome cis-eQTL MR (eQTLGen) across 15 metabolic traits, with colocalisation of all 1,015 FDR-positive gene-trait associations (18 genes colocalised): systematic coloc at the thousand-test … |
| [Obstructive sleep apnea shares a common genetic liability with type 2 diabetes, …](https://doi.org/10.1186/s13098-026-02306-w) (Diabetology & Metabolic Syndrome 2026) | European multivariate GWAS (OSA with BMI, T2D, hypertension; 553 loci) followed by TWAS fine-mapping and colocalisation: 234 TWAS genes, 101 colocalised. Coloc spans hundreds of genes, though the … |
| [Activation-dependent genetic regulation in CD4⁺ T cells prioritizes druggable …](https://doi.org/10.1186/s12967-026-09033-w) (Journal of Translational Medicine 2026) | Activation-resolved CD4+ T-cell eQTL MR and colocalisation against asthma GWAS: 7,295 genes, 34,266 MR tests, 316 MR genes of which 278 were coloc-supported, compared with OneK1K, DICE, GTEx and … |
| [Mapping the immune-genetic architecture of frailty-related traits across …](https://doi.org/10.1007/s00438-026-02558-1) (Molecular Genetics and Genomics 2026) | Single-cell eQTL MR across 14 immune cell types (8,733 genes) on multidimensional frailty traits, with colocalisation supporting 165 genes and DICE replication; coloc is clearly systematic (hundreds … |
| [Population-scale immune multiome atlas reveals regulatory disease mechanisms.](https://doi.org/10.1038/s41586-026-11078-2) (Nature 2026) | New population-scale single-nucleus eQTL and chromatin-accessibility QTL map in immune cells of 1,108 Finns, with disease colocalisation said to cover over half of immune disease associations. |
| [Tandem repeat variation shapes immune cell type-specific gene expression.](https://doi.org/10.1038/s41586-026-10438-2) (Nature 2026) | New single-cell eQTL map of tandem repeats (1,925 individuals, 28 immune cell types, >69,000 sc-eQTLs) with caQTLs, and colocalisation highlighting more than 200 genes for immune and haematological … |
| [scMRdb: a comprehensive resource for cell-type-resolved Mendelian randomization …](https://doi.org/10.1093/nar/gkag1063) (Nucleic Acids Research 2026) | scMRdb database: 5,206 GWAS (European and East Asian) x 585 single-cell eQTL datasets (110 cell types), with MR on all gene-trait pairs and colocalisation of significant associations; a large atlas … |
| [CellColocDB: a disease-centred resource linking GWAS loci to genes, cell …](https://doi.org/10.1093/nar/gkag1209) (Nucleic Acids Research 2026) | CellColocDB is a resource of coloc.abf results between 2805 GWAS datasets and bulk, sorted-cell and single-cell QTLs, also with coloc-SuSiE and SMR; this is exactly a colocalisation database at … |
| [A brain splicing-QTL colocalization map of candidate effector genes for major …](https://doi.org/10.21203/rs.3.rs-10366398/v1) (Research Square 2026) | Systematic colocalisation of MDD risk regions with a large brain sQTL resource, plus matched eQTL colocalisation and cross-disorder comparison; it also reports single- versus multi-signal loci, … |
| [Colocalization Reprioritizes the Major Depressive Disorder Druggable Genome: …](https://doi.org/10.21203/rs.3.rs-9880173/v1) (Research Square 2026) | European PGC MDD2025 GWAS with genome-wide SMR/HEIDI and coloc.abf against BrainMeta brain cis-eQTL for 208 TWAS genes (30 colocalised). The abstract explicitly flags loci (e.g. FURIN) that need … |
| [Cell-state-resolved HLA class II regulation of serum IgA and its causal link to …](https://doi.org/10.21203/rs.3.rs-11731147/v1) (Research Square 2026) | Colocalisation of OneK1K single-cell eQTLs from 24 immune subsets with serum IgA (and IgA nephropathy) GWAS: 7,442 gene-subset coloc tests, 21 colocalisations, all in the HLA region. Systematic coloc … |
| [Resolution, reach and failure modes of blood eQTL panels as disease-gene …](https://doi.org/10.21203/rs.3.rs-11750989/v1) (Research Square 2026) | Benchmark of colocalisation between 27 blood eQTL datasets (plus synovium) and four FinnGen R11 outcomes at 80 loci, 5,208 tests, with prior sensitivity and re-runs; directly about coloc behaviour at … |
| [Metabolic disease-relevant stimuli unmask context-dependent genetic regulation …](https://doi.org/10.64898/2026.08.12.744187) (bioRxiv 2026) | New single-nucleus multiome eQTL/caQTL map in adipocytes from 118 donors under four conditions, with colocalisation against cardiometabolic GWAS. Sample size is modest and ancestry is not stated. |
| [Beyond the classical plasma secretome: genetic architecture and disease …](https://doi.org/10.64898/2026.07.23.26358667) (medRxiv 2026) | New expanded-platform pQTL map in INTERVAL and CHRIS followed by phenome-wide causal inference with thousands of protein-trait associations; colocalisation is not named in the (partly garbled) … |
| [A genetic regulatory map of human synovium and fat pad across the …](https://doi.org/10.64898/2026.07.27.26358831) (medRxiv 2026) | New cell-type-resolved eQTL maps of synovium (n=138) and infrapatellar fat pad (n=70), 970 and 487 eGenes, with colocalisation against OA GWAS. Ancestry not stated. |
| [The genetic landscape of neuro-related proteins in human plasma.](https://doi.org/10.1038/s41562-024-01963-z) (Nature human behaviour 2024) | New SCALLOP pQTL map of 184 neuro-related plasma proteins in over 12,000 people (125 cis-, 164 trans-pQTL), with shared-signal analysis at cis-pQTLs against many behavioural, neurological and … |
| [Genetic determinants of monocyte splicing are enriched for disease …](https://doi.org/10.21203/rs.3.rs-4660781/v1) (Research Square 2024) | A new context-specific monocyte gene and transcript QTL map in 185 Europeans, with systematic colocalisation against GWAS loci (291 colocalising tQTLs). |
| [Systematic disease-agnostic identification of therapeutically actionable …](https://doi.org/10.21203/rs.3.rs-2978334/v1) (Research Square 2023) | Disease-agnostic proteome-wide MR with systematic cis/trans colocalisation across the phenome. |
| [Unique genetic architecture of CSF and brain metabolites pinpoints the novel …](https://doi.org/10.21203/rs.3.rs-2923409/v1) (Research Square 2023) | New CSF and brain metabolite GWAS followed by MWAS, MR and colocalisation against 27 phenotypes. Coloc may be limited to MWAS hits, and ancestry is not stated. |
| [Proteogenomic analysis of human cerebrospinal fluid identifies neurologically …](https://doi.org/10.21203/rs.3.rs-2814616/v1) (Research Square 2023) | Largest CSF pQTL atlas (7,028 proteins), integrated with AD GWAS through PWAS, colocalisation and MR. Only one disease GWAS is named, and the ancestry is not stated. This is the preprint of Western et al. 2024, which was read in full (see above). |
| [Genetic associations at regulatory phenotypes improve fine-mapping of causal …](https://doi.org/10.1038/s41588-022-01025-y) (Nature genetics 2022) | Systematic colocalisation of 12 immune-mediated disease GWAS with BLUEPRINT, GTEx and eQTLGen regulatory QTLs, giving 340 colocalising loci: the at-scale design wanted. |
| [Cell-type-specific cis-eQTLs in eight human brain cell types identify novel …](https://doi.org/10.1038/s41593-022-01128-z) (Nature neuroscience 2022) | New eQTL map in eight brain cell types (192 individuals, 7,607 eGenes) colocalised with neuropsychiatric and neurodegenerative disease GWAS. Ancestry not stated. |
| [An atlas of alternative polyadenylation quantitative trait loci contributing to …](https://doi.org/10.1038/s41588-021-00864-5) (Nature genetics 2021) | New multi-tissue 3'aQTL atlas from GTEx colocalised genome-wide with trait-associated variants. |
| [Integrative multiomics analysis highlights immune-cell regulatory mechanisms …](https://doi.org/10.1016/j.ajhg.2021.10.003) (The American Journal of Human Genetics 2021) | Transcriptome-wide MR on 14 outcomes followed by colocalisation of 664 genes across 18 immune cell types; an atlas of results. |
| [Integration of eQTL and a Single-Cell Atlas in the Human Eye Identifies Causal …](https://doi.org/10.1016/j.celrep.2019.12.082) (Cell reports 2020) | New retina and RPE/choroid eQTL map (129 donors) with colocalisation against AMD GWAS giving 15 putative causal genes; systematic across AMD loci but one disease. Ancestry not stated. |

## How far each statement was checked

- **By the orchestrating agent, against the paper or its files:** the counts for study A; the row
  counts of studies C, of Burren et al. and of the table check in the list above; the recount for
  Schwartzentruber et al.; the quotes for gpu-coloc, Broadaway et al., Gudjonsson et al. and
  Tambets et al.; the GWAS Catalog entries for study A.
- **By one reader only:** everything else in the detailed notes, including the settings read from
  code, and all screening verdicts. A sample of the screening files was checked for form, not for
  content.
- **Not checked by anyone:** whether the archives named in points 1 to 3 above hold what the
  papers say; the content of supplements that were not on disk (marked in the list).

## Open questions for people

1. A, B or both? And is C wanted as a second, smaller analysis?
2. The size of the INTERVAL LD reference and the rules for using it are in issue 58; nothing in
   this review changes them. Study C needs the same people as the published protein data
   (3,301), which is a subset.
3. For study B: is a conditional analysis on effects from a count model acceptable to us, or does
   that rule B out?

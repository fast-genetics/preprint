*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P3082. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P3082: deep read

## 1. Citation
- Authors: Matteo D'Antonio (first), Jennifer P. Nguyen, Timothy D. Arthur, Hiroko Matsui, The COVID-19 Host Genetics Initiative (consortium author), Agnieszka D'Antonio-Chronowska, Kelly A. Frazer (last; corresponding author is D'Antonio).
- Title: "SARS-CoV-2 susceptibility and COVID-19 disease severity are associated with genetic variants affecting gene expression in a variety of tissues"
- Journal: Cell Reports 37(7): 110020, 16 Nov 2021 (epub 3 Nov 2021).
- DOI: 10.1016/j.celrep.2021.110020. PMCID: PMC8563343. PMID: 34762851.
- Preprint: medRxiv 10.1101/2021.05.10.21256423 (Europe PMC PPR338592), with a different title: "Insights into genetic factors contributing to variability in SARS-CoV-2 susceptibility and COVID-19 disease severity". Its abstract reports 24 loci (9 susceptibility, 14 severity, 1 discrepant) and "45 GTEx tissues that had eQTL(s) for 18 genes ... in eleven loci". That version had no eQTL Catalogue data. This matters for field 10.

## 2. One-paragraph summary
The authors took the 16 COVID-19 HGI data-freeze-5 meta-analyses (release 20210107, all without 23andMe). These cover four phenotypes:
- A2: very severe respiratory COVID-19 vs population;
- B1: hospitalised vs non-hospitalised COVID-19;
- B2: hospitalised vs population;
- C2: COVID-19 vs population.

Each phenotype has two European-only and two all-ancestry versions, each run with or without UK Biobank. Loci were defined as follows. Every variant with p < 1e-7 in any of the 16 meta-analyses was extended by ±500 kb, and the windows were merged with bedtools, giving 23 loci (Table S1). The loci were then clustered by which studies were significant, and four were labelled "ethnicity-specific".

Colocalisation is the core of the second half. For each of the 692 genes overlapping the loci, coloc.abf was run between:
- its eQTL in each of 48 GTEx v7 tissues and 21 eQTL Catalogue datasets (mostly immune cells, plus microglia), and
- each of the 16 GWAS.

PP.H4 > 0.9 was called colocalised. The authors report 11 loci and 20 genes, in "62 tissues/cell types". For each colocalising gene, the best pair was then "fine-mapped" with the per-SNP posteriors of the same coloc.abf run, giving 99% credible sets (Tables S3 and S4). There is no conditional or multi-signal analysis. The one-causal-variant assumption is named as a limitation (field 5).

## 3. The colocalisation analysis that was run
There is one analysis. It is the largest and only one: eQTL × GWAS coloc over every gene × eQTL dataset × GWAS at every locus. The fine-mapping in Tables S3 and S4 is not a separate test. It re-uses the per-SNP output (SNP.PP.H4) of the same coloc.abf call for 20 selected pairs.

**Software:**
- R package `coloc`, function `coloc.abf`. Quote: "We used the coloc.abf function from the coloc package in R (Giambartolomei et al., 2014) to compare the p values between each pair of SNPs genotyped in both datasets."
- coloc version: not stated (looked in Methods, the Key Resources Table, which gives only the CRAN URL, and the supplement captions).

**One-variant version stated explicitly?**
- The Methods name only `coloc.abf`.
- The Introduction describes the five hypotheses ("H3, both traits are associated but the causal variants are different; and (5) H4, both traits are associated and share the same causal variants").
- The single-variant assumption is stated in "Limitations of the study" (quoted in field 5).

**Priors** are given as numbers in the Methods:
> "We used default priors: p1 (prior probability that a SNP is associated with the eQTL) = 1 × 10−4; p2 (prior probability that a SNP is associated with the GWAS trait) = 1 × 10−4; and p12 (prior probability that a SNP is associated with both GWAS trait and eQTL) = 1 × 10−5."

So p1 = 1e-4 (eQTL), p2 = 1e-4 (GWAS), p12 = 1e-5. Dataset 1 is the eQTL and dataset 2 the GWAS, and Table S2 agrees. For the 11q22 locus the eQTL p is 1.3e-31 and the GWAS p is about 0.1, and PP-H1 is about 0.9, so H1 means "eQTL only".

**Region definition:**
- Quote: "For each study, we identified all variants with p value < 10−7 ... from the filtered meta-analysis summary statistics (p < 1 × 10−5) provided by the COVID-19 HGI ... and expanded each variant's position by 500 kb upstream and downstream. We used bedtools merge (Quinlan, 2014) to identify 23 unique loci."
- Also: "To conduct colocalization we expanded each variant's position by 500 kb upstream and downstream."
- So the region is the merged locus: ±500 kb around every suggestive variant in any of the 16 GWAS. Widths in Table S1 run from 1.000 to 2.157 Mb.
- I checked on the supplements (my own derivation; the paper does not say this) that the SNPs entering coloc are the locus SNPs cut down to the eQTL study's cis window:
  - All 518,556 lead SNPs reported in Table S2 lie inside their locus.
  - In Table S4 the SNP span of each fine-mapped pair covers the locus edge to edge, except where the gene's cis window ends first. For example, PTPRS SNPs start at 19:4,340,954, 156 kb inside the locus. LRRC37A SNPs start at 17:43,370,481, 165 kb inside the 2.16 Mb 17q21 locus. This fits GTEx's ±1 Mb TSS window.
  - The "Tested SNPs (N)" per pair has a median of 3,017 (range 1 to 12,357; MHC loci highest).

**Which pairs were tested:**
- Quote: "For each gene in the 23 COVID-19 loci, we performed colocalization between its eQTL signal in each of 48 GTEx tissues and 21 blood-related tissue and each of the 16 COVID-19 meta-analyses."
- Genes: "692 genes that overlapped the 23 COVID-19 genome-wide significant loci". How "overlapped" was defined (gene body, TSS) is not stated.
- There was no eGene or eQTL-significance filter and no GWAS filter per pair. Every GWAS was tested at every locus, including loci where that GWAS has no signal.
- There was no minimum-SNP filter. 50 tests have fewer than 10 SNPs and one has a single SNP.
- In Table S2 every locus–gene–eQTL-dataset combination appears with all 16 GWAS (32,446 × 16 = 519,136 rows; checked).

**Inputs given to coloc:**
- p-values: "compare the p values".
- GWAS sample size from the `all_meta_sample_N` column: "To determine the total number of individuals genotyped in each meta-analysis, we used the 'all_meta_sample_N' column in each summary statistics file." Whether it was per variant or a single number is not stated.
- Not stated:
  - which allele frequency was used (needed by coloc with p-values; HGI files carry `all_meta_AF`, GTEx v7 carries `maf`);
  - the eQTL sample size;
  - `type` ("cc" or "quant") and the case fraction `s` for the GWAS;
  - sdY.
- Betas and SEs were not used.

**Threshold:**
- Quote: "We considered as each pair of signals 'colocalized' if their PP-H4 was greater than 0.9." The Figure 3 legend says "black = PP-H4 ≥ 0.9".
- No extra rule: no H4/(H3+H4), no LD check between lead variants.
- LD from LDlinkR (1000 Genomes) was used only for plots and text.

**Genome build and matching:**
- Genome build: GRCh37.
  - HGI: "We downloaded the summary statistics on GRCh37 coordinates".
  - GTEx v7 is b37.
  - eQTL Catalogue: "converted from hg38 to hg19 using liftOver".
- Variant matching: only "each pair of SNPs genotyped in both datasets" / "only variants tested in both studies were used for colocalization". The matching rule (position only or alleles, allele flips) is not stated.
- Table S2 SNP IDs have the form chr_pos_ref_alt. Tables S3 and S4 use GTEx v7 IDs (chr_pos_ref_alt_b37), which suggests matching on GRCh37 chr:pos:ref:alt.

**MHC:** not excluded. Two loci lie in the MHC (6:30.62–31.62 Mb and 6:32.56–33.56 Mb). An HLA-DPA2 colocalisation in the MHC is reported and fine-mapped.

**Side note (gene–locus assignment).** For eQTL Catalogue datasets only, six MHC genes are also assigned to the neighbouring MHC locus, which they lie outside: HLA-DRB1 and HLA-DQA1 to 6:30.62–31.62, and AIF1, BAG6, NCR3 and PRRC2A to 6:32.56–33.56. This gives 698 locus–gene assignments for 692 genes, with tiny SNP sets: NCR3 has 1–81 SNPs, HLA-DQA1 71–111.
- All 580 rows of Table S2 with blank PP columns are from three such pairs: HLA-DQA1 in 6:30.62 (287 rows), NCR3 (288) and AIF1 (5) in 6:32.56.
- The cause is not stated. My guess is gene coordinates handled on hg38.

**GTEx version.** The text says "GTEx V.7" (Key Resources Table and Methods) but cites GTEx Consortium 2020, the v8 paper. The data confirm v7:
- 48 tissues;
- variant IDs ending `_b37`;
- GENCODE v19 gene IDs such as ENSG00000001167.10, with names such as AP000295.10 and NSFP1.

## 4. Numbers
The paper does not state the number of tests. I derived it from mmc2.csv (Table S2) with Python's csv module. A test is one locus × gene × eQTL dataset × GWAS.

**Tests:**
- 519,136 rows in total.
- 518,556 rows with PP.H0–H4. The other 580 have blank PP columns (field 3).
- These come from 32,446 locus–gene–eQTL-dataset combinations, each tested against all 16 GWAS.
- By eQTL source: GTEx 386,896 rows (193,448 with European-only GWAS); eQTL Catalogue 132,240 rows.

**Objects tested:**
- 692 genes (Ensembl IDs) and 698 locus–gene assignments.
- 69 eQTL datasets (48 GTEx + 21 eQTL Catalogue).
- 16 GWAS.
- 24 loci in Table S2, against 23 in the paper and Table S1 (field 10).
- Only 213 of the 698 locus–gene pairs have data in all 69 eQTL datasets. Absent combinations presumably had no eQTL test for that gene in that dataset (not stated).

**Colocalised (PP.H4 > 0.9):**
- 621 tests;
- 125 distinct locus–gene–tissue combinations;
- 20 genes at 11 loci, matching the paper;
- 61 tissues/cell types. The paper says 62. I get 61 with > 0.9 and with ≥ 0.9; 31 tissues colocalise at ≥ 2 loci, which matches the paper's "31".
- Restricted to the 8 European-only GWAS: 300 tests, 119 combinations, 19 genes at 10 loci (FOXP4 at 6p21.1 colocalises only with an all-ancestry GWAS).
- GTEx × European-only GWAS: 224 tests with PP.H4 > 0.9 (363 with > 0.8) out of 193,448.

**Other thresholds:**
- PP.H4 > 0.8: 1,000 tests. PP.H4 > 0.5: 2,067.
- PP.H3 > 0.8: 27,913 tests (both traits associated, different variants). PP.H3 + PP.H4 > 0.8: 33,389.

**Concentration.** Most hits sit at two loci: 21q22 (IFNAR2/IL10RB, 228 tests) and ABO (177). The strongest GWAS locus, 3p21.31 (3:45.1–47.2 Mb, p = 4.8e-62), has no colocalisation (max PP.H4 = 0.882) despite 30,672 tests.

**Paper's own numbers:**
- "Eleven of the 23 loci had GWAS signals ... that colocalized (PP-H4 > 0.9) with eQTLs for 20 genes".
- "Of the 48 tissues and 21 blood-related cell types ... 62 had eQTLs that colocalized with at least one GWAS locus, of which 31 colocalized with two or more".
- Fine-mapping: 11 loci; "10 GWAS loci ... eight or fewer SNPs", "three with a single likely causal SNP".

Per-locus summary computed from Table S2 (tests = rows; EUR = the 8 `ALL_eur_*` GWAS):

| Locus (GRCh37) | in Table S1 | min GWAS p (S1) | genes | tests | max PP.H4 | tests PP.H4>0.9 (of which EUR GWAS) | genes with PP.H4>0.9 |
|---|---|---|---|---|---|---|---|
| 1_154605882_155673527 | yes | 1.015e-08 | 50 | 45,744 | 0.943 | 1 (1) | FAM189B |
| 2_166418293_167418293 | yes | 6.011e-08 | 11 | 7,136 | 0.433 | 0 (0) | - |
| 3_45137109_47151986 | yes | 4.833e-62 | 42 | 30,672 | 0.882 | 0 (0) | - |
| 3_100646362_102035347 | yes | 3.511e-10 | 18 | 13,936 | 0.948 | 10 (6) | CEP97, NXPE3, PDCL3P4 |
| 3_196626406_197627009 | yes | 3.152e-08 | 29 | 22,688 | 0.331 | 0 (0) | - |
| 5_91295333_92295333 | yes | 8.729e-08 | 6 | 928 | 0.330 | 0 (0) | - |
| 6_30620729_31621958 | yes | 7.312e-13 | 70 | 49,392 | 0.958 | 37 (16) | TCF19 |
| 6_32555355_33555355 | yes | 9.55e-08 | 58 | 47,712 | 0.990 | 5 (2) | HLA-DPA2 |
| 6_40997035_42005196 | yes | 3.436e-08 | 31 | 22,432 | 0.921 | 1 (0) | FOXP4 |
| 7_35938709_36938709 | NO | - | 19 | 6,352 | 0.771 | 0 (0) | - |
| 7_54147894_55147894 | yes | 6.861e-11 | 8 | 3,264 | 0.252 | 0 (0) | - |
| 7_107107902_108107902 | yes | 2.414e-09 | 17 | 14,432 | 0.290 | 0 (0) | - |
| 8_124836564_125836564 | yes | 2.639e-08 | 20 | 11,472 | 0.366 | 0 (0) | - |
| 9_135628546_136796530 | yes | 1.364e-24 | 33 | 28,464 | 1.000 | 177 (86) | ABO |
| 11_97265524_98293951 | yes | 5.68e-08 | 1 | 16 | 0.010 | 0 (0) | - |
| 12_67595307_68600256 | yes | 5.271e-08 | 14 | 5,728 | 0.403 | 0 (0) | - |
| 12_102514757_103514757 | yes | 3.012e-10 | 9 | 3,936 | 0.598 | 0 (0) | - |
| 12_112850796_113925679 | yes | 1.553e-13 | 20 | 17,008 | 0.998 | 27 (10) | OAS1, OAS3 |
| 15_100274021_101274021 | yes | 3.761e-08 | 16 | 11,824 | 0.197 | 0 (0) | - |
| 17_43205356_45363133 | yes | 9.948e-10 | 64 | 46,976 | 0.993 | 88 (50) | ARL17B, LRRC37A, LRRC37A2, NSFP1 |
| 17_47368921_48440666 | yes | 8.525e-10 | 40 | 29,584 | 0.605 | 0 (0) | - |
| 19_4184642_5224734 | yes | 1.464e-21 | 42 | 35,168 | 0.925 | 7 (4) | PTPRS |
| 19_9927721_10977067 | yes | 2.05e-10 | 50 | 42,976 | 0.995 | 40 (24) | TYK2 |
| 21_34089811_35134878 | yes | 4.108e-18 | 30 | 21,296 | 0.986 | 228 (101) | AP000295.10, IFNAR2, IL10RB, IL10RB-AS1 |

## 5. Did the authors already go beyond one variant?
No. There is no conditional analysis, COJO, SuSiE, coloc.susie, PWCoCo, eCAVIAR, fastENLOC or masking. The "fine mapping" is the per-SNP posterior of the same single-variant coloc.abf run. The limitation is named in "Limitations of the study":
> "Although colocalization is a powerful tool to characterize the associations between GWAS and eQTL signals and to fine map, it is limited by the fact that it assumes one single causal variant underlying both genetic signals per region. In regions with multiple independent signals, this approach likely results in an underestimation of the colocalization between GWAS and eQTLs. Therefore, our results do not exclude that multiple GWAS signals with independent molecular underpinnings may be present in some of the 11 fine-mapped loci."

No reason is given for accepting the limitation. The text also discusses multiple likely signals or genes without resolving them:
- at 17q21 (LRRC37A vs rs7225002 genes; "structural polymorphisms");
- at 21q22 ("one single eQTL signal likely reduces the expression of all four genes").

The medRxiv preprint abstract mentions "one with two independent GWAS signals" at two loci, but that was GWAS-vs-GWAS. The final paper does not repeat it, and I could not read the preprint's methods (field 14).

## 6. GWAS side
All 16 GWAS are COVID-19 HGI release 5 (data freeze 5, released 18 Jan 2021; files dated 20210107).
- Landing page: https://www.covid19hg.org/results/r5/
- Files: `https://storage.googleapis.com/covid19-hg-public/20201215/results/20210107/<name>.b37.txt.gz` (GRCh37 liftover, used by the paper). GRCh38 `.txt.gz`, `.tbi` and p < 1e-5 "filtered" files are also there.

**Verified 18 Dec 2026:**
- The r5 page opens.
- HEAD requests on all 16 `.b37.txt.gz` files return HTTP 200, 216–319 MB each, 4.30 GB in total. For the two files whose headers I printed, last-modified is 22 Jul 2023, so at least those were re-uploaded after the paper.
- I read the first lines of two files with a 64 kB range request.

**Columns** (GRCh37 files): `#CHR POS REF ALT SNP all_meta_N all_inv_var_meta_beta all_inv_var_meta_sebeta all_inv_var_meta_p all_inv_var_het_p all_meta_sample_N all_meta_AF rsid`. The C2_ALL_leave_23andme file has four extra GRCh38 columns (`anew_chr anew_pos REF ALT`).

**What the files carry:**
- Effect allele = ALT (page: "alternative and effect allele (beta is for this allele)").
- Beta on the log-OR scale and its SE.
- Meta-analysis allele frequency.
- Total N per variant (`all_meta_sample_N`, for example 844,896–861,108 for B2_eur_leave_ukbb).
- No per-variant case count. The case fraction must come from study totals.
- QC per study before the meta-analysis: AF > 0.001, INFO > 0.6. Fixed-effect inverse-variance meta-analysis.

**Ancestry.** The r5 page gives Population "Eur" for `ALL_eur_*` and "All" for `ALL_leave_*`. The paper calls them "European-only" and "multi-ethnic".

**Sample sizes.** The page's "Total cases/controls" and contributing-study lists include 23andMe for 12 of the 16 headings. The page also says "the full downloads below do not contain the 23andMe samples", and every file name says `leave_23andme`. I therefore give the page totals and my estimate for the actual file: page totals minus the listed 23ANDME_* rows. All 16 are on GRCh37 (liftover) and all carry beta, SE, ALT = effect allele, AF and N.

| File (COVID19_HGI_…_20210107) | Ancestry | Cases/controls on page | Est. in file (no 23andMe) | Non-European share of cases (file est.) | Notes |
|---|---|---|---|---|---|
| A2_ALL_eur_leave_23andme | Eur | 5,101 / 1,383,241 | 4,606 / 702,801 | 0 | FinnGen = 34% of N; UKBB included |
| A2_ALL_eur_leave_ukbb_23andme | Eur | 4,792 / 1,054,664 | 4,297 / 374,224 | 0 | FinnGen = 63% of N |
| A2_ALL_leave_23andme | All | 5,582 / 709,010 | same | 17.5% (AMR 9.7, EAS 5.4, AFR 2.4) | |
| A2_ALL_leave_UKBB_23andme | All | 5,870 / 1,155,203 | 5,273 / 380,433 | 18.5% | FinnGen = 62% of N |
| B1_ALL_eur_leave_23andme | Eur | 4,829 / 11,816 | same | 0 | |
| B1_ALL_eur_leave_ukbb_23andme | Eur | 3,159 / 7,206 | same | 0 | |
| B1_ALL_leave_23andme | All | 5,773 / 15,497 | same | 16.4% (AFR 8.4, SAS 3.2, …) | |
| B1_ALL_leave_UKBB_23andme | All | 3,961 / 10,538 | same | 20.2% | |
| B2_ALL_eur_leave_23andme | Eur | 9,986 / 1,877,672 | 9,373 / 1,197,256 | 0 | |
| B2_ALL_eur_leave_ukbb_23andme | Eur | 8,316 / 1,549,095 | 7,703 / 868,679 | 0 | |
| B2_ALL_leave_23andme | All | 12,888 / 1,295,966 | same | 27.3% (EAS 11.0, AMR 7.4, AFR 6.1) | |
| B2_ALL_leave_UKBB_23andme | All | 11,829 / 1,725,210 | 11,076 / 950,467 | 30.4% (EAS 12.8) | |
| C2_ALL_eur_leave_23andme | Eur | 38,984 / 1,644,784 | 29,071 / 1,559,712 | 0 | INTERVAL included |
| C2_ALL_eur_leave_ukbb_23andme | Eur | 32,494 / 1,316,207 | 22,581 / 1,231,135 | 0 | INTERVAL included |
| C2_ALL_leave_23andme | All | 36,590 / 1,668,938 | same | 20.6% | INTERVAL included |
| C2_ALL_leave_UKBB_23andme | All | 42,557 / 1,424,707 | 29,585 / 1,323,439 | 23.7% | INTERVAL included |

- In the table, "same" means the page list has no 23andMe rows. "Non-European" counts all ancestry suffixes other than EUR and FIN.
- Even the European-only analyses mix UK Biobank (where included), FinnGen (Finnish), Geisinger (US) and many smaller European cohorts.
- The paper's claim that A2, B2 and C2 "include more than 1 million controls" holds only for the page totals with 23andMe. It does not hold for several of the files actually used, for example A2_ALL_leave_23andme with 709,010 controls.

## 7. Molecular side
**(a) GTEx v7, 48 tissues, bulk RNA-seq gene-level cis-eQTL.** "We downloaded all SNP-gene association tests (including non-significant test) in all GTEx V.7 tissues".
- Location: `https://storage.googleapis.com/adult-gtex/bulk-qtl/v7/single-tissue-cis-qtl/all_snp_gene_associations/<Tissue>.allpairs.txt.gz`. There are 48 per-tissue files of 3.6–6.1 GB, or one archive `GTEx_Analysis_v7_eQTL_all_associations.tar.gz` of 201 GB.
- Checked via the GTEx portal API `openAccessFilesMetadata?project_id=adult-gtex`. A HEAD on Lung returned 200 (4.89 GB), and I read its first lines with a range request.
- The old bucket `gtex_analysis_v7` no longer exists. The portal link in the paper is a JavaScript page.
- Columns: `gene_id variant_id tss_distance ma_samples ma_count maf pval_nominal slope slope_se`, with variant_id = chr_pos_ref_alt_b37.
- Present: beta and SE (slope), all tested variants (not only significant ones).
- Missing: no effect-allele column (presumably ALT, but I did not verify this on any page); MAF only, not ALT frequency; no per-variant N.
- Sample sizes per tissue, counted from `GTEx_Analysis_v7_eQTL_covariates.tar.gz` (3.7 MB, downloaded): 80 (Brain_Substantia_nigra) to 491 (Muscle_Skeletal). Examples: Lung 383, Whole_Blood 369, Adipose_Subcutaneous 385, Brain_Cerebellum 154, Colon_Sigmoid 203, Heart_Atrial_Appendage 264, Adrenal_Gland 175.
- Ancestry: not stated in the paper. The eQTL Catalogue population file gives GTEx (v8, 838 donors) as 705 EUR, 82 AFR, 3 SAS, 10 EAS and 38 unassigned. That is a v8 proxy; v7 is a subset of these donors. US donors.
- Genotyping platform: not stated in the paper; not checked.

**(b) eQTL Catalogue, 21 datasets, gene-expression level.**
- The quantification method is not stated. The labels match "ge" datasets.
- The paper calls them "blood-related tissues/cell types", but one is microglia.
- Tissue labels in Table S2: alasoo_2018.macrophage_naive, blueprint.monocyte, blueprint.neutrophil, cap.lcl_naive, gencord.lcl, geuvadis.lcl, nedelec_2016.macrophage_naive, quach_2016.monocyte_naive, eleven schmiedel_2018.* (b-cell_naive, monocyte_naive, monocyte_cd16_naive, nk-cell_naive, tfh_memory, th1-17_memory, th17_memory, th1_memory, th2_memory, treg_memory, treg_naive), twinsuk.lcl and young_2019.microglia_naive.
- Release used: not stated (2020/21, coordinates hg38, lifted to hg19 by the authors).
- Sample sizes from the current eQTL Catalogue metadata (dataset_metadata_r6.tsv on GitHub), which may differ from the release used:
  - Alasoo 84; BLUEPRINT monocyte 191, neutrophil 196; CAP LCL 148; GENCORD LCL 190; GEUVADIS LCL 445; Nedelec macrophage 163; Quach monocyte 200; Schmiedel 82–91 each; TwinsUK LCL 418; Young microglia 104.
- Ancestry from `population_assignments.tsv`, by study:
  - mostly European: Alasoo 83/84 EUR; BLUEPRINT 197/197 EUR; GENCORD 192/196; TwinsUK 432/433; Young 96/104;
  - mixed: GEUVADIS 358 EUR + 87 AFR; Nedelec 96 EUR / 52 AFR / 20 unassigned; Quach 100 EUR / 100 AFR; CAP 100 EUR / 45 AFR; Schmiedel 48 EUR / 3 AFR / 3 SAS / 20 EAS / 17 unassigned.
- Current location: `https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS…/QTD…/QTD….all.tsv.gz` (tabix-indexed, hg38). Example: QTD000001 (Alasoo macrophage naive) is 2.0 GB; HTTP 200; header read.
  - Columns: `molecular_trait_id chromosome position ref alt variant ma_samples maf pvalue beta se type ac an r2 molecular_trait_object_id gene_id median_tpm rsid`.
  - So beta, SE, ref/alt and allele count per variant are present: AF = ac/an and N = an/2.
- The legacy release layout the paper would have used (`/pub/databases/spot/eQTL/csv/`) no longer exists at the FTP root. Only `sumstats/`, `susie/`, `imported/`, `r8/` and similar remain. Exact reproduction of the eQTL Catalogue part therefore needs the reprocessed datasets.

Only full summary statistics were used. The paper does not depend on significant-only or lead-only files.

## 8. INTERVAL
Yes, on the GWAS side only. The r5 contributing-study lists show INTERVAL_EUR (838 cases / 40,994 controls, "UK Blood Donors Cohort INTERVAL") in all four C2 meta-analyses:
- C2_ALL_eur_leave_23andme;
- C2_ALL_eur_leave_ukbb_23andme;
- C2_ALL_leave_23andme;
- C2_ALL_leave_UKBB_23andme.

INTERVAL is not in A2, B1 or B2. That is about 2.6% of the C2 European sample. No QTL dataset is from INTERVAL. The paper's own LD source is 1000 Genomes via LDlinkR (plots only).

## 9. LD fit
**European-only HGI analyses: good, but not British-only.**
- They pool UK Biobank (in the non-`leave_ukbb` versions), INTERVAL (C2 only), Generation Scotland, Genomics England and others with many continental cohorts and US cohorts.
- FinnGen (Finnish) is a large part of the total N. In A2_ALL_eur_leave_ukbb it is 63% of N, though only 1.6% of cases. In B2_ALL_eur_leave_ukbb it is 27% of N.

**Multi-ethnic `ALL_leave_*` analyses (8 of 16): poor fit.**
- 16–30% of cases are non-European.
- In B2_ALL_leave_UKBB, 12.8% of cases are East Asian.
- The FOXP4 colocalisation (6p21.1) exists only in multi-ethnic GWAS. Its lead variant rs1886814 has "gnomAD allele frequency = 2.4%" in Europeans vs 37.3% in East Asians, per the paper.

**QTL side:**
- GTEx v7 is mostly European American (about 84% EUR in v8): reasonable.
- TwinsUK, BLUEPRINT, Alasoo/HipSci and GENCORD: very good to good.
- GEUVADIS (20% AFR), CAP (30% AFR), Nedelec (31% AFR), Quach (50% AFR) and Schmiedel/DICE (about 47% non-EUR, 22% EAS): poor.

**Worst-fitting data sets:**
- GWAS: COVID19_HGI_B2_ALL_leave_UKBB_23andme (the multi-ethnic B2 meta-analyses; about 30% non-European cases).
- QTL: quach_2016.monocyte_naive (half African ancestry), then schmiedel_2018.*.

**Restriction.** A rerun restricted to the 8 European-only GWAS × 48 GTEx tissues covers 193,448 tests and 224 colocalisations at 10 loci. That subset has an acceptable fit.

## 10. Published results we could compare against
All supplementary files are CSV, with no sheets. PMC lists only mmc1–mmc4 and there is no Document S1.

**mmc2.csv = Table S2.** "Colocalization between GWAS signals and eQTLs in 62 tissues at each of the 23 genome-wide significant loci". This is the full grid.
- Size: 137,997,572 bytes; 519,137 lines (519,136 data rows).
- Columns:
  - `Locus` (chr_start_end, GRCh37);
  - `Gene ID` (versioned GENCODE v19 Ensembl ID);
  - `Gene name`;
  - `Tissue` (GTEx tissue name or eQTL Catalogue study.group);
  - `GWAS study` (full HGI file stem);
  - `SNP id (chromosome, position, reference, alternative)`. Per the caption, "the variant with the highest posterior probability of being causal", i.e. the top SNP.PP.H4, not the GWAS or eQTL lead;
  - `p-value (eQTL)` and `p-value (GWAS)` of that SNP;
  - `Tested SNPs (N)`;
  - `PP-H0` to `PP-H4`;
  - `PP (lead SNP)`.
- So PP.H0–H4, the number of SNPs and identifiers for both traits are present for every pair. No region per pair is given beyond the locus. No eQTL or GWAS lead variant or minimum p-value is given.

**Is every tested pair listed? Yes, on all evidence:**
- PP.H4 runs from 4.8e-58 to 1.0, with median 0.011.
- Only 621 of 518,556 rows have PP.H4 > 0.9.
- Every locus–gene–dataset combination appears with all 16 GWAS (no partial sets).
- 692 genes as stated in Methods; 69 datasets = 48 + 21 as stated; 16 GWAS.
- The paper never gives a total test count to compare against.

**Caveats:**
1. **24 loci, not 23.** 7_35938709_36938709 (19 genes, GTEx only, 6,352 rows, max PP.H4 = 0.771) is in Table S2 but not in Table S1. Its best GWAS p in Table S2 is 5.7e-8, for B2_ALL_leave_UKBB. The preprint reported 24 loci, so this is probably a leftover. That is an inference; the paper does not explain it.
2. **Blank rows.** 580 rows have blank PP columns (field 3).
3. **Missing combinations.** Gene × dataset combinations missing from the file cannot be confirmed as "not tested" rather than "dropped". The file nonetheless holds every combination for which eQTL data existed in the authors' extraction.
4. **Uneven eQTL Catalogue coverage.** Loci 5_91295333, 11_97265524 and 7_35938709 have no eQTL Catalogue rows at all. 11_97265524 has a single gene (RP11-379J13.2) in Testis only, so 16 rows.

**Other tables:**
- mmc3.csv = Table S3: 20 rows, the best pair per colocalising gene. PP.H0–H4, top SNP with rsID, eQTL and GWAS p-values and betas, SNP PPA and 99% credible-set size. Values match Table S2 exactly (checked for all 20).
- mmc4.csv = Table S4: 76,879 rows. Per-SNP PPA, cumulative PPA and credible-set flag for the 20 fine-mapped pairs. Row counts equal Table S2's "Tested SNPs" for 19 of 20; the OAS3 rows (2,141) look like a run with a different GWAS than the Table S3 pair, which had 2,258 SNPs.
  - Caution: the `Gene ID` and `Gene name` columns are swapped (names under "Gene ID").
  - The `Phenotype` column gives only A2/B1/B2/C2, not which of the four meta-analyses.
- mmc1.csv = Table S1: 23 loci, with the lead p-value and effect size in each of the 16 meta-analyses.

## 11. Code
Not public. The paper says: "This paper does not have original code to report. Any additional information required to reanalyze the data reported in this paper is available from the lead contact upon request."

Searches found nothing:
- GitHub API repository search ("covid coloc user:frazer-lab", "covid user:mdantonio", "covid19 eqtl colocalization dantonio");
- the frazer-lab organisation's 10 public repositories;
- a web search.

So the coloc step cannot be checked in code. The coloc input settings (MAF source, `type`, `s`, N for eQTL) remain unknown.

## 12. What a rerun would need, step by step
1. **GWAS.** Download the 16 HGI r5 `*.b37.txt.gz` files (4.3 GB in total), or only the 8 `ALL_eur_*` files (about 2.2 GB). Alternatively, use the tabix-indexed GRCh38 files and query only the 24 loci.
   - Columns are complete for COJO: beta, SE, ALT = effect allele, AF, N.
   - Case/control totals per file must be taken from the r5 page minus 23andMe (field 6).
   - Note: the GRCh37 files are liftovers re-uploaded in 2023. They may not be byte-identical to the January 2021 versions the authors used.
2. **GTEx v7.** Get allpairs for 48 tissues (3.6–6.1 GB each, about 201 GB in total, not indexed). They must be streamed and filtered to the 692 genes and 24 loci.
   - Only MAF is given, not ALT frequency, and there is no per-variant N.
   - ALT frequency must be inferred from a reference (for example INTERVAL) or from ma_count relative to 2N. N per tissue comes from the covariate files (done above).
3. **eQTL Catalogue.** The 21 datasets are on the FTP as tabix-indexed hg38 `QTD*.all.tsv.gz` (about 2 GB each), so region queries are possible.
   - The exact release the authors used is no longer at its old path, and the current datasets are reprocessed.
   - Expect differences from Table S2 for these 132,240 rows. Lift over to hg19 or work in hg38.
4. **Regions.** Rebuild them as: Table S1 locus (or Table S2 for the 24th locus) ∩ gene cis window ∩ SNPs present in both files. Check the SNP count against Table S2 `Tested SNPs (N)`, which is the best handle for getting the matching right.
5. **Ordinary coloc.** Run coloc.abf with p1 = p2 = 1e-4 and p12 = 1e-5 using p-values, then calibrate against Table S2. Because the MAF source, eQTL N, `type` and `s` are not stated, try GWAS `all_meta_AF` vs GTEx `maf`, and `type = "cc"` with s from the totals vs `"quant"`. Pick the setting that reproduces the published PPs. A beta/SE-based run will differ.
6. **PWCoCo.** Run it with the INTERVAL LD reference on European-only GWAS × GTEx (and the European eQTL Catalogue sets).
7. **Expected harmonisation issues:**
   - indels such as the ABO rs8176719 T/TC;
   - allele orientation between GTEx b37 ref/alt and HGI REF/ALT;
   - MHC density (up to 12,357 SNPs per pair);
   - the 17q21 inversion region (H1/H2 haplotypes);
   - eQTL Catalogue liftOver;
   - the six MHC genes with near-empty SNP sets.
8. **No application needed:** all sources are open access.

## 13. Verdict for our purpose
**good.** The judgement holds for the European-only GWAS × GTEx v7 subset. The all-ancestry half and the eQTL Catalogue half carry the caveats below.

**For:**
1. A complete, unfiltered grid of 518,556 ordinary-coloc results: PP.H0–H4 and the number of SNPs for every gene × dataset × GWAS test, PP.H4 down to 1e-58. Both gains and losses can be counted exactly, test by test.
2. Both sides are public and open. HGI files have beta, SE, effect allele, AF and N per variant, so COJO is feasible. GTEx v7 allpairs cover all tested variants with slope and SE. Priors are given as numbers, the window rule is explicit and checkable against SNP counts, and the build is GRCh37.
3. There are clear multi-signal candidates where conditioning could change the answer:
   - 27,913 tests with PP.H3 > 0.8;
   - the strongest locus (3p21.31, p = 5e-62) has no colocalisation (max PP.H4 0.88);
   - the 21q22 and 17q21 loci have several genes or signals discussed by the authors.

   European-only GWAS exist for every phenotype, and INTERVAL is a contributor to C2.

**Against:**
1. **Small and redundant.** Only 24 loci (11 with colocalisations). The 16 GWAS are four phenotypes × four overlapping cohort selections, so the 519k tests are highly correlated. Hits are dominated by two loci (21q22: 228 hits; ABO: 177), and the GWAS have very low case fractions.
2. **Inputs underspecified, no code.** Coloc was run on p-values with unstated MAF source, eQTL N and case fraction. Exact reproduction needs calibration, and a beta/SE-based PWCoCo comparison is not like-for-like without care.
3. **Ancestry and data mismatch.** Half the GWAS are multi-ethnic (16–30% non-European cases; FOXP4 is an East Asian–driven signal). The European-only GWAS carry large Finnish and US components. Several eQTL Catalogue sets are mixed ancestry, and the eQTL Catalogue release used is no longer online. GTEx v7 allpairs is about 200 GB and is outdated relative to v8.

**What could make the comparison unfair or uninteresting:** few independent loci; near-duplicate GWAS inflating counts; and LD mismatch if the multi-ethnic GWAS or the African/Asian-rich eQTL sets are included. A fair comparison restricts to European-only GWAS × GTEx (and the European eQTL Catalogue sets) and counts at the locus–gene–tissue level rather than per GWAS row.

## 14. What I could not check
- **medRxiv preprint full text:** medRxiv returned HTTP 403 to automated fetching, and Europe PMC has no full-text XML for PPR338592. I saw only the preprint abstract (via the Europe PMC API). So I could not confirm what the 24th locus was or whether the preprint's methods give the coloc inputs.
- **Cell Reports article page** (cell.com) returned HTTP 403. The supplement list is from the PMC XML: mmc1–mmc4 only, all read in full (mmc2 and mmc4 computed on the original files).
- **Coloc inputs:** coloc version, MAF source, eQTL N, `type` and `s` for the GWAS, and the variant-matching rule are not stated anywhere in the paper or supplements, and there is no code.
- **eQTL Catalogue release** used by the authors and its sample sizes at that time: not stated, and the legacy FTP layout is gone. Sample sizes above are from current metadata (r6).
- **GTEx v7 donor ancestry:** not in the paper. I used the eQTL Catalogue's GTEx (v8) population table as a proxy.
- **The 61 vs 62 tissue difference** and the missing eQTL Catalogue data at three loci could not be explained from the files.
- **23andMe:** I estimated file sample sizes by removing the 23andMe rows from the r5 page lists. I did not download full files to check the maximum `all_meta_sample_N`.
- **Not inspected:** figures (images) and the GTEx allpairs files beyond the first lines (by design).
- **No instruction-like text** was found in the paper, supplements or web pages.

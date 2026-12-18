*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P3260. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P3260: deep read

## 1. Citation
- Authors (13): Jeremy Schwartzentruber (first), Sarah Cooper, Jimmy Z. Liu, Inigo Barrio-Hernandez, Erica Bello, Natsuhiko Kumasaka, Adam M. H. Young, Robin J. M. Franklin, Toby Johnson, Karol Estrada, Daniel J. Gaffney, Pedro Beltrao, Andrew Bassett (last).
- Title: "Genome-wide meta-analysis, fine-mapping, and integrative prioritization implicate new Alzheimer's disease risk genes"
- Journal: Nature Genetics 53(3): 392-402, 2021 (epub 15 Feb 2021).
- DOI: 10.1038/s41588-020-00776-w. PMCID: PMC7610386 (Europe PMC author manuscript EMS118040). PMID: 33589840.
- Preprint: medRxiv 10.1101/2020.01.22.20018424 (cited in the GWAS Catalog README).

## 2. One-paragraph summary
The authors meta-analysed the Kunkle et al. 2019 stage-1 AD GWAS (21,982 cases, 41,944 controls) with a UK Biobank GWAX for family history of AD: 53,042 diagnosed or proxy cases and 355,900 controls, analysed with BOLT-LMM and converted to the log-OR scale. The meta-analysis gave 34 genome-wide loci plus 3 sub-threshold loci (37 in all).

They then ran:
- GCTA-COJO to find independent signals, using 10,000 UK Biobank individuals as the LD reference;
- three fine-mapping methods (WTCCC single-variant fine-mapping per conditional signal, FINEMAP, PAINTOR);
- colocalisation with eQTLs;
- network propagation, expression enrichment, and a combined gene-prioritisation score.

Colocalisation is one of the five evidence lines in the gene score: colocScore = max(0, maxH4 − 0.9). It also feeds the choice of network seed genes ("coloc gene" = H4 ≥ 0.8). The coloc design:
- 36 loci (APOE excluded) were tested against 109 eQTL datasets: Young primary microglia, the Sieberts brain-cortex meta-analysis, ROSMAP xQTL, 57 eQTL Catalogue datasets and 49 GTEx v8 tissues.
- Every FDR-5% eGene whose lead variant lies within 500 kb of the GWAS lead was tested.
- In the supplement, but not mentioned in the main text, 7 histone-QTL datasets were also tested.
- Coloc was run once on the marginal ("all") GWAS signal and, at the loci with several GCTA signals, again on each conditionally independent GWAS signal (`cond_1`, `cond_2`).

Both result sets are listed test by test in Supplementary Table 6.

## 3. The colocalisation analysis that was run
There are two analyses. Both appear in Supplementary Table 6 (sheet `6-QTL colocalisations`, column `signal`).

### 3A. Ordinary coloc on the marginal GWAS signal (`signal = all`): the largest analysis
- **Software:**
  - Methods: "We used the coloc package19 with default priors". Ref. 19 is Giambartolomei 2014.
  - Code `src/coloc/qtlColoc.R` calls `coloc::coloc.abf(dataset1, dataset2, p1, p2, p12)`.
  - coloc version: not stated in the paper, the supplement or the code (no version pin; R `library(coloc)` only).
- **One-variant version stated explicitly?** There is no sentence in Methods that names the single-causal-variant assumption. The Results name the limitation (quoted in field 5). The function is `coloc.abf` on marginal statistics.
- **Priors:**
  - Paper: "default priors".
  - Code: explicitly `--p1 1e-4 --p2 1e-4 --p12 1e-5` in every call in `src/coloc/run_coloc.sh`, which are also the option defaults in `qtlColoc.R`.
  - So p1 = p2 = 1e-4 and p12 = 1e-5.
- **Region definition:**
  - Methods: "colocalization tests between GWAS and eQTLs having lead variants within 500 kb of each other, and passed to coloc all variants within 200 kb of each lead variant".
  - Code (`--overlap_dist 5e5 --window 2e5`):
    - QTL window = QTL lead ± 200 kb, extended to reach the GWAS lead.
    - GWAS window = [min(GWAS lead, QTL lead) − 200 kb, max(...) + 200 kb].
    - Coloc uses the variants present in both windows.
  - The GWAS lead is the locus lead from `coloc/AD.signals.for_coloc.txt` (37 loci incl. APOE; APOE dropped afterwards).
  - Number of SNPs per test (eQTL, `all`): median 1,816, range 186 to 15,154 (column `Num snps`).
- **Which pairs were tested:**
  - Every QTL feature that is significant at FDR 5% (re-called uniformly by the authors: Bonferroni over the variants tested for the gene on the lead p, then Benjamini-Hochberg across genes), whose lead variant is < 500 kb from the GWAS lead (`getColocPairs`).
  - For eQTL Catalogue datasets, the eGene calling was redone on variants within ±500 kb of the TSS only (`process_eqtl_catalogue_ge.sh`).
  - No pre-selection by MR/SMR/TWAS, and no GWAS p-value filter beyond the loci themselves.
  - Checked in the table: max |QTL lead − GWAS lead| = 499,950 bp; max `qtl_pval` = 0.0028 (this is the min p in the window, not the eGene test).
  - For microarray eQTL Catalogue datasets (CEDAR, Fairfax), multiple probes per gene were collapsed to the probe with the highest H4 (`annotate.coloc.R`: `arrange(desc(PP.H4)) %>% filter(!duplicated(paste(feature, dataset_short)))`).
  - Failed coloc runs (NA) were dropped.
- **Inputs to coloc (from `qtlColoc.R` and `AD_finemap_master.sh`):**
  - QTL side: `pvalues` + `MAF` + `N` (sample size per dataset from a sizes file), `type = "quant"`, no beta/SE.
    - N for xQTL is passed as 194 in `run_coloc.sh`, although Suppl. Table 4 says 411.
    - The eQTL Catalogue and GTEx N come from `qtl_data/eqtl_catalogue_datasets.tsv` and `gtex_tissues.sizes.txt`, which are not in the repository.
  - GWAS side: `beta = META_BETA` (log OR), `varbeta = META_SE^2`, `type = "cc"`, `s = 0.2` (hard-coded). MAF is passed empty (the coloc GWAS file writes "" for MAF).
    - The column mapping $F[11..13] = META_BETA/SE/P is confirmed by the header comment in `src/get_gcta_input.py`.
    - It is also confirmed by the table: `gwas_pval` of every `all` row equals the meta-analysis lead P in sheet 1 (e.g. BIN1 1.1e-54).
    - `s` has no role in coloc's ABF when beta/varbeta are supplied (coloc behaviour, not stated by the authors).
- **Threshold:**
  - Results: "391 colocalizations with at least 80% probability" → PP.H4 ≥ 0.8.
  - Gene score: maxH4 > 0.9.
  - Network seed genes: "colocalisation score >= 0.8".
  - Figure 2 counts datasets with H4 > 0.8.
  - No H4/(H3+H4) rule. The ratio is only printed on plots.
- **Build and matching:**
  - Build GRCh37; GRCh38 QTL data (GTEx, eQTL Catalogue, microglia) were lifted to GRCh37 with CrossMap.
  - Variants were matched by chr:pos for eQTL Catalogue and GTEx (`--match_snps_by_chrpos T`) and by rsID for xQTL, brain meta and microglia.
  - No allele check.
- **MHC:** the HLA locus (lead rs36096565, chr6:32,560,025) was included like any other locus (1,762 rows). APOE was excluded from the supplementary table: README, "The APOE region was excluded since GWAS p values were too low for reliable coloc".

### 3B. Coloc on conditionally independent GWAS signals (`signal = cond_1`, `cond_2`)
- **Methods:** "We also ran coloc using P-values for each conditionally independent GWAS signal, obtained with GCTA as described above."
- **Results:** "we performed colocalizations separately for each conditionally independent AD signal ... as well as for the combined AD signal at each locus."
- **Conditioning:**
  - GCTA v1.92.1 `--cojo-cond` (`src/run_gcta_conditional.py`): for each independent SNP, condition on all other independent SNPs at the locus.
  - LD from 10,000 random UK Biobank individuals.
  - SNPs within locus start/stop ± 500 kb, after filtering INFO ≥ 0.85, Cochran-Q HET_P ≥ 0.001, MAF ≥ 0.1%, and presence in the UKB LD sample (`get_gcta_input.py`).
  - GCTA N = 21,982 + 41,944 + (54,939 + 898)/4 + 355,900/4 ≈ 166,860.
- **Only the GWAS side is conditioned.** The QTL side stays marginal (p-values), and the pair-selection and window rules are the same as in 3A, centred on the conditional signal's lead SNP.
- **What coloc actually receives:** despite "using P-values", the code builds the conditional GWAS files with `META_BETA = bC`, `META_SE = bC_se`, `META_P = pC` and `MAF = freq` (GCTA columns). Because beta is non-missing, `colocQtlGWAS` uses beta/varbeta. Priors are the same.
- **Loci (from the table):** 10 loci have `cond_1` and `cond_2`: ABCA7, ACE, ADAM10, APP-ADAMTS1, BIN1, EPHA1, NCK2, PLCG2, PTK2B-CLU, TREM2.
- **Problems found in the conditional set:**
  - I matched each `cond_*` row's `gwas_pval` (the minimum GWAS p in the window) to the GCTA conditional P (`gcta pCond`, sheet 8) of the labelled SNP.
  - Consistent for NCK2, BIN1, EPHA1, PTK2B-CLU, ADAM10, ACE and ABCA7 (both signals), and for TREM2 `cond_1`.
  - **TREM2 `cond_2`:** labelled rs114812713 (41,034,000), but every row has gwas_pval 6.91e-10. That is the pCond of rs3857580, the third signal. The master script builds the `cond_signals_2` file from `TREM2.cond.out.rs3857580`. So the coloc used the third signal's conditional statistics, with windows centred on the second signal's position. The second signal itself (pCond 3.8e-07) was never tested, and the paper's "three signals" at TREM2 have only two conditional runs.
  - **APP-ADAMTS1:** swapped.
    - `cond_1` is labelled rs2830489 (28,148,191) but holds rs4817090's conditional statistics (the script's primary file is `APP-ADAMTS1.cond.out.rs4817090`; the minimum p of 1.08e-07 = pCond of rs4817090 appears in only 2 rows).
    - `cond_2` is labelled rs4817090 (27,534,261) but holds rs2830489's (3.33e-08 appears in 15 of 141 rows).
    - The two SNPs are about 614 kb apart, so most windows miss the signal. In most rows the window minimum p is 3e-4 to 2e-3. These tests are largely meaningless.
  - **PLCG2:** the table has a conditional run (`cond_1` p 1.22e-07; `cond_2` = rs72824905, p 1.43e-05). Yet Suppl. Table 1, Suppl. Table 8 (`locus nSnps` = 1, no pCond) and the public code all treat PLCG2 as a single-signal locus. Its conditional inputs cannot be reproduced from the repository.
  - The text's "9 loci had two independent signals, while the TREM2 locus had three" only adds up if PLCG2 is counted (Suppl. Table 1 has 8 two-signal loci + TREM2).

## 4. Numbers
**Paper:**
- "Across the 36 loci, we found 391 colocalizations with at least 80% probability of a shared causal variant between AD and eQTL, representing 80 distinct genes at 27 loci (Supplementary Tables 5 and 6)."
- The total number of tests is not stated in the text.

**Derived from Suppl. Table 6 (original xlsx, all 24,872 data rows):**

| | eQTL (109 datasets) | histone QTL (7 datasets) | total |
|---|---|---|---|
| `all` tests | 14,717 | 1,904 | 16,621 |
| `cond_1` tests | 3,681 | 511 | 4,192 |
| `cond_2` tests | 3,536 | 523 | 4,059 |
| all rows | 21,934 | 2,938 | 24,872 |

- 36 loci, 116 datasets, 988 distinct eQTL features in `all` (1,003 over all signals).
- Of the 14,717 `all` eQTL tests, 3,681 are at the 10 multi-signal loci and 11,036 at the other 26 loci.

**Colocalisations (PP.H4 ≥ 0.8):**
- eQTL, `all` only: 369 tests, 80 genes, 28 loci. The 80 genes match the paper; the 369 tests and 28 loci do not.
- eQTL, any signal, distinct locus × gene × dataset: 417 pairs, 84 genes, 28 loci.
- eQTL, max over signals deduplicated by dataset × gene (the figure-2 script logic): 415.
- eQTL + histone, any signal, rows: 538.
- I could not reproduce "391 / 80 genes / 27 loci" exactly under any of ~50 definitions tried (signal subsets, ≥ vs >, dedup levels, rounding). The figure may come from an earlier run.
- Distribution of `all` eQTL tests: 12,991 have H4 < 0.1 and 9,963 have PP.H3 ≥ 0.8 (median H4 0.0022), so most tests are clear non-colocalisations.

### Ordinary vs conditional: gained and lost (computed by me from Suppl. Table 6)
**Unit and definitions:**
- Unit = locus × QTL feature × dataset, at the 10 loci with conditional runs, eQTL datasets only.
- Ordinary = H4 of `all`.
- Conditional = max(H4 of `cond_1`, `cond_2`).
- Threshold = the authors' H4 ≥ 0.8.

**Pairs tested:**
- 3,772 pairs: 3,681 tested in both analyses, plus 91 tested only conditionally (genes within 500 kb of a secondary lead but not of the locus lead).
- Every pair tested ordinarily was also tested conditionally.

| locus | pairs (`all`) | ordinary coloc | conditional coloc | gained | lost |
|---|---|---|---|---|---|
| ABCA7 | 1,291 | 3 | 1 | 0 | 2 |
| ACE | 469 | 23 | 23 | 0 | 0 |
| ADAM10 | 225 | 4 | 5 | 2 | 1 |
| APP-ADAMTS1 | 32 | 0 | 0 | 0 | 0 |
| BIN1 | 431 | 3 | 24 | 21 | 0 |
| EPHA1 | 285 | 28 | 12 | 3 | 19 |
| NCK2 | 163 | 0 | 0 | 0 | 0 |
| PLCG2 | 199 | 7 | 7 | 0 | 0 |
| PTK2B-CLU | 377 | 3 | 19 | 16 | 0 |
| TREM2 | 209 | 1 | 7 | 6 | 0 |
| **total** | **3,681** | **72** | **98** | **48** | **22** |

**Overall:**
- 50 pairs colocalise in both analyses.
- None of the 91 pairs tested only conditionally colocalised.
- Gains come almost entirely from `cond_2` (47 of 48).
- 45 of the 48 gained pairs had ordinary H4 < 0.1, so they are genuinely new secondary-signal colocalisations:
  - BIN1 with the BIN1 eQTL for rs7584040 in 21 datasets;
  - PTK2B with rs73223431 in 16 datasets;
  - TREM2/TREM1 at TREM2 in 6 datasets (see the labelling caveat in 3B);
  - ALDH1A2 and LIPC in GTEx liver at ADAM10.
- 20 of the 22 losses still have conditional H4 of 0.5-0.8. These are mostly EPHA1, where the evidence splits between two close signals (rs12703526 and rs10265814, 14 kb apart). The two hard losses (conditional H4 < 0.1) are ABCA7 in GTEx muscle and GRIN3B in BrainSeq at ABCA7.

**By signal:**
- `cond_1` vs `all` (3,681 pairs): 72 → 42, gained 1, lost 31.
- `cond_2` vs `all` (3,445 pairs tested in both): 9 shared, 47 gained, 63 lost.

**Gene level (locus × gene, ≥ 0.8):**
- Ordinary 19, conditional 21.
- New genes: PTK2B, TREM1, ALDH1A2, LIPC.
- Lost genes: GRIN3B (ABCA7 locus) and ADAM10 (all H4 0.800 vs cond_1 0.787, borderline).

**Sensitivity:**
- At H4 ≥ 0.9: 64 → 78, gained 36, lost 22.
- At > 0.8: identical to ≥ 0.8.
- Including histone QTLs: 93 → 119, gained 51, lost 25.
- Restricted to the 7 internally consistent loci (excluding APP-ADAMTS1, PLCG2, TREM2): 64 → 84, gained 42, lost 22.

**Study-wide:** replacing the ordinary results at the 10 loci with conditional ones gives 369 − 72 + 98 = 395 eQTL colocalisations (union 417).

Scripts: (a scratch folder that is not kept) (and `s6*.py`, `s56*.py` in the same folder).

## 5. Did the authors already go beyond one variant?
**Yes, partly:** conditional analysis on the GWAS side only (GCTA-COJO `--cojo-cond`, UKB 10k LD), then coloc.abf per conditional signal at the 10 multi-signal loci (field 3B). Results for the 10 loci are in field 4: 72 → 98 colocalisations, 48 gained, 22 lost. Among the eQTL datasets, the QTL side was never conditioned.
- The GTEx "independent" eQTL files were not used.
- No coloc.susie, SuSiE, eCAVIAR, PWCoCo, fastENLOC or masking.
- FINEMAP, PAINTOR and WTCCC fine-mapping were used for GWAS variant prioritisation only, not in the coloc.

**Quotes naming the limitation (Results):**
> "A possible reason is that colocalization analyses can have low sensitivity to detect shared causal variants between traits, which could occur for a number of reasons. First, when a locus has multiple causal variants, and not all causal effects are shared between the two studies, colocalization may not be detected19. [...] Third, differences in LD patterns between studies can reduce the likelihood of a positive colocalization. [...] To mitigate the first effect, we performed colocalizations separately for each conditionally independent AD signal, to model the case where not all causal variants are shared, as well as for the combined AD signal at each locus."

**Discussion:** "absence of colocalization provides only weak evidence for lack of an effect in a given tissue type, whereas positive colocalization provides strong support for a shared genetic effect."

**How the results were used:**
- Figure 2 shows separate conditional-signal scores for BIN1, EPHA1 and PTK2B-CLU.
- The gene score uses the maximum H4 over all signals and datasets (`get_coloc_score.R`, `merge_gene_evidence.Rmd`).
- PTK2B, named in the text as a coloc-implicated gene, colocalises only in the conditional run.

## 6. GWAS side
**AD meta-analysis (the only GWAS used in coloc):**
- Kunkle et al. 2019 IGAP stage 1: 21,982 cases / 41,944 controls.
- UK Biobank GWAX: white British + other white European; 898 AD cases + 52,791 proxy cases = 53,042 affected, 355,900 controls; BOLT-LMM; converted to log OR and multiplied by 1.897.
- Fixed-effect IVW meta-analysis over 10,687,126 variants, GRCh37.
- Ancestry: European. The paper states this for UKB. For Kunkle it is not stated in this paper; the GWAS Catalog metadata says "European".
- GWAS Catalog sample_size: 472,868.

**Where (verified):** GWAS Catalog GCST90012877
- FTP: https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90012001-GCST90013000/GCST90012877/
- `GCST90012877_buildGRCh37.tsv.gz`, 812 MB; harmonised GRCh38 version 577 MB.
- I read the README and metadata and the first lines (byte-range request). Columns: `variant_id p_value chromosome base_pair_location effect_allele other_allele effect_allele_frequency beta standard_error SNP_ID GWAS_BETA GWAS_SE GWAS_P GWAX_UKBB_BETA GWAX_UKBB_SE GWAX_UKBB_P DIRECT I2 HET_P INFO`.
- It carries beta, SE, effect and other allele, EAF and INFO; per-study betas/SEs are also included.
- No per-variant N.
- The first-row values are internally consistent (beta 0.0127, SE 0.0203, p 0.53).
- The README describes "Only one of any pair of first-degree relatives was included", matching the code's `..._exclude_firsts_v5` file. I did not check variant by variant that it is the identical file.

**UKB GWAX alone:** GCST90012878 (1.1 GB, BOLT-LMM linear-scale beta/SE, EAF, INFO; N 408,942). It was not used directly in coloc.

## 7. Molecular side
Suppl. Table 4 (sheet `4-QTL datasets`, 109 rows) and the code give the following. Ancestry of the QTL cohorts is not stated in the paper, the supplement or Suppl. Table 4. The eQTL Catalogue "Studies" page does not list it either.

1. **Young et al. primary microglia** (eQTL; 93 donors from brain surgery; RNA-seq, RASQUAL `--no-posterior-update`; GRCh38).
   - EGA EGAD00001005736. EGA metadata API: "access_type": "controlled".
   - Not openly available.
2. **Sieberts et al. brain cortex eQTL meta-analysis** (N 1,433). The file name gives ROSMAP, CMC, HBCC, Mayo.
   - Synapse syn16984815. The REST API shows the file `Cortex_MetaAnalysis_ROSMAP_CMC_HBCC_Mayo_cis_eQTL_release.csv`, with a Terms-of-Use access requirement (AD Knowledge Portal); download needs a Synapse login. I did not log in, so the columns are not verified.
   - The code uses p (col 8), beta (col 10) and allele frequency (col 13); an SE column is not used.
3. **ROSMAP xQTL** (Ng et al. 2017, DLPFC; Suppl. Table 4 N 411; coloc N passed = 194; GRCh37).
   - Code downloads `eQTLs_all` and `haQTLs_all` plus a MAF file from `mostafavilab.stat.ubc.ca` (xQTL Serve). That host does not resolve today (NXDOMAIN). A FILER mirror link redirected to the FILER home page, so it could not be verified.
   - The files carry Spearman rho and p, not beta/SE.
   - In the table it is named "Brain ROSMAP eQTL". "Brain ROSMAP H3K27ac" is the xQTL haQTL set.
4. **57 eQTL Catalogue datasets:**
   - Alasoo ×4, BLUEPRINT ×3, BrainSeq, CEDAR ×9 (microarray), Fairfax 2012/2014 ×4 (microarray), GENCORD ×3, GEUVADIS, HipSci, Lepik 2017, Nedelec 2016 ×3, Quach 2016 ×5, ROSMAP, Schmiedel 2018 ×15, Schwartzentruber 2018, TwinsUK ×4, van de Bunt 2015.
   - The authors used a pre-release ("v0.1") taken from a private EBI FTP area. It is not publicly available.
   - Today all 57 map to current dataset IDs (QTD000001 to QTD000554) in `dataset_metadata_r7.tsv`, but the per-dataset N in the current release often differs from Suppl. Table 4. For example, CEDAR is listed as 322 for every tissue; r7 gives 180 to 290. TwinsUK blood: 433 vs 195.
   - Verified: the folder `sumstats/QTS000002/QTD000021/` holds `QTD000021.all.tsv.gz` (2.8 GB, tabix-indexed). Header: `molecular_trait_id chromosome position ref alt variant ma_samples maf pvalue beta se type ac an r2 molecular_trait_object_id gene_id median_tpm rsid`. So all variants, beta, SE, MAF and N (an/2) are available, in GRCh38.
5. **GTEx v8, 49 tissues** (Suppl. Table 4 gives full-cohort N, e.g. whole blood 670).
   - The code uses `GTEx_Analysis_v8_EUR_eQTL_all_associations_csv` (European-American subjects only; columns `phenotype_id, variant_id, tss_distance, maf, ma_samples, ma_count, pval_nominal, slope, slope_se`; GRCh38).
   - The GTEx portal file list (API) says the full EUR summary statistics are in the Google bucket "gtex-resources". An anonymous listing of that bucket returned 404 "The specified bucket does not exist", so I could not verify that the EUR files are still available.
   - All-ancestry GTEx v8 all-association files are available, verified as listings: eQTL Catalogue `imported/GTEx_V8/ge/<tissue>.tsv.gz`, 3.3 to 3.6 GB each with .tbi, plus the Catalogue's own GTEx reprocessing (QTS000015).
   - The GTEx N passed to coloc (`gtex_tissues.sizes.txt`) is not in the repository.
6. **Histone QTLs** (sheet 6 only; not in the main text or Suppl. Table 4):
   - Blueprint monocyte, neutrophil and T-cell H3K27ac and H3K4me1 (6 sets), plus ROSMAP H3K27ac (xQTL haQTL).
   - The source of the Blueprint histone QTL summary statistics is not stated in the paper, the supplement or the code. `annotate.coloc.R` only reads the output files.

**QTL lead positions:** in all cases only FDR-5% eGenes were tested, but coloc used all variants in the window for those eGenes.

## 8. INTERVAL
No dataset is stated to come from INTERVAL. The GWAS is IGAP plus UK Biobank. The LD reference for GCTA is UK Biobank (10,000 random individuals; needs a UKB application). None of the QTL datasets is described as INTERVAL in the paper or Suppl. Table 4. I looked in the full text (grep "INTERVAL"), Suppl. Table 4 and the code.

## 9. LD fit
- **GWAS:** very good to good. The UKB GWAX part (about 409k of the 473k) is British/European. The Kunkle IGAP part is European-ancestry consortia from the US and Europe (good rather than very good).
- **eQTLs:**
  - GTEx was used as the EUR subset (US European-Americans: good).
  - The eQTL Catalogue studies and the brain meta-analysis have no ancestry information in this paper. Before a rerun, check each source study, starting with the immune-stimulation and US cohorts (Quach 2016, Nedelec 2016, Schmiedel 2018, BrainSeq, ROSMAP, CMC/HBCC/Mayo in the brain meta). I have not verified their ancestry.
- **Worst-fitting data set:** cannot be named from the paper. Candidates are any eQTL Catalogue or brain-meta cohort that includes non-European donors. Among the verified ones, the Kunkle (IGAP, mixed European/US) component is the weakest-fitting part of the GWAS.
- The authors' own conditional analysis used UKB LD, which INTERVAL should approximate well.

## 10. Published results we could compare against
File: `EMS118040-supplement-Supplementary_Tables_1_14.xlsx`.

### Sheet `6-QTL colocalisations` (the key table)
- 24,872 data rows (24,873 with the header) × 19 columns: `locus_name, signal, feature, ensembl_id, geneSymbol, dataset, Num snps, PP.H0, PP.H1, PP.H2, PP.H3, PP.H4, qtl_pval, gwas_pval, qtl_lead, gwas_lead, chr, qtl pos hg19, gwas pos hg19`.
- PP.H0 to PP.H4 and the number of SNPs are filled for every row.
- `ensembl_id` is empty in 2,961 rows (mainly histone peaks; `feature` = "peak_chr:start:end" there). `geneSymbol` is empty in 141 rows.
- `gwas_lead` is the signal SNP passed in. `gwas_pval` and `qtl_pval` are the minimum p in the respective windows (code), and `qtl_lead` is the minimum-p QTL variant in its window.
- The region is not given explicitly. It can be rebuilt from the two lead positions ± 200 kb.
- Locus `MIR142` here = `TSPOAP1` in Suppl. Table 1.
- **Every tested pair is listed.** README: "A list of all colocalisation tests done across AD loci and QTL datasets". Minimum PP.H4 = 3.4e-50, and 12,991 of the 14,717 eQTL `all` rows have H4 < 0.1. There are no duplicate locus × signal × feature × dataset keys.
- Exceptions (from the code): failed runs (NA) were dropped, and for microarray datasets only the best-H4 probe per gene is kept.
- Both the ordinary and the conditional results are tabulated in this one sheet (column `signal`).

### Sheet `5-QTL coloc summary`
- 6,818 rows × 7 columns (`Lead chrpos, Locus name, Signal, Gwas lead, Dataset, Max H4 prob, Details`). Per locus × signal × dataset: the maximum H4 and a gene list.
- **Do not use it for the all-vs-conditional comparison.** At all 10 multi-signal loci, its `all` and `cond_1` rows equal max(`all`, `cond_1`) from sheet 6 (957/957 keys each).
  - The cause is that `getColocsPerLocus` in `annotate.coloc.R` filters on `gwas_lead` only, and that is the same SNP for `all` and `cond_1`.
  - As a result 298 `all` and 327 `cond_1` values differ from sheet 6.
  - 1,476 rows are exact duplicates (ABCA7, ACE, ADAM10, BIN1, EPHA1, PLCG2, PTK2B-CLU).
- Single-signal loci and `cond_2` rows agree with sheet 6.

### Other sheets
- Sheet `4-QTL datasets` (109 rows): dataset list with N.
- Sheet `1-AD loci`: leads and independent SNPs.
- Sheet `8-SNP Fine-mapping`: GCTA pCond/bCond/bCondSE for the independent SNPs. I used it to check the conditional labels.
- Sheet `9-Network seed genes` and sheet `13-gene evidence rankings`: carry colocMaxH4 / coloc score per gene (max over signals).

## 11. Code
**Public:** https://github.com/Jeremy37/AD_finemap (last push 2021-06-28, about 30 MB). It contains the coloc step:
- `src/coloc/qtlColoc.R`: pair selection, windows, coloc.abf call, inputs.
- `src/coloc/run_coloc.sh`: per-dataset calls with priors/window/N; the `cond_1`/`cond_2` GWAS files are set here.
- `src/coloc/prepare_qtl_data.sh` and `process_*.sh`: eGene calling at FDR 5%, lift-over, MAF.
- `src/coloc/annotate.coloc.R`: builds Suppl. Tables 5/6.
- `src/coloc/get_coloc_score.R`, `filter_coloc_genes.R`, `plot_coloc_summary.R`.
- `src/run_gcta_conditional.py` and `AD_finemap_master.sh`: conditional GWAS files.

**Missing from the repository:**
- the dataset/sample-size tables (`qtl_data/eqtl_catalogue_datasets.tsv`, `gtex_tissues.sizes.txt`);
- the manually edited `AD.meta.cond.indep_signals_1/2.tsv`;
- the Blueprint histone-QTL preparation.


## 12. What a rerun would need, step by step
1. **GWAS:** download GCST90012877 (812 MB, GRCh37; beta, SE, EAF, alleles).
   - No per-variant N. For conditioning, use the authors' effective N (about 166,860, the formula in `get_gcta_input.py`) or derive one.
   - Apply the authors' filters for the conditional run (INFO ≥ 0.85, HET_P ≥ 0.001, MAF ≥ 0.1%).
2. **eQTL Catalogue (57 datasets):** current release, tabix region queries for the 36 loci only (whole files are about 1 to 3 GB each).
   - The published pairs used the pre-release v0.1 and authors' FDR-5% eGene calls (±500 kb), so exact reproduction of the `all` results is not guaranteed.
   - Restrict to the published feature × dataset pairs from sheet 6 to define the test set.
   - GRCh38 → GRCh37 (or lift the GWAS).
3. **GTEx v8:**
   - EUR all-associations as used by the authors: the bucket was not found today.
   - Fall back to all-ancestry GTEx v8 via the eQTL Catalogue import (tabix; 3.3 to 3.6 GB per tissue). This changes N and LD relative to the published run.
4. **Brain meta-analysis:** Synapse account plus terms of use (syn16984815). SE availability not verified.
5. **xQTL:** the host is offline. Find a mirror. There is no beta/SE (Spearman rho and p only), which is awkward for conditioning.
6. **Microglia:** EGA application (controlled). Probably drop.
7. **Blueprint histone QTLs:** source not stated. Drop (they are not part of the paper's 109 eQTL datasets).
8. **Harmonisation:**
   - The authors matched variants by chr:pos (eQTL Catalogue, GTEx) or rsID with no allele check. Coloc.abf is insensitive to allele orientation, but conditioning is not.
   - QTL N per dataset must be taken from the current metadata, because the authors' sizes files are absent.
   - Conditioning the QTL side needs per-variant beta/SE/freq: available for the eQTL Catalogue and GTEx; missing for xQTL.
9. **Benchmark:**
   - Compare our ordinary run with sheet 6 `all` (14,717 eQTL tests, 369 at H4 ≥ 0.8) and our conditional run with sheet 6 `cond_*` at the 10 loci.
   - Treat APP-ADAMTS1, TREM2 `cond_2` and PLCG2 as unreliable in the published conditional set.

## 13. Verdict for our purpose: `good`
**For:**
1. Suppl. Table 6 lists every test (24,872 rows, PP.H0 to H4 and Num snps for each, down to H4 = 3e-50). Losses as well as gains can be counted.
2. Unusually, the authors already ran conditional coloc (GCTA `--cojo-cond`, GWAS side) and tabulated it next to the ordinary run. That gives a published reference for the comparison: at the 10 multi-signal loci, 72 → 98 colocalisations, 48 gained, 22 lost.
3. Public code fixes the priors (1e-4/1e-4/1e-5), the windows (500 kb pairing, ±200 kb), the inputs (GWAS beta/SE; QTL p + MAF + N) and the pair rule (all FDR-5% eGenes, no MR pre-selection). The GWAS summary statistics are public with beta/SE/EAF, are mostly UK Biobank, and fit INTERVAL LD well. The 57 eQTL Catalogue datasets are public with all variants and beta/SE.

**Against:**
1. Only 36 loci, and only 10 have multiple GWAS signals. Three of those 10 have flawed published conditional runs (APP-ADAMTS1 swapped, TREM2 `cond_2` is really the third signal, PLCG2 not reproducible from the code). The headline "391 / 80 genes / 27 loci" cannot be reproduced from the table (369 / 80 / 28 for `all`).
2. Exact data versions are hard to recover:
   - eQTL Catalogue pre-release v0.1 (current release reprocessed, different N);
   - GTEx EUR files (bucket not found);
   - xQTL host gone;
   - brain meta behind a Synapse login;
   - microglia controlled at EGA.
   The ordinary results will therefore not match exactly, and part of any "change" could come from data versions, not method.
3. The authors conditioned only the GWAS side and used p-values for the QTLs. Where the eQTL itself has several signals, a two-sided PWCoCo may change results at the 26 single-signal loci too. That is interesting, but there is no published reference for it. The ancestry of many QTL cohorts is unstated, so LD fit on the QTL side is uncertain.

**What could make the comparison unfair or uninteresting:**
- At 26 of 36 loci the GWAS has one signal, so GWAS-side conditioning changes nothing there.
- At EPHA1 the "losses" are a split between two close signals (conditional H4 0.5-0.8), and this locus is flagged in Extended Data Fig. 2 as fine-mapping-unstable.
- Microarray probe collapsing to the best-H4 probe slightly inflates published H4 for CEDAR and Fairfax.

## 14. What I could not check
- **"391 colocalizations ... 80 distinct genes at 27 loci":** not reproducible from Suppl. Table 6. I tried about 50 definitions (field 4).
- **GTEx v8 EUR all-association files:** the "gtex-resources" bucket returned 404 to an anonymous listing. The GTEx portal downloads page is JavaScript-only; I used its file-list API instead.
- **xQTL Serve (mostafavilab.stat.ubc.ca):** DNS NXDOMAIN. The tf.lisanwanglab.org mirror redirected to filer2.niagads.org's home page. I did not follow further.
- **Synapse syn16984815:** the file exists, but the columns could not be checked without logging in (not done).
- **EGA EGAD00001005736:** controlled access. Not requested.
- **Source of the Blueprint histone QTLs:** not stated in the paper, the supplement or the code.
- **Sample sizes passed to coloc for the eQTL Catalogue and GTEx:** the sizes files are not in the repository. xQTL N = 194 in the code vs 411 in Suppl. Table 4.
- **PLCG2 conditional inputs:** not in the code or the supplement.
- **The manually edited conditional signal lists:** not in the repository.
- **Whether GCST90012877 is byte-identical to the `_v5` meta file used for coloc:** I read only the README, metadata and first lines, not the 812 MB file.
- **coloc package version:** not stated anywhere I looked (paper Methods, Code availability, repository scripts).
- **Ancestry of the eQTL Catalogue and brain-meta cohorts:** not in the paper, Suppl. Table 4 or the eQTL Catalogue Studies page.
- **Figure images:** Fig. 2 and Extended Data figures were read from captions only, not the images. The Supplementary Note refers to a "Supplementary Figure 2", which is not among the supplement files (Extended Data Fig. 2 has the matching caption).
- **Supplementary Note:** read in full (4 pages). It covers only the GCTA/FINEMAP LD-panel sensitivity analysis (UKB vs Kunkle-only), not coloc.

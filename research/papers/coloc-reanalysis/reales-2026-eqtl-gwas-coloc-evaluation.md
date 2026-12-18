*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P0483. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P0483: deep read

## 1. Citation
- Authors: Guillermo Reales (first), Jeffrey M. Pullin, Ichcha Manipur, Elena Vigorito, Chris Wallace (last; Vigorito and Wallace are joint corresponding authors with equal contribution).
- Title: "Design and interpretation of eQTL-GWAS colocalisation studies: Lessons from a large-scale evaluation"
- Journal: PLOS Genetics 22(5): e1012141. Published online 8 May 2026.
- DOI: 10.1371/journal.pgen.1012141. PMCID: PMC13186366. PMID: 42102166.

## 2. One-paragraph summary
The paper looks at the "colocalisation gap" (GWAS loci that no eQTL explains) in two massively parallel eQTL–GWAS coloc analyses.
- **(A) Open Targets Genetics (OTG):** the authors re-analyse about 1.3 million coloc results that OTG had already computed (4,687 GWAS, up to 126 eQTL datasets, 159,585 fine-mapped peaks). They did not run these tests themselves.
- **(B) Their own analysis:** coloc of 101 blood immune-cell eQTL datasets from 12 studies against 22 GWAS: 14 immune-mediated disease (IMD) datasets and 8 comparison datasets (S2 Table; the code and S4 actually include 25 GWAS). The datasets differ in granularity: bulk blood, sorted cells and single cells.

Colocalisation is the core of the paper. Significance is set at 5% FDR, estimated as mean(1−PP.H4), which gives α = 0.86 (OTG) and α = 0.88 (IMD). Colocalisation rates are then related to eQTL design, distance to TSS, MAF and enhancer overlap. The second half asks whether "multi-coloc" peaks (one GWAS peak colocalising with ≥2 genes; 37% of IMD peaks) reflect false positives or co-regulation. The authors say plainly that both analyses used single-causal-variant coloc, and so they focus on relative rather than absolute numbers.

## 3. The colocalisation analysis that was run

### Analysis B: in-house IMD + comparison-disease analysis (the authors' own run; the only one documented in detail; the target for a rerun)
- **Software and version:** R package `coloc`, function `coloc.abf()` (paper: "We used the statistical package coloc [56]"; ref 56 is Wallace 2020, PLoS Genet). The call is in `pre_processing/02-run-coloc-v1.R` of the public GitLab repo: `coloc.abf(D1, D2, p12 = 5e-6)`.
  - `finemap.abf()` is used for a pre-coloc coverage check.
  - Version: not stated. Not in the paper or repo; the code does `library(coloc)` without a pin, and the Snakefile only activates a conda env called "r43".
- **One-variant version stated explicitly?** Yes.
  - Methods: "We ran coloc under a single causal variant, with a conservative prior for the hypothesis of colocalisation to reduce the chance of false positive calls (p12 = 5e-6) [56]."
  - Discussion: "Both studies here used coloc with a single causal variant assumption".
- **Priors:**
  - p12 = 5e-6 (stated).
  - p1 and p2 are not stated in the paper. The code does not set them, so they are the `coloc.abf` defaults (1e-4, 1e-4).
- **Regions:** defined by the eQTL dataset, not by the GWAS.
  - Paper: "typically 2 Mb centered on the eGene TSS". In the code, the region is min–max of all cis SNPs that the eQTL file has for the gene (eQTL Catalogue ±1 Mb). GWAS SNPs inside that range are taken.
  - S4 `eqtl_len`: median 1,999,232 bp, range 108,612–2,471,571.
  - Tests with an eQTL range over 2.5 Mb were removed: 167 tests, all eQTLGen liftover artefacts (code comment: 58 genes).
  - GWAS peaks (lead SNPs of Open Targets Platform 95% credible sets, downloaded 30/5/2025: PICS 709 and SuSiE-inf 692 rows in S3) were used only afterwards, to assign each test to a GWAS signal. They do not define the coloc region.
- **Pairs tested:** every eGene of every eQTL dataset × every GWAS. There is no MR/SMR/TWAS pre-selection.
  - eGene filter: the minimum p-value per gene is Bonferroni-corrected by the number of SNPs, then BH-FDR across genes. Genes with FDR < 1% are kept.
  - Coloc was run only if the GWAS had ≥1 SNP with P < 5e-8 inside the eQTL region.
  - Coverage filter: `finemap.abf` posterior mass of each trait captured by shared SNPs, min(q1, q2) > 0.9. In S4, `PP_eQTL_GWAS` and `PP_GWAS_eQTL` are all ≥ 0.90000.
  - Post-hoc QC (code `04-process-coloc-results-v1.R`). From 276,618 tests run (25 GWAS):
    - genes deprecated in Ensembl 112, or TEC/artifact biotype, removed (5,143 tests);
    - tests whose coloc best SNP lies in chr6:25,726,063–33,400,556 removed ("OTG-defined MHC"; not mentioned in the paper);
    - long-range tests removed (167);
    - tests with no Open Targets credible-set lead in the region removed (54,319 non-colocalising + 614 colocalising);
    - tests in regions with more than one peak were assigned or merged by visual inspection plus a 30 kb rule.
  - Pre-coloc SNP filters: SNPs only (single-base A/C/G/T); duplicates dropped; BETA = SE = 0 dropped; P = 0 replaced by min P/10.
- **Inputs to coloc:**
  - eQTL side: `beta`, `varbeta = SE^2`, `type = "quant"`, `sdY = 1`. Effect sizes were rescaled to sdY = 1 using allele frequency and N per gene. No N or MAF is passed to coloc.
  - GWAS side: `beta`, `varbeta`, `type = "cc"`, `s = N1/(N0+N1)` from the authors' metadata. No N or MAF is passed.
  - eQTLGen: beta and SE derived from Z, allele frequency and NrSamples.
  - ImmunexUT: SE derived from P and slope; allele frequency from 1000G Phase 3 JPT.
- **Colocalisation call:** PP.H4 > α = 0.88, chosen by the authors' FDR rule (estimated FDR = mean(1−PP.H4) among tests above α < 0.05). There is no H4/(H3+H4) rule and no LD check.
  - I reproduced α = 0.88 from S4 on a 0.01 grid. Among IMD rows the estimated FDR is 0.048 at 0.88 and 0.057 at 0.86.
  - The paper contradicts itself on the rule: Results say "smallest value for which the estimated FDR < 0.05", Methods say "largest value such that estimated FDR < 0.05". The Results wording is the one that reproduces 0.88.
- **Build, matching and MHC:**
  - Build: GRCh38. GWAS were lifted over with the GWAS_tools pipeline; eQTLGen with UCSC liftOver plus Ensembl rsID lookup.
  - Variant matching: by "CHR:BP" plus `annotSnpStats::g.class`, dropping only "impossible" allele pairs. Strand-ambiguous SNPs are kept.
  - MHC: not stated in the paper. The code removes tests whose best SNP falls in chr6:25.73–33.40 Mb after coloc. In S4, no tested region ends between 27.0 and 33.48 Mb. MHC genes appear only with ImmunexUT datasets (269 rows), and their shared-SNP range starts at 33,480,836.

### Analysis A: OTG re-analysis (largest by number of tests: ~1.3 million; run by Open Targets, not by the authors)
- The data are Open Targets Genetics v2d/v2d_coloc parquet files. The paper only says "We downloaded data from Open Targets Genetics, files now archived at https://ftp.ebi.ac.uk/pub/databases/opentargets/genetics/latest/v2d/". The code `Scripts/otg_prepare.R` reads `v2d` and `v2d_coloc`, filtered to `right_type == "eqtl"`.
- Software, priors, windows and inputs for the OTG coloc: not stated in the paper.
- Threshold: PP.H4 > 0.86 (5% FDR, same rule as above).
- Not a rerun candidate for us: the inputs are the whole OTG catalogue.

## 4. Numbers
**Analysis B as stated in the paper:**
- "This resulted in 221,993 coloc tests performed" (Methods).
- "We performed 153,656 colocalisation tests, related to 832 GWAS peaks" (IMD).
- "65,272 additional coloc tests" (six non-IMD diseases).
- 34% of IMD GWAS peaks colocalised; 37% of those with ≥2 genes (118 peaks).
- The total number of significant tests is not stated in the text.

**What these numbers are, checked on the original S4 file** (`pgen.1012141.s008.tsv`, Python csv):
- S4 has exactly 221,993 data rows. These are rows of test × GWAS peak, not unique tests: a non-colocalising test can be assigned to several peaks.
- Distinct (GWAS, eQTL dataset, gene) tests: 201,526 over 25 GWAS, or 199,289 over the 22 GWAS listed in S2.
- 153,656 equals the S4 row count of the 14 IMD GWAS: Trait_class IMD, without POLLIN_Sakaue (320 rows). These rows hold 139,487 distinct tests and 832 peaks.
- 65,272 equals the unique rows of the 8 non-IMD GWAS in S2: 66,068 rows minus 796 exact duplicate rows. These rows hold 59,802 distinct tests.
- S4 also contains three GWAS that the paper does not describe (POLLIN_Sakaue, IS_Sakaue, OASR_Zengini), with 2,269 rows. It also has 829 exact duplicate rows (793 MYOI_Sakaue, 32 IS_Sakaue, 3 ADFH, 1 RA).
- Coloc runs before QC: 276,618 (25 GWAS) or 273,290 (22 GWAS). These come from the code comments and the QC summary table in `04-process-coloc-results-v1.R`. That table's `tests.peakqc` (201,526) and `coloc.hits` (3,171 for 22 GWAS; 2,583 for IMD) match S4 exactly.

**Colocalisations** (PP.H4 > 0.88):
- 3,227 rows in all of S4.
- 3,171 distinct tests for the 22 GWAS. These cover 663 GWAS–gene pairs, 482 distinct genes and 419 peaks (405 if the 45 rows flagged `pmstat = "H3"` are excluded).
- IMD (14 GWAS): 2,617 rows, 2,583 distinct tests, 315 peaks, 118 multi-gene peaks, 519 peak–gene pairs and 339 genes.
- 315/920 = 34.2% (920 = IMD `total.peaks` in S2), and 118/315 = 37.5%. These reproduce the paper's 34% and 37%. The code's own QC table gives 303 coloc peaks out of 932 unique peaks, because it excludes the `pmstat = "H3"` rows.
- At PP.H4 > 0.8: 4,610 distinct tests (22 GWAS).

**Scale:**
- 101 eQTL datasets from 12 studies.
- 9,792 genes tested (7,003 in IMD); 23,151 GWAS–gene pairs.
- 1,243 peaks with ≥1 test (832 IMD + 411 other).
- 1,390 peaks after merging (1,478 credible-set leads before merging).

**Analysis A (OTG), as quoted:** "approximately 1.3 million colocalisation tests … up to 126 eQTL datasets with 18,126 eGenes from 100 tissues or cell types and 4,687 GWAS datasets … 159,585 fine mapped GWAS peaks"; "50.5% … of loci colocalised with at least one gene".

## 5. Did the authors already go beyond one variant?
**Analysis B: no.** No conditional analysis, SuSiE, coloc.susie, PWCoCo, eCAVIAR, fastENLOC or masking was applied to the coloc.
- The SuSiE-inf and PICS credible sets in S3 come from the Open Targets Platform and were used only to label GWAS peaks.
- The only multi-signal handling is post hoc: tests whose region holds more than one Open Targets peak were assigned or merged by visual inspection and a 30 kb rule. These tests are 29,472 eQTL regions, 277 of them colocalisation-positive.

**Analysis A:** the paper does not describe OTG's method. Per the Open Targets community post (checked on the web, not in the paper), OTG ran standard coloc on "the conditionally independent summary statistics from GCTA–cojo-cond". The OTG half is therefore already conditional, but only per OTG's own pipeline.

**Sentences naming the limitation** (Discussion): "Colocalisation with coloc can be run in two modes: either under a single causal variant assumption or allowing for multiple causal variants by fine mapping with SuSiE [23] first. The former approach is computationally faster, and avoids the need to carefully match reference LD matrices to each GWAS and eQTL dataset, while the latter is likely to discover more colocalisations. Both studies here used coloc with a single causal variant assumption, therefore our focus in this analysis was the relative detection of colocalisation between different eQTL study designs rather than the absolute number of colocalisations. The new Open Targets Platform … includes a fine mapping step where possible, which would allow a comparison with single and multiple causal variant approaches in the future."

**Relevance for us:** S4 is dominated by H3. Of 199,289 distinct tests, 171,010 (86%) have PP.H3 > 0.8, because every test pairs a GWAS hit with an eGene. There is therefore a lot of room for conditioning to rescue shared secondary signals.

## 6. GWAS side
Sources:
- Trait, N and population come from S2 and from the authors' metadata printed in `01-select-gwas-sumstats-v1.R`.
- Ancestry was checked against the GWAS Catalog REST v2 API.
- Columns were checked by reading the first lines of each file on the EBI FTP with a range request.
- All files are in the GWAS-Catalog standard format, with GRCh37 coordinates or harmonised to GRCh38.
- No file shown has per-variant N, except the Ferreira files (constant `n`), Xue (`n`) and Wray (Nca/Nco/Neff).

The S2 URL often 404s because the GWAS Catalog moved its author-named folders. Same file names exist under `…/summary_statistics/GCSTxxxx001-GCSTyyyy000/<GCST>/harmonised/`.

| GWAS (S2 label) | N cases / controls (code metadata) | Ancestry (verified) | S2 URL status | Columns seen |
|---|---|---|---|---|
| AITD_Saevarsdottir | 30,234 / 725,172 | European (Iceland, UK) | deCODE download page is a JavaScript form ("Summary Data \| deCODE"); not filled in. GWAS Catalog GCST010571 has no full sumstats | not verified |
| ASTAO_Ferreira (GCST007799) | 26,582 / 300,671 | European | old path 404; works at GCST007001-GCST008000 (418 MB) | OR (beta NA), SE, p, EA/OA, EAF, n |
| ASTCO_Ferreira (GCST007800) | 13,962 / 300,671 | European. **S2 says "EAS": an error** | as above (420 MB) | OR, SE, p, EA/OA, EAF, n |
| AST_Sakaue (BBJ) | 13,015 / 162,933 | East Asian (Japan; GCST90018575). **S2 says "EUR": an error** | humandbs URL redirects to a notice. The file exists at humandbs.dbcls.jp (1.6 GB, not opened). GCST90018575.h.tsv.gz (561 MB) opens | beta, SE, p, EA/OA, EAF |
| ATD_BuduAggrey (GCST90244787) | 60,653 / 804,329 | European, multi-country | opens (1.44 GB, GRCh37) | beta, SE, OR, p, EA/OA, EAF |
| CD / IBD / UC de Lange (GCST004132/1/3) | 12,194/28,072; 25,042/34,915; 12,366/33,609 | European (+NR) | old paths 404; work at GCST004001-GCST005000 (~300 MB each) | beta, SE, p, EA/OA; **EAF NA** |
| MS_IMSGC | 47,429 / 68,374 | European | **S2 link is a 1.2 MB PMC supplementary xlsx (Supplementary Tables 41–53). It cannot hold genome-wide summary statistics.** GWAS Catalog GCST009597 has no full sumstats. PMC page: summary statistics for some cohorts "available upon request" | not verified; access route unclear |
| RA_Ishigaki EAS / EUR | 11,025/162,608; 22,350/74,823 | East Asian / European | CyVerse tar blocked by a bot page. GWAS Catalog GCST90132224/3 harmonised files open (324/365 MB) | beta, SE, p, EA/OA; EAF NA |
| SLE_Bentham (GCST003156) | 5,201 / 9,066 | European | old path 404; works at GCST003001-GCST004000 (497 MB) | beta, SE, OR, p; EAF NA |
| T1D_Robertson (GCST90013445) | 22,153 / 37,374 | mostly European + African + admixed | opens (12.9 MB; ImmunoChip, ~0.7 M SNPs) | beta, SE, p, EA/OA; EAF NA |
| T1D_Sakaue (GCST90018925) | 7,666 / 583,280 | European + East Asian meta | renamed: GCST90018925.h.tsv.gz (639 MB) | beta, SE, p, EAF |
| MYOI_Donertas (GCST90038610) | 11,081 / 473,517 | UK | opens (396 MB) | beta, SE, p, EAF |
| MYOI_Sakaue (GCST90018877) | 35,909 / 587,120 | European + East Asian | renamed; opens (633 MB) | beta, SE, p, EAF |
| OA_McDonald (GCST90134286) | 133,506 / 335,938 | multi-ancestry (MVP + UKB) | opens (1.23 GB csv, GRCh37). Open Targets peaks came from GCST90134284 | beta, SE, OR, p; no EAF |
| T2D_Ishigaki (BBJ) | 40,250 / 170,165 | East Asian | jenger.riken.jp did not answer (curl and WebFetch). GCST90013693 has no full sumstats | not verified |
| T2D_Xue (GCST006867) | 62,832 / 596,424 | European (+3,650 South Asian) | old path 404; works at GCST006001-GCST007000 (233 MB) | beta, SE, p, EAF, n |
| ADFH_Jansen (GCST007320) | 71,880 / 383,378 | European | opens (497 MB) | beta, SE, p, EAF |
| MDD_Wray (GCST005839) | 59,851 / 113,154 | European | old path 404. The folder exists at GCST005001-GCST006000 with MDD2018_ex23andMe.gz (469 MB) | OR, SE, P, A1/A2, FRQ_A/FRQ_U, INFO, Nca/Nco/Neff |
| SCZ_Pardiñas | 40,675 / 64,643 | European | atlas.ctglab.nl timed out. GWAS Catalog GCST006803 has no full sumstats | not verified |

S4 also contains three GWAS that are absent from S2 and the paper: POLLIN_Sakaue (GCST90018683, East Asian), IS_Sakaue (GCST90018864, European + East Asian) and OASR_Zengini (GCST005811, UK).

## 7. Molecular side
All 101 datasets are gene-expression eQTLs (RNA-seq), cis only.
- S1 lists 101 datasets: 47 European, 28 Japanese, 17 European & African, 9 European & Asian.
- By type: 4 bulk blood, 52 sorted cell, 45 single cell.
- By donors: 64 healthy, 37 including patients.

**eQTL Catalogue, 72 datasets.**
- Studies: GTEx blood (670), Lepik (471), TwinsUK (195), OneK1K 24 cell types (534–981), Perez 9 (190–193, European + Asian, SLE patients), Randolph 12 (88–89, European + African, influenza 6 h), Schmiedel 15 (82–91), BLUEPRINT 3 (167–196), Bossini-Castillo Treg (119), Quach 5 monocyte conditions (184–200, European + African).
- Files: `ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTSxxxx/QTDxxxx/QTDxxxx.all.tsv.gz`. These are full nominal cis results, i.e. all tested variants.
- I sent HEAD requests to all 72 paths in S1: all return HTTP 200, 65 GB in total. The header of QTD000606 shows `molecular_trait_id, chromosome, position, ref, alt, variant, ma_samples, maf, pvalue, beta, se, type, ac, an, r2, gene_id, median_tpm, rsid` (GRCh38). So beta, SE, alleles and MAF are all there, and per-variant N is `an/2`.

**eQTLGen (Võsa 2021), bulk blood, N = 31,684 (meta-analysis).**
- S1 URL host `molgenis26.gcc.rug.nl` now returns 503.
- The same file `2019-12-11-cis-eQTLsFDR-ProbeLevel-CohortInfoRemoved-BonferroniAdded.txt.gz` is at `download.gcc.rug.nl/downloads/eqtlgen/cis-eqtl/` (3.88 GB). eqtlgen.org labels it "Full cis-eQTL summary statistics"; the FDR0.05 file is the significant-only one.
- Header: `Pvalue, SNP, SNPChr, SNPPos (hg19), AssessedAllele, OtherAllele, Zscore, Gene, GeneSymbol, GeneChr, GenePos, NrCohorts, NrSamples, FDR, BonferroniP`. There is no beta/SE and no allele frequency; a separate AF file (240 MB) opens.

**ImmunexUT (Ota 2021), 28 sorted-cell datasets, N = 416, Japanese, healthy + IMD patients.**
- DDBJ GEA E-GEAD-420 is public, with no login. It holds `E-GEAD-420.processed.zip`: 41 GB, containing `nominal_eQTL_2.tar.gz`; the IDF says "Nominal eQTL summary table of 28 immune cell subsets".
- Not opened. According to the authors' code the files hold `slope(ALT)`, nominal P, REF/ALT, Variant_CHR/position and Gene_id, but no SE and no allele frequency.

**Overall:** full per-variant statistics (not only significant ones) are public for all 101 datasets.

## 8. INTERVAL
No data set in the paper, S1/S2 or the code is identified as INTERVAL. INTERVAL is not used as GWAS, QTL or LD reference.
- The only LD computation (r² between lead eQTL SNPs, a secondary analysis) used "a random sample of 40,000 individuals of European origin from UKBB".
- I could not check whether INTERVAL is one of eQTLGen's meta-analysis cohorts: not stated in the paper, and the eqtlgen.org cohort page returned 404.

## 9. LD fit
**Very good / good (European):**
- GWAS: ASTAO/ASTCO, MYOI_Donertas, ATD, CD/IBD/UC, MS, RA-EUR, SLE (includes Italy, Spain, Turkey), T2D_Xue, ADFH, MDD, SCZ. AITD is Iceland + UK, so part isolate.
- eQTL: the 47 European datasets (GTEx, Lepik, TwinsUK, eQTLGen, OneK1K, Schmiedel, BLUEPRINT, Bossini-Castillo).

**Poor:**
- ImmunexUT: Japanese; 28 datasets, and 89,765 of 199,289 distinct tests (45%), with 1,526 of 3,171 colocalisations.
- Mixed-ancestry eQTL: Randolph, Quach, Perez.
- East Asian GWAS: AST_Sakaue, RA-EAS, T2D_Ishigaki.
- Multi-ancestry GWAS: T1D_Sakaue, MYOI_Sakaue, OA_McDonald, T1D_Robertson.

**Worst-fitting data set:** ImmunexUT, Japanese (on the GWAS side: the Biobank Japan GWAS).

**European × European subset in S4** (my computation):
- 15 European GWAS (per code metadata) × 47 European-only eQTL datasets: 72,319 distinct tests, 1,009 colocalisations. The IMD part is 58,993 tests and 897 colocalisations.
- Restricted to the 12 European GWAS whose files I verified open: 51,116 tests, 643 colocalisations, 45,442 with PP.H3 > 0.8.

## 10. Published results we could compare against
- **`pgen.1012141.s008.tsv` (S4 "Summary of colocalisation results for the IMD analysis"):**
  - Size: 221,993 rows, 43 columns, 102 MB.
  - Content: H0–H4 for every row; `nsnps` (43–16,746, median 4,358); `bp_lo`/`bp_hi` (range of shared SNPs); `eqtl_st`/`eqtl_en`/`eqtl_len`; GWAS id (`imd`, `IMD_label`, `Trait_class`); eQTL dataset (`bc_label`, `blood_cell`, `cell_type`, `exp_type`); gene (`gid2` = Ensembl ID; `gn2` symbol, empty in 4,145 rows; `gene_biotype`, `TSS`, `strand`); GWAS peak `cl` (links to S3); `bestsnp_pid`/rsid; lead SNP and P per trait; `nSNP_eQTL_pre`/`nSNP_GWAS_pre`; coverage `PP_eQTL_GWAS`/`PP_GWAS_eQTL`; `pmstat` (45 rows = "H3"); distances to TSS.
  - **It lists every post-QC tested pair, not only hits.** Evidence: min PP.H4 = 0.0; only 3,227 rows exceed 0.88; the row count equals the paper's "221,993 coloc tests"; and it matches the code's post-QC `tests.peakqc` total (201,526 distinct tests).
  - Not listed: tests dropped by QC (about 75,000 of 276,618), notably tests with no Open Targets peak in the window (including 614 with PP.H4 > 0.88), MHC-best-SNP tests and deprecated-gene tests.
  - Duplicate rows (multi-peak assignment, exact duplicates) must be collapsed to unique (imd, bc_label, gid2).
- **`pgen.1012141.s007.tsv` (S3 peaks):** 1,401 rows. Columns: `imd`, `cl`, `CHR38`/`BP38`, `pid`, `SNPID`, `REF`/`ALT`, `BETA`, `P2`, `finemappingMethod`, `confidence`, `single_multi`, nearest gene.
- **`pgen.1012141.s006.xlsx`, sheet "GWAS" (S2):** 22 rows: `imd`, `Trait_class`, `Ethnicity`, `total.peaks`, `URL`. The title promises a QC summary but only `total.peaks` is filled. Ethnicity labels for ASTCO and AST_Sakaue are wrong.
- **`pgen.1012141.s005.xlsx`, sheet "eQTLs" (S1):** 101 rows; 14 columns including `sample_size`, `sig_gene_count`, `population`, `dataset_id`, `ftp_path`.

## 11. Code
**https://gitlab.com/evigorito/plos_gen_coloc_gap** (public; created 2026-03-24; checked through the GitLab API).
- `pre_processing/00-process-eqtl-sumstats-v1.R`: eQTL download, sdY scaling, eGene FDR.
- `01-select-gwas-sumstats-v1.R`: GWAS choice, N0/N1, Open Targets credible-set GraphQL query.
- **`02-run-coloc-v1.R`: the coloc step (`coloc.abf(D1, D2, p12 = 5e-6)` plus the `finemap.abf` coverage check).**
- `03-…`: gene universe.
- `04-process-coloc-results-v1.R`: QC, MHC removal, peak assignment, stats table.
- `Scripts/`: figures and OTG preparation; `Snakefile`.

Hard-coded HPC paths. Not in the repo: the in-house metadata file (`Metadata_20250425-v1.tsv`), processed GWAS (`02-Processed/<trait>-hg38.tsv.gz`) and the manual annotation tables (`supporting_table_manannot_*.tsv`).

**https://github.com/GRealesM/GWAS_tools** (public; last push 2023-11-09): the GWAS harmonisation and liftover pipeline.

## 12. What a rerun would need, step by step
1. **eQTL data:**
   - the 72 eQTL Catalogue `*.all.tsv.gz` files (65 GB);
   - the eQTLGen full cis file (3.9 GB) and its AF file (0.24 GB), from download.gcc.rug.nl, not the dead molgenis26 host;
   - optionally ImmunexUT E-GEAD-420 (41 GB zip). It is pointless with INTERVAL LD (Japanese), so it is best dropped.
2. **GWAS data:** 22 files of about 0.2–1.5 GB each, from the GWAS Catalog at the moved paths. Exceptions:
   - AITD needs the deCODE web form;
   - MS full statistics have no verified public route (likely an IMSGC request);
   - T2D BBJ (jenger) and SCZ (GWAS Atlas) did not answer;
   - RA: use GWAS Catalog GCST90132223/4 instead of CyVerse.
3. **Harmonise to GRCh38 and re-implement the authors' processing exactly:**
   - P recomputed from beta/SE;
   - SNPs only;
   - eQTL beta/SE rescaled to sdY = 1. The code divides by σ̂Y in one branch but by σ̂Y² in the branch used when some allele frequencies are missing, and the Methods formula is ambiguous, so copy the code;
   - eQTLGen beta/SE from Z, AF and N, then liftover;
   - eGene FDR < 1%; GWAS P < 5e-8 in window; q-coverage > 0.9.
   - Reproduce the ordinary coloc first against S4 (match on imd/bc_label/gid2, compare H0–H4 and nsnps).
4. **For PWCoCo/COJO, each side needs allele frequencies and per-variant N.** Missing:
   - EAF in de Lange CD/IBD/UC, SLE, RA and T1D_Robertson;
   - per-variant N in almost every GWAS file (only a constant total N);
   - eQTLGen has varying NrSamples per SNP and Z only.
   - INTERVAL frequencies could fill AF for European sets only.
   - T1D_Robertson is ImmunoChip-dense only.
   - The MHC is effectively excluded in the original, so exclude it too.
5. **Restrict the comparison** to the European subset (about 51–72k tests) and count gains and losses per test and per peak. The original peak assignment involved manual inspection, so compare at the test level.

## 13. Verdict for our purpose
**good**

Strongest reasons for:
1. **Full results table:** S4 lists every post-QC tested pair (201,526 distinct tests) with PP.H0–H4, nsnps, region and identifiers for both traits. The published α = 0.88, 153,656, 65,272, 832, 34% and 37% all reproduce from it, so both gains and losses can be counted.
2. **Exact code is public,** including the `coloc.abf` call, priors (p12 = 5e-6, default p1/p2), windows and filters. The eQTL side is fully public with beta/SE/MAF/N (eQTL Catalogue, all 72 files open; eQTLGen full file open).
3. **The design suits conditional coloc:** every test pairs a genome-wide-significant GWAS region with a significant eGene, and 86% of tests are PP.H3 > 0.8. The authors (Wallace lab) themselves call the single-variant assumption a limitation and say multi-variant coloc "is likely to discover more colocalisations".

Strongest reasons against:
1. **LD mismatch for about half the tests:** 45% of tests and 48% of colocalisations use Japanese ImmunexUT eQTLs. Further tests involve East Asian or multi-ancestry GWAS and mixed-ancestry eQTL. INTERVAL LD fits only a subset (about 51–72k tests, 640–1,000 colocalisations).
2. **Several key GWAS are not freely or verifiably downloadable:** MS (S2 link is a 1.2 MB supplement), AITD (deCODE form), T2D BBJ and SCZ (sites unreachable). Many GWAS lack EAF and per-variant N, which COJO needs. eQTLGen is a Z-only meta-analysis with variable N, where COJO is fragile.
3. **The QC is complex and partly manual:** peak assignment by visual inspection; dropped peakless tests including 614 hits; post-hoc MHC removal; 3 undocumented GWAS; duplicate rows. Exact per-peak numbers are hard to re-derive. The paper's design is about eQTL study type rather than single loci, so per-test comparison is the fair unit.

What could make the comparison unfair or uninteresting: colocalisations are few relative to tests (about 1.6%). The answer will be dominated by H3 → H4 conversions in a European subset that differs from the published whole.

## 14. What I could not check
- **On disk:** S1–S4 Figures (TIF) are not on disk; they are figures only. All four supplementary tables were on disk and read; computations were run on the original files.
- **GWAS sources:**
  - AITD: deCODE page is a JavaScript form; not filled in by rule.
  - MS: the PMC supplementary file returned a bot "Preparing to download" page; contents unknown beyond the 1.2 MB size shown on the PMC article page. No verified public full statistics.
  - T2D BBJ (jenger.riken.jp) and SCZ (atlas.ctglab.nl): no response.
  - RA: CyVerse blocked by a bot page; checked GWAS Catalog files instead.
  - AST: BBJ zip at humandbs.dbcls.jp (1.6 GB) not opened; read the GWAS Catalog GCST90018575 header instead.
- **eQTL side:** ImmunexUT 41 GB zip not opened; columns are taken from the authors' code.
- **INTERVAL in eQTLGen:** whether eQTLGen includes INTERVAL could not be checked (cohort page 404).
- **OTG method:** genetics-docs.opentargets.org did not resolve; OTG's method was taken from the Open Targets community post.
- **Software and in-house files:** coloc version is not stated anywhere. The in-house metadata, processed GWAS and manual annotation tables are not public.
- **Suspicious text:** no instruction-like text was found in the paper, supplements, code or web pages.
- **Scratch scripts:** in (a scratch folder that is not kept).

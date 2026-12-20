*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P3144. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P3144: deep read

## 1. Citation
- Authors: Mohd Anisul (first; the XML lists him as "Anisul, Mohd", and the code is cited as "Anisul, 2021"; GitHub user `mohdkarim`), Jarrod Shilts, Jeremy Schwartzentruber, James Hayhurst, Annalisa Buniello, Elmutaz Shaikho Elhaj Mohammed, Jie Zheng, Michael Holmes, David Ochoa, Miguel Carmona, Joseph Maranville, Tom R Gaunt, Valur Emilsson, Vilmundur Gudnason, Ellen M McDonagh, Gavin J Wright, Maya Ghoussaini, Ian Dunham (last). 18 authors.
- Title: "A proteome-wide genetic investigation identifies several SARS-CoV-2-exploited host targets of clinical relevance"
- Journal: eLife 10: e69719. Published 17 August 2021.
- DOI: 10.7554/eLife.69719. PMCID: PMC8457835. PMID: 34402426.
- Preprint: medRxiv 10.1101/2021.03.15.21253625 (named in the code repository's README).

## 2. One-paragraph summary
This is an Open Targets study of which circulating proteins might affect COVID-19 susceptibility and severity. Three analyses use the Sun et al. 2018 INTERVAL SomaScan pQTL data and seven COVID-19 phenotypes from COVID-19 HGI release 4 (October 2020):
- **Pan-MR:** GSMR with genome-wide instruments, p < 5e-8, r² < 0.05, HEIDI on, LD from a 10k UK Biobank subsample.
- **Cis-MR:** GSMR with instruments within ±1 Mb of the TSS, p < 1e-5.
- **"Coloc-first" analysis:** proteome-wide colocalisation, followed by a single-SNP Wald-ratio MR at the top coloc SNP.

Colocalisation is one of the three main analysis arms, and it is the arm that nominates the "new" targets FAS and THBS3, plus OAS1. Main results: ABO is supported by MR and coloc. CD209 is linked to the ABO trans-signal and shown experimentally to bind the SARS-CoV-2 spike (binding assays). IL-6R has MR support but ambiguous coloc (PP.H4 0.46). Colocalising variants then go into a PheWAS in Open Targets Genetics.

The coloc run is every eligible SomaScan probe × every one of the 7 COVID outcomes, with no pre-selection by MR or significance. That makes it a clean, complete grid of 22,092 tests.

## 3. The colocalisation analysis that was run
There is one coloc analysis (proteome-wide). Coloc PP.H4 values quoted for the MR hits (Figure 2) come from the same run (the values match Supplementary file 7).

- **Software and version:**
  - R package `coloc`, function `coloc.abf()`. Methods: "the Bayesian method of genetic colocalisation implemented in the coloc R package (Giambartolomei, 2014)". The Code availability statement points to https://github.com/chr1swallace/coloc (Wallace, 2021).
  - The repo script `coloc_pqtl_covid.R` calls `coloc_res <- coloc.abf(left_data, right_data)`.
  - Version: not stated. The script installs coloc with `install_github("chr1swallace/coloc")`, only if it is not already installed, so there is no version pin. The Key resources table gives R 4.0.3. The code was committed in March 2021, so coloc v4 or v5 from GitHub at that time; which one cannot be determined.
- **One-variant version stated explicitly?** Yes.
  - Methods: "using the marginal association statistics for each trait (i.e. assuming one independent signal in each region)."
  - The function used is `coloc.abf` on marginal statistics. There is no `coloc.susie` and no conditioning.
- **Priors:** default.
  - Methods: "The default priors in coloc were used, that is, the prior of an SNP (single nucleotide polymorphism)-trait association is 1 × 10–4, and the prior of an SNP associating with both traits is 1 × 10–5."
  - The code passes no p1/p2/p12, so p1 = p2 = 1e-4 and p12 = 1e-5.
- **Region definition:** the coloc section of the paper does not give it. The code settles it.
  - Paper: Methods gives "±1 Mbp from the transcription start site (TSS) of the gene encoding the protein" only for cis-MR instruments. The Supp 7 legend says left_trait is the "cis-region of proteomic trait" and right_trait the "corresponding cis-region of COVID-19 phenotype".
  - Code (`base file_for_cisMR_coloc_analysis.Rmd`): TSS from the Open Targets Genetics gene table `190505.genes` (GRCh38). Then `r1 <- tss-1000000` and `r2 <- tss+1000000`.
  - `make_coloc_dataset_sun.R` and `make_coloc_dataset_covid.R` extract `chr = <chr> AND pos BETWEEN r1 AND r2` from both data sets.
  - So the region is a fixed 2 Mb window centred on the TSS of the gene encoding the protein. It is identical for the pQTL and the COVID side, and does not depend on lead variants or LD blocks.
  - Supp 7 `nsnps`: median 6,581, range 26–24,400. The 26–31 come from HFE2 (chr1 ~147 Mb, a sparse region).
- **Which pairs were tested:** all eligible Sun et al. SOMAmer probes × all 7 COVID outcomes, with no MR/SMR/TWAS pre-selection and no p-value filter.
  - Intro: "in previous protein-COVID-19 MR studies, genetic colocalisation tests were carried out only for protein-phenotype associations that were significant in the MR analysis".
  - Data availability: "no filters applied to colocalisation results".
  - Probe eligibility (base-file code): the SOMAmer gene symbol, or failing that the UniProt ID, must map to an Ensembl gene via the Open Targets 20.09 target list. Probes without an Ensembl ID are dropped (about 10 named in comments: BAGE3, CDC2, KIR2DL2/5A, KIR2DS2, KIR3DS1, LOC652493...). C21orf33 (as GATD3A) and HLA-DPB1 are mapped by hand.
  - Proteins on chrX/chrY and genes without a chromosome (BAGE2, LPAL2, PTCHD3) are removed ("excluding proteins in X/Y chromosomes", README).
  - TXNIP is removed in `coloc_pqtl_covid.R`. The code comment: "only 76 cis-SNPs for TXNIP but only 1 of THEM HAVE AFs from gnomad v2.1.1".
  - Result: 3,156 probes, verified by counting Supp 7. The paper gives no probe count.
  - There is no minimum-number-of-variants filter and no minimum-p filter.
- **Inputs given to coloc** (from `coloc_pqtl_covid.R`):
  - **Protein (left):**
    - `type='quant'`, `beta=b`, `varbeta=se^2`, `pvalues=p`.
    - `MAF` = min(freq, 1-freq), where freq is the **gnomAD v2(.1.1) NFE allele frequency** added from the Open Targets variant index `200201.variants`. Sun et al. files have no allele frequency. The GSMR Rmd says: "because Sun et al data does not have allele frequency or N, I will use gnomad v2 NFE population to annotate allele frequencies and use a constant N (3300)".
    - `N = 3300`, a constant.
    - `sdY` is not given, so coloc estimates it from varbeta, MAF and N (`sdY.est`, as current coloc source code does in `process.dataset`).
  - **COVID (right):**
    - `type='cc'`, `beta`, `varbeta=se^2`, `pvalues`.
    - `MAF` from HGI `all_meta_AF`.
    - `N = df$N_total[1]`, the first row's value.
    - `s = 0.5`, fixed, with the code comment "this is required for cc dataset 2 but it does not seem to affected coloc estimates, so having this 0.5 for now".
    - The real case fraction is not used. With beta/varbeta supplied, current coloc code takes the cc ABF with sd.prior 0.2 and does not use `s` or `N`, so this choice is harmless.
  - The p-values are passed but ignored because beta/varbeta are present.
- **Threshold:** not consistent across the paper.
  - Methods: "a posterior probability for shared causal genetic signal (PP.H4) threshold of more than 0.8 was used to identify shared causal genetic variants". Results: "PP.H4 >0.8".
  - Figure 1 legend: "A posterior probability of shared causal genetic signal of more than 0.6 (i.e. a PP.H4 … > 0.6) was used as evidence of genetic colocalisation".
  - Figure 5 ("colocalised … (PP.H4 > 0.6)") and Supp 8 ("protein probe that colocalised with a COVID trait at PP.H4 > 0.6") use 0.6. SCARA5 is in the title on the strength of PP.H4 0.66.
  - No H4/(H3+H4) rule is used for calling. H4/H3 is quoted only for IL-6R ("H4/H3 = 3.6"). There is no LD check between the lead variants.
  - The top SNP (`coloc_snp`) is the SNP with the highest SNP.PP.H4 and is used for single-SNP MR (`MendelianRandomization::mr_ivw` on one SNP = Wald ratio).
- **Genome build:** GRCh38.
  - Methods: "we performed a liftover of datasets that reported genomic coordinates using the GRCh37 assembly to GRCh38".
  - Supp 7 legend: coloc_snp "with position from GRCh38 build".
  - The Sun input was an EBI-harmonised build-38 file set (`sun_harmonised_38.tar.gz`). The HGI files used are the GRCh38 versions.
- **Variant matching:**
  - Both sides are keyed on `chr:pos:ref:alt` (GRCh38) and merged by exact string match (`merge(df1, df2, by = "SNP")`).
  - Harmonisation used the EBI GWAS Catalog harmoniser, effect allele = ALT on the forward strand. Palindromic SNPs keep the dataset's strand only if at least 99% of non-palindromic SNPs agree, otherwise they are excluded (Methods).
  - The Sun side is inner-joined with the OT variant index, so only variants present there are kept.
  - Duplicate SNP IDs: only the first row is kept (`ROW_NUMBER() … = 1`).
  - Rows with missing beta are dropped, and rows with missing (gnomAD-NFE) MAF on the protein side are dropped. In effect, protein-side variants absent from gnomAD v2 NFE are lost.
- **MHC:** not stated in the paper, and the code has no MHC exclusion. Supp 7 contains MHC proteins: 28 probes have their top SNP in chr6:28.51–33.48 Mb (GRCh38), e.g. HLA-DQA2, HLA-DPB1, HLA-DMA, C4A/C4B, TNF, LTA, MICB, CFB. None has PP.H4 > 0.24.

## 4. Numbers
- **Tests run:** 22,092 protein–COVID pairs.
  - The paper never states this number. I looked in the Methods, the Results, the Figure 1 flowchart legend, the Discussion and the author response.
  - Derived from `elife-69719-supp7.xlsx`: 22,092 data rows = 3,156 probes × 7 outcomes. Each probe occurs exactly 7 times, once per outcome (A1, A2, B1, B2, C1, C2, D1). There are no duplicate pairs and no probe mismatch between left_trait and right_trait.
  - 3,156 probes = 3,156 distinct SOMAmers mapping to 2,857 distinct Ensembl genes; 262 genes have 2–5 probes.
- **Colocalised at PP.H4 > 0.8:** 9 pairs, 5 probes, 4 proteins, 4 outcomes. Paper: "This 'coloc-first' approach identified four proteins (ABO, FAS, OAS1, THBS3) with evidence of genetic colocalisation (PP.H4 >0.8) with four out of seven COVID-19 phenotypes". My count agrees with this. The pairs:
  - ABO.9253.52.3 with C2 (1.000), B2 (0.9999), C1 (0.9985), A2 (0.950); rs8176719.
  - FAS.9459.7.3 with A2 (0.936) and FAS.5392.73.2 with A2 (0.920); rs7911226.
  - OAS1.10361.25.3 with C2 (0.880) and B2 (0.817).
  - THBS3.8982.65.3 with C1 (0.835).
- **PP.H4 > 0.6 (the figure and Supp 8 threshold):** 15 pairs, 10 probes, 7 genes. The extra pairs: OAS1–A2 0.712, HYAL1–D1 0.702, SCARA5–B2 0.659, and three EPHB2 probes with D1 (0.650, 0.642, 0.625).
- **Other counts:** PP.H4 > 0.5: 21 pairs. PP.H4 > 0.9: 6.
- **Inconsistency in the text:** "there was evidence of genetic colocalisation between the ABO protein and six out of seven COVID-19 phenotypes (Figure 6)". In Supp 7, ABO has PP.H4 > 0.95 for only 4 outcomes; A1 = 0.068, D1 = 0.061, B1 = 0.012. The Discussion says "for most COVID-19 phenotypes".
- **IL-6R in the text vs Supp 7:** the text quotes PP.H4 0.46 and H4/H3 3.6. These match IL6R.4139.71.2 with B2 (0.457/0.127). The other probe, IL6R.8092.29.3, has 0.475.
- **Where a conditional method could act** (my counts on Supp 7):
  - 5,540 pairs (797 probes) have a protein signal (PP.H1+H3+H4 > 0.8).
  - Only 326 pairs (183 probes) have a COVID signal (PP.H2+H3+H4 > 0.8): A2 93, B2 117, C2 69, C1 36, B1 11, A1 0, D1 0. They fall in about 44 distinct 2-Mb bins of top-SNP position.
  - 115 pairs (62 probes, 55 genes) have strong evidence for signals in both traits (PP.H3+H4 > 0.8). Of these, **98 are called H3 (PP.H3 > 0.8)** and 9 are called H4.
  - Many H3 pairs sit in two loci: the chr3p21 COVID locus (e.g. LTF, TDGF1 with A2/B2/C2) and the MHC (MICB, CFB, TNXB, C4A/C4B, NCR3 with A2).

## 5. Did the authors already go beyond one variant?
No. There is no conditional analysis, COJO, SuSiE/coloc.susie, PWCoCo, eCAVIAR, fastENLOC or masking anywhere in the paper or code. (GSMR in the MR arm accounts for LD between instruments, but that is MR, not coloc.)

They name the assumption as a limitation three times:
- Methods: "using the marginal association statistics for each trait (i.e. assuming one independent signal in each region)."
- Discussion: "However, the genetic colocalisation tests used in our study assumed a single causal variant in each locus and will, therefore, result in higher false-negative tests if there is more than one trait-associated causal variant."
- Author response to reviewer 1, point 5. The reviewer asked: "Colocalization analysis settings assumed one independent signal in each region. Is this a valid assumption to make and how it might affect the analysis if there is more than one signal?" The authors answered: "To keep our analyses simple, we used marginal association statistics to perform genetic colocalisation (clarified further in P6). So yes, we assumed one independent signal in each region. The caveat of this assumption is that we are likely to miss associations which are driven by secondary (weaker) causal variants."

## 6. GWAS side
COVID-19 Host Genetics Initiative, release 4 (data freeze 20200915, results 20201020; the paper calls it "October 2020 release"; https://www.covid19hg.org/results/r4/).

**Ancestry:** the files used are the **"ALL" (multi-ancestry) meta-analyses**, not European-only.
- The code downloads these files from `https://storage.googleapis.com/covid19-hg-public/20200915/results/20201020/` (GSMR Rmd):
  - `COVID19_HGI_A1_ALL_20201020.txt.gz`
  - `COVID19_HGI_A2_ALL_leave_23andme_20201020.txt.gz`
  - `COVID19_HGI_B1_ALL_20201020.txt.gz`
  - `COVID19_HGI_B2_ALL_leave_23andme_20201020.txt.gz`
  - `COVID19_HGI_C1_ALL_leave_23andme_20201020.txt.gz`
  - `COVID19_HGI_C2_ALL_leave_23andme_20201020.txt.gz`
  - `COVID19_HGI_D1_ALL_20201020.txt.gz`
- A code comment calls them "5 GWAS EUR-only datasets, leaving out 23andme", but the file names, and the HGI page ("Population All"), show they are all-ancestry meta-analyses.
- The paper itself states no ancestry for the COVID data.

**Sample sizes** (cases/controls, as in the code's `n_cases` and N comments; I checked each against the HGI r4 page totals minus 23andMe). Ancestry shares are my computation from the contributing-study list on the HGI page:

| Code | Phenotype | Cases / controls | Ancestry and INTERVAL | File size |
|---|---|---|---|---|
| A1 | very severe respiratory confirmed vs not hospitalised | 269 / 688 | 4 studies; 20% of cases FinnGen; 0% non-EUR | 275.8 MB |
| A2 | very severe vs population, leave 23andMe | 4,336 / 623,902 | 10% of cases non-EUR; 38% of controls FinnGen | 383.8 MB |
| B1 | hospitalised vs not hospitalised | 2,430 / 8,478 | 27% of cases and 24% of controls non-EUR (MVP AFR/HIS, BRACOVID AMR, QGP Arab, GNH SAS, PMBB AFR); 21% of controls deCODE | 482.0 MB |
| B2 | hospitalised vs population, leave 23andMe | 7,885 / 961,804 | 19% of cases non-EUR; 25% of controls FinnGen, 28.5% deCODE | 383.2 MB |
| C1 | COVID vs lab/self-reported negative, leave 23andMe | 11,085 / 116,794 | 21% of cases non-EUR; 25% of controls deCODE; includes INTERVAL_EUR 161/1,119 | 435.7 MB |
| C2 | COVID vs population, leave 23andMe | 17,965 / 1,370,547 | 21% of cases non-EUR; 17% of controls FinnGen, 20% deCODE; includes INTERVAL_EUR 161/41,674 | 438.8 MB |
| D1 | predicted COVID from self-reported symptoms | 3,204 / 35,728 | 6 studies, all EUR | 366.5 MB |

**Where the data are:** the URLs above. I verified them on 2026-12-18: all 7 return HTTP 200, total about 2.77 GB. The data availability statement points to https://www.covid19hg.org/results/, and the r4 page lists these exact files plus b37 liftovers and .tbi indexes.

**Columns:** I fetched the first 64 KB of A1 and A2 and decompressed them. Header:
`#CHR POS REF ALT SNP all_meta_N all_inv_var_meta_beta all_inv_var_meta_sebeta all_inv_var_meta_p all_inv_var_het_p all_meta_sample_N all_meta_AF rsid`
- The HGI page defines ALT as the "effect allele (beta is for this allele)" and beta as "log(OR)".
- `all_meta_sample_N` is the per-variant total sample size, and it varies by variant (e.g. 12,486 vs 249,970 in the first rows of A2).
- `all_meta_AF` is the meta-analysis allele frequency.
- So the files have effect size, SE, effect allele, allele frequency and per-variant N: everything is present.
- HGI release note: AF filter 0.001 and INFO filter 0.6 per study before the meta-analysis.

**EUR-only alternatives:** the r4 page also offers EUR-only leave-23andMe files, but only for B2 and C2 (`COVID19_HGI_B2_ALL_eur_leave_23andme_20201020.txt.gz`, `COVID19_HGI_C2_ALL_eur_leave_23andme_20201020.txt.gz`). The authors did not use these.

## 7. Molecular side
**The data set:** plasma pQTLs from Sun et al. 2018, "Genomic atlas of the human plasma proteome" (INTERVAL).
- Platform: SomaLogic SOMAscan, aptamer-based. The assay version is not stated in this paper.
- Tissue: plasma.
- Sample size: the paper does not state it. The GWAS Catalog says "3,301 European ancestry individuals", and the code uses N = 3,300.
- Ancestry: European (INTERVAL blood donors, England).
- 3,156 probes were used in coloc.
- The other two proteomic data sets (Emilsson et al., AGES-Reykjavik; Suhre et al., KORA) were used only for the ABO-signal look-up (Supp 6), not in coloc.

**What the authors used:** an EBI-harmonised GRCh38 file set, `ftp://ftp-private.ebi.ac.uk/upload/otar_gen/sun_harmonised_38.tar.gz`. It was downloaded with `wget --user=<> --password=<>`, so it is **not public**.

**Public sources I checked:**
- **GWAS Catalog accession GCST005806** (the accession named in the paper's Data availability) is **one protein only**: PDK1.5227.60.3.
  - Folder listing (https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST005001-GCST006000/GCST005806/): `GCST005806_GRCh37.tsv.gz` (120 MB), `harmonised/GCST005806.h.tsv.gz` (291 MB, GRCh38), and **`meta_filtered_final.tar` (555,297,536,000 bytes ≈ 517 GB)**.
  - I fetched the first 4 KB and then 64 KB of the tar. It is the full original Sun et al. release, one folder per SOMAmer with one gzipped file per chromosome; the first member is `meta_filtered_final/DEFB134.10610.8.3/DEFB134.10610.8.3_chrom_21_meta_final_v1.tsv.gz`.
  - Columns of those files: `VARIANT_ID chromosome position Allele1 Allele2 Effect StdErr log(P)`. GRCh37 positions, lower-case alleles, **no allele frequency, no N**. These are all tested variants, not only significant ones.
  - The GRCh37 PDK1 file (GWAS-SSF) has `variant_id chromosome base_pair_location effect_allele other_allele beta standard_error log(P) p_value`.
  - The harmonised file has the `hm_*` columns, including `hm_effect_allele_frequency`. It is NA in the rows I saw, and no .tbi index is listed.
- **GWAS Catalog API v2** (`/api/v2/studies?pubmed_id=29875488`, all 33 pages fetched): **3,283 studies** for Sun et al. 2018.
  - All 3,283 have `full_summary_stats_available: True` and sample "3,301 European ancestry individuals".
  - I matched the SOMAmer ID in each trait name, e.g. "(ABO.9253.52.3)", to Supp 7: **all 3,156 probes used in coloc have their own catalogue accession with full summary statistics.** Examples: ABO.9253.52.3 = GCST90241428, FAS.9459.7.3 = GCST90243178, OAS1.10361.25.3 = GCST90240130, THBS3.8982.65.3 = GCST90243012. Accessions run GCST90240xxx–GCST90243xxx, plus GCST005806.
  - Example folder, ABO (https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90241001-GCST90242000/GCST90241428/): `GCST90241428_GRCh37.tsv.gz` (120 MB) and `harmonised/GCST90241428.h.tsv.gz` (291 MB, GRCh38). No .tbi index.
  - First 256 KB of the harmonised ABO file: all 25 columns present; `hm_beta`, `standard_error` and `hm_code` filled; **`hm_effect_allele_frequency` NA in all 8,464 rows read**.
  - The GRCh37 file has `variant_id` (NA), `chromosome`, `base_pair_location`, `effect_allele`, `other_allele`, `beta`, `standard_error`, `log(P)`, `p_value`.
- The old INTERVAL download page (https://www.phpc.cam.ac.uk/ceu/proteins/) now redirects to a generic Cambridge department page, so it is no longer usable.

**What is public:** full per-variant summary statistics for all tested variants are public (GWAS Catalog, per protein and as the 517 GB tar), with beta, SE, alleles and p. **Allele frequency and per-variant N are missing.** The authors filled them with gnomAD NFE AF and N = 3,300.

## 8. INTERVAL
**Yes:**
- **Molecular side:** the whole pQTL side (Sun et al. 2018) is INTERVAL. The Ethics section says: "All participants in the INTERVAL study provided informed consent… (11/EE/0538)".
- **GWAS side:** INTERVAL_EUR is also a contributing cohort to two of the seven COVID GWAS: C1 (161 cases / 1,119 controls) and C2 (161 / 41,674), per the HGI r4 page. Sample overlap with the 3,301 pQTL participants is therefore possible in C1/C2, though small in relative terms.
- **LD reference:** INTERVAL was not used. The authors used a 10k UK Biobank subsample, for GSMR only; coloc.abf uses no LD.

## 9. LD fit
- **Protein side:** perfect. It is INTERVAL itself.
- **COVID side:** mixed. These are multi-ancestry "ALL" meta-analyses (without 23andMe).
  - Non-European share of cases: 0% (A1, D1), 10% (A2), 19% (B2), 21% (C1, C2), 27% (B1).
  - Large isolate shares among controls, Finnish (FinnGen) plus Icelandic (deCODE): A2 38% (FinnGen only), B2 53% (25% + 28.5%), C2 37% (17% + 20%), C1 25% (deCODE), B1 24% (mostly deCODE).
  - The rest of the large European control sets is mainly UK Biobank (364k).
  - Under the form's scale, "mixed" means poor for the COVID side.
- **Worst-fitting:** B1 (hospitalised vs not hospitalised: 27% of cases and 24% of controls non-European, and small). Next are C2/C1 (21% non-European cases) and A2 (38% Finnish controls).
- A1 and D1 are European/Finnish but tiny (A1: 269 cases) and show no COVID signal in any window.

## 10. Published results we could compare against
**File:** `elife-69719-supp7.xlsx` (Supplementary file 7, "Proteome-wide genetic colocalisation results"), sheet `Sheet1`.
- Row 1 is the title "Protein-wide colocalisation analysis", row 2 the header, then **22,092 data rows** (22,094 sheet rows).
- Columns S–T hold a legend.

**Columns:**
- `nsnps`, `PP.H0.abf` … `PP.H4.abf`.
- `coloc_snp`: chr:pos:ref:alt in GRCh38, the SNP with the highest SNP.PP.H4.
- `left_trait`: `EnsemblID_SOMAmer_sun_pQTL`, e.g. `ENSG00000175164_ABO.9253.52.3_sun_pQTL`.
- `right_trait`: `EnsemblID_SOMAmer_COVID_<A1…D1>_h`.
- `rsid`.
- `mr_beta`, `mr_se`, `mr_lci`, `mr_uci`, `mr_p` (Wald ratio at coloc_snp).
- `cis-eqtl`, `missense`. These are filled only for the 9 rows with PP.H4 > 0.8, although the legend says "> 0.6"; the rest are "Not assessed".

**Completeness:** every row has all five PP values and nsnps; no blanks in any of the 17 columns. The PPs sum to 1 within 1.5e-7.

**Missing columns:** no region coordinates (but they can be rebuilt as TSS ± 1 Mb from the Ensembl ID and the OT 190505 gene index), no lead p-values per trait, and no sample sizes.

**Every tested pair is listed.** Evidence:
- The rows form the complete grid 3,156 probes × 7 outcomes.
- The minimum PP.H4 is 1.0e-52.
- PP.H0 > 0.5 in 5,734 rows.
- The Data availability statement says "no filters applied to colocalisation results".
- The table is sorted by PP.H4, descending.

**Other tables:**
- Supp 8 (`elife-69719-supp8.xlsx`): PheWAS for the 9 top SNPs of the 10 probes at PP.H4 > 0.6 (3,776 rows).
- Figures 2 and 5 show PP.H4 / log2(H4/H3) for selected pairs.
- No other table has coloc output. I grepped all supplement texts for "coloc" and "PP.H". Supp 5's single hit is a pasted mr_beta legend, and the MR tables Supp 2–4 carry no PP columns.

## 11. Code
Public: https://github.com/mohdkarim/covid_paper. It has 5 commits, 15–18 March 2021 (the preprint stage), and HEAD = 4ab9f9b17ffde57f7831ea555394290ba240a2b9. That is the revision archived on Software Heritage (`swh:1:rev:4ab9f9b…`); the SWH API returns it, dated 2021-03-18.

**It contains the coloc step.** The files:
- `coloc_pqtl_covid.R`: the coloc.abf call, input construction and single-SNP MR.
- `base file_for_cisMR_coloc_analysis.Rmd`: probe→Ensembl mapping, TSS ± 1 Mb windows, X/Y exclusion.
- `make_coloc_dataset_sun.R` and `make_coloc_dataset_covid.R`: BigQuery window extraction, gnomAD-NFE AF annotation, N = 3,300.
- `make_cis_dataset_sun.R`.
- `GSMR_coloc_COVID_analysis_codes.Rmd`: data download, formatting, GSMR commands (GCTA 1.93.2beta).

**Limits on running it:**
- It cannot be run as-is. It depends on Open Targets' private Google Cloud: BigQuery datasets `mohd_hypothesis.*`, `200201.variants`, `190505.genes`; the bucket `genetics-portal-analysis`; a service-account key.
- It also needs the password-protected EBI FTP Sun file, and a file `SOMALOGIC_GWAS_protein_info.csv` that is not in the repo.
- The logic is fully readable, though.

**Supporting files:**
- The OT Genetics gene index 190505 is public (https://ftp.ebi.ac.uk/pub/databases/opentargets/genetics/190505/lut/genes-index/, 16 JSON parts, about 10 MB).
- The OT 20.09 target-list URL in the code (`storage.googleapis.com/open-targets-data-releases/20.09/...`) now returns HTTP 400.
- This does not matter: Supp 7 already gives the Ensembl ID for every probe used.

**Code vs paper:** the code predates the revision (August 2021). Whether coloc was re-run after March 2021 is not stated. Supp 7's cis-eQTL/missense columns reflect the revision (the author response describes the switch to gnomAD-based annotation).

## 12. What a rerun would need, step by step
1. **COVID side:** download the 7 HGI r4 GRCh38 files listed in section 6 (about 2.77 GB total, public, verified online). Use REF/ALT as given; ALT is the effect allele. Per-variant N and AF are present.
2. **Protein side:** fetch the 3,156 SOMAmers named in Supp 7 `left_trait`. All are in the GWAS Catalog; the accession can be mapped via the API v2 trait names. There are three routes:
   - (a) The per-protein harmonised GRCh38 files: 291 MB for ABO, so about 0.9 TB for all 3,156. There is no tabix index, so whole files must be streamed and only the cis window kept.
   - (b) The per-protein GRCh37 files: 120 MB each, about 0.38 TB, plus liftover.
   - (c) Stream the 517 GB `meta_filtered_final.tar` (GRCh37, per chromosome) once, keeping only the cis chromosome of each probe.
   - Any route means streaming 0.4–0.9 TB, but only about 2 Mb per probe needs to be stored.
3. **Windows:** TSS ± 1 Mb from the public OT Genetics `190505` genes-index, keyed on the Ensembl IDs in Supp 7. The TSS source matters for exact `nsnps` agreement.
4. **Harmonisation issues:**
   - Sun files have no allele frequency and no N. Use N = 3,300 (as the authors did, or the true 3,301). For AF, to reproduce exactly, use gnomAD v2.1.1 NFE; or use INTERVAL AF from our reference.
   - The authors dropped protein-side variants without a gnomAD-NFE AF. Reproducing their variant sets needs that filter.
   - Align alleles on chr:pos:ref:alt. Apply the palindromic rule (99% strand consensus) and lift over if using the GRCh37 tar.
   - The original files have lower-case alleles, and their effect-allele convention (Allele1?) needs checking against the README.
5. **Reproduce coloc:** `coloc.abf` with default priors, beta/varbeta. Quant side with MAF and N, sdY estimated by coloc. cc side with s = 0.5 (irrelevant). Compare per pair against Supp 7 (PP.H0–H4 and nsnps for all 22,092 pairs).
6. **Conditional run:** COJO on both sides with INTERVAL LD.
   - Protein side: N = 3,301, INTERVAL, ideal.
   - COVID side: multi-ancestry, so the INTERVAL LD is a mismatch; the HGI r4 EUR-only files exist only for B2 and C2.
   - Expect the action at about 44 COVID loci and 115 pairs with both signals, 98 of them H3. These are concentrated at chr3p21 and the MHC.
7. **Nothing needs an application.** The INTERVAL download page is gone, but the GWAS Catalog holds everything. The authors' own harmonised Sun file is not public.

## 13. Verdict for our purpose
**good**

Strongest reasons for:
1. **Complete listing.** Every tested pair is listed with all five posteriors: 22,092 = 3,156 × 7, minimum PP.H4 1e-52, "no filters applied". The pairs were not pre-selected by MR or significance, so gains and losses can both be counted honestly.
2. **Region and inputs are fully pinned down** by public code: TSS ± 1 Mb, beta/SE, gnomAD-NFE MAF, N = 3,300, default priors, s = 0.5. Both data sets are public, with beta/SE/alleles; the COVID files also have AF and per-variant N. I verified both online.
3. **The pQTL side is INTERVAL itself**, a perfect LD match for our reference. There are 98 H3 calls and 115 pairs with evidence of signals in both traits, a real test bed for conditional coloc.

Strongest reasons against:
1. **Few signals on the COVID side.** HGI release 4 is old and underpowered. Only 326 of 22,092 pairs have a COVID signal (A1 and D1 none), at about 44 loci. Many of the interesting pairs cluster in two complex regions (chr3p21 and the MHC), so the number of independent loci where PWCoCo can change anything is small.
2. **LD mismatch on the COVID side.** These are multi-ancestry "ALL" meta-analyses: up to 27% non-European cases, and isolates (FinnGen plus deCODE) make up 25–53% of controls in A2/B2/C1/C2. COJO on these with English-donor LD may create artefactual conditional signals. EUR-only files exist only for B2 and C2. Sample overlap through INTERVAL in C1/C2 is minor.
3. **Data handling.** The Sun data are large (0.4–0.9 TB to stream, depending on the route) and lack allele frequency and N, so exact reproduction depends on re-creating the authors' gnomAD-NFE annotation and variant filter. The small pQTL sample (3,301) limits secondary-signal detection on the protein side. The seven outcomes overlap heavily (same cohorts), so the 22,092 tests are far from independent.

What could make the comparison unfair or uninteresting: the bulk of the 22,092 pairs have no COVID signal, so they will be unchanged. The headline numbers (9 colocalisations) are tiny, so "gained/lost" counts will be small and dominated by a few multi-gene loci. And the COVID-side LD mismatch can inflate apparent gains.

## 14. What you could not check
- **Coloc version:** not pinned in the paper or the code.
- **Whether coloc was re-run after the March 2021 code commit:** not stated. I could not compare against a run log.
- **Per-protein GWAS Catalog files:** I opened two folders and file heads (PDK1/GCST005806 and ABO/GCST90241428). For the other 3,154 probes, availability comes from the catalogue API flag, not from opening the files. I did not open the Sun et al. README for the effect-allele convention of `Allele1`/`Effect`.
- **Authors' inputs not public:** the harmonised Sun file (`sun_harmonised_38.tar.gz`, password-protected EBI FTP), the BigQuery tables and `SOMALOGIC_GWAS_protein_info.csv` are not public. So I cannot check the exact variant sets per window. The `_h` COVID BigQuery table layout (which column became `N_total`) is not documented; it does not affect cc coloc with beta/varbeta.
- **INTERVAL page:** https://www.phpc.cam.ac.uk/ceu/proteins/ no longer opens (it redirects to a generic department page).
- **OT target list:** the 20.09 target-list URL in the code returns HTTP 400.
- **Not used in coloc, not checked:** the Emilsson and Suhre data.
- **Full-text coverage:** all main-text sections, the decision letter and the author response (in the XML) were read. All supplement files are on disk (`data/suppl/P3144/`, 9 xlsx + transparent reporting form), and all were opened.

*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P1188. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P1188: deep read

## 1. Citation
- **Authors:** Nikolaos I. Panousis (first), Omar El Garwany, Andrew Knights, … Celine Gomez, Carl A. Anderson, Daniel J. Gaffney (last). There are 13 authors; Carl A. Anderson is the corresponding author.
- **Title:** "Gene expression QTL mapping in stimulated iPSC-derived macrophages provides insights into common complex diseases"
- **Journal:** Nature Communications 16: 7204 (2025). Published online 27 Aug 2025.
- **Identifiers:** DOI 10.1038/s41467-025-61670-9. PMCID PMC12391345. PMID 40866338.
- **Preprint:** bioRxiv 10.1101/2023.05.29.542425, as cited on the Zenodo records.
- **Sister paper:** P1156 (El Garwany et al., sQTL, same samples, Nat Commun 16: 7205).

## 2. One-paragraph summary
**The study (MacroMap):**
- iPSC lines from 209 HipSci donors were differentiated to macrophages. The donors are healthy, of European descent, and were recruited through the NIHR Cambridge BioResource.
- The cells were profiled by RNA-seq in 24 conditions:
  - precursors at day 0 and day 2;
  - naive cells at 6 h and 24 h;
  - 10 stimuli (IFNβ, IFNγ, IL4, R848, PIC, sLPS, P3C, CIL, LIL10, MBP), each at 6 h and 24 h.
- In total there are 4,698 libraries, with 174–202 genotyped donors per condition.
- cis-eQTLs (TSS ± 1 Mb) were mapped per condition with QTLtools 1.1: 10,170 eGenes in total.
- Response eQTLs were called with mashr in "common baseline" mode (baseline Ctrl_24).

**Where colocalisation sits:**
- It is the disease part of the paper (Results "Stimulation specific genetic regulation in disease", Fig. 4, the CTSA/CAD example, Suppl. Figs 7–10).
- Plain `coloc` v3.2-1 was run between each condition's eQTLs and 83 public GWAS.
- **Result:** 1,955 genes colocalise (PP4 > 0.75) in at least one condition with at least one trait. Only 631 of them colocalise in the naive conditions.
- 424 of the colocalising genes carry a reQTL.
- 998 genes reach PP4 ≥ 0.75 in MacroMap but PP4 < 0.5 in every GTEx tissue. For this comparison the same GWAS were also colocalised with GTEx eQTLs; that method is undescribed.
- Highlighted example: a CTSA reQTL (LIL10_24 / sLPS_24) colocalises with the CAD locus at 20q13.12 (rs3827066).

## 3. The colocalisation analysis that was run

### 3a. MacroMap eQTL (24 conditions) × 83 GWAS. LARGEST; the rerun target
**Software**
- Methods: "Colocalization analysis was performed with coloc v3.2-1". The Reporting Summary also says "coloc v3.2-1".
- Code (github.com/andersonlab/macromap_eqtl, `Coloc/`): `GWAS_run_coloc.R`, `functions_me.R`, Snakefiles and YAML configs. There is a twin set under `Coloc/harmonized/` for GWAS Catalog harmonised files.
- The call is `coloc::coloc.abf(...)` in `colocQtlGWAS_nikos()`.

**One-variant version**
- Yes, explicitly. Results: "posterior probability of sharing a single causal variant PP4 > 0.75".
- Discussion: "Lastly, as with many eQTL studies we assume a single causal variant per locus for colocalization."

**Priors**
- Methods: "using default priors". No numbers are given.
- Code: `coloc.abf` is called without `p1`/`p2`/`p12`, so the coloc 3.x defaults apply: p1 = 1e-4, p2 = 1e-4, p12 = 1e-5.

**Regions: the paper and the code differ**
- *Paper (Methods):*
  - GWAS "significant regions": all SNPs with P ≤ 5e-8 are merged with `bedtools merge -d 500000`, padded by 500 kb on each side, and re-merged.
  - "Next, we run coloc on a 2 Mb window centred on each lead eQTL".
  - The significant regions are used only to compute "the proportion of colocalized significant regions among all identified significant regions per GWAS" (Fig. 4b, c), and for the inclusion rule of ≥ 10 regions per GWAS.
  - In the figure script, four GWAS were dropped for having fewer than 10 regions (VITDL, COFF, POS, UPD). The bed files and the script that makes them are not in the repo.
- *Code (`coloc_config_MacroMap_*.yaml`: `coloc_window: 2e6`):*
  - The window passed to `constructVariantRanges()` is `start = pos - 2e6, end = pos + 2e6` around the condition's permutation lead variant (`Best_variant_in_cis`). That is ±2 Mb, not ±1 Mb.
  - The eQTL nominal files contain only variants within TSS ± 1 Mb: `run_eQTL_Gene_nominal.sh` uses `--window 1000000`, and phenotype start = end = TSS (`create_input_QTL.R`; also `phe_from = phe_to` in `Data/all_sentinel_ci_eqtls.txt`).
  - coloc uses only SNPs present in both data sets.
  - So **the variants actually used are the gene's whole cis window, TSS ± 1 Mb**, not a window centred on the lead eQTL. This fits `nsnps` in the repo's coloc output (median 3,532; see 10). `n_var_in_cis` in the QTLtools output is about 3,600.
- The window centre, and hence the pair list, is condition-specific. One gene–trait pair is tested once per condition (up to 24 times), each time with that condition's lead variant as centre.

**Which pairs were tested** (code: `prefilterColocCandidates(..., fdr_thresh = 1, overlap_dist = 2e6, gwas_thresh = 1e-5)`)
- **Per GWAS × condition:**
  - Every gene in that condition's permutation file with q < 1 (i.e. essentially every expressed gene, **no eQTL-significance filter**).
  - The gene is kept if its lead variant lies within 2 Mb of any GWAS SNP with P < 1e-5 in a `.top_hits` file.
  - There is no MR/SMR/TWAS pre-selection.
- **Filter after coloc** (`Figures/figure4abc_suppl7a_colocalization.R`):
  - `gwas_pval <= 5e-08`, where `gwas_pval` is the smallest GWAS P among HipSci-matched variants in lead ± 2 Mb;
  - `PP.H4.abf >= 0.75` (text: "> 0.75").
- **Consequence of the GWAS-lead definition:** in Suppl. Data 10, 4,356/18,946 rows (23%) have a `gwas_lead` more than 1 Mb from the TSS, so that variant was not in the coloc SNP set. For 929 of 3,823 gene–trait pairs this holds in every row.
- **Evidence that colocalising genes need not be eGenes:** in Suppl. Data 10, `qtl_pval` reaches 4.8e-4 (2,063 rows have P > 1e-5).
- **No minimum-SNP filter:** in the repo's RDS (see 10), `nsnps` goes down to 8, and 166 MacroMap rows have fewer than 20 SNPs.

**Inputs to coloc** (code)
- **eQTL side:**
  - `pvalues = p_nominal`, `N = N_qtl` (one value per condition, 174–202; `Data/samples_per_condition.RDS`), `MAF` = HipSci MAF, `type = "quant"`, `s = 0.5` (ignored).
  - `beta` is passed but **no `varbeta`**, so coloc 3.x uses the p-value/MAF/N approximation (`approx.bf.p`). No sdY is given; the phenotypes are inverse-normal (`--normal`).
- **GWAS side, default route:**
  - `beta = beta`, or `log(OR)` if beta has more NAs; `varbeta = se^2`; `type = "cc"`; `s = 0.5`; MAF = HipSci MAF.
  - **`type = "cc"` is used for every GWAS, including quantitative traits** (prior SD 0.2 on the file's own beta scale).
  - SNPs with missing SE are dropped.
- **GWAS side, p-value route** (`run_coloc_MacroMap_gwasN.snakefile`, `run_comm_EPIL`) for three GWAS without usable beta/SE: `pvalues`, `type = "cc"`, `s = 0.5`, `N` given on the command line.
  - EPIL N = 44,889. The GWAS Catalog gives 33,446 for this study; 44,889 is the "all epilepsy" total.
  - ALGAST N = 110,361. The GWAS Catalog gives 102,453.
  - **SSC N = 426,679.** The study's own README and the GWAS Catalog give 26,679, so this is apparently a typo.
  - The three command lines in the repo carry the `dry` flag. Whether exactly these N were used in the final run cannot be confirmed.

**Threshold**
- PP4 ≥ 0.75 (text "> 0.75"; Suppl. Data 12 "PP4 >= 0.75"; no row equals exactly 0.75) and GWAS lead P ≤ 5e-8.
- There is no H4/(H3+H4) rule and no LD check. In Suppl. Data 10 the minimum H4/(H3+H4) is 0.750, implied by PP4 ≥ 0.75.
- GTEx comparison: "PP4 < 0.5 across all GTEx tissues".

**Build and variant matching**
- GRCh38 throughout. HipSci GRCh37 genotypes were lifted with CrossMap 0.2.7 and filtered to INFO > 0.4 and MAF > 0.05.
- GWAS files were converted to GRCh38 (`*.sorted.38`). The conversion and liftover script is not public, and the tool is not stated.
- GWAS SNPs are matched to the HipSci variant list **by chr:pos only** (`summaryReplaceSnpId`, no allele check). The eQTL SNPs are matched by rsID.
- The GWAS MAF is replaced by the HipSci MAF.
- Only variants with HipSci MAF ≥ 5% enter coloc.

**MHC**
- Not stated (searched the full text for MHC/HLA). No exclusion in the code.
- Suppl. Data 10 has 192 rows (34 genes, 31 traits) with the GWAS lead in chr6:28.51–33.48 Mb (GRCh38), so the MHC was included.

### 3b. GTEx eQTL (49 tissues) × the same 83 GWAS
- Used only to define the 998 genes "not detectable in GTEx" (Suppl. Fig. 7).
- Methods do not describe it. Data version, window and code are **not stated**; the coloc scripts in the repo do not cover it (searched the repo for "GTEx").
- 49 tissues appear in the deposited RDS, which suggests GTEx v8. `Figures/Suppl.Fig6…R` reads `GTEx_v8`.
- The results sit in the same Zenodo file as 3a (see 10).

## 4. Numbers
**Total number of tests: not stated.**
- Searched the Methods, Results, Supplementary Information, Reporting Summary and the peer-review file. Not derivable from Suppl. Data 10, which lists only hits.
- Structure of the test space, from the code: (83 GWAS) × (24 conditions) × (genes whose condition-specific lead variant lies within 2 Mb of any GWAS SNP with P < 1e-5). Genes per condition are up to the 14,060 expressed genes.
- My order-of-magnitude guess (not from the paper): several million gene × condition × trait tests. The deposited results file (738 MB gzip, MacroMap + GTEx rows) would settle it.
- Lower bound from the repo RDS: for just the 998 "MacroMap-only" genes, 33,998 MacroMap tests passed the GWAS P ≤ 5e-8 filter. 4,510 of them have PP4 ≥ 0.75.

**Colocalised** (computed on Suppl. Data 10, `41467_2025_61670_MOESM12_ESM.xlsx`)

| Measure | Count |
|---|---|
| gene × trait × condition rows | 18,946 (unique; PP4 0.750–1.000) |
| gene–trait pairs | 3,823 |
| genes | **1,955** (Ensembl IDs; matches the text) |
| genes colocalised in Ctrl_6/Ctrl_24 | 631 (matches "631 eGenes") |
| traits with ≥ 1 colocalisation | 83 |
| conditions | 24 |
| distinct trait × GWAS-lead combinations | 2,547 |
| rows with PP4 > 0.8 | 15,620 (1,588 genes) |
| rows with PP4 > 0.9 | 8,490 (900 genes) |

- Genes per condition: 277 (Prec_D0) to 502 (IL4_24).
- Most colocalised genes per trait: SBP 263, DBP 231, LBM 217, WHR 161. Fewest: EPIL 3, LDLC 3, NERV 3, RISK 3.

**Loci**
- The total number of GWAS significant regions is not stated.
- The figure-script comment gives 2,173 colocalised regions summed over traits.
- Mean % of regions colocalised per category, from code comments: immune 27.0, blood 32.2, cancer 25.9, heart 22.5, neuro 21.2, other 23.4.

**Other reported numbers and internal inconsistencies**
- reQTL genes among colocalising genes: 424 (21.7%; 379 with a larger stimulated effect).
- The Discussion says "21.7% (617)". The code comment reads "617 to 424".
- MacroMap-only versus GTEx: the text says "998 eGenes (51% 988/1955)", Suppl. Fig. 7 says 988, and the code gives 998.
- The peer-review reply says 632 naive genes; the text says 631.

**GWAS categories** (from the `general_trait` column of Suppl. Data 10): 22 immune, 13 blood, 3 cancer, 11 heart, 15 neuro, 19 other. This matches the text.

## 5. Did the authors already go beyond one variant?
- **No, not for colocalisation.** Searched the full text, supplements, peer-review file and code for COJO/SuSiE/fine-map/eCAVIAR/enloc/PWCoCo/JLIM/SMR/TWAS; none are used.
- The eQTL mapping had a QTLtools conditional pass (forward–backward stepwise): 1,817 eGenes (18%) have more than one independent eSNP. These secondary signals were used only for mashr reQTL analysis (Suppl. Figs 4–5), not in coloc.
  - The list of conditionally independent eQTLs is public: `Data/all_sentinel_ci_eqtls.txt` in the repo (80,269 rows; condition, gene, variant, rank, forward/backward P and slope).
- Limitation sentence, in the Discussion and in the rebuttal to Reviewer 1: "Lastly, as with many eQTL studies we assume a single causal variant per locus for colocalization. These assumptions do not accommodate the multifactorial nature of gene regulation, where multiple variants can influence multiple genes and vice versa. This complicates the establishment of true causal relationships between genetic variants and gene expression."
- No reason is given for accepting the assumption.
- In Suppl. Figs 9–10 (CD80) the authors note that mashr shrinkage can hide reQTLs. This is unrelated to multiple causal variants.

## 6. GWAS side

### 6a. Sources
- **Suppl. Data 9** (`MOESM11_ESM.xlsx`, sheet `Supplementary_table_11_gwas_stu`, 83 rows) gives the abbreviation, trait, category, publication, GWAS Catalog accession and FTP path, or a UK Biobank code (`NEALE2_*` = Neale round 2; `SAIGE_*` = UKB-SAIGE PheWeb).
- The code's own list, `Data/gwas_files_all.txt` (87 rows; 4 later dropped), gives the **file actually used** and whether it went through the "myformat" or the "harmonized" pipeline.
- The paper says only "83 publicly available GWAS summary statistics (either from GWAS catalogue or from UK BioBank GWAS)". It does not describe columns or liftover.

### 6b. Discrepancies between Suppl. Data 9 and the code (important for a rerun)
- **Lipids (HDLC, LDLC, TCM, TRG):**
  - Suppl. Data 9 names Hoffmann 2018 (GERA; GCST007140–3; 87,819 people, 87% European). The FTP directories hold `GERA-*.tsv.gz`.
  - The code's files are named `…_Nat_Genet_Iotchkova_2016.sorted.38`. Iotchkova 2016 is UK10K/1000G-imputed, 35,981 Europeans (per PubMed); in the GWAS Catalog it is GCST006101, with no full summary statistics.
  - Check: Suppl. Data 10 gives LDLC P = 8.85e-48 for rs646776 (SORT1). The GWAS Catalog lists P = 5e-242 for rs646776 in GCST007141. **So the lipid GWAS actually used is not Hoffmann/GERA**, which supports the code's Iotchkova label.
- **T2D:**
  - Suppl. Data 9 names Suzuki 2019 (GCST007847; Biobank Japan, 191,764 Japanese). Its FTP directory holds the `BBJ_…` file.
  - The code's file is `Mahajan.NatGenet2018b.T2D.European.SNPID.sorted.38`, i.e. DIAMANTE European, GWAS Catalog GCST009379, 74,124 cases / 824,006 controls. Its catalog FTP directory returns 404.
  - Not resolved. The code label suggests European data were used.
- **AST:**
  - Suppl. Data 9 names GCST010043 (Han 2020; UKB + TAGC meta-analysis, multi-ancestry).
  - The code's file is `HanY_prePMID_asthma_UKBB` (UK Biobank only, per the README: OR, CI, EAF, P, N).
  - That UKB-only file is **no longer in the FTP directory**. Only the meta-analysis file (Z and P only, no beta/SE) and the README remain.
- **CKD:** the code uses `CKD_overall_ALL_…` (the CKDGen "ALL" file). The GWAS Catalog lists European plus unspecified-ancestry samples, including cohorts from China and Singapore.

### 6c. Verified availability
**Method**
- 65 GWAS Catalog accessions: GWAS Catalog REST API v2 (all report `full_summary_stats_available: true`). FTP directory listings fetched for all 65; all listed, none missing.
- UK Biobank sources: HTTP **HEAD requests only** (no file bodies):
  - UKB-SAIGE `pheweb.org/UKB-SAIGE/download/{411.4, 272, 272.1, 574, 562, 728.7, 728.71, 740}`: all 200, 642–657 MB each, no login.
  - Neale round 2 `broad-ukb-sumstats-us-east-1.s3.amazonaws.com/round2/additive-tsvs/{738, 1980, 6138_2, 20022_raw, 1180, 1970, 2010, 2040, 1990, 6138_1}.gwas.imputed_v3.both_sexes.tsv.bgz`: all 200, 532–595 MB each.
  - Which exact Neale phenotype file the authors used for AINC (code 738) is not stated.
- Sizes by HEAD for a few catalog files:

| File | Size |
|---|---|
| CAD harmonised | 408 MB |
| MONC harmonised (Astle) | 1.53 GB |
| BH harmonised | 1.68 GB |
| SBP raw | 136 MB |
| IBD raw | 318 MB |
| SSC raw | 472 MB |

**Columns:** data files were not opened (the headers-only rule). From READMEs I read:
- SSC: N = 26,679; P and OR. P1156 reports no SE and a missing second allele; not re-verified.
- EPIL: trans-ethnic METAL file with Z, weight, Freq1 and P; no beta/SE. This is why it goes through the p-value route.
- AST: as in 6b.
- CKD: beta, SE, Freq1, N.
- CAD: beta, SE, freq, P.
- The GWAS Catalog harmonised `.h.tsv.gz` files carry hm_chrom/hm_pos (GRCh38), alleles, beta/OR, SE, P and, where supplied, the effect-allele frequency.
- The "harmonized" pipeline reads the raw `beta`/`odds_ratio`/`standard_error` columns, not `hm_beta`. This does not matter for coloc.abf but does for COJO.

**GWAS table.** Discovery N and ancestry are from the GWAS Catalog API; "code input" is from `Data/gwas_files_all.txt`.

| Abbr | Suppl. Data 9 source | Discovery N; ancestry | Code input | Public file |
|---|---|---|---|---|
| AEZ | GCST003184 | 116,863; 88% EUR (Japanese, AA, Latino) | myformat `EAGLE_AD_no23andme…` | FTP OK, raw only |
| ALG | GCST005038 | 360,838; EUR | harmonized | FTP OK, harmonised |
| ALGAST | GCST007563 | 102,453; EUR (UKB) | myformat, p-value route N = 110,361 | FTP OK, raw only (no freq) |
| AS | GCST005529 | 25,764; 88% EUR, 12% EAS; ImmunoChip 129k SNPs | harmonized | FTP OK, harmonised |
| AST | GCST010043 | 536,345; 97% EUR | myformat `HanY_prePMID_asthma_UKBB` (UKB only) | used file no longer on FTP |
| CAST | GCST007800 | 314,633; EUR (UKB) | harmonized | FTP OK, harmonised |
| CD | GCST004132 | 40,266; EUR | myformat | FTP OK, harmonised |
| CELD | GCST005523 | 24,269; 97% EUR; ImmunoChip 140k | harmonized | FTP OK, harmonised |
| DIV | SAIGE 562 | UKB White British | myformat | HEAD 200 |
| FASC | SAIGE 728.7 | UKB White British | myformat | HEAD 200 |
| IBD | GCST004131 | 59,957; EUR | myformat | FTP OK, harmonised |
| MS | GCST005531 | 38,582; EUR; ImmunoChip 161k | harmonized | FTP OK, harmonised |
| OSTA | GCST007093 | 455,221; EUR (UKB) | myformat | FTP OK, raw only |
| OSTEA | SAIGE 740 | UKB White British | myformat | HEAD 200 |
| PALF | SAIGE 728.71 | UKB White British | myformat | HEAD 200 |
| PBC | GCST005581 | 11,375; UK; ImmunoChip 238k | harmonized | FTP OK, harmonised |
| PSR | GCST005527 | 33,394; EUR; ImmunoChip 111k | harmonized | FTP OK, harmonised |
| RA | GCST002318 | 80,799; 72% EUR, 28% EAS (trans-ethnic) | harmonized | FTP OK, harmonised |
| SC | GCST004030 | 14,890; EUR | harmonized | FTP OK, harmonised |
| SLE | GCST007400 | 18,264; EUR; ImmunoChip | myformat `SLE_stats.all` | FTP OK, zips only |
| SSC | GCST009131 | 26,679; EUR | myformat, p-value route N = 426,679 (sic) | FTP OK, raw only |
| UC | GCST004133 | 45,975; EUR | myformat | FTP OK, harmonised |
| BSC, EOSC, ERYC, GRAC, LEYC, LYMC, MCH, MONC, NETC, PLTC, WHTC, HEMO (Astle 2016) | GCST0046xx | 166,066–172,952; EUR; **UK Biobank + INTERVAL** | harmonized | FTP OK, harmonised (~1.5 GB each) |
| DBP / SBP | GCST006630 / 6624 | 757,601; EUR (UKB + ICBP) | myformat | FTP OK, raw only |
| BRCA / PRCA | GCST004988 / 6085 | 139,274 / 140,254; EUR | harmonized | FTP OK, harmonised |
| EDCA | GCST006465 | 54,884; EUR | myformat | FTP OK, harmonised |
| CAD | GCST005194 | 296,525; UK (UKB + CARDIoGRAMplusC4D) | harmonized | FTP OK, harmonised |
| CATH / DLM / HYPL | SAIGE 411.4 / 272 / 272.1 | UKB White British | myformat | HEAD 200 |
| HDLC / LDLC / TCM / TRG | GCST007140–3 (GERA) | 87,819; 87% EUR, per Suppl. Data 9 | myformat `…Iotchkova_2016` (35,981 EUR) | see 6b |
| IS / STR | GCST005843 / 5838 | 517,525 / 524,354; 85% EUR (trans-ancestry `*.TRANS.out`) | harmonized | FTP OK, harmonised |
| AINC, ANXF, ASQ, NERF, NERV, RISK, TENS | Neale 738, 1980, 6138_2, 1970, 2010, 2040, 1990 | UKB White British (~361k) | myformat | HEAD 200 |
| AZ | GCST007320 | 455,258; EUR | myformat | FTP OK, harmonised |
| COGP / DEPR / DEPRA / EDAT | GCST006572 / 5902 / 6475 / 3496 | 257,841 / 322,580 / 357,957 / 111,114; EUR | myformat | FTP OK, harmonised |
| EPIL | GCST007353 | 33,446; 83% EUR (trans-ethnic METAL) | myformat, p-value route N = 44,889 | FTP OK, raw only |
| INTEL / NEUR | GCST006250 / 5232 | 269,867 / 329,821; EUR | harmonized | FTP OK, harmonised |
| ALB | GCST006586 | 382,500; EUR (UKB) | harmonized | FTP OK, harmonised |
| BALD | GCST007020 | 205,327; EUR (UKB) | myformat | FTP OK, zip only |
| **BH** | GCST008053 | **49,796; 0% EUR (PAGE: AA, Hispanic, Asian, Native Hawaiian, Native American)** | harmonized | FTP OK, harmonised |
| BMI | GCST002783 | 238,944; 99% EUR (all-ancestries file, HapMap-era 2.55M SNPs) | harmonized | FTP OK, harmonised |
| BIRW / MEP / UDQ | Neale 20022_raw / 1180 / 6138_1 | UKB White British | myformat | HEAD 200 |
| CHSIS | SAIGE 574 | UKB White British | myformat | HEAD 200 |
| CKD | GCST008064 | 625,219; EUR + unspecified (incl. China/Singapore cohorts) | myformat `…_ALL_…` | FTP OK, raw only |
| GLAM | GCST009722 | 351,696; EUR (MTAG) | myformat | FTP OK, harmonised |
| INS / LBM / VARV / VATM | GCST007387 / 7063 / 8057 / 8744 | 453,379 / 155,961 / 408,455 / 325,153; EUR (UKB) | myformat | FTP OK, raw only |
| MICALB | GCST008791 | 348,954; multi-ancestry (EUR, AA, EAS, SAS, Hispanic) | myformat | FTP OK, raw only |
| T1D | GCST005536 | 29,652; EUR; ImmunoChip 136k | harmonized | FTP OK, harmonised |
| **T2D** | GCST007847 (BBJ, 191,764 Japanese) | — | myformat `Mahajan…T2D.European` | see 6b |
| VIT | GCST004785 | 40,258; EUR | myformat | FTP OK, per-chr files |
| WHR | GCST008996 | 697,734; EUR (GIANT + UKB) | myformat | FTP OK, raw only |

## 7. Molecular side
**MacroMap eQTL (the authors' own data)**
- **Design:** iPSC-derived macrophages from HipSci, 24 conditions.
- **Genotyped N per condition:** 174–202 (`Data/samples_per_condition.RDS`: PIC_6 174 … IL4_6/P3C_24 202). Suppl. Data 11 lists 177–206 RNA-seq libraries per condition, including lines without genotype concordance.
- **Ancestry** (computed on Suppl. Data 11, "HipSci Info", for the 205 lines that matched): ethnicity 139 "White – White British", 1 "White British", 4 "White – Other", 61 missing; predicted population 192 European, 4 "Ad Mixed American", 9 missing.
- **Assay:** RNA-seq 75 bp paired-end (modified Smart-seq2 and NEB Ultra II; library method as a covariate), STAR to GRCh38 with GENCODE v27, featureCounts.
- **Expressed genes:** 14,060 protein-coding/lincRNA genes.
- **Mapping:** QTLtools 1.1; cis TSS ± 1 Mb; `--normal`; 35–50 expression PCs plus 3 genotype PCs. Variants are HipSci imputed: INFO > 0.4, MAF ≥ 5%.
- **Full summary statistics:**
  - Where: Zenodo **10.5281/zenodo.7967759** (record "v1", 24 May 2023, CC-BY-4.0, **Open**).
  - Files: `MacroMap_eQTL_nominal_summary_stats.tar` (**60.1 GB**, md5 3e4d1949cca3d7fe9555910f51416b7d) and `MacroMap_eQTL_permuted_summary_stats.tar` (23.2 MB).
  - Verified on the landing page. The MacroMap portal's Downloads page links "Full eQTL summary statistics" to the same record.
  - **No application or login is required (as stated).** A HEAD request on the file URL returned 403 to my script; Zenodo blocks scripted clients. The download itself was therefore not confirmed.
- **Columns: not verified.**
  - Suppl. Data 12 reproduces the README. It says the nominal results are "nominal and not adjusted", that "snp.info.txt.gz contains … major and minor alleles, as well as the reference (REF) and alternate (ALT) alleles", and that "beta values … are calculated based on the REF/ALT alleles".
  - From the code, the nominal pass is `--nominal 1`, i.e. all variant–gene pairs in the cis window. The pipeline output carries the gene, TSS, distance, variant ID (rsid_chr_pos), position, nominal P, beta and best-hit flag. An SE was derived from P and beta (`calculate_stderr_nominal.R`, F-test with residual df; SE set to 0 when NA).
  - Whether the deposited files include the SE column, MAF and N is unknown. N per condition is in the repo RDS (above).
- **Caution:** the Zenodo concept's **latest version (10.5281/zenodo.11563707, "v2", June 2024) holds only expression matrices** (raw counts 174 MB, TPMs 1.0 GB, filtered TPMs 544 MB). The eQTL statistics and the coloc results are only on the older version records.
- Raw RNA-seq (EGA EGAS00001002268 / EGAD00001015380) and genotypes (EGA EGAD00010000773; EVA PRJEB11749) are controlled access. They are not needed and were not touched.
- MacroMap is not in the eQTL Catalogue: not in its study list per a web search. The authors only state the intention to add it.

**GTEx eQTL (comparison only):** version and files not stated; see 3b.

## 8. INTERVAL
- **Yes, on the GWAS side.** The 12 Astle et al. 2016 blood-cell-trait GWAS (BSC, EOSC, ERYC, GRAC, HEMO, LEYC, LYMC, MCH, MONC, NETC, PLTC, WHTC) are a GWAS "in the UK Biobank and INTERVAL studies … 173,480 European-ancestry participants" (PubMed abstract, doi:10.1016/j.cell.2016.10.042).
- Not checked for INTERVAL contribution: Evangelou 2018 BP (UKB + ICBP), CAD 2017 and the others.
- **eQTL side:** not INTERVAL. The HipSci donors came through the NIHR Cambridge BioResource.
- **LD reference:** coloc.abf needs none. The locus plots used locuscomparer with 1000 Genomes "EUR" (`population = "EUR"` in `locus_compare_functions.R`).

## 9. LD fit
- **eQTL side:** British donors of European descent, so an English blood-donor panel fits very well. Caveats: n ≈ 190 per condition and MAF ≥ 5% only.
- **Very good:**
  - the 18 UK Biobank Neale/SAIGE GWAS;
  - the 12 Astle blood traits (UKB + INTERVAL);
  - OSTA, CAST, ALGAST, ALB, BALD, INS, LBM, VARV, VATM, PBC (UK), SBP/DBP, DEPR, EDAT;
  - the AST file actually used (UKB only).
- **Good (north-west European meta-analyses):** IBD/CD/UC, ALG, SC, MS, PSR, SLE, SSC, T1D, BRCA, PRCA, EDCA, AZ, INTEL, NEUR, GLAM, WHR, VIT, COGP, DEPRA, CAD, and lipids if Iotchkova.
- **Weaker:**
  - AEZ (12% non-EUR); AS (12% EAS); CELD (small Indian subset);
  - IS/STR (trans-ancestry files, 15% non-EUR); EPIL (trans-ethnic METAL, 17% non-EUR);
  - CKD ("ALL" file); MICALB (multi-ancestry);
  - lipids if they really are GERA (13% non-EUR);
  - BMI (all-ancestries file, ~1% non-EUR, but HapMap-era SNP density).
- **Poor:**
  - RA (28% East Asian);
  - T2D if Suppl. Data 9 is right (100% Japanese);
  - **worst-fitting: BH, height from PAGE (Wojcik 2019, GCST008053). It has no European samples at all** (AA, Hispanic/Latino, Asian, Native Hawaiian, Native American).
- **Sparse ImmunoChip coverage:** AS, CELD, MS, PBC, PSR, T1D and SLE (110–240k SNPs).

## 10. Published results we could compare against
**Suppl. Data 10** (`41467_2025_61670_MOESM12_ESM.xlsx`, sheet `Supplementary_table_10_colocali`)
- 18,946 data rows × 19 columns, one per gene × trait × condition.
- Columns: `condition_name, gwas_trait, general_trait, phenotype_id` (Ensembl, unversioned), `HGNC, chr, TSS, strand, qtl_lead, qtl_lead_pos, qtl_pval, gwas_lead, gwas_lead_pos, gwas_pval, PP0, PP1, PP2, PP3, PP4`.
- Missing: `nsnps`, the window coordinates, and the window-centre SNP (`snp_id`).
- **It lists only hits:**
  - minimum PP4 = 0.750023 (all rows ≥ 0.75);
  - maximum `gwas_pval` = 4.99e-8;
  - the caption (Suppl. Data 12) says "colocalization results of the MacroMap study (PP4 >=0.75)", and the legend says "reporting regions with colocalization posterior probability (PP4) > 0.75".
  - **Losses cannot be counted from it.**
- PP0–PP4 sum to 1 in every row.
- 42 HGNC cells were converted to dates by Excel (SEPT/MARCH genes); the Ensembl IDs are intact.
- I could reproduce from it the paper's 1,955 genes and 631 naive genes, and the CTSA rows (LIL10_24 PP4 = 0.9945; sLPS_24 0.9825).

**Full results: deposited publicly, but the file content is unverified**
- **Zenodo 10.5281/zenodo.10797132** (record labelled "v2", 8 Mar 2024, CC-BY-4.0, Open).
  - One file: `MacroMap_GTEx_coloc_results.txt.gz`, **738.3 MB**, md5 5c9c95b35e420080148387e7454304f6. No README on the page.
  - Data availability: "full colocalization results are available from Zenodo (10.5281/zenodo.7967759)". That DOI is the v1 record, which does *not* contain the file.
  - Suppl. Data 12 and the repo README point to record 10797132 for this file. The peer-review rebuttal: "we have added all colocalization analysis data to Zenodo (https://zenodo.org/records/10797132)".
  - The file URL returned 403 to a HEAD request, so its rows and columns were not inspected.
- **Indirect evidence that the file lists every tested pair with all PPs:**
  - The figure script `rbind`s `MacroMap.coloc.gz` and `GTEx.coloc.gz` and filters by PP4 only afterwards. The Zenodo file name matches this combination.
  - The repo's `Data/df_ds_final_075macromap_05GTEx.RDS` (read in R) is a subset of that table: the 998 genes, any PP4, GWAS P ≤ 5e-8. It has 65,618 rows (33,998 MacroMap, 31,620 GTEx over 49 tissues).
  - Its columns are `condition_name, phenotype_id, snp_id` (window centre), `nsnps, PP.H0.abf … PP.H4.abf, qtl_pval, gwas_pval, qtl_lead, gwas_lead, chr, gwas_lead_pos, qtl_lead_pos, gwas_trait`, plus annotations.
  - MacroMap PP4 ranges from 0 to 0.99998 (29,488 rows < 0.75). `nsnps` has median 3,532 and range 8–17,178. There is exactly one row per gene × trait × condition.
  - So the underlying table is unfiltered. It is very likely, though not verified, that the Zenodo file is the full list of tests (MacroMap + GTEx), including pairs whose GWAS lead P > 5e-8, with `nsnps` and PP.H0–H4.

## 11. Code
- **Repository:** https://github.com/andersonlab/macromap_eqtl. Public, no licence file, last push Feb 2025.
- **Contents:** the coloc step (`Coloc/GWAS_run_coloc.R`, `Coloc/functions_me.R`, two Snakefiles, 6 + 6 YAML configs with the trait lists per run, the p-value-route Snakefile and commands); eQTL mapping scripts; mashr; and figure scripts. `Figures/figure4abc_suppl7a_colocalization.R` contains the post-filters and the counts 1,955, 998, 424 and 379.
- **Not in the repo:**
  - the GWAS formatting/liftover scripts ("myformat", `.top_hits` and `.sorted.38` files);
  - the GWAS list files the configs point to;
  - the per-condition sample-size files (but `Data/samples_per_condition.RDS` gives N);
  - the HipSci variant-info file;
  - the bedtools region script and `.final_regions.bed`;
  - the GTEx coloc run.

## 12. What a rerun would need
1. **eQTL statistics:** `MacroMap_eQTL_nominal_summary_stats.tar` (60.1 GB; Zenodo 7967759, download by browser because scripts get 403) and the permuted tar (23 MB), for the condition-specific lead variants. Then check the files for the SE column and `snp.info.txt.gz` (alleles, MAF). N per condition is in the repo RDS.
2. **Published results:** `MacroMap_GTEx_coloc_results.txt.gz` (738 MB; Zenodo 10797132). Split it into MacroMap and GTEx rows; the MacroMap rows are those whose `condition_name` is one of the 24 conditions.
3. **GWAS:**
   - 65 GWAS Catalog files, about 0.1–1.7 GB each; harmonised GRCh38 `.h.tsv.gz` exist for 42 of them.
   - 10 Neale (~0.55 GB each) and 8 SAIGE (~0.65 GB each) files, all verified as served without login.
   - Need resolving first:
     - **lipids:** Iotchkova 2016 (not in the GWAS Catalog FTP; source not checked) or GERA;
     - **T2D:** Mahajan 2018 European (DIAGRAM site, not checked) or BBJ;
     - **AST:** the UKB-only Han file is no longer on the FTP.
4. **Harmonisation:**
   - lift b37 raw files to GRCh38, or lift the eQTL data back to b37 to match the INTERVAL panel;
   - GWAS matched by position only;
   - no allele frequency in several files (the authors used HipSci MAF anyway);
   - SE missing for SSC (OR + P) and RA (OR + CI); beta/SE missing for EPIL (Z) and the AST meta file;
   - SSC second allele reportedly missing (per P1156);
   - quantitative traits on raw scales (SBP/DBP mmHg, BIRW kg, Neale raw phenotypes);
   - ImmunoChip sparsity.
   For COJO/PWCoCo, allele-aligned beta + SE + N are needed on both sides.
5. **To reproduce the published numbers:**
   - coloc.abf with default priors;
   - eQTL as P-value + HipSci MAF + N (quant); GWAS as beta/SE with type "cc", s = 0.5;
   - pairs = genes whose condition-specific lead variant lies within 2 Mb of any GWAS SNP with P < 1e-5;
   - effective variant set = gene TSS ± 1 Mb ∩ GWAS (MAF ≥ 5% in HipSci);
   - post-filter: GWAS min P in lead ± 2 Mb ≤ 5e-8 and PP4 ≥ 0.75; drop VITDL/COFF/POS/UPD.
6. **Nothing needs an application** for the summary-level rerun.

## 13. Verdict for our purpose
**good**, with caveats. It is provisional on the contents of the 738 MB Zenodo results file, which I could not open.

Strongest reasons for:
1. The authors' own eQTL nominal statistics are public and open (all variants in the cis window, 24 conditions). The coloc code is public and readable, with default priors and plain coloc.abf. The full coloc output, including the low-PP4 rows, very probably is deposited (Zenodo 10797132), so gains *and* losses can be counted.
2. Pairs are not pre-selected: no eQTL significance filter and no MR/TWAS. The 18% of eGenes with conditionally independent secondary eQTLs (the list is public in the repo) mark exactly where PWCoCo could change calls.
3. The GWAS are mostly European/British and public: 18 UKB files and 12 Astle traits that include INTERVAL itself. The eQTL donors are British.

Strongest reasons against:
1. **GWAS provenance is unreliable.** Suppl. Data 9 disagrees with the code for lipids (shown to be wrong for LDL), T2D and AST, and the AST file used is gone. The formatting/liftover scripts are private. N for SSC in the p-value route is apparently mistyped (426,679 vs 26,679). Some GWAS are non-European: BH (PAGE, 0% EUR), RA, the MEGASTROKE trans-ancestry files, EPIL, MICALB, CKD-ALL.
2. **Odd coloc set-up that has to be copied to reproduce, and that blurs a fair comparison:**
   - eQTL input is P-values with no varbeta;
   - all GWAS are typed "cc";
   - matching is by position only;
   - the real window is the whole TSS ± 1 Mb cis window, not the stated "2 Mb centred on the lead eQTL";
   - the GWAS significance filter uses a lead variant that lies outside the coloc SNP set in 23% of the published hits;
   - the number of tests is never stated.
3. **Scale and redundancy:**
   - probably millions of tests over 24 highly correlated conditions × 83 traits;
   - a 60 GB eQTL download;
   - n ≈ 190 per condition with MAF ≥ 5%, so eQTL-side conditioning will be noisy and mostly the GWAS side will gain secondary signals.

A sensible scope would be a subset, e.g. the 12 Astle traits plus IBD/CD/UC/CAD in Ctrl_6/Ctrl_24 and a few stimulated conditions.

## 14. What you could not check
- **Zenodo files:** HEAD on `…/records/10797132/files/MacroMap_GTEx_coloc_results.txt.gz` and `…/records/7967759/files/MacroMap_eQTL_nominal_summary_stats.tar` returned 403 to curl. I did not retry or work around this. The landing pages (7967759, 10797132, 11563707, and 10797132/latest) opened through WebFetch.
  - Unverified: the columns and row count of the coloc file; whether it contains every test; the columns of the eQTL tar (SE, alleles, MAF).
- **GWAS data files:** not opened, by the headers-only rule. Columns come only from small README files and from the P1156 note (marked as such).
  - Not checked: where the Iotchkova 2016 lipid and the Mahajan 2018 T2D summary statistics are now hosted.
  - The GWAS Catalog's per-variant summary-statistics API is retired (HTTP 410), so I could not look up single variants. I used the catalog's top-association list for the LDL check instead.
- **Not in the repo:** the GWAS conversion/liftover code, the `.top_hits` files, the gwas list files, the region bed files and the GTEx coloc code. So the exact candidate-pair count, the region totals and the GTEx method cannot be reconstructed.
- **Data supplements read:** Suppl. Data 1–8 (DE/GO/Reactome) and 11 (metadata) are unrelated to coloc. Suppl. Data 11 was used for counts. All supplement files are on disk. The Supplementary Information (differentiation protocol and figure legends 1–10), the Reporting Summary and the peer-review file were read in full.
- **Oddity:** the Reporting Summary mentions "differential splicing analyses" and "sQTL analyses … Supplementary Figure 28", which looks copied from the sister sQTL paper.
- **Instruction-like text:** none in the paper, the supplements or the web pages. The PubMed tool's output carried a "legal notice" demanding attribution. I treated it as tool text; I cite the DOI above anyway.

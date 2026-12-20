*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P0054. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P0054: deep read

Sources read:
- Published full text, all of it: `data/fulltext/P0054.xml.gz` (Main, all Results, the whole Methods, Discussion, availability statements, Extended Data captions, reference list).
- All four supplement files, as text:
  - MOESM1: Supplementary Information, Supplementary Notes 1–5 and Supplementary Tables 8–9.
  - MOESM2: Reporting Summary.
  - MOESM3: Peer Review File. Every reviewer comment and author reply on colocalisation, windows, fine mapping and data release was read.
  - MOESM4: the xlsx. Supplementary Tables 2, 4, 6 and 7 were computed on the original file.
- Extended Data Fig. 8 image (`41586_2026_10721_Fig14_ESM.webp`).
- Preprint P1524 (medRxiv v2, `data/fulltext/P1524.xml.gz`), used where marked.
- Analysis code on GitHub (populationgenomics/saige-tenk10k `coloc/`, populationgenomics/sv-workflows `str/coloc/`, powellgenomicslab/tenk10k_phase1 `12_coloc/`).
- Zenodo API and landing page, GWAS Catalog v2 API and FTP listings, Gymrek-lab download page, EGA metadata API.
- Link checks fetched headers only. No data file bodies were downloaded.

## 1. Citation
- Authors: Anna S. E. Cuomo (first) … Joseph E. Powell (last); 44 authors (Garvan Institute / UNSW, Centre for Population Genomics, Australia; D. G. MacArthur second-to-last).
- Title: "Rare and common genetic variants shape single-cell immune gene expression".
- Journal: Nature 659(8140): 417 (2026; online 28 Oct 2026).
- DOI: 10.1038/s41586-026-10721-2. PMCID: PMC13754577. PMID: 42951973.
- Preprint, P1524: Cuomo et al., "Impact of rare and common genetic variation on cell type-specific gene expression in human blood", medRxiv 10.1101/2025.03.20.25324352 (v2).
- Companion TenK10K paper on GWAS integration by MR and colocalisation: Henry, Senabouth et al., medRxiv 10.1101/2025.08.28.25334614. This is P1184 in our triage, a separate study, not read here beyond its abstract.

## 2. One-paragraph summary
TenK10K phase 1 is the flagship paper of an Australian population single-cell cohort:
- 5.44 million PBMCs from 1,925 European-ancestry donors (TOB 950, BioHEART 975), with matched 30× WGS on GRCh38.
- Cells were typed into 28 immune cell types.
- cis-eQTLs were mapped per cell type with SAIGE-QTL, a Poisson mixed model on single-cell counts. Window: gene body ±100 kb, variants with MAF ≥ 1%. Result: 154,932 eGene–cell-type pairs at FDR < 5% covering 17,674 eGenes. Rare-variant burden/SKAT tests were also run.
- SuSiE fine-mapping of the eQTLs alone found further signals (+24,925 non-primary signals in 7,131 eGenes).
- Other analyses: cell-type specificity, NK cell-state interaction eQTLs and csaQTLs (GeNA).

Colocalisation is one Results section:
- `coloc.abf` between the per-cell-type eQTLs and 60 GWAS: 16 diseases plus 44 UK Biobank White-British blood-count and serum traits.
- Each test is one gene × cell type × trait, using the eQTL cis window (gene ±100 kb). Only genes that are eGenes in that cell type are tested, and only windows that contain a GWAS variant with P < 5e-8.
- Reported: 60,458 gene–cell-type–trait combinations with PP4 ≥ 0.8, covering 5,287 genes.
- The colocalisations are used to argue that disease-relevant eQTLs are cell-type specific, with examples: OSM in NK cells for IBD, IGHG4 in memory B cells for Alzheimer's disease, TNFSF15 in dendritic cells for IBD, and others.

Smaller colocalisation side-analyses:
- all-cell-type pseudobulk eQTLs × the same traits;
- csaQTLs × blood-trait GWAS;
- csaQTL × eQTL.

## 3. The colocalisation analysis that was run

### 3A (LARGEST). Single-cell eQTL (28 cell types) × 60 GWAS traits
- **Software and version:**
  - R `coloc`, function `coloc.abf`, v.5.2.3 (Methods: "Colocalization was performed using the coloc.abf function from COLOC (v.5.2.3)").
  - The call is made from Python through rpy2 inside Hail Batch jobs: populationgenomics/saige-tenk10k `coloc/coloc_runner.py` (disease GWAS) and `coloc/coloc_ukbb_runner.py` (UKB traits). The call is `coloc.abf(dataset1=gwas_r, dataset2=eqtl_r)`.
  - The runtime image is CPG's `r-meta`; its coloc version is not visible. The repo env `envs/coloc-env.yml` in tenk10k_phase1, which is used for the csaQTL coloc, pins r-coloc 5.2.3.
- **One-variant version stated explicitly?**
  - The paper never names the single-causal-variant assumption.
  - Closest sentence (Results): "We found strong colocalization, indicating that the trait and cell-type-specific gene expression are driven by the same variant (posterior probability of a shared causal variant (PP H4) ≥ 0.8)".
- **Priors:**
  - Not stated in the published paper or in the preprint. I searched for prior, p12, "default" and 10−5.
  - Peer Review File, author reply to Referee 2, minor point 7: "We used the default prior probabilities: p1 = p2 = 10-4; p12 = 10-5. We have now clarified this in the text (Methods; lines 1,420-1,421)". That sentence is NOT in the published Methods.
  - The code passes no `p1`/`p2`/`p12`, so the coloc defaults 1e-4, 1e-4, 1e-5 apply. Verified in `coloc_runner.py` and `coloc_ukbb_runner.py`.
- **Regions:**
  - Paper: not stated explicitly in the Methods. The Zenodo file is "colocalisation results using COLOC based on the 100kb common variant sc-eQTL results".
  - Code: the window is gene-centred, the same as the eQTL cis window: `start = gene start − 100,000`, `end = gene end + 100,000` (`--cis-window-size` default 100000).
  - Gene coordinates come from the AnnData var table: `300libraries_n1925_adata_raw_var.csv`, and for UKB `..._harmony_filtered_vars_all_genes.csv`. The paper's gene annotation is GENCODE v44 / Ensembl 110.
  - GWAS variants inside that window are intersected with the eQTL variants of that gene. Windows of neighbouring genes overlap. Regions are not defined around GWAS lead variants or LD blocks.
- **Which pairs were tested:**
  - Paper (Results): "We restricted the analysis to common eGenes (FDR < 5%) and genomic regions with at least one genome-wide significant GWAS variant (P < 5 × 10−8)."
  - Code, per cell type:
    - Read that cell type's gene-level file and keep genes with `ACAT_p < 0.05`. The code comment says "filter for sc-eQTLs with p-value < fdr_threshold", and the argument is named `--fdr-threshold`.
    - For each kept gene, skip it if the GWAS has no rows in gene ±100 kb, or if `min(p_value) > 5e-8` in that window.
    - Otherwise run one coloc. This is repeated for all 28 cell types × every trait (shell wrappers `multi_pheno_coloc_runner.sh`, `multi_pheno_ukbb_coloc_runner.sh`).
  - Check on the supplement: all 25,106 distinct gene–cell-type pairs in Supplementary Table 6 are among the 154,932 FDR < 5% eGene–cell-type pairs of Supplementary Table 4, with 0 exceptions. This supports the paper's statement that a gene is tested only in the cell types where it is an FDR < 5% eGene, not in all cell types where it is expressed. The authors' reply on IGHG4 agrees: "the gene is not sufficiently expressed in any other cell type … so was not tested".
  - So the tested universe is at most 154,932 eGene–cell-type pairs × 60 traits = 9,295,920, reduced to the windows with a GWAS hit.
  - Filters before coloc:
    - eQTL variants: MAF > 0.01, non-missing beta, duplicate IDs removed.
    - GWAS rows with beta = 0 and varbeta = 0 removed, duplicate IDs removed.
    - No minimum variant count: Table 6 has `nsnps` from 6 to 10,259, median 634; 202 colocalised rows have < 50 variants.
  - No MR/SMR/TWAS pre-selection.
  - For UKB traits the significance check runs on a combined SNP+STR GWAS file (`white_british_{pheno}_snp_str_gwas_results_hg38_{chrom}`, built by sv-workflows `ukbb_str_snp_maker.py`). A window can therefore qualify through an STR alone. STR IDs cannot match eQTL IDs, so STRs do not enter the coloc itself. The paper says "(SNPs and indels only)".
- **Inputs to coloc:**
  - eQTL, as stated in the paper: `type = "quant"`, "providing N and MAF rather than sdY as single-cell expression was not normalized and modelled as a Poisson distribution by SAIGE-QTL". The code adds beta = SAIGE `BETA`, varbeta = `SE²`, N = SAIGE `N` column (per variant), and MAF = min(`AF_Allele2`, 1 − AF). Betas are on the Poisson-model scale.
  - Disease GWAS (code only): beta, varbeta, `type = "cc"`. No case fraction `s`, no N, no MAF.
  - UKB traits (code only): beta, varbeta, `type = "quant"`, `sdY = 1`.
- **Threshold:**
  - Results says PP4 ≥ 0.8. The figure legends and the Table 6 caption say "PP4 > 0.8". The minimum PP4 in Table 6 is 0.8000066.
  - No H4/(H3+H4) rule, no LD check, no SNP.PP.H4 rule.
- **Genome build:**
  - GRCh38 throughout on the eQTL side.
  - UKB GWAS were lifted hg19 → hg38 by the authors' pipeline: sv-workflows `str/coloc/liftover.py`, an rsID-keyed BED `ukbb_snp_chr_pos_hg38_liftover.bed` on a private bucket. The paper does not mention a liftover.
  - Disease GWAS: GWAS Catalog harmonised files (`*.h_parsed.tsv`). IBD and IgAN use authors' parsed files (see 6).
- **Variant matching:**
  - Not stated in the paper.
  - Code: exact string match on `snp` IDs. eQTL IDs are `chr{CHR}_{POS}_{REF}_{ALT}` from the SAIGE `MarkerID`. UKB GWAS IDs are `chrom_pos_REF_ALT` from the plink2 REF/ALT after liftover. No allele flipping is needed, because `coloc.abf` does not use the sign.
  - Anomaly in the published table: in Supplementary Table 6 every one of the 60,458 "top GWAS variant" IDs has its two alleles in alphabetical order. Only 32,171 of the "top eQTL variant" IDs do. In 11,301 rows the top GWAS and top eQTL variants are at the same position with the allele order reversed; in 13,455 rows the IDs are identical.
  - So the GWAS IDs in the table were rebuilt with sorted alleles somewhere in the reporting step. I could not determine whether the coloc run itself matched on such IDs. The script that made Table 6 is not public (`plotting_notebooks/coloc_figures/README.md` is a 26-byte stub).
  - A rerun must match on position plus the unordered allele pair.
- **MHC:**
  - Not stated in the paper or the code.
  - Not excluded: 1,784 Table 6 rows (341 disease, 1,443 UKB) have the top eQTL in chr6:28.51–33.48 Mb (GRCh38).

### 3B. All-cell-type pseudobulk eQTL × same traits (comparison only)
- SAIGE-QTL was run on the mean expression per individual across all 28 cell types. Coloc was run "with the same settings" (preprint) on 21,192 genes tested in both analyses (Methods).
- Results only in Extended Data Fig. 8b, as bar charts per trait. They are not in a supplementary table, and pseudobulk summary statistics are not listed on Zenodo.
- The reported fold-changes conflict:
  - Results: "5.2-fold larger".
  - Discussion: "on average 2.6 times as many".
  - Author reply to Referee 1, comment 26: "16,995, compared to 3,609 … an average of 2.6 fold".

### 3C. csaQTL (GeNA fixed-phenotype summary statistics) × blood-trait GWAS
- Methods: "coloc.abf … using default parameters"; PP4 > 0.8.
- GWAS: the 44 UKB traits plus 26 Vuckovic et al. 2020 blood traits.
- Code (`tenk10k_phase1/cell_state_abundance_qtl/GeNA/12_coloc/12.05_coloc.py`):
  - window: lead csaQTL ±100 kb;
  - csaQTL MAF > 0.05;
  - csaQTL `type = "quant"` with N (`OBS_CT`) and MAF (`A1_FREQ`);
  - GWAS `type = "cc"` even for quantitative blood traits.
- Result (author reply to Referee 1, comment 30): 6 unique lead csaQTLs colocalise with at least one GWAS. Highlighted example: LYZ missense 12:69350234:C:A, monocyte count/% PP4 > 0.99.

### 3D. csaQTL × eQTL
- Code: `12.05_coloc_eqtl.py`.
- Example: the LYZ csaQTL with the LYZ eQTL in HSPCs, PP4 = 0.92 (Supplementary Fig. 36).
- Only a handful of lead csaQTLs were tested.

## 4. Numbers
- **Tests run:** NOT stated anywhere. I checked the paper, preprint, Supplementary Information, Reporting Summary, Peer Review File, Zenodo description and code.
  - Upper bound: 154,932 eGene–cell-type pairs × 60 traits = 9,295,920. The actual count is the subset of pairs whose gene ±100 kb window holds a GWAS variant with P < 5e-8 for that trait. It cannot be derived from the supplement, because Table 6 holds hits only.
  - Fig. 5b / Extended Data Fig. 8a give per-trait proportions of GWAS loci with at least one coloc event, not counts.
  - The full count should be in Zenodo `coloc_100kb.zip` (see 10), which was not opened. By file size only (626.5 MB compressed, versus a few MB for the 60k-row hit list), it is probably well above 10^6 tests. This is unverified.
- **Colocalised (PP4 ≥ 0.8):** 60,458 gene–cell-type–trait rows. Computed on the original xlsx: 60,458 data rows, all distinct.
  - Genes: 5,287 distinct Ensembl genes. The text says both 5,287 and "5,288 colocalizing genes".
  - Gene–trait pairs: 16,995 distinct (text: 16,993).
  - Gene–cell-type pairs: 25,106 distinct.
  - Cell types: all 28. Largest CD4_TCM with 4,182 rows; smallest ASDC with 265.
  - Traits: all 60.
  - Disease traits: 5,491 rows, which matches the text. They contain 1,090 distinct genes, whereas the text says 1,469 genes, a discrepancy I could not resolve.
  - Blood serum traits: 27,585 rows. Full blood counts: 27,382 rows. Both match the text once Plateletcrit, Mean corpuscular Hb and Haematocrit are counted as "serum", as drawn in Extended Data Fig. 8a.
  - Largest traits: lymphocyte count 2,241, platelet count 2,222, plateletcrit 2,198. Smallest: type 1 diabetes 28, COVID-19 42, lymphoma 44.
  - PP4 distribution: ≥ 0.9: 38,594; ≥ 0.95: 22,825; ≥ 0.99: 6,649. PP3 > 0.1 in 15,564 rows.
  - Invalid rows: 19 rows for ENSG00000166710 in Plasmablast (19 UKB traits) have PP.H1 = 1 and PP.H4 = 1, so their PPs sum to 2. This is a numerical artefact.
- **Cell-type specificity:** 7,521 of the gene–trait pairs (44%) colocalise in only one cell type, and 13,073 (77%) in at most four.
- **csaQTL colocalisation:** 164 lead csaQTLs tested; 6 colocalise.

## 5. Did the authors already go beyond one variant?
No, not for colocalisation.
- No coloc-SuSiE, SuSiE-coloc, COJO/PWCoCo, conditional coloc, eCAVIAR, fastENLOC or masking was used in any GWAS integration.
- SuSiE was run for the eQTLs alone, added at revision:
  - `susieR` 0.14.2, `susie_rss`, L = 10, SAIGE Z-scores, per-cell-type N, in-sample LD.
  - Finding: "an extra 24,925 (a 16% increase) non-primary … eQTL signals for 7,131 eGenes (40.4%)".
  - It was never combined with the GWAS. Its 95% credible sets are on Zenodo (`susie_summary.zip`).
  - Supplementary Note 5 warns that "SuSiE uses a linear assumption, which is violated by the Poisson model used in SAIGE-QTL". The same caveat applies to COJO on these betas.
- A single conditional test appears only in the rare-variant SH2D2A example, conditioning on the top common variant.
- No sentence names the one-variant assumption as a limitation. I searched for "assum", "single/one causal", "multiple causal" and "limitation"; the Discussion's limitations concern the specificity framework.
- Relevant reviewer exchanges:
  - Referee 1, comment 31: "Overall for GWAS integration, I think the authors used only 1 approach and it is fairly outdated compared to the number of eQTL-GWAS tools available now." The authors deferred to the companion paper: "Henry*, Senabouth* et al. focus on the causal relationships between single-cell eQTLs and GWAS loci". That is P1184, which uses MR and colocalisation; whether it uses a multi-signal coloc was not checked.
  - Referee 2 on the ±100 kb window: "Excluding those high-LD variants can bias downstream applications such as colocalisation and fine mapping." The authors released ±1 Mb summary statistics but kept coloc on ±100 kb.
  - Reviewers asked for fine mapping of the eQTLs, not for multi-signal coloc.
- What the multi-signal work changed: nothing for colocalisation, since it was not applied. The SuSiE result implies that at least 40% of eGenes have more than one signal in at least one cell type, which is where the one-variant coloc is most likely to fail.

## 6. GWAS side
The paper lists the traits with references. Accessions come from the code, which is an earlier run list, or from my GWAS Catalog v2 API lookups by PubMed ID. The paper names no accessions.

For every GWAS file I checked only the landing page or FTP listing. No file header was read.
- Code evidence for UKB columns: `liftover.py` reads `ID, REF, ALT, BETA, SE, P` from the Gymrek plink2 files.
- Code evidence for disease files: the parsed versions carry `chromosome, position, snp, beta, varbeta, p_value`.
- Allele frequency and per-variant N in the source files: not verified.

| Trait | Reference | File / accession | n and ancestry (GWAS Catalog) | Availability checked |
|---|---|---|---|---|
| Alzheimer's | Bellenguez 2022 | GCST90027158 (code) | 39,106 clinical + 46,828 proxy cases, 401,577 controls; EUR | FTP: GRCh38 file + harmonised `.h.tsv.gz` |
| Asthma | Tsuo 2022 (GBMI, multi-ancestry) | not stated, not in code | Catalog GCST90255667 multi-ancestry; "full sumstats: False" in Catalog | source not stated |
| Breast cancer | Michailidou 2017 | GCST004988 (code) | 76,192 cases / 63,082 controls; EUR | harmonised file listed |
| COVID-19 | HGI 2020 paper cited | GCST011071 (code) = HGI release 5 "COVID-19" | 29,071 EUR cases / 1,559,712 controls plus AMR, EAS, SAS, AFR, Arab, admixed | FTP listing OK |
| Crohn's disease | Liu 2023 (EAS+EUR) | file not stated; Catalog GCST90446792 (EAS+EUR), GCST90446793 (EAS) | mixed | Catalog: sumstats available |
| IBD | Liu 2023 | code: `ibd_EAS_EUR_SiKJEF_meta_IBD.tsv` (EAS+EUR meta); Catalog GCST90292538 | 14,393 EAS + 30,713 EUR cases | FTP listing OK |
| Ulcerative colitis | Liu 2023 | file not stated; Catalog GCST90446794 (EAS+EUR) | mixed | — |
| IgA nephropathy | Kiryluk 2023 | code: `Kiryluk_IgAN_parsed.tsv`, source not stated | Catalog GCST90308721–4 (EUR / EAS / mixed), "full sumstats: False" in Catalog | source not stated |
| Lung cancer | McKay 2017 | GCST004748 (code) | 29,266 / 56,450; EUR | listed |
| Malignant lymphoma | Sakaue 2021 | GCST90018878 (code) | EUR 3,546 cases (UKB + FinnGen) + EAS 335 cases (BBJ) | FTP: GRCh37 + harmonised |
| Multiple sclerosis | IMSGC 2013 (ImmunoChip) | not in code; Catalog GCST005531 | 14,498 / 24,091; EUR | file `imsgc_2013_24076602_ms_efo0003885_1_ichip.sumstats.tsv.gz`: ImmunoChip, not genome-wide |
| Parkinson's | Nalls 2019 | GCST009325 (code) | 15,056 cases + 18,618 proxy cases / 449,056 controls; EUR | listed |
| Prostate cancer | Wang 2023 (multi-ancestry) | GCST90274713 (code) | EUR 122,188 cases + AFR 19,391 + EAS 10,809 + Hispanic 3,931 | listed |
| Rheumatoid arthritis | Ishigaki 2022 | GCST90132223 (code; EUR-only entry) | 22,350 / 74,823; EUR | FTP: GRCh37 + harmonised |
| SLE | Bentham 2015 | code: `bentham_2015_26502338_sle_parsed.tsv`; Catalog GCST003156 | 5,201 / 9,066; EUR; 644,674 SNPs | harmonised listed |
| Type 1 diabetes | Chiou 2021 | not in code; Catalog GCST90014023 | 18,942 / 501,638; EUR (Finland, Ireland, UK) | harmonised listed |
| 44 UKB blood counts and serum traits | Margoliash et al. 2023 (Gymrek lab), UKB White British, plink2 SNP/indel GWAS | `https://margoliash-et-al-2023.s3.amazonaws.com/associations/white_british_{phenotype}_snp_gwas_results.tab.gz` | sample size not stated in this paper (not checked); White British only | HEAD 200 OK for lymphocyte_count, platelet_count, c_reactive_protein: ~2.50 GB each, Last-Modified 1 Jul 2024. Coordinates hg19 per lab README (STR files) and per the authors' liftover script |

- The code's disease list also contains colorectal cancer, non-Hodgkin lymphoma, myeloproliferative neoplasms, lymphocytic leukaemia and nephrotic syndrome. These do not appear in Table 6.
- The preprint Methods lists colorectal cancer among the "16" diseases, which is 17 names.
- So the public run script is not the final trait list.
- The csaQTL analysis (3C) also used 26 Vuckovic 2020 blood-trait GWAS. The file source is not stated beyond the reference; the code has `12.01_ prepare_gwas_vucovic.R`.

## 7. Molecular side
- **Data:** TenK10K phase 1 single-cell cis-eQTLs, 28 PBMC cell types.
  - Cohorts: TOB (Tasmania; self-reported British, Scottish or Irish ancestry) and BioHEART (Sydney; cardiac patients).
  - Samples: 1,925 donors of European ancestry by PCA. Per-cell-type N is 751 (ASDC) to 1,925 (Supplementary Table 2).
  - Platform: 10x 3′ GEX HT v3.1 with 30× WGS (DRAGEN/GATK, GRCh38).
  - Model: SAIGE-QTL Poisson mixed model on raw counts. Covariates: sex, age, 7 genotype PCs, 5 expression PCs, cohort, % mitochondrial reads and total counts. Variants: MAF ≥ 1%, missingness < 15%, gene body ±100 kb.
- **Full per-variant statistics (ALL tested variants):** Zenodo 10.5281/zenodo.18221260 (CC-BY 4.0, open; version 2 of concept 17474112).
  - `common_all_cis_pvalues_100kb.zip`, 16,559,137,990 bytes: "full summary statistics for common variant cis eQTL mapping with a +/- 100kb window (one file for each of the 28 immune cell types)". HEAD check 200 OK, length matches the API.
  - The ±1 Mb version: `part1–7_common_all_cis_pvalues_1Mb.zip`, about 129.7 GB in total. It is not used for coloc.
  - `rare_all_cis_pvalues_100kb_single_variant_test.zip`: 23.5 GB.
  - Gene-level top variants: `common_variant_gene_level_results_with_annotated_fails.zip`, 10 MB.
  - `susie_summary.zip`: 60 MB.
  - Non-converged genes: `results_iscovariateoffset_true.zip`. These are 0.27% of gene–cell-type pairs, e.g. ITGA4 in CD14 monocytes. They were excluded from the main results and coloc.
  - Whole deposit: 15 files, 170.6 GB.
- **Columns:** not opened. The coloc code reads `CHR, POS, MarkerID (chr:pos:ref:alt), BETA, SE, AF_Allele2, N` from these per-gene SAIGE outputs. SAIGE also writes `p.value`. So effect size, SE, effect-allele frequency and per-variant N are present if the deposited files keep the SAIGE format; that was not verified.
- **Effect scale:** betas are on the Poisson (log-rate) scale, not on a normalised linear scale.
- **Individual-level data:** EGA EGAS50000001653 (scRNA-seq) and EGAS50000001654 (WGS). The metadata API answers, the data are released (27 Feb 2026), and access is controlled (managed access via DAC).

## 8. INTERVAL
- No data set in the colocalisation is from INTERVAL.
- The eQTLs are Australian.
- The 44 traits are UKB-only GWAS from Margoliash et al.
- The disease GWAS are consortium or biobank meta-analyses. Their constituent cohorts were not checked one by one, and the paper names none.
- The csaQTL side-analysis used the Vuckovic 2020 GWAS. Whether those include INTERVAL is not stated in this paper and was not checked.
- No LD reference panel was used: `coloc.abf` needs none.

## 9. LD fit
- **eQTL side:** Australians of European ancestry, mostly British/Irish-descended (TOB selection criterion). The fit to English blood donors should be good to very good.
- **UKB traits:** UK Biobank White British. Very good.
- **European disease meta-analyses:** Alzheimer's, breast and lung cancer, Parkinson's, RA (EUR entry), SLE, T1D (includes FinnGen), MS (ImmunoChip). Good.
- **Mixed ancestry:**
  - IBD (code file is the EAS+EUR meta);
  - Crohn's and UC (Liu 2023, file not stated; the Catalog offers EAS+EUR or EAS-only);
  - prostate cancer (multi-ancestry, including about 81k African-ancestry participants);
  - lymphoma (EUR+EAS);
  - COVID-19 HGI R5 (multi-ancestry, about 95% EUR, includes Finland and Iceland);
  - asthma (GBMI multi-ancestry, file not stated);
  - IgAN (file not stated; the published meta is EUR+EAS).
- **Worst-fitting:** the prostate cancer multi-ancestry GWAS (GCST90274713), followed by the IBD/CD/UC EAS+EUR meta-analyses.

## 10. Published results we could compare against
**A. Hits only:** `data/suppl/P0054/41586_2026_10721_MOESM4_ESM.xlsx`, sheet `Supplementary Table 6`.
- Size: 60,460 rows = caption + header + 60,458 data rows.
- Caption: "List of colocalization events at PP4>0.8".
- Columns: `Gene (Ensembl ID) | Number of variants tested by COLOC | PP(H0) | PP(H1) | PP(H2) | PP(H3) | PP(H4) | Cell type | Chromosome | Top eQTL variant | top GWAS variant | Trait name`.
- PP.H0–H4 and nsnps are given for every row.
- The region is not given explicitly. It is derivable as gene ±100 kb from GENCODE v44 coordinates.
- Trait identifier: plain-text trait name only, with no accession.
- Hits only: the minimum PP4 is 0.8000066, no row is below 0.8, and the caption says so.
- Allele-order anomaly in the "top GWAS variant" IDs: see 3A.

**B. Probably every tested pair:** Zenodo `coloc_100kb.zip`.
- Size 626,505,208 bytes, md5 c627f1c4…; identical in both Zenodo versions.
- Description: "colocalisation results using COLOC based on the 100kb common variant sc-eQTL results. The files are organised by trait, cell type and chromosome."
- Evidence that it holds all tested pairs rather than hits:
  - The runner writes one TSV per tested gene × cell type × trait, with nsnps and PP.H0–H4 and no PP4 filter. The parser (`sv-workflows/str/coloc/coloc_results_parser.py`) concatenates all of them.
  - The authors told reviewers the deposit contains the "complete summary statistics … as well as fine-mapping and colocalization results". Referee 1 later wrote "The zenodo release has been verified".
  - A hits-only table would be a few MB, about 100× smaller.
- Not verified by opening it:
  - Zenodo's server-side preview refused: "Too many files inside the ZIP file".
  - Downloading the body was out of scope.
- So the number of rows, the columns, and whether failed or skipped tests are recorded are all unconfirmed.

**C. Pseudobulk colocalisations:** Extended Data Fig. 8b, bars only. Not tabulated.

## 11. Code
Public, and it contains the coloc step:
- `https://github.com/populationgenomics/saige-tenk10k/tree/main/coloc` (MIT licence; HEAD 200):
  - `coloc_runner.py` (disease), `coloc_ukbb_runner.py` (UKB);
  - shell wrappers looping over the 28 cell types × traits;
  - README.
  - These scripts settle the window (gene ±100 kb), the priors (defaults), the pair selection (eGenes per cell type; at least one GWAS P < 5e-8 in the window), the inputs (described in 3A) and the matching (by ID string).
- GWAS preparation: `https://github.com/populationgenomics/sv-workflows/tree/main/str/coloc`:
  - `liftover.py`: UKB hg19 → hg38 by rsID BED;
  - `ukbb_str_snp_maker.py`, `catalog_sharder.py`, `coloc_results_parser.py`.
- Not found in these repos:
  - the parser that made the disease `*.h_parsed.tsv` files;
  - the script that built Supplementary Table 6.
- csaQTL coloc: `https://github.com/powellgenomicslab/tenk10k_phase1/tree/main/cell_state_abundance_qtl/GeNA/12_coloc`.
- All pipelines run on CPG's Google Cloud (`analysis-runner`, `gs://` paths in private buckets). They are readable but not runnable as-is.
- Mismatch: the trait list in the run scripts differs from the published 16 diseases (see 6).

## 12. What a rerun would need, step by step
1. **eQTL statistics:** download Zenodo `common_all_cis_pvalues_100kb.zip` (16.6 GB). Also get `common_variant_gene_level_results_with_annotated_fails.zip` (10 MB) and `susie_summary.zip` (60 MB).
2. **Pairs to test:** take the 154,932 FDR < 5% eGene–cell-type pairs from Supplementary Table 4 (on disk), plus GENCODE v44 gene start/end for the gene ±100 kb windows.
3. **Published reference and pair list:** download Zenodo `coloc_100kb.zip` (626 MB). This gives the exact list of tested pairs and every PP; use it to reproduce, and to count gains and losses.
4. **UKB GWAS:** download the 44 Gymrek UKB SNP GWAS files from S3, about 2.5 GB each, about 110 GB in total. Lift hg19 → hg38; the authors' rsID-to-hg38 BED is private, so rebuild it. Keep REF/ALT orientation consistent with the WGS REF.
5. **Disease GWAS:**
   - Use GWAS Catalog harmonised files for the accessions in 6.
   - Choices to make, because the paper does not state them: asthma (GBMI file, not in Catalog), Crohn's and UC (EUR-only or EAS+EUR), IgAN (Kiryluk file, not in Catalog), MS (ImmunoChip only), COVID-19 (which HGI R5 phenotype).
6. **Harmonisation issues:**
   - Match variants on position plus the unordered allele pair. The published IDs are inconsistent in allele order.
   - Expect liftover strand and REF swaps.
   - Disease GWAS carry no case fraction in the published run. For COJO they need per-variant N and allele frequency, which harmonised Catalog files may lack or impute. For UKB, an A1 frequency column is not confirmed.
7. **Conditional method (COJO):**
   - eQTL betas are Poisson-scale; the authors themselves note SuSiE's linear assumption is violated. COJO's joint model would be applied to non-linear effect estimates, so a sensitivity check is advisable.
   - In-sample eQTL LD needs EGA controlled access, which is an application. INTERVAL as LD reference is a reasonable proxy for this British-descended Australian cohort and for UKB.
   - Mixed-ancestry disease GWAS will fit INTERVAL LD poorly; restrict to the EUR or UKB traits.
8. **Scale:** up to about 9.3 M tests, realistically on the order of 10^6. This is feasible with a fast implementation but large. A UKB-only subset (44 traits, 54,967 published hits) is a natural first target.

## 13. Verdict for our purpose
**good** (the 44 UK Biobank White-British traits alone would come close to excellent).

Strongest reasons for:
1. Very large, systematic, unselected design. Every FDR eGene–cell-type pair is tested against every trait with a genome-wide-significant variant in its window. There is no MR/SMR pre-selection, so gains and losses are both countable.
2. Everything needed is public:
   - all-variant eQTL statistics, 28 cell types, on Zenodo;
   - very probably every tested pair's PP.H0–H4 on Zenodo;
   - the exact coloc code, with default priors and a fixed gene ±100 kb window;
   - SuSiE credible sets showing at least 40% of eGenes carry more than one signal.
3. LD fit: 44 of 60 traits are UK Biobank White British, which fits an English blood-donor panel very well, and the eQTL cohort is British/Irish-descended European.

Strongest reasons against:
1. eQTL effects come from a Poisson mixed model (SAIGE-QTL). Effect sizes are on a log-rate scale with unknown sdY, so COJO-style conditioning assumes a linear model these betas violate. The authors flag the same problem for SuSiE.
2. The all-pairs deposit was not opened. Its content, row count and handling of skipped or failed tests are unverified. The published supplementary table is hits only. Several reporting inconsistencies exist:
   - allele-order mismatch in the variant IDs;
   - 19 rows whose PPs sum to 2;
   - disease gene count 1,090 versus 1,469 in the text;
   - pseudobulk fold 5.2× versus 2.6×.
3. Weaker disease side:
   - several GWAS are mixed-ancestry (prostate, IBD/CD/UC, lymphoma, COVID-19, asthma) or ImmunoChip-only (MS);
   - some files are unspecified (asthma, CD, UC, IgAN);
   - per-cell-type eQTL N is small (751–1,925);
   - the narrow ±100 kb window truncates signals, which conditioning cannot recover.

What could make the comparison unfair or uninteresting:
- The deposit could hold fewer pairs than were tested.
- Conditioning on Poisson-scale betas may produce artefacts that are not real gains or losses.
- Mixed-ancestry GWAS would make INTERVAL LD inappropriate on the GWAS side.

## 14. What you could not check
- **Contents of `coloc_100kb.zip`:** file list, row count, columns, whether all tested pairs are present. The Zenodo preview refused ("Too many files inside the ZIP file"), and downloading the body was not allowed. So the number of tests remains unknown.
- **eQTL file headers:** the 16.6 GB zip was not opened; column names are inferred from the coloc code.
- **GWAS file headers:**
  - UKB S3 files: only HEAD checks, so allele-frequency and N columns and the build of the SNP files are not verified.
  - GWAS Catalog files: FTP listings only.
  - UKB GWAS sample sizes: not checked.
- **Which files were used** for asthma, Crohn's, UC, MS and T1D, and the source of the Kiryluk IgAN and Liu IBD parsed files. They are not in the paper, and the public run script predates the final trait list.
- **Gene-level eGene filter:** whether the `ACAT_p` column that the coloc code thresholds at 0.05 is a raw p-value or a q-value. The file was not opened. Table 6 is consistent with FDR < 5% filtering.
- **The script that built Supplementary Table 6:** not public. So I could not tell whether alphabetical allele IDs were used in the actual coloc matching.
- **Companion study P1184** (Henry et al., MR + coloc): only the Europe PMC abstract was read.
- **Figures:** the Fig. 5 webp and Supplementary Fig. 23–28 images were not inspected, except Extended Data Fig. 8. medRxiv was not visited; the local preprint XML was used.
- **Text that read like instructions:** none found in the paper, supplements or web pages.

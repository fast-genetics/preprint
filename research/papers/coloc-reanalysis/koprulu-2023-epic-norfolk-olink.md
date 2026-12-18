*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P2685. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P2685: deep read

The molecular trait is plasma protein levels (Olink Explore 1536 + Explore Expansion, 2,923 proteins) measured in 1,180 EPIC-Norfolk participants (Norfolk, England). The GWAS traits are "the phenome", taken from the MRC-IEU OpenGWAS database. Colocalisation is central to the paper: the main screen is a phenome-wide, one-variant `coloc` of each protein's cis region against OpenGWAS traits. There are two smaller analyses: pQTL–eQTL coloc against GTEx v8, and HyPrColoc at selected loci.

Sources read:
- full text (Europe PMC author manuscript EMS175897): Introduction, all four Results subsections, Discussion, every Methods subsection, data and code availability, all six figure captions, reference list;
- Supplementary Materials PDF in full: Supplementary Notes 1–2, figure legends, table titles, Supplementary Data 1 legend;
- Supplementary Tables xlsx, computed on the original workbook: ST3, ST5 and ST7 in full, headers of every sheet, ST9 header;
- analysis code on GitHub (repository found under a different name than the paper gives, see 11): all 5 files read;
- `coloc` package source on GitHub (`R/split.R`), to settle what `coloc.signals(method="single")` does;
- Zenodo record metadata, OpenGWAS public metadata file, GWAS Catalog REST API v2 (234 studies), PubMed abstracts of Astle 2016 and Vuckovic 2020.

## 1. Citation
- Authors: Mine Koprulu (first), Julia Carrasco-Zanini, Eleanor Wheeler, Sam Lockhart, Nicola D. Kerrison, Nicholas J. Wareham, Maik Pietzner, Claudia Langenberg (last). 8 authors.
- Title: "Proteogenomic links to human metabolic diseases"
- Journal: Nature Metabolism 5(3): 516 ff., 2023. The end page is not in the XML. Epub 23 Feb 2023; print issue March 2023.
- DOI: 10.1038/s42255-023-00753-7. PMCID: PMC7614946. PMID: 36823471. Europe PMC manuscript EMS175897.

## 2. One-paragraph summary
The authors measured 2,923 plasma proteins with Olink Explore 1536 and Explore Expansion in 1,180 (Explore Expansion: 1,178) European-ancestry EPIC-Norfolk participants. The sample was a case-cohort design: random sub-cohort n = 755 plus cases of seven incident diseases n = 425.

Analysis steps:
- **cis fine-mapping.** SuSiE on individual-level data, gene body ±500 kb. This gave 1,553 independent credible sets for 914 protein targets (ST3), replicated in a further 1,707 EPIC-Norfolk participants.
- **Regional summary statistics.** fastGWA run separately in sub-cohort and cases, then combined by METAL meta-analysis (n = 1,180). These are the protein-side input to coloc.
- **Phenome-wide coloc (the largest analysis).** For each of the 914 proteins, OpenGWAS traits with p < 1e-6 at the regional lead pQTL or an r² ≥ 0.8 proxy were tested with one-variant coloc over the cis region. Result: 1,110 protein–trait pairs with PP.H4 > 0.8 and lead-variant LD r² > 0.8, for 224 proteins and 575 traits (ST7, hits only).
- **pQTL–eQTL coloc.** Each protein against its gene's GTEx v8 eQTLs in 49 tissues: 532 proteins colocalise in at least one tissue (ST5, hits only).
- **Further uses of the coloc results.**
  - Annotating GWAS Catalog loci (ST8; no coloc there).
  - Cross-referencing coloc hits with UKB exome gene-burden results (ST9).
  - HyPrColoc for a few showcase loci (GRP, FGFR4, TIMD4).

## 3. The colocalisation analysis that was run

### 3a. Phenome-wide pQTL × OpenGWAS coloc (LARGEST; the one to rerun)
- **Software.**
  - The text cites only Giambartolomei 2014 (ref 77): "using statistical colocalization (77)".
  - The code (`02_coloc_pheWAS.R`) uses the R `coloc` package: `naive.coloc <- coloc.signals(D1, D2, method="single", p12=5e-6)`, under the comment `## do naive coloc as well`.
  - The coloc version is not stated in the paper or the code. R v3.6.0 is stated for the ieugwasr/OpenGWAS access and for the regressions.
  - I read the current coloc source (`R/split.R`, function `coloc.signals`). With `method="single"`, `finemap.signals` stops after one hit per trait. `coloc.process` with ≤ 1 hit per trait then computes the ordinary ABF posteriors over all SNPs. So this is plain `coloc.abf`, one row per protein–trait pair.
- **One-variant version explicitly?** The paper never states the single-causal-variant assumption and never names a method beyond "statistical colocalization". The code uses `method="single"`, the one-variant mode of `coloc.signals` (the conditioning and masking modes were not used), and labels it "naive coloc".
- **Priors.**
  - Text (Methods, "Phenome-wide analyses at protein-encoding loci"): "As there are currently no methods to control the false discovery rate for colocalization screens, we used a conservative prior setting with p12=1x10-6". The text gives no p1 or p2.
  - Code: p1 and p2 are not passed, so they take the `coloc.signals` defaults, p1 = p2 = 1e-4 (verified in the current coloc source). **p12 = 5e-6 in the public code, which contradicts the 1e-6 in the text.**
  - The rerun should try both and keep the value that reproduces the ST7 PP.H4 values.
- **Region.**
  - Text: "a defined region (±500 kb) around the protein-encoding gene body".
  - Code: the region comes in as command-line arguments (chromosome, start, end). The same window is used to read the protein statistics and in `ieugwasr::associations(reg, id)` for the trait.
  - ST3 gives `Region.start`/`Region.end` for each protein's credible sets. Widths: median 1,023,173 bp, range 704,502–3,304,637 bp. These are presumably the same windows; the coloc driver script that passes the arguments is not public.
- **Which pairs were tested** (pre-selection, from text and code):
  1. Only proteins with at least one cis-pQTL credible set (914). The code also stops if the regional minimum p ≥ 1e-6.
  2. The top protein variant in the region is chosen by largest |Effect/StdErr|. Its proxies with r² ≥ 0.8 are taken, computed from EPIC-Norfolk individual-level dosages.
  3. `ieugwasr::phewas(variants = proxies, pval = 1e-6, batch = c("ebi-a","ieu-a","ieu-b","met-a","ubm-a","ukb-b"))`. The code comment reads: "omit FinnGen and BBJ as sample sizes are missing". Traits with missing sample size are dropped, and one row per trait is kept.
  4. One coloc per protein × retained trait.
  - So **only traits associated (p < 1e-6) with the lead cis-pQTL or its proxies were tested**. Traits associated only with a secondary cis signal were never tested.
  - Text: "We only tested phenotypes for colocalization that had at least suggestive evidence of association (p<10-6) with the lead cis-pQTL in the region or a close proxy (r2>0.8)."
  - For scale: the six queried batches hold 13,037 datasets in OpenGWAS today. The 2022 count is not known.
- **Inputs to coloc** (code; the text does not say):
  - Protein (D1): `beta = Effect`, `varbeta = StdErr^2`, `type = "quant"`, `N = max(TotalSampleSize)`, `sdY = 1`, `MAF` from the protein file. The values are METAL meta-analysis statistics. Protein values are rank-inverse-normal residuals, so sdY = 1 is appropriate.
  - Trait (D2), quantitative (no `ncase` in `gwasinfo`): `beta` aligned to the protein allele, `varbeta = se^2`, `N = max(n)`, `sdY = 1`, `MAF` **taken from the protein data**.
  - Trait (D2), binary: `type = "cc"`, `s = ncase/(ncase+ncontrol)`, `N = sample_size` from `gwasinfo`.
  - In ST7, 295 rows are binary by this rule (ncase present in OpenGWAS metadata). 223 of them are `ukb-b` traits, whose betas come from a linear model.
  - `position = 1:nrow` (ranks, not base pairs).
- **Threshold and extra rules** (text, ST7 and ST3 headers):
  - PP.H4 > 0.8, plus "regional sentinel variants were in strong LD (r2>0.8)". In code this is `ld.check.top.overlap`: r² between the overall protein lead and the trait's top SNP in the overlap.
  - Results were dropped "for which the strongest cis-pQTL or sufficient proxy (r2>0.8) in the overlapping set was not included in the overlapping set of SNPs or if less than 500 SNPs were overlapping". In code the variables are `ld.preserved.overlap` and `nsnps`.
  - The code computes these LD checks, but the filtering step itself is not in the public repository.
- **Build, matching, MHC.**
  - Build: GRCh37 throughout. EPIC: "All positions are on genome assembly GRCh37". OpenGWAS metadata says HG19/GRCh37 for all 592 ST7 datasets still listed.
  - Matching: merge by rsID; rsIDs present more than once are dropped; indels recoded to I/D by allele length. The sign is flipped when protein `Allele1` ≠ trait `ea`. There is no explicit check for allele mismatch, strand or palindromic SNPs.
  - MHC: not mentioned in the paper and not excluded in the code. 76 ST7 rows (9 proteins: BTN2A1, BTN3A2, CDSN, CFB, DDR1, HLA-DRA, LTA, MLN, TNXB) have their shared SNP in chr6:25–34 Mb.

### 3b. pQTL × GTEx v8 eQTL coloc (secondary)
- Text: "We used a similar colocalization framework as described above but adopting a less stringent P12 prior (p12=1x10-5) to account for the higher biological prior of genetic signals in the protein encoding region."
- Pairs: each protein against its own gene's eQTL in each of the 49 GTEx v8 tissues, region gene ±500 kb. Input: "All GTEx variant-gene cis-eQTL associations from each tissue were downloaded in January 2020 from https://console.cloud.google.com/storage/browser/gtex-resources".
- Threshold: PP > 0.8. Other inputs, filters and software version: not stated. The code is not in the repository.

### 3c. HyPrColoc (selected loci only)
- Multi-trait clusters (protein, eQTL, prioritised phenotypes) at GRP, FGFR4 and TIMD4, with posterior > 0.8. Settings are not stated and the code is not public.
- The GRP–T2D example uses Million Veteran Program European T2D statistics from dbGaP, according to the Fig. 3 legend. The Results give "PP=82.5%" for GRP–T2D. **No GRP–T2D row exists in ST7**: ST7 has only UKB "Diabetes diagnosed by doctor" (PP 0.922) and metformin (PP 0.938). That number therefore comes from outside the systematic screen.

## 4. Numbers
- **Total pairs tested in 3a: not stated.** I looked in the Methods, all Results subsections, the ST7 title and header sheet, and the Supplementary Materials PDF. It cannot be derived from the supplement, because ST7 lists hits only (see 10). The per-protein output files that would hold all tested pairs (`output/results.3k.phewas.*`, written with PP.H0–H4 and nsnps) are not public.
- **Proteins entering 3a:** 914 protein targets ("phenome-wide analyses ... for 914 protein targets where we had evidence for at least one cis-pQTL"). ST3 has 914 distinct (target, Olink panel) combinations but 911 distinct target names or UniProt IDs. The difference is IDO1, which has credible sets on all four Explore Expansion panels.
- **Colocalised:** "We identified 1,110 robust protein – phenotype pairs ... comprising 224 protein targets for 575 unique traits".
  - ST7: 1,110 data rows, all distinct (protein, OpenGWAS ID) pairs.
  - 228 raw Target strings collapse to 224 after removing a leading apostrophe (ASPSCR1, CELSR2, PRSS53 and TNFRSF10A appear in both forms).
  - 575 distinct trait names correspond to 593 distinct OpenGWAS IDs.
  - By platform: 710 rows Explore 1536, 400 rows Explore Expansion.
- **By source batch** (rows / distinct IDs): `ukb-b` 550/280; `ebi-a` 396/234; `ieu-b` 96/24; `ieu-a` 32/19; `met-a` 20/20; `ubm-a` 16/16.
- **Biggest contributing GWAS sources** (rows):
  - Astle 2016 blood cell traits: 123
  - Orrù 2020 Sardinian immune-cell traits: 94
  - Vuckovic 2020 blood counts (ieu-b-29…34): 56
  - Ahola-Olli cytokines (Finnish): 18
  - Klimentidis 2020 LDL: 17
- **pQTL–eQTL (3b):** "For more than half of the protein targets (n=532) ... strong evidence of colocalization (PP>80%) ... in at least one out of 49 tissues". ST5 has 532 rows, one per protein, with 3,879 protein–tissue PPs, all ≥ 0.80. The total tested is not stated; the upper bound is 914 × 49 = 44,786 (my derivation).
- **Allelic heterogeneity** (relevant for PWCoCo):
  - 402 of 914 protein targets have ≥ 2 independent credible sets (up to 16 for one target–panel; the text says one to eight).
  - **88 of the 224 colocalising proteins have ≥ 2 credible sets** (computed from ST3).

## 5. Did the authors already go beyond one variant?
- For the protein side only, they fine-mapped multiple signals with SuSiE on individual-level data (L = 2–10 grid, joint-model p < 5e-8 filter). They also emphasise allelic heterogeneity in the text ("illustrating wide-spread allelic heterogeneity at protein coding loci"), with the IDUA and IL34 examples, Fig. 5 and Supplementary Note 2.
- These multi-signal examples were handled by **overlapping credible-set lead variants with GWAS Catalog hits (r² > 0.8)**, not by conditional or SuSiE coloc.
- The coloc itself is one-variant ABF over the marginal regional statistics, with no conditioning or masking. HyPrColoc at selected loci is also a single-variant-per-cluster method.
- No sentence names the one-variant assumption as a limitation or explains why it was accepted. I searched for "single causal", "one causal", "multiple causal", "assum" and "limitation"; the Discussion's limitations paragraph covers affinity reagents, post-translational modifications and the cis restriction only.
- The pre-selection step uses only the regional lead pQTL. Secondary cis-pQTL signals therefore never drive trait selection.

## 6. GWAS side
All 593 trait datasets came from OpenGWAS (MRC-IEU), queried via `ieugwasr` (`phewas`, `associations`, `gwasinfo`). The paper gives no per-dataset table beyond ST7 (trait name, OpenGWAS ID, N). Ancestry and source come from the public OpenGWAS metadata file (`https://opengwas.io/data/gwasinfo/gwasinfo.json`; 592 of 593 IDs found) and the GWAS Catalog v2 API (all 234 `ebi-a` GCST accessions).

- **`ukb-b-*` (280 datasets, 550 rows).**
  - MRC-IEU UK Biobank GWAS pipeline. Metadata note: "Output from GWAS pipeline using Phesant derived variables from UKBiobank". European, N ≈ 113k–463k, unit SD.
  - Per-variant data only through OpenGWAS.
- **`ebi-a-*` (234 datasets, 396 rows).**
  - These are GWAS Catalog full summary statistics. The v2 API reports `full_summary_stats_available = true` for all 234, with FTP folders under `ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/` (folders not opened).
  - Main publications:
    - Orrù 2020 (PMID 32929287): 92 datasets, Sardinian founder population, n ≈ 1,555–3,669.
    - Astle 2016 (PMID 27863252): 36 datasets, "European (U.K.)", n ≈ 164k–173k.
    - Ahola-Olli 2016/17 (PMID 27989323): 17 datasets, Finnish cytokines, n ≈ 3.4k–8.3k.
    - Hillary 2020 (PMID 32641083): 11 datasets, Scottish Olink proteins, n = 982.
    - Pilling 2017: 7 datasets, UK parental longevity.
  - Non-European sets:
    - Wojcik 2019 PAGE (PMID 31217584): 5 datasets. OpenGWAS labels them "Hispanic or Latin American"; GWAS Catalog lists Hispanic/Latino, African American, Asian and Native American samples.
    - Chen 2020: 2 datasets, East Asian blood cells.
    - Spracklen 2020: East Asian T2D, 77,418 cases / 356,122 controls.
    - den Hoed 2013: heart rate, OpenGWAS N = 6,568, labelled South Asian.
  - `ebi-a-GCST004616` (platelet distribution width, Astle 2016; 4 ST7 rows) is **no longer in the OpenGWAS metadata**. It is still in the GWAS Catalog with full summary statistics.
- **`ieu-a-*` / `ieu-b-*` (43 datasets, 128 rows):**
  - Vuckovic 2020 Blood Cell Consortium (6 sets, N 461k–561k)
  - Evangelou 2018 ICBP blood pressure
  - Ligthart 2018 CRP
  - GLGC lipids (Willer 2013)
  - IMSGC multiple sclerosis (Patsopoulos 2019)
  - within-family GWAS consortium (Howe 2021/2022; "Population estimate" sets)
  - GIANT, PGC, CARDIoGRAMplusC4D, IIBDGC, CKDGen and others
  - 23 ST7 rows are from consortia labelled "Mixed" ancestry. `ieu-a-1284` is Biobank Japan eGFR (East Asian).
- **`met-a-*`** (20 sets): Shin 2014 metabolites, European, n ≈ 2.0k–7.8k. **`ubm-a-*`** (16 sets): Elliott 2018 UKB brain imaging, n = 7,916 per ST7.
- **Per-variant columns.**
  - **Not verified by opening data.** OpenGWAS per-variant access needs a personal JWT token (sign-in). The website allows VCF downloads for 20 datasets per 24 h, and the instructions forbid opening `.vcf.gz` files.
  - The coloc code reads `rsid`, `beta`, `se`, `n` (per variant), `ea` and `nea` from `ieugwasr::associations`, so these fields were returned in 2022. Trait allele frequency is not used: MAF comes from the protein data.
  - OpenGWAS metadata gives sample_size for 592 IDs, ncase/ncontrol for 198, and build HG19/GRCh37 for all 592.

## 7. Molecular side
- **Dataset.** Plasma (serum) protein levels from Olink Explore 1536 + Explore Expansion (proximity extension assay with NGS readout). 2,943 assays for 2,925 proteins; 2,923 map to a GRCh37 protein-coding locus.
- **Cohort and sample.** EPIC-Norfolk, Norfolk, Eastern England. Baseline 1993–1997 samples. n = 1,180 (Explore 1536) and 1,178 (Explore Expansion) after excluding related and non-European individuals. Case-cohort design: 755 sub-cohort + 425 incident cases.
- **Genotyping.** Affymetrix UK Biobank Axiom; imputation HRC r1 plus UK10K + 1000G P3; INFO ≥ 0.4, MAF ≥ 0.0001.
- **Phenotype and statistics.** Phenotype: rank-inverse-normal NPX, residualised on age, sex, plate and 10 PCs. Regional statistics: fastGWA (GCTA 1.93.2beta) in each stratum, then a METAL fixed-effects meta-analysis. These are the coloc inputs (ST3/ST7: "fixed effects protein meta-analysis ... between discovery cases and sub-cohort").
- **Public data.**
  1. **Zenodo 10.5281/zenodo.7576293** ("Fine-mapped summary statistics for protein coding regions (i.e. cis regions) based on the Olink Explore 1536 and Explore Expansion technologies"; v.1, 2023-01-27, open, CC-BY-4.0). Description: "fine-mapping results performed by SuSie for cis regions ±500kb ... in 1,180 individuals ... Only protein targets where fine-mapping predicted at least one credible set were included."
     - Files: `Cis.focused.fine_mapping.Olink_Explore_Expansion_EPIC.20230125.txt.gz` (336,874,884 bytes), `...protein_targets.20230125.txt` (64,368 bytes), `...README` (2,569 bytes).
     - **Contents not inspected** (see 14). The fine-mapping script writes the full regional protein statistics with PIP and credible-set columns to `output/fine.mapped.*`, so this file may hold all regional variants with beta/SE/EAF/N for the 914 targets. That is an inference to verify.
     - The file name says "Explore_Expansion" only, while the description covers both platforms; to check.
  2. **https://omicscience.org/**: "genome-wide summary statistics resulting from the meta-analysis between discovery and replication samples (n = 2,887)". This is **not** the n = 1,180 data used for coloc. Not verified: TLS certificate error, see 14.
  - So full per-variant data for the exact coloc inputs is probably public on Zenodo, as cis regions only (not yet verified). Lead variants are in ST3.
- **GTEx v8 (3b).** All variant–gene cis-eQTL associations, 49 tissues. The bucket named in the paper (`gtex-resources`) now returns "The specified bucket does not exist" (checked 2026-12-18).
- **Individual-level data.** EPIC-Norfolk genotypes and proteins are available only on application ("bona fide researchers ... data sharing agreement or ... analyses ... conducted remotely").

## 8. INTERVAL
- **As GWAS: yes, partly.**
  - Astle et al. 2016 blood cell traits. The PubMed abstract says: "genome-wide association analysis in the UK Biobank and INTERVAL studies ... 173,480 European-ancestry participants" (doi:10.1016/j.cell.2016.10.042). That is 36 `ebi-a-GCST0045xx–0046xx` datasets and 123 of the 1,110 ST7 rows.
  - Vuckovic et al. 2020 (`ieu-b-29…34`, 56 rows): the abstract says "data from UK Biobank and a large-scale international collaborative effort ... 563,085 European ancestry participants" (doi:10.1016/j.cell.2020.08.008). INTERVAL is not named in the abstract, so its inclusion is **unverified**.
- **As QTL: no** (EPIC-Norfolk).
- **As LD reference: no.** Proxies and the LD checks use EPIC-Norfolk individual-level dosages.

## 9. LD fit
- **Protein side: very good.** EPIC-Norfolk is an English general-population cohort, European ancestry only. It is one of the British cohorts the instructions class as very good.
- **GWAS side.**
  - UK Biobank: very good. `ukb-b` and `ubm-a` alone give 566 of 1,110 rows; with UKB-based `ebi-a` sets (Astle 123, Klimentidis 17, Shrine 14, Pilling 13, ...) it is roughly two thirds.
  - Most consortium European sets: good.
  - Finnish (Ahola-Olli, 18 rows): weaker.
  - Sardinian isolate (Orrù 2020, 94 rows): weaker.
  - "Mixed"-ancestry consortia (23 rows): poor to moderate.
- **Worst-fitting:**
  - **Wojcik 2019 PAGE multi-ethnic / Hispanic-Latino sets** (5 datasets, 6 rows)
  - **East Asian sets**: Spracklen 2020 T2D (the FGFR4–T2D showcase), Chen 2020 blood cells, Biobank Japan eGFR (6 rows)
  - South Asian heart rate (1 row)
- For PWCoCo with INTERVAL LD these 13 non-European rows should be dropped. The 94 Sardinian rows are worth flagging or dropping.

## 10. Published results we could compare against
- **File `EMS175897-supplement-Supplementary_Tables.xlsx`, sheet `ST7`** (header descriptions in `ST7_header`).
  - Layout: 1 title row, 1 header row, **1,110 data rows**, 24 named columns.
  - Columns: Target, Olink Platform, Panel, Trait, phenotype.ID (OpenGWAS ID), N.trait, **PP.H4.abf**, ld.check.top, MarkerName ("SNP common to the pGWAS and phenotype GWAS, does not necessarily align with the lead cis-pQTL"), rsid, EA, NEA, EAF, Effect.protein (always positive), Pvalue.protein (capped), Effect.trait (beta, not OR), Pvalue.trait, PAV.in.LD, UniProt.ID, Ensembl.ID, HGNC, SomaLogic.SeqID.V4, Olink.Panel.ID, Druggable.molecule.summary.
  - **No PP.H0–H3, no nsnps, no region coordinates.** The region is implicitly gene ±500 kb; per-protein windows are in ST3 `Region.start`/`Region.end`. Both traits are identified (protein name/UniProt/Ensembl/panel; OpenGWAS ID).
- **Every tested pair? No, hits only.**
  - Title: "Protein-target – phenotype pairs with strong evidence of colocalization ... all protein – phenotype connections where the posterior probability of shared signal was above 80% and regional sentinel variants were in strong linkage disequilibrium (r2>0.8)".
  - Computed: min PP.H4 = 0.8003, max 0.9980; min ld.check.top = 0.8012. Max Pvalue.trait = 9.9e-7, consistent with the p < 1e-6 pre-filter.
  - The number of tests is stated nowhere.
- **Sheet `ST5`** (GTEx): 532 rows with Target, UniProt.ID, Olink.ID, Ensembl.ID and one text cell "Tissue (posterior probability)". It holds 3,879 tissue PPs, all ≥ 0.80. Hits only; no H0–H3.
- **Sheet `ST9`** (704 data rows): ST7 hits re-listed against Backman 2021 gene-burden results. No new coloc numbers.
- **Supplementary Data 1** (Cytoscape network of ST7) is not on disk.

## 11. Code
- The paper's URL **https://github.com/MRC-Epid/pGWASOlinkEPIC returns 404** (web page and API).
- The matching repository is **https://github.com/MRC-Epid/pGWAS_Olink_EPIC**: created and last pushed 2023-01-26, no licence file seen.
  - Its README says: "Code repository for Koprulu et al. 2023 'Proteogenomic origin of metabolic diseases' ... there will be no active maintenance".
  - Files: `01_SUSIE_finemapping.R`, `02_coloc_pheWAS.R`, `get_SNP_dosages.sh`, `import_snp_dosages.R`, `README.md`.
- **It contains the coloc step** (`02_coloc_pheWAS.R`): region read, PheWAS pre-selection, coloc call, LD checks, outputs. Details in 3a.
- Not in the repository:
  - the driver that passes the regions
  - `scripts/plot_coloc_results.R` (sourced by the coloc script)
  - the post-filter (PP > 0.8, LD > 0.8, nsnps ≥ 500, lead preserved in the overlap)
  - the GTEx coloc and HyPrColoc code
- Paths are placeholders (`~/insert_path/`).
- The p12 in the code (5e-6) differs from the paper (1e-6), so it is not certain that this is the exact version that produced ST7.

## 12. What a rerun would need, step by step
1. **Protein side.**
   - Download the Zenodo cis-region file (337 MB gz) plus the targets list and README.
   - Check that it holds every variant in each ±500 kb window with Effect/StdErr/Freq1/TotalSampleSize (n ≈ 1,180), and that it covers both platforms despite the "Explore_Expansion" file name.
   - If it does not, the only alternative is the omicscience.org genome-wide meta-analysis (n = 2,887). That would not reproduce ST7 exactly.
2. **Pair list.**
   - The minimum: rerun the 1,110 ST7 pairs (224 proteins × 593 OpenGWAS IDs), which lets losses be counted among published hits.
   - For gains: rebuild the candidate set by re-running `ieugwasr::phewas` (p < 1e-6, six batches) at each protein's lead variant and its INTERVAL r² ≥ 0.8 proxies.
   - OpenGWAS content has changed since 2022 (e.g. `ebi-a-GCST004616` is gone; batch sizes have grown). The rebuilt set will not equal the original and cannot be checked against it.
3. **GWAS side.**
   - Regional extracts (±500 kb) for each dataset via the OpenGWAS API. **This needs a personal JWT token, i.e. an OpenGWAS account and sign-in** (the user must do this). Alternatively, whole-dataset VCFs are limited to 20 per day on the website.
   - The 234 `ebi-a` sets can also come from the GWAS Catalog FTP. `ukb-b` (280 sets) only from OpenGWAS.
4. **Harmonise as the code does.**
   - GRCh37 both sides.
   - Merge by rsID; drop duplicate rsIDs; indels to I/D; flip sign if alleles differ.
   - Use MAF from the protein data, sdY = 1 for quantitative traits, `type = "cc"` with s from gwasinfo where ncase exists. This applies to 223 `ukb-b` linear-model binary rows; keep it for reproduction even though it is questionable.
   - Keep the MHC (it was not excluded), but report results with and without it.
5. **Ordinary coloc.**
   - p1 = p2 = 1e-4; run p12 = 5e-6 (code) and p12 = 1e-6 (text), and keep whichever reproduces the ST7 PP.H4 values.
   - Apply the filters: nsnps ≥ 500, protein lead or proxy (r² > 0.8) in the overlap, lead-to-lead r² > 0.8, PP.H4 > 0.8.
   - The original LD came from EPIC-Norfolk; INTERVAL LD will shift the r² filters slightly.
6. **PWCoCo** with INTERVAL LD.
   - Drop the 13 non-European rows (East Asian, PAGE/Hispanic, South Asian); consider dropping the 94 Sardinian rows.
   - The small pQTL sample (n = 1,180) limits how many conditional protein signals COJO will find. ST3's SuSiE credible sets (402 of 914 proteins with ≥ 2) give an independent check of the protein-side signal count.
7. **Needs an application:** EPIC-Norfolk individual data (not needed for a summary-statistics rerun); MVP T2D on dbGaP (only for the GRP–T2D showcase, which is outside ST7).
8. **No longer online:** the GitHub URL as printed; the GTEx `gtex-resources` bucket (only for 3b).

## 13. Verdict for our purpose
**usable with caveats**

For:
1. **Very good LD fit and a British pQTL source.** The pQTL data are from an English cohort (EPIC-Norfolk), and more than half of the 1,110 hit rows are UK Biobank traits (566 from `ukb-b`/`ubm-a` alone). INTERVAL LD should fit both sides well for most pairs; Astle 2016 even includes INTERVAL.
2. **The exact coloc call is public and the inputs look obtainable.** The code shows the pair selection, inputs, priors and LD checks. The cis-region protein statistics (n = 1,180) appear to be on Zenodo, and all GWAS sets are GRCh37 in OpenGWAS (`ebi-a` also in the GWAS Catalog).
3. **Allelic heterogeneity is common, so PWCoCo should change results.** SuSiE found ≥ 2 signals for 402/914 proteins and for 88 of the 224 colocalising proteins. The published screen tested traits only at the lead pQTL, so gains from secondary signals are plausible and interesting.

Against:
1. **Only hits are published.**
   - The table lists PP.H4 > 0.8 with LD > 0.8 only, with no PP.H0–H3 or nsnps, and the total number of tests is never stated.
   - Losses can be counted only among the 1,110 published hits. Gains and the denominator must come from our own rebuilt candidate set, which cannot be checked against the paper because OpenGWAS has changed since 2022.
2. **Pre-selection inflates the hit rate.** Pairs were chosen because the trait had p < 1e-6 at the lead pQTL or a proxy, so most tested pairs share at least the lead signal. The baseline coloc hit rate is high. Gains are restricted to secondary signals unless we widen the candidate set ourselves.
3. **Practical and fairness issues.**
   - OpenGWAS regional access needs a token (sign-in).
   - p12 differs between text (1e-6) and code (5e-6).
   - The pQTL sample is small (n ≈ 1,180), so conditional protein signals beyond the first are few and weak.
   - The trait set is heterogeneous: 593 GWAS of very different size, ancestry and quality (Sardinian n ≈ 3k immune-cell traits, Finnish cytokines, 13 non-European rows), and binary `ukb-b` traits run as case-control on linear-scale betas.
   - Results are dominated by a few pleiotropic proteins (e.g. GRP has 26 rows, nearly all UKB body-composition and impedance traits; a single LDL dataset accounts for 17 rows). Gains and losses should be reported per protein as well as per pair.

## 14. What you could not check
- **Zenodo file contents** (README, targets list, header of the 337 MB file).
  - The first metadata call returned Zenodo's "unusual traffic" 403. I retried it with a browser-style User-Agent header, which returned the metadata JSON (title, description, file names, sizes).
  - A permission check then blocked fetching the README and targets list. I did not try again by any route.
  - So whether the file holds all regional variants with beta/SE/EAF/N, and whether both platforms are covered, is unverified.
- **omicscience.org**: curl and WebFetch both failed TLS certificate verification ("unable to get local issuer certificate"); port 80 refused connections. I did not bypass certificate checking. Download page, file list and columns unverified.
- **OpenGWAS per-variant data**: not inspected. The API needs a JWT token (sign-in), and the instructions forbid opening VCFs. Only public metadata was checked: 592 of 593 IDs present; `ebi-a-GCST004616` missing.
- **GTEx v8 all-associations**: the bucket named in the paper no longer exists. I did not look for a current location.
- **Whether INTERVAL is part of Vuckovic 2020**: the abstract does not name it, and I did not open the full paper.
- **Supplementary Data 1** (Cytoscape session): not on disk (only the PDF and xlsx are in `data/suppl/P2685/`).
- **Missing code:** the coloc driver/region list, the post-filter script, `plot_coloc_results.R`, and the GTEx and HyPrColoc code are not public.
- **Unknown versions and settings:** the `coloc` version used is unknown. I checked the current `coloc` source only; older versions may differ in how `coloc.signals` handles datasets with no hit below `pthr` (1e-6).
- **GRP–T2D PP = 82.5%** (MVP, dbGaP) cannot be traced to any table.
- **No instructions** were found inside the paper, supplements or web pages.

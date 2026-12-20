*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P1788. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P1788: deep read

## 1. Citation
- Authors: Aitor González (first, corresponding), Pascale Paul (last). Both at Aix-Marseille Univ, INSERM U1090, TAGC, Marseille.
- Title: "Pleiotropic expression quantitative trait loci are enriched in enhancers and transcription factor binding sites and impact more genes"
- Journal: Computational and Structural Biotechnology Journal 23: 4260–4270 (December 2024 issue; published online 17 Nov 2024).
- DOI: 10.1016/j.csbj.2024.11.019. PMCID: PMC11635986. PMID: 39669750.

## 2. One-paragraph summary
The authors built a resource of GWAS–eQTL colocalisations ("gwas2eqtl") and used it to describe pleiotropic eQTLs. They ran `coloc.abf` between 417 disease GWAS from IEU OpenGWAS and 127 gene-expression QTL datasets from the EBI eQTL Catalogue (gene-level RNA-seq "ge" and microarray datasets, 31 studies, 35 tissue groups).
- **Coloc run:** one coloc per GWAS clumped lead variant (1 Mb window), per eQTL dataset, per eGene.
- **Calls:** colocalisation is PP.H4.abf ≥ 0.75. Most downstream analyses also need SNP.PP.H4 ≥ 0.5.
- **Results:** 138,274 variants from 293 GWAS colocalise at PP.H4 ≥ 0.75. Of these, 5,345 variants pass SNP.PP.H4 ≥ 0.5, and 476 of them are "pleiotropic" (linked to ≥2 of 35 trait categories).

The rest of the paper characterises those 476 variants: distance to genes, tissue and gene specificity, VEP consequence, enhancers, ReMap TF peaks and CTCF loops. Colocalisation is the single data-generating step. Everything after it is annotation of the colocalised variants.

**Key methodological finding (from the code and deposited examples, only hinted at in the paper):** coloc was run only on GWAS variants with p < 5e-8 inside each window. As a result, `nsnps` is tiny: 3 to 7 in every deposited example row.

## 3. The colocalisation analysis that was run
There is one analysis, so it is also the largest.

- **Software and version:**
  - R package `coloc`, function `coloc.abf` (Methods: "Colocalization between eQTL and GWAS variants was assessed using the "coloc.abf" function from CRAN coloc package").
  - Code: `workflow/scripts/run_coloc.R` in https://github.com/aitgon/gwas2eqtl calls `coloc::coloc.abf(gwas_coloc_lst, eqtl_coloc_lst)`.
  - Version: not stated in the paper and not pinned in the code. The container `containers/gwas2eqtl.def` builds R 4.1.0 and runs `install.packages(c("coloc"))` from CRAN, so the version is whatever CRAN offered at build time.
  - Pipeline tools: Snakemake 7.18.2, gwasvcf 0.1.0 (to read OpenGWAS VCFs), seqminer (to tabix-read eQTL Catalogue files), ieugwasr (top hits).
- **One-variant version stated explicitly?** Not named as an assumption anywhere in the paper.
  - The method is `coloc.abf`, the single-causal-variant ABF method.
  - Methods: "The parameter PP.H4.abf represents the posterior probability that there is a shared causal variant affecting both traits (e.g., GWAS and eQTL) at a given locus."
  - The web application's query form is more explicit: "Cutoff of the probability PP.H4.abf that both traits are associated and share a single causal variant".
- **Priors:**
  - The paper does not mention priors at all.
  - The code calls `coloc.abf` with no `p1`/`p2`/`p12` arguments, so the package defaults apply. These are p1 = 1e-4, p2 = 1e-4, p12 = 1e-5 in current coloc; the version is not pinned, see above.
- **Regions:**
  - Built around GWAS clumped lead variants ("top hits"). These come from `ieugwasr::tophits(gwas_id, pval = 5e-8, clump = 1, r2 = 0.1, kb = 1000)`, which clumps on the OpenGWAS server in GRCh37. Leads are lifted to hg38 with CrossMap and the Ensembl GRCh37_to_GRCh38 chain.
  - Window: `run_coloc.R` uses `window = 1000000`: start = lead − 500,000, end = lead + 499,999. The paper says "Within a 1 Mb radius of these top hits", but the code uses ±500 kb, i.e. a 1 Mb window. The deposited example `coloc_region` "1:108779544-109779543" spans exactly 1 Mb.
  - The web app's About page says "The reference variant for the 100,000 bp window used for the colocalization". This is inconsistent with the code and the deposited data.
  - Windows of nearby leads can overlap. The same gene and variants are then tested more than once for one GWAS. The downstream database import (`insrt_coloc.py`) keeps the row with the highest PP.H4 per (chrom, pos, alt, eqtl_gene_id, gwas_id, eqtl_id).
- **Which pairs were tested:** for every GWAS (417 listed), every non-MHC lead, and every one of the 127 eQTL datasets, coloc was run on each molecular trait that met both conditions:
  - it is a significant eGene in that dataset's `.permuted.tsv.gz` (`p_perm < 0.01`; code comment: "2021.Li.Mu.GenomeBiology.impactcelltype");
  - its permutation lead variant lies inside the window.

  So all significant eGenes in the window were tested, with no MR/TWAS pre-selection. For microarray datasets the unit is the probe (`molecular_trait_id`), but the output keeps only `eqtl_gene_id`.
- **Filters before coloc (code):**
  - **GWAS side, the important one.** `gwas_vcf = gwasvcf::query_pval_vcf(vcf = gwas_vcf, pval = pval)` with pval = 5e-8 keeps only GWAS variants with p < 5e-8 in the window. The paper half-says this: "Within a 1 Mb radius of these top hits, significant eQTL and GWAS variants with a p-value under 5 × 10⁻⁸ were extracted."
    - In the code, only the GWAS side is p-filtered. The eQTL side keeps all variants of the eGene in the window, and the deposited examples show eQTL p = 0.09 and 0.17.
    - Because the two sides are merged, coloc sees only GWAS-genome-wide-significant variants that are also present for the eGene.
    - Evidence that this was really applied: the Zenodo description's example rows all have gwas_pval < 5e-8 with nsnps = 6. The web-table example rows have nsnps = 3, 4, 6, 7 and 6.
  - **GWAS, other filters:**
    - Duplicate variant_ids are dropped.
    - Variants with missing ES, SE or SS (per-variant N) are dropped.
    - Missing AF is filled from 1000 Genomes phase 3 EUR_AF (an sqlite built with bcftools). The paper says the same: "Missing allele frequencies were filled in using data from the European population in the 1000 Genome Project".
    - Variants with AF not strictly inside (0,1) are dropped.
  - **eQTL:** 0 < maf < 1, with non-missing beta and SE.
  - **Minimum number of variants:** none; coloc runs if at least one variant is shared.
  - **MHC:** leads with chr6:25,000,000–35,000,000 (hg38) are skipped (`next`). The rule is on the lead, not the variants, so one Suppl. Table 4 variant (rs3800461, chr6:34,648,545 hg38) lies inside the range.
- **Inputs given to coloc (code):** both datasets are passed as lists with `pvalues`, `N`, `MAF`, `beta`, `varbeta = se^2`, `z = beta/se`, `snp`, and `type = 'quant'`.
  - GWAS:
    - `N` = per-variant `SS` from the OpenGWAS VCF.
    - `MAF` = VCF `AF` (frequency of the ALT/effect allele, not folded), or the 1000G EUR AF when missing.
    - `type = 'quant'` even though every selected GWAS is case-control: the selection script requires ncase > 2000 and ncontrol > 2000. No case fraction `s` and no `sdY` are given.
  - eQTL:
    - `N = an[1]/2` (allele number / 2 of the first row).
    - `MAF` = eQTL Catalogue `maf`.
  - With beta and varbeta present, coloc 5 uses them and estimates sdY from varbeta, MAF and N for 'quant' data. This is package behaviour, not something the paper states. For log-OR GWAS this gives a different effective prior SD than the 'cc' default.
- **Threshold:**
  - PP.H4.abf ≥ 0.75. Methods: "Throughout this paper, analyses were performed with a cutoff of PP.H4.abf≥ 0.75 and SNP.PP.H4 ≥ 0.5, unless explicitly stated otherwise." They "adopted PP.H4.abf≥ 0.75 to facilitate comparison with a previous large colocalization analysis using the same software [8]" (Mu et al. 2021).
  - SNP.PP.H4 ≥ 0.5 picks the putative shared variant. Discussion: cut-offs 0.25/0.5/0.75 were compared.
  - No H4/(H3+H4) rule and no LD check.
  - `run_coloc.R` prints pairs at PP.H4 ≥ 0.8, but that is only a log message.
- **Genome build and variant matching:**
  - hg38. The GWAS VCFs (GRCh37) are lifted with Picard 2.27.4 `LiftoverVcf` (Ensembl chain, Ensembl release-95 GRCh38 FASTA; rejects written to a separate file). eQTL Catalogue data are natively GRCh38.
  - Variants are merged on exact chrom, pos, ref, alt, rsid and variant_id. There is no allele flipping or strand handling; variants whose REF/ALT orientation differs between the two files are silently lost.
- **MHC:** excluded as above. Results: "Variants within the MHC locus (chromosome 6: 25,000,000–35,000,000 bp, hg38) were excluded from this analysis due to their complex linkage disequilibrium structure."

## 4. Numbers
- **Number of tests: not stated** anywhere in the paper, the supplement or the web pages.
  - Inputs: 417 GWAS × 127 eQTL datasets.
  - Methods: "10,621 clumped lead variants with p-values below 5 × 10⁻⁸ from 335 GWAS". So 82 of the 417 GWAS had no lead at all, or the tophits call failed: the script writes an empty file on an HTTP 503.
  - The true number of (GWAS, lead window, eQTL dataset, eGene/probe) tests can only be counted from the Zenodo archive `gwas2eqtl_colocalization_full.tar.gz`, which I could not open (section 14).
  - A very rough order of magnitude, not a count: about 10^4 GWAS leads × up to 127 datasets × several eGenes per window, i.e. millions of tests at least.
- **Colocalised (PP.H4.abf ≥ 0.75):**
  - Results 3.1: "colocalization between traits and expression associations for 138,274 variants derived from 293 GWAS and 127 eQTL studies".
  - The web app's front page adds: "8,824,741 combinations of variant/gene/biosample/GWAS". These are SNP-level rows of the colocalising pairs, release 0.1.3, 2022-12-14.
  - **The number of colocalising pairs is not given.**
- **SNP.PP.H4 ≥ 0.5:**
  - "we retained 5345 variants and 7040 eQTL genes (Supplementary Table 4)".
  - I recomputed from mmc5.xlsx: 5,345 rows and 5,345 distinct hg19 positions, but only **5,620** distinct Ensembl genes in `egene_lst`, not 7,040. The discrepancy is unexplained.
  - 476 pleiotropic eQTLs: `gwas_category_count` = 2 for 432, 3 for 35, 4 for 9 (sum 476, matches). 4,869 variants have one category.
- **Explained GWAS loci (Suppl. Table 3, mmc4.xlsx):**
  - 275 GWAS with at least one colocalisation at SNP.PP.H4 ≥ 0.5.
  - The sum of `loci_cnt` is 14,056 GWAS leads (non-MHC) and the sum of `explained_cnt` is 6,031 (42.9%).
  - 14,056 exceeds the Methods' 10,621. The 10,621 may be distinct variants across GWAS, but I cannot verify that without the tophits files.
  - The script is `src/cmpt_proportion_tophits_eqtl.py` in gwas2eqtl_pleiotropy.
- **Traits/genes/tissues:** 417 GWAS traits in 35 categories (mmc3: 417 distinct gwas_id, 323 distinct trait labels, 177 ontology terms); 127 eQTL datasets from 31 studies in 35 tissue groups (mmc2).

## 5. Did the authors already go beyond one variant?
No.
- There is no conditional analysis, COJO, SuSiE, coloc.susie, PWCoCo, eCAVIAR, fastENLOC or masking. I searched the full text for condition/susie/cojo/fine-map/ecaviar/enloc/allelic heterogeneity/secondary.
- No sentence names the single-causal-variant assumption as a limitation or says why it was accepted.
- The only justification for the tool is practical: "We prioritized the coloc software to leverage the R interface between our datasets and the tools provided by the IEU OpenGWAS Project."
- The Discussion compares SNP.PP.H4 cut-offs 0.25/0.5/0.75, but does not discuss multiple causal variants.
- Note: the current eQTL Catalogue offers SuSiE credible sets and lbf files. The authors did not use them.

## 6. GWAS side
- **Source:** 417 GWAS from IEU OpenGWAS, listed with IDs in Suppl. Table 2 (mmc3.xlsx, 417 rows). Prefixes: ukb-d 94, ebi-a 86, ukb-b 82, ieu-a 78, ukb-a 51, ieu-b 26.
  - Selection (Methods and `workflow/scripts/dwnld_gwas_info.py`):
    - no molecular traits (excluded prefixes: finn-b-, eqtl-a-, met-a-, met-c-, met-d-, prot-, ubm-a-, ukb-e-);
    - population == European;
    - "stringent" disease definitions (excluded-traits list);
    - ncase > 2000, ncontrol > 2000 and total > 10,000;
    - the VCF index must exist on gwas.mrcieu.ac.uk.
  - All 417 are therefore binary disease traits.
- **Metadata check** (OpenGWAS `gwasinfo.json` dump in the pleiotropy repo, `data/gwasinfo.json`; 416 of 417 IDs found, ieu-b-5066 missing):
  - population: "European" 412, "Mixed" 4: ebi-a-GCST004131/004132/004133 (de Lange 2017 IBD/CD/UC) and ebi-a-GCST005212 (Demenais 2017 asthma). The paper's "European ancestry" criterion is therefore not strictly met.
  - build HG19/GRCh37 (416).
  - total N 8,204–1,299,010 (median 337,199); ncase 2,004–411,268 (median 9,011); ncontrol 5,305–1,284,876.
  - 243 of 417 are UK Biobank analyses: ukb-a Neale round 1, ukb-b IEU/MRC-IEU, ukb-d Neale round 2, and ieu-b "UK Biobank".
  - Consortia include BCAC (19), PGC (13), IIBDGC (9), GIANT (7), OCAC (5), ILCCO (3), CARDIoGRAM, DIAGRAM, IGAP, IMSGC, EAGLE (eczema, "23andME excluded"), and COVID-19 HGI (6 ebi-a datasets).
  - No INTERVAL-, Astle- or Fenland-based dataset was found in the metadata.
- **Where the full summary statistics are:**
  - OpenGWAS VCFs: the code uses `https://gwas.mrcieu.ac.uk/files/{id}/{id}.vcf.gz`; dataset pages are at `https://opengwas.io/datasets/{id}`.
  - Access now needs an account. The dataset page says "You can only download VCF files of 20 datasets per 24 hours on this website. For automated queries … you will need to generate a token (JWT)". The API (`api.opengwas.io/api/gwasinfo?id=…`) returned 401 "From 1st May 2024 you must provide a token (JWT)".
  - Alternatives: ebi-a-GCST* are in the GWAS Catalog FTP. I checked GCST000998 (cardiogram_gwas_results.zip, 75 MB, plus a harmonised/ folder) and GCST003043 (IBD_trans_ethnic_association_summ_stats_b37.txt.gz, 10 MB, plus harmonised/). ukb-a/ukb-d are Neale-lab releases. ukb-b exists only in OpenGWAS.
- **Columns:**
  - Not verified directly. I did not open any VCF (user rule; my header-only request to a VCF URL was blocked by that rule and not retried), and the files are behind the token in any case.
  - The code reads VCF fields ES, SE, LP, AF, SS and ID (via gwasvcf). It drops variants without ES, SE or SS, and fills missing AF from 1000G EUR. So some OpenGWAS files lack AF (the paper says so). Whether some lack per-variant SS, which would make a whole GWAS drop out, is not stated.
  - Effect allele = VCF ALT.

## 7. Molecular side
- **Data:** 127 eQTL Catalogue datasets, quant_method "ge" (109) or "microarray" (18), from 31 studies (Suppl. Table 1 = mmc2.xlsx, 127 rows: study, qtl_group, tissue ontology, condition, 35 tissue categories, reference DOI; no sample sizes).
  - The pleiotropy repo pins the dataset list to eQTL-Catalogue-resources commit 00ea8a7 (4 April 2022), `tabix/tabix_ftp_paths.tsv`. Filtering it for /ge/ or /microarray/ gives exactly 127 datasets, and all 127 (study, qtl_group) pairs match mmc2.
  - Studies: GTEx (49 datasets), Schmiedel_2018 (15), CEDAR (9), Quach_2016 (5), TwinsUK, Fairfax_2014, Alasoo_2018 (4 each), Steinberg_2020, GENCORD, BLUEPRINT, Nedelec_2016 (3 each), FUSION, Braineac2, Kasela_2017, PhLiPS, CAP (2 each), and 1 each from Lepik_2017, BrainSeq, CommonMind, ROSMAP, Fairfax_2012, Young_2019, Bossini-Castillo_2019, Gilchrist_2021, Naranbhai_2015, HipSci, iPSCORE, GEUVADIS, Schwartzentruber_2018, van_de_Bunt_2015, Peng_2018.
  - 112 naive and 15 stimulated conditions.
- **Sample sizes** (pinned list): 32–590 per dataset, median 164. Largest: CommonMind 590, ROSMAP 576, BrainSeq 479, Lepik 471, GEUVADIS 445.
- **Ancestry** (eQTL Catalogue `data_tables/pop_assign/population_assignments_rel1.7_thres_QCed.tsv`, study level): see section 9. The pinned sample sizes (e.g. GEUVADIS 445 = 358 EUR + 87 AFR; BrainSeq 479 = all) show that non-European samples are included in the summary statistics.
- **Files used:** legacy layout `ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/{study}/{quant_method}/{id}.all.tsv.gz` (+ .tbi) and `{id}.permuted.tsv.gz`.
  - These are full cis summary statistics, i.e. all tested variants, not only significant ones.
  - The code hard-codes 19 columns: molecular_trait_id, chromosome, position, ref, alt, variant, ma_samples, maf, pvalue, beta, se, type, ac, an, r2, molecular_trait_object_id, gene_id, median_tpm, rsid.
- **Availability now:**
  - The legacy paths are gone: `…/sumstats/Alasoo_2018/ge/` returns 404, and the eQTL top-level directory lists only coverage_plots, imported, r8, references, sumstats (QTS/QTD layout) and susie.
  - All 127 datasets map to current QTD IDs (master `tabix_ftp_paths.tsv`; e.g. GTEx blood = QTD000356, CEDAR monocyte_CD14 = QTD000069).
  - The current files keep the same 19-column layout. I checked the first lines of QTD000001.all.tsv.gz and the header of QTD000001.permuted.tsv.gz (has p_perm).
  - They are about 2–5 GB each: QTD000001 2.0 GB, QTD000356 2.6 GB, QTD000069 5.3 GB, plus about 0.6–0.8 MB permuted files.
  - **But 54 of the 127 datasets now have a different sample size.** Examples: GTEx blood 379 → 670, GTEx adipose_subcutaneous 335 → 581, ROSMAP 576 → 560. The data have been reprocessed since the analysis, so the exact eQTL inputs are no longer public.

## 8. INTERVAL
None found.
- **GWAS:** all 417 are disease case-control traits. The metadata contain no INTERVAL, Astle, Fenland or EPIC entries.
- **eQTL:** none of the 31 studies is INTERVAL. INTERVAL_RNA appears in newer eQTL Catalogue tables but not in the April 2022 list that was used.
- **LD reference:** `coloc.abf` uses no LD reference. Clumping was done server-side by `ieugwasr::tophits`; the paper does not name the panel.

## 9. LD fit
- **GWAS side: mostly very good to good.**
  - 243 of 417 are UK Biobank (very good fit for English blood donors).
  - Most others are European consortium meta-analyses (good).
  - Poor: the 4 "Mixed"-ancestry GWAS (de Lange 2017 IBD/CD/UC, Demenais 2017 asthma).
- **eQTL side: poor for most datasets.** 81 of 127 datasets come from studies with < 90% European samples (eQTL Catalogue study-level assignment):
  - GTEx 49 datasets (85% EUR);
  - Schmiedel_2018 15 (64% EUR, 23% EAS);
  - Quach_2016 5 (50% EUR / 50% AFR);
  - Nedelec_2016 3 (57%);
  - PhLiPS 2 (51%);
  - CAP 2 (68%);
  - BrainSeq (48%);
  - Peng_2018 (77%);
  - GEUVADIS (80%);
  - CommonMind (82%);
  - iPSCORE (89%).

  The remaining 46 datasets come from studies that are ≥ 99% EUR (except Young_2019, 92%). These include FUSION (Finnish cohort by study name, so a weaker fit) and Lepik_2017/Kasela_2017 (Estonian; general knowledge, not verified here).
- **Worst-fitting data sets:** BrainSeq (about half African American), Quach_2016 (50% African) and PhLiPS (51% EUR) on the eQTL side; the "Mixed" de Lange IBD GWAS on the GWAS side.
- For PWCoCo, one INTERVAL LD panel cannot match the mixed eQTL samples.

## 10. Published results we could compare against
- **Supplement: no pair-level table and no posterior probabilities anywhere.**
  - `mmc5.xlsx` (Suppl. Table 4), sheet "Sheet1": 5,345 data rows × 20 columns.
    - Columns: chrom, pos19, pos38, cytoband, rsid, ref, alt, eqtl_gene_marker_symbol, pubmed_count, gwas_category_count, gwas_trait_count, gwas_category_lst, gwas_trait_ontology_term, egene_lst, eqtl_gene_symbol_lst, egene_count, etissue_category_term_lst, etissue_category_term_count, eqtl_gene_marker_id, domains_watanabe2019.
    - One row per colocalised variant (hits only, PP.H4 ≥ 0.75 and SNP.PP.H4 ≥ 0.5).
    - No PP.H0–H4, no nsnps, no region, no GWAS IDs (only ontology terms) and no eQTL dataset IDs (only tissue categories). Not usable for a pair-level comparison.
  - `mmc4.xlsx` (Suppl. Table 3): 275 rows of per-GWAS loci_cnt, explained_cnt and loci_explained_perc (hits only).
  - `mmc6.xlsx` (Suppl. Table 5): 1,774 pleiotropic regions.
  - `mmc2`/`mmc3`: dataset lists.
- **Zenodo 10.5281/zenodo.14064652** (concept DOI; version 10.5281/zenodo.14064653, issued 2024-11-11, CC-BY-4.0). File list from the DataCite record, because Zenodo itself refused my requests (section 14):
  1. `gwas2eqtl_colocalization_full.tar.gz`: "the complete colocalization dataset". This is the raw `run_coloc.R` output.
     - Layout: `gwas417/coloc/{gwas_id}/pval_5e-08/r2_0.1/kb_1000/window_1000000/{eqtl_id}.tsv`. Per the pleiotropy workflow it also has `gwas417/tophits/{gwas_id}/…/hg38.tsv`; that workflow downloads it from `zenodo.org/records/14064653/files/…` and checks md5 d8fc8f8b1b639cd8ab356ad71f2f28e2.
     - Columns: chrom, pos, rsid, ref, alt, eqtl_gene_id, gwas_beta, gwas_pval, gwas_id, eqtl_beta, eqtl_pval, eqtl_id, PP.H4.abf, SNP.PP.H4, nsnps, PP.H3.abf, PP.H2.abf, PP.H1.abf, PP.H0.abf, coloc_variant_id, coloc_region.
     - One row per SNP per tested pair. PP.H0–H4, nsnps, the region, the GWAS lead and both trait IDs are repeated on each SNP row. `molecular_trait_id` (the probe, for microarray data) is not kept.
     - **It lists every tested pair, not just hits.** The code writes every pair with no filter (the SNP.PP.H4 filter is commented out), and the DataCite example rows have PP.H4.abf = 0.108 and PP.H1.abf = 0.891.
     - Size: unknown (DataCite "sizes" is empty; Zenodo page not reachable).
  2. `gwas2eqtl0.1.3.tsv.gz`: the "filtered version … PP.H4.abf ≥ 0.75 and SNP.PP.H4 ≥ 0" used by the web app.
     - Columns: chrom, pos19, pos38, cytoband, rsid, ref, alt, gwas_trait, gwas_class, gwas_beta, eqtl_gene_symbol, eqtl_beta, eqtl_id, eqtl_gene_id, gwas_id, gwas_pval, eqtl_pval, pp_h4_abf, snp_pp_h4, tophits_variant_id, nsnps. It has PP.H4 only, not H0–H3.
     - About 8,824,741 rows (web front page). Hits only.
     - The same file is linked from the web app's About page via https://osf.io/fcp7m, which redirects to an OSF login.
- **Web application** https://gwas2eqtl.tagc.univ-amu.fr/gwas2eqtl/: opens; it is a query interface over the PP.H4 ≥ 0.75 table (max 100,000 rows per query). There are also UCSC track hubs in github.com/aitgon/gwas2eqtl_trackhub. Hits only.
- **Bottom line:** if the Zenodo tar.gz is intact, it gives everything needed for a pair-by-pair comparison, including losses. Nothing in the supplement does.

## 11. Code
- https://github.com/aitgon/gwas2eqtl (MIT; default branch `develop`; one push on 2024-11-10). It contains the full coloc step:
  - `workflow/scripts/run_coloc.R` (13 kB, read in full);
  - Snakemake files `snkfl_all.yml`, `snkfl_coloc.yml`, `snkfl_tophits.yml`, `snkfl_gwas.yml` (download and Picard liftover), `snkfl_eqtl.yml` (eQTL Catalogue download), `snkfl_eur_maf.yml` (1000G EUR AF);
  - `dwnld_ieugwasr_tophits.R`, `dwnld_gwas_info.py` (GWAS selection) and the container definition.
  - The README gives the exact run command: `pval=5e-8 r2=0.1 kb=1000 window=1000000`. The stray `config/snkmk_all.yml` (window 500000, pval 1e-7) belongs to an older setup and does not match the deposited directory names.
- https://github.com/aitgon/gwas2eqtl_pleiotropy (MIT): downstream analysis.
  - `src/insrt_coloc.py` loads the Zenodo tar with PP.H4 ≥ 0.75 and SNP.PP.H4 ≥ 0, keeping the best PP.H4 per variant/gene/GWAS/dataset.
  - `src/cmpt_proportion_tophits_eqtl.py` makes Suppl. Table 3.
  - `config/20snkfl_all_30snkfl_vep_fig3f.yml` sets snp_pp_h4: 0.5.

## 12. What a rerun would need, step by step
1. **GWAS:**
   - 417 OpenGWAS VCFs (GRCh37). In practice only the 335 with leads matter, and only 293 produced any colocalisation.
   - This needs an OpenGWAS account and JWT token; the website limit is 20 VCFs per day. Per-file sizes are not stated; I did not check them.
   - Public alternatives: GWAS Catalog FTP for ebi-a, Neale lab for ukb-a/ukb-d. These differ in format and allele coding.
   - Lift to hg38 with Picard LiftoverVcf as in the code, keep ES/SE/SS/AF, and fill missing AF from 1000G phase 3 EUR.
2. **GWAS leads:** take them from `gwas417/tophits/*/…/hg38.tsv` in the Zenodo tar, rather than re-clumping through the (now token-protected) API, whose result may have changed.
3. **eQTL:**
   - The 127 datasets in the exact 2022 version are no longer online. Use the current QTD files: about 2–5 GB each, so roughly 300–500 GB in total, or remote tabix queries; plus the permuted files.
   - 54 of 127 datasets (mainly GTEx) have been reprocessed with different sample sizes, so published PPs can only be expected to reproduce for the others, if at all.
4. **To reproduce the published numbers:**
   - lead ±500 kb windows, skipping leads in chr6:25–35 Mb;
   - eGenes with p_perm < 0.01 whose permutation lead lies in the window;
   - **only GWAS variants with p < 5e-8**;
   - exact matching on chrom/pos/ref/alt/rsid;
   - both datasets as `type='quant'`, GWAS N = per-variant SS, eQTL N = an/2, default priors;
   - call at PP.H4 ≥ 0.75.
5. **For PWCoCo:** run on full windows, not on the p-filtered subsets, because conditioning makes no sense on 3–7 variants that are all in LD with one lead.
   - That means also running ordinary coloc on full windows as a second baseline.
   - Each side needs allele frequencies (OpenGWAS AF partly missing) and per-variant N (SS sometimes missing).
   - The case-control GWAS should be treated as 'cc' with case fractions from metadata.
6. **Scale:** 417 × 127 at full scale is very large. A realistic subset would be UK Biobank GWAS × the ≥ 99%-EUR eQTL datasets with unchanged sample sizes. That subset avoids both the LD and the version problems, but it is no longer "the published analysis".

## 13. Verdict for our purpose
**not usable** as the main target, though it would be "usable with caveats" as a side example.

Strongest reasons for:
1. Every tested pair, not just hits, is reportedly deposited (Zenodo `gwas2eqtl_colocalization_full.tar.gz`). Rows carry PP.H0–H4, nsnps, region, GWAS lead and both trait IDs, so gains and losses could be counted.
2. The complete pipeline code is public, including the exact `coloc.abf` call, defaults, windows and filters. The GWAS leads are deposited too.
3. The GWAS side is mostly UK Biobank (243/417) or European consortia, which fit INTERVAL LD well. The eQTL Catalogue files carry beta, se, maf and an for all cis variants.

Strongest reasons against:
1. **The published coloc is not standard coloc.** Only GWAS variants with p < 5e-8 inside each window were used, so nsnps is 3–7 in all deposited examples, and eQTL signals at non-significant GWAS variants are invisible. To reproduce the published numbers one must copy this truncation, and conditional analysis on such tiny, all-in-LD sets is meaningless. Any "gain/loss" against the published calls would mix two effects: the truncation and the conditioning. The comparison would be unfair and hard to interpret.
2. **The exact inputs are no longer public.** The legacy eQTL Catalogue files used (April 2022 list) return 404, and 54/127 datasets, including all 49 GTEx tissues, have since been reprocessed with different sample sizes. OpenGWAS VCFs need a login token. Exact reproduction of step (1) is therefore not possible.
3. **LD and data mismatch:**
   - 81/127 eQTL datasets come from mixed-ancestry studies (GTEx 15% non-EUR; Schmiedel, Quach, Nedelec, BrainSeq, PhLiPS ≈ 35–52% non-EUR), plus 4 "Mixed" GWAS.
   - Case-control GWAS were run as 'quant'.
   - The test count is not stated and is very large.
   - Several numbers in the paper do not match its own supplement (7,040 vs 5,620 genes; 10,621 vs 14,056 leads; the web page says 100 kb windows).

## 14. What I could not check
- **Zenodo:** both `https://zenodo.org/api/records/14064652` and the record returned HTTP 403 "Access to this resource has been restricted due to unusual traffic from your network". As instructed, I did not use the offered "unblock" link, mirrors or archives.
  - The file names, layout and example rows come from the DataCite DOI metadata (api.datacite.org) and the pleiotropy repo's workflow (URL and md5).
  - Not verified: **file sizes, whether the tar.gz is complete, and the actual number of tested pairs.**
- **OSF** (https://osf.io/fcp7m, the website's "Full table" link): the API returned 401 and the download link redirects to accounts.osf.io/login. I did not log in.
- **OpenGWAS:** VCF downloads and the gwasinfo API need a JWT/account (401). I did not log in. I could not verify the VCF columns: a user rule forbids inspecting VCF files, it blocked my header-only request to one VCF URL, and I did not retry.
- **eQTL Catalogue legacy files** (the exact versions used): 404. I checked current-release headers and three directory listings instead, not all 127.
- **Not stated in the paper or code:**
  - the coloc package version (unpinned CRAN install);
  - the clumping reference panel (OpenGWAS server-side);
  - the number of tests;
  - the number of colocalising pairs (as opposed to variants and SNP-level rows).
- **Unresolved discrepancies:**
  - 7,040 eQTL genes stated vs 5,620 distinct genes in Suppl. Table 4;
  - 10,621 leads from 335 GWAS vs 14,056 leads summed over the 275 GWAS in Suppl. Table 3;
  - Methods say both eQTL and GWAS variants were p-filtered, but the code filters only GWAS;
  - Results cite "Mu et al. [9]", but ref. 9 is Giambartolomei 2014 and Mu et al. is ref. 8.
- **Supplementary PDF** (mmc1.pdf, 8 pages): figures only (396 characters of text). I read the figure legends in mmc7.docx in full but did not view the images. The legends show no colocalisation numbers or methods beyond the main text.
- **Instruction-like text:** none found in the paper, supplements or web pages. The Zenodo 403 page contained a "restore access" link, which I did not follow.

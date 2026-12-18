*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P1942. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P1942: deep read

Both traits are molecular: plasma protein levels (INTERVAL, SomaLogic) against gene expression (eQTL Catalogue). There is no disease GWAS. In this form the INTERVAL pQTL data take the place of the "GWAS side" (field 6), and the eQTL datasets are the "molecular side" (field 7).

## 1. Citation
- Authors: Ralf Tambets (first), Anastassia Kolde, Peep Kolberg, Michael I. Love, Kaur Alasoo (last; lead contact). 5 authors.
- Title: "Extensive co-regulation of neighboring genes complicates the use of eQTLs in target gene prioritization"
- Journal: Human Genetics and Genomics Advances (HGG Advances) 5(4): 100348, 10 October 2024. Epub 29 August 2024. Received 2 Feb 2024; accepted 27 Aug 2024.
- DOI: 10.1016/j.xhgg.2024.100348. PMCID: PMC11416642. PMID: 39210598.

## 2. One-paragraph summary
This is a benchmark of eQTL-based target-gene prioritisation that uses cis-pQTLs as ground truth.
- The authors re-analysed the INTERVAL SomaLogic plasma pQTL data (n = 3,301) with the eQTL Catalogue `qtlmap` workflow and SuSiE fine-mapping. 793 aptamers ("proteins") had at least one purity-filtered credible set.
- Each protein was colocalised against 131 gene-expression datasets from the eQTL Catalogue (34 studies, n = 65–702).
- Key assumption: the gene coding for the protein is the causal gene. A colocalisation with that gene is a true positive (TP); a colocalisation with any other gene is a false positive (FP).
- Methods compared:
  - three colocalisation methods: coloc.abf (one causal variant), coloc.susie (SuSiE log Bayes factors, multiple signals) and CLPP;
  - a closest-gene heuristic;
  - five MR methods, applied only to gene–protein pairs with two or more colocalising signal pairs.
- An extra arm uses the AdipoExpress adipose eQTL meta-analysis (n = 2,344). Its all-but-one conditional statistics are converted to approximate Bayes factors and fed to coloc.susie, which is close in spirit to conditional-then-coloc.
- Colocalisation is the core of the paper. Headline results:
  - coloc.abf: precision 48.1%, recall 44.1%;
  - coloc.susie (first pQTL signal): precision 45.1%, recall 46.3%;
  - CLPP: precision 68.5%, recall 17.5%;
  - closest gene (beats all colocalisation methods): precision 71.9%, recall 76.9%;
  - multi-signal coloc.susie + random-effects IVW-MR: precision 81.1%, recall 7.1%.

## 3. The colocalisation analysis that was run
There are three methods, all run by one Nextflow workflow on the same grid of eQTL dataset × INTERVAL aptamer. Block A (coloc.abf) is the one-variant analysis we would reproduce. Block B (coloc.susie) is the largest: it tests every signal pair and gives the most hits (8,501 triplets stated). Block C (CLPP) and block D (AdipoExpress) are smaller.

### A. coloc.abf (one causal variant): the analysis to reproduce
- **Software and version:**
  - The authors' own workflow, https://github.com/ralf-tambets/coloc (`main_pqtl.nf`, `bin/coloc_v3_pqtl.R`), calling R `coloc::coloc.abf()`. In the repository, coloc.abf is called "coloc v3".
  - Container: `quay.io/eqtlcatalogue/coloc:v23.05.1`.
  - The coloc package version is not stated in the paper (Methods, Web resources) and is not pinned in the code. I could not see the container's recipe (the eQTL-Catalogue/colocalisation Dockerfile I found is for the older merge-step image `colocalisation:v21.01.1`).
- **One-variant version stated explicitly?** Yes.
  - Results: "We used three Bayesian colocalization methods: coloc.abf,1 which assumes a single causal variant per locus; coloc.susie,2 which supports multiple fine-mapped causal variants; and colocalization posterior probability (CLPP)11 defined at the variant level."
  - Also: "Since coloc.abf is only able to work with the strongest signal in a locus, we restricted coloc.susie to use only the first pQTL signal ..."
- **Priors:** p1 = 1e-4, p2 = 1e-4, p12 = 5e-6. These are NOT the coloc defaults (p12 is half the default).
  - Methods: "The prior probabilities that an SNP is associated with either trait were set at 1 × 10−4 and the prior probability that an SNP is associated with both traits was set at 5 × 10−6."
  - Code, `coloc_v3_pqtl.R` line 147: `coloc.abf(dataset1 = eqtl_dataset, dataset2 = pqtl_dataset, p1 = 1e-4, p2 = 1e-4, p12 = 5e-6)`.
- **Region:**
  - Paper: "We set the cis-window for each locus at 2 million base pairs centered at the TSS."
  - Paper: coloc.abf was run "between each eQTL gene and a subset of the cis-pQTLs that fell in the cis-window, unless more than 90% of the variants in the pQTL gene fell outside the cis-window."
  - Code (`bin/gene_meta.R`): the window is the eQTL gene's `phenotype_pos` ± 1 Mb, using the eQTL Catalogue phenotype metadata (Zenodo 7808390).
  - The pQTL rows used are those of the INTERVAL file whose position falls in that window. Each aptamer's own summary statistics cover only its own ±1 Mb cis region (the credible-set `region` column shows 2 Mb regions such as `chr1:8997206-10997206`). So the variants actually analysed are the intersection of the two cis windows.
  - The "90% outside" rule is implemented as: skip the pair if the number of shared variants divided by max(n eQTL variants, n pQTL variants) is below 0.1.
- **Which pairs were tested, and filters:**
  - Paper: "We ran colocalization analyses pairwise between all eQTL datasets and pQTL data from the INTERVAL study."
  - Paper, post hoc filters: "We only included protein coding genes in the analysis ... We also excluded all protein complexes from the INTERVAL dataset". Downstream evaluation used "793 proteins that had at least one purity-filtered SuSiE credible set."
  - There is no MR, SMR or TWAS pre-selection.
  - Filters found only in the code, not in the paper:
    1. eQTL genes are kept only if their permutation `p_beta` has Benjamini–Hochberg FDR < 0.01 within the dataset (`gene_meta.R`: `p.adjust(p_beta, 'fdr')`, `filter(FDR < 0.01)`).
    2. At least 300 variants are required for the eQTL gene and for the aptamer.
    3. The example inputs (`bioinformatics_example/*.tsv`) use the eQTL Catalogue `*.cc.tsv.gz` files. These contain only molecular traits with at least one SuSiE credible set (eQTL Catalogue `Columns.md`). So in practice the grid is eGenes with credible sets × aptamers with credible sets.
- **Inputs to coloc** (code; the paper says "(beta, standard error, MAF)"):
  - `beta`, `varbeta = se^2`, `N = an/2` (per variant), `MAF = maf`, `type = "quant"`, `snp = variant` (`chr_pos_ref_alt`).
  - No sdY is given, so coloc estimates it from varbeta, N and MAF.
  - This is the same for both traits.
- **Threshold:**
  - "A signal was significant if PP4 exceeded 0.8."
  - There is no H4/(H3+H4) rule and no LD check.
- **Build, matching and MHC:**
  - GRCh38 throughout. The eQTL Catalogue uses GRCh38. INTERVAL was re-imputed to "the 1000 Genomes 30x on GRCh38 reference panel with the eQTL-Catalogue/genimpute v23.07.1 workflow", starting from the Affymetrix Axiom UK Biobank array positions, because CrossMap lift-over "caused some artifactual fine-mapping results".
  - Matching is by exact variant ID `chr_pos_ref_alt`, with ALT the effect allele on both sides.
  - Positions with more than one variant (multi-allelic sites) are dropped, as are NA or NaN SEs (code).
  - MHC handling: not stated in the paper, and there is no MHC filter in the code. 295 rows of Table S7 have a pQTL lead variant inside chr6:28.5–33.5 Mb (GRCh38).

### B. coloc.susie (multiple signals): the largest in hits and in signal-pair tests
- **Software:** `bin/coloc_v5_pqtl.R` calling `coloc.bf_bf()` on the eQTL Catalogue SuSiE `lbf_variable1..10` matrices for both traits.
  - Methods: "Data preparation for coloc.susie2 was similar to that of coloc.abf with the exception that the input data consisted of SuSiE log Bayes factors (LBFs) for all fine-mapped signals instead of marginal betas and standard errors. We used the coloc.bf_bf function ..."
- **Priors and threshold:** "the same prior probabilities of association as for coloc.abf" (code: `p1=1e-4, p2=1e-4, p12=5e-6`); significant if PP4 > 0.8 for a signal pair.
- **Region:** the same eGene window (TSS ± 1 Mb, FDR < 0.01 eGenes). At least 300 pQTL variants are required in the window. There is no shared-variant fraction rule here.
- **Output:** every eQTL-signal × pQTL-signal pair, with `idx1`/`idx2` = SuSiE L index.
- SuSiE was run by the eQTL Catalogue `qtlmap` workflow (INTERVAL: "qtlmap v23.02.1"). The paper does not say how LD was obtained. The workflow runs on individual-level genotypes, so LD is in-sample; no external LD reference is used anywhere.

### C. CLPP
- PIP(eQTL) × PIP(pQTL), joined by variant name and summed over each eQTL credible set. Significant if CLPP > 0.1 (`bin/clpp_pqtl.R`).

### D. AdipoExpress (conditional statistics fed to coloc.susie)
- Paper: "we first converted the all-but-one conditional betas and standard errors to log approximate Bayes factors (LABFs) using the process.dataset() function from the coloc R package. Subsequently, we used the LABFs in place of the log Bayes factors in the coloc.susie method."
- The AdipoExpress data were lifted from GRCh37 to GRCh38 with MungeSumstats.
- Not stated: which AdipoExpress input (marginal or conditional) was used for coloc.abf (Table S6 has 180 AdipoExpress rows). This step is not in the GitHub repository.

## 4. Numbers
- **Total number of tests:** not stated anywhere.
  - Where I looked: Methods, all Results sections, Notes S1, Tables S1–S9, the README and code.
  - It cannot be derived from the supplement, because Tables S5–S7 list only hits. Table S8 gives, per dataset, the number of evaluated aptamers ("proteins": 793 for coloc.abf, 792 for coloc.susie first signal, 783 for CLPP first credible set) but not the number of gene–aptamer pairs tested.
  - The grid could be rebuilt from public files with the code's rules (FDR < 0.01 eGenes from the `*.permuted.tsv.gz` files, TSS ± 1 Mb, at least 300 variants, at least 10% overlap); this was not done here.
- **Units:** "proteins" in the paper are SomaLogic aptamers (SeqIds such as `POSTN.6650.20.3..1`; POSTN has two). 793 aptamers were evaluated.
  - Public `QTD000584.credible_sets.tsv.gz` (my count): 802 aptamers (746 gene symbols) with ≥1 credible set; 792 with an L1 set; 445 with L2; 71 with L5. This matches the paper's "two or more pQTLs for 445 (56%) proteins with 71 (9%) having five or more".
- **coloc.abf hits** (Methods: "This approach yielded 4,890 unique colocalizing gene-protein-dataset triplets (Table S6)"; Table S6 has 4,890 rows):
  - 4,710 rows come from the eQTL Catalogue and 180 from AdipoExpress.
  - eQTL Catalogue part: 728 unique gene–aptamer pairs, 648 genes, 453 aptamers (424 protein symbols), 350 TP pairs.
  - This gives precision 350/728 = 48.1% and recall 350/793 = 44.1%, exactly the published values. Table S8's per-dataset counts of coloc.abf signals equal the Table S6 row counts in all 131 datasets.
- **coloc.susie hits** (Methods: "8,501 unique colocalizing gene-protein-dataset triplets (Table S7)"):
  - The sheet has only 8,083 filled rows (see field 10): 1,248 gene–aptamer pairs, 1,084 genes, 602 aptamers.
  - Paper, first pQTL signal only: "coloc.susie found the correct gene for 367 of the 793 proteins ... (46.3% recall)", precision 45.1%, and 482 aptamers with any colocalisation.
- **CLPP hits:** 2,278 triplets (Table S5). These form 331 gene–aptamer pairs on 263 aptamers. First credible set only: 183 aptamers, precision 68.5%, recall 17.5%.
- **Multi-signal pairs:** "321 gene-protein pairs with two or more colocalizing QTLs ... 96 of them being unique". 68 of the 96 are TPs (Table 1).
- **Sums over Table S8, eQTL Catalogue only:**
  - coloc.abf: 4,710 colocalising signals (3,169 TP, 1,541 FP);
  - coloc.susie (first signal): 5,118 (3,387 TP, 1,731 FP);
  - CLPP (first): 1,563 (1,290 TP, 273 FP).

## 5. Did the authors already go beyond one variant?
Yes. This is the point of the paper, and it contains exactly the cross-check we want.

**Methods beyond one variant:**
- coloc.susie on SuSiE LBFs (up to 10 effects per trait) for all 131 datasets, all signal pairs.
- CLPP on credible sets.
- AdipoExpress: all-but-one conditional statistics → LABF → coloc.bf_bf. This is effectively conditional analysis followed by coloc, like PWCoCo, but with the meta-analysis's own conditioning and no LD reference.
- MR on the 96 multi-signal pairs.

**What was compared, on which pairs, with which numbers:** the comparison is coloc.abf against coloc.susie (and CLPP), run by the same workflow on the same grid (131 eQTL Catalogue datasets × INTERVAL aptamers, same eGene windows and priors). The grids are not quite identical: coloc.abf needs at least 300 variants on both sides and at least 10% shared variants, while coloc.susie needs at least 300 pQTL variants in the window.

1. **Figure 2A, aptamer level, first pQTL signal only for coloc.susie and CLPP** (the text: "for an objective comparison of the three methods").
   - Text: coloc.susie "482 of the 793 tested, 57 of which were not discovered using the other two methods"; CLPP "183 colocalizations, all of which were also detected by the other methods".
   - The UpSet plot is vector-only. I decoded which dots are filled from the PDF drawing commands; two copies of the plot gave the same result:

     | Intersection | Aptamers |
     |---|---:|
     | abf ∩ susie only | 227 |
     | all three | 171 |
     | susie only | 72 |
     | abf only | 58 |
     | CLPP ∩ susie only | 12 |

   - This implies coloc.susie = 482 ✓, CLPP = 183 ✓ and coloc.abf = 456.
   - Two inconsistencies with the paper: the figure shows 72 susie-only aptamers, not the 57 in the text; and the figure's coloc.abf set is 456, while Table S6 and Figure S1 give 453.
2. **Figure S1, aptamer level, all pQTL signals.** The image is readable:

   | Intersection | Aptamers |
   |---|---:|
   | abf ∩ susie only | 219 |
   | all three | 218 |
   | susie only | 120 |
   | CLPP ∩ susie only | 45 |
   | abf only | 16 |

   - This gives coloc.susie 602, coloc.abf 453 and CLPP 263.
   - I reproduced all five numbers exactly from Tables S5–S7 (eQTL Catalogue rows).
3. **Figure 2B, gene–aptamer pair level, all 131 datasets pooled, recall denominator 793:**

   | Method | Precision | Recall |
   |---|---:|---:|
   | coloc.abf | 48.1% (350/728) | 44.1% (350/793) |
   | coloc.susie (first signal) | 45.1% | 46.3% (367/793) |
   | CLPP (first credible set) | 68.5% | 17.5% |
   | Closest gene body | 71.9% | 76.9% |
   | Closest TSS | 67.9% | 68.1% |

   - The coloc.abf numbers are reproduced from Table S6.
   - In the Discussion the closest-TSS precision is given as 67.8%.
4. **Figure 2D:** precision and recall by pQTL credible-set index (coloc.susie against closest gene), for example "42.2% vs. 58.5% for third signals". The numbers are shown only in the figure.
5. **Table S8 (Note S1), per dataset, the same three methods:**
   - Means across datasets: coloc.abf and coloc.susie about 67% precision and 3% recall (my recomputation: 67.9% / 3.05% for abf, 67.2% / 3.26% for susie); CLPP 84.5% / 1.2%.
   - GTEx whole blood (QTD000356):

     | Method | Signals | Precision | Recall |
     |---|---:|---:|---:|
     | coloc.abf | 65 | 70.8% | 5.8% |
     | coloc.susie | 69 | 63.8% | 5.6% |
     | CLPP | 27 | 70.4% | 2.4% |

   - GTEx liver (QTD000266):

     | Method | Signals | Precision | Recall |
     |---|---:|---:|---:|
     | coloc.abf | 33 | 51.5% | 2.1% |
     | coloc.susie | 31 | 54.8% | 2.1% |
     | CLPP | 10 | 90% | 1.1% |

6. **AdipoExpress vs TwinsUK adipose (QTD000534).** "the number of colocalizing gene-protein pairs increased by approximately 2-fold for both coloc.abf (from 98 to 195) and coloc.susie (104–242, first signal only)"; multi-signal pairs went from 8 to 35.
   - Table S8 confirms 98, 104 and 242 (141 TP + 101 FP).
   - Table S6 holds only 180 AdipoExpress coloc.abf rows, not 195.
7. **My own triplet-level overlap from the tables** (eQTL Catalogue; each table holds only hits; see the caveats on Table S7 in field 10):

   | Comparison | coloc.abf | coloc.susie | Both | abf only | susie only |
   |---|---:|---:|---:|---:|---:|
   | susie, any signal pair | 4,710 | 8,083 | 4,140 | 570 (292 TP / 278 FP) | 3,943 (2,030 TP / 1,913 FP) |
   | susie, listed pair is pQTL L1 | 4,710 | 4,991 | 3,947 | 763 | 1,044 |

   - Of the 3,943 susie-only triplets in the first row, 2,899 are listed with a secondary pQTL signal (L ≥ 2).
   - The second row underestimates coloc.susie: only one pair per triplet is listed, so the per-dataset totals give 4,991 here against 5,118 in Table S8.

**Quotes on the one-variant assumption:**
- "Since coloc.abf is only able to work with the strongest signal in a locus, we restricted coloc.susie to use only the first pQTL signal and CLPP to use only the first pQTL credible set for each protein for an objective comparison of the three methods."
- On POSTN: "The two independent signals can also be seen on the coloc.abf plot (Figure 1B), where they had proportional effects on gene and protein levels and thus did not interfere with the single causal variant assumption of coloc.abf."
- "recall of the colocalization approach decreased significantly for secondary pQTL signals (Figure 2D), suggesting that there might be less power to detect colocalizations at secondary signals due to their smaller effect sizes."
- On eQTL power: "even in the group of datasets with the largest sample size (n > 350) only 20% of the genes had multiple independent fine-mapped eQTLs ... most current eQTL datasets are too small to effectively fine-map multiple independent signals."
- On AdipoExpress: "Although AdipoExpress was not able to use SuSiE for fine-mapping due to the risk of FPs,29 they used all-but-one conditional analysis30 to identify conditionally distinct signals."

## 6. GWAS side (here: INTERVAL plasma protein levels)
- **Trait:** plasma protein levels on SomaLogic SOMAscan aptamers.
  - The pre-processed abundances were downloaded from EGA (EGAD00001004080) and inverse-normal transformed. Aptamers were mapped to Ensembl genes with g:Profiler; the mapping is on Zenodo 10.5281/zenodo.7808390, file `SomaLogic_Ensembl_96_phenotype_metadata.tsv.gz` (126.5 kB, record v23.04.1, checked via the Zenodo web page).
  - The cis-pQTL scan and SuSiE were run with eQTL-Catalogue/qtlmap v23.02.1. Covariates are not stated in this paper.
- **Cohort:** INTERVAL (Sun et al. 2018 SomaLogic subcohorts of 2,731 + 831). "After genetic quality control, 3,301 participants remained."
  - The participants are blood donors recruited at 25 NHSBT centres in England.
  - Ancestry restriction: not stated in this paper (Methods "Datasets used in the analysis" refers to ref. 10 for QC).
- **Full summary statistics:** eQTL Catalogue dataset QTD000584 (study QTS000035, labelled "Sun_2018", plasma, quant_method "aptamer", n = 3,301 in metadata releases r6, r7 and r8). Data availability: "The pQTL summary statistics and fine-mapping results from the INTERVAL cohort have also been deposited to the eQTL Catalogue under the accession QTD000584."
  - Files verified on 2026-12-18 (HTTP listing, HEAD requests and byte-range reads of the first lines only):

    | File | Size | Date |
    |---|---:|---|
    | `https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/sumstats/QTS000035/QTD000584/QTD000584.all.tsv.gz` | 731.6 MB | 6 Apr 2023 |
    | `.../QTD000584.cc.tsv.gz` | 216.2 MB | |
    | `.../QTD000584.permuted.tsv.gz` | 0.1 MB | |
    | `https://ftp.ebi.ac.uk/pub/databases/spot/eQTL/susie/QTS000035/QTD000584/QTD000584.credible_sets.tsv.gz` | 1.0 MB | |
    | `.../QTD000584.lbf_variable.txt.gz` | 459.6 MB | |

  - I downloaded only the 1 MB credible-set file, to count signals.
- **Columns** (header read): `molecular_trait_id (aptamer), chromosome, position (GRCh38), ref, alt, variant, ma_samples, maf, pvalue, beta, se, type, ac, an, r2, molecular_trait_object_id, gene_id, median_tpm, rsid`.
  - Effect size: yes (`beta`). Standard error: yes (`se`).
  - Effect allele: yes. eQTL Catalogue `Columns.md`: "alt - GRCh38 alternative allele (also the effect allele)".
  - Allele frequency: `maf` is the minor allele frequency, not the effect-allele frequency. ALT frequency = `ac/an`, from rounded genotypes.
  - Per-variant sample size: `an/2`; the first rows show an = 6,602, i.e. 3,301.
  - Imputation r2 is present.
  - `.all` holds every tested variant–aptamer pair. `.cc` is restricted to aptamers with at least one credible set.
- **Individual-level data:** EGA EGAD00010001544 (genotypes) and EGAD00001004080 (proteins). Access is controlled ("after access was approved by the 'Plasma pQTLs in INTERVAL cohort' data access committee"). They are not needed for a summary-statistics rerun.

## 7. Molecular side (eQTL)
- **131 gene-expression datasets** from 34 studies in the eQTL Catalogue.
  - Table S1: 113 RNA-seq (`ge`) and 18 microarray datasets, n = 65–702, covering immune cells (naive and stimulated), brain regions, GTEx tissues, iPSC-derived cells, LCLs, placenta, islets and others.
  - The paper says "eQTL Catalogue release 6". However, Table S1 matches the release 7 metadata exactly (all 131 IDs present, identical sample sizes).
  - Four datasets are absent from the release 6 metadata table: QTD000564 and QTD000569 (Aygun_2021), QTD000574 (PISA) and QTD000579 (Walker_2019). Their FTP files are dated 20 May 2024, after the paper was received (2 Feb 2024), so the public files may differ from what the authors used. All other checked files are dated 6 Apr 2023.
- **Ancestry:** not stated in the paper or in Table S1. The eQTL Catalogue metadata tables r6, r7 and r8 have no ancestry column either.
  - The paper's own reference titles show that some included studies compare populations: Nédélec 2016, "Genetic Ancestry and Natural Selection Drive Population Differences in Immune Responses to Pathogens"; Quach 2016, "Genetic Adaptation and Neandertal Admixture Shaped the Immune System of Human Populations".
  - So the eQTL side is not uniformly European. Ancestry must be checked per dataset.
- **Full summary statistics (all tested variants):** public on the legacy (release ≤7) eQTL Catalogue FTP, using paths from `eQTL-Catalogue-resources/tabix/tabix_ftp_paths.tsv`:
  - `.../sumstats/<QTS>/<QTD>/<QTD>.all.tsv.gz` (all tested variant–gene pairs);
  - `.../<QTD>.cc.tsv.gz` (genes with ≥1 credible set);
  - `.../<QTD>.permuted.tsv.gz`;
  - `.../susie/<QTS>/<QTD>/<QTD>.credible_sets.tsv.gz` and `.lbf_variable.txt.gz`.
- **Verification:**
  - HEAD requests for all 131 × 3 files (`.all`, `.cc`, LBF) all returned HTTP 200. Totals: `.all` 490.1 GB, `.cc` 71.6 GB, LBF 151.9 GB.
  - Headers read for QTD000216 (GTEx fibroblast) `.cc` and LBF: the same columns as QTD000584 (beta, se, maf, ac, an, ref/alt with ALT as effect allele, rsid, r2), GRCh38. The `an` in the first rows is 966, i.e. N = 483 = Table S1.
  - The data access page states that "Tabix access has now been deprecated, but remains available for legacy release 7 datasets". Release 8 lives under `/pub/databases/spot/eQTL/r8/`.
  - The r8 metadata lists larger GTEx sample sizes (e.g. QTD000116 581 → 711), so a rerun must use the legacy files, not release 8.
- **AdipoExpress (adipose eQTL meta-analysis, Brotman et al. 2023):**
  - n = 2,344 "all ancestries" (a EUR-only set of n = 2,256 also exists).
  - Studies: METSIM (N), METSIM (S), FUSION, TwinsUK, GTEx.
  - Page live: https://mohlke.web.unc.edu/data/adipoexpress/ (files dated 2023-12-04, served from an anonymous FTP; not downloaded).
  - Marginal full summary statistics (2.8 GB): hg19, columns `chr, pos, ref, alt (effect allele), SNP, ENSG, gene, studies, beta, se, pval, N`. There is no allele-frequency column.
  - All-but-one conditional statistics (4.0 GB): `beta, se, pval, lead_SNP, EAF, SNP_N, gene_N`.
  - The paper's n = 2,344 implies the all-ancestry files.

## 8. INTERVAL
- Yes. The whole "GWAS side" is INTERVAL: the SomaLogic plasma pQTLs of 3,301 INTERVAL donors (EGA EGAD00001004080 and EGAD00010001544), re-analysed and published as eQTL Catalogue QTD000584.
- INTERVAL is not used as an LD reference: coloc.abf needs none, and SuSiE was run on individual-level data.
- None of the eQTL datasets is from INTERVAL.
- Consequence: our INTERVAL LD reference (about 50k) would contain the very individuals of the pQTL side. Note that QTD000584 was re-imputed by the eQTL Catalogue (Axiom UKB-array positions → 1000G 30x GRCh38), so its variant set and build may differ from our INTERVAL panel's imputation.

## 9. LD fit
- **pQTL side:** excellent (the same cohort, English blood donors).
- **eQTL side:** mixed. Many datasets are UK or north-west European, but the 131 datasets span 34 studies from different countries. At least two studies (Nédélec 2016, Quach 2016) are designed around population differences, and GTEx and other US cohorts are multi-ethnic. None of this is documented in the paper; check per dataset.
- **Worst-fitting:** the AdipoExpress all-ancestry meta-analysis (multi-cohort; Finnish-heavy if METSIM and FUSION are Finnish, which is general knowledge and not stated in the paper or on the page; it includes non-European donors). Next worst are the multi-ancestry immune datasets (Nédélec_2016, Quach_2016).
- For COJO on the eQTL side, a sensible rerun would restrict to datasets of European ancestry.

## 10. Published results we could compare against
All tables are in `data/suppl/P1942/mmc2.xlsx` (Data S1), computed on the original file:

| Sheet | Rows | Columns | Content | Only hits? |
|---|---:|---|---|---|
| `Table S1 - metadata` | 131 | `study_id, dataset_id, study_label, sample_group, tissue_id, tissue_label, condition_label, sample_size, quant_method` | The 131 eQTL datasets. The sheet declares 1,000 rows; the rest are blank. | n/a |
| `Table S5 - CLPP` | 2,278 (= the stated 2,278) | `dataset_name, gene_name, protein, CLPP, is_true_positive, gene_id, dataset_id, eqtl_lead, eqtl_max_pip, pqtl_lead, pqtl_max_pip, n_snps` | All pQTL credible sets; there is no pQTL credible-set index column, so the first-signal subset cannot be rebuilt. | Yes: minimum CLPP 0.10003. |
| `Table S6 - coloc.abf` | 4,890 (= stated) | `dataset_name, gene_name, protein, PP.H0.abf … PP.H4.abf, is_true_positive, gene_id, dataset_id` | All five PPs, Ensembl gene ID (also for microarray datasets), aptamer ID (matches `molecular_trait_id` of QTD000584), dataset ID. 180 rows are AdipoExpress (`dataset_id` = NA). No `nsnps` (the code writes it but it was dropped), no region or window. | Yes: minimum PP.H4 0.800147; Methods call it the "unique colocalizing" triplets. |
| `Table S7 - coloc.susie` | 8,083 filled (8,501 stated) | as S6 plus `gene_hit, protein_hit, gene_idx, protein_idx` (lead variants and SuSiE L indices) | One row per (dataset, gene, aptamer) triplet; see the problems below. No AdipoExpress rows. | Yes: minimum PP4 0.800066. |
| `Table S8 - coloc by dataset` | 394 | counts and precision/recall per method | 131 datasets × 3 methods, plus one AdipoExpress coloc.susie row. Columns `proteins, signals, tp/fp/fn_protein, tp/fp_signal, precision, recall`. | n/a |
| `Table S9 - IVW-MR (delta weight` | 78 | per dataset | Random-effects delta-weighted IVW-MR on multi-signal pairs. Sum (excluding AdipoExpress) 239 triplets, 215 TP; this matches Table 1 (205/215 TP, 10/24 FP with positive slope). | n/a |

Problems with Table S7:
- **Missing rows:** the sheet's declared range is 8,502 rows, but rows 8,085–8,502 (418 rows) are empty. This might be where AdipoExpress rows were cleared, but I could not verify that.
- **One pair per triplet:** secondary colocalising signal pairs are missing. In the POSTN example, `POSTN.6650.20.3..1` in GTEx fibroblast shows only eQTL L1 – pQTL L2 (PP4 0.979); the paper's second pair (eQTL L2 – pQTL L5, PP4 0.944) is absent. The listed pair is apparently the one with the highest PP4.
- **Effect on reproduction:** the table cannot reproduce the "321 multi-signal pairs" or the exact first-signal numbers (it gives 360 TP / 803 pairs where the paper has 367). It does reproduce Figure S1 at aptamer level exactly.

**Is every tested pair listed? No. Only significant hits are listed** (minimum PP4 > 0.8 and minimum CLPP > 0.1). Pairs with PP4 ≤ 0.8 and the size of the tested grid are not published.
- Losses can be counted against the published coloc.abf hits (4,710 eQTL Catalogue triplets with all five PPs).
- Gains and a full confusion table need the complete grid, rebuilt from the code's rules.
- The TP/FP label (`is_true_positive`) allows a precision/recall comparison.

## 11. Code
- https://github.com/ralf-tambets/coloc: public, MIT licence, created 2023-03-14, last push 2024-04-16, about 29 kB. The README says "NB! Not a polished product."
- It contains the coloc step:
  - `main_pqtl.nf`;
  - `modules/coloc_v3_pqtl.nf` and `bin/coloc_v3_pqtl.R` (coloc.abf, priors as above);
  - `modules/coloc_v5_pqtl.nf` and `bin/coloc_v5_pqtl.R` (coloc.bf_bf);
  - `bin/clpp_pqtl.R`;
  - `bin/gene_meta.R` (eGene FDR < 0.01 and TSS ± 1 Mb windows);
  - an example that downloads QTD000110 and QTD000584 from the eQTL Catalogue FTP and metadata from Zenodo 7808390.
- Not in the repository, although the Data availability statement says "The code used for colocalization and Mendelian randomization analyses is available at" this URL:
  - the MR scripts;
  - the AdipoExpress LABF conversion;
  - the downstream evaluation: protein-coding filter, protein-complex exclusion, the list of 793 aptamers, first-signal restriction, TP labelling, precision/recall.

## 12. What a rerun would need, step by step
1. **pQTL side:** QTD000584 from the legacy eQTL Catalogue FTP: `.cc` 216 MB or `.all` 732 MB, `.permuted` 0.1 MB, `credible_sets` 1 MB, LBF 460 MB (LBF only if coloc.susie is also redone).
2. **eQTL side:** the 131 datasets from the legacy (release ≤7, not r8) FTP: `.cc` 72 GB in total (`.all` 490 GB if genes without credible sets are wanted), `.permuted` files, LBF 152 GB (only for the coloc.susie comparison). Phenotype metadata from Zenodo 7808390: gene counts Ensembl 105, plus the HumanHT-12 / Affymetrix files for the microarray datasets, plus the SomaLogic file.
3. **Rebuild the grid** with `gene_meta.R` and `coloc_v3_pqtl.R` logic: FDR < 0.01 eGenes, TSS ± 1 Mb, at least 300 variants, at least 10% shared, multi-allelic positions removed. Then keep protein-coding genes, drop protein complexes and restrict to the 793 aptamers.
   - Neither the complex list nor the 793-aptamer list is published. The public credible-set file has 802 aptamers (792 with L1); the difference must be reconstructed.
4. **Reproduce coloc.abf** with p12 = 5e-6 and N = an/2. Target: Table S6, 4,710 eQTL Catalogue rows; 350 TP / 728 pairs.
5. **PWCoCo:** COJO per trait with the INTERVAL LD reference. Harmonisation issues:
   - GRCh38 variant IDs against the build of our LD panel;
   - eQTL Catalogue re-imputation (1000G 30x) against INTERVAL's own imputation, so variant overlap has to be checked;
   - `maf` is MAF, not ALT frequency, so use `ac/an` or panel frequencies;
   - N per variant = `an/2`;
   - chrX handling (an differs by sex);
   - multi-ancestry eQTL datasets: restrict or flag.
6. **AdipoExpress** (optional): GRCh37, anonymous FTP, 2.8–4 GB per file set; the LABF step is not in the code.
7. **Access:** nothing needs an application. The INTERVAL individual-level data (EGA, DAC) are not needed.
8. **Compute:** 131 datasets × (eGenes × nearby aptamers) is a large grid, likely of order 10^5 tests. This is an estimate, not stated in the paper.

## 13. Verdict for our purpose
**`good`** (close to excellent as a methods benchmark).

Strongest reasons for:
1. All summary statistics for both sides are public in one uniform GRCh38 format with beta, se, effect allele (ALT), allele counts and per-variant N. They are all online and verified (393 eQTL files plus QTD000584). The code with the exact coloc.abf call and filters is public, and the published coloc.abf hits reproduce exactly (350/728, 350/793).
2. The "GWAS side" IS INTERVAL (n = 3,301), so our LD reference fits one side perfectly.
3. The paper already compares coloc.abf with coloc.susie (and with the conditional-statistics coloc.susie of AdipoExpress) on the same grid. It also has a ground truth (TP = gene coding the protein), so gains and losses of PWCoCo can be scored as true or false, not just counted.

Strongest reasons against:
1. Only hits are published (PP4 > 0.8). The tested grid and the non-hit PPs are not, so gains require rebuilding the grid from code rules that are partly absent from the paper (FDR < 0.01 eGenes, at least 300 variants, `.cc` inputs, the 793-aptamer list). Table S7 is also incomplete (418 of 8,501 rows blank; only one pair per triplet).
2. The eQTL side has an uneven LD fit (34 studies, some multi-ancestry, ancestry undocumented) and small samples (65–702). Few secondary eQTL signals exist ("only 20% of the genes had multiple independent fine-mapped eQTLs" even at n > 350), which limits what conditioning on the eQTL side can add.
3. Molecular × molecular only, with no disease GWAS. The grid is huge (131 datasets) and pre-filtered to traits with credible sets on both sides.

What could make the comparison unfair or uninteresting:
- LD mismatch for non-European eQTL datasets and for AdipoExpress.
- Differences between the files used in 2023–24 and the current legacy files (four datasets re-dated May 2024).
- Internal inconsistencies in the paper:
  - susie-only aptamers: 57 (text) vs 72 (Figure 2A);
  - coloc.abf aptamers: 456 (Figure 2A) vs 453 (Figure S1 / Table S6);
  - AdipoExpress coloc.abf: 195 (text) vs 180 (Table S6);
  - TwinsUK adipose n: 381 (Results, Table S1) vs 415 (Discussion);
  - "release 6" vs release 7 metadata;
  - 81.1% vs 81.2% and 67.9% vs 67.8% (Results vs Discussion).

## 14. What I could not check
- **Figure 2:** it is vector-only and no PDF renderer (poppler) is available. I decoded Figure 2A's UpSet membership from the PDF drawing commands (two copies agreed). The Figure 2B/2D values come only from the text.
- **Coloc version:** the coloc package version inside `quay.io/eqtlcatalogue/coloc:v23.05.1` is unknown.
- **Table S7 blank rows:** what the 418 blank rows contained (AdipoExpress or not), and whether the listed pair is always the highest-PP4 pair. This holds for the POSTN example only.
- **Total number of tests:** not published, and not reconstructed from public files here.
- **eQTL ancestry:** the ancestry composition of each eQTL dataset is not given in the paper or the eQTL Catalogue metadata tables.
- **AdipoExpress:** files not opened (anonymous FTP; I only read the column descriptions on the web page). Which AdipoExpress input was used for coloc.abf is not stated.
- **EGA:** not accessed (controlled access).
- **Zenodo:** the API returned 403 to the scripted client; the record page was checked via WebFetch instead.
- **INTERVAL QC and covariates:** sample ancestry filters and protein covariates for the re-analysis are not stated in this paper (it refers to Sun et al. 2018); not checked further.
- No text in the paper, supplements or web pages read as instructions to me.

*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P1156. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P1156: deep read

## 1. Citation
- Authors: Omar El Garwany (first), Nikolaos I. Panousis, Andrew Knights, … Daniel J. Gaffney, Carl A. Anderson (last). There are 16 authors.
- Title: "Splicing QTL mapping in stimulated macrophages associates low-usage splice junctions with immune-mediated disease risk"
- Journal: Nature Communications 16: 7205. Published online 27 Aug 2025.
- DOI: 10.1038/s41467-025-61669-2. PMCID: PMC12391537. PMID: 40866368.
- Preprint: bioRxiv 10.1101/2023.05.29.542728 ("Low-usage splice junctions underpin immune-mediated disease risk"; that version used 21 IMDs).
- Companion eQTL paper on the same samples: Panousis et al. 2025, Nat Commun, 10.1038/s41467-025-61670-9. It is key P1188 in our corpus.

## 2. One-paragraph summary
MacroMap: iPSC-derived macrophages from 209 HipSci donors (British, European descent) profiled in 24 conditions. These are 2 precursor stages, 2 naive controls, and 10 stimuli each at 6 h and 24 h; there are 177–202 donors per condition (Suppl. Data 9). Splicing is quantified with LeafCutter (intron usage ratios). sQTLs are mapped per condition with QTLtools (cis ±1 Mb around TSS; 5,734 sGenes at FDR 5%). Response sQTLs are identified with mashr.

Colocalisation is central to the second half of the paper:
- **Main analysis:** plain `coloc.abf` between every QC-passed intron (not only significant sQTLs) of every gene near a genome-wide significant locus, in each of the 24 conditions, against 22 immune-mediated-disease (IMD) GWAS.
- **Results:** 715 genes (1,344 introns) colocalise at PP4 ≥ 0.75. Of 1,558 tested GWAS loci, 820 (52.6%) colocalise with an eQTL, an sQTL or both, and 312 (20.1%) with an sQTL only.
- **Secondary analyses:** sQTL-vs-eQTL coloc within MacroMap; the same GWAS pipeline on GTEx v8 sQTLs (reported for 3 loci only); and 11 psychiatric/cognitive traits as a comparison.
- **The rest of the paper** characterises colocalised "low-usage" introns: long-read validation, the PTPN2/IBD example, and TOM1/DENND1B.

## 3. The colocalisation analysis that was run

### 3a. sQTL × 22 IMD GWAS (LARGEST; the target for a rerun)
- **Software:** R package `coloc` v5.1.1, function `coloc.abf`.
  - Methods: "We perform colocalisation analysis using the R package coloc v5.1.1". The Reporting Summary also says "coloc v5.1.1".
  - Code: `coloc_Jan_2022/run_coloc.R` in github.com/andersonlab/macromapsqtl calls `res <- coloc.abf(dataset1=D1,dataset2=D2)`.
  - The pipeline runs in a conda env called "gtex"; `paths.sh` points to R 4.1.0.
- **One-variant version stated explicitly?** Only implicitly. Plain `coloc.abf` is used, and results are phrased as "share a single causal variant". Quotes:
  - "52.6% (820/1558) of tested loci were likely to share a single causal variant with either an eQTL, sQTL or both".
  - Fig. 4c legend: "share a single causal variant (PP4 ≥ 0.75)".
  - The one-variant assumption is never stated as an assumption or a limitation.
- **Priors:**
  - Paper: not stated (searched the full text for prior/p12/p1; no hits; the Supplementary Information and the Reporting Summary are also silent).
  - Code: `coloc.abf` is called with no `p1`/`p2`/`p12` arguments, so the coloc 5.1.1 defaults apply: p1 = 1e-4, p2 = 1e-4, p12 = 1e-5.
- **Regions:** the paper and the code describe them differently.
  - *Paper (Methods):* GWAS loci are built greedily. All variants with P < 5e-8 are sorted by P; a 1 Mbp window centred on each SNP defines a locus unless the SNP already falls in an earlier locus. "For each genome-wide significant locus, we first identified the set of all genes whose TSS falls within the locus. We performed pairwise colocalisation tests for all the intron usage ratios (within each of these genes) and the GWAS association signal. We perform these tests within each of the 24 conditions."
  - *Code (`macromap.Snakefile`, `make_gene_list_v2.py`, `make_locus_list.py`; wrapper sets `padding=1000000`):*
    - Each intron gets a window centred on its gene's TSS: `pad_region` with p = padding/2, i.e. TSS ± 500 kb. TSS comes from the `.tss` file made in `map_sqtl_nominal/Snakefile`. `pad_region` lives in an unpublished helper package, `sqtlhelpers.funcs`.
    - The window is kept for a GWAS only if the GWAS has any SNP with P ≤ 5e-8 inside it.
    - Coloc then uses all SNPs in that TSS-centred window shared by both data sets.
    - So the coloc window is gene-TSS-centred, not lead-SNP-centred. The greedy 1 Mb loci appear to be used only to count/aggregate "tested loci" (1,558), and that aggregation code is not in the repo.
  - *Supporting evidence:* in Suppl. Data 6–8, `nsnps` is identical for every intron and condition of a gene (2,055 for PTPN2, 2,399 for TOM1, 1,352 for DENND1B). This fits a per-gene window, though it would also fit a per-locus window.
- **Pairs tested:** every intron of every gene whose TSS window holds a genome-wide significant GWAS SNP, × 24 conditions × 22 GWAS. Unit of test: intron × condition × GWAS.
  - There is no sQTL-significance filter. The code tests every intron in the nominal-pass index, and the PTPN2 table has PP4 down to 0.047 (TOM1 0.009, DENND1B 0.0007).
  - There is no MR/SMR/TWAS pre-selection.
  - Filters: the code skips pairs with < 2 SNPs after the join. The published analysis then discards "GWAS-intron pairs that have <20 variants in common". This was added at revision: the peer-review file says the first version required ≥ 2 SNPs, and 46 colocalised gene/trait pairs were removed.
  - Duplicated positions, NA, SE = 0 and infinite values are dropped.
  - sQTL variants are MAF ≥ 0.05, INFO ≥ 0.4, HWE P ≥ 1e-6 (HipSci imputed genotypes).
- **Inputs to coloc:**
  - GWAS: type "cc", beta + varbeta (SE²); no case fraction `s`, no N, no MAF (`N=-1`, `maf=-1`).
  - sQTL: type "quant", beta + varbeta, N = condition sample size (one value per condition), MAF from the HipSci genotype file. sdY is not given, so coloc estimates it.
  - Phenotypes were rank/quantile normalised (`QTLtools cis --normal`), so sdY ≈ 1.
  - Column mapping (from the commented `create_yaml` rule; the real `macromap_gwas.yaml` is not in the repo): GWAS chr = col 5, pos = 6, beta = 2, se = 3, p = 4; sQTL chr = 11, pos = 12, beta = 16, se = 17, p = 14, N = 19, MAF = 20.
- **Threshold:**
  - PP4 ≥ 0.75 for colocalisation. PP4 ≥ 0.9 for the highlighted examples. PP4 ≥ 0.1 ("permissive") for sQTL–eQTL sharing.
  - Locus classes: "sQTL only" = sQTL PP4 ≥ 0.75 > eQTL PP4, and the reverse for "eQTL only". Suppl. Fig. 11 adds a sensitivity analysis over eQTL/sQTL exclusion cutoffs.
  - No H4/(H3+H4) rule and no LD check.
- **Build and variant matching:**
  - GRCh38. The HipSci genotypes were lifted from GRCh37 with CrossMap.
  - GWAS were formatted to GRCh38 by "a custom script" (not in the repo; liftover tool not stated). In the code, 9 GWAS use the GWAS Catalog "harmonized" files (ALG AS CAST CELD MS PBC PSR RA SC) and 13 use "myformat" (AEZ ALGAST AST CD DIV FASC IBD OSTA OSTEA PALF SLE SSC UC); see `macromap.commands.txt`.
  - "We matched variants between the sQTL and GWAS association signals by position on GRCh38 only since not all GWAS studies provided alleles." The code joins on `chr:pos`.
- **MHC:** not stated in the paper (searched for MHC/HLA). There is no exclusion in `run_coloc.R` or the Snakefile, so the MHC appears to be included.

### 3b. sQTL × 11 psychiatric/cognitive traits (comparison set)
- Same pipeline (Suppl. Fig. 10: 34.7% of loci colocalise with eQTL, sQTL or both).
- The trait list is inconsistent across sources:
  - the text says 11;
  - Suppl. Data 4 lists 12 "Neuro related" GWAS (includes AZ and UPD);
  - the Suppl. Fig. 10 labels show 11, including "Depression (affective)", which is not in Suppl. Data 4 and does not show AZ/UPD;
  - the code command log runs 14 neuro names.
- The command log also shows the same pipeline run on heart, cancer, blood and "other" GWAS (about 86 names in total). Those results are not reported in this paper.

### 3c. sQTL × eQTL within MacroMap
- "We only colocalised the intron with the highest P-value per sGene" (presumably the lowest P); significant sQTLs only (FDR ≤ 0.05).
- Result: on average 25% of sGenes share a signal with an eGene at PP4 ≥ 0.1 (Suppl. Fig. 7).
- Window, priors and code: not stated. Not in the repo; looked in `coloc_Jan_2022/` and `mashr_April_2022/`.

### 3d. GTEx v8 sQTL × GWAS
- "This exact same procedure was used for GTEx sQTLs". `paths.sh` points to `GTEx_Analysis_v8_EUR_sQTL_all_associations`.
- Reported only for the PTPN2 locus (Suppl. Data 6, sheet GTEx). Suppl. Data 7 and 8 contain only a MacroMap sheet, although their description says "MacroMap and GTEx".

### eQTL × GWAS (used for Fig. 4c locus classes)
- Not described in this paper.
- Suppl. Data 4 is titled "GWAS studies used for colocalisation analysis with both Macromap eQTL and sQTL". `paths.sh` has a `macromap_coloc_eqtl/` output directory, which suggests the eQTL coloc was rerun with this pipeline. This is not stated.
- The companion eQTL paper (P1188) used a 2 Mb window around the lead eQTL, default priors and coloc v3.2-1 (from its text via web search; not deep-read here).

## 4. Numbers
- **Total tests:** not stated anywhere (paper, Supplementary Information, Reporting Summary, peer-review file). It cannot be derived from the supplement, which holds only 3 genes.
  - Known denominators: 2,032,481 post-QC intron-condition pairs (peer-review file, round 1); a median of 82,058 introns per condition; up to 10,851 genes per condition; median 7 introns per gene; 1,558 tested GWAS loci summed over the 22 IMDs.
  - My rough estimate, not from the paper: 1,558 loci × ~4–10 quantified genes per 1 Mb × ~7.6 introns × 24 conditions ≈ 1–3 million intron × condition × GWAS tests.
  - The authoritative count would come from the FTP `coloc/` files (not reachable; see 14).
- **Colocalised:**
  - 715 unique genes and 1,344 unique introns with PP4 ≥ 0.75 in ≥ 1 condition for ≥ 1 IMD. An earlier revision had 707 genes and 4,401 colocalised intron-condition pairs.
  - Loci: 820/1,558 (52.6%) colocalise with eQTL and/or sQTL; 312 (20.1%) sQTL only; ~9% (≈140) eQTL only. "Both" is therefore ≈368 (my derivation).
  - 68% of sQTL–disease colocalisations are seen in only one condition; 25% involve response sQTLs.
- **Example loci (computed on Suppl. Data 6–8):**

| Gene / GWAS | Rows | Introns per condition | PP4 ≥ 0.75 | PP4 ≥ 0.9 (conditions) |
|---|---|---|---|---|
| PTPN2 / IBD (MacroMap) | 413 | 14–25 | 19 rows | 13 conditions |
| PTPN2 / IBD (GTEx, 49 tissues) | 595 | – | – | 14 tissues |
| TOM1 / UC | 519 | – | 35 rows | 10 conditions |
| DENND1B / IBD | 470 | – | 40 rows | 18 conditions |

  These match the counts given in the text.
- **Traits:** 22 IMD GWAS (Suppl. Data 4, all labelled "Autoimmune or Inflamatory disease"; this label covers osteoarthritis, osteoarthrosis, diverticulosis, fasciitis and Dupuytren's) and 11 or 12 neuro traits.
- **Conditions:** 24.

## 5. Did the authors already go beyond one variant?
- No. There is no conditional analysis, COJO, SuSiE/coloc.susie, eCAVIAR, fastENLOC, JLIM or masking anywhere in the paper, supplement or code (searched "conditional|COJO|SuSiE|fine-map|eCAVIAR|enloc|PWCoCo|mask" in the full text, supplement and peer-review file).
- In round 1 a reviewer asked: "have the authors considered performing colocalization analysis with more stringent methods, such as JLIM (Chun et al. Nature Genetics, 2017)?" The authors' reply addresses only the cell-type part of that comment (by adding the psychiatric comparison traits). It does not mention JLIM or multiple causal variants.
- In reply to another comment they write: "Without undertaking statistical fine-mapping and functional follow-up analysis it is not possible to state which of the variants in high-linkage disequilibrium with the lead SNP(s) is causally underpinning the shared association signal."
- Discussion, the closest the paper comes to a limitation: "similar to other QTL studies, long-range linkage disequillibrium in disease-associated loci makes the identification of effector genes challenging … an RP11-973H7.1 eQTL in relevant tissues also colocalises with the IBD-associated signal."
- The one-signal assumption is never named as a limitation.

## 6. GWAS side (22 IMDs; Suppl. Data 4)
All 18 GWAS Catalog studies report `full_summary_stats_available: true` (GWAS Catalog REST API v2, queried today). I listed their FTP directories and read the first lines of each file through 64 KB HTTP range requests. The paper downloaded them in about July 2020 (`paths.sh`: `GWAS_catalogJuly20`).

| Abbr | Trait | Accession / source | Discovery N; ancestry | File checked; columns |
|---|---|---|---|---|
| IBD | IBD (de Lange 2017) | GCST004131 | 25,042 cases / 34,915 controls; European | raw b37 `ibd_build37_59957_20161107.txt.gz`: MarkerName chr:pos_A1_A2, alleles, Effect, StdErr, P; no freq, no N. Also a harmonised `.h.tsv.gz` (GRCh38) |
| CD | Crohn's | GCST004132 | 12,194 / 28,072; EUR | same format as IBD |
| UC | Ulcerative colitis | GCST004133 | 12,366 / 33,609; EUR | same format as IBD |
| AEZ | Atopic dermatitis (EAGLE 2015) | GCST003184 | 21,399 cases total, multi-ancestry (EUR 103k of 117k; Japanese 9.4k, AA, Latino) | `EAGLE_AD_no23andme_results_29072015.txt`: rsID, chr, pos (b37), alleles, eaf, European_N, beta, se, p. No harmonised file |
| SSC | Systemic sclerosis | GCST009131 | 9,095 / 17,584; EUR | `…META_GWAS_SSc.meta.txt`: CHR BP SNP A1 A2 (A2 = "?") N P OR. **No SE column; second allele missing** |
| SLE | SLE (Langefeld 2017) | GCST007400 | 6,748 / 11,516; EUR; ImmunoChip (imputed) | `sle_immunochip*.zip` (3.8 + 2.9 GB); not opened |
| SC | Primary sclerosing cholangitis | GCST004030 | 2,871 / 12,019; EUR | harmonised: OR, SE, freq, P |
| RA | Rheumatoid arthritis (Okada 2014) | GCST002318 | EUR 58,284 + East Asian 22,515 (trans-ethnic file `RA_GWASmeta_TransEthnic_v2`) | harmonised: OR + CI, **SE = NA, beta = NA**, no freq |
| PSR | Psoriasis (Tsoi 2012) | GCST005527 | 10,588 / 22,806; EUR; **ImmunoChip** (111k SNPs) | harmonised: beta, SE, OR, P |
| PBC | Primary biliary cirrhosis (Liu 2012) | GCST005581 | 2,861 / 8,514; UK; **ImmunoChip** (238k) | harmonised: beta, SE |
| MS | Multiple sclerosis (IMSGC 2013) | GCST005531 | 14,498 / 24,091; EUR; **ImmunoChip** (161k) | harmonised: beta, SE; no freq |
| CELD | Coeliac (Trynka 2011) | GCST005523 | 11,812 + 229 Indian cases; **ImmunoChip** (140k) | harmonised: beta, SE |
| AS | Ankylosing spondylitis (Cortes 2013) | GCST005529 | EUR 22,647 + East Asian 3,117; **ImmunoChip** (129k) | harmonised: beta, SE |
| OSTA | Osteoarthritis (Tachmazidou 2019) | GCST007093 | 77,052 / 378,169; UK Biobank | `ALLOA.txt.gz`: chr:pos_A1_A2, Freq1, Effect, StdErr, P (b37) |
| CAST | Childhood-onset asthma | GCST007800 | 13,962 / 300,671; EUR (UKB) | harmonised: OR, SE, freq, n |
| ALG | Allergic disease (Ferreira 2017) | GCST005038 | 180,129 / 180,709; EUR | harmonised: beta, SE, freq |
| ALGAST | Allergic disease (Zhu 2018, UKB) | GCST007563 | 25,685 / 76,768; UK | `UKBB.allergy.assoc`: SNP CHR BP A1 A2 OR SE P; no freq |
| AST | Asthma (Han 2020, UKB + TAGC) | GCST010043 | 88,486 cases / 447,859 controls; EUR 521k + Japanese, AA, Hispanic | `HanY_…txt.gz`: SNP CHR BP EA NEA **Z** P N; **no beta, no SE** |
| PALF | Dupuytren's | UKB SAIGE phecode 728.71 | 3,503 / 378,711 | PheWeb UKB-SAIGE (pheweb.org/UKB-SAIGE/download/728.71, ~642 MB, served without login); header not inspected |
| OSTEA | Osteoarthrosis | SAIGE 740 | 28,439 / 380,522 | as PALF (~657 MB) |
| DIV | Diverticulosis | SAIGE 562 | 27,311 / 334,783 | as PALF (~645 MB) |
| FASC | Fasciitis | SAIGE 728.7 | 3,843 / 378,711 | as PALF (~643 MB) |

- The paper says only: "each file contains at least: the chromosome and position (GRCh38) of associated variants, effect sizes, standard errors".
- How SE was obtained for SSC (OR and P only), RA (OR and CI) and AST (Z only), and how the 13 "myformat" files were lifted to GRCh38, is not stated. The formatting script is not in the repo.
- Neuro GWAS (Neale UKB round 2 and GWAS Catalog) were not checked.

## 7. Molecular side
- **MacroMap sQTL (the authors' own data):**
  - Cells: iPSC-derived macrophages, 24 conditions, 174–202 donors per condition (Suppl. Data 9; 4,698 RNA-seq libraries). The HipSci lines are from the NIHR Cambridge BioResource.
  - Ancestry: "healthy donors of European descent". Computed on Suppl. Data 2, "HipSci Info" sheet, for 205 lines: ethnicity 139 "White – White British", 1 "White British", 4 "White – Other", 61 missing; predicted population 192 European, 4 "Ad Mixed American", 9 missing.
  - Assay: RNA-seq, 75 bp paired-end, HiSeq. Smart-seq2 (modified) and NEB Ultra II. STAR alignment, GRCh38, GENCODE v27.
  - Mapping: QTLtools v1.3.1, cis ±1 Mb, PCs chosen per condition, nominal pass `--nominal 1` (all variant–intron pairs), `--normal`, `--std-err`.
  - **Where (stated):** "Full sQTL summary statistics (both nominal and permutation passes), colocalisation results and intron usage ratios … are publicly available at ftp.sanger.ac.uk/pub/project/humgen/summary_statistics/macromap_sqtl/FTP/". The MacroMap portal's Downloads page links "Full sQTL summary statistics" to `…/macromap_sqtl/FTP/sqtl_summary_statistics/`.
  - Open FTP, no application required (as stated). **Not verified by me:** the Sanger server refused every automated request (see 14).
  - Search-engine snippets of the FTP README (not opened by me) say:
    - `sqtl_summary_statistics/` holds full nominal-pass statistics split by chromosome, with columns including variant ID, P, slope, SE and a best_hit flag;
    - `coloc/` holds the coloc of each condition's sQTLs with the genome-wide significant loci of the 22 IMDs.
  - Whether alleles, MAF and N are in the sQTL files: unverified. N per condition is in Suppl. Data 9. The pipeline appended N and MAF before tabix (`map_sqtl_nominal/Snakefile`, rule `add_MAF_N_to_chunks`), but whether the deposited files keep those columns is unknown.
  - The portal (macromapqtl.org.uk/sqtl/) shows significant sQTLs only (FDR ≤ 0.05).
  - Raw RNA-seq and genotypes are controlled access: EGA EGAS00001002268 / EGAD00001015380 and EGAD00010000773 (ENA PRJEB11749). We do not need them.
- **MacroMap eQTL (same samples; used in the Fig. 4c comparison):**
  - Full nominal eQTL summary statistics: Zenodo 10.5281/zenodo.7967759 (v1). Open, CC-BY 4.0. Files: `MacroMap_eQTL_nominal_summary_stats.tar` (60.1 GB) and `MacroMap_eQTL_permuted_summary_stats.tar` (23.2 MB). Verified on the landing page; not downloaded, columns not checked.
  - The newer version (v2, record 11563707) holds only expression matrices (1.7 GB).
- **GTEx v8 EUR sQTL all-associations:** used only for 3 loci; availability not checked.

## 8. INTERVAL
- None of the data sets is from INTERVAL. The MacroMap donors were recruited through the NIHR Cambridge BioResource (HipSci), not INTERVAL.
- No GWAS in Suppl. Data 4 is an INTERVAL study.
- The paper's locus plots use 1000 Genomes high-coverage non-Finnish Europeans for LD. Coloc itself uses no LD.

## 9. LD fit
- MacroMap sQTL side: British donors of European descent, so an English blood-donor panel fits very well. Caveat: n ≈ 190 per condition, and variants are restricted to MAF ≥ 5%.
- UK Biobank GWAS (OSTA, OSTEA, DIV, FASC, PALF, ALGAST, CAST, largely AST): very good.
- European/north-west European meta-analyses (IBD/CD/UC, ALG, SC, MS, PBC, PSR, SSC, SLE): good. MS and PSR include some Finnish samples.
- Weaker: AEZ (~12% non-European), AS (~12% East Asian), CELD (small Indian subset), AST (small non-European share).
- **Worst-fitting: RA (GCST002318).** It is a trans-ethnic meta-analysis with about 28% East Asian samples (22,515 of 80,799).
- The six ImmunoChip studies (PSR, PBC, MS, CELD, AS, SLE) are also sparse outside the ImmunoChip regions (111–238k SNPs). That limits both SNP overlap and conditional analysis.

## 10. Published results we could compare against
- **In the supplement:** only three per-gene tables, all with full PP.H0–PP.H4 for every tested intron × condition of one gene against one GWAS.
  - Files: `41467_2025_61669_MOESM8_ESM.xlsx` (Suppl. Data 6; sheets "MacroMap" with 413 rows and "GTEx" with 595 rows; PTPN2 × IBD), `MOESM9_ESM.xlsx` (Suppl. Data 7; "MacroMap", 519 rows; TOM1 × UC, though described as an "IBD locus"), `MOESM10_ESM.xlsx` (Suppl. Data 8; "MacroMap", 470 rows; DENND1B × IBD).
  - Columns: `nsnps, PP.H0.abf … PP.H4.abf, gwas_trait, gene` (Ensembl ID), `intron` (chr:start:end:cluster_condition), `condition_name`.
  - No region coordinates and no lead SNP.
  - Every tested intron of that gene is listed: the minimum PP4 is 0.047, 0.0095 and 0.00065; PP sums are 1; one row per intron × condition.
  - **Why the automatic scan missed them:** each sheet's `<dimension>` tag says A1 (1×1), and the workbooks reference a missing drawing part, so openpyxl fails. I read them by parsing the sheet XML directly.
  - There is no genome-wide per-pair table in the supplement. Suppl. Data 4 is the GWAS list; Suppl. Data 1–3, 5 and 9 are unrelated to coloc.
- **Genome-wide per-pair results:** stated to be on the Sanger FTP ("colocalisation results"; `coloc/` per the search snippet of the README).
  - Not opened (server refused), so the row count, columns and whether all tests or only hits are listed are unverified.
  - Indirect evidence that every pair is listed: `run_coloc.R` writes every `coloc.abf` summary (nsnps, PP.H0–H4, GWAS id, sQTL id) with no PP4 filter. The README snippet describes the results for every condition × 22 IMDs.
  - Those files may still include pairs with 2–19 SNPs, which the paper removed afterwards.
- **No Zenodo copy of the results:** Zenodo 10.5281/zenodo.15156885 is the code snapshot only (`andersonlab/macromapsqtl-v1.0.0.zip`, 221.7 kB).

## 11. Code
- Public: github.com/andersonlab/macromapsqtl. Zenodo 10.5281/zenodo.15156885 = tag v1.0.0. HEAD differs from v1.0.0 only in README.md and paths.sh.
- It contains the coloc step: `coloc_Jan_2022/` (`macromap.Snakefile`, `make_gene_list_v2.py`, `make_locus_list.py`, `merge_config_file.py`, `run_coloc.R`, `macromap.commands.txt`, wrapper with `padding=1000000`).
- Not in the repo:
  - the YAML column map;
  - the GWAS formatting/liftover script;
  - `sqtlhelpers.funcs` (`pad_region`);
  - the greedy locus definition and the summary/counting scripts (715 genes, 1,558 loci);
  - the eQTL–GWAS and sQTL–eQTL coloc;
  - the GTEx run (only example paths in `run_coloc.R`).

## 12. What a rerun would need
1. **sQTL nominal statistics:** from the Sanger FTP `sqtl_summary_statistics/`, all 24 conditions or a chosen subset.
   - Size not verified. A guess from the 60 GB tar for ~14k genes in the eQTL set: several hundred GB for ~82k introns per condition.
   - Check that the files carry alleles/MAF. If not, use INTERVAL frequencies, or sdY = 1 because the phenotypes are inverse-normal transformed. N per condition is in Suppl. Data 9.
2. **Published coloc results:** from the FTP `coloc/`. Filter to nsnps ≥ 20 to match the paper.
3. **The 22 GWAS:**
   - 18 from the GWAS Catalog FTP (6–1,200 MB each; harmonised GRCh38 files exist for 12 of them).
   - 4 UK Biobank SAIGE files from PheWeb (~650 MB each).
   - SLE is a 6.7 GB pair of ImmunoChip zips.
4. **Harmonisation problems to solve:**
   - Lift the b37 raw files to GRCh38.
   - Derive SE for SSC (OR + P) and RA (OR + CI).
   - Derive beta/SE for AST from Z, N and a reference frequency.
   - The SSC second allele is missing ("?"), so allele alignment is impossible from the file alone. COJO needs alleles; coloc.abf does not.
   - Many GWAS have no allele frequency (IBD/CD/UC, RA, the ImmunoChip sets, ALGAST).
   - The ImmunoChip sets have thin coverage.
   - Multi-allelic positions are dropped by the authors.
5. **Region and pairs:** gene TSS ± 500 kb, gated by a P ≤ 5e-8 GWAS SNP; every intron of the gene; 24 conditions. Use default priors and match on chr:pos (GRCh38).
6. **Nothing needs an application** (as stated). The only access problem was the Sanger server refusing automated clients, so a person should check the FTP listing by browser.

## 13. Verdict for our purpose
**good.** This is provisional: it rests on the FTP `coloc/` and `sqtl_summary_statistics/` directories, which the paper and the portal describe as open but which I could not open.

Strongest reasons for:
1. The authors' own molecular data are reported as fully public without application (nominal pass, all variants). Plain `coloc.abf` with default priors, and the coloc code is public and readable.
2. Pairs are not pre-selected. Every intron of every gene near a genome-wide significant locus is tested in 24 conditions, so most tests are negative (the PTPN2 table: 19/413 at PP4 ≥ 0.75). Both gains and losses can be counted.
3. The GWAS are mainly European and British (good fit to an INTERVAL LD panel); immune-mediated diseases have many multi-signal loci (e.g. IBD); the sQTL donors are British.

Strongest reasons against:
1. Per-pair results are not in the supplement (only 3 genes), and the FTP files could not be verified. The total number of tests is never stated.
2. GWAS heterogeneity:
   - 6 of 22 are ImmunoChip studies with sparse coverage;
   - RA is trans-ethnic (~28% East Asian);
   - SSC lacks SE and the second allele, and AST lacks beta/SE;
   - matching is by position only, so harmonisation for COJO will need extra work.
3. Very large and highly redundant test space: ~7 introns per gene × 24 correlated conditions, probably millions of tests. On the QTL side, n ≈ 190 per condition with MAF ≥ 5%, so conditioning will rarely find secondary sQTL signals; gains would come mostly from the GWAS side.

What could make the comparison unfair:
- The paper's region description (lead-SNP-centred loci) differs from the code (TSS ± 500 kb). Follow the code.
- The <20-SNP filter was applied after the run.
- The headline locus counts aggregate over introns, conditions and eQTL/sQTL with an unpublished script.

## 14. What you could not check
- **Sanger FTP** (`ftp.sanger.ac.uk/pub/project/humgen/summary_statistics/macromap_sqtl/FTP/`, `…/README.txt`, `…/sqtl_summary_statistics/`): curl over HTTPS failed with "SSL unexpected eof", plain HTTP returned "Empty reply", FTP port 21 refused the connection, and WebFetch got "socket hang up" (three URLs). I stopped after that.
  - Contents are known only from web-search snippets of the README: a `coloc/` and a `sqtl_summary_statistics/` directory.
  - Not verified: file sizes, columns, whether all tested pairs are listed, whether alleles/MAF are present.
- **Zenodo API:** returned 403 to curl. The landing pages (15156885, 7967759, 11563707) did open via WebFetch.
- **Headers not inspected:** SLE ImmunoChip zip; the four PheWeb UKB-SAIGE files; the neuro GWAS; GTEx v8 EUR sQTL files.
  - Deviation: a curl call I meant as a redirect check on `pheweb.org/UKB-SAIGE/download/{562,740,728.7,728.71}` instead streamed those ~640 MB files for 30 s each (≈1.6 GB in total) before timing out. The output went to /dev/null, so nothing was saved or read. These are public GWAS summary files, not genotype files.
- **Not in the repo:** the GWAS formatting/liftover script, the YAML column map, `sqtlhelpers.funcs`, the locus-aggregation and eQTL-coloc code. So the 1,558-locus definition and the eQTL side of Fig. 4c cannot be checked against code.
- **Companion eQTL paper (P1188):** not deep-read. Its coloc settings above come from a web-search summary of its text.
- No text in the paper, supplements or web pages read as instructions to me.

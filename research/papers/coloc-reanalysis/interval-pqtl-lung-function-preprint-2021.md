*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P4016. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P4016: deep read

Read on 2026-12-18. Sources:
- Full text: `data/fulltext/P4016.xml.gz` (medRxiv v1 JATS), read with `scripts/show.py`. I read every section:
  Abstract, Introduction, all Results sections, Discussion, all of "Materials and methods", Data availability,
  Funding and COI, plus the reference list and the figure and table captions.
- Supplements: there is no `data/suppl_text/P4016` folder and no `data/suppl/P4016` folder. The supplement is not
  on disk, and medRxiv refuses automated access to it (see 14). I did not try to fetch it.
- My scratch scripts are in (a scratch folder that is not kept).

## 1. Citation
- **Authors:** Ana I Hernandez Cordero (first and corresponding; co-first with Stephen Milne), Stephen Milne, Chen Xi
  Yang, Xuan Li, Henry Shi, Don D. Sin, Ma'en Obeidat (last). UBC Centre for Heart Lung Innovation, Vancouver; Milne
  also University of Sydney.
- **Title:** "Integrative Omics Reveal Novel Protein Targets For Chronic Obstructive Pulmonary Disease Biomarker
  Discovery".
- **Venue:** medRxiv preprint (category Genetic and Genomic Medicine), posted 2021-01-15. Only v1 exists. Licence CC
  BY-ND 4.0.
- **Identifiers:** DOI 10.1101/2021.01.11.21249617. No PMID or PMCID. Europe PMC preprint id PPR265420.
- **Publication status, checked 2026-12-18:** I found no journal version.
  - medRxiv API (`api.medrxiv.org/details/medrxiv/10.1101/2021.01.11.21249617`): one version, `published: "NA"`.
  - Crossref: `relation` is empty (no is-preprint-of link).
  - OpenAlex W3118585130: one location only (medRxiv, submittedVersion). It is cited once, by Ziyatdinov et al. 2025
    (EBioMedicine, doi 10.1016/j.ebiom.2025.105609), which is a different group (Cho/Hobbs).
  - Europe PMC: the record has no published-version link. A Europe PMC full-text search for "QSOX2 AND RGAP1" returns
    only this preprint.
  - PubMed searches found no journal version:
    - "Hernandez Cordero AI[Author]" with COPD, lung function, protein, proteome, Mendelian, colocalization or pQTL;
    - "Obeidat M[Author]" with proteome, pQTL or plasma protein and COPD;
    - the title words.
  - Google Scholar redirected to a Google sign-in/sync page; I did not follow it.
- **Related later paper by the same group:** Hernández Cordero AI, Li X, Milne S, ..., Sin DD, "Multi-omics
  highlights ABO plasma protein as a causal risk factor for COVID-19", *Hum Genet* 2021;140:969-979.
  - Identifiers: doi 10.1007/s00439-021-02264-5, PMID 33604698, PMC7892327. medRxiv preprint
    10.1101/2020.10.05.20207118, posted earlier (2020).
  - It uses the same pipeline: INTERVAL pQTL, R `coloc` with priors 1e-4/1e-4/1e-6, PP.H4 > 0.80, ±500 kb, then IVW MR.
  - But it does not reuse the COPD/lung-function analysis. It coloc-tests only two candidate proteins (ABO, OAS1)
    against COVID-19 GWAS. In that paper the window is centred on the "pQTL SNP bp position ± 500,000 bp", not on the
    GWAS lead.
  - I found no later paper that republishes the protein × lung-function/COPD colocalisation.

## 2. One-paragraph summary
The study is a two-stage "integrative omics" screen for plasma proteins related to lung function and COPD.

Data used:
- INTERVAL SOMAscan pQTL summary statistics (Sun et al. 2018, n = 3,301);
- the UK Biobank + SpiroMeta lung-function GWAS meta-analysis (Shrine et al. 2019, n = 400,102), traits FEV1 and
  FEV1/FVC;
- the ICGC + UK Biobank COPD GWAS (Sakornsakolpat et al. 2019, 35,735 cases and 222,076 controls).

Stage 1 runs two analyses in parallel:
- **Colocalisation (the main design):** "genome-wide" coloc of every measured protein against every GWAS region, where
  a region is ±0.5 Mb around a GWAS lead with P < 5e-7.
- **MR:** hypothesis-free IVW MR of every protein, FDR < 0.1. This found QSOX2, RGAP1 and NQO1 for FEV1 and MICB for
  COPD.

Reported colocalisation results (PP.H4 > 0.8):
- 537 proteins for FEV1, 607 for FEV1/FVC and 250 for COPD;
- 1,048 unique proteins in total (1,051 in the abstract).

Stage 2 keeps the colocalised proteins and calls IVW-MR P < 0.05 (with Egger intercept P > 0.05) "causal". This gives
37 candidate proteins (Table 2), for example PDE4D, QSOX2, RGAP1, MICB, sRAGE and IL3-RA.

Colocalisation is the first filter and the source of the headline numbers. It is described in one Methods paragraph
and one Results paragraph.

## 3. The colocalisation analysis that was run
There is one analysis design, applied to three GWAS traits: FEV1, FEV1/FVC and COPD. The largest run is FEV1/FVC, with
1,109,654 tests.

- **Software:** "We performed the analysis using the coloc package (Giambartolomei et al. 2014) implemented in R (R
  Core Team 2018)."
  - The coloc version and function are not stated. The R reference says "Accessed 5 Sep 2019".
  - The hypotheses and priors are those of `coloc.abf`. No wrapper is named.
- **Explicitly the one-variant version?** It is not named as such. The only sentence is: "In summary, a large PP is
  supportive evidence of a single shared causal variant for the two traits." Nothing about multiple signals is said
  anywhere.
- **Priors:** p1 = p2 = 1e-4 and p12 = 1e-6, stated explicitly, not "default":
  - "1) a prior probability of a SNP being associated with the lung function trait or plasma protein level to 1×10−04;
    and 2) a prior probability of a SNP being associated with the lung function trait and plasma protein level to
    1×10−06. All SNPs across the genome were assumed to have equal prior probabilities (as set before)."
  - So p12 is ten times stricter than the coloc default (1e-5). The COVID-19 sibling paper uses the same three values.
    The plausibility check in section 4 suggests the results look more like what p12 = 1e-5 would give.
- **Region definition:** windows are centred on the GWAS lead variant, not on the protein's gene.
  - Methods: "we defined loci to be tested as genomic regions ± 0.5 Mb windows surrounding the top lung
    function-associated (or COPD risk-associated) variants."
  - Results: "we included genetic loci associated with each of the clinical parameters (lung function traits and COPD)
    at a PGWAS < 5×10−07".
  - Not stated: how the "top" variants were chosen (clumping, distance pruning, LD); whether overlapping windows were
    merged; the number of SNPs per window. I looked in Methods "Bayesian colocalization (COLOC)", Results "Stage 1",
    the Figure 1 and 2 captions and the Discussion.
  - **Derived:** the window counts are 301 (FEV1), 338 (FEV1/FVC) and 86 (COPD). See section 4 for the arithmetic.
- **Which pairs were tested: every protein in every GWAS window, so cis and trans alike.**
  - The paper says it "performed a COLOC analysis across the 2,995 proteins", and elsewhere "the summary statistics for
    3,248 plasma pQTLs".
  - The test counts factor exactly as 3,283 × windows (section 4). 3,283 is the number of SOMAmer analytes in Sun et al.
    2018: there are 3,283 GWAS Catalog studies for PMID 29875488, and EGA EGAS00001002555 describes "3,283 protein
    analytes". So every SOMAmer file was paired with every window, regardless of where the protein's gene lies.
  - No protein-side filter is described: no pQTL significance and no cis restriction.
  - GWAS-side filter: a lead with P < 5e-7. SNP filter: "we did not set an a priori p value threshold for inclusion",
    i.e. all SNPs in the window were used. A minimum number of SNPs is not stated.
  - **This contradicts the Discussion.** It says: "Fourth, our integrative-omics approach only explored cis regions,
    therefore future research should also evaluate the trans or distal regions associated with the traits."
  - With windows centred on GWAS leads and all 3,283 SOMAmers tested in each, nearly all pairs are trans. The FEV1
    windows cover at most ~301 Mb of ~2,900 Mb of autosome, i.e. ≤ ~10%. So only on the order of 300 of the 988,183
    FEV1 pairs can have the protein's gene inside the window. This is my rough estimate, assuming protein genes are
    spread in proportion to genome length.
  - The figure suggests the unit of reporting is the protein: Figure 2 plots "the chromosomal position of the plasma
    protein coding genes" against PP.H4, with "Each purple or grey dot represents a plasma protein". So results are
    summarised per protein and trait, presumably the maximum over windows. How several windows per protein were
    combined is not stated.
- **Inputs given to coloc:** not stated. I looked in Methods "Integrative -omics methods" and "Datasets analysed", and
  grepped for allele, frequency, MAF, sample size, sdY, case, beta, SE.
  - The paper does not say whether beta/SE or p-values were used. It does not give N, MAF, sdY, or the case fraction
    for COPD.
  - The only nearby statement is from the MR section: "extracting the effect size (Beta) and standard error (SE)".
- **Threshold:** "We placed the significance threshold of the COLOC analysis to be PPH4>0.80." There is no extra rule:
  no H4/(H3+H4) and no LD check. A PP.H4 > 0.90 count (447 proteins) is also given.
- **Genome build:** not stated. All three inputs are GRCh37 at source:
  - Shrine files: column `Position_b37`.
  - Sun files in the GWAS Catalog: `genome_assembly: GRCh37`.
  - Sakornsakolpat: the paper quotes hg19 coordinates (MHC chr6:28477797–33448354 "in hg19", per PMC6546635).
- **Variant matching:** not stated.
- **MHC handling:** not stated (grepped for MHC, HLA). MICB, an MHC gene, appears as an MR hit, so the MHC was at least
  not excluded from MR.

## 4. Numbers
- **Tests:** "we applied COLOC to 988,183 loci for FEV1, 1,109,654 for FEV1/FVC and 282,338 for COPD risk."
  - Total: 2,380,175 coloc runs. The paper calls them "loci", but they are protein × window pairs.
  - **Derived:** each count is an exact multiple of 3,283 (= 7² × 67):
    - 988,183 = 3,283 × 301;
    - 1,109,654 = 3,283 × 338;
    - 282,338 = 3,283 × 86.
  - None of the figures in the text (2,995 proteins, 3,248 pQTLs) divides them. The chance that all three counts are
    multiples of 3,283 by accident is negligible.
  - So the design is 3,283 SOMAmers × 301 FEV1 windows, × 338 FEV1/FVC windows and × 86 COPD windows: 725 windows in
    all. Script: (a scratch folder that is not kept) (inline factorisation).
  - The COPD count fits the source paper: Sakornsakolpat et al. report 82 loci at P < 5e-8 (PubMed abstract), and the
    paper finds 86 windows at P < 5e-7.
- **Colocalised (PP.H4 > 0.8), counted as proteins, not pairs:**

  | Trait | Proteins | Top PP.H4 = 0.99 |
  |---|---|---|
  | FEV1 | 537 | QSOX2, FAM3D, F177A |
  | FEV1/FVC | 607 | sRAGE, MMP-10, collagen α3(VI) |
  | COPD | 250 | sRAGE, HCC-1, ARI3A |

  - Overlaps: FEV1 ∩ FEV1/FVC = 200; COPD ∩ FEV1 = 94; COPD ∩ FEV1/FVC = 126; all three = 74.
  - Union: 537 + 607 + 250 − 200 − 94 − 126 + 74 = **1,048**, exactly the Results figure ("1,048 unique proteins were
    colocalized with at least one of the COPD phenotypes"). 447 proteins have PP.H4 > 0.90.
  - Inconsistencies: the abstract says 1,051 unique proteins. The Discussion says "1,048 and 250 unique proteins
    colocalized with lung function and COPD risk", but the union of the two lung-function traits alone is
    537 + 607 − 200 = 944.
  - The number of colocalising protein-window *pairs* is not stated.
- **Stage 2:** 37 unique proteins have MR P < 0.05 among the colocalised ones (20 FEV1, 12 FEV1/FVC, 9 COPD; Table 2).
  - Hypothesis-free MR (FDR < 0.1) gave 4 proteins. The text says "three proteins (QSOX2, RGAP1 and MICB) were
    identified by both methods".
- **Is "1,048 proteins colocalise" plausible under plain coloc?**
  - **As cis colocalisations: no.** 1,048 of 3,283 SOMAmers is 32%, and of the "2,995 proteins" it is 35%.
    - Only ~10–12% of protein genes can lie inside the 301 FEV1 or 338 FEV1/FVC windows, and ~3% inside the 86 COPD
      windows. That is ≤ ~340, ≤ ~380 and ≤ ~100 SOMAmers.
    - The reported 537, 607 and 250 therefore need many trans pairs. For COPD that holds even if every cis protein had
      colocalised (rough bound; assumes protein genes are spread in proportion to genome length).
  - **Under the stated p12 = 1e-6, the counts are well above chance but far below "everything".** My calculation,
    script (a scratch folder that is not kept):
    - Setting: coloc.abf, W = 0.15², n = 3,301, a strong GWAS signal at one SNP, ~3,000 SNPs per window.
    - PP.H4 > 0.8 then needs a protein |Z| ≳ 4.1 (p ≲ 5e-5) at the GWAS lead.
    - A protein with no true effect reaches that by chance in roughly 5e-5 to 1.5e-4 of windows. The range covers one
      to three LD-equivalent lead SNPs.
    - Expected chance-only colocalising SOMAmers: FEV1 ~45–140, FEV1/FVC ~50–160, COPD ~13–40.
    - Reported: 537, 607 and 250, i.e. about 4–12× chance for the lung-function traits and 6–19× for COPD. This leaves room for real trans-pQTL sharing, but a large share
      could still be noise.
  - **Under the default p12 = 1e-5, chance alone gives roughly the reported numbers.** The protein |Z| threshold drops
    to ~3.4, and the expected chance-only counts are FEV1 ~550–1,600, FEV1/FVC ~610–1,700, COPD ~170–570.
  - The reported counts are also nearly proportional to the number of windows: 537/301 = 1.78 and 607/338 = 1.80
    proteins per window, against 250/86 = 2.9 for COPD. That fits a largely window-driven (background) process.
  - Conclusion: 1,048 is not a believable count of protein–trait colocalisations from cis-pQTLs. It reflects a loose
    design:
    - all 3,283 SOMAmers × all 725 GWAS windows (≈ 99.9% trans);
    - no protein-side significance filter;
    - presumably the per-protein maximum over up to 338 windows;
    - no multiplicity control.
  - It may also involve an effective p12 larger than stated, or an input problem. Neither can be checked: the coloc
    inputs are not reported and no code is public. This is an order-of-magnitude argument, not a reproduction.

## 5. Did the authors already go beyond one variant?
No.
- There is no conditional analysis, COJO, SuSiE, coloc.susie, PWCoCo, eCAVIAR, fastENLOC or masking. I grepped the
  full text and read all of Methods.
- No sentence names the one-variant assumption as a limitation. The Limitations paragraph lists five items: white
  European cohorts only; plasma only; ~15% of the proteome measured; "only explored cis regions" (which is wrong, see
  3); and the need for validation.
- The only relevant wording is the description quoted in 3: "a large PP is supportive evidence of a single shared
  causal variant".
- MR instruments were pQTLs at P < 5e-6, distance-pruned to one per ±1 Mb. The text also says IVW "accounts for linkage
  disequilibrium (LD) between genetic variants", but no LD reference panel is named.

## 6. GWAS side
| Trait | Source | N | Ancestry | Full summary statistics | Columns (verified) |
|---|---|---|---|---|---|
| FEV1 | Shrine et al. 2019, *Nat Genet* 51:481 (PMID 30804560): UK Biobank (321,047) + SpiroMeta (79,055, 22 studies), IVW fixed-effect meta-analysis | 400,102 | "white European" | **Public.** GWAS Catalog GCST007432. FTP folder `.../GCST007001-GCST008000/GCST007432/`: `Shrine_30804560_FEV1_meta-analysis.txt.gz` (402 MB). UKB-only and SpiroMeta-only files sit alongside (386 MB, 451 MB), plus a `harmonised/` folder | Header read with a 20 kB range request: `#SNP Chromosome Position_b37 Coded Non_coded TotalN Coded_freq beta SE P Direction`. So rsID, b37 position, effect ("Coded") allele, other allele, **per-variant N** (TotalN, e.g. 341,175 / 361,946 in the first rows), effect-allele frequency, beta, SE and P are all present |
| FEV1/FVC | Same study | 400,102 | same | **Public.** GCST007431, `Shrine_30804560_FEV1_to_FVC_RATIO_meta-analysis.txt.gz` (378 MB) | Same header, verified |
| COPD | Sakornsakolpat et al. 2019, *Nat Genet* 51:494 (PMID 30804561): UK Biobank + International COPD Genetics Consortium, 25 studies. The preprint calls it "the ICGC dataset" but uses the combined N | 35,735 cases / 222,076 controls | Mostly European. The GWAS Catalog record lists discovery ancestries "African American or Afro-Caribbean, East Asian, European, Hispanic or Latin American" and countries including the Republic of Korea. Sakornsakolpat: "predominantly in individuals of European ancestry" | **Not public in open form.** GWAS Catalog GCST007692 has `full_summary_stats_available: false` (snp_count 6,224,355, matching the preprint's "6,224,355"), and its FTP folder returns 404. The Sakornsakolpat data availability statement (PMC6546635) says summary statistics are "available at the database of Genotypes and Phenotypes (dbGaP) under accession phs000179.v5.p2" and "via the UK Biobank". The dbGaP page for phs000179.v5.p2 (COPDGene) is controlled access, "Request access via Authorized Access", and that version is superseded by v7.p2 | Not checked: no open file to look at |

- The README (Shrine_30804560_README.md, 2.9 kB) says phenotypes are rank inverse-normal transformed, so beta and SE are
  in SD units. UKB was analysed with BOLT-LMM, with SEs corrected by the LDSC intercept. The meta-analysis was done with
  METAL IVW, without genomic control.
- The GWAS Catalog `snp_count` for the Shrine studies is 19,819,130, the same figure the preprint quotes. Its "initial
  sample size" field (321,047) refers to UKB only.
- The preprint's Data Availability statement says "All data used for these analyses are publicly available" and points
  to `https://www.ebi.ac.uk/gwas/publications/30804561` for COPD. That is not true for the full COPD summary statistics.
  The last author, M. Obeidat, is a co-author of Sakornsakolpat et al. 2019 (PubMed author list), which probably
  explains the authors' access.

## 7. Molecular side
**Plasma pQTL, INTERVAL (Sun et al. 2018, *Nature* 558:73, PMID 29875488).**
- SomaLogic SOMAscan aptamer assay, 3,283 SOMAmer analytes passing QC; the preprint says "2,995 proteins" and elsewhere
  "3,248 plasma pQTLs".
- Plasma; n = 3,301 healthy English blood donors of European ancestry.
- Imputed to 1000G phase 3 + UK10K; 10,572,788 variants after QC (the preprint and the GWAS Catalog metadata agree).
- Protein levels were rank-inverse normalised residuals, so sdY ≈ 1.

Full per-variant summary statistics for **all** tested variants:
- **GWAS Catalog: public.** There are 3,283 studies under PMID 29875488, e.g. GCST90243401
  (SCARF2.9925.56.3). The API query `rest/api/v2/studies?pubmed_id=29875488` gives totalElements = 3,283, all with
  `full_summary_stats_available: true` and snp_count 10,572,788.
  - The file `GCST90243401_GRCh37.tsv.gz` is 120 MB, so all files together come to roughly 3,283 × 120 MB ≈ 0.4 TB.
  - Header read with a 20 kB range request:
    `variant_id chromosome base_pair_location effect_allele other_allele beta standard_error log(P) p_value`.
    `variant_id` is NA (no rsID), alleles are lower case, and the build is GRCh37 per the meta.yaml.
    - There is **no allele frequency and no per-variant N**; N = 3,301 is in the metadata only.
  - The harmonised file `GCST90243401.h.tsv.gz` adds `rsid`, but `effect_allele_frequency` is NA.
    `hm_coordinate_conversion = lo` (liftover), i.e. its coordinates are not the original GRCh37 ones.
  - So coloc/COJO on this side needs allele frequencies from elsewhere. The INTERVAL reference itself would serve.
- **EGA EGAS00001002555, "Plasma pQTLs in INTERVAL cohort":** dataset EGAD00001004080 holds the genome-wide pQTL summary
  associations, a variant mapping table, normalised protein levels and the SOMAmer-to-protein table. Access is via EGA
  (controlled; DAC not shown on the study page).
  - I did not look at EGAD00010001544, the imputed genotype dataset.
- **The preprint's link `http://www.phpc.cam.ac.uk/ceu/proteins/` is dead.** It now redirects (301) to
  `https://www.medschl.cam.ac.uk/institutions/phpc`, the generic Department of Public Health and Primary Care home page,
  which has no pQTL content.
- OpenGWAS also hosts these data (prot-a-* ids). Those files are in VCF format, so I did not request them.

## 8. INTERVAL
Yes: the whole molecular side is INTERVAL (the Sun et al. 2018 SOMAscan pQTL study, 3,301 donors).
- No INTERVAL data is used as GWAS or as an LD reference. No LD reference is used for coloc at all; the MR LD
  reference is not stated.
- The 3,301 pQTL samples are a subset of the INTERVAL cohort that provides our ~50,000-person LD reference. The
  reference therefore includes the pQTL samples, so the LD is essentially in-sample for the protein side.

## 9. LD fit
- **pQTL side (INTERVAL):** excellent. Same cohort as the reference.
- **FEV1 and FEV1/FVC (Shrine meta-analysis):** very good to good.
  - 80% of the N is UK Biobank (321,047 of 400,102).
  - SpiroMeta adds 79,055 people from 22 European-ancestry studies (13 imputed to 1000G phase 1, 9 to HRC; imputation
    r² ≥ 0.3). Their composition by country is not listed in the preprint.
  - The per-variant N varies a lot (341k–400k in the first rows). COJO will need the TotalN column.
- **COPD (ICGC + UKB):** the worst-fitting data set. It is mostly European and UKB-heavy, but the meta-analysis includes
  non-European cohorts (African American, East Asian including Korea, Hispanic, per the GWAS Catalog record) and many
  countries. It is also not openly available (6).

## 10. Published results we could compare against
- **Supplement:** one file, labelled "Supplemental Tables". The JATS names it `supplements/249617_file03.xlsx` (DC1). On
  medRxiv it is under the "Supplementary material" tab,
  `https://www.medrxiv.org/content/10.1101/2021.01.11.21249617v1.supplementary-material`. medRxiv normally serves such
  files as `media-1.xlsx`; that name is not verified.
  - **It is not on disk.** I have not seen its sheets, row counts or columns.
- What the text says it holds:
  - "Supplemental Table 1": the per-trait colocalised proteins and their overlaps ("We found that 200 unique proteins
    overlapped with both traits (Supplemental Table 1)"; "(94/250) ... (126/250) (Supplemental Table 1)").
  - "Supplemental Table 2": "The full MR results for these proteins".
- **Does it list every tested pair? Almost certainly not.** This is an inference:
  - 2,380,175 tested pairs cannot fit in one workbook sheet per trait. The FEV1/FVC set alone (1,109,654) exceeds
    Excel's 1,048,576-row limit.
  - The text describes Table S1 as the list of colocalised proteins.
  - Expect PP.H4 only for the 1,048 colocalising proteins (PP.H4 > 0.8), probably one value per protein and trait. It is
    unknown whether the window or lead SNP, PP.H0–H3 or the SNP count are given.
  - Losses can therefore be counted only for listed proteins, and only per protein unless the window is given. Gains can
    be counted only against our own reconstruction of the 2.38 M-pair universe.
- **Main-text Table 2** gives PP.H4 for COPD, FEV1 and FEV1/FVC for the 37 Stage-2 candidates. Table 1 gives MR results
  only. In our JATS both tables are images (captions only), so the PDF
  (`https://www.medrxiv.org/content/medrxiv/early/2021/01/15/2021.01.11.21249617.full.pdf`) is needed to read them.
- **Figure 2** (Manhattan-style PP.H4 per protein, by the position of the protein's gene) is image only.

## 11. Code
Not stated. There is no code or availability statement for code. I grepped for github, gitlab, zenodo, figshare,
code and script.

A web search for a repository by the authors found nothing. The COVID-19 sibling paper (Hum Genet 2021) also has no
code statement.

## 12. What a rerun would need, step by step
1. **Lung-function GWAS (public, verified to open):** download `Shrine_30804560_FEV1_meta-analysis.txt.gz` (402 MB,
   GCST007432) and `Shrine_30804560_FEV1_to_FVC_RATIO_meta-analysis.txt.gz` (378 MB, GCST007431). They are b37 and
   carry rsID, alleles, frequency, beta, SE, P and per-SNP N.
2. **COPD GWAS:** a dbGaP authorised-access application is needed (phs000179, COPDGene; the stated version v5.p2 is
   superseded by v7.p2). It is not in the GWAS Catalog.
   - Realistically, drop COPD, which is 282,338 of the 2.38 M tests, or ask the consortium.
3. **INTERVAL pQTL:**
   - Either use in-house originals, if INTERVAL holds them, or download the 3,283 GWAS Catalog files (~0.4 TB, GRCh37).
   - Match by chr:pos plus alleles. The raw files have no rsID; the alleles are lower case.
   - Take allele frequencies from the INTERVAL reference, because the public files have none. Set N = 3,301 and
     sdY = 1 (rank-inverse-normal).
   - Map SOMAmers to proteins (UniProt and gene) to roll up to "proteins".
4. **Rebuild the windows:**
   - The lead-variant selection rule is not stated. Try distance or LD clumping of P < 5e-7 variants, with ±0.5 Mb
     windows.
   - Target 301 FEV1 and 338 FEV1/FVC windows (and 86 for COPD). Matching these counts exactly is a built-in check of
     the reconstruction.
5. **Run plain `coloc.abf`** with p1 = p2 = 1e-4 and p12 = 1e-6 on 3,283 × 639 pairs (2,097,837 for the two lung
   traits).
   - Inputs not stated: try beta/SE with N and MAF.
   - Summarise per protein and trait as max PP.H4 > 0.8, and compare with 537 and 607.
   - Also run p12 = 1e-5 (see 4); the published counts may only be reachable that way.
6. **Run PWCoCo** on the same pairs.
   - It is sensible to restrict to pairs where the protein has at least a nominal signal. Otherwise nearly all 2.1 M
     pairs are null-protein trans pairs, and the comparison is dominated by noise.
7. **Compare** with Supplemental Table 1. It must be downloaded manually from medRxiv (see 14).

Harmonisation issues:
- The MHC policy is not stated.
- The Shrine files have 19.8 M variants against 10.6 M in INTERVAL, so restrict to the intersection.
- Strand-ambiguous SNPs need frequency-based handling, but the pQTL files have no frequencies.

## 13. Verdict for our purpose
**usable with caveats**, at the weak end. It drops to `not usable` if Supplemental Table 1 turns out to give only
protein names and PP.H4 without the window or lead SNP.

For:
1. **Both sides are public and verified to open for the two lung-function traits.**
   - The Shrine UKB+SpiroMeta meta-analysis files are complete: b37, alleles, frequency, beta, SE, P and per-SNP N.
   - The INTERVAL pQTL files: all 3,283 are in the GWAS Catalog, GRCh37.
2. **The LD fit is as good as it gets.** The pQTL side is INTERVAL itself, and the GWAS side is 80% UK Biobank. The
   lung-function loci at N = 400k are rich in multiple signals, so conditioning has a lot to work on.
3. **The test universe can be reconstructed exactly.** The published counts are exact products of 3,283 SOMAmers and
   301/338/86 windows, which gives a hard check that we rebuilt the same pairs. The stated priors are explicit
   (1e-4, 1e-4, 1e-6).

Against:
1. **The published baseline is a loose, unreviewed design with doubtful results.**
   - All proteins were tested against all GWAS windows: ≈ 2.4 M pairs, ≈ 99.9% trans, with no protein-side filter.
   - The Discussion claims "only explored cis regions".
   - The reported counts (1,048 proteins, ~35%) are about 4–19× my chance-only expectation under p12 = 1e-6, and are
     reproduced by chance alone under p12 = 1e-5.
   - Counts are inconsistent across the text: 1,048 vs 1,051; 2,995 vs 3,248 vs 3,283.
   - Gains and losses against such a baseline would mostly measure trans noise, and a reviewer could call the comparison
     unfair or uninteresting.
2. **Published results are not on disk and are almost certainly hits only.**
   - The supplement is a single xlsx that cannot hold the 2.38 M pairs. It likely lists only colocalised proteins,
     probably without windows or PP.H0–H3.
   - Losses can then be counted only at protein level, and gains cannot be checked against a published full list.
   - Key settings needed to reproduce 537/607 are not stated: lead-variant selection, coloc inputs, per-protein
     aggregation, MHC.
3. **COPD (one of the three traits) is controlled access** (dbGaP) and is the worst LD fit (mixed ancestry). The paper
   is a never-published 2021 preprint with no code.

## 14. What I could not check
- **Supplementary file not on disk, not fetched.** medRxiv refuses automated access, and I did not try to work around
  it. To download by hand:
  1. `https://www.medrxiv.org/content/10.1101/2021.01.11.21249617v1.supplementary-material`: the single file
     "Supplemental Tables", an xlsx; in the JATS `249617_file03.xlsx`, probably served as `media-1.xlsx`. It contains
     Supplemental Tables 1 and 2.
  2. `https://www.medrxiv.org/content/10.1101/2021.01.11.21249617v1.full.pdf`, for Tables 1 and 2 and Figures 1–3,
     which are images in our JATS.
  - Until then, the columns, row counts, minimum PP.H4 and whether windows or lead SNPs are given remain unknown.
- **COPD summary statistics:** dbGaP is controlled access. I did not see the dbGaP analysis listing, and the page
  content showed no analyses, so I could not confirm that the ICGC+UKB meta-analysis file is actually deposited there.
- **Shrine meta-analysis files:** I did not download them in full, so the row count (19,819,130) and maximum TotalN are
  unverified.
- **INTERVAL pQTL files:** I read only one of the 3,283 headers (GCST90243401). The EGA dataset EGAD00001004080
  (controlled access) was not opened.
- **The window counts 301/338/86** are derived by factorisation, not stated. How the lead variants were chosen remains
  unknown.
- **The plausibility numbers in 4** are my own idealised coloc.abf calculation, not a rerun.
- **Google Scholar** redirected to a Google sync/consent page and was not followed. The Europe PMC full-text XML
  endpoint for PMC7892327 returned 503; I read the PMC HTML page instead.
- **Instruction-like web text:** the OpenAlex API page contained a notice asking agents to request an API key by
  submitting the user's email. I ignored it.

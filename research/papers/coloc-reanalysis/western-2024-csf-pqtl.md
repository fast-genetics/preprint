*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P1798. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P1798: deep read (CSF pQTL atlas x Alzheimer's disease; Western et al., Nat Genet 2024)

Sources read: full text (PMC author manuscript XML, all sections, all figure/table captions, Code Availability
footnote, reference list), Supplementary Information PDF (MOESM1: Supplementary Methods, Supplementary Results and
Supplementary Figure legends read in full; pages 64-89 are only the ADNI acknowledgement list), Peer Review File
(MOESM3: searched and read every passage about colocalisation, conditional analysis and data/code availability),
Supplementary Tables (MOESM4: Table Legend, S2, S13-S27, S43-S45 opened and computed on the original xlsx),
Supplementary Data 1 (MOESM5: GWAS Catalog study table). MOESM2 could not be read (see 14). My scratch scripts are
in (a scratch folder that is not kept)

## 1. Citation
Western D (first), Timsina J, Wang L, ... Sung YJ, Cruchaga C (last, corresponding). "Proteogenomic analysis of human
cerebrospinal fluid identifies neurologically relevant regulation and implicates causal proteins for Alzheimer's
disease." Nature Genetics 2024;56(12):2672-2684 (epub 11 Nov 2024). DOI 10.1038/s41588-024-01972-8. PMCID
PMC11831731 (NIHMS2053206). PMID 39528825. Preprint: Research Square rs-2814616 (an earlier version with 3,107 samples).

## 2. One-paragraph summary
The authors measured 7,008 SomaScan aptamers (6,361 proteins) in cerebrospinal fluid (CSF) of 3,506 unrelated
European-ancestry people from eight cohorts (US cohorts plus two Spanish ones; 1,243 controls, 1,021 late-onset AD,
the rest other neurodegenerative disease). A joint PLINK2 genome-wide pQTL scan gave 2,477 index pQTLs for 2,042
aptamers (1,272 cis, 1,205 trans; cis P<5e-8, trans P<3.45e-11; index variants from 1 Mb distance clumping) and
3,885 conditionally independent signals (PLINK2 stepwise conditioning). Colocalisation appears in two places:
(i) tissue/molecule specificity: coloc.abf of the CSF pQTLs against plasma pQTLs (deCODE/Ferkingstad; Yang et al.
plasma and brain) and against cis-eQTLs (GTEx, eQTLGen, MetaBrain, microglia); (ii) AD integration: coloc.abf and
coloc-SuSiE of each of the 2,477 index pQTL windows against the Bellenguez 2022 AD GWAS, used with PWAS (FUSION)
and cis-MR to prioritise 38 proteins (supported by at least 2 of the 3 methods), with a protein risk score at the end.
The AD analysis is the one that fits our purpose (a GWAS trait against a molecular QTL, every tested pair listed).

## 3. The colocalisation analysis that was run

### 3A. AD GWAS x CSF pQTL, single-variant coloc (coloc.abf). MAIN ANALYSIS FOR OUR PURPOSE; the largest GWAS-trait analysis
- **Software:** R `coloc` package, `coloc.abf`. Code Availability: "the coloc R package (v5.2.2) to perform colocalization".
- **One-variant version, explicitly:** subsection title "Colocalization under a single causal variant assumption";
  the next subsection opens "To relax the single causal variant assumption inherent in coloc48, we also performed
  colocalization using coloc-SuSiE".
- **Priors:** "We used the default prior probabilities of P1=1x10−4, P2=1x10−4, and P12=1x10−5." (numbers given)
- **Region:** "We included all variants within 1MB of the pQTL index variant that were present in both the pQTL and
  AD risk analyses." That is ±1 Mb around the index pQTL variant (the lead variant of each 1 Mb distance-clumped
  association per aptamer), for cis and trans alike. The data confirm ±1 Mb: in S44 the credible-set tagging SNPs lie
  at most 999,670 bp from the window's index SNP. Further filter: variants missing from the in-sample LD matrix
  (PLINK1.9, 3,506 CSF samples) were removed "to ensure the same data was used for single- and multi-variant
  colocalization". nsnps per window (S43): min 1,225, median 5,229, max 15,131.
- **Which pairs:** "we assessed colocalization between each of our 2,477 significant pQTL associations (cis and
  trans) and the AD GWAS". The pairs are chosen on the pQTL side only (study-wide significant index pQTL).
  There is no AD p-value filter, no MR/TWAS preselection and no minimum-variant filter (none stated; the smallest
  window has 1,225 SNPs). Conditional secondary pQTL signals were not tested separately with coloc.abf.
- **Inputs:** beta and variance (SE squared) for both traits ("we squared the standard error ... to obtain the
  variance"); AD `type="cc"`; pQTL `sdY=1` (z-scored protein levels); effect alleles harmonised. N, MAF and case
  fraction s: not stated (Methods, Supplementary Methods and Code Availability searched; s is not needed with beta/varbeta).
- **Threshold:** PP.H4 > 0.8. No H4/(H3+H4) rule. Downstream rule: for prioritisation, results in "pleiotropic
  regions" (an LD-defined pQTL region regulating 5 or more aptamers, S27) were removed. Final list: proteins with
  at least 2 of PWAS, COLOC (coloc.abf or coloc-SuSiE) and MR.
- **Build / matching / MHC:** GRCh38 (TOPMed r2 imputation and WGS aligned to GRCh38; the AD file's build is not
  stated, but the GWAS Catalog provides a GRCh38 file, see 6). Matching: "present in both ... harmonized the effect
  allele". The matching key (chr:pos:ref:alt vs rsID) is not stated. Ambiguous A/T and G/C SNPs had already been
  removed from the pQTL data. MHC: no special handling in coloc stated (S43 has 166 windows with the index variant in
  chr6:25-34 Mb). The HLA block (chr6:25,693,046-33,304,176) was only treated as one pleiotropic region for the
  prioritisation filter. APOE: coloc was run there (345 windows). Supplementary Notes: "Because part of the APOE
  genomic region was removed from the AD risk GWAS, MR using these variants was not possible and single-variant
  colocalization just reached our threshold for inclusion (PP.H4 = 0.916)". MR additionally dropped ±500 kb around rs429358.

### 3B. AD GWAS x CSF pQTL, coloc-SuSiE (the authors' own multi-signal analysis)
- `runsusie` and then `coloc.susie` (coloc v5.2.2), with the in-sample LD of the 3,506 CSF samples for both traits.
  That LD is out-of-sample for the AD GWAS. "The same variants as above were used for colocalization, which is then
  run on each pairing of credible sets." Threshold PP.H4 > 0.8.
- Priors for coloc.susie: not stated. Checked in the coloc source (tag v5.2.3; v5.2.2 is not tagged and its NEWS
  entry only mentions input checks): `coloc.bf_bf`, used by `coloc.susie`, defaults to p1=p2=1e-4 and
  **p12=5e-6**, unlike `coloc.abf`'s 1e-5. SuSiE settings (L, coverage, N passed to susie_rss): not stated. The
  maximum of 9 AD and 10 pQTL credible sets per window fits susieR's default L=10, but that is my inference.

### 3C-3E. Secondary QTL-vs-QTL colocalisations (molecular x molecular; listed for completeness)
All use `coloc.abf` with "all variants within 1MB of each index CSF pQTL variant that were present in each study"
and call a colocalisation at PP.H4 >= 0.80. Priors and inputs: not stated (Methods "Tissue-specificity" and
"Molecule-specificity" read).
- 3C: CSF pQTL x Ferkingstad 2021 plasma pQTL (SomaScan 5k): 1,821 windows (cis and trans), S13.
- 3D: CSF pQTL x Yang 2021 plasma pQTL (n=529) and brain pQTL (n=380) (SomaScan 1.3k; lifted to GRCh38): 428 and
  520 windows, S15/S16.
- 3E: CSF **cis**-pQTL only ("most of these datasets were limited to cis-acting variants") x 9 eQTL sets, matched by
  gene symbol via biomaRt (eQTLGen lifted from GRCh37): GTEx whole blood 654, GTEx cortex 475, eQTLGen 868,
  MetaBrain cortex/cerebellum/hippocampus/basal ganglia/spinal cord 1,241 each, microglia 736 (S17-S25). Together
  8,938 tests, the largest block by test count but QTL x QTL. The GTEx windows are tiny (median nsnps 72 and 32,
  minimum 1). I infer that the GTEx significant-pairs files rather than all-pairs files were used; this is not stated.

## 4. Numbers (computed on 41588_2024_1972_MOESM4_ESM.xlsx)
- **3A coloc.abf (S43):** 2,477 tests = exactly the 2,477 (SomaID, index variant) pairs of S2 (all match, no
  duplicates). These cover 2,042 aptamers, 1,856 gene symbols (1,883 UniProt proteins per text) and 1,675 distinct
  index SNPs (about 594 loci if index SNPs within 1 Mb are merged). S43 says 1,271 cis and 1,206 trans (text: 1,272/1,205).
  - **PP.H4 > 0.8: 97 pairs**, 92 aptamers, 87 gene symbols (text: "97 associations ... 87 unique proteins"). Of
    these, 21 are cis and 76 trans, and **54 lie in APOE-region windows** (index in chr19:44.4-45.4 Mb; 53 trans,
    1 cis). Outside APOE: 43 pairs (20 cis, 23 trans), 34 symbols, 25 loci. Also 55 pairs with PP.H4 0.5-0.8 and
    445 with PP.H3 > 0.8.
- **3B coloc-SuSiE (S44):** 5,844 credible-set pairs in 414 windows; 401 pairs with PP.H4 > 0.8 (text: 401), 103
  aptamers, 98 gene symbols (text: 98); 49 symbols are shared with coloc.abf and the union is 136 (text: 49 and 136).
  368 of the 401 hits are in APOE windows; outside APOE there are 33 hit pairs covering 23 symbols.
- **After removing pleiotropic regions:** text: "32 proteins had QTL that colocalized with AD risk (PP.H4>0.8 ...
  Supp. Tables S43&44)". My reconstruction from S27 (regions with 5 or more aptamers) gives 29 (coloc.abf) + 18
  (SuSiE) symbols, union 31, which is close. 32 also equals the number of COLOC-supported proteins among the 38 in S45.
- **Downstream:** 38 proteins prioritised (8 by all three methods, 22 by PWAS+COLOC, 6 by PWAS+MR, 2 by COLOC+MR).
- **3C-3E (PP.H4 >= 0.8):** Ferkingstad 589/1,821; Yang plasma 72/428; Yang brain 35/520; GTEx blood 217/654; GTEx
  cortex 233/475; eQTLGen 175/868; MetaBrain cortex 288, cerebellum 204, hippocampus 65, basal ganglia 80, spinal cord
  38 (each /1,241); microglia 62/736. All match the text.

## 5. Did the authors already go beyond one variant?
- Yes. coloc-SuSiE was run on all windows. Results come back for 414 of the 2,477 windows (see 10): 401 colocalising
  credible-set pairs and 98 proteins, against 97 pairs and 87 proteins for coloc.abf. Only 49 proteins agree, and
  36 of the 97 coloc.abf hits are in windows for which coloc-SuSiE returned no row.
- Quotes on the one-variant limitation: "To relax the single causal variant assumption inherent in coloc48, we also
  performed colocalization using coloc-SuSiE, which accounts for LD and was able to compare multiple independently
  significant variants at each locus49." Supplementary Notes: "Through the COLOC-SuSiE approach that allows multiple
  causal variants to affect each trait, we identified 401 shared pQTL-AD associations ... Of these, 75 had a shared
  association in the APOE region, which may be clouded by an extremely significant association for AD causing
  issues when determining credible sets of variants."
- Worked example (PRSS8): "This locus only colocalized with AD risk through a fine-mapped variant credible set that
  did not reach genome-wide significance in the joint model ... when conditioning on the index variant from the joint
  model, the tagging variant of the colocalized credible set then becomes significant, suggesting multiple unique
  signals for this protein that may be masked by the top association". In the tables: coloc.abf 0.081, SuSiE 0.97.
- pQTL-side conditional analysis (PLINK2 stepwise) gave 3,885 independent signals (S8), but these were not passed
  to coloc. No COJO, PWCoCo, eCAVIAR or masking was used.
- The authors never say why they accepted the one-variant assumption. They ran both methods and pooled the hits.
  In the peer review a reviewer asked about the rationale for coloc.abf; the answer only describes the method.

## 6. GWAS side
- **AD risk:** Bellenguez et al. 2022 Nat Genet 54:412 (ref. 23). Supplementary Methods (PWAS section): "Stage 1
  summary statistics consisting of 39,106 clinically diagnosed AD cases, 46,828 proxy AD cases, and 401,577 controls".
  The coloc section only says "AD risk23"; it gives no accession and no file name.
- **Where (checked by me):** GWAS Catalog **GCST90027158**. The API v2 record gives the same initial sample (39,106
  cases + 46,828 proxy cases + 401,577 controls, European, n=487,511), cohorts EADB, GR@ACE, EADI, GERAD, PERADES,
  DemGene, Bonn, RS, CCHS, UKB and Other, 21,101,114 SNPs, licence CC0. FTP folder (open):
  `GCST90027158_buildGRCh38.tsv.gz` (720 MB) and harmonised files (549 MB and 1.1 GB; no .tbi). Header read from the
  first bytes: variant_id, p_value, chromosome, base_pair_location, effect_allele, other_allele,
  effect_allele_frequency, odds_ratio, ci_lower, ci_upper, beta, standard_error, n_cases, n_controls, het_isq,
  het_pvalue, variant_alternate_id (chr:pos:ref:alt, GRCh38). So beta, SE, both alleles, EAF and **per-variant
  N (cases and controls)** are all present. Per-variant N varies (e.g. 20,301/21,839 on early chr1 rows). Overall case
  fraction (clinical + proxy) is 85,934/487,511 = 0.176. Whether this exact file was used, and which part of APOE is
  missing, were not checked (no index file for a cheap region query).

## 7. Molecular side
- **CSF pQTL (the authors' own; the molecular side of 3A/3B):** SomaScan 7k (PPMI and Stanford on 5k versions),
  CSF, 3,506 unrelated European-ancestry participants from Knight-ADRC (2 batches), ADNI, DIAN, FACE, Barcelona-1,
  PPMI, Stanford ADRC/SAMS and MARS. Of these, FACE (439) and Barcelona-1 (198) are Spanish and the rest are US-led.
  Model: PLINK2 linear on per-run z-scored log10 RFU; covariates age, sex, 10 PCs and cohort-array. Per-aptamer N is
  2,326-3,506 (S2 OBS_CT at the index variants 2,204-3,500). TOPMed r2 imputation / WGS, GRCh38, MAC >= 10.
  - **GWAS Catalog GCST90421033-GCST90428040**: 7,008 accessions, all variants. The aptamer-to-accession map is
    Supplementary Data 1 (MOESM5; 7,008 rows; all 2,042 aptamers of S43 are mapped). Verified on the EBI FTP: the
    first (GCST90421033), the last (GCST90428040) and the APOE aptamer X5312.49 (GCST90426314) each have a
    `.tsv.gz` of 193-194 MB. Header read: chromosome, base_pair_location, effect_allele, other_allele, beta,
    standard_error, effect_allele_frequency, neg_log_10_p_value, variant_id, rs_id, **n (per variant)**. meta.yaml:
    GRCh38, n=3,506, European, PLINK2, covariates listed. A harmonised `.h.tsv.gz` (277 MB) **with a .tbi index**
    exists, so remote tabix region queries are possible. **No application needed.**
  - **Box folder** linked from neurogenomics.wustl.edu/open-science/raw-data/ ("All full summary statistics can be
    found here"): https://wustl.app.box.com/s/3kms8fjz228qw7z8pti9ar3ivhyofewn. The listing loads without login and
    shows download permission. Contents: `summary_statistics/` (7,009 files, 1.58 TB; PLINK2 `X####.##.glm.linear.gz`,
    about 224-230 MB each), `PWAS_weights/` (4,744 files, 779 MB), `aptamer_info.xlsx`. I opened the listing only.
  - **NIAGADS NG00130 v2:** p-value-only files and FUSION weights are open; **full statistics need a DSS
    application** (dataset page checked).
  - **ONTIME PheWeb** (ontime.wustl.edu): the home page shows no download links (only a link to the preprint); not further checked.
- **QTL sets used only in 3C-3E** (as named in the paper; sample sizes for the eQTL sets not stated; download pages
  not checked by me): Ferkingstad 2021 deCODE plasma (text: "35,000 individuals and 5,000 proteins"); Yang 2021
  plasma (529) and brain (380) SomaScan 1.3k (in-house, GRCh37 lifted); GTEx (2020 Science paper, i.e. v8) whole
  blood and cortex; eQTLGen (Vosa 2021; GRCh37 lifted); MetaBrain (de Klein 2023: cortex, cerebellum, hippocampus,
  basal ganglia, spinal cord); microglia eQTL (Lopes 2022).

## 8. INTERVAL
No data set from INTERVAL. The CSF cohorts are US and Spanish. The cohort list of the AD GWAS (from the GWAS Catalog
record) has no INTERVAL. The LD used by the authors is in-sample (the 3,506 CSF participants). The cohort list of
eQTLGen (3E only) is not given in the paper and I did not check it.

## 9. LD fit (English blood donors)
- AD GWAS (Bellenguez stage I): a European meta-analysis over 17 countries with a large UK Biobank proxy component:
  **good**. Its per-variant N varies, which matters for COJO.
- CSF pQTL: European ancestry selected by PCA; mostly US cohorts plus about 18% Spanish (FACE, Barcelona-1):
  **good** (not British, mixed north-west/southern European).
- Worst-fitting in the AD analysis: the CSF pQTL panel (mixed US/Spanish, only good). Across the whole paper the
  worst is Ferkingstad/deCODE (Icelandic isolate, weaker), but that is used only in 3C.
- The authors' own SuSiE runs used CSF-cohort LD for the AD GWAS. An INTERVAL LD reference is arguably no worse a
  match for Bellenguez.

## 10. Published results we could compare against
All in `41588_2024_1972_MOESM4_ESM.xlsx`:
- **"Supplementary Table 43"** (single-variant coloc.abf, AD): 2,477 data rows (title row + header + 2,477).
  Columns: SomaID, SNPID (index pQTL, chr:pos:ref:alt GRCh38), nsnps, PP.H0.abf-PP.H4.abf (all five, every row; the
  PPs sum to 1), EntrezGeneSymbol, In Pleiotropic Region, pQTL Type. **Lists EVERY tested pair:** the row count
  equals the stated 2,477 tests and S2's 2,477 index pQTLs one to one, and the minimum PP.H4 is 9.1e-104 (median
  0.0063). Defects: "In Pleiotropic Region" is TRUE for all 2,477 rows (unusable; rebuild it from S27); 4 rows store
  tiny PP.H0/PP.H1 as text strings (e.g. '1.3e-317'); no window start/end (it is SNPID ±1 Mb).
- **"Supplementary Table 44"** (coloc-SuSiE; this is the "about 5,800 rows" table): 5,844 rows, one per AD credible
  set x pQTL credible set. Columns: SomaID, nsnps, PP.H0-H4, EntrezGeneSymbol, tagging SNP and credible-set number
  for each trait, In Pleiotropic Region, pQTL Type.
  **There is no index-SNP or window column.** I mapped each window via (SomaID, nsnps) to S43: the key is unique in
  S43, all 414 groups match, and all tagging SNPs lie within 1 Mb of the mapped index SNP.
  - Within each listed window **every** AD-cs x pQTL-cs pair is present (complete grid in all 414 windows). There
    is no PP.H4 filter (minimum 4.5e-177, median 7e-10).
  - **But it covers only 414 of the 2,477 tested windows**: 386 aptamers, 360 gene symbols, 235 distinct index SNPs
    (about 58 loci). Of these windows, 148 are cis and 266 trans by S43's type. AD credible sets are tagged by 99
    SNPs at about 53 loci.
  - **158 of the 414 windows and 5,157 of 5,844 rows (88%) are APOE-region windows.** 158 of the 160 windows with 9
    AD credible sets are APOE windows. Outside APOE: 256 windows, 687 rows, 228 aptamers, 202 symbols.
  - Why the other 2,063 windows are missing is not stated. In coloc's source, `coloc.susie` returns only
    `data.table(nsnps=NA)` when either trait has no credible set ("at least one dataset has no credible sets, nothing
    to colocalise"), so these are most likely windows without a credible set for one trait. All 414 listed windows
    have strong AD evidence in S43 (PP.H1+H3+H4 at least 0.63). Yet 446 missing windows also have that sum above 0.5,
    and 36 missing windows have coloc.abf PP.H4 > 0.8, so SuSiE found no AD or pQTL credible set (or failed) in many
    windows with signal. Losses therefore cannot be counted from S44 alone.
  - Defects: "In Pleiotropic Region" disagrees with S27 (3,195 of the 5,157 APOE-window rows are flagged FALSE); pQTL
    Type disagrees with S43 for 51 rows; 14 rows have text-stored tiny PPs. The pQTL credible-set numbers have gaps in
    71 windows (expected from SuSiE's L-indexing, not a filter).
- "Supplementary Table 45" (43 rows, 38 proteins): PP.H4 per prioritised protein, apparently the better of S43/S44
  (e.g. TREM2 X16300.4: S43 0.001, S45 0.99998).
- S13 and S15-S25 (QTL x QTL) also list every tested window: minimum PP.H4 is 0 to 4e-10, row counts match the
  text, and the columns are nsnps, PP.H0-H4, SomaID, Entrez ID/symbol, (Ensembl ID), Chr, Position and pQTL Type.
  S26 combines only PP.H4 per index pQTL; its Yang plasma/brain columns (24 and 8 >= 0.8) disagree with S15/S16 (72 and 35).

## 11. Code
Not public. The Code Availability footnote lists only public software (PLINK, METAL, FUSION, TwoSampleMR v0.5.8,
coloc v5.2.2, glmnet, etc.). A reviewer had complained that code availability was missing. GitHub search
(repositories for CSF pQTL / coloc / Cruchaga) found nothing. The lab organisation `NeuroGenomicsAndInformatics`
(repo list checked) has no repository for this paper; `CSFprotQTLmetaJNJnWUSTL_7neuroDx` belongs to a different CSF
pQTL meta-analysis. The window and coloc.abf priors are therefore taken from the Methods text. The coloc-SuSiE
priors and settings are unknown (3B).

## 12. What a rerun would need
1. Pair list and windows: S43 (2,477 SomaID x index SNP; window = index ±1 Mb). S2 gives the index-variant
   statistics and S8 the authors' 3,885 conditional signals (useful to check COJO). S27 is needed to rebuild the
   pleiotropy filter.
2. CSF pQTL: the 2,042 aptamer files from the GWAS Catalog (accession map in MOESM5). Full download is about
   2,042 x 194 MB, roughly 400 GB (all 7,008 would be about 1.35 TB). Cheaper: remote tabix on the harmonised
   `.h.tsv.gz` + `.tbi` for the 2,477 windows. Per-variant n and EAF are present. Beta is per SD of z-scored
   log10 RFU (sdY=1).
3. AD GWAS: GCST90027158 GRCh38 file (720 MB) with beta, SE, EAF and n_cases/n_controls per variant. Decide N for
   COJO (per-variant N varies; proxy cases). Check the APOE gap the authors mention.
4. Harmonisation: both files are GRCh38 with chr:pos:ref:alt IDs. Drop ambiguous SNPs as the authors did. If the
   INTERVAL LD reference is on GRCh37, a liftover is needed. Rare variants go down to MAF of about 0.001 on the pQTL
   side. The authors also required each variant to be in their in-sample LD matrix, so expect small nsnps differences.
5. Reproduce S43 with coloc.abf (1e-4/1e-4/1e-5; beta/varbeta; type cc / sdY=1). Then run PWCoCo with INTERVAL LD
   and compare against both S43 and S44. Decide how to treat the APOE region (345 windows, 54 of 97 hits) and the
   HLA region.
6. Nothing needs an application (NIAGADS full statistics do, but the same data are open on the GWAS Catalog and Box).

## 13. Verdict: **good**
For:
1. A complete, unfiltered per-pair table (S43: all 2,477 tested windows with PP.H0-H4 and nsnps) that matches the
   stated test count exactly, with priors, window and inputs stated.
2. Both sides' full per-variant summary statistics are public without application and verified (GWAS Catalog; beta,
   SE, alleles, EAF and per-variant N on both sides), with good LD fit to INTERVAL on both sides.
3. The authors also ran coloc-SuSiE (S44) and PLINK conditional analysis (3,885 signals), which gives a ready-made
   multi-signal comparator (coloc.abf vs coloc-SuSiE vs PWCoCo). Their own text shows multi-signal masking (PRSS8).

Against:
1. Pairs are chosen by pQTL significance only, so most windows have no AD signal. Only 97 colocalisations, and 54 of
   them are APOE-region trans-pQTLs. Outside APOE only 43 pairs (34 proteins, 25 loci) colocalise, so gains and
   losses will concentrate in about 50 AD loci and be dominated by APOE.
2. In the APOE and HLA regions conditional analysis is fragile: extreme AD signal, an APOE gap in the AD GWAS that
   the authors report, and pleiotropic hotspots. The S43 pleiotropy column is broken and must be rebuilt from S27.
3. Data volume and setup: about 400 GB unless tabix is used; heterogeneous per-variant N and proxy cases on the AD
   side. The authors' SuSiE used in-sample CSF LD (n=3,506) and unstated priors (likely p12=5e-6), so S44 is not a
   like-for-like benchmark, and S44 omits 2,063 windows.

## 14. What I could not check
- MOESM2 (3 pages, "additional review material", printed to PDF with text drawn as vector paths): no extractable
  text and no PDF renderer here (pdftoppm missing; only the Nature Portfolio logo image could be extracted). Its
  content is unknown.
- The Box summary-statistics files themselves: listing only, no file opened. The GWAS Catalog header was read from
  the first 64 KB of one file.
- ONTIME PheWeb download function (the home page shows none).
- Whether GCST90027158 is the exact AD file used and where APOE is missing (no index file; the paper gives no
  accession).
- The reason the 2,063 windows are absent from S44 (not stated; inferred from coloc's code). The coloc-SuSiE priors
  and SuSiE settings (not stated).
- Download pages for the 3C-3E QTL sets (Ferkingstad, Yang, GTEx, eQTLGen, MetaBrain, microglia) and the
  composition of the eQTLGen cohorts.
- The Peer Review File (75 pages) was searched and read only in its colocalisation, conditional-analysis and
  data/code-availability passages.
No instruction-like text was found in the paper, supplements or web pages.

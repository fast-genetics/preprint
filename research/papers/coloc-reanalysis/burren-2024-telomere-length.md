*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P1988. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P1988: deep read

The GWAS trait is leukocyte telomere length (TL) in UK Biobank. The molecular trait is plasma protein levels from the UK Biobank Pharma Proteomics Project (UKB-PPP, Olink). Colocalisation is one Results subsection of a much larger WGS paper. It was added at revision, in answer to editorial suggestions (Peer Review File, rebuttal to Reviewer 2).

Sources read:
- full text: every Results subsection, the whole Methods, the Discussion, all figure and Extended Data captions;
- Supplementary Information PDF (MOESM1) in full: figure legends, table legends, Supplementary Methods, Notes 1–4;
- Peer Review File (MOESM3): searched, and the proteomics passages read;
- Supplementary Tables xlsx (MOESM4): computed on the original workbook (ST5, ST6, ST11, ST12, ST13, ST14);
- Zenodo code (both versions);
- GWAS Catalog FTP; Synapse public API.

## 1. Citation
- Authors: Oliver S. Burren (first), Ryan S. Dhindsa, Sri V. V. Deevi, ..., Quanli Wang, Menelas N. Pangalos, Slavé Petrovski (last). 102 authors.
- Title: "Genetic architecture of telomere length in 462,666 UK Biobank whole-genome sequences"
- Journal: Nature Genetics 56(9): 1832–1840, 2024. Epub 27 August 2024.
- DOI: 10.1038/s41588-024-01884-7. PMCID: PMC11387196. PMID: 39192095.

## 2. One-paragraph summary
The authors estimated TL in 462,666 UKB participants from WGS (TelSeq, coverage-corrected) and from qPCR (UKB field 22191). They combined the two measures by PCA:
- PC1 is roughly the mean of the two and carries the most heritability.
- PC2 is roughly their difference and flags artefacts.

Analyses:
- REGENIE GWAS of PC1, PC2, qPCR and TelSeq in 438,351 non-Finnish European (NFE) participants, using UKB imputed genotypes. PC1 gave 192 loci.
- Fine-mapping of the GWAS loci: GCTA-COJO, single-variant credible sets and SuSiE.
- Rare-variant ExWAS and gene collapsing on the WGS data.
- Multi-ancestry meta-analysis.
- Analysis of clonal haematopoiesis (CH).
- Colocalisation with UKB-PPP pQTLs. Significant pQTLs (P < 1.7e-11) from Sun et al. 2023 were overlapped with PC1 loci, giving 2,905 (locus × Olink assay) pairs. Each pair was run through single-variant `coloc` (coloc.abf).
  - 266 pairs had "strong" evidence: 10 cis, 256 trans. 183 of the trans pairs are at the pleiotropic 12q24.12 SH2B3/ATXN2 locus.
  - The 10 cis colocalisations went on to Mendelian randomisation (9 proteins significant, ST12).
  - Strong cis colocalisations are also one of seven features in a causal-gene prioritisation score (ST14).

## 3. The colocalisation analysis that was run
There is one coloc analysis: TL PC1 GWAS × UKB-PPP pQTL. It is therefore also the largest.

- **Software and version:**
  - R package `coloc` v5.2.3, single-variant ABF (coloc.abf), run in R 4.1.0 ("Statistics and reproducibility").
  - The coloc script is not public (section 11).
- **One-variant version stated explicitly?** Yes.
  - Methods, "Proteogenomic colocalization analysis": "we assumed sdY = 1 and used 'coloc' (v.5.2.3)45 to assess evidence for colocalization with the single-variant approximate Bayes' factor method using default priors."
  - Supplementary Tables, Contents sheet, ST11: "Results of running single variant colocalisation analyses with UKBB PPP pQTLs intersecting TL PC1 loci defined in Supplementary Table 5."
- **Priors:** the paper says only "default priors". It gives no numbers. For coloc 5.2.3 the defaults are p1 = 1e-4, p2 = 1e-4, p12 = 1e-5.
- **Region definition:** the TL locus, not a fixed window around the pQTL or the gene.
  - Methods, "Defining GWAS loci": "we selected significant variants (P < 5 × 10−8) and created regions ±1 Mb, creating a bespoke region (chr6: 25,500,000–34,000,000) for human leukocyte antigen. We then merged overlapping regions by phenotype ... Finally we used the GenomicRanges 'reduce' function to combine overlapping regions regardless of phenotype to define a set of nonredundant loci."
  - So the loci are merged across all four GWAS (PC1, PC2, qPCR, TelSeq).
  - Coloc input, Methods: "we extracted NFE GWAS summary statistics for all matching telomere length and pQTL (discovery + replication) variants in the locus."
  - Locus boundaries are given in no table. ST5 gives only the index variant and Locus ID.
  - Effective size: `coloc.nsnps` per pair is 1,802–11,823 variants (median 6,946). It varies slightly between assays at the same locus (155 of 178 loci), as expected from intersecting the TL locus with each assay's variant set.
  - Every TL index variant in ST11 equals the PC1 index variant of that Locus ID in ST5 (0 mismatches over 178 loci).
- **Which pairs were tested, and filters:**
  - Methods: "We overlapped significant (P < 1.7 × 10−11) pQTLs for the 2,923 Olink protein assays reported in ref. 44 with PC1 telomere length loci to obtain 2,905 protein–telomere length loci pairs".
  - One coloc per (TL locus, assay) pair. There is no conditioning, and no per-signal split on either side.
  - ST11 legend: `index.variant.distance` is "the distance in base pairs between the closest telomere length and pQTL index variant for that assay". So when an assay has several pQTLs in the locus, the closest one is reported, but the whole locus is analysed.
  - Every pQTL index variant in ST11 lies within 999,279 bp of the TL index variant; none is more than 1 Mb away.
  - Not stated:
    - which list from ref. 44 was used: Sun et al. discovery primary associations (their Supplementary Table 9) or the full-cohort list (their Supplementary Table 10);
    - whether secondary (conditional) pQTLs were included;
    - any minimum number of variants.
  - There is no MR, SMR or TWAS pre-selection. Pairs are selected only because both traits have a significant signal in the region.
  - Cis/trans labels follow ref. 44: cis means within 1 Mb of the gene encoding the protein.
- **Inputs to coloc:**
  - Stated: sdY = 1 for both traits ("Given that both telomere length and pQTL GWAS were performed on inverse normal, rank transformed outcome variables").
  - The use of beta and SE is implied by giving sdY, but the paper does not state it.
  - Sample sizes, MAF, and `type = "quant"`: not stated (Methods, ST11 legend, Supplementary Information).
  - TL side: NFE GWAS, N = 438,351.
  - pQTL side: the Methods say "pQTL (discovery + replication)", which points to the UKB-PPP full/"Combined" cohort, n = 52,363 per Sun et al.
  - Contradiction: the Supplementary Fig. 13 legend (the MR forest plot) says "PPP GWAS summary statistics were obtained from Sun et al. discovery set (N=34,557 independent UKB samples)". Which set was used for coloc is therefore ambiguous.
- **Threshold:**
  - Methods: "We defined 'strong' and 'weak' evidence for colocalization as (PP.H4.abf + PP.H3.abf) > 0.99 and (PP.H4.abf/PP.H3.abf) ≥ 5 and (PP.H4.abf + PP.H3.abf) > 0.90 and (PP.H4.abf/PP.H3.abf) ≥ 0, respectively".
  - I recomputed `coloc.class` for all 2,905 rows from the PP columns with this rule. It reproduces exactly:
    - Strong: H3+H4 > 0.99 and H4/H3 ≥ 5;
    - Weak: otherwise H3+H4 > 0.90;
    - None: the rest.
  - The "Weak" class is NOT weak evidence for colocalisation. It is "both traits associated", and it is mostly H3: 2,040 of the 2,158 Weak rows have PP.H3 > PP.H4.
  - The headline count of 266 uses "Strong" only. The smallest PP.H4 among Strong rows is 0.836.
  - No LD check or other extra rule is stated.
- **Genome build:** GRCh38.
  - TL positions are "position_38" in ST5, and the GWAS Catalog metadata says GRCh38.
  - The TL GWAS was run on UKB imputed genotypes (field 22828), which are GRCh37. Variant IDs in the public file such as `1:692794_CA_C` at position 757414 show a liftover.
  - UKB-PPP positions were "lifted to the hg38 build using LiftOver" (Sun et al. Methods).
  - ST11 variant IDs are `chr-pos-ref-alt`, with chrX written as 23.
- **Variant matching:** "all matching ... variants". The matching rule (position and alleles, or ID; allele flips) is not stated (Methods, ST11 legend).
- **MHC:**
  - A bespoke locus, chr6:25.5–34 Mb, was used for locus definition. Single-variant fine-mapping excluded the MHC ("excluding the major histocompatibility region", Results).
  - For coloc the handling is not stated. ST11 has no rows at the PC1 MHC locus (Locus 175, rs55965437, 6p21.33, HSPA1B), which fits exclusion. A pQTL-rich region with no overlapping pQTL would be unlikely.
- **Chromosome X:** included. ST11 has 23 pairs at 7 chrX loci (Locus IDs 134, 135, 137–141).

## 4. Numbers
- **Pairs tested:** 2,905.
  - Results: "Across all PC1 GWAS significant loci, we identified 2,905 overlapping pQTLs (P < 1.7 × 10−11) (Supplementary Table 11). We used coloc45 to assess each of these".
  - ST11 has exactly 2,905 data rows and 2,905 distinct (Locus ID, PPP.assay) pairs, with no duplicates.
- **Colocalised:** 266 "strong" (9%), of which 10 cis and 256 trans.
  - Results: "found strong evidence for a shared causal variant modulating both telomere length and plasma protein abundance at 266 (9%) of these overlaps. Of these, 10 were colocalizations in cis and 256 were in trans."
  - Verified in ST11: Strong 266 (cis 10, trans 256), Weak 2,158 (cis 384, trans 1,774), None 481 (cis 63, trans 418).
  - "Of the trans colocalizing proteins, 183 of 256 (71%) were found in the 12q24.12 locus containing SH2B3". Verified: Locus 46 (index 12-111466567-A-T, closest gene ATXN2) has 286 pairs, of which 183 are Strong (all trans) and 103 Weak.
  - Excluding Locus 46, there are 83 Strong pairs at 39 loci.
- **Other cut-offs, for comparison:**
  - PP.H4 > 0.8: 279 rows (the 266 Strong plus 13 Weak that fail the ratio ≥ 5 or the sum > 0.99 rule).
  - PP.H4 > 0.5: 391.
  - PP.H4 > 0.99: 84.
- **Loci:** 178 of the 192 PC1 loci have at least one pair.
  - The 14 PC1 loci with no pair: 39, 43, 44, 70, 91, 122, 136, 142, 148, 165, 167, 175 (MHC), 177, 194. Loci 136 and 142 are on chrX.
  - 40 loci have at least one Strong pair.
- **Proteins:**
  - 1,440 distinct Olink assays (1,431 distinct gene-symbol prefixes); 456 distinct assays in cis pairs.
  - 249 distinct assays have at least one Strong pair. 14 assays are Strong at 2 or more loci; FLT3LG at 4 (TERT, C11orf65/ATM, ATXN2/SH2B3, SETBP1 loci).
- **Pair distribution:** 457 cis pairs and 2,448 trans pairs. Pairs are concentrated at a few loci:
  - Locus 208 (9-133018743-T-C, GTF3C5, the 9q34 ABO region): 374 pairs, all "Weak", i.e. H3-dominated;
  - Locus 46 (SH2B3/ATXN2): 286 pairs;
  - Locus 170 (HSPA4): 122 pairs;
  - Locus 41 (COPZ1): 115 pairs.
- **Downstream:** MR on the 10 strong cis pairs (ST12 has 10 rows) gave 9 proteins significant after multiple-testing correction.

## 5. Did the authors already go beyond one variant?
On the TL side yes; for colocalisation no.
- **GCTA-COJO** (v1.94.1) on each GWAS, with an LD reference of 50,000 random UKB NFE participants ("--cojo-wind 10000; --cojo-p 5e-8; --cojo-collinear 0.9"; for chrX, 50,000 females and a 50 Mb window).
  - ST6: PC1 has 396 conditionally independent signals at 190 loci. 67 loci have more than one signal, up to 24 at two loci.
  - 63 of the 178 coloc-tested loci have more than one COJO signal. They hold 808 of the 2,905 pairs. Examples: TERT locus 166 has 24 signals; Locus 46 has 1 and Locus 208 has 1.
- **Single-variant credible sets** (rCOGS) in Berisa–Pickrell LD blocks, with MHC excluded.
- **SuSiE** (susieR 0.12.35, L = 10, LD from 10,000 UKB NFE) on PC1 loci.
  - ST13: 182 loci, 87 with more than one credible set. 84 coloc-tested loci with more than one credible set hold 1,600 pairs.
  - Oddity: two loci (72 and 119) carry credible-set labels up to 14 and 15, although L = 10. This is unexplained.
- **None of these was used in the colocalisation.** coloc was run once per (locus, assay) on marginal statistics.
- No coloc.susie, PWCoCo, eCAVIAR or masking anywhere (full text, Supplementary Information, Peer Review File).
- No sentence names the one-variant assumption as a limitation or justifies it. I searched the full text, Supplementary Information and Peer Review File for "limitation", "single causal", "multiple causal", "allelic heterogeneity" and "assum". The only hits are about MR assumptions and qPCR error.
- pQTL side: per the UKB-PPP Synapse wiki and Sun et al., "We identify independent secondary associations in 87% of cis and 30% of trans loci". Multi-signal regions are common on both sides.

## 6. GWAS side
There is one dataset: **TL PC1**.
- Trait: the first principal component of inverse-normal-transformed coverage-corrected WGS TelSeq TL and qPCR T/S ratio (UKB field 22191).
- Cohort: UK Biobank WGS participants of NFE genetic ancestry (peddy plus the gnomAD classifier), N = 438,351. Ancestry: European (non-Finnish), essentially British.
- Analysis: REGENIE v3.1 on UKB imputed genotypes (field 22828, INFO > 0.7, MAC > 5). Covariates: age, sex, genotyping plate, PCs 1–10 and WGS site.
- **Location:** GWAS Catalog **GCST90435144** (PC1).
  - Data availability: "Full summary association statistics ... (http://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90435001-GCST90436000/) or the GWAS catalog (GCST90435144 and GCST90435145)".
  - GCST90435145 is PC2, which was not used in coloc.
- **Verified (EBI FTP, 18 Dec 2026):**
  - Files: `GCST90435144.tsv.gz` (603 MB), and `harmonised/GCST90435144.h.tsv.gz` (688 MB) with a tabix index.
  - meta.yaml: "Telomere length (principal component 1)", GRCh38, sample_size 438351, "Non-Finnish European", REGENIE 3.1, minor_allele_freq_lower_limit 0.001.
  - I streamed the first lines of the raw file. Header: `chromosome base_pair_location effect_allele other_allele beta standard_error effect_allele_frequency p_value rs_id info ci_lower ci_upper n`, with n = 438351 on every row shown.
  - So effect size, SE, both alleles, EAF, INFO and per-variant N are all present.
  - The harmonisation log reports 14,587,804 sites, 96.01% harmonised.
- **chrX is probably missing from the public file.** The tabix index of the harmonised file lists only chromosomes 1–22. The raw file is plain gzip, so I could not read its tail without downloading it. The 23 chrX pairs in ST11 probably cannot be rerun from public data.
- The qPCR and TelSeq GWAS from this study are not in the GWAS Catalog. The next accessions, GCST90435146/7, belong to an unrelated study. They are needed only to rebuild the exact merged locus boundaries.

## 7. Molecular side
There is one dataset: **UKB-PPP plasma pQTLs** (Sun et al., Nature 2023, ref. 44).
- Olink Explore 3072: 2,941 analytes, 2,923 unique proteins. Inverse-rank-normalised NPX; REGENIE v2.2.1.
- Cohorts (Sun et al.):
  - discovery: European ancestry, randomly selected baseline, n = 34,557;
  - replication: n = 17,806;
  - full cohort: n = 52,363, up to 23.8 M variants, multi-ancestry.
  - Ancestry-specific groups: AFR 931, CSA 920, MID 308, EAS 262, AMR 97.
- Variant filters: INFO > 0.7, MAC > 50. Positions lifted to hg38.
- Which set this paper used is ambiguous: "discovery + replication" in the Methods, "discovery set (N=34,557)" in the Supplementary Fig. 13 legend (section 3).
- **Location:** Synapse project syn51364943, folder "UKB-PPP pGWAS summary statistics" (syn51365301).
  - Subfolders: "European (discovery)" (syn51365303), "Combined" (syn51365308), African, American, Central_South Asian, East Asian, Middle East.
  - Both the European and Combined folders hold **2,940 per-assay `.tar` files** (for example `CDA_P32320_OID30345_v1_Cardiometabolic_II.tar`).
  - All 1,440 ST11 assay IDs (`GENE:UNIPROT:OID:v1`) map one-to-one onto file names in both folders. I checked this by script against the full Synapse listings.
  - Metadata folder: `olink_protein_map_3k_v1.tsv`, and per-chromosome rsID maps (`olink_rsid_map_mac5_info03_b0_7_chr*_patched_v2.tsv.gz`, including chrX).
  - Sun et al. data availability: "Proteo-genomic results and summary association data are available through an interactive portal (http://ukb-ppp.gwas.eu)". That URL redirects to metabolomics.helmholtz-munich.de, which did not respond.
- **Access:**
  - Synapse `restrictionInformation` for the Combined folder: restrictionLevel "OPEN", hasUnmetAccessRequirement false. So no data-access application is needed.
  - But anonymous `canDownload` is false, so a (free) Synapse login is needed. I did not log in.
- **Not verified:**
  - Columns and per-file sizes: contentSize is hidden from anonymous users and I could not open a file.
  - Whether the tar files hold all tested variants genome-wide. Sun et al. describe them as full GWAS, and one tar per assay suggests full results, but I did not see the contents.
  - The column layout. REGENIE output is expected (beta, SE, A1FREQ, N, LOG10P), but this is unverified.
- Not only significant hits are public: the per-assay files exist for all 2,940 assays.

## 8. INTERVAL
No dataset is from INTERVAL. The GWAS is UKB; the pQTLs are UKB-PPP (UKB participants). The LD references used in the paper are also random UKB NFE subsets: 50,000 for COJO, 10,000 for SuSiE and MR clumping. INTERVAL is not mentioned in the paper or supplements.

## 9. LD fit
- TL PC1 GWAS: UKB NFE (438k), British. An English blood-donor reference fits it very well.
- UKB-PPP European discovery (34,557, UKB EUR): very good.
- UKB-PPP Combined (52,363), if that is what was used: still mostly UKB Europeans, but it includes about 2,500 non-European participants (about 5%). Good, slightly mixed.
- **Worst-fitting: the UKB-PPP Combined pQTL set**, only if it was the one used. Otherwise both sides fit very well.
- The real LD risk is elsewhere: conditional analysis of a 438k-sample GWAS with an external 50k reference at extremely strong loci. ST11 shows `#NUM!` for TL.log10P at the TERT, TERC and RTEL1 loci, i.e. −log10P beyond Excel's range. Small LD mismatches there can create spurious COJO signals.

## 10. Published results we could compare against
- **File and sheet:** `41588_2024_1884_MOESM4_ESM.xlsx`, sheet **`ST11 Colocalisation`**: 2,906 rows including the header, so 2,905 data rows; 19 columns.
- **Columns:** Locus ID, chr, TL.index.variant.position, TL.index.variant, TL.log10P, TL.beta, TL.closest.gene, PPP.assay, PPP.index.variant, PPP.log10P, PPP.beta, PPP.cis_trans, index.variant.distance, coloc.nsnps, PP.H0.abf, PP.H1.abf, PP.H3.abf, PP.H4.abf, coloc.class.
- **PP.H2.abf is not reported.** It can be derived as 1 − (H0+H1+H3+H4): maximum 0.113, median 5e-9.
- All other columns are filled in every row. The exception is TL.log10P, which is `#NUM!` in 34 rows (TERC 14, TERT 14, RTEL1 6).
- **Identifiers:** both traits are identified: the TL locus (Locus ID, linking to ST5) and the Olink assay ID (matches the Synapse file names).
- **Region:** only the Locus ID and index variants are given, not the boundaries. `coloc.nsnps` is given per pair and can be used to check a rebuilt region.
- **Does it list every tested pair?** Yes:
  - row count 2,905 equals the stated number of tests;
  - 481 rows are class "None";
  - minimum PP.H4 = 1.8e-238, median PP.H4 = 5.2e-5.
- So both gains and losses can be counted.
- **Related sheets:**
  - `ST12 Proteomic MR`: 10 cis proteins.
  - `ST14 Gene prioritisation`, column "pQTL Colocalisation": 11 genes flagged (BCL2L15, CDA, EBI3, F11R, HDDC2, IL27, NUDT5, PARP1, RPA2, SPRED2, TK1).
  - `ST6 COJO PC1 PC2` and `ST13 SuSIE Finemapping`: the authors' own TL signal counts.

## 11. Code
- The code is public on Zenodo, concept DOI 10.5281/zenodo.12684065. Two versions: 12684066 (8 July 2024) and 12783938 (19 July 2024), MIT licence.
- Files in both versions: create_cohort.Rmd, create_phenotype_covariate_files.R, exwas_analysis.Rmd, collapsing_analysis.Rmd, tl_clonal_haem_analysis.Rmd, figure1–3.R.
- I downloaded the eight small files (≤ 13 KB each) of the latest version and grepped them. There is **no coloc step**: no match for coloc, pQTL, PPP, Olink, abf, sdY or p12.
- There is also no locus-definition or COJO code.
- PEACOK (github.com/astrazeneca-cgr-publications/PEACOK) is for ExWAS and collapsing only.
- No telomere repository exists under the astrazeneca-cgr-publications GitHub organisation or the first author's account (ollyburren); I checked both through the GitHub API.
- So region boundaries, priors (beyond "default"), the matching rule and the pQTL dataset choice cannot be settled from code.

## 12. What a rerun would need, step by step
1. **Download the TL PC1 GWAS.** GCST90435144, harmonised file 688 MB with tabix (or raw 603 MB). GRCh38, about 14.6 M variants, beta/SE/EAF/N present, autosomes only.
2. **Download UKB-PPP per-assay files** for the 1,440 assays in ST11 (of 2,940), from Synapse syn51365308 (Combined) and/or syn51365303 (European discovery).
   - This needs a free Synapse account login. Sizes are not visible anonymously.
   - Decide which set to use. Ideally run both and see which reproduces the published PP.H4 and `coloc.nsnps`.
3. **Rebuild the regions.**
   - Take ±1 Mb around every genome-wide significant variant and merge.
   - The exact merge also used PC2, qPCR and TelSeq. PC2 is public; qPCR and TelSeq are not. ST5 index variants give their locus IDs but not their significant-variant spans.
   - Validate against the `coloc.nsnps` per pair.
4. **Take the pair list directly from ST11.** No need to redo the pQTL overlap.
   - Drop the 23 chrX pairs if the public file really lacks chrX.
   - The MHC locus is already absent.
5. **Harmonise.**
   - Both sides are hg38 after liftover. Match on chr:pos:ref:alt.
   - Check how UKB-PPP encodes IDs and alleles. The rsID maps are in the Synapse Metadata folder.
   - Fix allele flips. Both files carry allele frequency and N, so sdY = 1 can be used as the authors did.
6. **Run coloc.abf.** Default priors, sdY = 1, `type = "quant"`. Reproduce `coloc.class` with the authors' rule (H3+H4 > 0.99 and H4/H3 ≥ 5) and with PP.H4 > 0.8.
7. **Run PWCoCo with INTERVAL LD.**
   - COJO on the TL side. The authors' ST6 gives 396 PC1 signals to compare against.
   - COJO on the pQTL side.
   - Pay attention to the ultra-strong TERT, TERC and RTEL1 loci and to the very large N (438k versus a 50k reference).
8. **Sample overlap.** Both sides are UKB, so most pQTL participants are probably also in the TL GWAS. The paper does not discuss this. It matters little for coloc, but should be noted.

## 13. Verdict for our purpose
**good**

Strongest reasons for:
1. **Every tested pair is listed.** All 2,905 pairs appear with PP.H0, H1, H3 and H4 (H2 derivable), coloc.nsnps and the identifiers of both traits, so gains and losses can both be counted. The class rule reproduces exactly from the table.
2. **Both sides have public full summary statistics and are UK Biobank, NW European.** The PC1 GWAS is verified open, with all needed columns. UKB-PPP is open on Synapse with a free login, and all 1,440 assays map to files. INTERVAL LD fits both sides very well.
3. **Multi-signal regions are common, so PWCoCo should change things.**
   - On the TL side, 63 of 178 tested loci (808 pairs) have more than one COJO signal, and 84 loci (1,600 pairs) have more than one SuSiE credible set.
   - On the pQTL side, Sun et al. report secondary signals at 87% of cis and 30% of trans loci.
   - Pairs were not pre-selected to colocalise (only 9% Strong). Most pairs are H3-dominated: 2,076 rows have PP.H3 > 0.8. These are exactly where conditioning can turn H3 into H4.

Strongest reasons against:
1. **The coloc code is not public and the regions are not tabulated.**
   - Locus boundaries depend on two GWAS that are not public (qPCR, TelSeq).
   - The variant-matching rule is unstated.
   - Which UKB-PPP set was used is contradictory: "discovery + replication" in the Methods versus "discovery set (N=34,557)" in the Supplementary Fig. 13 legend.
   - Exact reproduction of the published PPs needs some trial and error.
2. **Results are dominated by a few highly pleiotropic trans loci.** SH2B3/ATXN2 has 286 pairs and 183 of the 266 Strong. The ABO region has 374 pairs, all H3-dominated. Gains and losses may be driven by 2–3 loci, so they should be reported with and without these.
3. **Practical hurdles.**
   - UKB-PPP download needs a Synapse login; the format and sizes are unverified.
   - The 23 chrX pairs are probably not reproducible from public data.
   - Very large N (438k) and extreme p-values at TERT, TERC and RTEL1 make COJO sensitive to reference-panel mismatch.
   - The TL GWAS and pQTL samples overlap; this is not discussed.

What could make the comparison unfair or uninteresting:
- If gains concentrate at SH2B3 or ABO trans hotspots, the headline numbers would reflect a couple of pleiotropic loci.
- If the wrong pQTL set (discovery versus combined) is used, the baseline coloc will not match the published numbers.

## 14. What you could not check
- **Reporting Summary (MOESM2):** not read. The PDF has no text layer (the text is drawn as vector outlines, with no fonts), and no PDF renderer or OCR is available here.
- **UKB-PPP file contents, columns and sizes:** download needs a Synapse login (anonymous `canDownload` is false), so not done. File listings, access level and the project wiki were checked.
- **UKB-PPP portal:** http://ukb-ppp.gwas.eu redirects to metabolomics.helmholtz-munich.de, which did not respond (HTTP 000).
- **chrX in the raw PC1 file:** it is plain gzip, not bgzip, so its tail cannot be read without the full 603 MB download. I relied on the harmonised file's tabix index, which lists only 1–22.
- **Which UKB-PPP set (discovery or combined) and which pQTL list (Sun et al. ST9 or ST10) was used:** not resolvable. The code is not public and Sun et al.'s supplementary tables were not downloaded.
- **Locus boundaries:** not given in any table or in the code.
- **GWAS Catalog legacy REST API:** returns 410 (retired). I used the FTP meta.yaml files instead.
- **Figures:** only captions were read for the figures and Extended Data. The Supplementary Fig. 14 image (trans pQTL network) was not inspected.
- No text in the paper, supplements, code or web pages read as instructions to me.

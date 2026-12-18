*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P3351. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P3351: deep read

## 1. Citation
Vogelezang S (first author), Bradfield JP, Ahluwalia TS, ... Jaddoe VWV, Grant SFA, Felix JF (last author); 146 authors in all.
"Novel loci for childhood body mass index and shared heritability with adult cardiometabolic traits."
*PLoS Genetics* 2020;16(10):e1008718 (epub 12 Oct 2020). DOI 10.1371/journal.pgen.1008718. PMID 33045005. PMCID PMC7581004.

## 2. One-paragraph summary
This is a two-stage GWAS meta-analysis of sex- and age-adjusted BMI SD-scores in European-ancestry children aged 2 to 10 years. The discovery stage had 26 studies and N = 39,620; replication had 14/15 cohorts and N = 21,491; the combined N was 61,111. Of 47 independent SNPs from the discovery stage (selected by GCTA-COJO, discovery P < 5e-6), 25 were genome-wide significant in the combined analysis. Two of them are novel (SLC45A3 rs1094647, NEDD4L rs184566112). The other main analyses are LD-score genetic correlations with adult traits and a 25-SNP genetic risk score.

Colocalisation is one of six "functional characterization" steps. The authors ran `coloc` between the childhood-BMI discovery GWAS and GTEx v7 cis-eQTLs in every tissue. They report colocalisation (PP4/(PP3+PP4) > 0.9) for 6 genes, ADCY3, DNAJC27-AS1, CENPO, ADAM23, LIN7C and TFAP2B, at the genome-wide significant loci (S10a). S10b lists all pairs. Colocalisation is a minor part of the paper: it gets one Methods paragraph, one Results paragraph and two Discussion sentences.

## 3. The colocalisation analysis that was run
There was one analysis: childhood BMI (discovery GWAS) × GTEx v7 eQTL, run in each tissue. The Leipzig adipose eQTL work (S9) is a plain look-up of the 25 SNPs, not colocalisation.

- **Software:** R package `coloc` ("hht://cran.r-project.org/web/packages/coloc" [sic]), "as described previously [33]" (Giambartolomei 2014). The version is not stated. The posteriors obey the coloc.abf identity exactly: PP1·PP2/PP0 − PP3 = (p1·p2/p12)·PP4. Back-calculated on 2,125 S10b rows where all PPs are numerically usable, p1·p2/p12 = 0.001 in every row (min = median = max to 4 significant figures). This shows single-variant `coloc.abf` with priors whose ratio matches the defaults. My script: (a scratch folder that is not kept).
- **Is it explicitly the one-variant version?** It is not named as such. The paper only lists the standard hypotheses: "H3: Association with childhood BMI and gene expression, two distinct causal variants; H4: Association with childhood BMI and gene expression, one shared causal variant." It also says "colocalization analyses were done with default parameters". There is an odd sentence: "Support for each hypothesis was quantified in terms of posterior probabilities, defined at SNP level".
- **Priors:** the paper only says "default parameters". The back-calculation above confirms p1·p2/p12 = 1e-3, consistent with p1 = p2 = 1e-4 and p12 = 1e-5. p1 and p2 cannot be separated from the table.
- **Region definition** (Methods, quoted): "in each of the GTEx v7 tissues, all cis-eQTLs at FDR <5% were identified. For each eQTL, GWAS summary statistics were extracted for all SNPs that were present in >50% of the studies and >50% of the total sample size and that were in common to both GWAS and eQTL studies, within 1 MB of the transcription start site of the gene." So the region is the gene's TSS ± 1 Mb (the GTEx cis window), one region per eGene × tissue. S10b's "Number of SNPs in common" ranges from 2,018 to 9,596, which fits a 2 Mb window.
- **Which pairs were tested:**
  - Unit: eGene (GTEx FDR < 5%) × tissue.
  - Restriction to the GWAS loci is not stated anywhere. I checked Methods, Results, Discussion, the S8 and S10 captions and footnotes, and S1 Text.
  - Each S10b row carries a "lead GWAS SNP". This appears to be the SNP with the lowest GWAS P among the SNPs shared within that gene's window. Two observations support this: 53 different lead SNPs appear, and secondary lead SNPs occur only where a gene window would exclude the locus top SNP. For example, at the BDNF/METTL15 region rs11030391 is the lead in only 2 rows.
  - Empirically, every S10b lead SNP has discovery P ≤ 1.16e-6 (weakest: rs34046390 1.16e-6, rs9695734 1.12e-6, rs4923207 1.07e-6; exact P from S4).
  - No discovery locus whose best P lies between 1.7e-6 and 5e-6 is represented. All 15 such loci are absent, including SLC45A3 (2.46e-6), NEDD4L (4.40e-6) and PRRC2A (3.03e-6), which are genome-wide significant in the combined analysis.
  - Two discovery loci with smaller P are also absent: TET1 rs2457463 (1.79e-7; it is the only S4 SNP within 1 Mb) and CDH18 rs80332495 (3.78e-7). Likely reasons are that the SNP is not shared with GTEx or that no eGene lies nearby; I did not verify this.
  - So in practice the selection looks like eGenes whose window contains a discovery SNP with P below about 1.2e-6. That threshold is my inference and is not stated.
  - The tests used 45 GTEx v7 tissues. Artery_Aorta, Ovary and Small_Intestine_Terminal_Ileum are missing from the 48 GTEx v7 tissues, although the paper says "in each of the GTEx v7 tissues"; the reason is not stated.
  - No minimum-variant or P-value filter on the eQTL side is stated beyond the gene being an eGene.
- **Inputs given to coloc:** not stated. The S10a/S10b columns suggest beta and SE for both traits, plus sample sizes and MAF. Details:
  - The "MAF" and "Allele frequency effect allele" columns are identical in all rows, all ≤ 0.5, and vary by tissue, so they are GTEx minor allele frequencies.
  - The "Sample size- tissue GTEx v7" column is about 2 × the GTEx v7 eQTL N in every tissue (ratio 1.88 to 2.00; exactly 2.00 in 21 of 45 tissues). I got the N from the GTEx v7 covariate files (e.g. Pituitary 314 vs N = 157; Muscle 956 vs 491). It looks like an allele count. If it was passed to coloc as N, the eQTL N was doubled; this cannot be verified.
  - The GWAS N is per SNP from METAL, 34,819 to 39,722; it sometimes exceeds the stated 39,620, which is an oddity of the file.
  - sdY: not stated (the trait is an SD score). Case fraction: not applicable.
  - Betas in the table are not aligned to one allele. The GWAS beta is the raw METAL beta for S4's effect allele, which is sometimes the Ref and sometimes the Alt allele, while the GTEx slope is for the Alt allele. This does not affect coloc.abf.
- **Threshold:** "To define colocalization we used restriction to pairs of childhood BMI and eQTL signals with a high posterior probability for colocalization, indicated by a PP4/(PP3+PP4) >0.9 (S10A Table)." There is no PP4 floor and no LD check. In practice all 65 S10b pairs that pass have PP4 > 0.75.
- **Genome build:** GRCh37/hg19. It is not stated for coloc, but the S10 positions equal the S4 b37 positions and GTEx v7 is b37.
- **Variant matching:** not stated beyond "in common to both GWAS and eQTL studies". GTEx v7 uses chr_pos_ref_alt_b37 identifiers while S10b and the GWAS use rsIDs, so the authors must have mapped between them somehow.
- **MHC:** handling not stated. S10b has no row in chr6:28 to 34 Mb, so the PRRC2A locus (chr6:31.59 Mb, genome-wide significant) is absent.

## 4. Numbers
- **Total tests:** the paper gives no number. It says "S10B Table shows the above-mentioned posterior probabilities for all pairs."
- **S10b breakdown (computed on the original xlsx):** 7,444 sheet rows = 2 title rows + 1 header + 7,389 data rows + 44 repeated header rows (one before each tissue block after the first) + 1 blank + 7 footnotes. That gives **7,389 eGene–tissue pairs**, with no exact duplicate rows.
- **Tissues:** 45, with 46 to 323 pairs per tissue.
- **Lead SNPs and loci:** 53 distinct lead GWAS SNPs. Assigned to the nearest of the 47 discovery SNPs they form **28 locus groups**: 20 of the 25 genome-wide significant loci plus 8 suggestive ones (LMX1B, MAPK3, LUZP2, GFRAL, FLJ42709, SGK196, PHF2, SP2). These groups hold 4,574 and 2,815 pairs respectively.
  - Absent genome-wide significant loci: SLC45A3, NEDD4L and PRRC2A have no rows at all. FAM150B (rs62107261) and the second MC4R signal (rs76227980) are COJO-independent secondary signals; they are only "covered" inside the windows of the primary TMEM18 and MC4R signals and never appear as a lead SNP.
- **Genes:** these cannot be counted, because S10b has **no gene column** (and no gene ID, TSS or region coordinates).
  - Lower bounds: 323, the largest number of pairs in one tissue (Nerve_Tibial), where every row is a different gene. Or about 391 if each gene stays with the same locus group across tissues: the sum over the 28 groups of the largest per-tissue row count.
  - The genes could be recovered by matching tissue + lead SNP + eQTL beta/SE/P at the lead SNP to the GTEx v7 all-pairs files. I did not do this.
- **Pairs by locus group** (rows / tissues / pairs with ratio > 0.9):

  | Locus group | Rows | Tissues | Ratio > 0.9 |
  |---|---|---|---|
  | ADCY3 | 428 | 45 | 7 |
  | BCDIN3D | 887 | 45 | 0 |
  | TMEM18 | 204 | 43 | 0 |
  | FTO | 135 | 44 | 0 |
  | FPGT-TNNI3K | 238 | 45 | 0 |
  | SEC16B | 150 | 41 | 0 |
  | BDNF | 129 | 38 | 1 |
  | TFAP2B | 9 | 8 | 1 |
  | LINC00558 | 69 | 36 | 0 |
  | MC4R | 74 | 35 | 0 |
  | GNPDA2 | 138 | 44 | 0 |
  | GPRC5B | 370 | 45 | 0 |
  | GNAI3 | 711 | 45 | 0 |
  | SLC39A8 | 284 | 44 | 0 |
  | ELP3 | 300 | 44 | 0 |
  | GPR1 | 207 | 45 | 1 |
  | NEGR1 | 12 | 9 | 0 |
  | GALNT10/MFAP3 | 153 | 39 | 0 |
  | METTL15 | 2 | 1 | 0 |
  | CADM1 | 74 | 31 | 0 |
  | LMX1B | 254 | 44 | 3 |
  | MAPK3 | 1,097 | 45 | 48 |
  | LUZP2 | 11 | 9 | 0 |
  | GFRAL | 50 | 25 | 0 |
  | FLJ42709 | 9 | 6 | 0 |
  | SGK196 | 233 | 45 | 0 |
  | PHF2 | 376 | 45 | 0 |
  | SP2 | 785 | 45 | 4 |

- **Colocalised pairs by the paper's rule (PP4/(PP3+PP4) > 0.9):** 65 of 7,389.
  - 10 are at the genome-wide significant loci. These are exactly the 10 rows of S10a, each matched to S10b: 6 genes at 4 loci. ADCY3 locus: ADCY3 ×2 tissues, DNAJC27-AS1 ×4, CENPO ×1. GPR1 locus: ADAM23. BDNF locus: LIN7C. TFAP2B locus: TFAP2B.
  - The other 55 are at suggestive loci (MAPK3 48, SP2 4, LMX1B 3) and are not mentioned in the text.
  - The text's "significant colocalizations at 6 loci (ADCY3, DNAJC27-AS1, CENPO, ADAM23, LIN7C, TFAP2B)" means 6 genes at 4 loci.
- **Other thresholds:** PP4 > 0.8: 73 pairs (13 at genome-wide significant loci). PP4 > 0.5: 148.
- **Which hypothesis dominates:** H3 in 5,813 pairs, H2 in 1,403, H4 in 173, and never H0 or H1. PP3 > 0.8 in 4,385 pairs. PP(eQTL association) = PP2+PP3+PP4 > 0.5 in all 7,389. This contradicts the Methods sentence "In most pairs, no evidence for association was found with either trait."
- **Inconsistencies:**
  - S8 lists "CENPO" in Thyroid for the BDNF SNP, where S10a has LIN7C. S8 also writes "DNAJC27" for S10a's DNAJC27-AS1.
  - The Discussion says no candidate genes were found in adipose tissue. S10b does have ratio > 0.9 pairs in subcutaneous and visceral adipose, but only at suggestive loci (LMX1B, MAPK3, SP2).

## 5. Did the authors already go beyond one variant?
No, not for colocalisation.
- GCTA-COJO (LD reference: Generation R) was used only to pick independent GWAS SNPs. That analysis found secondary signals at TMEM18/FAM150B, MC4R (rs76227980), BDNF/METTL15 (rs11030391) and FPGT-TNNI3K (rs146823532, suggestive).
- None of these conditional signals was taken into coloc. They appear in S10b only as part of the primary-signal windows, except METTL15, which has 2 rows.
- No coloc.susie, SuSiE, eCAVIAR, PWCoCo or conditional eQTL analysis.
- The paper has no sentence naming the one-causal-variant assumption as a limitation. The only nearby remark is about the GWAS: "these SNPs might still tag the same causal variant as the previously identified SNPs."

## 6. GWAS side
- **Data set:** childhood BMI SDS (age 2 to 10 years), EGG Consortium discovery meta-analysis.
  - 26 studies (28 study files); N = 39,620; all European ancestry.
  - By country: UK 30.3%, Finland 21.8%, USA (European-American) 15.2%, Netherlands 9.7%, Spain 6.5%, Denmark 6.0%, Germany 3.7%, Australia 3.7%, Norway 1.3%, France 1.1%, Greece 0.6%. I computed these from the per-study N in Methods; they sum to 39,620.
  - Imputed to 1000G phase 1/3 or HRC; 8,228,795 autosomal SNPs after QC.
- **This is what coloc used:** the S10b GWAS beta, SE and N for all 53 lead SNPs equal the S4 discovery values exactly. The replication/combined data are not genome-wide.
- **Public summary statistics:** GWAS Catalog GCST90002409, http://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90002001-GCST90003000/GCST90002409/. The EGG website page "Childhood BMI Summary Data (2020)" links there.
  - GCST90002409_buildGRCh37.tsv.gz: 137 MB.
  - harmonised/…h.tsv.gz: GRCh38, 221 MB.
  - The README and meta.yaml confirm "Discovery GWAS meta-analysis of BMI-SDS of 39,620 children", European, GRCh37.
- **Columns verified** by reading the first lines over an HTTP range request: variant_id (rsID), chromosome, base_pair_location, effect_allele, other_allele, beta, standard_error, p_value, TotalSampleSize (per SNP).
  - There is **no allele frequency**; hm_effect_allele_frequency is NA in the harmonised file.
  - Per-variant sample size is present.
- I did not download the full file, so the row count and agreement with S4 were not checked.

## 7. Molecular side
- **Data set:** GTEx v7 cis-eQTL (bulk RNA-seq), 45 of 48 tissues; see section 3 for the missing ones.
- **eQTL N per tissue**, from the GTEx v7 covariate files I downloaded (3.7 MB): 80 (Substantia nigra) to 491 (Muscle_Skeletal).
- **Ancestry:** US post-mortem donors of mixed ancestry. The GTEx 2017 paper reports 83.7% European-American and 15.1% African-American donors for the v6p freeze; I did not check the v7 composition. The v7 eQTL covariates include 3 genotype PCs (C1 to C3), 15 to 30 PEER factors, sex and platform (row labels verified in the covariate file).
- **Full per-variant summary statistics are public:** gs://adult-gtex/bulk-qtl/v7/single-tissue-cis-qtl/all_snp_gene_associations/<Tissue>.allpairs.txt.gz, https://storage.googleapis.com/adult-gtex/bulk-qtl/v7/single-tissue-cis-qtl/…
  - 48 files of 3.6 to 6.1 GB each; 188.6 GB for the 45 tissues used, 201 GB in all.
  - Also there: GTEx_Analysis_v7_eQTL.tar.gz (960 MB; egenes files with qval for eGene calls, signif pairs) and GTEx_Analysis_v7_eQTL_expression_matrices.tar.gz.
  - All checked through the public bucket listing on 18 Dec 2026.
- **All-pairs columns verified** from the first lines of Pituitary.allpairs.txt.gz: gene_id, variant_id (chr_pos_ref_alt_b37), tss_distance, ma_samples, ma_count, maf, pval_nominal, slope, slope_se.
  - Effect size and SE: yes.
  - Allele frequency: MAF only.
  - Effect allele: implied by variant_id (alt allele).
  - No rsID; needs the GTEx v7 lookup table.
  - No N column; N comes from the per-tissue sample counts.
  - All tested variants are included, not only significant ones.
- The GTEx portal API no longer serves v7 (it accepts only gtex_v8/v10/v11), so v7 must be taken from the bucket.

## 8. INTERVAL
No data set comes from INTERVAL:
- GWAS: childhood cohorts listed in S1 Table/S1 Text.
- QTL: GTEx v7.
- LD reference for COJO: Generation R.
- The Leipzig adipose look-up is not INTERVAL either.

## 9. LD fit
- **GWAS side: good.** All European, about 30% British, but 21.8% Finnish (NFBC1966/1986, HBCS, YFS, STRIP, PANIC), plus Dutch, Danish, Spanish, US and Australian Europeans. It is a meta-analysis, so the LD is a mixture.
- **GTEx v7 side: poor to moderate.** It is US multi-ancestry, with about 15% African-American donors in v6p, small N, and no public in-sample LD.
- **Worst-fitting data set: GTEx v7, every tissue.** An English blood-donor LD panel will mis-describe the GTEx eQTL LD, which matters for conditional (COJO) decomposition of the eQTL signals.

## 10. Published results we could compare against
File `pgen.1008718.s010.xlsx`:
- **Sheet "S10a Table":** "Results for the genome-wide significant hits from the combined analysis".
  - 23 sheet rows: 10 data rows, 2 title rows, 1 header, footnotes.
  - Columns: Tissue, Gene (symbol), SNP, CHR, Position, Reference allele, Alternative allele, Allele frequency effect allele, MAF, eQTL beta/SE/p for lead GWAS SNP, Sample size- tissue GTEx v7, Beta/SE lead GWAS SNP, Sample size GWAS, Number of SNPs in common between GWAS-GTEx v7, PP0 to PP4, PP4/(PP3+PP4).
  - Min PP4 0.896; min ratio 0.905. These are only the hits.
- **Sheet "S10b Table":** titled "S1-b Table … Results for all SNPs that were common to both GWAS and eQTL".
  - 7,444 sheet rows = 7,389 data rows (see section 4).
  - Same columns as S10a minus Gene and minus the ratio. PP0 to PP4 are present for every pair, along with the number of shared variants and the lead SNP.
  - **No gene identifier and no region coordinates.**
- **Is it unfiltered by posterior probability? Yes.**
  - Min PP4 = 1.8e-22; median PP4 = 0.0076.
  - H2-, H3- and H4-dominant pairs all present.
  - Within each tissue the rows are sorted by PP4 in descending order, with no gaps.
  - One PP0 cell is stored as text ("4.94e-324").
- **Does it hold every tested pair?** Probably every pair that was actually run, but this cannot be proven, because the paper gives no test count.
  - It does not cover everything the text implies: 3 GTEx v7 tissues are absent, and 3 of the 25 genome-wide significant loci (SLC45A3, NEDD4L, PRRC2A) have no rows.
  - The Discussion still says coloc "did not identify specific potential causal genes for rs1094647 (SLC45A3) and rs184566112 (NEDD4L)".
  - To compare row by row, gene IDs must first be recovered by matching eQTL beta/SE/P at the lead SNP in the GTEx v7 all-pairs files.
- **Other sheets:** S8 (`pgen.1008718.s008.xlsx`, sheet "Supplementary Table S7") only summarises the coloc genes per SNP, with the errors noted in section 4. S9 is the Leipzig look-up, not coloc.

## 11. Code
- No code or data-availability statement for the analysis code. The data statement covers only the GWAS summary statistics.
- No repository was found: I ran two web searches on the paper, coloc, GTEx v7 and GitHub. The coloc step is not public.
- The cohort-level software in S1 Text (rvtests, SNPTEST, etc.) is unrelated.

## 12. What a rerun would need, step by step
1. **GWAS:** download GCST90002409_buildGRCh37.tsv.gz (137 MB). It has rsID, b37 position, lower-case alleles, beta, SE, P and N per SNP, but no allele frequency. Take MAF from GTEx (as the authors apparently did; the S10 MAF column is GTEx's) or from the reference panel; sdY = 1 is reasonable for BMI SDS. Apply the paper's ">50% of studies and >50% of N" filter; it is already applied in the public file (README).
2. **GTEx v7:**
   - all-pairs files for the 45 tissues (188.6 GB);
   - GTEx_Analysis_v7_eQTL.tar.gz (960 MB) for eGenes (qval ≤ 0.05) and the gene list;
   - gene TSS from the GTEx v7 GENCODE v19 annotation;
   - the GTEx v7 variant lookup table for rsID ↔ chr_pos_ref_alt (size not checked);
   - per-tissue N from the covariates archive (3.7 MB).
   All are open, with no application needed. Individual genotypes are controlled-access and are not needed.
3. **Rebuild the pair set:** take eGenes per tissue whose TSS ± 1 Mb contains a discovery SNP with P below about 1.2e-6. That threshold is my inference; check it against the per-tissue row counts in S10b. Recover each S10b row's gene by matching (tissue, lead SNP, eQTL beta, SE, p).
4. **Run coloc.abf** with default priors, beta/varbeta and the shared SNPs. Test the eQTL N both as N and as 2N, because the S10 column is about 2N. Then run PWCoCo with INTERVAL LD.
5. **Harmonisation issues:**
   - Both sides are b37, so no liftover is needed.
   - GTEx IDs carry no rsID and include indels; GWAS alleles are lower-case.
   - The GWAS file has no allele frequencies.
   - GWAS N varies per SNP (up to 39,722).
   - The MHC is effectively not represented.
   - The three missing tissues should be dropped to reproduce the published results.

## 13. Verdict for our purpose: **usable with caveats**
For:
1. The table of all pairs is unusually complete: 7,389 eGene–tissue pairs with PP0 to PP4, a lead SNP and the shared-SNP count, not filtered on PP. Both gains and losses can be counted, and the default priors were verified from the posteriors.
2. Both sides' full summary statistics are public and open: the GWAS Catalog GCST90002409 and the GTEx v7 all-pairs files. Both were verified to open, with beta and SE on both sides, and both are on GRCh37.
3. The pairs are dominated by H3 (5,813 H3-dominant; 4,385 with PP3 > 0.8). The GWAS has known secondary signals (TMEM18/FAM150B, MC4R, BDNF/METTL15, FPGT-TNNI3K), so a conditional method has real room to change calls. The GWAS is European with about 30% British samples.

Against:
1. S10b has **no gene identifiers**. The pair-selection rule (which loci) and the absence of 3 tissues and 3 genome-wide significant loci are not explained. Exact reproduction needs reverse-engineering through GTEx v7 all-pairs files (about 190 GB). The coloc inputs (N, MAF, sdY) are not stated, and the eQTL N column looks like 2N.
2. LD mismatch on the eQTL side: GTEx v7 is multi-ancestry (about 15% African-American) with small N (80 to 491), so conditioning eQTL signals on an English LD panel is shaky. The GWAS side is 22% Finnish, and its public file has no allele frequencies.
3. The colocalisation yield is small and concentrated. Only 65 pairs pass the paper's rule, and 48 of them come from one suggestive locus (MAPK3, chr16:30.1 Mb). Only 10 are at genome-wide significant loci, and many pairs come from suggestive loci (P down to about 1e-6), so a "gain/loss" comparison would rest on a few loci.

What could make the comparison unfair or uninteresting:
- The reproduced pair set may differ from the published one unless the gene IDs are recovered.
- Results will be dominated by a handful of gene-dense loci (BCDIN3D 887 pairs, MAPK3 1,097, SP2/17q21 785, GNAI3 711).
- GTEx LD cannot be matched with an external European panel.

It would rise to "good" if the S10b genes can be recovered exactly by matching the eQTL beta at the lead SNP.

## 14. What I could not check
- **Distinct genes in S10b:** these cannot be identified (no gene column). Reconstructing them needs the GTEx v7 all-pairs files, which are too large to download here; the GTEx API no longer serves v7.
- **The exact locus-selection threshold:** it is inferred from the data, not stated.
- **Why rs2457463 (TET1) and rs80332495 (CDH18) are absent:** not checked; it may be that they are not in GTEx v7.
- **The full GWAS file:** not downloaded (137 MB). Only the header and first lines were read, so the row count and match with S4 were not verified.
- **GTEx v7 donor ancestry:** taken from the GTEx 2017 paper (v6p freeze), not v7-specific.
- **Code:** none found, so the coloc inputs (MAF source, N, sdY) are unverifiable.
- **Missing supplements on disk:** S14 and S15 (TIF figures: QQ plot, locus-zoom plots) are not on disk; neither concerns coloc.
- **Instruction-like text:** none found in the paper, supplements or web pages.

Scratch scripts (all mine, outside `data/`): (a scratch folder that is not kept), (a scratch folder that is not kept), (a scratch folder that is not kept), (a scratch folder that is not kept), (a scratch folder that is not kept). GTEx v7 N per tissue: (a scratch folder that is not kept).

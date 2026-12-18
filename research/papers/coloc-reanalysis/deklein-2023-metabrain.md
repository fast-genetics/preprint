*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P2681. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P2681: deep read

MetaBrain. Cortex cis-eQTLs from a meta-analysis of 14 brain RNA-seq cohorts (Cortex-EUR, n = 2,683) are linked to 31 brain-related GWAS by single-SNP Mendelian randomisation (Wald ratio). One-variant `coloc` is then run on every MR pair that passed the suggestive threshold (P < 5e-5): 1,531 pairs, each with PP4 under two prior settings. There is also a separate, fully specified AD analysis (833 pairs, full PP.H0–H4, GWAS side conditioned with GCTA-COJO).

Sources read:
- Full text: Main, every Results section, Discussion, every Methods section, data and code availability, captions. I also checked references 28 and 72.
- Supplementary Information PDF (163 pp.), read in full: the Supplementary Note (pp. 4–60), the figure legends, and the table descriptions for ST1–ST18.
- Peer Review File, read in full. The coloc-related passages were re-read: reviewer 1 point 5 on summary statistics, the rebuttal section "Updates to MR and colocalization analyses", and reviewer 3 point 4.
- Supplementary tables, computed on the original xlsx: ST11, ST12, ST13, ST15 and ST16 in full, and ST2 (Cortex-EUR sheet) for a cross-check. The ST10 header was also read.
- Source data MOESM5–8 (no coloc content beyond "summaries of Supplementary Table 12").
- GitHub `molgenis/metabrain` (tree via API, plus every file in `7-colocalization/` and `add_ie_results_to_mr_table.py`) and the Zenodo record 7376855 metadata.
- www.metabrain.nl and download.metabrain.nl:
  - page text;
  - HEAD requests only on the data files;
  - the 2.5 kB `columnDescription.txt`.
- OpenGWAS landing pages (JavaScript only; no VCF requested).
- GWAS Catalog REST v2 and FTP listings, plus the first lines of two harmonised TSV files.
- The PGC, IMSGC and SSGAC download pages.

## 1. Citation
- Authors: Niek de Klein (first), Ellen A. Tsai, Martijn Vochteloo, … Tom R. Gaunt, Heiko Runz, Lude Franke, Harm-Jan Westra (last). 21 authors.
- Title: "Brain expression quantitative trait locus and network analyses reveal downstream effects and putative drivers for brain-related diseases"
- Journal: Nature Genetics 55: 377–388, 2023 (published 23 Feb 2023).
- DOI 10.1038/s41588-023-01300-6. PMCID PMC10011140. PMID 36823318.

## 2. One-paragraph summary
The authors re-aligned and harmonised 8,613 brain RNA-seq samples from 14 cohorts:
- AMP-AD (ROSMAP, Mayo, MSBB);
- PsychENCODE (CMC, CMC_HBCC, BrainGVEX, UCLA_ASD, BipSeq);
- BrainSeq/LIBD, NABEC, TargetALS, GTEx and Braineac;
- 1,759 ENA samples, with genotypes called from the RNA-seq reads.

They built six cis-eQTL discovery sets. The main one is Cortex-EUR, n = 2,683, with 16,169 eQTL genes and iterative conditional secondary-to-nonary signals. Each cohort contributes Spearman correlations, combined by a sample-size-weighted Z meta-analysis. The paper also maps cell-type interaction eQTLs (Decon-QTL), trans-eQTLs and a co-regulation network (Downstreamer).

Colocalisation sits inside the GWAS-integration part. Cortex-EUR eQTLs (P < 5e-8, LD-clumped) are used as single-SNP MR instruments for 31 GWAS traits from OpenGWAS:
- 21 neurological or psychiatric diseases;
- intelligence ("cognitive function") and years of schooling;
- 8 brain volumes.

Every Wald ratio with P < 5e-5 (1,531) is then put through one-variant `coloc`. A pair "co-localises" if PP4 > 0.7 under either of two prior sets. Of the 549 Bonferroni-significant Wald ratios, 186 co-localised. A separate "systematic colocalization" for Alzheimer's disease (ST13) colocalises COJO-conditioned AD GWAS signals with all nearby primary Cortex-EUR eQTL genes.

## 3. The colocalisation analysis that was run

### 3a. MR-selected coloc, 31 brain traits × Cortex-EUR (LARGEST; ST12, sheet "TopMR")
- **Software:** R `coloc` (reference 28, Giambartolomei 2014). The paper gives no version and no function name. The R package list in the Supplementary Note does not list coloc.
  - The only public coloc script is `molgenis/metabrain/2021-deKleinEtAl/7-colocalization/colocalization/COLOC/runcoloc.r`. It calls `coloc.abf()`, and its installer runs `install_github("chr1swallace/coloc")` (no version pinned).
  - That script belongs to an early data freeze, so see section 11 for why it is not the final code.
- **One-variant version?** Yes. The Discussion says: "Finally, our co-localization approach was based on the single-causal-variant assumption, which is not applicable to cis-eQTL genes with multiple independent associations (for example, TREM2; Supplementary Note), and therefore we may have failed to detect co-localizing signals in such loci. Recently published co-localization methods72 do not have this assumption, which may improve future co-localization results." Reference 72 is Wallace 2020, PLoS Genet.
- **Priors:** two runs per pair (Methods, "Co-localization"): "We ran co-localization28 using both the default parameters (p1 = p2 = 10−4 and p12 = 10−5) and parameters based on the number of SNPs in the region (p1 = p2 = 1/(number of SNPs in the region) and p12 = p1 / 10)."
  - **The two versions in TopMR are these two runs.** Column 23 "Default Coloc PP4" uses 1e-4/1e-4/1e-5. Column 24 "COLOC PP4 Corrected for number of SNPs" uses p1 = p2 = 1/nSNP and p12 = p1/10.
  - The corrected PP4 is higher than the default in only 30 of 1,531 rows (not higher in 1,501). This fits nSNP < 10,000 in most regions, which gives p12/(p1·p2) = nSNP/10 < 1,000.
- **Region:** not stated. I looked in the Methods, the Supplementary Note MR/coloc section, the ST12 description and the rebuttal. Two indirect clues:
  - The early GitHub pipeline merges the GWAS with each gene's eQTL file, so its region is one gene's tested cis SNPs (±1 Mb of the TSS).
  - In TopMR, 20 of the 52 gene–outcome pairs with more than one instrument have slightly different corrected PP4 values (default PP4 nearly identical). For example, SND1 × cognitive function gives 0.1848 vs 0.1834 with instruments 74 kb apart. nSNP therefore depends on the instrument, which suggests a window around the instrument SNP whose size is unknown. This is my inference, not a statement in the paper.
- **Pairs tested:** "co-localization analysis was performed on the MR findings that passed the suggestive threshold".
  - Instruments: Cortex-EUR eQTLs with P < 5e-8, clumped with `ieugwasr::ld_clump` (10,000 kb, r² 0.001, 1000G EUR).
  - Lookup in each OpenGWAS outcome by rsID, with an LD proxy (r² ≥ 0.8) when the SNP is missing. 123 of 1,531 rows used a proxy.
  - Harmonised with TwoSampleMR `harmonise_data` action 2; Wald ratio from `mr_singlesnp`.
  - Pairs with Wald ratio P < 5e-5 go to coloc, so the GWAS must show at least a nominal association at the eQTL instrument.
  - The rebuttal gives the reason: "Colocalization analysis was restricted to the top MR findings as it is not necessary to colocalize genes not identified by MR." The authors say they added this sentence to the Methods, but it is not in the published Methods.
  - Only primary-pass full eQTL statistics were used (see 5). No minimum number of variants is stated.
- **Inputs:** not stated for the final run.
  - The early `runcoloc.r` passes:
    - eQTL: `beta`, `varbeta = se²`, `N = eqtlsamples` (3,781 in that freeze), `type = "quant"`;
    - GWAS: `beta`, `varbeta`, `N = cases+controls`, `s = controls`, `type = "cc"`;
    - shared: `MAF = maf`.
  - `s = controls` is a count, not a case fraction. That looks like a bug in this early script.
  - The MetaBrain eQTL beta and SE are derived from the meta-analysis Z and the effect-allele frequency (`columnDescription.txt`).
- **Threshold:** PP4 > 0.7 under either prior set ("We considered the traits to co-localize if either of the parameter runs yielded PP4 > 0.7"). This is the column "Coloc Relaxed".
  - "Coloc Strict" means both PP4 > 0.7. I verified both definitions: 0 mismatches over 1,531 rows.
  - No row passes on the corrected prior alone, so "Relaxed" equals default PP4 > 0.7.
  - No H4/(H3+H4) rule and no LD check.
- **Genome build and matching:**
  - MetaBrain is on GRCh38 (TopMR positions are GRCh38; ST15 header "Position (hg38)").
  - The OpenGWAS outcomes are listed as HG19/GRCh37 in ST11 where the build is filled.
  - MR matching is by rsID through `ieugwasr` with proxies. How coloc matched variants across builds is not stated.
- **MHC:** not stated; "MHC" and "HLA" do not occur in the main text in connection with coloc. By my rough window (chr6:28.48–33.45 Mb, GRCh38), 188 of the 1,531 TopMR rows lie in the MHC and 9 of them co-localise.

### 3b. Systematic AD coloc, AD GWAS (Schwartzentruber) × all Cortex-EUR primary eQTL genes (ST13)
Source: Supplementary Note, "Systematic colocalization comparison of AD risk GWAS and cortex eQTLs".
- 36 genome-wide significant AD loci, excluding APOE.
- "Nine loci were found with multiple independent signals so conditional analysis was done using GCTA-COJO with the 1000 Genome European LD reference panel. Colocalization was then tested for all independent signals against primary Cortex-EUR cis-eQTLs."
- Pairs: the 587 gene pairs examined by Schwartzentruber et al., plus "all significant cis-eQTLs (FDR <0.05) within 500 Kb of the GWAS lead SNPs".
- "For each GWAS lead SNP, a +/- 500 Kb region was constructed and colocalization was tested using the default priors." The package is R `coloc`, threshold PP4 > 0.7.
- Inputs and build: not stated.

### 3c. eQTLGen comparison coloc (ST15, ST16)
- ST15: the same coloc (both prior sets) on 62 MR-suggestive Cortex-EUR hits whose instrument is in high LD with the eQTLGen lead but has discordant alleles. Run with MetaBrain and with eQTLGen blood as the exposure.
- ST16: eQTLGen coloc for the 209 MS-suggestive rows.
- Both are small side analyses.

## 4. Numbers
**3a (ST12 TopMR), computed on the original xlsx:**
- 1,531 data rows: 1,531 distinct IDs, 1,473 distinct gene–outcome pairs, 1,088 genes, 1,128 SNPs and 27 of the 31 analysed outcomes. Caudate, accumbens and pallidum volume and childhood absence epilepsy have no rows.
- This matches the text: "Among the 359,763 Wald ratios tested across 11,270 genes, 1,531 Wald ratios for 1,088 genes passed a suggestive P-value threshold (P < 5 × 10−5)".
- Coloc results:

| Coloc call | All 1,531 pairs | 549 Bonferroni pairs (WR P < 1.435e-7) |
|---|---|---|
| Colocalised, paper's rule ("Relaxed", either prior PP4 > 0.7) | 599 pairs, 523 genes | 186 pairs, 166 genes (419 genes in total) |
| "Strict" (both priors PP4 > 0.7) | 304 | 94 |

- The 186 matches "549 significant Wald ratios … from which 186 also co-localized".
- PP4 > 0.8: 501 rows (default prior) and 219 rows (corrected prior).
- Default PP4 ≤ 0.01: 480 rows; ≤ 0.1: 604 rows.
- Per outcome (rows, Relaxed, Bonferroni & Relaxed):

| Outcome | Rows | Relaxed | Bonferroni & Relaxed |
|---|---|---|---|
| Years of schooling | 463 | 190 | 70 |
| Cognitive function | 289 | 94 | 32 |
| Schizophrenia | 231 | 90 | 32 |
| Multiple sclerosis | 199 | 51 | 25 |
| Alzheimer's disease | 73 | 33 | 8 |
| Bipolar disorder | 70 | 45 | 4 |
| Parkinson's disease | 50 | 15 | 6 |
| Depression (broad) | 42 | 12 | 2 |
| ALS | 29 | 15 | 3 |
| ADHD | 17 | 9 | 0 |
| ASD | 14 | 5 | 0 |
| Epilepsy subtypes (9 sets) | 33 | 26 | 1 (JME) |
| Volumes | 18 | 12 | 2 (intracranial) |
| FTD | 2 | 1 | 1 |
| FTD-TDP | 1 | 1 | 0 |

- Small inconsistencies in the paper:
  - The text says "282 (82 of which co-localized)" for the disease traits. I count 274 Bonferroni disease rows, of which 82 co-localise; the 82 matches.
  - The Supplementary Note mentions "1,587 top MR hits" and Bonferroni "for 348,449 tests". 0.05/348,449 = 1.435e-7, which is the value in the TopMR header.
  - The Table 1 footnote uses P < 1.865e-7, the threshold of the earlier EMP pipeline.

**3b (ST13):**
- 833 rows: 833 distinct (locus, signal, gene) tests over 36 loci, 548 genes, and GWAS signals labelled `all` (550), `cond_1` (146) and `cond_2` (137).
- 33 tests with PP.H4 > 0.7 (25 genes) and 26 with PP.H4 > 0.8. This matches "In total, 833 pairwise colocalizations were tested … Of which, 33 findings colocalized (PP4 >0.7)".
- metaBrain_N_snps per test: min 1,234, median 3,385, max 13,470.

**3c (ST15):** 62 rows; 29 co-localise with MetaBrain, 26 with eQTLGen, 25 with both. This matches "25 MR top hits that colocalized with both".

## 5. Did the authors already go beyond one variant?
- **eQTL side, conditional mapping but not used in coloc.**
  - Iterative conditional eQTL mapping regresses out the lead SNP within each cohort and re-runs the meta-analysis. Cortex-EUR: 8,815 genes have a secondary signal, 4,489 tertiary and 2,065 quaternary (up to rank 9 in ST2).
  - These conditional signals were not used for coloc. The MR instruments were taken from the primary-pass full statistics by clumping.
  - Of the 1,531 instruments, 1,271 are the lead SNP of a ranked eQTL in ST2 (1,256 rank 1, 13 rank 2, 2 rank 3). Exposure beta and SE equal the ST2 MetaBeta/MetaSE for rank-1 leads, so they are marginal (unconditioned) effects.
  - Full conditional statistics are not released ("The files presented below contain only the primary eQTLs", download page).
- **GWAS side, COJO in the AD analysis only (3b).**
  - GCTA-COJO with the 1000 Genomes EUR reference at "nine loci" with several independent AD signals. ST13 shows `cond_1`/`cond_2` signals at 10 locus names: ABCA7, ACE, ADAM10, APP-ADAMTS1, BIN1, EPHA1, NCK2, PLCG2, PTK2B-CLU and TREM2.
  - Each conditioned GWAS signal was colocalised against the unconditioned primary eQTL. This is a one-sided version of what PWCoCo does.
  - Result: 33/833 PP4 > 0.7. TREM2 (`cond_2`, PP4 0.94), BIN1 (`cond_1`, 0.93) and ACE (`cond_1`, 0.98) co-localise on conditioned signals.
- No coloc.susie, SuSiE, eCAVIAR, fastENLOC or masking anywhere.
- **Sentences on the limitation:**
  - The Discussion quote in 3a.
  - Supplementary Note on MS/SLC12A5–CD40: "A secondary signal for CD40 likely exists at this locus but was undetected based on current data".
  - Supplementary Note on MAPT: "co-localization at the MAPT locus is difficult due to the MAPT haplotypes with many SNPs in high LD in the region".
  - Rebuttal: "disentangling independent eQTL associations could further aid future colocalization (e.g. Wallace, PLOS Genet. 2020)".
  - The Discussion cites the "Supplementary Note" for the TREM2 example, but the Note does not discuss TREM2 having several eQTL signals. It only lists TREM2 among the replicated AD colocalisations.

## 6. GWAS side
All GWAS sets come from the MRC-IEU OpenGWAS database (IDs in ST11 and in the TopMR "MRBase ID" column). ST11 lists every set as "European".

| Trait (OpenGWAS ID) | Source | N (cases/controls) | Coloc rows (3a) |
|---|---|---|---|
| Years of schooling (ieu-a-1239) | Lee 2018 (EA3) | 766,345 | 463 |
| "Cognitive function" (ebi-a-GCST006250) | see note 1 below | 269,867 | 289 |
| Schizophrenia (ieu-b-42) | Ripke 2014, PGC | 33,640/43,456 | 231 |
| Multiple sclerosis (ieu-b-18) | IMSGC 2019 | 47,429/68,374 | 199 |
| Alzheimer's disease (ieu-b-23) | Schwartzentruber, see note 2 below | 21,982/41,944 | 73 |
| Bipolar disorder (ieu-b-41) | Stahl 2019, PGC | 20,352/31,358 | 70 |
| Parkinson's disease (ieu-b-7) | Nalls 2019, no 23andMe | 33,674/449,056 | 50 |
| Depression (broad) (ebi-a-GCST005902) | Howard 2018, UK Biobank | 113,769/208,811 | 42 |
| ALS (ieu-b-27) | van Rheenen, Project MinE | 27,460/112,018 | 29 |
| ADHD (ieu-a-1183) | Demontis 2017 | 20,183/35,191 | 17 |
| ASD (ieu-a-1185) | Grove 2017 | 18,382/27,969 | 14 |
| Epilepsy, 9 subtypes (ieu-b-8 … ieu-b-17) | ILAE, Abou-Khalil 2018 | e.g. 15,212/29,677 (all epilepsy) | 33 |
| Volumes: intracranial, amygdala, hippocampus, putamen, thalamus (ieu-a-1041 … 1048) | ENIGMA, Hibar 2015 | 30,717 | 18 |
| FTD (ieu-a-1181) | Ferrari 2014 | 2,154/4,308 | 2 |
| FTD-TDP (ieu-b-43) | Van Deerlin 2010; only 494,577 SNPs | 515/2,509 | 1 |

Notes on the table:
1. "Cognitive function" (ebi-a-GCST006250) is labelled "Howard 2018, PMID 29662059" in ST11. The GWAS Catalog says GCST006250 is "Intelligence", PMID 29942086 (Savage/Jansen 2018), n = 269,867 Europeans.
2. The ST11 counts for AD (ieu-b-23) equal a 63,926 sample. The GWAS Catalog Schwartzentruber full-statistics study GCST90012877 lists 472,868 people ("AD or family history"). I could not check which one ieu-b-23 is (see 14).
3. The epilepsy case and control counts in ST11 equal the GWAS Catalog multi-ancestry totals. For example, all epilepsy is 14,534 EUR + 531 Han Chinese + 147 African-American cases = 15,212, and controls 24,218 + 2,875 + 2,584 = 29,677. ieu-b-8, -9 and -10 are therefore probably the multi-ancestry sets, despite ST11 saying "European".

**Where the full statistics are, and what I verified:**
- **OpenGWAS:** every set is there as GWAS-VCF (GRCh37). The landing pages render only through JavaScript. They state that a JWT token (login) is needed for automated access and that the website allows 20 datasets per 24 h. An unauthenticated API call returned 404. Per the rules I did not request any VCF, so the columns are unverified there.
- **GWAS Catalog (public, no login):**
  - GCST006250 intelligence: harmonised `.h.tsv.gz` header has rsid, effect/other allele, beta, SE, p, `eaf_ref` and per-variant `n_analyzed` (first lines read).
  - GCST005902 broad depression: header has EA/OA, EAF, beta, SE and p, but no per-variant N.
  - Full statistics are also flagged for AD (GCST90012877), PD (GCST009324/5) and all 10 ILAE epilepsy studies (listings only).
  - Not in the Catalog: EA3, MS 2019, SCZ 2014, BIP 2019, ADHD, ASD, FTD and ENIGMA.
- **Original consortium pages:**
  - The PGC download page lists scz2014, bip2019 and asd2017 behind a terms click-through. ADHD was not confirmed.
  - IMSGC requires a request form with identity validation.
  - SSGAC (EA3) requires login, so I did not check it.

## 7. Molecular side
- **Data set.** MetaBrain Cortex-EUR bulk-cortex RNA-seq eQTL, n = 2,683, European ancestry assigned by PCA against 1000G. Included datasets, per the ST2 "Dataset order":
  - AMPAD Mayo, MSBB and ROSMAP;
  - BrainGVEX/GVEX, CMC and CMC_HBCC (2 sets);
  - ENA, GTEx, LIBD 1M and h650, NABEC (2 arrays), TargetALS and UCLA_ASD.
- **Genotypes:** WGS for AMP-AD, TargetALS and GTEx; HRC-imputed arrays elsewhere; called from RNA-seq and HRC-imputed for ENA.
- **Processing:**
  - Expression: STAR / GENCODE v32 / GRCh38, protein-coding genes only (19,373).
  - Variants: SNPs within 1 Mb of the TSS, MAF > 1%, HWE P > 1e-4.
  - Covariates: 80 expression PCs plus covariates regressed out.
  - Association: per-cohort Spearman correlation, then a sample-size-weighted Z meta-analysis. The per-variant N varies with cohort coverage.
- **Full summary statistics: yes, all tested variants for the primary pass**, on `https://download.metabrain.nl/files.html`, "2021-07-23 release".
  - The page says the files "include both significant and non-significant eQTL associations" and contain "only the primary eQTLs". Positions are on GRCh38, the files are bgzipped and tabix-able, and per-cohort statistics are included except NABEC.
  - Cortex-EUR is 22 files `2021-07-23-cortex-EUR-80PCs-chr{1..22}.txt.gz`. HEAD requests sum to 14.36 GB (chr22 is 340 MB), plus a 4.3 MB `-TopEffects` file; the whole repository is about 38 GB.
  - Per `columnDescription.txt`, the columns are:
    - gene ID, gene position and strand;
    - SNP ID, chromosome and position;
    - SNPAlleles, SNPEffectAllele, SNPEffectAlleleFreq;
    - MetaP, MetaPN (per-variant N), MetaPZ;
    - MetaBeta and MetaSE, both derived from Z and allele frequency;
    - per-dataset Z and N.
  - So effect allele, frequency, beta, SE and N per variant are all present. I did not open the data files.
  - The MR/coloc used this release. The TopMR exposure beta/SE equal the ST2 values of the same pipeline, which the rebuttal calls the 2021-07-23 release. An older 2020-05-26 (EMP) release, from the preprint, is also listed.
- **Can it be downloaded without an application?** Formally a registration is required, not a data-access application.
  - The paper says: "available through the MetaBrain website … after registering name, institute and e-mail address".
  - The www.metabrain.nl cis-eQTL page says to "fill in this form" (a Google Form) for a download.
  - The homepage currently says "Website maintenance … downloads and the genenetwork are currently not available".
  - In practice, the file listing at download.metabrain.nl/files.html is public. HEAD requests on Cortex-EUR data files returned HTTP 200 without any login on 2026-12-18. No DAC is involved.
  - Terms of use: no redistribution, no re-identification, cite the paper. Whether to fill in the form before downloading is the user's call.
- **Conditional (secondary) eQTL statistics:** lead SNPs only, in ST2 (33,556 Cortex-EUR rows, ranks 1–9); no full conditional statistics.
- **eQTLGen** (blood, n = 31,684) is used only in ST14–16.

## 8. INTERVAL
None of the data sets is INTERVAL:
- eQTL: US and other brain banks, GTEx and public ENA samples.
- LD references used: 1000 Genomes EUR (clumping, proxies and AD COJO), plus the MetaBrain genotypes themselves for the LD-overlap analysis.
- GWAS: as in 6.

I did not check the cohort lists of the large GWAS meta-analyses (EA3, intelligence, PD) for INTERVAL.

## 9. LD fit
**Molecular side: good, not very good.** These are European-ancestry individuals by PCA, mostly from US brain banks (ROSMAP, Mayo, MSBB, CMC, LIBD, GTEx, NABEC, TargetALS). The ENA samples are of unknown origin, with RNA-seq-called genotypes. Two further problems for summary-statistic conditioning:
- the per-variant N varies across 16 cohorts with different genotype sources, which the authors themselves note ("SNP missingness between included cohorts");
- the statistics are Spearman-based Z meta-analyses with derived betas.

**GWAS side:**
- Very good: broad depression (UK Biobank, British ancestry).
- Good: EA3, intelligence and PD (UK Biobank-heavy European meta-analyses), and SCZ, BIP, ADHD, ASD, MS, AD, ALS, FTD and ENIGMA (European).
- **Worst-fitting: the ILAE epilepsy sets ieu-b-8/9/10**, which appear to be multi-ancestry (European, Han Chinese, African-American; see 6). They account for only 16 coloc rows.
- Among the large contributors, the weakest link is the eQTL meta-analysis itself, not a GWAS.

## 10. Published results we could compare against
**ST12** (`41588_2023_1300_MOESM4_ESM.zip` → `Supplementary Table 12 - MR findings passing suggestive threshold.xlsx`, sheet "TopMR"):
- 1,531 data rows plus 2 header rows, 46 columns.
- Identifiers and statistics: ID (`rsid:ENSG.version:OpenGWAS-ID`), chromosome, GRCh38 position, SNP, EA/NEA, proxy used/proxy SNP, Ensembl gene ID, gene, exposure beta/SE/P, outcome, OpenGWAS ID, outcome beta/SE/P, Wald ratio/SE/P and the Bonferroni flag.
- Coloc columns: **Default Coloc PP4**, **COLOC PP4 Corrected for number of SNPs**, Coloc Relaxed and Coloc Strict.
- Also Decon-QTL and DDG2P/OrphaNet columns.
- **Only PP4** is given: no PP.H0–H3, no number of SNPs and no region boundaries.
- **It lists every tested pair** under the stated selection. Coloc was run on all MR pairs with P < 5e-5, and the table has exactly the 1,531 such pairs given in the text. PP4 is filled in all rows. The minimum default PP4 is 3.2e-291, and 480 rows are ≤ 0.01. The largest Wald-ratio P is 4.97e-5.
- MR pairs below the suggestive threshold were never colocalised.

**ST13** (`Supplementary Table 13 - AD coloc Cortex-EUR primary eQTLs.xlsx`, "Sheet1"):
- 833 rows plus title and header rows, 25 columns.
- Contents: locus, GWAS signal (`all`/`cond_1`/`cond_2`), Ensembl ID, symbol, and Schwartzentruber's dataset, nSNPs and PP.H0–H4.
- Also the qtl and GWAS lead SNPs with P values, the MetaBrain lead eQTL and P, **metaBrain_N_snps and PP.H0–H4.metaBrain** for every pair, and Category 1/2/3.
- It lists every tested pair: 833 rows against "833 pairwise colocalizations were tested", with a minimum PP4 of 4.6e-51.

**ST15** (62 rows) and **ST16** (209 rows): PP4 under both priors for MetaBrain and eQTLGen.

## 11. Code
- The code availability statement lists Zenodo 10.5281/zenodo.7376855. Its file `metabrain-master.zip` is a copy of `github.com/molgenis/metabrain`, made on 26/11/2022, alongside the mbQTL and EMP jars.
- **The coloc step is present only as an early, not final, script:** `2021-deKleinEtAl/7-colocalization/colocalization/COLOC/{pipeline.sh, runcoloc.r, installcoloc.r}`.
  - It points to a 2019 data freeze (`2019-02-25-FreezeTwo`, `eqtlsamples=3781`) and runs `coloc.abf` with default priors only. It merges the GWAS per gene with a private `COLOCTools.jar` that also "calculat[es] beta's".
  - It has the `s=controls` slip and passes `cases+controls` as strings, so it was not the code behind ST12.
  - It has no second prior set, no "number of SNPs" logic, no region definition beyond "per gene", and no MR code.
- **The MR + coloc code that produced ST12 is not public.** The repo only adds Decon-QTL columns to a ready-made `2022-03-14-Supplementary_Table_12_MR_findings_passing_suggestive_threshold.xlsx` (`6-deconvolution/.../add_ie_results_to_mr_table.py`).
- The MR is described as `ieugwasr` v0.1.4 plus TwoSampleMR. The rebuttal suggests the MR and coloc work was done at Biogen/Bristol (Tsai, Gaunt).
- **The AD COJO-plus-coloc code (ST13) is also not public.**

## 12. What a rerun would need, step by step
1. **eQTL side.** Download the Cortex-EUR 2021-07-23 primary full statistics: 22 files, about 14.4 GB, GRCh38, from download.metabrain.nl. The official route is the registration form; the terms forbid redistribution. MetaPN gives the per-variant N. Beta and SE are Z-derived, i.e. on the standardised-expression scale, so sdY ≈ 1. Use `type = "quant"`.
2. **Pair list.** Take ST12 TopMR as is: 1,531 instrument × outcome rows (1,473 gene × outcome pairs) with rsID, GRCh38 position, gene and OpenGWAS ID. For AD, ST13 gives 833 locus/signal × gene pairs.
3. **GWAS side.** The 27 OpenGWAS sets in GWAS-VCF format (GRCh37) need an OpenGWAS account or JWT token (20 per day through the website).
   - Public alternatives: GWAS Catalog for intelligence, broad depression, AD, PD and epilepsy; PGC click-through for SCZ, BIP and ASD.
   - These are not necessarily the same files as OpenGWAS.
   - MS (IMSGC) needs an application outside OpenGWAS. EA3 needs an SSGAC login.
4. **Harmonisation.**
   - Builds: liftover or rsID matching between GRCh38 (eQTL) and GRCh37 (GWAS).
   - Alleles: the eQTL "SNPAlleles" order is not ref/alt.
   - Proxies: 123 MR rows used one; coloc needs the region, not the proxy.
   - Case fractions come from ST11. sdY or N is needed for the quantitative traits (EA3, intelligence, volumes).
   - Some GWAS files lack per-variant N (broad depression). FTD-TDP is a sparse array (~0.5 M SNPs).
5. **Ordinary coloc.**
   - Priors: the default run and the p1 = p2 = 1/nSNP, p12 = p1/10 run.
   - **Region unknown:** try a window around the instrument SNP (supported by the instrument-dependent nSNP) and the gene's ±1 Mb cis window. Calibrate against the published PP4 values to choose. Expect only approximate reproduction.
   - For ST13 the region (±500 kb around the GWAS lead) and the priors (default) are stated, and the per-pair nSNP is given. That is a clean calibration target.
6. **PWCoCo** with INTERVAL LD on both sides. The cohort mixture and variable N in MetaBrain will make COJO on the eQTL side fragile. Consider restricting to SNPs with near-maximal MetaPN.
7. **Needs registration or application:** MetaBrain (registration form), OpenGWAS (account/token), IMSGC MS (application), SSGAC (login). The MetaBrain website currently shows a maintenance notice, but the files responded.

## 13. Verdict for our purpose
**usable with caveats**

For:
1. **Every tested pair is published, with identifiers, and the numbers reproduce the paper exactly.** That is 1,531 pairs with PP4 under two priors (599 / 186 colocalised), plus a second, fully specified AD set: 833 pairs with full PP.H0–H4, nSNPs, ±500 kb and default priors. Both gains and losses can be counted.
2. **The eQTL side has full public summary statistics for all tested variants**, with effect allele, frequency, beta, SE and per-variant N, on GRCh38, about 14 GB for Cortex-EUR. Download needs at most a registration, not a DAC.
3. **Allelic heterogeneity is abundant and acknowledged.** 54% of Cortex-EUR eQTL genes have secondary signals, and the authors name the one-variant assumption as a limitation (TREM2, CD40). 480 of 1,531 MR-supported pairs have PP4 ≤ 0.01, a natural pool for H3 → H4 changes under conditioning. The AD set already conditions the GWAS side only, so PWCoCo's added value from eQTL-side conditioning can be measured directly.

Against:
1. **The main coloc is not fully specified and its code is not public.** The region and nSNP are not stated, the public script is an early-freeze version with default priors only, and only PP4 (no PP3, no nSNP) is reported for the 1,531 pairs. Reproducing the published PP4 will need guessing the window.
2. **Pairs are pre-selected by single-SNP MR at P < 5e-5 on the lead or clumped instrument.** Secondary-signal colocalisations where the GWAS signal does not touch the primary instrument were never tested. PWCoCo gains there fall outside the published comparison set (they can be computed, but not compared). Several GWAS sets need an OpenGWAS token or a consortium application (MS).
3. **The eQTL data are a poor substrate for summary-statistic conditioning.** It is a Spearman/Z meta-analysis of 16 cohorts with mixed genotype sources (WGS, imputed arrays, RNA-seq-called ENA) and variable per-SNP N, from mostly US brain banks. The LD fit to INTERVAL is good but not British, and COJO with an external panel may misbehave. The ILAE epilepsy sets appear multi-ancestry.

## 14. What I could not check
- **OpenGWAS metadata and files:** the pages render only through JavaScript, the API needs a token and returned 404 unauthenticated, and VCF files are excluded by the rules. So I could not confirm sample sizes, builds, columns or which AD set ieu-b-23 is (63,926 in ST11 vs 472,868 in GCST90012877).
- **SSGAC (EA3):** login required.
- **IMSGC:** request form only.
- **PGC:** I did not confirm ADHD 2017 on the download page.
- **MetaBrain data files:** I did not open them (HEAD only plus the column description), so the SNP ID format in the full files is unverified; in ST2 it is `chr:pos:rsid:alleles`. Whether downloads will keep working given the maintenance notice is uncertain.
- **The final MR/coloc code and the AD COJO code** are not in the GitHub repo or on Zenodo, so the region definition, coloc version and input details for ST12 remain "not stated".
- **The Reporting Summary PDF (MOESM2)** has no extractable text (0 characters, 8 pages), so I did not read it.
- **Embedded instructions:** none found in the paper, supplements or web pages.

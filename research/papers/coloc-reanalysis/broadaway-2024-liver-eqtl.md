*Detailed reading note for the review in [coloc-reanalysis-candidates.md](../../coloc-reanalysis-candidates.md). Written by a Claude Opus 5.5 reader on 18 December 2026 from the paper's full text and supplementary files, following a fixed form of 14 points. Not checked by a person. Internal key of the review: P1997. File names such as `data/suppl/...` refer to the reader's working copy of the publisher's supplementary files, which is not part of this repository.*

# P1997: deep read

Key P1997. Read on 2026-12-18 from the PMC full text (`python3 -I scripts/show.py P1997 ...`; all sections read: Summary,
Introduction, all of "Subjects and methods", all Results, Tables 1-3, Discussion, Data and code availability, Web
resources, Supplemental information, references 1-40).
**No supplement on disk:** `data/suppl/P1997` and `data/suppl_text/P1997` do not exist (`data/suppl/fetch.tsv`:
"P1997 PMC11393674 ... not in store"). Everything below about supplementary tables comes from how the main text
cites them. I did not open the supplement (see field 14).

Notation: "Q:" = verbatim quote from the paper. "Derived" = my own arithmetic or inference, not stated by the paper.

## 1. Citation

- Authors: K Alaine Broadaway (first), Sarah M Brotman, Jonathan D Rosen, Kevin W Currin, Abdalla A Alkhawaja, Amy S
  Etheridge, Fred Wright, Paul Gallins, Dereje Jima, Yi-hui Zhou, Michael I Love, Federico Innocenti, Karen L Mohlke
  (last, corresponding).
- Title: "Liver eQTL meta-analysis illuminates potential molecular mechanisms of cardiometabolic traits".
- Journal: American Journal of Human Genetics 2024;111(9):1899-1913 (online 2024 Aug 21).
- DOI 10.1016/j.ajhg.2024.07.017; PMCID PMC11393674; PMID 39173627.
- OpenAlex labels it a "review" (see notes/FINDINGS.md); it is a research article.

## 2. One-paragraph summary

The authors meta-analysed four European-ancestry liver microarray eQTL datasets (145 + 161 + 322 + 555 = 1,183 donors,
hg19, 1000 Genomes phase 3 imputation) with APEX. They found 9,013 conditionally distinct cis-eQTL signals for 6,564
eGenes (p <= 1e-5, ±1 Mb of the TSS). They then made **signal-isolated summary statistics** for both sides:
- eQTL: Apex2R conditioned on the lead variants of all other signals of the gene ("all but one"), using APEX's
  in-sample covariance matrices;
- GWAS: GCTA cojo-cond conditioned on other lead variants in the locus, with 40,000 unrelated European UK Biobank
  people as the LD reference.

They ran coloc (5.1.0.1) on every eQTL-signal × GWAS-signal pair whose lead variants are within 500 kb and in LD
r2 >= 0.5, against 29 cardiometabolic GWAS. Calls used PP.H4 >= 0.7. Result: 1,582 colocalisations (769 eQTL signals,
747 genes), 276 of them with non-primary eQTL signals.

Colocalisation is the core of the paper, and the paper contains the comparison we want:
- coloc rerun on the same signal pairs with marginal (unconditioned) eQTL and GWAS data gives 1,164 colocalisations;
  1,119 are shared with the isolated analysis, 45 are found only with marginal data, and 474 are found only with
  isolated data. The paper presents this as "37% more colocalizations" from isolation.
- a PP.H4 comparison on 343 high-LD pairs in multi-signal GWAS loci;
- a coloc-SuSiE comparison for vitamin D (53 pairs; SuSiE-coloc 28 colocalisations vs their 38).

Later sections (MRLocus on allelic heterogeneity, caQTL "colocalisation" by LD r2 >= 0.9 only, HepG2 MPRA) do not use
coloc.

## 3. The colocalisation analysis that was run

Three coloc analyses. A is the largest and the headline. B is the before-and-after counterpart we care most about.
C is a small coloc-SuSiE side analysis.

### A. coloc on signal-isolated data (LARGEST; Tables S6, S7)

- **Software/version:** Q: "we ran coloc (5.1.0.1)3,32 to assess evidence of colocalization." Ref 3 = Giambartolomei
  2014; ref 32 = Wallace 2021 (coloc-SuSiE paper). The function (coloc.abf or other) is **not stated**.
- **One-variant version stated explicitly?** **No.** No sentence names the single-causal-variant assumption; I
  searched the body for "assum", "single causal", "one causal", "at most one" and "single variant". The design
  works around the assumption by isolating signals. The closest wording (Methods, about the marginal run):
  Q: "in marginal results, when more than one signal is present, coloc might evaluate a signal pair other than the
  pair targeted for comparison."
- **Priors p1, p2, p12:** **not stated.** I searched the body for "prior", "p12", "p1", "p2" and found nothing on
  coloc priors. (The coloc.abf package defaults are 1e-4/1e-4/1e-5, but the paper does not say defaults were used.)
- **Regions:**
  - Pairing rule: Q: "We used PLINK (1.90b3)31 to calculate LD r2 between each liver eQTL lead variant and any GWAS
    lead variants within 500 kb (LD reference: 40K EUR UKBB)."
  - GWAS locus definition: Q: "We defined a locus as 500 kb surrounding a lead variant using swiss (v.1.1.1, see web
    resources); if two lead variants were within 1 Mb, we clumped those loci and defined the locus as 500 kb before
    the first lead variant through 500 kb after the last lead variant."
  - eQTL cis window: Q: "We defined cis-eQTL variants flanking 1 Mb of the gene's transcription start site (TSS)."
  - **The exact variant set passed to each coloc run is not stated.** It could be the eQTL cis window, the GWAS
    locus, or their overlap; the paper does not say.
- **Which pairs were tested:**
  - Only eQTL-signal × GWAS-signal pairs with lead-variant LD r2 >= 0.5. Q: "For all eQTL-GWAS signal pairs for which
    LD r2 ≥ 0.5 between the lead variants, we ran coloc (5.1.0.1)".
  - eQTL signals: all 9,013 APEX signals (p <= 1e-5; FDR 5% approximately equal to p 1e-5).
  - GWAS signals: the "reported" lead variants of each GWAS. For GLGC, CRP and the UK Biobank traits the authors
    first ran cojo-slct, because those studies report no conditionally distinct signals. Q: "For traits that did not
    report conditionally distinct signals (GLGC,23 CRP,22 and UK Biobank traits), we first identified distinct
    signals using GCTA cojo-slct.10" The cojo-slct p-value threshold and other settings are **not stated**.
  - Which data set each GWAS signal used:
    - isolated GWAS data where the signal had another signal within 500 kb and was well isolated;
    - marginal data otherwise;
    - excluded if isolation was poor in both.
    Q: "For GWAS signals for which GCTA was required and lead-variant accuracy in the GCTA isolated summary results
    was sufficient (LD r2 ≥ 0.5 between reported and observed lead variants), we performed coloc by using the GCTA
    isolated signal summary results. If the GWAS signal was not within 500 kb of another GWAS signal, or if the
    lead-variant accuracy was <0.5 in the signal-isolated summary results, we performed coloc by using the marginal
    summary results. If lead-variant accuracy was low in both the marginal and isolated summary results, we
    excluded the GWAS signal from tests of colocalization."
  - eQTL single-signal genes use marginal data. Q: "For genes with only one detected signal, APEX single-variant
    eQTL meta-analysis results—termed "marginal" summary results—sufficiently isolated the eQTL signal."
  - Isolation quality: GWAS ">93%" of signals had lead-variant accuracy >= 0.5; eQTL "Apex2R conditional files
    isolated ∼99% of the eQTL signals (Table S3)".
- **Conditioning on each side (who, how, which LD):**
  - GWAS side: GCTA cojo-cond with 40K EUR UKBB as LD reference. Q: "we used GCTA cojo-cond10 to condition on any
    reported lead variant that was within 500 kb of the signal of interest, using 40K EUR UKBB as the LD reference
    panel." Later: "We then used GCTA cojo-cond to obtain isolated summary results, conditioning on all other lead
    variants in the locus." (A clumped locus can be wider than 500 kb, so the two sentences are not quite the same.)
    Q (UKBB subset): "a subset of 40,000 unrelated European-ancestry individuals from the large population-based
    prospective United Kingdom Biobank (40K EUR UKBB)". GCTA version **not stated**.
  - eQTL side: no external LD panel; APEX study-specific covariance matrices. Q: "For genes with multiple detected
    signals, we used Apex2R (see web resources) to isolate each signal by conditioning on the lead variant for all
    signals in the eGene except the target signal (i.e., by conditioning on "all but one" of the signals)." APEX
    "generates cis-eQTL summary statistics and a covariate-adjusted variance-covariance matrix for each study".
- **Inputs given to coloc:** **not stated.** The paper does not say beta/SE vs p-values, N, sdY, MAF, trait type or
  case fraction. I searched the body for "sdY", "case fraction", "varbeta", "standard error", "type". Related facts:
  - eQTL EAF was "averaged ... across the four datasets by using METAL".
  - The Zenodo eQTL files carry beta, SE, EAF and N (field 7).
- **Threshold and extra rules:**
  - Call rule. Q: "We considered a GWAS-eQTL signal pair colocalized if LD r2 ≥ 0.5 and coloc PP.H4 ≥ 0.7."
  - Discard rule. Q: "We discarded colocalization results if the GWAS signal colocalized better with a different eQTL
    signal from the same gene."
  - No H4/(H3+H4) rule.
- **Genome build:** eQTL hg19. Q: "converted all variants to Genome Reference Consortium Human Build 37/hg19". GWAS
  build is not stated (the GWAS Catalog files I checked are GRCh37).
- **Variant matching rules:** not stated.
- **MHC:** not stated (I searched "MHC", "HLA", "major histo", "chr6"; nothing).

### B. coloc on marginal data, the "before" of the before-and-after comparison (Tables S8, S9)

- Q (Methods): "To assess the relative benefit of performing colocalization with isolated signals compared to marginal
  (unconditioned) summary association results, we also ran coloc by using marginal eQTL and marginal GWAS results
  regardless of the presence of other nearby signals. We ran coloc on all signal pairs; however, in marginal results,
  when more than one signal is present, coloc might evaluate a signal pair other than the pair targeted for
  comparison. To reduce the chance that colocalization results corresponded to a different eQTL-GWAS signal pair, we
  discarded colocalization results if LD r2 < 0.1 between the lead GWAS variant and the variant that coloc
  identified as having the largest variant-level PP.H4 value or if the GWAS signal colocalized better with a
  different eQTL signal from the same gene. We compared PP.H4 values by using isolated summary data instead of
  marginal summary data; we considered the PP.H4 values to be different if the absolute value of PP.H4isolated –
  PP.H4marginal was greater than 0.05."
- Same software (coloc 5.1.0.1), same signal-pair list ("all signal pairs", i.e. the LD r2 >= 0.5 pairs of A).
- Same PP.H4 >= 0.7 threshold. This is implied by the comparison; the paper does not restate it for B.
- Priors, region and inputs: not stated, as for A.
- **Extra filter applied only to B:** discard if the variant with the largest SNP.PP.H4 has r2 < 0.1 with the GWAS
  lead. LD for this rule: presumably 40K EUR UKBB, not stated for this step.
- In B, one marginal eQTL dataset is used for every signal of a multi-signal gene. So several "signal pairs" share
  the same marginal coloc data, and the r2 filter assigns the result to a pair. How a single marginal coloc run was
  mapped to two or more signal pairs is **not stated** beyond the quoted rules.

### C. coloc-SuSiE for one trait, vitamin D (Table S10)

- Q (Methods): "We compared the results of our colocalization approach to the SuSiE-coloc pipeline32 for one GWAS
  trait, vitamin D. We input the marginal eQTL summary results and the marginal vitamin D GWAS summary results. We also
  optimized SuSiE parameters to maximize identification of the desired eQTL and GWAS signals.11 Specifically, we set
  the maximum number of causal variants to the number of vitamin D lead variants within 500 kb of the lead GWAS
  variant for the GWAS data, and we set it to the number of signals found in the eGene for the eQTL data. We also
  lowered the minimum absolute correlation between variants in a credible set to 0.1 [...] Finally, we set the
  pruning parameter r2.prune to 0.8 [...] To match signal pairs between our approach and the SuSiE-coloc approach, we
  identified credible sets for which the SuSiE-coloc GWAS lead variant was in LD (r2 ≥ 0.5) with the reported GWAS
  lead variant and the SuSiE-coloc eQTL lead variant was in LD (r2 ≥ 0.5) with the APEX lead variant for the same
  gene. We again defined colocalization as PP.H4 ≥ 0.7."
- LD matrix for SuSiE: UK Biobank. Q: "had a very poor LD match between the LD reference panel (UKBB) and the eQTL
  summary dataset for one signal pair (S value = 0.84)". So UKBB LD was used at least for the eQTL side. Whether it is
  the same 40K subset, and what LD was used for the GWAS side, is not stated.
- coloc-SuSiE priors, coverage and other runsusie settings: not stated beyond the quote.

## 4. Numbers

**Number of coloc tests (pairs run): NOT STATED anywhere in the main text.** I searched "test", "tested" and "pairs".
It should be derivable from Tables S6-S9 if they list every tested pair (unknown, supplement not on disk).

Indications from the text:
- Vitamin D: 53 signal pairs with lead LD r2 >= 0.5, of which 38 colocalised with approach A. That is 72% of tested
  pairs (derived), which shows how strongly the LD >= 0.5 pre-selection enriches for colocalisation.
- GWAS signals per trait (Table 1, only the 24 traits with >= 1 colocalisation): sum 9,146 signals, of which 1,261
  (13.8%) colocalised with at least one eGene (derived sums).
  - The 5 UK Biobank liver-disease traits (alcoholic liver disease, hepatitis, jaundice, NAFLD, other liver diseases)
    are absent from Table 1, so they have 0 colocalisations.
  - Their signal counts are in Table S5. Q: "We analyzed 29 cardiometabolic-trait GWASs that identified between one
    and 941 signals (Tables 1 and S5). Approximately 51% of signals had at least one additional signal within
    500 kb."
- eQTL: 9,013 signals / 6,564 eGenes; 1,514 genes with two signals, 417 with three or more.
  - Text also says 4,640 single-signal vs 1,936 multi-signal genes (sum 6,576 ≠ 6,564; 1,514 + 417 = 1,931): small
    internal inconsistency.
  - 18,322 genes tested; up to 7.9 M variants.

**Analysis A (isolated):**
- Q: "We identified 1,582 GWAS-eQTL colocalizations representing 769 signals in 747 genes (Tables 1, S6 and S7). 276
  of the colocalizations were with non-primary eQTL signals; including non-primary eQTL signals increased the number
  of colocalizations by 21%."
- Abstract: "Non-primary eQTL signals accounted for 17% of all colocalizations" (276/1,582 = 17.4%;
  276/1,306 = 21.1%).
- "of 769 colocalizing eQTL signals, 46% colocalized with two or more traits".

**Analysis B (marginal) and the before-and-after comparison (exact quotes):**
- Abstract: "Isolating signals by conditional analysis prior to coloc resulted in 37% more colocalizations than using
  marginal eQTL and GWAS data, highlighting the importance of signal isolation. Isolating signals also led to stronger
  evidence of colocalization: among 343 eQTL-GWAS signal pairs in multi-signal regions, analyses that isolated the
  signals of interest resulted in higher posterior probability of colocalization for 41% of tests."
- Results: "Using the marginal summary results, we found 474 fewer colocalizations (29.8% of all colocalized signal
  pairs) (Tables S8 and S9). Most colocalizations that were identified from marginal results were also identified
  from the isolated data (1,119/1,164 signal pairs = 96%). Only 45 signal pairs were colocalized from the marginal
  data but not the isolated data, and 12 of these nearly reached the colocalization threshold when the isolated data
  were used (PP.H4 ≥ 0.5). The isolated summary data for 29/45 (64%) had lower lead-variant accuracy than the
  marginal summary results, indicating that a stronger lead-variant accuracy threshold might be advisable".
- Discussion: "When we used marginal summary data instead of the appropriate isolated datasets, we found 474 fewer
  colocalizations (nearly 30%)".

Reading of these numbers (derived, to be confirmed in Tables S8/S9):

| | count | source |
|---|---|---|
| colocalised with marginal data (B) | 1,164 | stated |
| colocalised in both | 1,119 | stated |
| **lost** by isolating (marginal only) | 45 | stated |
| **gained** by isolating (isolated only) | 474 | stated as "474 fewer" with marginal data |
| colocalised with isolated data in the comparison | 1,119 + 474 = **1,593** | derived |
| net gain | 1,593 − 1,164 = +429 = **+36.9%** of 1,164 ("37% more") | derived |
| "29.8% of all colocalized signal pairs" | 474 / 1,593 = 29.76% | derived |

- Only the 1,593 reading makes both percentages work. 474/1,582 = 30.0% and (1,582 − 1,164)/1,164 = 35.9% do not match
  the stated 29.8% and 37%.
- So the comparison seems to use **1,593** isolated colocalisations, 11 more than the headline 1,582 (perhaps before
  the "colocalized better with a different eQTL signal" discard, or a different filter; **not stated**).
- "474 fewer" is the gross number of pairs gained by isolation, not the net difference (net = 429).

PP.H4 comparison (343 pairs):
- Q: "we required PP.H4 to be ≥0.7 by using the isolated data, the marginal data, or both, and LD r2 to be ≥0.9
  between the eQTL and GWAS lead variants. Among the 343 signal pairs that met these criteria [...] 140 signal pairs
  (41%) had a higher PP.H4 value when we used isolated data, nine pairs (<3%) had a higher PP.H4 value when we used
  marginal data, and the remaining 57% showed little to no difference in PP.H4 (Figure 3A)."
- The Figure 3 legend adds "and for which isolated conditional files were generated for the GWAS data" (i.e. GWAS
  signal in a multi-signal locus).
- Example: PELO signal 1 × CRP signal 1, isolated PP.H4 = 0.99 vs marginal 0.05 (lead r2 = 0.97).

**Analysis C (coloc-SuSiE, vitamin D):**
- Q: "We evaluated the 53 vitamin-D-and-eQTL signal pairs with LD r2 ≥ 0.5 between the lead variants of the isolated
  signals. After careful selection of parameters to optimize performance (see subjects and methods), SuSiE-coloc
  identified 28 colocalizations, whereas our approach identified 38. Despite careful parameter selection, SuSiE could
  not identify any eQTL signal for six signal pairs, could not fine-map the correct eQTL signal for seven signal
  pairs, could not fine-map the correct GWAS signal for three signal pairs, and had a very poor LD match [...] for one
  signal pair (S value = 0.84) [...] (Table S10). SuSiE-coloc thus failed to identify ten colocalizations detected by
  our approach. For the remaining 33 signal pairs, the findings were concordant, and differences in PP.H4 values
  were ≤0.01 for 29/36 (81%) colocalized pairs (Figure S6). Implementing SuSiE into the colocalization pipeline did
  not strengthen confidence in colocalizations overall, and it prevented detection of 26% of colocalizations
  originally identified between liver eQTL and vitamin D signals."
- The counts do not quite add up. 6 + 7 + 3 + 1 = 17 problem pairs, and 53 − 17 = 36, not 33. 10/38 = 26.3% matches
  "26%". Check Table S10.
- Whether SuSiE-coloc found any colocalisation that their approach missed: not stated.

**Totals for other parts (not coloc):**
- caQTL-eQTL "colocalisations" by LD r2 >= 0.9: 391 (358 eGenes).
- eQTL-caQTL-GWAS trios: 60.
- MRLocus: 4 genes.

## 5. Did the authors already go beyond one variant?

**Yes. The main analysis is itself a conditional ("signal isolation") coloc, close in spirit to PWCoCo:**
- GWAS conditioned with GCTA-COJO cojo-cond using 40K EUR UKBB LD;
- eQTL conditioned in-sample with APEX/Apex2R;
- coloc run on each isolated signal pair.

It differs from PWCoCo in these ways:
- pairs are pre-selected by lead-variant LD r2 >= 0.5;
- signals come from published lead lists (cojo-slct only for GLGC, CRP and UKB), not from COJO on both sides;
- eQTL conditioning is in-sample, not with an external panel;
- poorly isolated GWAS signals fall back to marginal data;
- there are discard rules.

They also report the marginal coloc counterpart (B) and a coloc-SuSiE comparison (C, vitamin D only). Results are in
field 4: +474 / −45 pairs (net +429, "37% more"); higher PP.H4 for 41% of 343 high-LD pairs; coloc-SuSiE 28 vs 38 for
vitamin D.

Sentences on the one-variant limit, and why they chose conditioning over SuSiE:
- Q: "in marginal results, when more than one signal is present, coloc might evaluate a signal pair other than the
  pair targeted for comparison."
- Q: "Together, these findings underscore the necessity of using conditional analyses to isolate signals to
  comprehensively assess colocalization."
- Q: "Although true colocalization status cannot be ascertained in these comparisons, these results indicate that
  isolating even primary signals of multi-signal loci prior to colocalization analyses typically improved
  colocalization scores."
- Q (Discussion): "The marginal datasets only resulted in higher colocalization values for primary signals in which
  the isolated dataset did not accurately capture the target signal; therefore, we recommend using conditional data
  unless it fails to isolate the signal sufficiently. We measured the quality of signal isolation via lead-variant
  accuracy. Although our moderate threshold of LD r2 ≥ 0.5 provided a guide, a more rigorous threshold might be
  beneficial."
- Q (Discussion): "Incorporating SuSiE into the coloc pipeline has proven powerful for single-study analyses with
  internal LD reference panels;32 however, this might not be the optimal approach for every GWAS-eQTL colocalization
  analysis. SuSiE was initially developed as a fine-mapping program and might perform signal identification
  imperfectly in meta-analysis summary data,56,57 particularly when only external LD reference panels are
  available,56 when sample size varies across genetic variants,11 and when signals are relatively weak.32 By
  contrast, GCTA has been widely used with meta-analysis results to identify and isolate signals independent of
  fine-mapping [...] Additionally, even in single-study datasets, the coloc authors demonstrated that signal isolation
  through approximate conditional analysis will often result in better or approximately equivalent posterior
  probability of colocalization than SuSiE unless both datasets contain multiple signals.32"
- Q: "Because nearly a third of our lead variants have 1 × 10−5 ≥ p ≥ 5 × 10−8, SuSiE might not be optimally powered
  to detect all of our signals."
- Q: "Furthermore, our GWAS datasets were exclusively from meta-analyses with variable sample sizes across variants
  and no internal LD reference panel.56 For all these reasons, we opted to isolate GWAS signals by using GCTA rather
  than SuSiE."
- Q (Introduction, on COJO/SuSiE LD needs): "both methods require that the LD reference panel be large and very
  closely match the ancestry of the meta-analysis participants."

## 6. GWAS side

The paper gives references, not accessions. The accessions below are candidates I found in the GWAS Catalog (REST
API v2, by PubMed ID, title confirmed) and on consortium pages. **Which exact file or version the authors used is
not stated** unless noted.

"Header verified" means I read the header plus 2 data lines over HTTPS from ftp.ebi.ac.uk on 2026-12-18. All
GWAS Catalog files are buildGRCh37.

| Trait(s) | Ref / source | N, ancestry (GWAS Catalog) | Candidate location | Columns (verified?) |
|---|---|---|---|---|
| ALT, ALP, GGT | Pazoki 2021 Nat Commun (ref 21) | ~437k European (UK Biobank only) | GCST90013405 (ALT), GCST90013406 (ALP), GCST90013407 (GGT) | ALT header verified: chr, pos, p, other_allele, effect_allele, EAF, beta, SE, variant_id (NA in first rows). **No N column.** |
| CRP | Said 2022 Nat Commun (ref 22) | 575,531 European (UKB + CHARGE) | GCST90029070 | Verified: variant_id, chr, pos, EA, OA, beta, SE, p. **No EAF, no N.** |
| LDL, HDL, nonHDL, TC, logTG | GLGC, Graham 2021 Nature (ref 23); paper: "we used the European-ancestry summary data and lead variants" | 1,320,016 European (many countries incl. Finland, Iceland, UK) | HDL GCST90239652, LDL …658, TG …664, nonHDL …670, TC …676 | LDL verified (both the GWAS Catalog tsv and the original `LDL_INV_EUR_HRC_1KGP3_others_ALL.meta.singlevar.results.gz`): rsID, chr, POS_b37, REF, ALT, N, N_studies, pooled ALT AF, beta, SE, p. Per-variant N varies. |
| Vitamin D | Revez 2020 Nat Commun (ref 24); title "143 loci", Table 1: 143 signals | 417,580 European (UKB) | 9 studies; e.g. GCST90000614 (standard). Which one used: not stated | GCST90000614 verified: chr, pos, rsid, EA, OA, n, EAF, beta, SE, p. |
| FI, FG, 2hGlu, HbA1c | MAGIC, Chen 2021 Nat Genet (ref 25); European-ancestry data used | FG 200,622; FI 151,013; 2hGlu 63,396; HbA1c 146,806 (European) | GCST90002232 (FG), …238 (FI), …227 (2hGlu), …244 (HbA1c) | FG verified: chr, pos, EA, OA, **EAF = NA**, beta, SE, p, sample_size. BMI adjustment of FI/FG not stated. |
| CAD | Aragam 2022 Nat Genet (ref 26) | EUR 181,522 cases / 984,168 controls (incl. deCODE, HUNT, UKB, CARDIoGRAMplusC4D); multi-ancestry version also exists | GCST90132314 (EUR) or GCST90132315 (multi-ancestry); **which one: not stated** | GCST90132314 verified: p, chr, pos, EA, OA, EAF, OR, beta, SE, …, cases, effective_cases, n (n varies per variant). |
| T2D | Mahajan 2018 Nat Genet (ref 27), DIAMANTE European | 74,124 cases / 824,006 controls | GWAS Catalog GCST009379 has **no full sumstats**. DIAGRAM downloads page lists "T2D GWAS meta-analysis - Unadjusted for BMI" (~347 MB zip) and "Adjusted for BMI" (~314 MB), behind a click-through "I agree" box. BMI-adjusted or not: **not stated** | Not verified (readme PDF not opened; I did not click the agreement). |
| SBP, DBP, PP | Evangelou 2018 Nat Genet (ref 28) | 757,601 European (UKB + ICBP) | GCST006624 (SBP), GCST006630 (DBP), GCST006629 (PP) | SBP verified: MarkerName (chr:pos:SNP, **no rsID**), Allele1, Allele2, Freq1, Effect, StdErr, P, TotalSampleSize, N_effective. |
| BMI | Yengo 2018 HMG (ref 29), GIANT + UKB | ~700k European | GCST006900 (`Meta-analysis_Locke_et_al+UKBiobank_2018_UPDATED.txt.gz`) | Verified: CHR, POS, SNP, Tested_Allele, Other_Allele, Freq_Tested_Allele_in_HRS, BETA, SE, P, N. |
| WHR, WHRadjBMI | Pulit 2019 HMG (ref 30), GIANT + UKB | 697,734 / 694,649 European | GCST008996 (WHR), GCST008999 (WHRadjBMI) | WHR verified: SNP (rs:A1:A2), Allele1, Allele2, Freq1, FreqSE, MinFreq, MaxFreq, Effect, StdErr, P-value, Direction. **No N column.** |
| WC, HC, alcoholic liver disease, self-reported hepatitis, self-reported jaundice, NAFLD, other diseases of the liver | UK Biobank, Neale lab ("see web resources") | N and ancestry: not stated in the paper | http://www.nealelab.is/uk-biobank/ (opens; round 1 2017 and round 2 2018 manifests as Google spreadsheets). **Round not stated.** | Not verified (manifest not opened). Liver-disease traits are binary; case counts not stated. |

- Case fractions for CAD, T2D and the UKB disease traits: not stated in the paper.
- How coloc was told the trait type: not stated.

## 7. Molecular side

- **Type:** cis-eQTL, liver, microarray expression. Meta-analysis of four datasets described in Etheridge 2020 Clin
  Pharmacol Ther (ref 13; Table S1).
- **Cohorts:** Q: "The liver samples came from living and deceased donors of European ancestry". Studies of "145, 161,
  322, and 555 unique individuals, for a maximum total sample size of 1,183". Cohort names (from the Zenodo
  description, not from the paper): 1 = Germany (145), 2 = Schadt (555), 3 = Merck (322), 4 = BLP (161).
- **Processing:**
  - genotypes re-imputed to 1000 Genomes phase 3; hg19; MAF >= 0.01, R2 >= 0.3, autosomes only;
  - covariates: sex, age, genotype PCs, PEER factors;
  - cis window ±1 Mb of the TSS;
  - genes needed >= 2 studies; 18,322 genes; up to 7.9 M variants;
  - APEX models only variants present in all studies that measured the gene (Discussion);
  - per-variant N varies (up to 1,183).
- **Signals:** 9,013 conditionally distinct signals in 6,564 eGenes (forward-backward stepwise, p <= 1e-5, lead
  r2 < 0.7 between signals). Lists are in Tables S2/S3 (not on disk).
- **Public summary statistics, verified as listed (not downloaded):**
  - Zenodo record **10.5281/zenodo.20433104** (v2, CC BY 4.0, open). Title = the paper's title. Publication date
    5 Sep 2024; record metadata created/modified 28 May 2026. Description: "These files contain the data described in
    Broadaway (2024), AJHG, PMID: 39173627."
  - Files:
    - `Liver_eQTL_Meta_Marginal_20240530.tar.gz`, 2.0 GB. Per the record description: "all results", by chromosome;
      columns Entrez ID, variant, chromosome, position (hg19), non-effect and effect allele, EAF, beta, SE, p, sample
      size, studies, gene symbol, Ensembl ID, gene biotype.
    - `Liver_eQTL_Meta_Isolated_20240530.tar.gz`, 637.9 MB (the description says ~609 MB). Conditional (Apex2R)
      statistics per signal, plus a lead-variant column. **Only genes with more than one signal**; for single-signal
      genes use the marginal file.
  - Version 2 restores "a small number of signals from 5 genes" dropped from v1 and matches the lab-website format.
  - The Mohlke lab data page https://mohlke.web.unc.edu/data/ (opened via WebFetch; plain curl got 403) lists
    "Signal-based liver eQTL meta-analysis (Broadaway et al. AJHG 2024)". The dataset sub-page itself returned HTTP 403
    to automated access (three URLs tried), so its file list was not read.
- **All tested variants or only significant ones?** The record says the marginal file holds "all results" with N and
  EAF per variant, which suggests full cis summary statistics. **I did not open the archive** (2 GB; Zenodo's API
  refused curl with 403). Whether all 18,322 genes or only the 6,564 eGenes are included is also unverified.
- **Not public:** the per-study APEX covariance matrices and individual-level data. So the eQTL conditioning cannot be
  redone in-sample; only their isolated files can be used, or conditioning with an external panel.
- Other molecular data are not used in coloc: GTEx v8 liver (comparison only), liver caQTL (Currin 2021, 20 samples;
  LD r2 >= 0.9 only), HepG2 MPRA (GSE75661).

## 8. INTERVAL

- **No data set from INTERVAL is named.** "INTERVAL" does not occur in the paper.
- LD reference for conditioning, pairing and lead-variant accuracy: "40K EUR UKBB".
- Whether any consortium GWAS (CHARGE CRP, GLGC, MAGIC, CAD) includes INTERVAL participants: not stated in this paper
  and not checked.

## 9. LD fit

- **GWAS side:** very good to good.
  - Pazoki liver enzymes, Revez vitamin D and the Neale UKB traits are UK Biobank only.
  - CRP, BP, BMI and WHR are dominated by UK Biobank.
  - GLGC (EUR), MAGIC (EUR) and CAD (EUR) are mixed north-west European, including Finnish (GLGC) and Icelandic
    (deCODE in CAD, Iceland in GLGC/MAGIC) cohorts: good.
  - The authors already used a 40K UK Biobank European panel for conditioning, so an English blood-donor panel is a
    like-for-like substitute.
- **eQTL side:** good on ancestry (European donors from German and probably US cohorts; country of the US cohorts is
  not stated in the paper). It is the **worst-fitting data set for conditioning with an external panel**:
  - small N (1,183);
  - meta-analysis of 4 microarray studies on different arrays with re-imputation and per-variant varying N;
  - APEX keeps only variants present in all studies.
  - The authors avoided external LD here by using in-sample covariance. Their one coloc-SuSiE failure from LD mismatch
    was on the eQTL side ("S value = 0.84" against UKBB).
- Worst-fitting data set: **the liver eQTL meta-analysis** (for COJO with external LD). Among GWAS, CAD
  (if the multi-ancestry version was used; not stated) or GLGC/MAGIC (mixed European).

## 10. Published results we could compare against

**Supplement not on disk, so rows and columns could not be counted.** The supplement is `mmc2.xlsx` ("Tables
S1–S16", 3.2 MB); also `mmc1.pdf` (Figures S1-S9, 4.2 MB) and `mmc3.pdf` (article plus supplement, 7.4 MB).

Tables a person needs to download, with their role as cited in the main text:
- **Table S5**: the 29 GWAS, their signal counts and reported/COJO lead variants (and probably lead-variant accuracy).
  Cited with Table 1.
- **Table S6** and **Table S7**: the 1,582 colocalisations from analysis A. S7 holds per-pair PP.H4 (cited for
  ALDH1A2 "PP.H4 ≥ 0.86", ILRUN, HSPA4). Whether S6/S7 list every tested pair or only colocalised pairs is
  **unknown**; the text cites them only for colocalisations.
- **Table S8** and **Table S9**: the marginal vs isolated comparison (B). S9 includes lead-variant accuracy for the
  45 marginal-only pairs. Whether all tested pairs and PP.H0-H4 of both runs are listed: unknown.
- **Table S10**: coloc-SuSiE vs their approach for the 53 vitamin-D pairs.
- **Tables S2, S3**: the 9,013 eQTL signals and lead variants (S3: isolation accuracy). Needed to rebuild the pair
  list.
- **Table S1**: cohort details. Tables S11-S12 (allelic heterogeneity, MRLocus) and S13-S14 (caQTL, trios) are
  secondary.

Figures: Figure 3A (343-pair PP.H4 scatter) and Figure S6 (SuSiE vs isolated PP.H4) are in mmc1.pdf.

Without the tables, the published numbers we can compare against are the text numbers in field 4:
1,582 / 769 / 747; 1,164 marginal; 1,119 shared; 45 lost; 474 gained; 343 pairs (140 / 9 / 194); vitamin D 53 / 38
/ 28; Table 1 per-trait counts.

## 11. Code

- **Analysis code: not public.** The paper's availability statement covers data only. Q: "The datasets generated
  during this study are available at https://mohlke.web.unc.edu/data/."
- GitHub searches found no repository for this analysis: queries "broadaway liver eqtl", "apex2r coloc", "liver eqtl
  meta-analysis coloc apex2r", "liver eqtl gcta coloc mohlke"; a GitHub user `kabroadaway` exists (not confirmed to be the author) with no public repositories;
  no Mohlke-lab organisation found.
- Tools cited are public:
  - APEX https://github.com/lin-lab/apex (last push 2023-07-21). `src/R` contains Apex2R.r, cond_p.R, run_cond_p.R,
    example scripts.
  - swiss https://github.com/statgen/swiss
  - GCTA-COJO.
- The coloc step itself (coloc call, priors, regions, filters) is not public.

## 12. What a rerun would need, step by step

1. Get `mmc2.xlsx` (3.2 MB) from the journal or PMC by hand. It was not fetchable automatically: PMC returned a small
   HTML page; cell.com returned 403. From it, extract:
   - eQTL signal leads (S2/S3);
   - GWAS signal leads per trait (S5);
   - the colocalised pairs (S6/S7) and the marginal comparison (S8/S9).
   Check first whether S6-S9 list every tested pair; this decides whether losses can be counted.
2. eQTL: Zenodo 10.5281/zenodo.20433104, marginal 2.0 GB + isolated 0.64 GB (hg19; beta, SE, EAF, N per variant per
   the record).
3. GWAS: download each data set (sizes not checked, roughly 0.3-1.5 GB each):
   - 21 files from the GWAS Catalog: ALT/ALP/GGT, CRP, 5 GLGC EUR, vitamin D, 4 MAGIC EUR, CAD, SBP/DBP/PP, BMI,
     WHR, WHRadjBMI;
   - T2D from DIAGRAM (click-through agreement; BMI-adjusted or not: to be decided);
   - 7 Neale-lab UKB traits (round to be decided; the 5 liver-disease traits gave no colocalisation and can be
     dropped).
4. Harmonise:
   - All GRCh37; BP files have chr:pos IDs without rsIDs; WHR uses rs:A1:A2 IDs.
   - Missing EAF: CRP, MAGIC. Take EAF from the LD panel; COJO needs it.
   - Missing N: Pazoki, CRP, Pulit. Use the study N from the GWAS Catalog.
   - Variable N: GLGC, CAD, eQTL.
   - Case fraction for CAD, T2D, UKB binary traits.
   - Allele coding differs (lower-case alleles in BP/WHR/CAD).
5. Rebuild the pair list: eQTL leads × GWAS leads within 500 kb with LD r2 >= 0.5. They used 40K EUR UKBB; with
   INTERVAL a few pairs near 0.5 will change. For GLGC/CRP/UKB, their cojo-slct signal lists come from S5; the slct
   settings are not stated.
6. Reproduce B (marginal coloc on those pairs). Priors, region and input type are not stated, so try coloc.abf
   defaults first, with the eQTL cis window ∩ GWAS locus as region. Apply PP.H4 >= 0.7, the r2 < 0.1 top-variant rule
   and the "better with another eQTL signal of the same gene" rule. Target: 1,164.
7. Reproduce A with their isolated eQTL files plus our COJO-isolated GWAS. Target: about 1,582/1,593.
8. Run PWCoCo with INTERVAL LD on both sides and count gained and lost pairs against B (and against A).
   The eQTL-side COJO with external LD on a 4-study microarray meta-analysis (N ≤ 1,183) is the risky step.
   Their APEX-isolated files give an in-sample check of our conditioned eQTL statistics.
- No application or login is needed for any of the data, except the T2D click-through agreement.
- The lab's dataset page blocks automated access but Zenodo mirrors it.

## 13. Verdict for our purpose

**good** (provisional until Tables S5-S10 are checked).

For:
1. The paper publishes exactly our before-and-after design on the same signal pairs: marginal coloc 1,164 vs
   conditionally isolated coloc ~1,593. Gains (474) and losses (45) are reported, plus a PP.H4 comparison (343 pairs)
   and a coloc-SuSiE comparison (vitamin D, 28 vs 38). It gives a published reference point for "how many more with
   conditioning" (+37%).
2. Both sides are public:
   - full marginal eQTL summary statistics and per-signal Apex2R-isolated files on Zenodo (CC BY, hg19, beta/SE/EAF/N
     per the record);
   - all 29 GWAS public: 21 have full summary statistics in the GWAS Catalog (headers of 9 representative files read:
     ALT, CRP, LDL, vitamin D, FG, CAD, SBP, BMI, WHR); T2D via DIAGRAM click-through; 7 UKB traits via Neale lab.
3. The ancestry fits INTERVAL well. Most GWAS are UK Biobank or UKB-dominated, and the authors themselves used a 40K
   UK Biobank European panel for conditioning, so swapping in INTERVAL is close to like-for-like.

Against:
1. **The number of tests is not stated, and pairs were pre-selected on lead-variant LD r2 >= 0.5.**
   - Only pairs that already share a lead variant are tested; for vitamin D 38/53 = 72% colocalise.
   - Gains from conditioning are thus measured within an enriched set. Pairs whose marginal leads differ are only
     included if conditional signal leads match.
   - A PWCoCo run over all signal pairs in a region would test a different, larger set.
2. Key coloc settings are not stated: priors, region passed to coloc, inputs (beta/SE vs p, N, sdY, case fraction),
   MHC handling, cojo-slct thresholds. Several bespoke rules shape the counts:
   - lead-variant-accuracy fallback to marginal data;
   - the r2 < 0.1 top-variant discard (marginal run only);
   - the "colocalised better with another eQTL signal" discard.
   Exact reproduction of 1,164 / 1,582 will need trial and error. The text numbers are also slightly inconsistent
   (1,582 vs the implied 1,593; 33 vs 36 SuSiE pairs).
3. **Supplement not on disk.** It is unknown whether S6-S9 list every tested pair with full PP.H0-H4 for both runs, or
   only colocalised pairs. If only hits are listed, per-pair losses cannot be audited beyond the stated 45.
   Other weaknesses:
   - The eQTL side is a small (N = 1,183), microarray, multi-study meta-analysis with variable N. COJO with an
     external panel there is fragile; the authors used in-sample APEX covariance, which we cannot redo.
   - Scale is moderate: ~1.6k colocalisations, 29 traits, only 343 pairs in multi-signal GWAS loci.

What could make the comparison unfair or uninteresting:
- the LD-r2 pre-selection, which makes almost all tested pairs colocalise already;
- different conditioning engines on the eQTL side (APEX in-sample vs COJO + INTERVAL);
- if S6-S9 list only hits, the published "lost" count (45) cannot be checked pair by pair.

## 14. What I could not check

- **Supplementary files are not on disk.** Both `data/suppl/P1997` and `data/suppl_text/P1997` are missing. I did not
  download them, following the brief to work from the full text.
  - A HEAD request to PMC's `mmc2.xlsx` returned a 1,817-byte HTML page instead of the file (probably a bot check);
    cell.com returned 403.
  - So I could not count rows or columns, check whether every tested pair is listed, read Table S5 (GWAS signal counts
    for the 5 liver-disease traits; which VitD/CAD/T2D/UKB versions), or check Table S10 (the 33 vs 36 discrepancy).
  - Needed: mmc2.xlsx (Tables S1-S16); optionally mmc1.pdf (Figures S1-S9, incl. Figure 3A data context and Figure
    S6).
- **Mohlke lab dataset sub-page:** HTTP 403 to WebFetch for `?page_id=1859&preview=true`, `?page_id=1859` and
  `/data/signal-based-liver-eqtl-meta-analysis-broadaway-et-al-ajhg-2024/`. The overview page /data/ opened via
  WebFetch only.
- **Zenodo:** the record page opened via WebFetch; the Zenodo REST API refused curl (403). I did not open the
  tarballs, so the column list comes from the record description, not from the files. Also unverified: "all
  variants" and which genes are included.
- **Unverified GWAS details:** T2D DIAGRAM file columns (readme PDF not opened; agreement not clicked); Neale-lab
  manifest (round, N, columns); which of several versions the authors used for vitamin D, CAD, T2D and FI/FG.
- Things the paper does not state (searched the full body text): coloc priors, coloc function, region per test,
  coloc inputs, MHC handling, GCTA version and cojo-slct settings, total number of tests. The DOI landing page
  (linkinghub.elsevier.com) was not read.
- No text in the paper or on the web pages read like instructions to me.

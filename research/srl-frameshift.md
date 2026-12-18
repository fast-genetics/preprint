# The SRL frameshift (Claude Conjecture 281): what the public data hold, and what to do next

*Written by Claude Fable 5.2 on 18 December 2026 for
[issue 113](https://github.com/fast-genetics/skills/issues/113). Not checked by a person.
Every number is in a table of [`results/srl/`](../results/srl/) and each table is made by a script there.
What was read: the conjecture's page in full; the data availability statements of the papers named
below; the summary statistics themselves at the variant. The papers were not read in full.*

This note is the handover for whoever continues the work, in a session that has the private data.
It holds stage 1 of the plan in issue 113 (set up, and find the public data). Nothing private is in it.

## In short

1. **The variant is where the conjecture says it is, and as common.**
   17,298 of 75,984 people in gnomAD carry two broken copies (22.8%).
   Table: [`frequency_by_ancestry.tsv`](../results/srl/frequency_by_ancestry.tsv).
2. **One neighbour cannot be told apart from it in any ancestry.**
   rs9924822 is linked to the frameshift at r² of 0.99 or more in all four groups of 1000 Genomes.
   In the African group every other neighbour falls to about 0.6 to 0.7, except rs9922726.
   Table: [`neighbours.tsv`](../results/srl/neighbours.tsv).
3. **The frameshift is in the large open heart-rate files, and the signal there is strong.**
   It is missing from the blood pressure and cardiomyopathy files, where rs9924822 stands in for it.
   Table: [`variant_in_sources.tsv`](../results/srl/variant_in_sources.tsv).
4. **The QRS study that the conjecture rests on has no public summary statistics.**
5. **Blood cannot be used to measure `SRL` RNA.** The gene is close to silent in whole blood.
6. **The ways of measuring the protein do not agree.**
   Mass spectrometry of a peptide that only the long form has shows clearly less of it with the broken allele.
   The SomaScan aptamer shows nothing, or slightly more.
   Table: [`protein_across_platforms.tsv`](../results/srl/protein_across_platforms.tsv).

## The variant and how effects are written

rs58255304, chromosome 16 position 4,206,754 on GRCh38, reference `TC`, alternate `T`.
The reference allele is the broken one: its extra base shifts the reading frame of the long form.
The alternate allele, a deletion of one base, is intact and looks ancestral.
**Every effect in `results/srl/` is given per copy of the broken (reference) allele.**
Most files give the effect of the alternate allele, so the sign is flipped when they are read.
At rs9924822 the allele that travels with the broken allele is `T`.
Table: [`variant.tsv`](../results/srl/variant.tsv).

Annotation tools call the frameshift and its neighbours "intron variants".
They are labelled against the short form of the gene, in which this exon is not used.

## What is open, and what is not

The full list, with addresses, is [`data_sources.tsv`](../results/srl/data_sources.tsv).
`modal_fetch_public.py` copies the open files to a Modal volume and writes their checksums. It has not been run.

**Open and usable**
- Heart rate (mean, maximum, pulse), three files of about 400,000 people each.
- Hypertrophic cardiomyopathy (multi-trait analysis), blood pressure, heart failure, atrial fibrillation, heart MRI measures, PR interval, heart rate during and after exercise.
- QRS duration in two smaller studies (about 31,000 Europeans, about 17,000 non-Europeans).
- GTEx expression and splicing in left ventricle, atrial appendage and skeletal muscle, from the eQTL Catalogue. Only the region around `SRL` is read; the whole files are tens of gigabytes.
- The protein: mass spectrometry in plasma (Suhre 2025), SomaScan in plasma (FinnGen; Yang 2025, two ancestries) and in cerebrospinal fluid (Western 2024), and mass spectrometry in atrial tissue of 75 people (Assum 2022).

**Not open**
- **QRS duration, Young 2022.** The paper says the files will be in the GWAS Catalog. None of its 24 entries has one, and no other host was found. Ask the authors.
- **deCODE SomaScan** (35,559 people, aptamer 10940_25): open after a registration form that a person fills in.
- **Fenland SomaScan** (10,708 people): on a site that could not be opened from the session that wrote this.

**Open, but `SRL` is not in it**
- The published INTERVAL blood RNA results (Tokolyi 2025): `SRL` is not among the tested genes of the eQTL Catalogue release. Its median expression in GTEx whole blood is about 0.06 TPM, against 169 in left ventricle and 236 in skeletal muscle (looked up by a helper, not in a table here).
- The published INTERVAL protein results (Sun 2018): sarcalumenin is not among the 3,283 proteins.
- UK Biobank Olink: `SRL` is not on the panel.

## The protein across platforms

The table gives three variants in each open study.
- **Mass spectrometry in plasma** measures peptides at residues 54 to 74. Only the long form has them, and they lie before the frameshift. The study files the protein under the accession I3L4D6, so a search for Q86TD4 or "sarcalumenin" misses it.
- **SomaScan** has one aptamer for sarcalumenin, 10940-25. No source was found that says which part of the protein it binds.
- The two disagree at the frameshift, and also at rs11640587, the lead variant that deCODE reports for the protein.

One reading, not tested: the mass spectrometry peptide follows the long form, and the aptamer follows mostly the short form or the total.
If so, only the mass spectrometry result is a measure of what the conjecture is about.
For the instruments this means that "the protein" is two different exposures, and they must not be pooled.

## What this changes in the plan

- **Heart rate can carry the main analysis.** QRS enters through the published effect at the lead variant until the full file is obtained.
- **Expression and splicing instruments come from GTEx heart and muscle,** not from blood.
- **Blood pressure needs care.** The broken allele goes with slightly higher blood pressure, below the genome-wide threshold. Open question 1 of the conjecture asks about the heart under strain, and blood pressure is the strain.
- **rs9924822 cannot be removed by genetics.** Other ancestries can clear the other neighbours. Telling the frameshift from this one needs an experiment.

## To do when the private data are at hand

1. **Find the data.** Public: run `modal_fetch_public.py`, or copy the same files by hand from `data_sources.tsv`. Private: the deCODE file for aptamer 10940_25; whether INTERVAL has a SomaScan panel with that aptamer; which heart measures INTERVAL has; whether sequencing calls the frameshift directly.
2. Stage 2 of issue 113: fine-mapping and colocalisation, with a reference panel for the public files and the cohort's own LD for its own.
3. Stage 3: the instruments, shown to a person before any Mendelian randomisation is run.
4. Scripts written for private data stay out of this repository. Only aggregate results that the data access agreement allows come here, marked as private.

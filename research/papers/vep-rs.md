# vep-rs (Porter and Borkowski 2026): a Rust port of Ensembl VEP checked against the original at population scale

## 1. Header

- **Reference.** Porter M, Borkowski R. *vep-rs: high-throughput Rust variant annotation with
  population-scale concordance to Ensembl VEP.* bioRxiv, posted 28 September 2026.
  [doi:10.64898/2026.09.22.753614](https://doi.org/10.64898/2026.09.22.753614) (p. 1). Laid out
  for *Bioinformatics* ("Subject section: Genome analysis"; "Supplementary data are available at
  Bioinformatics online", p. 1).
- **Software.** [github.com/natera-open-source/vep-rs](https://github.com/natera-open-source/vep-rs),
  Apache-2.0. The paper measures release v0.1.0, archived at
  [doi:10.5281/zenodo.22837897](https://doi.org/10.5281/zenodo.22837897) (p. 1, p. 6). The
  repository snapshot read here is the main branch at v1.1.0, released 2 December 2026, which is
  now scored against Ensembl VEP 116.3 rather than the paper's 115.2 (repo, CITATION.cff;
  README). All-versions DOI [10.5281/zenodo.22837896](https://doi.org/10.5281/zenodo.22837896)
  (repo, docs/project/citing.md).
- **Licence of the preprint.** CC-BY 4.0 (p. 1 banner). **Not peer reviewed** (p. 1 banner: "not
  certified by peer review").
- **Authors and affiliation.** Two authors, both at Real-World Data Engineering, Natera, Inc.,
  Austin, Texas (p. 1). Natera holds the copyright and sells clinical sequencing assays (p. 6).
- **Read by:** Claude Opus 5.5, 16 December 2026. **Read in full:** all 8 pages of the main paper
  and all 20 pages of the supplement (every page image and every page's text; page 7 also
  enlarged). From the repository, read in full: README.md, docs/index.md,
  docs/published-figures.md, the four pages in docs/benchmarks/ (current-release, method,
  provenance, plugins), docs/concordance-provenance/116.2-divergence-classes.md (the only page in
  that folder), docs/project/citing.md and versioning.md, CONTRIBUTING.md, CITATION.cff,
  .zenodo.json, NOTICE, the agent guide (AGENTS.md, which CLAUDE.md loads) and the five files of
  the agent skills (described, not followed), manuscript/data/README.md, every small CSV in
  manuscript/data/ and its subfolder, manuscript/figures/generate_figures.py, MANIFEST.txt and
  requirements.txt; the two figure images and docs/assets/comparison.png were looked at.
  **Read in part:** the three large CSVs (wall_times.csv, container_start.csv,
  f1_by_consequence_class_by_dataset.csv) and the TSV side files (header, size, and a summary
  computed by our own script, not line by line); our script also recomputed the paper's F1 values
  and speed ratios from the released counts. **Not read:** the rest of the repository
  (docs/intended-divergences.md and its divergence pages, the changelog, release notes, source
  code, scripts, comparator tools, the JSON provenance records), the Zenodo archive, and the
  fastVEP preprint. Nothing was run or built from the repository. **Not checked by a person.**

## 2. In short

vep-rs is a Rust re-implementation of Ensembl VEP, the standard Perl program that says what each
genetic variant does to each gene transcript (its "consequence"), written with Anthropic Claude
models under the direction of its two Natera authors (p. 1, p. 6). Its paper is the closest published
example we know of a single AI-written port shown, at population scale, to give the original's
results: on six public variant sets with 260,638,766 VEP consequence records, vep-rs writes
exactly VEP's rows and agrees on the consequence terms of all but 3,169 of them, an F1 of at least
0.999974 per dataset (p. 1, p. 3; Table S2). The authors document five classes of
difference, four of which they call defects in VEP itself (three traced to its source code). Two of
the five occur on SNPs and indels; with those two set aside, the F1 there rounds to 1.000000 (p. 1,
p. 3-5; Suppl. S2). The comparison is not byte identity: it compares a key of five output fields
per row, says outright that other fields are not certified, and leaves 11 pairs unexplained (p. 3,
p. 6). Speed is 101-284x VEP on ARM and 78.3-192x on x86 in wall time with 16 workers, measured
as medians over 20 separately provisioned cloud machines (p. 5; Table S6). Everything in the
figures and tables comes from released CSV files, and the figures are rebuilt by a script whose
output digests are recorded (Suppl. S3.3, p. 11); we recomputed the headline numbers from those
files and they match. The tests were chosen and run by the authors; there is no hidden test set
and no independent review, and the AI declaration names no model, version or process (p. 6;
Suppl. S3.4). Since the paper, the project has moved to VEP 116.3 and its count of documented
divergence classes has grown from 5 to 19, while the repository's headline now uses the adjusted
F1 (repo, README; docs/published-figures.md). For us it pre-empts "one AI-written port can match
its original at scale" but not "a whole set of ports, each identical bit for bit, with corrections
counted and reviewed by a second model on hidden tests".

## 3. What is claimed, with the evidence and its strength

1. **vep-rs writes exactly VEP's rows on SNPs and indels, and its consequence calls agree on all
   but 3,169 of 260,638,766 records (F1 ≥ 0.999974 on each of six datasets).** (p. 1, p. 3;
   Table S2, Suppl. p. 12.) Evidence: the released counts give equal VEP and vep-rs tuple totals
   per dataset (33,483,881; 91,552,813; 11,075,422; 110,503,269; 3,603,259; 10,420,122) and
   VEP-only counts of 702, 2,382, 7, 77, 0 and 1 (repo, manuscript/data/f1_observations.csv; our
   recomputation). The F1 values recompute exactly. "3,169 differing tuples" therefore means 3,169
   pairs, one tuple on each side (Suppl. p. 7). **Strong** for what is measured; the outputs
   themselves are not released (p. 6), so the counts cannot be checked from raw data.
2. **With the two documented VEP defect shapes that reach SNPs and indels set aside, F1 rounds to
   1.000000 on all six SNP/indel datasets.** (p. 1, p. 3; Table S2.) Evidence: per-dataset exclusion counts 701, 2,372, 3, 77,
   0, 1 (sum 3,154) reproduce the adjusted values (Suppl. p. 8-9). Caveats the authors give: 15
   pairs stay unexplained or unmasked and are charged to vep-rs (Suppl. p. 9); three of the five
   class rules cannot tell a correct term from a wrong one (Suppl. p. 9). The six-decimal printing
   hides the residue: "1.000000" on 1000 Genomes high-coverage hides one differing pair (our
   recomputation: 0.999999904). **Moderate:** the masks were drawn up by the authors after seeing
   the disagreements (p. 4).
3. **29 of the 30 consequence terms with at least 1,000 records exceed F1 0.99; the lowest,
   start_retained_variant at 0.540, is "entirely a VEP defect".** (p. 1, p. 3-4; Table S3,
   Fig. S1.) Evidence: all 1,270 VEP-only start_retained_variant records are of one shape, VEP
   writing both start_lost and start_retained_variant (repo, start_retained_shapes.csv; Suppl.
   p. 13), with the VEP source lines named (Suppl. p. 7). **Strong as counting; the "defect"
   label rests on the authors' reading of VEP code.**
4. **Structural variants: raw F1 0.975395 (GRCh37) and 0.909998 (GRCh38), adjusted 0.998524 and
   0.998031.** (p. 4; Table S4.) The adjustment removes far more vep-rs records than VEP records
   (12,302 against 3,206 on GRCh37; 186,390 against 25,125 on GRCh38), one class is masked on a
   proxy rule, and a conservative symmetric reading gives only 0.984827 and 0.929475 (Suppl.
   p. 8-9). **Weak to moderate.**
5. **VEP release 115 has four defects that vep-rs does not reproduce:** a splice-region term
   overwritten rather than accumulated, start_lost written beside start_retained_variant,
   structural variants annotated against transcripts on another chromosome, and output that
   depends on batch composition and worker count (p. 1, p. 4-5). Evidence: source lines for three
   (Suppl. p. 7-8); for batch dependence, one breakend gives 0 rows alone, 22 in a batch of 82
   and 1,281 with the size limit raised, and the gnomAD-SV chr21 file gives 649, 224 and 50 rows
   at 1, 4 and 16 workers (p. 4). The cross-chromosome mechanism "is not established" (p. 4). The
   paper does not say whether these defects were reported to Ensembl. **Moderate to strong.**
6. **vep-rs is 101-284x faster than VEP on ARM (geometric mean 176x) and 78.3-192x on x86
   (135x), and 5.96-13.9x (ARM) and 4.68-9.28x (x86) faster than fastVEP.** (p. 5; Table S6.)
   Evidence: medians of 20 machines per cell, all observations released; we recomputed 176.3x,
   135.0x, 9.07x and 6.55x from wall_times.csv. **Strong as wall time, but see Section 6**: the
   comparison is wall time with 16 workers, measured in two separate campaigns.
7. **vep-rs separates from fastVEP by 0.030-0.238 in F1** (fastVEP 0.762022-0.969701 on SNP/indel
   sets, 0.133436-0.153626 on SV sets; p. 4, Fig. 1a). The authors themselves show that most of
   the GRCh37 gap comes from fastVEP v0.3.0's loader not loading 79,681 transcripts (p. 4;
   Suppl. p. 5). **Weak as a statement about fastVEP's annotation logic; fair as a statement about
   that version's out-of-the-box result.** fastVEP v0.6.2 now scores 0.992-0.99999 raw, above
   vep-rs on two datasets (repo, docs/benchmarks/current-release.md).
8. **Memory:** vep-rs peaks at 0.62-4.56 GiB; VEP's memory is not given as a comparable figure,
   only single container probes up to 17.7 GiB (p. 5; Suppl. p. 2-3). **Weak as a comparison.**
9. **Output formats match VEP field for field** (default, tab, VCF, JSON) apart from
   installation-specific header values and rows whose consequences differ, checked on a
   1,754-record corpus for tab, VCF and JSON and on all six datasets for the default format (p. 3).
   Eight non-key columns and four Extra keys agree on every shared row (Suppl. p. 2). **Moderate**
   (small corpus for three formats; no counts published for it in what we read).
10. **Every number re-derives from released files** (p. 6; Suppl. S3.3, p. 11). We confirmed this
    for the F1 values, Table S1 counts, speed ratios, the micro-F1 0.999988, memory probes and
    figure digests. One mismatch: the released divergence table no longer matches the
    supplement's class table (Section 5). **Strong, with that exception.**

## 4. Methods in detail

**What was built.** Nine Rust crates: seven in three layers plus two cache tools; a consequence
engine whose type carries all 41 Sequence Ontology terms of VEP's vocabulary, of which vep-rs
writes the 34 transcript-level and intergenic terms; eleven built-in plugins and a loader for plugins as shared libraries;
batches of 5,000 variants processed in parallel with the rayon library (p. 3). The repository
counts 370,570 lines of code and 6,651 tests over the nine crates (repo,
manuscript/data/code_metrics.csv; the paper's text does not cite this file, and it may describe a
later version).

**Use of AI.** One sentence, in the Acknowledgements (p. 6) and again in Suppl. S3.4 (p. 11):
"Anthropic Claude models were used, under author direction, in writing the vep-rs source, its
measurement harness, its comparators, and the figure renderers." S3.4 adds that every table value
is read from the released CSVs, both figures are drawn by script, and the authors checked each
published value against the CSVs (Suppl. p. 11). Not stated anywhere in the paper: which models
or versions, which tool or harness ran them, prompts, how much of the code a person wrote or
read, costs, time, and whether a model drafted the manuscript text. Our reading: the silence on
the text matters, because *Bioinformatics*, whose layout the paper uses, does not accept papers
drafted by language models; we cannot tell from the paper whether its text was.

**How the project directs AI agents now (repository, not the paper).** The repository carries an
agent guide and four skills (described here, not followed):
- The guide states that "Ensembl VEP's behaviour is the specification" (repo, AGENTS.md, opening
  paragraph) and that every matched behaviour is cited as a Perl module and line in the test or
  comment that depends on it (AGENTS.md, "Where the truth lives"). A parity matrix lists every VEP flag, feature, plugin and
  cache field with its target and the tests that prove it; only the maintainers open rows, and an
  agent that finds the target wrong must stop and report a "target decision" (AGENTS.md, "Scope").
- Every difference from VEP is either fixed or entered in an index of intended divergences with a
  page, a reproduction file and the code, tests and comparison rules that implement it; "A
  disagreement outside the index is charged to vep-rs, whichever engine is wrong" (AGENTS.md).
- Skill *fix-a-divergence*: reproduce on one record with the pinned VEP image, trace the
  mechanism in VEP's source, derive the correct row from the record's coordinates rather than
  from either engine, then either fix vep-rs (test first, expected row taken whole from VEP's
  output) or document the VEP defect; "An Ensembl VEP defect is never reproduced to make the rows
  agree" (fix-a-divergence, introduction).
- Skill *close-parity-row*: write the test red first, with the literal whole row from VEP's output,
  "never from the function under test"; a row mask is "a reporting aid, never the gate: the gate
  is every row of every format" (close-parity-row, steps 3-4).
- Skill *performance-change*: "Output never changes for speed": before any timing, every byte of
  every output format must equal the main branch's over every committed test corpus, masking only
  two run-time header stamps; timings are medians of at least five interleaved runs per machine
  with their spread, and a maintainer re-measures on another machine before merge
  (performance-change, steps 3-5).
- Skill *port-a-plugin*: port a VEP plugin field for field from its Perl module, with redistributable
  data cut from the real file or seeded synthetic data where licences forbid it.
- Every pull request must declare the model that wrote it in a commit trailer (the example given
  is "Claude Fable 5.1"), or declare "No LLM"; an automatic admission check closes pull requests
  without the declaration, without a test that gains a line, or with the intended-divergence
  statement missing (repo, CONTRIBUTING.md, "Declare the model", "The admission check").

Our reading: this is close to fast-genetics' own way of working (an agent guide plus skills, the
original as specification, tests pinned to the original's output, a model declared per change).
Two differences: vep-rs never reproduces the original's defects (fast-genetics' exact mode does),
and nothing in the guide or skills asks for a review by a second model on hidden tests.

**People's part.** M.P.: software, methodology, investigation, validation, data curation,
visualisation, writing of the original draft; R.B.: software, methodology (p. 6). No external
funding (p. 6). Both authors are Natera employees (p. 6).

**Time.** v0.1.0 by September 2026 (p. 1); v1.0.0 and v1.1.0 (2 December 2026) since (repo,
CITATION.cff; docs/benchmarks/current-release.md). Costs and effort are not stated.

## 5. How equality with the original was checked

**Reference.** Ensembl VEP release 115.2 in its official container (image pinned by digest),
reading its own Storable cache; vep-rs reads a JSON conversion of that same cache so that the
transcript data are held fixed (p. 2-3; Suppl. p. 4, p. 10). The GRCh37 ClinVar reference was run
on cache 113; the authors show that regenerating it on cache 115 gives the same 33,483,881 keys
byte for byte, although 310 of 195,232 transcripts differ between the two caches (Suppl. p. 5-6).
The VEP reference output was generated once per input (p. 2).

**Data.** Six public SNP/indel sets: ClinVar 2026-03-02 (GRCh37, 4,388,172 records) and 2026-03-21
(GRCh38, 4,398,127); gnomAD v2.1.1 chr21 (3,483,000) and v4.1 chr21 (10,958,898); 1000 Genomes
Phase 3 chr21 (1,105,538) and high-coverage chr21 (1,002,753) (Table S1, Suppl. p. 12). Two
structural-variant (SV) sets of 16 files per assembly: 13 synthetic files (15,400 variants in 41
categories, three of them small-variant controls) written by the authors' generator, plus chr21
subsets of ClinVar, gnomAD-SV and the 1000 Genomes SV calls; 23,992 and 53,212 records (p. 2;
Suppl. p. 6; Table S1). Note that the four population datasets (four of the six) are chromosome 21 only (about 1.5% of
the genome, p. 1).

**Number of comparisons.** 260,638,766 VEP consequence records on SNP/indel sets; 329,864 and
1,117,037 on the SV sets (Table S1). Each was compared once per machine, and concordance was the
same on all 20 machines of each architecture and on both architectures (Suppl. p. 10).

**Level.** Not bytes and not numbers. Each output line becomes a key of location, allele, feature
(transcript), feature type and the sorted, de-duplicated set of consequence terms; precision,
recall and F1 are computed over the sets of keys (p. 2-3; Suppl. S1.5, p. 3). Two engines may
write different numbers of rows, which is why F1 rather than a count of identical lines is used
(p. 3). The paper states that this F1 "does not certify VEP's other output fields" and that no
plugin enters any measurement (p. 3). Separately, eight non-key columns (Gene, cDNA, CDS and
protein positions, amino acids, codons and others) and the Extra keys IMPACT, DISTANCE, STRAND
and FLAGS agree on every shared row (Suppl. p. 2), and output formats were checked field for
field on a 1,754-record corpus (p. 3). HGVS notation and plugin output are outside every F1 (repo,
docs/published-figures.md; docs/benchmarks/method.md).

**Options covered.** One configuration: default annotation flags, `--fork 16 --buffer_size 5000`,
canonical contigs, sites only (genotypes removed with bcftools), no plugins (Suppl. S1.3, p. 2).
The SV reference was generated at `--fork 4`, while the timed runs used 16 workers (Suppl. p. 6);
since VEP's SV output depends on batch composition (p. 4), the reference itself depends on that
setting (Suppl. p. 6). The later repository adds golden corpora that hold VEP's output in all four
formats, compared column by column, and a parity matrix covering every VEP flag (repo,
CONTRIBUTING.md, "Golden corpora and output parity"; AGENTS.md); the paper does not report these.

**What differed, and how intended divergences are defined, counted and shown.**
- *Definition.* Five classes, "identified from the measured disagreements" and admitted on a
  criterion "that does not ask whether vep-rs is right": in four, VEP's output contradicts itself
  or its input (VEP defects); the fifth, tandem-repeat alleles written `<CNV:TR>`, is a difference
  of representation (p. 4-5). Classes: splice_region overwrite (partly masked), start_lost plus
  start_retained_variant written together, SV annotation against another chromosome, SV
  transcript selection that depends on the batch, and `<CNV:TR>` expansion (Suppl. S2, p. 7).
- *Counting.* Raw F1 counts every difference. Adjusted F1 removes the masked records from both
  sides' totals; the intersection is unchanged, so adjusted F1 can only rise (Suppl. p. 7).
  Differences outside every class are charged to vep-rs in both figures (p. 4). On SNP/indels the
  classes hold 3,158 of the 3,169 differing pairs; the mask removes 3,154 (99.5%); 11 pairs lie
  outside every class (eight at one start codon on chr20, a mitochondrial start-codon SNV in both
  ClinVar sets, one 6 kb ClinVar GRCh38 deletion) and 4 are in-class but not reached by the mask
  (Suppl. p. 9). Each class's count is given per assembly in a table whose rows "must not be
  summed" because they count different things (Suppl. p. 7).
- *Showing.* Raw and adjusted F1 side by side in Tables S2-S5; Fig. 1a shows raw F1 only; Fig. S1
  adds a small diamond for adjusted F1 where it differs (p. 7; Suppl. p. 14).
- *Before or after?* The paper's headline (abstract, Fig. 1a, conclusion) is the **raw** F1
  (≥ 0.999974), with the adjusted value given second (p. 1, p. 6). The authors write "Raw F1 is
  therefore the comparable quantity across engines, and adjusted F1 is best read within one"
  (p. 5). The repository now leads with the **adjusted** value: "matches Ensembl VEP exactly except
  for the documented divergences", adjusted F1 1.000000000 on six whole-genome datasets, raw
  pooled 0.999996637 (repo, README; docs/index.md), and the method page says that outside the
  masked cases "every tuple matches" (repo, docs/benchmarks/method.md). Against the paper's own
  11 unexplained pairs at 115.2 (p. 6), that sentence is not true of the published version.
- *Growth of the classes.* The repository's registry for release 115.2 has twelve classes, which
  come from five VEP defects (labelled A to E) plus `<CNV:TR>`, whereas the paper reports five
  classes (four defects plus `<CNV:TR>`); against VEP 116.2/116.3 the index
  documents 19 classes, 17 of them from fourteen VEP defects (repo, docs/published-figures.md;
  docs/concordance-provenance/116.2-divergence-classes.md). Several of the new classes need input
  shapes that none of the measured datasets carries (116.2-divergence-classes.md, "What the
  classes reach"). Plugin concordance in the current release is adjusted 1.000000000 on every
  plugin, but raw as low as 0.70 (LoFTEE, GRCh38) and 0.79 (Downstream) (repo,
  docs/benchmarks/plugins.md). Our reading: the size of the mask has grown with the project, and
  the adjusted 1.0 increasingly measures agreement after the authors' own classification.
- *A mismatch in the released data.* The supplement's class table gives 10,934 / 183,746 records
  for batch-dependent transcript selection and 1,838 / 22,481 for cross-chromosome annotation,
  "measured at the published binary" (Suppl. p. 7). The file the supplement names as its data,
  manuscript/data/discordance_taxonomy.csv, now lists seven classes, not five, with 10,990 /
  184,274 and 1,992 / 22,950 for those two and two further SV classes, and its SV rows carry a
  different binary digest (repo, discordance_taxonomy.csv); the data README still speaks of "the
  five divergence classes" (repo, manuscript/data/README.md). The SNP/indel rows still match the
  paper. Our reading: the file was regenerated after publication; the archived v0.1.0 may hold the
  original (not checked).

**Who chose the tests.** The authors chose the datasets (public), wrote the synthetic SV corpus
generator, wrote both comparators, defined the masks after seeing the differences, and also wrote
the normaliser that fastVEP's output must pass through (p. 2, p. 4; Suppl. p. 4-6). Nothing like a
held-out or hidden test set is described, and no review by anyone outside the two authors (the
paper is not peer reviewed, p. 1). The only "independent" elements are repetition (20 machines,
two architectures, identical concordance; Suppl. p. 10) and public data.

**Independent checks we could make.** From the released counts we recomputed every SNP/indel F1,
both SV F1 values and their adjusted values, the micro-F1 0.999987841 (paper: 0.999988, Suppl.
p. 4), the 260,638,766 total, the per-dataset exclusions, the speed ratios and geometric means,
and the SHA-256 digests of the six committed figure files against MANIFEST.txt. All match, except
the taxonomy file above. The released files cannot show which records differ: the annotation
outputs are not released, and the authors say the per-class attribution of residual differences
"cannot be re-derived from this directory" (repo, manuscript/data/README.md, "What is not here").

## 6. Benchmarks

- **Hardware.** AWS EC2 r8gd.8xlarge (Graviton4 ARM) and r8id.8xlarge (x86 Intel), 32 vCPU,
  256 GiB, data on local NVMe (p. 2; Suppl. p. 1).
- **Design.** 20 separately provisioned machines per engine and architecture; on each, one
  discarded warm-up and one timed run per dataset; the figure is the median of 20 (p. 2;
  Suppl. S1.2, p. 1). Percentiles by the Weibull plotting position (R type 6); a stability gate of
  P95/P5 ≤ 1.3, worst observed 1.124 (Suppl. p. 1-2). 56 cells (engine x dataset x
  architecture), 1,176 rows released (repo, manuscript/data/README.md).
- **Threads.** VEP and vep-rs `--fork 16 --buffer_size 5000`; fastVEP 16 threads (Suppl. p. 2).
- **Measure.** **Wall time only.** VEP ran in its container, the Rust engines natively; the SV
  sets were timed as 16 per-file runs, each paying VEP's container start of about 1 s (p. 2;
  Suppl. p. 18). The released file records CPU percentage for the Rust engines but not for VEP
  (repo, manuscript/data/README.md).
- **Two campaigns.** vep-rs was timed in one sweep (20 September 2026), VEP and fastVEP SNP/indel
  cells in another (18 September); every cross-engine ratio on SNP/indels divides medians from
  different campaigns and the campaign effect is not separated (p. 5; Suppl. S3.2, p. 11).
- **Main numbers (Table S6, Suppl. p. 17-18).** ARM medians, VEP / fastVEP / vep-rs in seconds:
  ClinVar GRCh37 961.08 / 43.65 / 6.00 (160x); ClinVar GRCh38 2,722.01 / 121.13 / 12.35 (220x);
  gnomAD v2.1.1 chr21 1,500.91 / 68.24 / 6.84 (219x); gnomAD v4.1 chr21 3,953.00 / 193.44 /
  13.92 (284x); 1000G Phase 3 chr21 106.29 / 6.26 / 1.05 (101x); 1000G high-coverage chr21
  249.15 / 17.45 / 1.85 (135x). x86 speed-ups 137x, 189x, 132x, 192x, 78.3x, 118x. Geometric
  means 176x (ARM) and 135x (x86); arithmetic mean of ratios 187x and ratio of summed times 226x
  on ARM (Suppl. p. 3). SV sets 52.9x / 23.1x (ARM) and 37.5x / 22.5x (x86), not in the headline
  (Table S7, Suppl. p. 18). With genotypes of 2,504-3,202 people kept, vep-rs slows 1.09-1.36x and
  fastVEP 10.6-26.4x; VEP was probed once at 2,681 s, 10.8x its sites-only time (Table S8,
  Suppl. p. 19).
- **Memory.** vep-rs 0.62-4.56 GiB and fastVEP 0.61-3.55 GiB peak resident memory (medians of 20,
  `/usr/bin/time -v`); vep-rs is lighter on only some cells (Suppl. p. 2). VEP: single cgroup
  probes, up to 17.7 GiB sites-only (anonymous memory up to 5.7 GiB) and 24.7 GiB with genotypes,
  not reported as a comparable figure (Suppl. p. 3; repo, perl_bench.csv).
- **Weaknesses we see.**
  - Wall time with 16 workers measures parallel use as much as efficiency. Our recomputation from
    the released per-machine rows (CPU seconds = wall time x CPU percentage) shows vep-rs using a
    median 661-1,804% CPU and fastVEP 140-401% on the six SNP/indel datasets. By CPU time vep-rs uses 1.12-3.05x less than
    fastVEP on ARM and 0.71-2.22x on x86; on gnomAD v2.1.1 chr21 on x86 fastVEP used less CPU
    (85.3 against 120.1 s). The wall-time lead of 4.68-13.9x is mostly more cores kept busy. No
    CPU time exists for VEP, so the 78-284x cannot be restated as CPU time.
  - fastVEP is slower than VEP on the GRCh38 SV set (72.18 s against 64.92 s on ARM), visible in
    Table S7 but not discussed (Suppl. p. 18).
  - Comparators timed in a different campaign; inputs stripped of genotypes for the headline;
    single configuration; chromosome 21 subsets for the four population datasets.
  - The current release's speed claims (up to 637x; 483-630x on whole genomes) time VEP once per
    chromosome against five machines for vep-rs and fastVEP (repo, docs/benchmarks/method.md and
    current-release.md), a weaker design than the paper's.

## 7. Every figure and table

**Main text: one figure** (on its own page, p. 7; drawn by repo
manuscript/figures/generate_figures.py).

- **Figure 1, "Concordance and throughput against Ensembl VEP release 115.2."** Double-column,
  178 x 130 mm; panel (a) spans the top row, (b) and (c) share the bottom row (generate_figures.py).
  - *(a)* Horizontal grouped bars, one row per dataset (six SNP/indel sets, then the two SV sets),
    vep-rs blue and fastVEP orange, raw F1 on a reversed axis logarithmic in 1 − F1, ticks labelled
    0, 0.9, 0.99 … 0.999999, floor at 1e-7; a vep-rs bar reaching the right edge means F1
    1.000000 (p. 7). Values seen: vep-rs near 0.99998 for ClinVar, near 0.999999 for gnomAD, at the
    edge for both 1000 Genomes sets, about 0.97 and 0.91 for SV; fastVEP 0.76-0.97 and about 0.15
    for SV (p. 7; Table S2). Good: the log(1 − F1) axis turns "five nines against one nine" into
    visible length. Bad: bar length means "number of nines", which a reader must learn; the
    high-coverage bar is drawn at the edge although one pair differs: its 1 − F1 (9.6e-8, our
    recomputation) lies below the axis floor of 1e-7, and the panel reads the rounded six-decimal
    value in any case (generate_figures.py reads `raw_f1`; Fig. S1, by contrast, works from the
    integer counts and marks exact identity separately); adjusted F1 is not shown.
  - *(b)* Dot plot of wall time per dataset (log scale), VEP green, fastVEP orange, vep-rs blue,
    filled marks ARM and open marks x86, no connecting lines (p. 7). VEP about 100-4,000 s,
    fastVEP about 5-200 s, vep-rs about 1-17 s.
  - *(c)* Dot plot of vep-rs speed-up over VEP per dataset, log axis with ticks 50x, 100x, 200x,
    dashed line at the ARM geometric mean 176x and dotted at the x86 135x (p. 7).
  - *Caption* names the exact-value tables (S2, S4, S6) and the three CSV files the panels are
    drawn from (p. 7). The figure prints no number of its own besides the two means
    (generate_figures.py: "the figure states no number of its own").
  - *How speed and concordance are shown together:* one figure, concordance on top across the
    full width, raw time and speed-up below; memory is not in the figure.
  - *Build rules worth copying* (generate_figures.py): every data selection is pinned to a
    campaign identifier or binary digest and checks its row count, failing rather than drawing a
    partial figure; rounding helpers make printed values match the tables (half up, three
    significant figures for ratios); a colour-blind-safe palette (Okabe-Ito) with one hue per
    engine and architecture coded by fill; delivered width and legend placement are asserted after
    layout; minimum type 7 pt; PNG, PDF, EPS and TIFF written; SHA-256 of six outputs recorded in
    MANIFEST.txt. The digests of the committed files match the manifest (our check).
    Dependencies are given as version ranges, not exact pins (repo, manuscript/requirements.txt),
    although the data README calls them pinned.

**Supplement: one figure and eight numbered tables, plus unnumbered tables.**

- **Fig. S1** (Suppl. p. 14): one row per consequence term (34 terms VEP writes, ranked worst
  first on vep-rs, then a rule and four terms only fastVEP writes), F1 on the same log(1 − F1)
  axis; open marks for terms with fewer than 1,000 VEP records (also daggered); a right-pointing
  triangle at the edge only where the two record sets are identical; a small diamond joined by a
  hairline for the adjusted value. 11 of 34 terms are exactly 1 raw, 21 adjusted (caption,
  Suppl. p. 14). Good: shows at a glance which terms carry the disagreement and how much the mask
  moves each; honest about "prints 1.000000 but is not identical". Dense (38 rows at 7 pt).
- **Unnumbered tables in S1**: aggregates (geometric mean, arithmetic mean, summed-time ratio;
  Suppl. p. 3); SV corpus composition, 13 files with variant and category counts (Suppl. p. 6).
- **Unnumbered tables in S2**: the five classes with mask status and per-assembly counts (Suppl.
  p. 7); records excluded per dataset (Suppl. p. 8-9); SV raw, published adjusted and symmetric
  conservative F1 (Suppl. p. 9).
- **Table in S3.1**: pinned artefacts: campaign identifiers, binary digests per architecture,
  compiler version, lock-file digest, fastVEP digests, VEP image digest, dataset inventory
  digests, base machine images (Suppl. p. 10). The model for our "freeze" table (#104).
- **Table S1** dataset inventory: records and VEP tuples per dataset (Suppl. p. 12).
- **Table S2** raw and adjusted F1 per SNP/indel dataset, both engines (Suppl. p. 12).
- **Table S3** per-term F1 for 38 terms with VEP tuple counts, vep-rs raw and adjusted, fastVEP
  raw (Suppl. p. 15-16). E.g. intron_variant 128,705,338 tuples, vep-rs 0.999994, fastVEP 0.915221;
  inframe_insertion fastVEP 0.004066; start_retained_variant vep-rs 0.539786, adjusted 1.
- **Table S4** SV F1 per assembly, both engines (Suppl. p. 16).
- **Table S5** SV F1 per file, raw and adjusted (Suppl. p. 16-17): 13 of 16 GRCh37 and 14 of 16
  GRCh38 files reach adjusted ≥ 0.999; the gnomAD-SV file carries almost all of the masked
  classes (raw 0.832168 / 0.813283).
- **Table S6** wall time, medians and P95/P5 per cell, speed-ups (Suppl. p. 17-18).
- **Table S7** SV wall time (Suppl. p. 18). **Table S8** cost of carrying genotypes (Suppl. p. 19).

**Repository figure (current release, not in the paper)**: docs/assets/comparison.png, five panels:
(a) raw F1 bars per dataset with markers for adjusted F1 (triangle = exactly 1, diamond = below 1)
for vep-rs v1.1.0 and fastVEP v0.6.2, axis 0 / 0.999 / 0.999999 / 1 with a break; (b) wall time
per dataset and architecture for three engines (log, 1 s to 100,000 s); (c) per-plugin F1, 58 rows
(plugin and assembly); (d) plugins read, 31 of 31 against 7 of 31; (e) ready-made VEP caches read exactly,
34,289 of 34,289 (repo, docs/assets/comparison.png; docs/benchmarks/current-release.md).

**What our two figures can learn.**
- One figure can carry both claims: a full-width equality panel above, speed below. Our Figure 2
  could pair a "results compared / results identical" panel per tool (as proposed in #103) with
  CPU-time and memory ratios per tool.
- For bit-identical tools, an F1-style "nines" axis is unnecessary: counts of comparisons and of
  identical results, plus a 95% upper bound on the difference rate (3/N when 0 of N differ), say
  more. The paper itself uses this logic against fastVEP: 2,340 compared pairs "cannot resolve a
  rate finer than one in 2,340" (p. 2).
- Dots on a log axis for times, filled/open for a second factor, geometric-mean reference lines,
  one hue per program, no connecting lines across unordered categories, no numbers printed in the
  figure but exact tables in the supplement.
- Show the residue honestly: mark exactly identical separately from "rounds to 1".
- Draw from committed result files by a script that pins its inputs and fails on missing rows, and
  record output digests (#106 already asks for numbers read from result files).
- Avoid their gaps: they show no memory in the figure and no CPU time anywhere; we plan both.

## 8. How the paper is built

- **Length.** 8 pages: text on pages 1-6, Figure 1 with its caption on page 7, references on
  pages 7-8 (p. 1-8). Supplement 20 pages (Suppl. p. 1-20).
- **Words per section** (our count on the extracted text, running headers removed): title and
  authors 40; abstract 328 (Summary 294, Availability 24, Supplementary information 9);
  1 Introduction 390; 2 Methods 553 (Corpora 161, Hardware and timing 98, Concordance metric 294);
  3 Implementation 216; 4 Results 1,563 (4.1 Concordance 578, 4.2 Divergence 633, 4.3 Throughput
  352); 5 Conclusion 247; Acknowledgements 23; Funding 4; Conflict of interest 45; Author
  contributions 16; Data availability 74; Figure 1 caption 152; references 353 (14 references).
  Main text from Introduction to Conclusion: about 2,970 words; abstract to data availability:
  about 3,460. The supplement holds about 9,200 words including tables (S1 Methods about 3,260,
  S2 about 1,630, S3 about 1,050, S4 tables and figure about 3,340).
- **Abstract.** Structured *Bioinformatics* abstract: Summary (problem, numbers, defects found,
  speed), Availability and implementation (licence, repository, release, Zenodo DOI),
  Supplementary information (p. 1).
- **Introduction** (p. 1-2): cost of annotation at scale (VEP takes 65.9 min for gnomAD v4.1 chr21
  with 16 workers); four faster annotators and why none is a drop-in replacement; fastVEP's
  validation of 2,340 pairs from a 173-variant file; "This work supplies the missing bound" (p. 2).
- **Main text against supplement.** Main text: datasets, hardware, metric, implementation,
  headline results, divergence classes in prose, throughput, conclusion. Supplement: S1 full
  methods (hardware, timing protocol, invocation, memory, metric code, aggregates, cache parity,
  fastVEP comparability, regenerating the reference, SV corpus); S2 the mask rule by rule; S3
  provenance (pinned artefacts, campaigns, released and withheld files, use of language models);
  S4 every table and Fig. S1 (Suppl. p. 1-20).
- **Availability** (p. 6): code, harness, comparators, figure renderers, every per-machine time
  and every tuple count released; annotation outputs not released (VEP's kept as archival
  objects, vep-rs's and fastVEP's not kept).
- **AI use**: Acknowledgements, one sentence (p. 6), repeated in S3.4 (Suppl. p. 11).
- **Authors' parts**: CRediT roles (p. 6). **Funding**: none (p. 6). **Competing interests**:
  employer holds the copyright and sells sequencing assays (p. 6).
- Our reading: at about 2,970 words of main text it is roughly 2.7 times our planned length
  (about 1,100 words, #103), but its split (short main text with one combined figure, everything
  checkable in a long supplement, every number traceable to a released file) is the split we want.

## 9. Limits

**Stated by the authors.**
- Concordance is on the five-field key only; other output fields are not certified; plugins are
  not measured; the eleven built-in plugins are "unmeasured" (p. 3, p. 6).
- 11 SNP/indel pairs and the per-file SV remainder are "localised but not explained" (p. 6).
- Three of five mask rules cannot tell a correct added term from a wrong one; raw F1 is the
  cross-engine quantity (p. 5; Suppl. p. 9). The batch-dependent SV class is masked on a proxy
  that "can still potentially have another cause" (Suppl. p. 8).
- The cross-chromosome defect's mechanism is not established (p. 4).
- Speed ratios mix two campaigns (p. 5; Suppl. p. 11); VEP memory not comparable (Suppl. p. 3);
  SV timings are not like-for-like for fastVEP (Suppl. p. 18).
- The datasets are not independent (both ClinVar builds; overlapping gnomAD and 1000 Genomes
  samples), so no mean F1 is given (Suppl. p. 3).
- fastVEP is compared on its own transcript source (GFF3) with a loader that skips feature types
  (p. 4; Suppl. p. 5).

**Seen by us.**
- No hidden test set, no held-out review, no external reviewer; masks defined after the fact by
  the people who wrote the port; the fastVEP normaliser written by the same people (p. 4;
  Suppl. p. 4-5).
- AI use declared in one sentence, without model names, versions, process, cost or the text's
  authorship (p. 6).
- One configuration of flags; the four population datasets are chromosome 21 only; synthetic SV
  files from the authors' generator (p. 2; Suppl. p. 2, p. 6).
- Wall time only; by CPU time the lead over fastVEP shrinks to 0.71-3.05x (our recomputation,
  Section 6).
- The SV reference ran at 4 workers while VEP's SV output depends on worker count (p. 4;
  Suppl. p. 6).
- The fastVEP version compared (v0.3.0) was early; fastVEP v0.6.2 is now within 0.008 of 1 raw and
  above vep-rs raw on two datasets (repo, docs/benchmarks/current-release.md).
- The repository has drifted from the paper: a released data file no longer matches the
  supplement's class table (Section 5); the README and method page claim agreement "exactly except
  for the documented divergences" (repo, README; docs/benchmarks/method.md) while the paper keeps
  11 unexplained pairs; CITATION.cff describes a 116.2 measurement with raw F1 "at least
  0.999972446" while the current-release page, against 116.3, lists raw F1 down to 0.999885970
  (repo, CITATION.cff; docs/benchmarks/current-release.md).
- No statement that the VEP defects were reported to Ensembl (not found in the paper).
- Six-decimal rounding makes some non-identical results print as 1.000000 (Table S2, 1000 Genomes
  high-coverage; Fig. S1 caption notes three such terms raw and eight adjusted).

## 10. What it means for us

### For each of the eleven tools

vep-rs annotates variants; none of our tools does. The connections are of method, and some of data.

- **susie_fast.** Both treat the original's defect openly, but differently: susie_fast's exact mode
  reproduces susieR, its default mode corrects three things counted one by one on 2,600 regions,
  and the coverage error was shown to the susieR authors with a 20-line script (susie_fast
  VALIDATION, "Result in brief"); vep-rs never reproduces VEP's defects and masks them in the
  score (fix-a-divergence skill; Suppl. S2). Our 2,460 regions with 4,294,769 identical PIPs
  (susie_fast VALIDATION) are compared bit for bit, vep-rs's records only on five fields.
  Fine-mapped credible sets are what VEP usually annotates next.
- **cojo_fast.** 4,996 runs compared byte for byte, with 226 runs where only columns the original
  leaves undefined differ, reported in their own column (cojo_fast VALIDATION, "Results"): the
  same habit as vep-rs's separate count for its `<CNV:TR>` representation difference, but ours is
  counted per file, not masked out of a score.
- **coloc_fast.** 72,825 pairs identical including the MD5 of the whole result table and every
  warning (coloc_fast VALIDATION): a stricter level than vep-rs's five-field key; the comparison
  count is lower but every number is compared.
- **ldsc_fast.** Byte for byte including the log on 11,344,198 SNPs' LD scores (ldsc_fast
  VALIDATION). Partitioned heritability uses functional annotations of the kind VEP produces, a
  data link worth one sentence at most.
- **hyprcoloc_fast.** 37,838 rows and 2,339,428 variant scores identical to the last bit; default
  mode within 2e-12 of exact (hyprcoloc_fast VALIDATION). vep-rs has no second mode at all.
- **mr_fast.** Its answer key is built from the originals before the port is written (mr_fast
  VALIDATION, "Tier 1"), like vep-rs's golden corpora of VEP output (repo, CONTRIBUTING.md);
  allele harmonisation (strand, palindromes) parallels vep-rs's allele normalisation.
- **popkin_fast.** Its VALIDATION defines "the original" precisely (reference BLAS, chunk size)
  because popkin's own output varies (popkin_fast VALIDATION, "popkin against itself"). vep-rs met
  the same problem when VEP's SV output changed with worker count (p. 4) and solved it by masking;
  our papers should state the rule "identity is asked against a defined build of the original".
- **saige_fast.** Pins the original by container digest, as vep-rs pins VEP's image (saige_fast
  VALIDATION; Suppl. p. 10); defines identity against SAIGE on one thread without AVX-512 because
  SAIGE varies (saige_fast VALIDATION). Reads genotypes: vep-rs's Table S8 shows how much genotype
  columns change timing (fastVEP 10.6-26.4x slower), a reminder to state whether parsing is timed.
  Has a hidden-test review (#104).
- **plink_fast.** Compares byte for byte including PLINK's log, after a documented filter of
  machine- and clock-dependent lines (plink_fast VALIDATION, opening), the same idea as vep-rs's
  masking of two run-time header stamps (performance-change skill). Its held-out review of 0.4.0
  found 215 differing calls of 4,224 on the first run (plink_fast VALIDATION, "Independent review
  of 0.4.0"): exactly the kind of independent check vep-rs lacks, and evidence that such reviews
  find things. Benchmarks use CPU time on one thread (plink_fast BENCHMARKS), against vep-rs's wall
  time on 16 workers.
- **pwcoco_fast.** Compares `--exact` with "build A", PWCoCo with two uninitialised members
  corrected, because the README build has undefined output (pwcoco_fast VALIDATION); a CORRECTIONS
  file lists differences of the default mode. vep-rs's VEP defects play the same role, but vep-rs
  has no build of VEP with defined behaviour to compare to; it masks instead.
- **gemma_fast.** Held-out review of 551 calls that failed on 1 call in its first run, then passed
  after repair (gemma_fast VALIDATION); GEMMA's output varies with OpenBLAS kernels and threads,
  like VEP's with batches. The pattern "first review run fails, repaired, re-run passes" is a
  result vep-rs cannot show.

### For the main claim

- **Pre-empts:** "an AI-written port of a trusted bioinformatics tool can be shown to give the
  original's results" is already shown here for one large tool at population scale, with AI use
  declared (p. 1-6). We cannot claim to be first at that.
- **Weakens nothing in ours, and sharpens it.** vep-rs's "same results" is set agreement on five
  fields with the original's defects masked; ours is identity of every byte or bit in an exact mode
  that reproduces the original, with corrections kept to a separate default mode and counted
  (org profile, "Tools"; tool VALIDATION files).
- **What we can say that it cannot:** (1) across eleven tools of different kinds (R, C++, Python
  originals), not one; (2) identity at the byte/bit level, with no mask in the exact mode; (3) a
  hidden-test review by a second model that has not seen the port's tests, done for four tools and
  required for all before the freeze (#104), with its failures reported; (4) the method is a
  reusable recipe (skills) applied to every tool; (5) CPU time and memory against the original for
  every tool; (6) the models named and, if #105 is done, compared. Items (3) and (6) only hold if
  finished.
- **What it can say that we cannot (yet):** scale of a single comparison (260 million records, two
  architectures, 20 machines each, determinism shown); a long, rule-by-rule account of every
  residual difference.

### For the benchmarks (#99, #100)

- Adopt: medians over repeated runs with P5/P95 and a stability gate; percentile method stated;
  every per-run observation released; a campaign identifier on every row joined to a provenance
  record (Suppl. S1.2, S3.1; repo, manuscript/data/README.md).
- Avoid: comparing medians from two campaigns without saying so prominently; wall time only;
  memory for one side only; timing the original once against several runs of the port (current
  repo practice, docs/benchmarks/method.md).
- Our CPU-time metric is the better one; their own released data show why: the lead over fastVEP
  falls from 4.68-13.9x (wall) to 0.71-3.05x (CPU) (our recomputation). Say in our methods why CPU
  time is used.
- The shared simulated data of #100 answer the "authors chose the data" point that applies to
  vep-rs's synthetic SV corpus.

### For the freeze (#104)

Their S3.1 table (Suppl. p. 10) is the model for our final-version table: for each tool, version,
commit, binary digest, compiler, lock-file digest, original's version and image digest, data
digests. The drift we found between their repository and their paper (Section 5) is the risk the
freeze guards against: archive the exact data files the paper reads and do not regenerate them in
place.

### For the model comparison (#105)

The paper offers nothing: no model named, no comparison. The repository's per-change trailer
("Co-Authored-By: <model>"; CONTRIBUTING.md) is a cheap way to record which model wrote what; if
our repositories already carry such trailers, a count per model per tool could go in the
supplement.

### For the figures and the text (#103, #106)

- Figure: see Section 7, "What our two figures can learn". Their Fig. 1 is a direct template for
  combining an equality panel with time panels in one figure.
- Text: their AI sentence is the minimum; bioRxiv asks for a description (publishing-rules note)
  and we plan to declare AI use for code and text (#106). We should name models and versions and
  say what people did.
- Their "Raw F1 is therefore the comparable quantity…" discipline (p. 5) is worth copying: lead
  with the unmasked figure.
- Their caption style (exact values in named tables, data files named in the caption; p. 7) fits
  our Quarto plan of reading every number from result files.

### Objections a reviewer who knows this paper would raise, and answers

1. *"vep-rs already showed this, at far larger scale."* Answer: one tool, five fields, masks
   defined by its authors; we show identity of every output byte across eleven tools, with
   held-out reviews, and give the count of comparisons per tool with a rate bound.
2. *"Your comparisons are small next to 260 million records."* Answer: give per tool the number of
   results and numbers compared (e.g. 4,294,769 PIPs, 11.3 million LD scores, 2.3 million
   scores) and the 95% upper bound 3/N on a difference rate; each compared number is checked to
   the last bit, not as membership of a set.
3. *"Who chose the tests?"* Answer: public data and shared simulated data (#100), plus hidden-test
   reviews by a second model (#104); report their first-run failures as vep-rs could not.
4. *"Exact mode reproduces the original's bugs; is that desirable?"* Answer: the exact mode proves
   equality; corrections live in the default mode and are counted one by one (as vep-rs counts its
   classes, Suppl. S2), so users choose.
5. *"Speed-ups depend on threads."* Answer: CPU time per run, single-thread where the original is
   single-threaded, with memory; wall time on stated cores as a secondary measure.
6. *"Is identity platform-specific?"* vep-rs showed identical concordance on ARM and x86 and 20
   machines each (Suppl. p. 10). Our exact claims are stated for Linux x86-64 (e.g. gemma_fast
   VALIDATION); either test ARM or state the limit.
7. *"Did a model write the paper?"* Answer: declare it plainly (#106).

### Sentences our paper could cite it for

- That AI-written Rust ports of widely used bioinformatics tools are appearing, with AI use
  declared for code, harness and comparators: Acknowledgements, p. 6; Suppl. S3.4, p. 11.
- That a small validation set cannot bound a disagreement rate (fastVEP's 2,340 pairs from a
  173-variant file; "cannot resolve a rate finer than one in 2,340"): p. 2.
- That checking a port against its original at scale exposes defects in the original (four VEP 115
  defects): p. 1, p. 4-5; Suppl. S2, p. 7-8.
- That a widely used program's output can depend on batch size and worker count (649, 224, 50 rows
  at 1, 4, 16 workers): p. 4.
- That a port can be two orders of magnitude faster than the original (geometric means 176x ARM,
  135x x86): p. 5; Table S6.
- That an engine's agreement with VEP can be scored as F1 over records keyed on location, allele,
  transcript, feature type and consequence set: p. 2-3.
- That masked ("adjusted") agreement should be read within one engine and raw agreement across
  engines: p. 5; Suppl. p. 9.

## 11. Open questions and what to look up next

- Does the Zenodo archive of v0.1.0 hold the discordance_taxonomy.csv that matches the supplement's
  class table? (Suppl. p. 7 against repo file.)
- docs/intended-divergences.md and its pages (19 classes against 116.3) were not read; the second
  reader of this repository covers the changelog, release notes and divergences. Of interest: how
  many divergence entries exist now, and whether each was found by a person or a model.
- Were the VEP 115 defects reported to Ensembl, and has Ensembl fixed any? The 116.2 page says
  release 116 changed two of the five defect families (repo,
  docs/concordance-provenance/116.2-divergence-classes.md).
- Which Claude models wrote vep-rs, and is the manuscript text model-written? Git trailers in the
  repository history might say (not checked).
- Is the paper under review at *Bioinformatics*?
- Works to read:
  - Huang K-L (2026) fastVEP: a high-performance variant effect predictor implemented in Rust.
    bioRxiv 2026.04.14.718452v2, posted 2026-08-09.
    [doi:10.64898/2026.04.14.718452](https://doi.org/10.64898/2026.04.14.718452) (cited p. 8): a
    second Rust port of the same tool; its validation is what vep-rs criticises (p. 2).
  - McLaren W, Gil L, Hunt SE, et al. (2016) The Ensembl Variant Effect Predictor. Genome Biol.
    17, 122. [doi:10.1186/s13059-016-0974-4](https://doi.org/10.1186/s13059-016-0974-4) (p. 8).
  - Stromberg M, Roy R, Lajugie J, Jiang Y, Li H, Margulies E (2017) Nirvana: clinical grade
    variant annotator. Proceedings of ACM-BCB '17, 596 (p. 8): an earlier fast re-implementation.
  - Berger B, Yu YW (2023) Navigating bottlenecks and trade-offs in genomic data analysis. Nat. Rev.
    Genet. 24, 235-250 (p. 7): cited for the cost of computation in genomics; could support our
    introduction.
  - Hyndman RJ, Fan Y (1996) Sample quantiles in statistical packages. Am. Stat. 50, 361-365
    (Suppl. p. 20): if we report percentiles, name the method as they do.
  - Cingolani P et al. (2012) SnpEff, Fly 6, 80-92, and Wang K, Li M, Hakonarson H (2010) ANNOVAR,
    Nucleic Acids Res. 38, e164 (p. 8): only if we discuss annotation tools.

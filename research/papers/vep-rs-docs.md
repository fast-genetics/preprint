# vep-rs, the repository's own record: error history, allowed differences, comparison tools and CI

This note goes with [vep-rs.md](vep-rs.md), which covers the preprint, its supplement, the README,
the benchmark pages, the agent guide and the skills. This note covers what that one did not read:
the changelog, the release notes, the index of intended divergences and its pages, the READMEs
of the comparison tools, and the CI workflows. Points vep-rs.md already makes are not repeated.

## 1. Header

- **Subject.** The vep-rs repository (a Rust port of Ensembl VEP), main branch at release v1.1.0
  (2 December 2026). Places are given as repository paths and line numbers in that snapshot.
- **Read by:** Claude Opus 5.5, 16 December 2026. **Not checked by a person.**
- **Read in full:**
  - CHANGELOG.md (2,394 lines).
  - All nine release notes in .github/release-notes/ (v0.2.0 to v1.1.0).
  - docs/intended-divergences.md (781 lines).
  - READMEs:
    - scripts/README.md
    - scripts/concordance/README.md
    - tools/vep-outputs-compare
    - tools/vep-formats-compare
    - tools/vep-golden-corpus (2,187 lines)
    - tools/vep-sv-compare
    - tools/vep-cache-diff
    - tools/vep-prepare-benchmark-vcfs
  - Pages:
    - docs/cli/compatibility.md
    - docs/plugins/reproducing-concordance.md
    - docs/plugins/annotation-store-divergences.md
    - docs/output/structural-variants.md
    - docs/developers/golden-corpus.md
    - docs/developers/embedding.md
    - docs/developers/writing-a-plugin.md
  - All eight workflows in .github/workflows/: admission, ci, crates-io, dco, docker, genome-check, pages and release.
- **docs/divergences/** has 227 pages. Every title was listed. These 27 pages were read in full:
  - reproducing
  - allele-number-repeated-or-reference-equal-alt (first alphabetically)
  - vcf-without-chrom-line (last)
  - gxf-malformed-coordinate-line-refused (largest, 485 lines)
  - defect-a, defect-b, defect-c, defect-e, defect-j, defect-k, defect-o and defect-p
  - cnv-tr
  - breakend-mate-beyond-5000
  - compressed-input
  - statistics-report-counts
  - damaged-cache-shard
  - hgvs-shifted-deletion-clamped-span
  - refseq-edited-model-tail-term
  - alphamissense-sibling-allele-rows
  - utrannotator-gained-start-window-comparison
  - chr-range
  - json-escaping
  - minimal-same-trimmed-allele
  - dont-skip-cannot-keep
  - individual-allele-order
  - malformed-bgzf-block

  **The other 200 pages: title only.**
- **Not read:**
  - Out of scope: the user documentation on installing and on caches (docs/cache-conversion.md, docs/cache-checksums.md and the like).
  - The other pages under docs/output/ and docs/plugins/.
  - The source code, the tests, the reproduction TOML files and the class data files (data/classes.tsv and the like).
  - changelog.d/, the issue forms and the pull request template.
  - The scripts themselves, beyond their READMEs.
- **How it was read.** Nothing was run or built. Every count of changelog lines below was made by
  us with a script, after the file had been read; it may be off by a few.

## 2. In short

- **The error record is long and open, and that is a strength.** The CHANGELOG lists about 720
  "Fixed" items in the nine releases after v0.1.0, the release the paper measured. The releases
  run from 22 September to 2 December 2026. Release notes name the earlier release whose output
  was wrong, and say who should run again. Few projects publish this much about their own
  mistakes.
- **The files almost never say how an error was found.** Three big pull requests carry most
  fixes, one per release (0.5.0, 0.6.0, 1.0.0). The finders that can be named are:
  - the authors widening their own measurement: whole genome in 0.3.1; new Ensembl VEP releases
    as reference in 0.4.0 and 1.0.0; a flag-by-flag audit in 0.5.0; about 35 species in 1.0.0
  - fewer than twenty outside reports or pull requests
  - an outside contributor, who wrote most of 1.1.0
- **An "intended divergence" is hard to use as an excuse.** 290 documented differences lie
  outside the 19 numbered classes, and nothing is set aside for any of them. A difference that
  is not in a class is charged to vep-rs "whatever its cause" (docs/intended-divergences.md L9,
  L612). Each class is set aside only by a narrow rule that recomputes the exact shape. Where the
  evidence is missing, the difference stays open.
- **The comparison tools are built to fail loudly.** They refuse a truncated row, unsorted keys
  or a stale documentation line. CI asserts a minimum number of tests per test file, and stub
  engines inject faults to prove the failure paths fire. The changelog still records several
  tool bugs that hid failures. One is a pipe exit code 141 that wrote nothing. Another made every
  divergence re-check read `error`.
- **The numbers are pinned to files.** Test assertions check sentences in README and docs. The
  home page and the release figure are drawn from release records. The paper's own 115.2 reports
  can still be produced exactly. release.yml states that the paper's measured binaries are not the
  release builds.
- **For us:** section 10 lists ten practices that our port-tool and review-port skills do not yet ask for. Each has a reason for the freeze (issue 104).

## 3. Claims, and the record of errors after each release

### 3.1 What the repository claims

- "vep-rs matches Ensembl VEP exactly except for the documented divergences"
  (docs/intended-divergences.md L3). vep-rs.md already discusses how this claim relates to the
  paper's raw F1. The claim is restated with the reference release on every release page.
- v0.1.0 claimed field-for-field agreement with Ensembl VEP 115.2 outside the keys the golden
  manifests list (CHANGELOG, 0.1.0).
- v0.3.0 claims it "reaches exact adjusted concordance with Ensembl VEP 115.2 on every dataset of
  the measurement". It got there after ten consequence changes that "port the Ensembl mechanisms
  0.2.0 lacked" (.github/release-notes/v0.3.0.md). Our reading: the releases the paper describes
  (0.1.0, and 0.2.0) did not reach exact adjusted concordance on every dataset. The release notes
  say so plainly.
- v0.5.0 claims "every accepted flag does what Ensembl VEP 116.2's does, is a documented no-op, or
  exits with an error naming it" (v0.5.0.md L3, L7).
- v1.0.0: "A run that gets less than Ensembl VEP gives says so in a notice or is refused by name"
  (v1.0.0.md L10).

### 3.2 Wrong results found after each release (question 1)

How to read the table:
- "Fixed" is our count of bullets under "Fixed" in CHANGELOG.md. In 0.5.0, 0.6.0 and 1.0.0 the bullets are grouped by area.
- "Kind" names only output errors. Fixes of the tools, the documents and security are counted, but not named here.
- "How found" gives only what the files say.

| Release | Date (2026) | Days after previous | Fixed | Main kinds of wrong output corrected | How found, as stated | How long the error had stood |
|---|---|---|---|---|---|---|
| 0.1.0 | 22 Sep | – | – | (first release; measured in the paper) | – | – |
| 0.2.0 | 29 Sep | 7 | 3 | HGVSc and HGVSp printed nothing or a different string from VEP; HGVS_OFFSET missing | Not stated. The GRCh37 `--hgvs` golden corpus was added in the same release (CHANGELOG 0.2.0) | since 0.1.0: 7 days |
| 0.3.0 | 1 Oct | 2 | 10 | About ten consequence mechanisms missing (alternative start codons, splice terms across frameshift introns, structural-variant terms, gVCF blocks) | The authors' own measurement, to reach exact adjusted concordance (v0.3.0.md) | since 0.1.0: 9 days |
| 0.3.1 | 2 Oct | 1 | 5 | Four consequence rules at coding-region edges; coordinates of symbolic insertions | The whole-genome extension of the measurement: 1,179,639,224 variants and 9,281,654,995 tuples (v0.3.1.md) | at least since 0.3.0; whether since 0.1.0 is not said |
| 0.3.2 | 6 Oct | 4 | 0 | none: speed only, "byte-identical" output (v0.3.2.md) | – | – |
| 0.4.0 | 16 Oct | 10 | 6 | Structural variants typed and spanned unlike VEP's parser; coordinate wrap; `<CNV:TR>` length | The reference moved to VEP 116.2 (v0.4.0.md) | not stated |
| 0.5.0 | 25 Oct | 9 | 139 | Input parsing, options, HGVS, caches. Flags that 0.4.0 accepted and silently ignored: `--compress_output`, `--total_length`, `--input_data`, any `--output_format` value (v0.5.0.md L177-179, L221) | Seven issues and three outside pull requests closed. Reports of three outside users "drove the input, flag and container fixes" (v0.5.0.md L304-305). The flag-by-flag audit | silent no-ops: at least since 0.4.0 |
| 0.6.0 | 19 Nov | 25 | 175 | Plugins (53), caches (36), HGVS (26). Silent 0.5.0 behaviour: `--custom` "not read", `--regulatory` without rows, REVEL matched every transcript, the tabix reader stopped one position short at 2^29, LoFTEE on GRCh37 without its splice layer (v0.6.0.md L15, L35, L120-125, L183, L192) | One outside pull request and the issue that asked for it; an nf-core pull request; otherwise not stated | at least since 0.5.0: 25 days |
| 1.0.0 | 24 Nov | 5 | 373 | Tools and documents (161), caches (52), output (37), plugins (35), consequences (34). From 0.6.0: wrong chromosome names from the cache builder, organelles under the nuclear genetic code, a CLIN_SIG term listed twice, a quick-start cache without regulatory data (v1.0.0.md L23-26, L152, L168) | The reference moved to 116.3 and "every documented divergence is run again on it" (v1.0.0.md L7); about 35 species corpora; otherwise not stated | 0.6.0 errors: 5 days in a release |
| 1.1.0 | 2 Dec | 8 | 13 | From 1.0.0: an amino-acid letter N where X is right; a library field left empty; source `info.json` deleted when the output and input folders were the same; HGVS duplication past the 64-bit range; a crash on older processors (v1.1.0.md L9, L48, L62, L81-84) | An outside contributor "who contributed most of the changes in this release" (v1.1.0.md L11) | 8 days |

**Errors in the authors' own test tools.** These matter for questions 3 and 6.
- The comparison oracle lost exit code 141 under `pipefail`, and "Such a run wrote nothing on standard error" (CHANGELOG 1.0.0).
- `vep-divergence-reevaluate` ran each engine in the wrong folder, so every entry read `error` (CHANGELOG 1.0.0; v1.0.0.md L304).
- The reproduction of a malformed BGZF block compared gzip's error lines instead of rows (v1.0.0.md L306).
- Five RefSeq reproductions stopped on a conversion log (v1.0.0.md L305).
- The plugin-data verifier let pass "a store losing a spanning record" (CHANGELOG 0.6.0).
- The link checker passed a redirect that landed nowhere (CHANGELOG 1.0.0).
- The masks erred both ways:
  - `classify` wrote `unexplained_residual` where a class applied: too strict (CHANGELOG 1.0.0).
  - `merged_same_stable_id_collapse` set rows aside too widely, until 1.1.0 narrowed it "so a run without --refseq or --merged stays red" (v1.1.0.md L66): too lenient.

**What share did the authors' own tests miss?** Strictly, all of them. Every item in the table
escaped the tests of the release before it. Most were fixed in the same release that added the
corpus or rule that would catch them again. The 0.2.0 HGVS corpus is the first example.
- **Who found them.** The files tie fewer than twenty fixes to outside reports by name. 1.1.0 is
  the exception: most of it came from an outside contributor.
  Our reading: most errors were found by the authors themselves, as they widened the measurement:
  - whole genome
  - new reference releases
  - the parity matrix of flags
  - more species
  - more plugins
  The paper's chromosome 21 measurement was not enough to find them. The files do not allow an
  exact share, because most fixed items say what was wrong and not how it was noticed.
- **Silent no-ops.** The most serious kind of error in the record is the silent no-op: a flag or
  option accepted and ignored. Several were found per release up to 0.6.0. Running with
  default flags cannot find them, and the paper measured only default flags.

## 4. Methods: AI, people, cost, time (question 4)

**AI.** vep-rs.md already covers the model trailer, the agent guide and the skills. The workflows
add a few details:
- **The admission check.** It holds every pull request to its rules:
  - "the model that wrote it" must be declared
  - an intended-divergences statement is required
  - a changelog entry is required for a crate change
  - every commit must be signed off

  It closes a pull request that misses unless the author is a maintainer or a bot, the pull request is a
  draft, or it carries an override label (.github/workflows/admission.yml L3-12). It also sets a
  `model: <name>` label on the pull request (admission.yml L47).
- **What counts as a declaration.** It is read only from the contributor guide's two forms, "a
  model's line and the line for a change written without one" (v1.0.0.md L326), and "a
  co-author trailer that names a person is not read as one" (CHANGELOG 0.6.0, Fixed).
- **Not found.** Nothing in the files read here mentions a review by a second model, nor gives
  time or token cost.

**People.**
- **Maintainers.**
  - A maintainer publishes each release page "after reading the page" (release.yml L3-4); crates go out only then (crates-io.yml L3-17).
  - CHANGELOG.md and the workflows are left to maintainers (admission.yml L3-8).
  - Golden-corpus masks and the key `vep_rs_consequence_sets_with_reference_sequence` are "written by hand". The tools refuse to drop them silently (docs/developers/golden-corpus.md L71-76; tools/vep-golden-corpus README L293-312).
  - Site screenshots are made "by hand, never in CI" (scripts/README L575).
- **Outside contributors.** Sections 3.2 and 10 name them.

Our reading: nowhere in the files read does a person sign off a divergence page or its judgement
that Ensembl VEP, and not vep-rs, is wrong.

**Time and size.**
- Ten releases in 71 days.
- By 2 December the repository holds:
  - a 2,394-line changelog
  - 227 divergence pages (the largest 50 KB)
  - release pages allowed up to 800 lines (v0.6.0.md L529)
  - about thirty tool crates tested in CI (ci.yml L93-129)

Our reading: this much text is more than a person could check line by line in that time. The
style of the pages, with long, exact, cross-linked sentences, fits a model writing them. That is
an inference, not stated anywhere.

## 5. Equality checks

### 5.1 How an allowed difference is defined, counted and documented (question 2)

**Words** (docs/intended-divergences.md L21):
- An *entry* is a row of the index, standing for one *mechanism* (one cause).
- A *class* is the name under which a comparison counts rows.
- 19 numbered classes come from 15 defects in Ensembl VEP and one representation difference (L7).
- Retired classes keep their numbers. Numbers are not reused (L686-694).

**Counting.**
- **Tiers.** Each entry carries a tier, ordered by how often its shape occurs (L19, L31-33):
  - tier 1: a shape that ordinary data carries with no flag
  - tier 2: a shape that needs a flag or a plugin
  - tier 3: a shape that ordinary data does not carry
- **Denominators** (L23-25):
  - the 15,646,481 records of five chromosome 21 cuts
  - 152 golden corpora with 511 flag sets
  - 32 tool runs
- "The order is measured, never estimated" (L19).
- "A rate is an upper bound" (L37).
- Where the cuts cannot carry the shape, the count uses its own stated denominator. Examples:
  "18,469 of 116,165 cache transcripts"; "1,045 of 1,198 MT records".

**Documenting.**
- **A fixed template.** Every defect page uses it (L616-618; e.g. docs/divergences/defect-a.md L3-20):
  - the defect in one sentence
  - why it is a defect
  - what vep-rs does instead
  - where it is in VEP's source: file and line at a named release tag
  - what correcting it would change
  - the class it produces
  - how often the shape occurs
- **Numbered sections.** They follow the template. They give background, the record (public or
  printed in full), both engines' rows, why VEP writes that, "why vep-rs's row is the correct
  one", a command to reproduce, and how each comparator treats the class.
- **A reproduction file.** Each entry has one, with an implementation table naming the code and
  tests (scripts/README L599-638). `vep-divergence-reevaluate` reruns them all on both engines
  and reports present, closed, changed or error (L47).

**The usual argument.** The argument for "vep-rs is right" is most often that Ensembl VEP
contradicts itself. Examples:
- **Defect A.** The same base changed alone gets `splice_region_variant`; changed together with a
  second base, it loses it (defect-a.md L97-103).
- **Defect B.** Two VCF spellings of one deletion: VEP calls the start codon lost on one and
  untouched on the other (defect-b.md L144-149).
- **Defect E.** The mate row changes when the record's own position moves while the mate stays
  put (defect-e.md L174-185).
- **Defect P.** Rows vanish depending on the order of input lines (defect-p.md L143-160).

Where the record cannot decide, the page says so. For ten structural gains, "the comparator sets
both members aside rather than deciding the biology" (defect-b.md L196, L251).

**A class that is not a defect.** Class 12 (`<CNV:TR>`) is filed as a "representation
difference, not a defect" (cnv-tr.md L1). Given the same settings, both engines give the same
reading. The class exists because the paper's measurement ran Ensembl VEP with a FASTA and
vep-rs without one (cnv-tr.md L20-22, L165). Our reading: the class comes from the protocol, not
from either program, and the page is open about it.

### 5.2 Rules that keep a real error from being filed as "intended" (question 2)

1. **Documented is not excused.** Of 290 documented differences outside the classes: "For all but
   nineteen nothing is set aside in the concordance figures, and a disagreement from one is
   charged to vep-rs in both" (L9). A disagreement outside the classes "is charged to vep-rs in
   both figures, whatever its cause" (L612).
2. **Rules recognise shapes, not names.** Each class is set aside by a predicate that checks the
   exact shape:
   - **Defect A.** The rule takes a pair only when vep-rs's set equals VEP's plus
     `splice_region_variant`. It is "deliberately narrower than the family of splice
     differences" (defect-a.md L107-113).
   - **Defect E.** Both expected term sets are derived from the transcript cache. "A vep-rs over-
     or under-annotation matches neither and stays charged" (defect-e.md L189-194).
   - **Annotation-store classes.** Only one direction is set aside: vep-rs fills a value where
     VEP has none. A differing value stays a difference (docs/plugins/annotation-store-divergences.md L93-99).
3. **Missing evidence leaves a difference open.** Without the cache or the FASTA a rule takes
   nothing, and the row stays charged or becomes `unexplained_residual` (tools/vep-golden-corpus
   README L1099-1108; tools/vep-sv-compare README L312-336). Where a tool cannot recognise the
   shape, it counts it and sets nothing aside (defect-j.md L113; defect-p.md L174, L280). One
   honest exception is stated: without the cache, the coding-end classes of the tuple comparator
   can set aside a wrong start or stop term (tools/vep-outputs-compare README L575).
4. **No unexplained rows may be committed.** No committed golden manifest may carry
   `unexplained_residual`; a test refuses it (CHANGELOG 0.6.0, Fixed; v0.6.0.md L396).
5. **Stale documentation fails.**
   - A documented row that vep-rs writes another way "is a stale divergence, reported as a
     difference" (L718).
   - A manifest item must state how many rows stay alike (`rows_alike`); a wrong count is a stale
     line.
   - "a divergence the manifest documents that no entry shows" turns the run red
     (tools/vep-formats-compare README L119-148).
   - A requested class that set nothing aside is listed under `masks.unused` (L160-161).
6. **Code changes must name the divergence they touch.** "Every documented divergence names the
   code and tests that implement it ... and the admission check refuses a change to that code
   declaring no divergence touched" (v1.0.0.md L403). Every issue and pull request must certify
   whether it touches an entry (L5).
7. **Doubtful inputs are not called malformed.** The malformed-input section admits an entry only
   if the input breaks its format's specification or documented contract: "An entry in doubt ...
   is not listed here" (L525).
8. **Counts need a source.** "Every count the pages state is backed by a committed record, test
   or data file" (v0.6.0.md L370).

Our reading: rules 1 to 5 are mechanical and strong. The weak point is the judgement itself.
That Ensembl VEP is wrong is decided by the porting side and its agents, and no page read here
says a defect was reported to, or confirmed by, the Ensembl developers.

**Upstream fixes.** Ensembl did fix several behaviours, and the repository follows.
- Defect C was corrected in VEP 116. Paper classes 6 to 8 are retired, and class 5 now names
  records VEP drops. The page now calls what remains "a difference of coverage", not a defect
  (defect-c.md L3-9).
- Defect D was corrected in 116.1. Classes 9 and 10 are retired (defect-p.md L30).
- Four entries corrected in 116.3 left the index with their pages and reproductions (CHANGELOG
  1.0.0, Removed).
- A class corrected upstream stays in the tables with the release that corrects it
  (`CORRECTED_IN`). It is applied only under earlier references; under the correcting release,
  its rows count as differences and are named under `masks.corrected` (tools/vep-formats-compare
  README L163-181).

**A small inconsistency.** The index still counts Defect C among "the fifteen defects" (L7).
Defect C's own page calls it corrected, and what remains "not a defect" (defect-c.md L5).

### 5.3 When a later check shows vep-rs, not the original, was wrong (question 2)

- **The fix follows Ensembl VEP.** Each fixed entry names the VEP mechanism vep-rs now follows
  (CHANGELOG 0.3.0, 0.3.1). It does not become a divergence.
- **The release notes say who should run again.** Examples: "re-run any filter whose 0.5.0
  result is kept" (v0.6.0.md L250), and "build it again" for caches (v1.0.0.md L23-26).
- **Masks found too wide are narrowed,** and the run then turns red
  (`merged_same_stable_id_collapse`, v1.1.0.md L66; `gxf_reverse_strand_utr_sequence`, CHANGELOG
  1.0.0).
- **Pages and counts are corrected openly.** "Two counts are corrected" (CHANGELOG 0.6.0). In
  1.0.0 the pages "correct or complete their worked records, counts, bounds and definitions"
  (v1.0.0.md L367).
- **A changed entry is re-traced.** It is "traced to its mechanism again before its row and its
  reproduction are rewritten" (intended-divergences.md L45).
- **The reverse also happened.** Before 0.3.0, vep-rs copied VEP's breakend mate rows. From 0.3.0
  it departs, and the page names what that costs the raw figure (defect-e.md L203).
- **Not found.** Among the pages read, no intended divergence was withdrawn because vep-rs turned
  out to be wrong.

### 5.4 Automated comparison (question 3)

**What is compared.**

| Tool | Unit compared | What counts as a difference |
|---|---|---|
| `vep-outputs-compare` (SNP/indel) | tuple (Location, Allele, Feature, Feature_type, Consequence set) | any tuple on one side only; one-sided rows written to `discordant.tsv` and, after masks, `discordant_open.tsv` (scripts/concordance/README) |
| `vep-sv-compare` | the same tuple, per file and pooled over 16 files per assembly | as above. Plus three stops: a truncated output row ends the run; a vep-rs structural row that no skip route explains stops it; so does a disagreement between records and outputs (README L200, L454-478; defect-c.md L246-250) |
| `vep-formats-compare` | every field of every row, verbatim, in default, tab, VCF, JSON and Parquet | a field differing after masks; an entry on one side only; a documented divergence no entry shows; entries in another order unless `--unordered`; a floor of populated rows not met (README L140-148) |
| `vep-golden-corpus classify` | the corpus's VEP rows against vep-rs's | each set VEP writes on a key vep-rs does not; a field difference takes the first of 27 classes asked in order, else it is unexplained (README L755-857) |
| `vep-plugin-pairs score` | plugin tuple (Location, Allele, Feature, field, value) | any value outside a declared class (docs/plugins/reproducing-concordance.md L6-13) |
| `vep-cache-diff` | two JSON caches, member by member | counts of matched and differing fields (README L1-25) |

**Golden corpora.**
- **Contents.** For every consequence set observed on the benchmark data, a corpus holds an
  exemplar record, VEP's output in four formats, a pruned cache and a manifest (docs/developers/golden-corpus.md L15-36).
- **Size.** Each corpus stays under 15 MB, held by a test (L126).
- **Identifiers.** Identifiers under restricted terms are replaced by made-up ones (tools/vep-golden-corpus README L337-356).
- **Generated files.** Files a corpus does not commit record their command and sha256 and are
  checked again (README L696-753).
- **Classification.** It is run "against the pinned vep-rs binary" (golden-corpus.md L94-117).

**Plugins.**
- Ten plugins whose data are licensed are scored only on synthetic tables (reproducing-concordance.md L17-27).
- Outputs whose order depends on Perl's hash order are compared as sets.
- For UTRAnnotator, the reference is re-run under five fixed hash seeds before a class is
  decided (L274-310).
- Our reading: several plugin classes "apply to none of" the corpora's rows. Those rules are
  written and unit-tested, but no committed data exercise them (annotation-store-divergences.md;
  alphamissense-sibling-allele-rows.md L122).

**Removed or changed before comparing.**
- **Input preparation.**
  - Contig names are made to match the cache.
  - A filter keeping only the canonical contigs (1-22, X, Y, MT) is on by default.
  - The manifest records `variants_dropped_non_canonical` and an output sha256 per file
    (tools/vep-prepare-benchmark-vcfs README L40-69, L197-226).
  - Genotype columns are dropped (scripts/README L133-138).
  - The same preparation is applied to both sides, because otherwise "Raw GRCh38 chr21 inputs
    score F1 = 0" (scripts/README L117-120).
- **SV comparator normalisation** (tools/vep-sv-compare README L220-254):
  - `chr` is dropped in any case.
  - `M` becomes `MT`.
  - Coordinates are read as numbers.
  - Consequences are read as a set.
  - Another engine's symbolic tokens are mapped on the scored side only: "The reference side is
    never mapped" (L232-254).
- **Header lines** with a time, a path or a version are not compared (CHANGELOG 0.1.0).
- **Groups written alike on both sides** are held back unparsed. "A digest only routes": the text
  itself is still compared (tools/vep-formats-compare README L183-231).

**Making sure the comparison can fail.**
- **Stub engines inject faults.** Stub engines (a stub docker, a stub vep, a stub bcftools)
  inject faults to prove each fail-closed gate fires. Minimum counts of passing checks per test
  file are asserted, "so a test file that silently ran nothing cannot pass" (ci.yml L411-487).
- **Python test files.** The collected count is asserted per file, because a file that fails to
  import "reports zero failures" (ci.yml L312-389).
- **Skips cannot hide failures.** Optional tools (tabix, bigtools) are installed so that a skip
  cannot hide a regression. Round trips that would skip fail instead under
  `VEP_ROUND_TRIPS_MUST_RUN=1` (ci.yml L114-117, L329-339).
- **Comparator ports.** The Rust comparators replaced Python ones. They were held byte-identical
  to the Python versions over fabricated output pairs, with every CPython byte rule written into
  the contract (tools/vep-outputs-compare README L94-109; v0.6.0.md L482).
- **Rule tests.** Each rule has unit tests that it "takes and refuses". Classify tests include
  "the nearest rows it leaves unexplained" (tools/vep-outputs-compare README L720-755;
  tools/vep-golden-corpus README L2085-2087).
- **Guarded failure modes** (tools/vep-outputs-compare README L111-154):
  - **Unsorted keys** end the run with no summary: "Past such a key the merge would count a key both
    sides hold as missing and as extra at once".
  - **Partial output**, after any stop, is renamed `.partial`.
  - **Empty input:** a ratio over no tuple is 0, so two empty sides score F1 = 0, not 1.
- **Committed goldens.** "Nothing regenerates the goldens" for the tuple comparator and the input
  preparer, and "Nothing regenerates them" for the golden-corpus tool (READMEs, last lines). `vep-sv-compare` and
  `vep-cache-diff` instead regenerate goldens from the tool's own output, so that a diff shows
  the change. Our reading: those two goldens guard against regressions, not against an
  independent truth.
- **A different convention.** `vep-cache-diff` reports a match rate of 1 when nothing is shared
  (README L205), unlike the F1 rule of 0.
- **What CI does not do.** CI never runs Ensembl VEP. It compares against committed reference
  outputs, and scores one plugin corpus whose printed rows are held to committed ones (ci.yml
  L281-297). The VEP image used for references is pinned by digest. A moved tag is refused, "so a
  moved tag cannot produce a reference under this name" (scripts/concordance/README L371-382;
  genome-check.yml L87-104).

## 6. Benchmarks

vep-rs.md covers the published benchmarks. Three additions from the files read here:
- "the published wall times had no plugin enabled" (docs/developers/writing-a-plugin.md L517-533).
- v1.1.0 states it ran 0.80 to 1.37 times as long across the structural-variant sets, "the
  largest on a set the release record lists as unstable" (v1.1.0.md L36). An honest report of a slowdown.
- The ClinVar GRCh37 reference behind the published values used cache 113, not 115. The cache
  115 regeneration reproduces it "key for key" (scripts/README L179-181).

## 7. Figures and tables, and how numbers are kept in line (question 5)

- **Docs sentences.** "The Rust tests assert sentences of README.md as they do the pages under
  docs/" (ci.yml L54-60). Many CHANGELOG items say a test now holds a page's counts. Examples:
  "271 entries in 10 corpora"; "593 entries in 19 corpora" (CHANGELOG 1.0.0).
- **Generated pages.** The home page is written whole from a template and the release's records
  (scripts/README L569; CHANGELOG 0.6.0). The release figure is drawn from provenance records,
  and a test holds the committed figure to the README and results pages (scripts/README L578).
  Release bodies are rendered from repository files (release.yml L501-513).
- **Published values.** "Every published value also re-derives without a run" from the committed
  CSV files: raw F1 = 2I/(A+B); adjusted F1 by subtracting masked pairs (scripts/README L56-74).
  Counts are deterministic: a re-run on the same binary, cache, FASTA, inputs and reference
  "reproduces the committed tuple counts exactly" (scripts/README L263-265).
- **The divergence index** must name the current reference release in every "Verified against"
  cell; `--check` refuses any other (intended-divergences.md L47).
- **Word caps.** These hold the README to 2,000 words and the index to 4,500 words of prose (CHANGELOG 0.6.0, 1.1.0).
- **The paper's version.** Under `--reference-release 115.2` the comparators "write exactly the
  reports they wrote for the paper" (intended-divergences.md L781). The release workflow states
  that "the paper reports the binaries it measured by md5, and those are different builds"
  (release.yml L484-487).

## 8. How the documents are built

- **Release notes.** Each release has a hand-curated note under .github/release-notes/, rendered
  into the draft release by a script. Since 1.1.0, CHANGELOG items come from changelog.d/ fragments.
  An outside pull request that edits CHANGELOG.md is closed (v1.1.0.md L91-92). Changelog bullets
  are capped at 30 words (CHANGELOG 0.6.0).
- **Divergence pages.** One page per defect or difference, cross-linked to the index. The pages
  give VEP source lines at release/116.3 and a reproduction command.
- **The site.** It shows the latest release's pages. Pull requests build the site, check links
  and word caps, and deploy nothing (pages.yml L3-22).
- **Builds.** Build inputs are pinned: commit, lockfile, training profiles and binary digest.
  "This workflow never trains" (release.yml L9-15, L51-55).
- **Container images.** Tags are created last, "so a tag never names an image that failed its
  smoke test" (docker.yml L27-30).

## 9. Limits

- **How errors were found.** The provenance of most fixes is lost inside one large pull request
  per release. The history cannot say which test or report found which error.
- **Who judges.** The porting side alone decides that Ensembl VEP is wrong. Section 5.2.
- **Data that only fixtures show.** Licensed-data plugins are shown to agree only on synthetic
  tables (reproducing-concordance.md L17-27). Several coded classes touch no committed row.
- **The reference has limits too.** In the container, LoFTEE's ancestral-allele check never runs
  (no samtools). On GRCh37 the VEP side dies on some records, which then count as vep-rs-only
  (writing-a-plugin.md L797-833).
- **Volume.** 227 pages, one of 50 KB, much of it on inputs no real file has. An example is the
  octal reading of zero-padded GFF coordinates (gxf-malformed-coordinate-line-refused.md
  L414-485). Our reading: the volume makes complete human review unlikely and may hide the few
  entries that matter on real data.
- **Our own limits.** We read 27 of the 227 pages; the other 200 we know by title only. We did not
  read the reproduction files, the class tables or the code, so we did not check that the rules
  behave as the READMEs say.

## 10. What it means for us: practices before the freeze (question 6)

These are practices our port-tool and review-port skills do not yet ask for. Those skills already
cover:
- named, switchable and counted corrections
- the NOTES "Upstream:" mark
- a held-out review by another model, whose first run is the result
- a planted difference the comparison must catch
- charts from committed tables
- release notes saying who should run again

1. **A fixed page per correction, with the original as its own witness.** The template of section
   5.1 (intended-divergences.md L616-618; defect-a.md L93-103; defect-b.md L142-154). Why: our
   CORRECTIONS files say what changed, not why the original is wrong. The strongest evidence a
   reader can check is the original contradicting itself on an equivalent input: a split record,
   another spelling, another order. The supplement should carry one such page per correction.
2. **A frequency, a denominator and a tier for every correction**, measured on the benchmark data
   (intended-divergences.md L19-37). Why: a reader needs to know whether a correction touches one
   run in a million or every run. Our corrections are counted per run in the log, but not
   summarised over a stated dataset.
3. **"Explained" only by a rule that checks the exact shape and needs its evidence.** Everything
   else is unexplained (defect-a.md L107-113; defect-e.md L189-194; vep-golden-corpus README
   L1099-1108). Why: our default-versus-exact tests (pwcoco_fast's sorts identical, explained,
   unexplained) should not accept a difference because it sits on a listed row or record. They
   should recompute the expected corrected value.
4. **Stale documentation fails the test.** A documented difference that no longer occurs, or
   occurs a different number of times, turns the run red (vep-formats-compare README L119-148;
   intended-divergences.md L718). Why: before the freeze, fixes will land fast, and CORRECTIONS
   lines can outlive the behaviour they describe.
5. **Re-check each correction against every new upstream release, and retire it with a "corrected
   in" version** (intended-divergences.md L45-47; vep-formats-compare README L163-181; CHANGELOG
   1.0.0 Removed). Why: our originals (R and Python packages) keep releasing. The paper should
   say which upstream version each correction was checked against, and a correction that
   upstream has fixed should leave the list on the record, not silently.
6. **Minimum test counts per test file, and no silent skips in CI** (ci.yml L114-117, L312-389,
   L411-487). Why: review-port finds tests that cannot fail by reading them once. A count floor
   checks it on every push, including a test file that imports nothing or a test that skips for
   a missing tool.
7. **Comparison tools that stop rather than shrink.** A truncated row, unsorted keys or a missing
   file ends the run; partial output is renamed; F1 over nothing is 0 (vep-sv-compare README L200,
   L269; vep-outputs-compare README L111-154). The bugs in section 3.2 show the need. Why: the
   one-byte check of review-port proves a comparison sees a difference, not that it fails on a
   broken run.
8. **Record what input preparation drops,** with counts and checksums in a manifest
   (vep-prepare-benchmark-vcfs README L40-69, L197-226). Why: our benchmarks filter variants,
   samples and chromosomes before comparing, and the counts dropped belong in the supplement.
9. **Pin the original's own nondeterminism when making reference outputs, and compare unordered
   fields as sets** (golden-corpus.md L38-61; individual-allele-order.md L3-7; reproducing-concordance.md
   L274-310). Why: the R and Python originals have random seeds, thread-dependent sums and
   hash-ordered output. Without pinning, reference outputs cannot be made again, and order
   differences either fail the comparison or end up masked.
10. **Keep the paper's numbers reproducible after the freeze,** and say when released binaries
    differ from measured ones (intended-divergences.md L781; release.yml L484-487). Why: our tools
    will keep changing after the paper is written. A mode or tag that rewrites the paper's exact
    tables, and an open statement of which build was measured, avoids the gap vep-rs.md found
    between the paper and the current README.

**Also worth taking,** but smaller: an admission check that refuses a change to correction code
when the pull request names no correction (v1.0.0.md L403).

## 11. Open questions

- Did the authors report any of the fifteen Ensembl VEP defects upstream? The retirements of
  Defects C and D followed Ensembl's own releases. The files read do not say whether vep-rs's
  reports played a part.
- How were the about 720 fixes found: by which test, run or report? The git history (commits
  inside each large pull request) might tell, but we did not read it.
- Do the 200 unread divergence pages follow the template and the narrow-rule practice as well as
  the 27 read?
- Does any person review the divergence pages, or only the release page?
- Do the class predicates in code match their README descriptions? Not checked; we read no code.

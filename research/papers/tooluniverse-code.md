# ToolUniverse, the code: its statistical-genetics tools, how they are tested, and what that means for us

## 1. Header

- **What was read.** The ToolUniverse repository (github.com/mims-harvard/ToolUniverse):
  - a snapshot of the main branch, downloaded in December 2026, with 7,468 files;
  - package version 1.6.4 (`pyproject.toml`).
  - The snapshot has no git history, no `.github/` folder and no `tests/` folder. The upstream tests were read separately (section 5).
- **Licence.** Apache 2.0 (`LICENSE`).
- **Peer review.**
  - The code itself is not peer reviewed.
  - The platform is described in a Nature Methods paper of 7 December 2026, doi 10.1038/s41592-026-03412-3 (`README.md`).
  - That paper and its supplement are covered in the note on the papers, `research/papers/tooluniverse.md`.
  - That note describes release v1.3.1; this snapshot is later.
- **Read by:** Claude Opus 5.5 (claude-opus-5-5), 16 December 2026.
  - **Read in full:**
    - every statistical-genetics implementation in `src/tooluniverse/`:
      - colocalisation, fine-mapping, Mendelian randomisation;
      - population genetics, S-PrediXcan, meta-analysis;
      - the VCF statistics wrapper, Ensembl LD, LDlink, OpenGWAS;
      - the LDSC remote tool with its README, requirements and JSON definition;
    - the JSON definitions of these tools;
    - the look-up wrappers that touch genetics: GWAS Catalog summary statistics, PGS Catalog, FinnGen, PheWeb and Genebass, GTEx (API v2), EpiGraphDB;
    - the skills:
      - `tooluniverse-gwas-finemapping` (with `python_implementation.py` and its test);
      - `tooluniverse-mendelian-randomization`;
      - `tooluniverse-polygenic-risk-score` (all files);
      - `tooluniverse-gwas-snp-interpretation` (all files);
      - `tooluniverse-pathway-disease-genetics`;
      - `tooluniverse-population-genetics` (with its calculator script);
      - `tooluniverse-statistical-modeling` (all 23 files: skill, references, scripts, test);
      - `setup-ldsc-remote-tool`;
      - `devtu-benchmark-harness` (skill, all scripts, `references/`, `evals/`);
    - the general files:
      - `README.md`;
      - `examples/benchmarks/README.md`, the LAB-Bench folder and the Tool Finder folder (all seven scripts and the README);
      - `benchmarks/bixbench/` (README and all scripts);
      - `examples/case_studies/README.md`;
      - `scripts/README_TEST_ALL_TOOLS.md`, `scripts/RELEASING.md` and `scripts/BUILD_TOOLS_GUIDE.md`;
      - `scripts/remote_validation/` (all scripts and the README template);
      - `src/tooluniverse/remote_resident/STANDARD.md` (2,228 lines);
      - `skills/README.md`;
      - `pytest.ini` and the git hooks.
    - From the upstream repository (main, commit 40bbf70, 14 December 2026), read separately:
      - the eight unit tests that touch the genetics tools (section 5);
      - the CI workflow `tests.yml`;
      - the file list of the commit, compared with the snapshot by a script of ours.
  - **Read in part:**
    - `scripts/test_new_tools.py`: the pass/fail logic.
  - **Not read:**
    - the other ~2,700 tools and ~220 skills;
    - `plugin/` and `plugins/`, which repeat `skills/`;
    - `src/tooluniverse/epigenomics_tool.py`: its one hit for our word list is "ftplink", a download link;
    - the other ~1,800 upstream test files and the upstream `docs/`, apart from their names;
    - the git history;
    - the web site.
  - **The originals we compared with:**
    - coloc 5.2.3, from its source;
    - CBIIT/ldsc, from a clone of branch `ldsc313`;
    - TwoSampleMR 0.7.14, `R/mr.R` in full. Its `harmonise_data` and the mode-based estimators are in other files, which we did not read; statements about them say "from memory".
  - **Our own side:** the README of each of our eleven tools and the skills `port-tool` and `review-port`, all in full; the agent guides and validation reports of coloc_fast and mr_fast in full; the agent guides of ldsc_fast, plink_fast and popkin_fast searched for single points only.
  - **Not checked by a person.**
- **Our own computations.** A small script of our own computes the worked examples in this note: made-up inputs or the tools' own test inputs, with the formulas retyped. It imports nothing from ToolUniverse. Its numbers are marked "(ours)".

## 2. In short

1. ToolUniverse mostly looks things up. For statistical genetics:
   - it fetches results others computed (GWAS Catalog, Open Targets, FinnGen, GTEx, Genebass, EpiGraphDB);
   - it computes little itself. None of the six genetics look-up wrappers we read computes a statistic locally; fine-mapping results arrive precomputed from FinnGen (SuSiE, FINEMAP), GTEx (DAP-G) and Open Targets.
2. Six small methods are re-implemented in Python:
   - coloc's approximate Bayes factor colocalisation;
   - single-variant fine-mapping;
   - three Mendelian randomisation (MR) estimators;
   - a Hardy-Weinberg test;
   - an FST;
   - S-PrediXcan.
3. Only LD score regression (LDSC) runs the original program, as a remote service. Its own status note says biological validation is incomplete.
4. **The formulas are tested; equality with the original programs is not.**
   - Our snapshot lacks the `tests/` folder, but upstream has it (main, commit 40bbf70, read for this note). Every file the two share is byte-identical.
   - Upstream unit tests, run in continuous integration on every push, check the genetics tools' mathematics: known answers on noise-free data, limiting cases such as PP4 > 0.8 for a shared peak, posteriors that sum to 1, a hand-derived FST.
   - None of them compares a result with the output of coloc, TwoSampleMR or another original program. Such property tests cannot show a different default or a different p-value distribution, which is where the tools differ from the originals.
   - Separately, the repository's general tool harness counts an example as passing when the call returns "success" and the output fits a schema. The test inputs in the tool definitions carry no expected outputs.
5. Reading both sides, the formulas mostly agree with the originals. The defaults and the steps around the formula do not:
   - **colocalisation:**
     - one prior standard deviation (0.15) for every trait type;
     - no estimate of the trait's standard deviation;
     - no prior adjustment above 10,000 SNPs;
     - no matching of SNPs by name;
   - **MR:**
     - the MR-Egger p-value from the normal distribution, where TwoSampleMR 0.7.14 uses a t distribution (disclosed by the author: the module docstring says p-values use the normal approximation and that MR-Egger p-values are approximate with few instruments);
     - first-order weights for the weighted median, where TwoSampleMR uses second-order weights held fixed in the bootstrap;
     - p-values that round to 0 beyond |z| ≈ 8.3;
   - **fine-mapping:** no null hypothesis, so a credible set comes back even when there is no signal;
   - **FST:** the skill's fallback script gives 0.97 where the tool gives 0.40. The tool once had the same error; it was fixed there and guarded by a test, and lives on in the script, a second copy of the formula.
6. The fine-mapping skill does not run SuSiE. It fetches precomputed credible sets, and its gene-level path is an unfinished stub.
7. ToolUniverse is candid about these limits:
   - its supplement says registration does not establish "algorithmic equivalence";
   - its LDSC page says sharing does not "prove scientific accuracy".
8. Offering our ports through ToolUniverse looks technically small: a Python class and a JSON definition per tool, or a remote server as for LDSC. coloc_fast, mr_fast and ldsc_fast are the natural first three. Whether to do it is for people to decide; it is not in the outline of #103.
9. For the model comparison (#105), its benchmark harness is a partial model:
   - it records time and turns per question, but no model name, tokens or cost, and runs each question once;
   - its grader counts a reply as right when any number in it is within 5% of the answer;
   - one skill holds a number range that matches a benchmark item and that its memorisation check does not catch; whether this affected any score is unknown (section 6).

## 3. Claims and their evidence

| # | Claim (where) | Evidence in the code | Strength |
|---|---|---|---|
| T1 | `Coloc_abf_test` is "Bayesian colocalization (coloc.abf, Giambartolomei 2014)", "Pure-compute (no R, no LD matrix)" (`src/tooluniverse/data/colocalization_tools.json`) | Formula as in coloc (section 5.1); defaults and data handling differ; upstream unit tests check limiting cases (PP4 > 0.8, sums to 1), none compares with coloc | Formula: supported by reading and by property tests. Equivalence: not shown |
| T2 | `MR_estimate` "reimplements TwoSampleMR's core estimators" (`mendelian_randomization_tools.json`) | Three of TwoSampleMR's six default methods (`mr_method_list`); IVW equal in algebra; Egger p-value and weighted-median weights differ, by both sources (section 5.2). Upstream tests check noise-free recovery and allele-flip invariance, not TwoSampleMR's output | Estimates: supported. p-values and weighted median: differ from TwoSampleMR; the docstring discloses the normal approximation |
| T3 | The MR skill: "verified live: ... IVW estimate of 0.520, se 0.062, p=8.4e-10" (`skills/tooluniverse-mendelian-randomization/SKILL.md`, l.107) | On the tool's own test input the current code's IVW p is 0. 8.4e-10 is the weighted-median p-value (ours, section 5.2) | The quoted triple mixes two methods |
| T4 | `PopGen_fst` is Weir-Cockerham 1984 theta (`popgen_tool.py`) | Close to WC84 on a worked example: 0.397 against 0.400 (ours); an upstream test checks a hand-derived value and documents an earlier error that was fixed. The skill's fallback script still has that error and gives 0.971 | Tool: supported. Skill script: wrong |
| T5 | The fine-mapping skill covers "SuSiE, FINEMAP" (`tooluniverse-gwas-finemapping/SKILL.md`, frontmatter) | It fetches Open Targets credible sets; nothing runs SuSiE (section 5.4) | Not supported as computation |
| T6 | The SNP interpretation skill is "PRODUCTION READY", "Test Coverage 100%", recommended for "Clinical genetics" (`tooluniverse-gwas-snp-interpretation/FINAL_VERIFICATION.txt`, l.5, 76, 108) | Tests are live calls with structural asserts; the credible-set query hard-codes the alleles C>T for every SNP (section 5.6) | Not supported |
| T7 | LDSC: CBIIT ldsc ran "through live loopback MCP" and returned "finite parsed statistics"; real panels and "biological validation remain incomplete" (`src/tooluniverse/remote/ldsc/README.md`, status) | Runs the original; parses its log with regular expressions that fail on scientific notation (section 5.3) | The status note is accurate and modest |
| T8 | Tests "validate" tools (`scripts/README_TEST_ALL_TOOLS.md`) | In that harness, a pass means the call returned success and the output fits `return_schema` (`scripts/test_new_tools.py`, l.430–530). The separate upstream unit tests of the genetics tools do check numbers, against hand-derived answers | The harness checks that tools run; the unit tests check formulas; nothing checks against the original programs |

## 4. Methods: how the code was made

### AI models

- The repository runs its benchmarks with agents:
  - LAB-Bench uses Claude Code with Opus 4.8 and Codex with GPT-5.5 (`examples/benchmarks/labbench/README.md`).
  - Tool Finder generates and judges its queries with gpt-5 (`examples/benchmarks/tool_finder/common.py`, l.86–87).
- The improvement loop is agent-driven:
  - `skills/devtu-benchmark-harness/SKILL.md` sends each benchmark failure to a named skill and says "do NOT fix manually" (l.28; also l.125);
  - those skills are `devtu-fix-tool`, `devtu-create-tool`, `devtu-optimize-skills` and `devtu-self-evolve`;
  - none of the four is in the snapshot.
- The skill template `skills/create-tooluniverse-skill/SKILL.md` prescribes a "7-Phase Workflow" with "100% test coverage before docs". In that workflow, testing a tool means calling it and checking the response format (Phase 2).

### Traces of generated code and documents

- **`FINAL_VERIFICATION.txt` of the SNP interpretation skill:**
  - it lists 11 files it says it created, and four of them are not in the repository (README.md, SKILL_SUMMARY.md, SKILL_TESTING_REPORT.md, COMPLETION_REPORT.md);
  - it gives line counts that do not match: implementation "229 lines", actual 303; SKILL.md "350+", actual 228;
  - it ends "COMPLETE AND APPROVED FOR PRODUCTION USE".
- **The PRS skill's test writes its own report.** The report is dated 2026-02-13 and says the skill is "fully validated" (`tooluniverse-polygenic-risk-score/test_skill_comprehensive.py`).
- **Test scripts add a hard-coded absolute path to one developer's home folder to `sys.path`:**
  - `tooluniverse-gwas-snp-interpretation/test_*.py`;
  - `tooluniverse-polygenic-risk-score/test_*.py`.
- **Code comments narrate past bugs at length.**
  - Examples: `finngen_tool.py`, `_get_variant_finemapping`; `pheweb_phewas_tool.py`, the Genebass class ("4,529 of them came back without one").
  - In `scripts/test_new_tools.py`, two comments in one success path give opposite rules on unwrapping the response envelope (l.458–475 against l.497–509).
  - Our reading: this is how code reads after many rounds of agent edits.
- **A backup file is committed:** `scripts/test_all_tools.py.backup`.
- **The GPU standard says it is written by agents.** `remote_resident/STANDARD.md` records that "this standard is worked by agents" (section 4), that providers were "brought up by one agent each, with the GPU serialized" (sections 16–18), that a wrong premise came from "a brief" (section 13), and that "a shared scratchpad is shared" between parallel agents (section 18).
- **A generator rescued from a session.** `scripts/remote_validation/generate_provider_readme.py` says its predecessor "lived in a session scratchpad that is now gone, which is the third time something load-bearing has done that".
- **The benchmark loop is "attempt → fail → fix → retest"** (`devtu-benchmark-harness/scripts/solve_one.sh`), with the fix made by an agent between attempts.
- **Rules that contradict each other inside one skill.** `tooluniverse-statistical-modeling/SKILL.md` defines the percentage reduction of an odds ratio as (1 − OR) × 100% and warns against (unadjusted − adjusted)/unadjusted. Its own `EXAMPLES.md` (Example 3), `QUICK_START.md` (Example 6), `references/common_patterns.md` (Pattern 3), `references/logistic_regression.md` and `test_skill.py` use the formula it warns against. Our reading: a rule added after a benchmark failure, without the older files being brought in line.
- **The pre-push hook blocks some agent byproducts** (`.githooks/pre-push`):
  - session documents in the project root (`*_SUMMARY.md`, `*_REPORT.md`, `AGENT_*`, `DEVTU_*`, `FIX_*`);
  - root-level test scripts;
  - each blocked file is to be moved to a git-ignored `temp_docs_and_tests/`.
  - The hook checks the root only. Generated reports inside skill folders (above) are not caught.

### People's part, costs, time

- **People.**
  - The README names leaders and contributors.
  - Who reviewed which tool is not recorded in the code.
  - With no git history in the snapshot, commit authorship and commit hygiene cannot be judged from it.
- **Time.** Stated only for benchmarks:
  - BixBench "6–10 hours for the full set";
  - Tool Finder encoders from 2 to 36 minutes.
- **Costs.** No token or money costs are given, and the benchmark harness records none (section 6).

## 5. How equality with the original was checked

**In short: the formulas of the re-implemented methods are tested against hand-derived answers; equality with the original programs is not checked anywhere we looked.**

- **The upstream unit tests.** Our snapshot has no `tests/` folder. The upstream repository has one (main, commit 40bbf70 of 14 December 2026; file list and the eight relevant tests read for this note). All 7,466 files that the snapshot and that commit share are byte-identical; the snapshot lacks only `tests/` (1,819 files), `docs/` (1,392), `.github/` (22) and a few dot-files.
  - The tests of the genetics tools are unit tests (`tests/unit/`), and the workflow `.github/workflows/tests.yml` runs them on every push and pull request to main (l.264–269).
  - `test_colocalization_tool.py`: a shared peak gives PP4 > 0.8 and the right SNP; distinct peaks give PP3 > 0.8; one trait only gives PP1 > 0.8; posteriors sum to 1.
  - `test_finemap_abf_tool.py`: a dominant SNP gets PIP > 0.95; two equal SNPs split about 0.5 each; the set reaches its coverage.
  - `test_mendelian_randomization_tool.py`: on noise-free data (outcome = 0.5 × exposure) IVW, Egger and the weighted median return 0.5 to 1e-9, the intercept and Q are 0; a constant pleiotropic offset is recovered by the Egger intercept; the bootstrap SE is reproducible; `_norm_p(1.96)` is 0.05.
  - `test_mr_egger_allele_orientation.py`: Egger results do not change when coding alleles are flipped. It cites `TwoSampleMR::mr_egger_regression` in its docstring as the rule, but compares no output with it.
  - `test_popgen_fst_not_driven_by_sample_size.py`: a hand-derived FST of 0.7760, and a guard against an earlier error (section 5.5).
  - `test_spredixcan_tool.py`, `test_meta_analysis_tool.py`, `test_opengwas_mr_instruments.py` (HTTP mocked): closed forms, properties and allele handling.
  - None of them compares a result with coloc, TwoSampleMR, susieR, R's meta-analysis packages or PrediXcan. No test file name mentions TwoSampleMR, and there is no test for the LDSC tool.
  - **What such tests can and cannot show.** They pin the mathematics, fairly and usefully. They cannot show that a default differs from the original's (the prior SD, the trait type), or that the original computes its p-value from another distribution, because on noise-free data every choice gives the same estimate.
- The JSON `test_examples` hold inputs only.
- The general harness (`scripts/test_new_tools.py`, `run_tests`):
  - counts an example as passed when `status` is `success`, or when there is no status field, or when the result is not a dict;
  - then validates the data against `return_schema` with jsonschema (l.430–530);
  - compares no expected values.
- **How we first missed them.** `pytest.ini` names `tests/unit` and other folders absent from the snapshot, and `mendelian_randomization_tool.py`, l.215, exports a function "for tests". A first version of this note therefore said only that the snapshot holds no such test; the upstream folder has since been read. Our reading: the snapshot is probably a source archive from which `tests/` and `docs/` are excluded.
- **Inside the skills,** `skills/tooluniverse-meta-analysis/test_meta_analysis.py` checks the skill's own script against formulas retyped in the test (inverse-variance mean, Fisher z), not against R's meta-analysis packages.
- **Where exactness mattered, ToolUniverse calls the original.**
  - The statistical-modeling skill's spline script "Always shells out to Rscript so `splines::ns()` matches" (`tooluniverse-statistical-modeling/SKILL.md`, l.25). Both spline scripts (`scripts/r_natural_spline_regression.py`, `scripts/spline_model_compare.py`) write an R driver and run it with `Rscript --vanilla`; the second says Python's `patsy.cr()` "does NOT match".
  - The benchmark harness lists "pydeseq2 vs R disagreement" and "R ns() ≠ Python patsy" as known causes of wrong answers. Its rule is to prefer "R DESeq2 for dispersion" (`devtu-benchmark-harness/SKILL.md`, l.217, 219, 231).
  - Our reading: the project has met, in its own benchmarks, the failure our paper is about, and its answer was to call the original.

For each genetics tool, what it runs and how it differs from the original that our port reproduces:

### 5.1 `Coloc_abf_test` against coloc 5.2.3 (the original of coloc_fast)

Colocalisation asks whether two traits share one causal variant in a region. coloc scores each SNP with Wakefield's approximate Bayes factor (ABF): an approximation of how much more likely the data are if the SNP has an effect than if it has none. It combines these into five posterior probabilities, PP0 to PP4; PP4 is "one shared causal variant".

- **What ToolUniverse runs** (`src/tooluniverse/colocalization_tool.py`, `ColocalizationTool.run` and `_log_abf`, l.126–132):
  - lABF = ½·log(1−r) + ½·r·z², with r = sd_prior² / (sd_prior² + se²);
  - the five hypotheses combined as in coloc's `combine.abf`.
  - Defaults: `sd_prior` 0.15, `p1` = `p2` = 1e-4, `p12` = 1e-5.
- **What coloc 5.2.3 runs** (its source, `R/claudia.R`):
  - the same lABF in `approx.bf.estimates`, with `sd.prior` = 0.15·sdY for a quantitative trait and 0.2 for a case-control trait;
  - the same combination in `combine.abf`;
  - the same default priors, which agrees with coloc_fast's documentation.
- **Differences, by reading both sides:**
  1. **No trait type.** coloc takes `type = "quant"` or `"cc"` and sets the prior SD from it. ToolUniverse uses 0.15 unless the caller passes another value. Its JSON description says "0.2 common for case/control log-OR", so a case-control analysis gives coloc's answer only if the agent reads that and passes 0.2.
     - Worked example (ours): a weak shared signal on made-up numbers gives PP4 = 0.267 with SD 0.15 and 0.178 with SD 0.2.
  2. **No estimate of the trait's SD (sdY).**
     - For a quantitative trait whose SD is not given, coloc estimates it from MAF, N and the variances, with a warning (`sdY.est`, `process.dataset`).
     - ToolUniverse has no MAF or N input, so it always behaves as if sdY = 1.
     - Same example (ours): PP4 = 0.092 at sdY = 2 (prior SD 0.3), against 0.267.
  3. **No prior adjustment.** coloc lowers p1, p2 and p12 to 1/(n+1) when n·p ≥ 1, that is from 10,000 SNPs with the default priors (`adjust_prior`). ToolUniverse does not.
     - Worked example (ours): on a made-up region of 10,050 SNPs with a strong shared hit, the effect was negligible.
     - coloc_fast's bundled key has a case of exactly this size.
  4. **No matching of SNPs.**
     - coloc merges the two data sets by SNP name and stops if none are shared (`coloc.abf`).
     - ToolUniverse takes two lists in the same order and trusts the caller; `snp` is only a label.
  5. **No input checks** of the kind in coloc's `R/check.R`: duplicated SNPs, missing values, MAF out of range, the warning that varbeta may have been given as SE.
     - ToolUniverse only checks equal lengths and positive SE.
     - A NaN passes. A prior of 0 is silently replaced by the default (the code uses `or`).
  6. **No p-value input** (coloc can start from p-values and MAF).
  7. **Its own verdict.** `_interpret` labels results at PP4 ≥ 0.8 and ≥ 0.5, PP3 ≥ 0.8. coloc returns numbers, not verdicts.
- **Bits.** Our reading, not measured: even where the formula and defaults agree, numpy's summation order and maths functions will differ from R's in the last digits. coloc_fast's identity rests on reproducing R's own order.

### 5.2 `MR_estimate` and `OpenGWAS_get_mr_instruments` against TwoSampleMR 0.7.14 (the original of mr_fast)

Mendelian randomisation estimates the effect of an exposure on an outcome from genetic variants used as instruments. The tool takes four arrays: per-variant effects and SEs on the exposure and on the outcome.

- **What ToolUniverse runs** (`src/tooluniverse/mendelian_randomization_tool.py`):
  - **IVW, inverse-variance weighted** (`_ivw`, l.122–131): the weighted regression through the origin, with the SE multiplied by √max(1, Q/(n−1)).
  - **MR-Egger** (`_egger`, l.134–156): instruments oriented to a positive exposure effect, weighted regression with intercept, the same overdispersion floor.
  - **Weighted median** (`_weighted_median`, l.158–173; `_weighted_median_point`, l.199–212):
    - Bowden's interpolated median of the Wald ratios;
    - weights bx²/se_y² (first order);
    - a parametric bootstrap of 1,000 draws from `numpy.random.default_rng(0)`, in which the weights are recomputed from each draw.
  - Cochran's Q and I² (`_heterogeneity`, l.176–183), with no p-value for Q.
  - All p-values from `_norm_p` (l.47–49): 2·(1 − ½(1 + erf(|z|/√2))).
  - At least 3 instruments are required.
- **What TwoSampleMR 0.7.14 runs** (its source, `R/mr.R` at tag v0.7.14; also the mr_fast documentation, README l.187–188):
  - `mr_method_list` (l.111–300) marks six methods `use_by_default`: Wald ratio, MR Egger, weighted median, IVW, simple mode and weighted mode. `mr()` drops the Wald ratio when a pair has more than one SNP (l.75–76), so five run on a multi-SNP pair. `default_parameters` sets `nboot` 1000 (l.305–318).
  - `mr_ivw` (l.986–1006): weighted lm through the origin, SE divided by min(1, σ) (l.993), the same algebra as ToolUniverse's; p from `pnorm(..., lower.tail = FALSE)` (l.994); Q with its p-value. It needs 2 SNPs.
  - `mr_egger_regression` (l.567–637): orientation to a positive exposure effect, weighted lm with intercept, SE divided by min(1, σ) (l.610, 613), the same algebra as ToolUniverse's; **p-values from a t distribution with n−2 degrees of freedom** (l.611 slope, l.614 intercept).
  - `mr_weighted_median` (l.759–770): **second-order weights** 1/(se_y²/bx² + by²·se_x²/bx⁴) (l.765), passed unchanged to `weighted_median_bootstrap` (l.850–879), which redraws the effects from R's normal generator and **keeps the weights fixed**; p from `pnorm` (l.768).
  - `weighted_median` (l.820–834): the same interpolation as ToolUniverse's `_weighted_median_point`.
- **Differences:**
  1. **Coverage.** IVW, Egger and the weighted median: three of the six default methods, three of the five that run on several SNPs. Missing: simple mode, weighted mode, and the Wald ratio for one variant. ToolUniverse also needs 3 instruments for IVW, where TwoSampleMR needs 2, and gives no p-value for Q. The MR skill itself says MR-PRESSO, Steiger filtering and leave-one-out "still need the TwoSampleMR R package" (SKILL.md, l.107).
  2. **IVW** point estimate and SE: equal in algebra (ours: 0.5197, SE 0.0622 on the tool's test input).
  3. **MR-Egger p-values:** normal against t with n−2 degrees of freedom (`mr.R`, l.611 and 614).
     - The author discloses this. The module docstring says p-values "use the normal approximation (``math.erf``) to avoid a SciPy dependency; with few instruments treat MR-Egger p-values as approximate", and every result carries the note "p-values use a normal approximation" (`run`, metadata).
     - On the tool's test input (ours), the slope's p is 0.006 by the normal and 0.052 by t with 4 degrees of freedom. The two fall on opposite sides of 0.05.
     - The intercept's p is 0.725 against 0.743. The skill reports "p=0.73", which matches the code.
  4. **Weighted median:** first-order against second-order weights (ours: 0.5232 against 0.5237), and a numpy bootstrap that recomputes the weights from each draw, where TwoSampleMR keeps them fixed (l.765, 850–879). TwoSampleMR's bootstrap SE cannot be reproduced this way in any case, because R's generator is not used.
  5. **p-values underflow early** (a consequence of the disclosed `math.erf` choice; the docstring does not mention the underflow). The erf form subtracts two numbers close to 1, so it returns exactly 0 for |z| ≥ about 8.3 and is inaccurate a little before that (ours: 1.33e-15 against 1.24e-15 at z = 8).
     - On the tool's test input the IVW z is 8.36. The current code returns p = 0, where the normal tail gives 6.3e-17. TwoSampleMR computes the upper tail directly (`pnorm(..., lower.tail = FALSE)`, l.994), which does not underflow here.
     - The IVW, Egger and underflow figures of this section were recomputed independently by a second reader and agree.
     - The skill's "verified live ... IVW estimate of 0.520, se 0.062, p=8.4e-10" pairs IVW's estimate and SE with a p-value equal to the weighted median's p (ours: z = 6.14, p = 8.38e-10). Our reading: a mix-up in the skill text, or an older version of the code.
- **Harmonisation and instruments** (`src/tooluniverse/opengwas_tool.py`):
  - instruments come from the OpenGWAS web service (`/tophits`: p < 5e-8, clumping r² 0.001 in 10,000 kb, EUR), which matches TwoSampleMR's documented defaults (mr_fast README l.188);
  - outcome effects come with `proxies` 0.
  - `_harmonize` (l.107–124):
    - an outcome allele pair identical to the exposure's is "aligned";
    - a swapped pair is "flipped", with the beta negated;
    - anything else is dropped.
  - There is no strand flip and no handling of palindromic SNPs, and the tool says so in its output.
  - TwoSampleMR's `harmonise_data` defaults to `action = 2` (mr_fast README l.188). From memory, not checked (the function is not in `mr.R`): that resolves palindromic SNPs by allele frequency and drops the ambiguous ones.

### 5.3 The LDSC remote tool against CBIIT/ldsc (the original of ldsc_fast)

LD score regression estimates SNP heritability (h2) and genetic correlation (rg) from GWAS summary statistics.

- **What ToolUniverse runs** (`src/tooluniverse/remote/ldsc/ldsc_tool.py`): the original. It calls `python $LDSC_DIR/ldsc.py --h2` or `--rg` in a subprocess:
  - default reference `eur_w_ld_chr/` (l.139, 222);
  - timeout 1,800 s;
  - served on port 8013 by an MCP (Model Context Protocol) server built with `register_mcp_tool`.
- **Deployment.**
  - The setup clones branch `ldsc39` of CBIIT/ldsc with no pinned commit (`remote/ldsc/README.md`).
  - `requirements.txt` lists numpy, scipy, pandas and bitarray without versions.
  - ldsc_fast's original is branch `ldsc313`, commit 128f996, with pinned Python and packages (ldsc_fast README l.135 and l.300).
- **Parsing.** The numbers are taken from the log with regular expressions (l.151, 157–158, 237–241).
  - CBIIT/ldsc prints them through `s = lambda x: remove_brackets(str(np.matrix(x)))` (`ldscore/regressions.py`, l.20). numpy switches to scientific notation below 1e-4.
  - Only the p-value pattern allows `e`.
  - Worked example (ours), retyping both: "Genetic Correlation: 1.2e-05 (0.0321)" is parsed as rg = 1.2 with no SE. An h2 line whose SE is below 1e-4 is parsed as nothing.
  - Our reading: such values are rare in practice, but the failure is silent.
- **Scope.**
  - h2 and rg only. No munging (pre-munged `.sumstats.gz` are expected), no partitioned h2, no liability scale.
  - The tool's decorator promises "plus each trait's h2" for rg, but only rg, its SE and the p-value are returned (`run_ldsc_genetic_correlation`).
- **Status in its own words.**
  - Real population panels, public publication, cross-user isolation, broad concurrency "and biological validation remain incomplete" (`remote/ldsc/README.md`, status of 2026-08-16).
  - The setup skill: "The success path is source-checked but not runtime-verified here unless the status note explicitly says otherwise" (`skills/setup-ldsc-remote-tool/SKILL.md`).

### 5.4 Fine-mapping: `Finemap_credible_set` and the fine-mapping skill (against susieR, the original of susie_fast)

Fine-mapping assigns each variant in a region a posterior inclusion probability (PIP): the probability that it is causal. A credible set is the smallest group of variants whose PIPs add up to, say, 95%.

- **`Finemap_credible_set`** (`src/tooluniverse/finemap_abf_tool.py`):
  - Wakefield ABF with one causal variant: PIP = exp(lABF − logsumexp(lABF)), then a 95% set.
  - Its output note states the assumption: "PIP assumes exactly one causal variant in the region (no LD matrix used)". It sends multi-signal loci to "SuSiE/FINEMAP".
  - **Against coloc's `finemap.abf`:** coloc adds a null row ("no causal variant") with prior 1 − n·p1.
  - Worked example (ours) on a weak made-up locus:
    - ToolUniverse's PIPs add up to 1, with the top variant at 0.576;
    - coloc puts 0.9997 on the null.
  - So the tool always returns a credible set, even where there is no signal.
- **The skill `tooluniverse-gwas-finemapping` does not run SuSiE.**
  - Its description names "SuSiE, FINEMAP", but every path is a look-up of results others computed: Open Targets credible sets, the GWAS Catalog (`python_implementation.py`).
  - `_add_credible_sets_for_gene` is a stub that ends in `pass` (l.380), with the comment "For now, we'll skip this approach and use study-level queries instead". So `prioritize_causal_variants` never fills its credible sets.
  - Two parameters, `posterior_prob_threshold` and `disease_trait`, are never used.
  - Its test (`test_skill_comprehensive.py`) makes live calls and checks the structure of what comes back.
  - The skill's "Do-It-Yourself" section points to `Finemap_credible_set`, `Coloc_abf_test` and `SPrediXcan_associate`, each "Verified live" on a toy input. "Verified live" here means that a call returned values, not that they were checked.
  - **The documentation lags the code.** The same section says all three `GWASSumStats_*` tools "are dead" because EBI's old summary-statistics API answers 410 (`SKILL.md`, l.123). The code now serves two of them from the GWAS Catalog v2 API and keeps only the region query as a failure that explains where to go instead (`gwas_sumstats_tool.py`, `_get_region_associations`). Either way, no ToolUniverse tool delivers region-level summary statistics, so the DIY route starts from data the agent must find itself.
- **Other precomputed sources:**
  - SuSiE and FINEMAP credible sets from FinnGen, passed through with their method label (`finngen_tool.py`);
  - DAP-G credible sets from GTEx (`gtex_v2_tool.py`, `_get_finemapping_and_independent_eqtl`).
- **LD.** `ensembl_ld_tool.py` returns r² and D′, which are unsigned, while its docstring calls the region output "the LD matrix used as input to fine-mapping" (l.186). Our reading: SuSiE on summary statistics needs signed correlations, so this matrix cannot feed it.

### 5.5 Population genetics, S-PrediXcan and meta-analysis (no fast-genetics original; read for completeness)

- **`PopGen_fst`** (`src/tooluniverse/popgen_tool.py`). A two-population estimator from allele frequencies and sample sizes, with the n_c correction.
  - Worked example (ours) for p = 0.8 against 0.3 with 100 individuals each:
    - ToolUniverse 0.397;
    - Weir-Cockerham 1984 for diploids, with heterozygosity under Hardy-Weinberg, 0.400;
    - Hudson's estimator 0.403.
  - **The skill's fallback script disagrees.** `skills/tooluniverse-population-genetics/scripts/popgen_calculator.py`, `weir_cockerham_fst`, l.110–114, drops the n_c term and gives 0.971 for the same input.
  - **A fixed error that lives on in a second copy.** The upstream test `test_popgen_fst_not_driven_by_sample_size.py` records that `PopGen_fst` once omitted the (n_c − 1) factor, so that FST grew with sample size: frequencies 0.4 and 0.45 gave about 0.96 at n = 10,000, and 0.2 against 0.8 gave 1.0. The tool was fixed (`popgen_tool.py`, l.232–235) and the test guards it. The skill's script has the same denominator as the old tool, and no test covers it.
  - The skill sends agents to that script whenever the tool is unavailable (`SKILL.md`, "Bundled Computation Script").
  - popkin, the original of popkin_fast, computes a different FST from genotypes through a kinship matrix. The two cannot be compared directly.
- **`PopGen_hwe_test`.** Chi-square goodness of fit with 1 degree of freedom, no continuity correction, p from erfc, rounded to 6 decimals. plink_fast does not cover `--hardy`.
- **`PopGen_inbreeding`.** The code uses F = 0.25 for the child of full siblings (`popgen_tool.py`, l.85), which is right. The JSON says "e.g. 0.125 for full sibs" (`popgen_tools.json`, l.311).
- **`SPrediXcan_associate`** (`spredixcan_tool.py`). Z = Σ w·σ·Z / √(wᵀΓw).
  - By default σ = 1 and Γ = diag(σ²): the SNPs are treated as independent unless the caller gives an LD covariance.
  - Worked example (ours) on the tool's test input:
    - Z = 4.73 with Γ = I, which matches the skill's "twas_zscore 4.73";
    - 3.30 if every pair of SNPs has r = 0.3;
    - 2.68 at r = 0.6.
- **`MetaAnalysis_run`** (`meta_analysis_tool.py`). Fixed effect and DerSimonian-Laird random effects, with p from the Abramowitz-Stegun approximation 26.2.17. The skill's own script (`skills/tooluniverse-meta-analysis/scripts/meta_analysis.py`) is a second implementation that uses erfc.
- **Wrappers of real programs and services:**
  - `vcf_stats_tool.py` runs bcftools itself;
  - `ldlink_tool.py` and `ensembl_ld_tool.py` query web services.
- **Mixed models** appear only as statsmodels `mixedlm` for clinical repeated measures (`tooluniverse-statistical-modeling`), with no relationship matrix. Its test checks recovery of simulated effects within ±1.0 of 1.5 (`test_skill.py`, 6b). Test 6c computes a closeness flag but asserts only that the variance is positive.
  - The skill's `test_skill.py` (all read) runs statsmodels and lifelines on simulated data with known effects and checks directions or tolerances. Several checks pass unconditionally (`record_result(..., True, ...)`, e.g. 2g, 4g, 9e–9i, 12g), and its section 16 only runs `--help` on seven scripts. None compares with R, although the project's benchmark guide notes that BixBench ground truths "assume R" (`devtu-benchmark-harness/references/benchmark-guide.md`, l.38).

### 5.6 The other genetics skills

- **`tooluniverse-polygenic-risk-score`** (`python_implementation.py`):
  - PRS = Σ dosage·beta over GWAS Catalog hits with p < 5e-8;
  - no clumping, no MAF filter (the test calls it a "placeholder"), no removal of duplicate rsIDs, other allele "?".
  - The description promises "clumping/thresholding, PRS-CS".
  - One test refers to an undefined variable, `p_threshold`, so it fails whenever there are results.
- **`tooluniverse-gwas-snp-interpretation`** (`python_implementation.py`, l.198–216):
  - Every SNP's credible sets are queried with the variant ID `{chr}_{pos}_C_T`, commented "# Example".
  - This works for rs7903146, which is C>T. For rs429358, which its own test writes as `19_44908684_T_C`, it asks for another variant.
  - The tests that pass rs429358 do so with credible sets switched off.
- **`tooluniverse-pathway-disease-genetics`:** look-ups only. Its limits section says: "GTEx eQTL lookup is not formal statistical colocalization".

## 6. Benchmarks

None of the benchmarks touches the statistical-genetics tools. All three measure an agent's answers or tool retrieval, not whether a tool's numbers equal an original's.

- **LAB-Bench ablation** (`examples/benchmarks/labbench/`).
  - Design: the same agent with and without ToolUniverse, on 60 DbQA and 70 SeqQA items, 3 repetitions, graded by the answer letter.
  - Published figures (`reference_results.json`):
    - DbQA: Opus 4.8 rises from 56.7 to 78.3, GPT-5.5 from 81.1 to 92.8;
    - SeqQA: 94.3 to 99.5, and 91.4 to 96.2.
  - The preflight insists on an observed tool call that returns a known value. In the README's words: "Verify by calling, not by asking" (`examples/benchmarks/README.md`).
- **Tool Finder** (`examples/benchmarks/tool_finder/`; all seven scripts read).
  - Retrieval only: "It says nothing about whether an agent then uses the tool well."
  - Design (`generate_queries.py`, `build_qrels.py`, `run_systems.py`, `compute_metrics.py`): gpt-5 writes three queries per tool example (naming the tool, describing the intent, a research scenario), with overlap filters; ten retrieval strategies; pooled relevance grades from gpt-5 as judge on a 6,000-query subsample; NDCG@10 and recall with bootstrap intervals; a held-out split of tools added after the encoder's fine-tuning cutoff (2025-03-15).
  - **Results in the repository: none.** The folder holds the scripts and a README only; `data/` and `results/` are created at run time. The queries and judgments are to come as release asset `benchmark-data-v1`, which "has not been published" (`tool_finder/README.md`, l.117–118); `download_data.py` says so on failure too.
  - The README gives five headline values to check a reproduction against, taken from a blog post: NDCG@10 0.552 for the fine-tuned encoder against 0.127 for its base, 5,912 queries scored, on catalogue commit e2520a96 (l.209–220).
  - `build_qrels.py` writes a sample for measuring the judge against a human, with an empty column for the human grade. No agreement figure is in the repository.
  - 600 of the 2,634 tool descriptions changed after the judged commit (`examples/benchmarks/README.md`).
- **BixBench** (`benchmarks/bixbench/`).
  - Result: 181 of 205 (88.3%).
  - It uses a custom "nearest option" regrading of numeric items, which the README labels as not the unmodified BixBench grader.
  - The harness has an optional `--pre-execute` mode (off by default, and absent from the published command). It runs dataset-specific scripts and pastes their output into the prompt. Some of those scripts are named for BixBench capsules, such as the BCG-CORONA files (`skills/devtu-benchmark-harness/scripts/run_eval.py`, `precompute_for_capsule`, l.148; flag l.641, 927).
  - The repository's anti-memorisation check, in its `--all` mode, scans the `tooluniverse-*` skills, which do not include this script (`check_memorization.py`, usage).
- **How the harness records a run** (`skills/devtu-benchmark-harness/scripts/`, all read; relevant to #105):
  - **Per question** (`run_eval.py`, `run_benchmark`): the question, ground truth, the first 2,000 characters of the answer, correct or not, wall time, number of turns, and the configuration (with or without the plugin).
  - **Not recorded:** the model (the `claude` command is called without `--model`, so the CLI default applies), tokens, money, tool calls.
  - **Repeats:** one run per question; a seed only chooses the sample of questions (`run_harness_loop.sh`). The LAB-Bench folder, by contrast, runs 3 repetitions.
  - **Failures:** a CLI error or timeout becomes the answer text "ERROR: ..." and is graded wrong; `analyze_results.py` and `analyze_failures.py` sort failures into timeout, tool error, empty answer and wrong answer.
  - **Provenance:** `solve_one.sh` stores the git commit, the number of uncommitted files and hashes of the plugin for each attempt. `run_eval.py` verifies each data capsule against SHA-256 checksums and lets the agent work on a temporary copy.
  - **Grading is lenient** (`grade_answers.py`): an answer counts as correct if any of seven rules fires, including any number anywhere in the reply within 5% of the ground truth, or inside its range. `regrade_nearest_option.py` (in `benchmarks/bixbench/`) instead takes the one value the reply commits to.
  - **Guards against memorised or benchmark-specific answers:** `check_memorization.py` fails on benchmark names, question IDs, capsule IDs and dataset-shaped file names in skills, and with `--strict` warns on known ground-truth numbers; it runs, without `--strict`, as step 0 of `run_harness_loop.sh`. It lists 13 or more ground truths the authors judge mislabelled or unreproducible.
  - **What the guard does not reach.** The `--pre-execute` patterns in `run_eval.py` encode single capsules' analysis choices: file names `TASK008_BCG-CORONA_*.csv`, "drop strains 1 and 98" from "the canonical R notebook", and advice that "the published value typically comes from the CD4_CD8_SUBSET" (l.148–617). `references/benchmark-guide.md` shows how these arose: the capsules that failed in the first full run (the BCG ordinal regression, "our values match distractors, not GT"; the natural-spline questions, "need R ns() pattern") are the ones that later got dedicated scripts.
  - The same guide records the port problem in one line: "pydeseq2 and R DESeq2 produce different results. BixBench ground truths assume R." 
- **Content that looks specific to benchmark items: `tooluniverse-statistical-modeling`** (all 23 files read). It passes the memorisation check.
  - **How to use this finding.** It is context for our own model comparison (#105) and not a point for our paper. The files do not show which skill versions were in use when the published score was measured, nor whether this content changed any answer. Do not write that the score is inflated. (Caution added by the orchestrating agent, Claude Fable 5.2, who checked the file references in the first two points below.)
  - The harness loop runs the check as `--all` without `--strict` (`run_harness_loop.sh`, l.47), so the patterns for known ground-truth numbers are not applied there at all.
  - Even with `--strict`, the pattern for one item's answer, `F = 0.76` or `0.77` (labelled "specific F-statistic (bix-36-q1 GT)", `check_memorization.py`, l.72), misses the forms the skill uses: "If GT looks like `(0.76, 0.78)`" (`SKILL.md`, l.648), and code that keeps the features whose F lies in [0.76, 0.78] (`anova_and_tests.md`, l.87–91). That second file sits at the skill's root, which `--all` does not scan; it scans `SKILL.md`, `QUICK_START.md`, `references/` and `scripts/` only (l.164–171).
  - Invocation examples carry one data set's choices: `--filter "StrainNumber not in ['1', '98']"` (l.41, 51), `--encode-map "TRTGRP:Placebo=0,BCG=1"` and the predictors `expect_interact,patients_seen,MHONGO` (l.62–65), CD14 against CD19 (l.621), the ΔrhlI/ΔlasI endpoint rule (l.685). `scripts/sdtm_ordinal_logistic.py` has those covariates and the interaction `MHONGO*TRTGRP` as defaults.
  - For correlations the skill says to "ALWAYS compute and explicitly report ALL FOUR" variants, because "The published answer can be ANY of the four" (l.172–179). Under `grade_answers.py`, which accepts any number in the reply within 5% of the answer, four listed candidates give four chances. Our reading: this rewards hedging under that grader. The BixBench folder's `regrade_nearest_option.py` takes the one value a reply commits to instead.
  - Its fold-change script computes log2 of the ratio of group means plus one (`scripts/expression_anova.py`, l.110), while `SKILL.md` (l.152–155) says the median fold change should come from DESeq2's per-gene estimates.
  - Our reading: none of this is hidden, and the authors' check targets exactly this risk. It shows how hard it is for a list of patterns to keep benchmark-specific content out of a skill.

## 7. Figures and tables

Not applicable: a code repository has no figures. The tables of the benchmark READMEs are summarised in section 6.

## 8. How it is built

- **A local tool:**
  - a Python class registered with `@register_tool("Name")`, subclassing `BaseTool`, with `run(arguments)` returning `{"status": ..., "data": ...}`;
  - plus a JSON definition in `src/tooluniverse/data/*.json`: name, type, description, a JSON-schema `parameter`, `return_schema` and `test_examples` (inputs only);
  - `scripts/build_tools.py` generates a typed client stub per tool in `src/tooluniverse/tools/` (`scripts/BUILD_TOOLS_GUIDE.md`);
  - tools that need user files declare `requires_local_input`, and the test harness skips them (`scripts/test_new_tools.py`).
- **A remote tool:**
  - an MCP server (`register_mcp_tool`, `start_mcp_server`) plus a JSON in `src/tooluniverse/data/remote_tools/` with `type: RemoteTool` and `remote_info`;
  - a setup skill and an entry in `scripts/remote_validation/setup_skill_preflight.py`;
  - that preflight checks environment variables, commands and MCP discovery. It does not run the model (`"live_mode_invokes_models": False`, l.675);
  - GPU providers follow `remote_resident/STANDARD.md`:
    - an environment rebuilt from a lock;
    - the upstream kit pinned by full commit;
    - weights with digests;
    - a smoke test;
    - "verified" only on hardware where the smoke ran.
  - The standard states its limit: "Nothing here grades geometry — that is a benchmark's job" (section 9, l.775–776). Its acceptance test (`scripts/remote_validation/verify_provider.py`) runs a ladder of input sizes, mixed shapes and four identical requests, and checks that each request produced its declared outputs and how much memory and time it took. It compares no output values.
  - For some GPU providers the standard does compare with the upstream program: af2ig's output matches the kit's own command line under one SHA-256 once determinism is switched on, "the strongest claim a wrapper can make" (STANDARD.md, section 13); esm_if1 is byte-identical to its command line; openfold3_ob0 is not (0 of 5 structures), and says so in advance.
  - Some live validations compare with an external reference. `carbon_a_live_validation.py` checks predicted genes against the NCBI reference annotation, "the thing that can actually falsify it"; `carbonx_capability_eval.py` scores answers against ClinVar and the genetic code; `rfdiffusion2_live_validation.py` checks geometry and an optional motif RMSD.
- **What "validated" means for LDSC.** LDSC is not under the GPU standard (no `provider.toml`). Its only validation script is the shared preflight: the setup skill names the right module, port and commands; the environment variables are set and the paths exist; and, with `--live`, the MCP server lists exactly `run_ldsc_heritability` and `run_ldsc_genetic_correlation`. The script's own claims block says it invokes no model and validates no artifact contents (`setup_skill_preflight.py`, l.674–679). No number from the tool is compared with anything, and there is no upstream test for it. The README's "finite parsed statistics" from a live run is the only numeric evidence.
- **Skills:**
  - `SKILL.md` files, almost all with `disable-model-invocation: true`, reached through one router skill (`devtu-benchmark-harness/SKILL.md`, "Plugin Architecture");
  - 233 skills in all (`skills/README.md`).
- **Release.**
  - A commit-message marker triggers a release, and users of the plugin receive it automatically (`scripts/RELEASING.md`).
  - That document names no test step. The workflows it names are not in the snapshot.

## 9. Limits of this reading

- **One snapshot, without git history, `tests/` or `.github/`.** The upstream tests of the genetics tools and the CI workflow were read afterwards from commit 40bbf70; the other ~1,800 upstream test files were seen only as a list of names. Commit history and authorship were not read.
- **TwoSampleMR** was read from `R/mr.R` of 0.7.14 only. `harmonise_data` and the mode estimators live in other files and were not read.
- **The worked examples are ours.** They use made-up or test inputs and retyped formulas, not runs of ToolUniverse or of the originals.
- **Our own side is taken from our documents.** The READMEs and skills of fast-genetics were read as the description of our tools and of the originals' behaviour; their claims were not re-checked for this note.
- **The ~2,700 other tools were not read.** A genetics computation outside `src/` and `skills/`, or under names our word list missed, would not be covered.
  - Word list: susie, coloc, ldsc, gcta, cojo, twosamplemr, mrpresso, plink, saige, gemma, popkin, hyprcoloc, fastGWA, regenie, bolt, clump, "linear mixed", hardy, fst, predixcan, grm, kinship.
  - Hits for gcta, bolt and popkin were unrelated words.
- **Large documents** (STANDARD.md, the harness and remote-validation scripts) were first read in part, then in full in a second round; the note was corrected after it.

## 10. What it means for us

### For each of the eleven tools

| Tool | What ToolUniverse has | What it means |
|---|---|---|
| susie_fast | No SuSiE. Precomputed SuSiE/FINEMAP/DAP-G sets from Open Targets, FinnGen and GTEx; `Finemap_credible_set` with one causal variant and no null; the skill's own path is a stub | The clearest gap. An agent with its own summary statistics cannot fine-map with more than one signal. susie_fast needs an LD panel, so it would be a local-input or remote tool |
| cojo_fast | Nothing (no "cojo" anywhere; the "gcta" hits are DNA strings) | No counterpart |
| coloc_fast | `Coloc_abf_test`: coloc's formula without its trait types, sdY estimate, prior adjustment, SNP matching or checks (5.1) | The direct counterpart, and the best example for the paper |
| ldsc_fast | The original ldsc as a remote service, branch unpinned, log parsed by regex (5.3) | ldsc_fast could replace a Python installation with one pinned binary. It also prints small p-values in full (ldsc_fast README l.168) |
| hyprcoloc_fast | Nothing | No counterpart. Its input is two tables (effects and standard errors), so it would suit a local tool if ever wanted |
| mr_fast | `MR_estimate`, three of six methods with differing p-values and weights; instruments and clumping from the OpenGWAS web service; harmonisation without strand handling (5.2) | Direct counterpart. mr_fast covers what the MR skill says still needs R (MR-PRESSO, Steiger, leave-one-out) |
| popkin_fast | `PopGen_fst` from two allele frequencies; a skill script giving another value (5.5) | Different estimator and input; no comparison possible. The two FSTs inside ToolUniverse are a cautionary example |
| saige_fast | Look-ups of Genebass SAIGE-GENE+ results (`pheweb_phewas_tool.py`) | No mixed model to compare |
| plink_fast | Clumping done by the OpenGWAS web service; LD from LDlink and Ensembl (r², D′) | A local clumping and signed LD matrix would be new |
| pwcoco_fast | Nothing | No counterpart |
| gemma_fast | Nothing ("gemma" hits a drug list); mixed models only as statsmodels for clinical data | No counterpart. gemma_fast has no release yet (its README: version 0.0.0), so it could not be offered |

### For the main claim (#103)

- The proposed claim is that AI-written ports of trusted tools can be shown to give the original's results.
- ToolUniverse gives the background the claim needs:
  - a widely used, peer-reviewed platform for agents ships re-implementations of genetics methods;
  - the code agrees with the originals in the formula but not in defaults and handling;
  - its unit tests check the formulas against hand-derived answers, and none compares the results with the original programs (upstream commit 40bbf70).
- The platform says so itself. So the point is not that ToolUniverse is wrong. It is that an agent using it meets numbers whose equality with the original nobody has checked.

### For #99 and #100 (systematic benchmarks, shared simulated genotypes)

- Nothing in ToolUniverse can serve as an original or as test data: its test inputs are 5 to 6 SNPs.
- One practice is worth copying into our benchmark scripts: the preflight that refuses to start unless a real call returns a known value. It catches runs that silently measure something else.
  - `examples/benchmarks/labbench/preflight.py`;
  - `benchmarks/bixbench/scripts/preflight.sh`.
- **A proposal for people to decide, not part of the outline:** run `Coloc_abf_test` and `MR_estimate`, retyped or called, on the shared simulated data of #100 next to coloc and TwoSampleMR. That would measure how far unchecked re-implementations drift on realistic inputs.

### For #104 (the same standard for every tool, hidden-test reviews)

- ToolUniverse shows what checking without the original produces:
  - unit tests that pin the formulas but cannot see a different default or p-value distribution;
  - a general harness that counts a returned call as a pass;
  - a skill that certifies itself "APPROVED FOR PRODUCTION USE";
  - an error fixed in a tool and left in a second copy of the same formula (FST, section 5.5).
- This is the plainest argument for the review on a hidden set by a second model that #104 requires of every tool, and for reporting its first run.

### For #105 (model comparison, unaided)

- ToolUniverse's genetics tools are a natural example of what agents produce when asked to add a method without a reference to match.
  - The point estimates come out right, and the p-values, defaults and edge cases do not (5.1, 5.2).
- **Our reading:** the fidelity measure of the pilot should compare every output, p-values and messages included, not only the main estimate. In the MR example the estimates agree while one p-value crosses 0.05. Here the author disclosed the approximation in the docstring; a pilot should still count such a difference.
- **From their harness (section 6), as practice to copy or avoid:**
  - copy: an observed tool call as a preflight; checksums of the input data; a fresh copy of the data per question; the commit and plugin hashes stored with each attempt;
  - avoid: no model name, tokens or cost in the record; one run per question; grading that accepts any number near the answer; scripts that encode a benchmark item's analysis choices, outside the reach of the memorisation check; skills that come to hold item-specific values, and advice to list several candidate answers when the grader accepts any of them (section 6).

### For #103 and #106 (outline and writing)

- This note supports one or two sentences of motivation and a citation of ToolUniverse. It does not support a section.
- The outline in #103 decides whether any of it goes in.

### Reviewer objections and answers

1. **"ToolUniverse already gives agents coloc, MR and LDSC; why ports?"**
   - Its coloc and MR are re-implementations with different defaults. Their unit tests check the formulas; none compares them with the originals (5.1, 5.2).
   - Its LDSC runs the original but leaves validation "incomplete" by its own account.
   - Our ports give the original's numbers and could be offered through ToolUniverse.
2. **"The differences are edge cases."**
   - Some are in defaults that every case-control analysis meets: the prior SD of 0.2.
   - One skill script gives an FST of 0.97 where the right value is about 0.40.
   - The MR-Egger p-value can change a conclusion at 0.05 (TwoSampleMR 0.7.14 uses t, `mr.R` l.611). The author discloses the normal approximation in the docstring, so this is a known simplification, not a hidden one.
3. **"This is a straw man; ToolUniverse says it orchestrates and does not certify."**
   - Agreed, and we would quote that (SI p. S23, and p. S41 on "algorithmic equivalence", as reported in the note on the papers).
   - The argument is about what agents meet, not about ToolUniverse's honesty.
4. **"Your ports are AI-written too."**
   - The difference is the process: an answer key from the original, public campaigns, and a held-out review by another model.
   - ToolUniverse's tests check that a call returns (general harness) or that the formula gives hand-derived answers (unit tests), not that it gives the original's.
5. **"ToolUniverse does test its tools."**
   - True, and the paper should say so: unit tests in CI pin the formulas of the genetics tools.
   - What they cannot show is equality with the original program, and the differences we found (defaults, p-value distributions, weights) are of exactly that kind.
6. **"Is this a problem of AI-written code at all?"**
   - Not only. PWCoCo 1.1.1, a published re-implementation of COJO and coloc written by people, does not apply coloc's prior adjustment and reports H1 and H2 the wrong way round in some rows (pwcoco_fast README, "What the default mode does differently from PWCoCo"; our own document, not checked here against PWCoCo's source).
   - Our reading: the problem is a re-implementation without a check against the original. Agents make such re-implementations quickly and in numbers, which is why the check matters more with them.

### Sentences we could write, with their places

The upstream tests have now been read (commit 40bbf70); each sentence should still name the version or commit it describes.

1. "ToolUniverse, a platform that offers more than 2,700 tools to AI agents (README), includes Python re-implementations of coloc's colocalisation, of three TwoSampleMR estimators and of FST (`colocalization_tool.py`, `mendelian_randomization_tool.py`, `popgen_tool.py`, version 1.6.4)."
2. "Its unit tests check these re-implementations against hand-derived answers, such as noise-free data and limiting cases, but none compares their output with the original software (`tests/unit/`, commit 40bbf70)."
   - Fair to ToolUniverse: it credits the tests that exist and states only what is missing.
2a. "Its MR tool takes MR-Egger p-values from the normal distribution, as its documentation states, where TwoSampleMR uses a t distribution with n − 2 degrees of freedom (`mendelian_randomization_tool.py`; TwoSampleMR 0.7.14, `R/mr.R`, `mr_egger_regression`)."
2b. "An error in its FST was fixed in the tool and guarded by a test, but remains in a second copy of the formula that its population-genetics skill tells agents to use (`tests/unit/test_popgen_fst_not_driven_by_sample_size.py`; `skills/tooluniverse-population-genetics/scripts/popgen_calculator.py`)." 
3. "ToolUniverse states this limit itself: registration and code inspection 'do not establish runtime availability or algorithmic equivalence' (Gao et al. 2026, SI p. S41)."
   - Open the SI before citing; this quote comes from the note on the papers.
4. "Its colocalisation tool uses coloc's formula but one prior for every trait type and no prior adjustment for large regions (`colocalization_tool.py`, `ColocalizationTool.run`; coloc 5.2.3, `approx.bf.estimates`, `adjust_prior`)."
5. "Its LD score regression tool runs the original program and reports that biological validation remains incomplete (`src/tooluniverse/remote/ldsc/README.md`)."
6. "Where an exact result mattered in its own benchmarks, ToolUniverse called the original R code rather than a Python port (`skills/devtu-benchmark-harness/SKILL.md`; `tooluniverse-statistical-modeling/SKILL.md`)."

### What it would take to offer our tools through ToolUniverse

**Routes, from simplest:**

1. **A skill only.** A `SKILL.md` telling the agent to download the release binary and run it. ToolUniverse skills already tell agents to compute with code through Bash (`tooluniverse-pathway-disease-genetics/SKILL.md`, "COMPUTE, DON'T DESCRIBE").
   - Our own rule is that a tool's usage is written once, in its `AGENTS.md`, and that there is no separate agent skill for using a tool (`port-tool`, step 10). A ToolUniverse skill would therefore point to `AGENTS.md` rather than repeat it.
2. **A local tool:**
   - a `BaseTool` subclass that writes the inputs to a temporary folder, calls the binary and parses its table, as `vcf_stats_tool.py` does for bcftools;
   - a JSON definition with a parameter schema, `return_schema` and test inputs;
   - `requires_local_input: true` for tools that need a genotype panel.
   - About 150 lines of Python per tool, judging by `vcf_stats_tool.py` (284 lines with three tools).
3. **A remote tool, as for LDSC:**
   - an MCP server, a `remote_tools` JSON, a setup skill and a preflight entry.
   - The GPU standard's lock and weight digests reduce, for one static binary, to a release URL and its SHA-256.

**Which tools first.** Our reading:

1. **coloc_fast**: direct counterpart, summary statistics only, small inputs.
2. **mr_fast**: `harmonise` and `mr` need only tables; it fills the gaps the MR skill names.
3. **ldsc_fast**: replaces a Python installation with one pinned binary, though it still needs the LD score files.
4. Then **susie_fast**, as a local-input tool: its `finemap` command needs a genotype panel, while `fit` takes z-scores and an LD matrix the user already has (susie_fast README, "Commands and options").
- Not **gemma_fast**, which has no release, and not **saige_fast**, whose null model needs genotype files and, at 800,000 people, about an hour on 32 threads (saige_fast README, "Steps 1 and 2: time and memory"); that does not fit a single tool call.

**Is it realistic and useful?** Our reading:

- Technically small, and useful: agents that already call `Coloc_abf_test` or `MR_estimate` would get the original's numbers.
- ToolUniverse's tests would not check our numbers against the originals. Our own answer keys remain the evidence; a ToolUniverse unit test could at least carry a few cases from them.
- Licences differ: ToolUniverse is Apache 2.0, our tools are GPL-3.0-or-later (`port-tool`, step 11; each README's licence table). A subprocess call keeps the programs separate, but we have not examined the licence question.
- It is not in the outline (#103). People decide whether to propose it to the ToolUniverse maintainers.

## 11. Open questions and what to look up next

1. **Upstream tests: answered.** The genetics unit tests check formulas, run in CI on every push, and compare nothing with the originals. Still open: whether the release workflow waits for them (`scripts/RELEASING.md` names no test step), and what the other ~1,800 test files contain.
2. **TwoSampleMR: mostly answered** from `R/mr.R` of 0.7.14 (section 5.2). Still open:
   - `harmonise_data` action 2, which is in another file;
   - running our worked example's Egger and weighted-median lines in R itself.
3. **Check how CBIIT/ldsc branch `ldsc39` prints.** We read `ldsc313`; does it use the same `np.matrix` printing?
4. **Check the Ensembl `/ld` API.** Does it apply an r² threshold by default? If so, the "LD matrix" of `ensembl_ld_tool.py` is also incomplete.
5. **Open the SI** at pp. S23 and S41 before quoting it, as the preprint's rules require for a claim taken from a note.
6. **Ask people** whether a contrast between ToolUniverse's re-implementations and the originals on the shared data (#100) is wanted, and whether to propose our tools to ToolUniverse. Both are outside the current outline (#103).
7. **Which skill versions produced the published BixBench score?** The statistical-modeling skill now holds item-specific content (section 6). Whether the 181 of 205 was obtained with such versions would need the upstream history, which we did not read.
8. **GTEx releases in the wrapper.** `gtex_v2_tool.py` names "Adult GTEx V11" as the latest release (l.8), but its map of GENCODE versions stops at `gtex_v10` and falls back to v26 (l.25–30), the mismatch its own docstring says returns empty results (l.44–45). Not tested live by us.

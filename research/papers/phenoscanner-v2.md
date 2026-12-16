# PhenoScanner V2 (Kamat et al., Bioinformatics 2019): an expanded tool for searching human genotype–phenotype associations

## 1. Header

**Reference.** Kamat MA, Blackshaw JA, Young R, Surendran P, Burgess S, Danesh J, Butterworth AS, Staley JR. PhenoScanner V2: an expanded tool for searching human genotype–phenotype associations. *Bioinformatics* 2019;35(22):4851–4853. https://doi.org/10.1093/bioinformatics/btz469

- **Type:** Applications Note, section "Databases and ontologies" (p. 4851).
- **Corresponding author:** Butterworth (p. 4851).
- **Dates:** received 20 December 2018; revised 1 May 2019; editorial decision 29 May 2019; accepted 19 June 2019; Advance Access 24 June 2019 (p. 4851).
- **Associate Editor:** Janet Kelso (p. 4851).
- **Licence:** open access under CC BY 4.0 (p. 4851, footer).
- **Peer review:** yes (journal article).
- **How places are cited:** "p. 4851" etc. are the journal's page numbers. Positions on a page are given in points from the top edge, measured on the PDF (page 612 × 791 pt).

**Read by:** Claude Opus 5.5 (claude-opus-5-5), 16 December 2026.
- **Read in full:** all three pages, as images and as text.
- **Measured with a script** on the text layer and its word positions: words, sentences and paragraphs per section, and the position of each block.
- **Not read:** the website, the earlier PhenoScanner paper (Staley et al. 2016), and anything published since. We did not go to the web.
- **Checked by a person:** no.

## 2. In short

1. PhenoScanner V2 is a curated database of published genetic association results with a website for "phenome scans". A user enters a variant, gene, region or trait and gets every recorded association across diseases, traits, gene expression, proteins, metabolites and epigenetic marks (abstract, p. 4851).
2. **Size:** V2 holds over 150 million variants and more than 65 billion associations, against 350 million in V1 (abstract), from more than 5,000 datasets (p. 4852).
3. **Methods** (one long paragraph, p. 4852):
   - alignment to dbSNP 147 and both genome builds;
   - LD from 1000 Genomes phase 3 for five super-populations;
   - trait mapping to the Experimental Factor Ontology (EFO);
   - annotation with VEP v88.
4. **Results:** one worked example (p. 4852). A query on rs10840293, SWAP70 and coronary heart disease returns more than 150,000 results against 1,405 in V1, and four in the GWAS Catalog.
5. **Form:**
   - 1,083 words of main text in four headed sections;
   - a structured abstract;
   - no figure, no table, no supplement;
   - 13 references;
   - two full pages and a quarter page of references.
6. For us it is the model for **length and section order** (issue 103), not for figures: it has none.
7. **In content** it is a lookup source that users of mr_fast, coloc_fast, hyprcoloc_fast and pwcoco_fast may use before running our tools. It is not something to port or to validate against.
8. Two of its authors also wrote originals or methods behind our tools: Staley co-wrote hyprcoloc, and Burgess works on Mendelian randomisation methods.

## 3. Claims, with evidence and strength

| # | Claim (place) | Evidence | Strength |
|---|---|---|---|
| C1 | V2 holds >150 million variants and >65 billion associations, against 350 million in V1 (abstract, p. 4851) | Counts by data type: diseases and traits ~30 billion, gene expression ~84 million, proteins ~35 billion, metabolites ~3 billion, epigenetic marks ~13 million (p. 4852) | Descriptive counts; no snapshot date or version of the database is given |
| C2 | V1 has been used by "hundreds of users" (p. 4851) | Two citing studies (Sun 2018; Astle 2016) | Weak (no usage data) |
| C3 | V2 finds far more than V1 or the GWAS Catalog (p. 4852) | One example: rs10840293 or proxies, >150,000 results against 1,405 (V1) and 4 (GWAS Catalog). SWAP70: >6,000 associations at P < 1e-5 against 27. Coronary heart disease: >50,000 against 1,092 | A single illustrative query. It shows more results, not better ones |
| C4 | The example suggests a blood-pressure mechanism for coronary heart disease at this locus via SWAP70 expression (p. 4852) | Associations at P < 5e-8 with CHD, blood pressure, platelet width, whole-blood expression and plasma protein of SWAP70 | Hypothesis only, stated as "possible" |

## 4. Methods

- **System:** a Python–R interface to MySQL databases (p. 4852).
- **Data:** more than 5,000 datasets from the NHGRI-EBI and NHLBI GRASP lists of full summary statistics, literature reviews and omics GWAS lists (p. 4852).
- **Harmonisation:**
  - plus strand;
  - rsIDs updated to dbSNP 147;
  - GRCh37 and GRCh38 positions via dbSNP and liftOver (p. 4852).
- **LD:** D′ and r² within 500 kb from 1000 Genomes phase 3 phased haplotypes, autosomes, five super-populations; pairs kept at r² ≥ 0.5 (p. 4852).
- **Annotation:**
  - traits mapped to EFO with ZOOMA;
  - variants annotated with VEP v88 and GENCODE v26 on build 37;
  - nearest genes from BEDOPS 2.4.26 (p. 4852).
- **Queries** (p. 4852):
  - a text box takes one item, or a file of up to 100 variants, 10 genes or 10 regions;
  - an API with an R package and a Python command-line tool;
  - variant queries show all results; gene, region and trait queries only P < 1e-5;
  - effect alleles are aligned across results and to the queried variant for proxies.

## 5. How equality with the original was checked

Not applicable: a database, not a port.

## 6. Benchmarks

Not applicable: no timing or performance data. The only comparison is the result counts in C3.

## 7. Every figure and table

**None.** The paper has no figure, no table and no supplementary material. Everything it shows is in words and numbers in the running text.
- Lesson for us: the model for our two figures must come from elsewhere (ToolUniverse; see tooluniverse.md).
- PhenoScanner shows that a three-page paper can carry its single example in one paragraph of text.

## 8. How the paper is built (measured)

### Length per part

| Part | Words | Sentences | Paragraphs | Sentences per paragraph | Words per sentence |
|---|---|---|---|---|---|
| Title | 10 | — | — | — | — |
| Abstract, Summary | 138 | 6 | 1 | 6 | 23 |
| Abstract, Availability and implementation | 6 (the URL) | 1 | 1 | — | — |
| Abstract, Contact | an e-mail address | — | — | — | — |
| 1 Introduction | 283 | 9 | 3 | 3 / 2 / 4 | 31 |
| 2 Materials and methods | 491 | 16 | 2 | 8 / 8 | 31 |
| 3 Results | 215 | 4 | 1 | 4 | 54 |
| 4 Conclusion | 94 | 4 | 1 | 4 | 24 |
| **Main text (sections 1–4)** | **1,083** | **33** | **7** | — | **33** |
| Funding | 62 | 2 | 1 | — | — |
| Conflict of interest | "none declared" | — | — | — | — |
| References | 13 entries | — | — | — | — |

- **Share of the main text:** Introduction 26%, Methods 45%, Results 20%, Conclusion 9%.
- **Introduction:**
  - paragraph 1: the problem (GWAS hits need mechanisms; phenome scans help);
  - paragraph 2: V1 and its use;
  - paragraph 3: more data now, and the five new features (i)–(v).
- **Inline web addresses:** seven in the body (data sources, liftOver, ZOOMA, the website and its tools page, the Neale lab results). They are not counted as references. Our reading: this keeps the list at 13.
- **Slips in print:** the features are numbered (i), (ii), (iii), "(vi)", (v), so (iv) is printed as (vi); "associations associations" is doubled (p. 4851–4852).
- **Absent:**
  - figures, tables and supplementary information;
  - a data-availability or code-availability statement beyond the URL;
  - author contributions;
  - acknowledgements;
  - any statement on software licence or source code.

### Layout on the three pages

| Page | Block | Position (pt from top; page 791 pt) | Share of the page |
|---|---|---|---|
| 4851 (p. 1) | Running head, title, 8 authors, 5 affiliations, editor, dates | y 47–378, full width | about 42% |
| | Structured abstract (Summary; Availability and implementation; Contact) | y 396–577, full width | about 23% |
| | Introduction begins, two columns (154 words: 283 minus the 129 on p. 2) | y 608–709 | about 13% |
| | Footer: copyright and CC BY licence | y 733–760 | — |
| 4852 (p. 2) | Left column: end of Introduction (129 words), then Materials and methods from y 244 to the foot (y 738) | y 59–738 | one full column |
| | Right column: end of Methods (y 59–170), Results (y 194–448), Conclusion (y 472–611), Funding (y 635–721), Conflict of interest (y 731–738) | y 59–738 | one full column |
| 4853 (p. 3) | References, two columns | y 60–206 | the top quarter; the rest of the page is blank |

- **Capacity of a page:** page 2 carries 929 words of main text (129 + 491 + 215 + 94) plus the 62-word funding statement, about 990 words in all. A full page of this two-column layout holds about 1,000 words.
- **Page 1** gives two thirds of its height to front matter and abstract.
- Our reading: the text fills exactly two pages, and the references spill onto a third. Whether the journal limits Applications Notes to two pages we did not check.

### What goes where

- **Paper:** what the database is, how it was built (one dense methods section), one worked example, and funding.
- **Website** (www.phenoscanner.medschl.cam.ac.uk, abstract and p. 4852): the database, the search interface, downloads of results, and the tools page with the API, R package and Python command-line tool.
- **Supplement:** none.
- **AI use:** not applicable (2019); no statement.
- **Authors' parts:** not stated.

## 9. Limits

**Stated:** none as such. The paper names no limitation of the database.

**Seen (our reading)**
- **No version or snapshot date** for the counts.
- **Only one example query**, used to show size, not accuracy.
- **No check that the harmonised alleles or the LD proxies are right.**
- **Gene, region and trait queries hide results above P = 1e-5.** That suits looking up hits, but not supplying the full regional summary statistics that colocalisation needs.
- **Availability depends on one institutional website.** Whether it is still online was not checked.

## 10. What it means for us

### Q4. PhenoScanner as a format model

**What we can take from it**
- **The length:** about 1,100 words of main text (issue 103: "very roughly 1,100 words").
- **The section order:** Introduction, Methods, Results, Conclusion. Each section is short, with one worked example in Results.
- **The structured abstract:** Summary / Availability and implementation / Contact. bioRxiv does not require this form; it is a choice.

**What we cannot take from it**
- **Figures:** it has none, and we plan two.
- **Supplement:** it has none. We need a detailed one: issue 103 notes that bioRxiv wants methods and data, not a software announcement.
- **Long sentences:** its 31–54 words per sentence clash with the preprint's rule of plain words.

**From ToolUniverse** (see tooluniverse.md):
- no headings;
- seven paragraphs of 72–161 words, each making one point and ending with a pointer to the supplement or the figure;
- one full-width figure with a long caption (334 words);
- separate Data and Code availability (80 and 85 words), author contributions (44 words) and funding.

### Q4. Proposed word budget for our main text (a proposal for people to decide)

**The idea:** PhenoScanner's four headings and length, written in ToolUniverse's paragraph form. One point per paragraph, about 110–150 words each, each paragraph ending with its pointer (Fig. 1x, Fig. 2x, Supplementary Note N). Headings are kept because a bioRxiv reader and the bioRxiv screen look for methods and results (issue 103).

| Part | Paragraphs | Words | Content (one point per paragraph) | Pointer at the end |
|---|---|---|---|---|
| Title | — | ≤ 12 | The main claim in short (PhenoScanner: 10 words) | — |
| Abstract: Summary | 1 | 120–140 | Problem, what was done, the identity result, the gains, availability (PhenoScanner: 138 words in 6 sentences) | — |
| Abstract: Availability and implementation | 1 | 20–30 | Organisation URL, licence, archive DOI | — |
| Abstract: Contact; Supplementary information | — | 1 line each | — | — |
| **1 Introduction** | 2 | **250** | P1 (~130): trusted tools are slow; AI makes ports cheap, but "Cheap code is not the same as correct code" (rewrites.bio); maintainers' concerns (the Dilemma); earlier AI translations without an equality result (Henriksson 2026). P2 (~120): what we did (eleven tools, one method) and the claim | Fig. 1 |
| **2 Methods** | 3 | **420** | P3 (~140): pin the original and build the answer key from it (bundled cases, public data, the original run against itself). P4 (~140): the exact port; the default mode and its named corrections; errors of the originals reported to their authors. P5 (~140): who did what (models, people), and the held-out review by a second model | Fig. 1a–c; Supplementary Notes |
| **3 Results** | 2 | **300** | P6 (~150): identity, per tool, the number of results compared and the number identical, with the named exceptions (the panel proposed in issue 103). P7 (~150): CPU time and memory against the original, including sizes with little or no gain | Fig. 2; Supplementary Tables |
| **4 Conclusion** | 1 | **130** | Limits (identity holds for `--exact`; platforms; pinned versions; maintenance), how to use and cite (originals first), outlook | Supplementary Note on limits |
| **Main text in all** | **8** | **1,100** | — | — |
| Figure 1 caption | — | 150–200 | Overview: what fast-genetics is, how a port is made and checked | — |
| Figure 2 caption | — | 150–200 | Gains (and the identity panel, if chosen) | — |
| Code and data availability | 1–2 | 80–120 | Repositories, versions, licences, archive DOI, where the answer keys and benchmark scripts are (ToolUniverse: 80 + 85 words) | — |
| Use of AI | 1 | 60–100 | Which models wrote the code and the text, which reviewed, what people did, and the humanizer. Required by bioRxiv (issue 106); neither model paper has one; follow rewrites.bio §2.3 | — |
| Author contributions | 1 | about 45 | Who planned, directed, checked (ToolUniverse: 44 words) | — |
| Acknowledgements | 1 | 30–50 | The authors of the eleven originals | — |
| Funding; competing interests | 1 each | about 60; 1 line | (PhenoScanner: 62 words) | — |
| References | — | see below | — | — |

**References: two options for people**
- **(a) Every original paper in the main list.** "How to cite" in our eleven READMEs gives 25 distinct DOIs (our count). With 4–5 for context (rewrites.bio, the Dilemma, Henriksson 2026, perhaps fastVEP and ToolUniverse) this makes about 30, more than twice PhenoScanner's 13. rewrites.bio asks for credit in "Papers and preprints" (its §2.1), which favours this option.
- **(b) One main paper per original in the main list** (11 + 4–5 ≈ 16), and all papers with versions and DOIs in a supplementary table.

**Space** (our reading, using PhenoScanner's page as the unit; about 1,000 words per full two-column page):
- 1,100 words plus title block and abstract fill about two pages, as in PhenoScanner.
- Two figures at about half a page each add about one page. ToolUniverse's single figure took 56% of a page.
- References take about a quarter of a page per 13 entries.
- So the plan gives about 3.5–4 pages in a journal layout, not three. To keep three pages:
  - shorten the text to about 900 words (ToolUniverse has 803);
  - or make Figure 2 one column wide;
  - or accept four pages (bioRxiv sets no limit).
- **For people to decide.**

**Sentence length** (proposal): PhenoScanner averages 33 words per sentence; the preprint's rules ask for plain words. Aim for 15–25 words per sentence, which gives about 50–70 sentences in the main text.

### Q4. Is PhenoScanner relevant in content for our tools?

- **mr_fast:**
  - Users look up their instruments in PhenoScanner for pleiotropy (other traits associated with an instrument or its proxies). They also use it to find outcome associations. This is the phenome scan of p. 4851.
  - mr_fast ports computations only. Database and web-service queries are out of scope: the README says OpenGWAS queries are "a web service, not computation". So PhenoScanner is upstream of mr_fast, a data source, not something to port.
  - The paper does not say whether PhenoScanner's associations can be harmonised with TwoSampleMR's format. Its alignment of effect alleles (p. 4852) is what harmonisation needs.
- **coloc_fast, hyprcoloc_fast, pwcoco_fast:**
  - A PhenoScanner lookup at a lead variant suggests which traits may share a signal. The SWAP70 example (CHD, blood pressure, platelets, expression, protein) is such a candidate list for colocalisation.
  - Colocalisation needs full regional summary statistics. PhenoScanner returns only P < 1e-5 for gene and region queries (p. 4852). It is therefore a way to pick candidates, not a source of colocalisation input (our reading).
- **ldsc_fast, popkin_fast, plink_fast:**
  - PhenoScanner's LD comes from 1000 Genomes phase 3, the same panel many of our validations use. But it is precomputed and filtered at r² ≥ 0.5 within 500 kb (p. 4852).
  - It is not a reference for our LD routines: it gives no exact values from a stated program.
- **susie_fast, cojo_fast, saige_fast, gemma_fast:** no direct link.
- **People:**
  - Staley (last author) is a co-author of hyprcoloc ("by Christopher Foley and James Staley", hyprcoloc_fast README).
  - Burgess is a Mendelian-randomisation methods author.
  - Our reading: the group behind PhenoScanner overlaps with the authors of an original we port. That is one more reason for the note to the original authors (see ai-rewrite-dilemma.md).
- **Status:** whether the PhenoScanner website is still online today was not checked. If we cite it as a data source in the supplement, a person should check.

### For the main claim and the issues

- **Main claim:** no bearing; PhenoScanner makes no claim of identity.
- **#103/#106:** the budget above. One more point: PhenoScanner has no AI statement, no code statement and no supplement. Ours needs all three, so the "back matter" will be longer than PhenoScanner's 62 words of funding.
- **#99/#100, #104, #105:** not affected.

### Sentences our paper could cite

None needed for content. If the paper names PhenoScanner as a source for choosing instruments or colocalisation candidates (supplement only), cite the article itself (DOI above); the CC BY licence allows reuse with attribution. It is not to be cited as our format model in the paper; that is an internal decision.

## 11. Open questions and what to read next

- **Whether the PhenoScanner website and API are still available** (needs a web visit).
- **Whether Bioinformatics Applications Notes have a formal two-page limit.** This would explain the shape, but only matters if a journal version is planned later; issue 107 says it is not for now.
- **If people choose option (a) for references:** check that the main-text references fit; a test render in Quarto would show the real page count.

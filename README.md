# Data and code for "Fairness and Equity in LLM-Based Agents: A Taxonomic Survey"

This repository holds the corpus, search records, reliability checks and audit materials behind the
survey by Rohith Reddy Bellibatlu, Manpreet Singh and Wenbin Zhang (submitted to ACM Computing
Surveys). It holds data and code only; the manuscript is not included.

## Paper list

[`PAPERS.md`](PAPERS.md) is a curated list of the survey's topical studies, grouped by locus (C1 to C5 and the
temporal axis) and by conduction operator, with a section for benchmarks and evaluation resources. It is
generated from the corpus files by `scripts/build_paper_list.py`. The coded entries are also on Hugging Face:
[Rohithreddybc/agent-fairness-survey](https://huggingface.co/datasets/Rohithreddybc/agent-fairness-survey).

## Contribute

To propose a paper, open an issue with the "Propose a paper" template or send a pull request; see
[`CONTRIBUTING.md`](CONTRIBUTING.md) for the inclusion criteria and the screening step.

## Cite

See [`CITATION.cff`](CITATION.cff). The survey is under review and has no preprint or DOI yet; until it does,
cite this repository.

## Contents

### `corpus/`: the corpus and how it was assembled

The original assembly holds 202 papers; the November 2026 extension (`extension/`, below) adds 44, for 246.

| File | What it is |
|---|---|
| `corpus_master.json`, `corpus_master.md` | The 202 papers with bibliographic metadata, branch tags and the per-paper locus assignment. A paper's primary branch is the first entry of its `branches` list. The paper's "foundations" branch (62 papers) is the union of the labels `foundational-must-cite` (46) and `foundations` (16), and its prior-art branch is the label `prior-art-additions` (29), which is why the file has thirteen labels against the paper's twelve branches. The prior-art branch holds mostly neighbor surveys but also some empirical and framework papers. The `verified` field records how each record was checked (`agent-verified` marks an assisted web lookup). |
| `corpus_master_extended.json` | The 246-paper corpus: the 202 records of `corpus_master.json`, unchanged except for an added `"extension": false` and one metadata correction (the Condon and Jilani record, previously `proceedings2026framework` with unknown authors, now carries its authors and the cited key `condon2026towards`; `previous_bibkey` keeps the old key), followed by the 44 papers admitted by the extension (33 in screening round 1, 2 in round 3, 4 on the round-5 eligibility re-screen, which carry no locus tag, 2 in round 8, 2 in round 11 and 1 prior-art review in round 13), flagged `"extension": true`, with bib key, title, authors, year, venue, arXiv id or DOI, branch labels in the same vocabulary (primary first), the screening verdict, primary branch, locus tags, secondary branches and the pool source. Built by `extension/build_corpus_extended.py`; year and venue come from the survey's bibliography. Every record carries a `category` under the strict rule applied to both cohorts on 10 November 2026 (`extension/CODEBOOK.md` Part G): 114 `topical`, 12 `prior-art`, 92 `contextual` and 28 `contextual-mechanism-precursor` (studies whose bias finding has no demographic, protected or social group as its object; kept and citable as mechanism precursors, not counted as topical). Records whose category changed carry `pre_strict_category`; before the rule the split was 136 topical, 31 prior-art and 74 contextual. 96 papers carry locus tags (108 locus entries); 66 of them, with 68 entries, meet the locus-grid rule and are counted in Figures 8 and 9 (after the round-7 check of each entry's own locus, the round-8 additions and the R6 own-emission re-adjudication of 2026-12-04, `extension/ADJUDICATION_LOG.md`). |
| `SEARCH_LOG_2026-08-17.md`, `_branch_queries.json` | Every branch query in arXiv API and Scopus syntax, with its yield and execution date. |
| `_arxiv_dedupe.json`, `_dedupe_arxiv.py` | Deduplication of the arXiv side of the search. |
| `_screen_pool.tsv`, `_pool_grp*.tsv`, `_screen_*_results.tsv`, `_screen_full_pool.tsv`, `_screen_pool_b3b5.tsv`, `_fetch_screen_pools.py` | The retrospective second screens, a completeness and eligibility check against corpus membership rather than a conventional inter-rater reliability. Each pool pairs the title and abstract shown to the second screener (an LLM, Claude Sonnet, with no access to the corpus or manuscript) with its decision and a corpus-membership label. **Correction (2026-11-09):** the membership column (column 4) of `_screen_b3b5_results.tsv` is wrong for 12 of its 70 rows (10 corpus papers marked `no`, 2 non-corpus records marked `yes`). The original file is kept unchanged; `_screen_b3b5_results_corrected.tsv` re-derives the column by joining the arXiv identifier against `corpus_master.json`. The paper's statistics were computed with membership from that join (pooled over 99 in-scope records: 66 agreements, Cohen's kappa = 0.281, 30 admissions absent from the corpus against 3 corpus papers rejected) and do not change; the uncorrected column would give 62 agreements and kappa = 0.18. Records the screener marked `POST_CUTOFF` are excluded from these counts. |
| `_adjudicate_input.tsv`, `_ADJUDICATION_2026-08-24.md` | The 32 screener admissions absent from the corpus and the memo reporting their adjudication (20 genuine misses, 7 false positives, 5 borderline). The 32 rows are branch entries for 28 distinct arXiv identifiers (2506.04419, 2512.16532, 2603.18729 and 2605.00382 each appear twice), and the 20/7/5 split counts entries. Read the dated correction at the top of the memo's caveat section. Per-record verdicts were not retained in publishable form. The memo's section numbers predate the final manuscript: its §2.5 is the article's §2.4 and its §2.4 inclusion criteria are the article's §2.3. |
| `_locus_blind.tsv`, `_locus_coder2.tsv` | The locus re-coding: the 57-row sheet given to the second coder, an independent human rater (titles and the authors' one-line contribution summaries from `corpus_master.json`, without the authors' locus labels), and that coder's per-row primary-locus assignment, confidence and reason (44 of 57 agree, Cohen's kappa = 0.73 against the original primary locus). Secondary tags were not re-coded by the human rater. The fairness dimensions and operators of all locus entries were later dual-coded in `extension/`. |
| `_SCREEN_RERUN_NOTE.md` | Working notes on a 580-record re-screen of the branch pools (`_pool_grp*.tsv`). It was not completed under one protocol, and its interim totals are not reported. Its overall totals are not used. Groups B4-B6 and B10-B11 of this re-screen (300 records, `_screen_grpB4_results.tsv` and `_screen_grpB10_results.tsv`) are the source of the 32 adjudicated candidates: their 36 admissions, 32 of them absent from the corpus, are the rows of `_adjudicate_input.tsv`. These groups were screened under two closely related strict prompts, not one: B10-B11 added branch-specific notes to the B4-B6 instruction (see the table in the note). The note's header predates that use. |
| `verify_citations.py`, `VERIFY_RESULTS.md`, `fix_bib_*.py`, `trim_bib_urls.py` | Metadata verification of the corpus records. The script marks an arXiv record `OK` when the normalized title similarity is at least 0.75, so `OK` does not mean an exact title match. `VERIFY_RESULTS.md` is a snapshot from an earlier bibliography and lists a few keys no longer in use; venue fields in the corpus files are as recorded at coding and predate later publication: at least 18 original records whose venue is a bare preprint posting carry a refereed venue dated 2024 or 2025 in the survey's bibliography (for example Findings of EMNLP 2024 and NeurIPS 2025), so venue-based unrefereed counts are upper bounds. `SEARCH_LOG_2026-08-17.md` says the arXiv queries are unbounded in date because the API has no clean date bound; that is inaccurate, since the arXiv API supports `submittedDate` range queries. The queries were run without one, and the cutoff was applied at screening. |

### `experiments/section6_audit_v2/`: an earlier illustrative audit, superseded

It contains the audit specification (`audit_spec.json`), the generation harness (`run_audit.py`, which
needs your own `ANTHROPIC_API_KEY`), the 144 raw decisions (`audit_v2_raw.json`), and the analysis
(`analyze.py`, `recompute_masd.py`, `analysis_summary.json`). See that folder's README for how to
rerun it. This endpoint-only audit was reported in earlier drafts of the supplement. The current
manuscript no longer reports it: its supplement section "A Pilot of the Action-Level Metrics" reports a
different experiment (TID, ESD and PAD under per-node replay on qwen3.8-27b and gpt-oss-120b), whose code,
inputs and raw calls are in `experiments/agent_metrics_pilot/` (see its `README.md`; rerunning needs a Groq API key in `GROQ_API_KEY`). The folder is kept so that earlier versions stay
reproducible.

### `extension/`: corpus extension and dual-coded extraction (9-13 November 2026)

The extension ran in three rounds, numbered as in `ADJUDICATION_LOG.md`: round 1 screened a 106-record
candidate pool and coded the existing entries; round 2 coded the entries of the papers admitted in round 1;
round 3 fetched all 183 hits of the targeted query and screened the 123 not screened in round 1, so every
hit has been screened (229 distinct candidates in all), and coded the 2 papers it admitted. Round 8 screened and coded
two studies already cited in the survey that an external review identified as eligible and missing from every
pool (231 candidates in all). Round 11 (13 November 2026) screened and coded one further study named in review
(Klisura et al., ACL 2025, arXiv 2506.02998) and re-adjudicated round-1 record 2601.17492 from its full text
(232 candidates in all; 229 screened blind by both coders, plus the re-screen), and applied `CODEBOOK.md` Part H
to every coded entry: count-determining fields verified against full text where the abstract is silent,
misplaced loci moved, the temporal rule for locus T, and the `operator_basis` field. Round 13 (13 November 2026)
screened one review named in review (Allmendinger, Deck and Müller, arXiv 2604.15078, admitted as prior art; 233
candidates, 230 screened blind by both coders), completed the full-text rule for every coded entry (Part H, "H1
completed"), applied one agent rule to `evidence_type` (Part H8), and added the published version of hu2024free to the
mitigation extraction.

Coder A (Claude Sonnet; Claude Opus in round 8) and coder B (GPT-6.1, OpenAI) worked independently from title and abstract
only (from round 11 the adjudicator also verifies count-determining fields against the full text where the abstract is
silent, `CODEBOOK.md` Part H), under one codebook derived from the survey's own definitions. A third pass (Claude Opus)
adjudicated every field on which they differed, with a written rationale and a deciding quote per
field. The 59 original locus-tagged papers keep the authors' human-coded locus tags; only their
fairness dimension, operator, evidence type and demographic fields were dual-coded. The new papers take
their locus tags from the screening. The per-paper fairness-dimension and operator labels behind the
coverage map (Figure 8) and the operator grid (Figure 9) are now released here.

| File | What it is |
|---|---|
| `CODEBOOK.md` | The codebook for screening (Part A), entry coding (Part B) and mitigation extraction (Part C), with the eligibility amendment (Part F), the operator evidence requirement, the strict rule applied to both cohorts (Part G), and the round-11 amendment (Part H: full-text verification of count-determining fields, locus correction, the temporal rule, `operator_basis`, one setting rule for mitigation extractions, one reuse criterion for the resource inventory). Rules the survey does not state are marked as the protocol's own. |
| `PROMPT_SCREEN.md`, `PROMPT_CODE.md`, `PROMPT_MITIGATION.md` | The task prompts given to both coders. |
| `build_pool.py`, `pool.jsonl`, `search_log.json` | The round-1 candidate pool: 106 distinct records from the 28 papers behind the 32 adjudicated screener admissions (`../corpus/_adjudicate_input.tsv`), 24 reviewer-identified works, and the top 60 by relevance of 183 hits for one targeted arXiv query (verbatim in `search_log.json`), bounded to submissions on or before 10 June 2026. Six records come from two sources; three query hits were already in the corpus, leaving 103 to screen. `search_log.json` also records the round-3 fetch under its `round2` key (183 results, 123 new). |
| `build_pool_round2.py`, `pool2.jsonl`, `screen_input2.jsonl` | Round 3: fetches all 183 hits of the targeted query and writes the 123 not in `pool.jsonl` and not in the corpus (`pool2.jsonl`, with metadata; `screen_input2.jsonl`, the blind screening input). |
| `screen_input.jsonl`, `screen_A.jsonl`, `screen_B.jsonl`, `screen_final.jsonl` | Round-1 screening of the 103 records by each coder and after adjudication. `screen_final.jsonl` holds the amended verdicts: 35 `INCLUDE_TOPICAL`, 2 `INCLUDE_PRIOR_ART`, 66 `EXCLUDE`. The initial verdicts (31 / 2 / 70) are in `screen_final.preelig.jsonl`; the difference is the 4 records the round-5 eligibility amendment admitted. |
| `screen2_A.jsonl`, `screen2_B.jsonl`, `screen2_final.jsonl` | Round-3 screening of the 123 records: 2 `INCLUDE_TOPICAL` (2509.04794, 2604.18038), 121 `EXCLUDE`. The coders agreed on 122 of 123 verdicts (Cohen's kappa = 0.663; includes are rare); the one disagreement was adjudicated. Pooled over rounds 1 and 3 (226 records), the four-way verdict kappa was 0.863; superseded by the pooled value over 230 records (0.847) under `agreement.py` below. |
| `build_code_input.py`, `code_input_existing.jsonl`, `code_existing_A.jsonl`, `code_existing_B.jsonl`, `code_existing_final.jsonl` | Entry coding of the 68 locus entries of the 59 original locus-tagged papers. |
| `code_new_input.jsonl`, `code_new_A.jsonl`, `code_new_B.jsonl`, `code_new_final.jsonl` | Round 2: entry coding of the 34 locus entries of the 31 locus-tagged papers admitted in round 1. |
| `code_new2_input.jsonl`, `code_new2_A.jsonl`, `code_new2_B.jsonl`, `code_new2_final.jsonl` | Round 3: entry coding of the 2 locus entries of the 2 papers admitted in round 3. |
| `pool4.jsonl`, `screen_input4.jsonl`, `screen4_A.jsonl`, `screen4_B.jsonl`, `screen4_final.jsonl`, `code_new4_input.jsonl`, `code_new4_A.jsonl`, `code_new4_B.jsonl`, `code_new4_final.jsonl` | Round 8: screening and entry coding of two studies cited in the survey and identified in external review as eligible and absent from every pool (2604.13705, 2605.28098; both admitted as topical at C3, one grid entry). Coder B as before; coder A was Claude Opus, because the Claude Sonnet command-line coder was unavailable, coding before reading coder B's output, and the same model adjudicated, so coder A and the adjudicator are not independent for these two papers. `code_new3_input.jsonl` (empty) is a leftover of an unused round. |
| `pool11.jsonl`, `screen_input11.jsonl`, `screen11_A.jsonl`, `screen11_B.jsonl`, `screen11_final.jsonl`, `code_new11_input.jsonl`, `code_new11_A.jsonl`, `code_new11_B.jsonl`, `code_new11_final.jsonl`, `references_round11.bib` | Round 11 (13 November 2026): screening and entry coding of 2506.02998 (Klisura et al., ACL 2025; first public 3 June 2025) and the full-text re-adjudication of 2601.17492 (Li et al., FUDLR; first public 24 January 2026, excluded in round 1 from an abstract cut at 1,200 characters). Coder A: Claude Sonnet (subagent); coder B: GPT-6.1. Both are admitted as topical, 2506.02998 at C3 and 2601.17492 at C5, one grid entry each. `screen_final.jsonl` carries the re-adjudicated 2601.17492 line, with its round-1 verdict in `pre_round11_verdict`. `references_round11.bib` holds the two bibliography entries (ACL Anthology and arXiv records). |
| `fulltext_verification.jsonl`, `*_final.preround11.jsonl`, `strict_rule.preround11.jsonl`, `screen_final.preround11.jsonl`, `mitig_final.preround11.jsonl` | Round 11: one row per field checked against a full text under `CODEBOOK.md` Part H (URL and a verbatim quote from the converted text); the `preround11` files keep the earlier versions. The coding files gain `group_named_in_abstract` and the abstract-level codes (`demographic_abstract`, `fairness_dimension_abstract`, `fairness_basis_abstract`, `operator_abstract`, `locus_author`), `fulltext_verified`, `operator_basis` and, where changed, `locus_correction`, `operator_pre_round11` and `round11_note`. Details in `ADJUDICATION_LOG.md`, Round 11. |
| `pool13.jsonl`, `screen_input13.jsonl`, `screen13_A.jsonl`, `screen13_B.jsonl`, `screen13_final.jsonl`, `references_round13.bib` | Round 13 (13 November 2026): screening of Allmendinger, Deck and Müller, arXiv 2604.15078 (first posted 16 April 2026; ECIS 2026 per its arXiv comment). Coder A INCLUDE_PRIOR_ART, coder B BORDERLINE on criterion i; resolved from the full text ("We limited this review to LLM-based MAAI"): prior-art, no locus tag. Round 13 also appends rows with `round` = 13 to `fulltext_verification.jsonl` (H1 completed for every coded entry, H8 evidence type) and one record to `mitig_final.jsonl` (hu2024free, the published EMNLP 2025 Findings version, which evaluates safe prompts, moderation filters and a summarizer). Round 14 replaces the `fairness_dimension_evidence` of two C3 entries (2605.28098 in `code_new4_final.jsonl`, madigan2025emergent in `code_existing_final.jsonl`), whose recorded quotes were operator or attribute evidence, with full-text quotes in which each paper names the family for its own measures (`round14_note`); the codes, and so the figure counts, are unchanged. |
| `build_table6.py`, `table6_papers.json`, `mitig_input.jsonl`, `mitig_A.jsonl`, `mitig_B.jsonl`, `mitig_final.jsonl` | Mitigation extraction: `mitig_final.jsonl` holds 24 dual-coded records (lines 1-24, the papers cited in the mitigation map, Table 6, before the extension studies were added; coders A and B, adjudicated) plus 17 single-pass additions (lines 25-41, Claude Opus, not dual-coded; lines 39-41 added in round 11), as each record's `provenance` field says. Round 11 replaced the Part C `setting` rule with one definition that separates a fixed retrieval pipeline from an agentic one and applied it to every record (`setting_pre_round11` keeps the earlier value; four records change); the round-8 `table6_setting` overrides are gone because the rule now gives the same value, while `table6_effect` and `table6_note` still record full-text effect readings. `table6_membership.json` lists every Table 6 row with all its studies (including those assessed only in the supplement's inventory tables) and their setting, effect, transferred and precursor flags; `python -I build_table6.py --density` derives every density label from it mechanically into `table6_density.json`. *Regrade (2026-12):* Table 6 was regraded with the article's dagger rule, so `ji2025bias`, `zhang2026improving`, `kim2025mitigating` and `hu2024free` (fixed retrieval pipelines) are flagged transferred in `table6_membership.json`, a mixed result no longer counts, and each row carries `printed_density_2026_12`, the label the article prints; the derivation reproduces all 26 labels (rows 9, 11 and 13 changed to Very low, Low and Medium). `table6_papers.json` stays the 2026-11-09 snapshot of 22 rows on which the mitigation extraction ran; re-running `build_table6.py --tex ... --bib ...` on the current source gives 26 rows. `build_table6.py` takes the manuscript source and bibliography as explicit arguments (`--tex`, `--bib`), since neither is in this package; rows marked as extension studies are skipped. The extension studies added to Tables 5 and 6 are assessed, one model pass from abstracts, in the supplement's table of extension papers against the inventory rules. |
| `agreement.py`, `agreement.json`, `disagreements_*.jsonl` | Cohen's kappa and raw agreement per field before adjudication, and every disagreeing record, for rounds 1 and 2, and (from round 11) the pooled values over rounds 1, 3, 8 and 11 and the round-11 pairs (`screen_pooled_*`, `code_new_pooled_*`, `screen11`, `code_new11` keys). Run `python -I agreement.py`. Pooled screening over the 230 records screened blind by both coders (round 13 adds 2604.15078): four-way verdict kappa 0.847 (agreement 0.952); pooled new-entry coding over 40 entries: fairness dimension 0.572, operator 0.737, evidence type 0.886, demographic 0.588 (agreement 0.825); all 108 entries (`code_all_pooled_108`): 0.669, 0.725, 0.890 and 0.749. These describe the blind abstract-level coding before adjudication, not agreement on the final labels. |
| `ADJUDICATION_LOG.md` | One row per adjudicated field with the rationale and deciding quote, the totals, and the eight cases marked `CODEBOOK GAP`; its Round 3 section covers the round-3 screening and coding. |
| `figure_counts.py`, `figure_counts.json` | Regenerates the cell counts of Figures 8 and 9 from the entries with `grid_eligible` = true: 35 original entries (34 papers) and 68 in all (66 papers) after the R6 re-adjudication of 2026-12-04 (37 and 71, 35 and 68 papers, from round 11 to that date); the `extended_corpus` grids are the published figures. After R6: Fig. 8 totals group / individual / counterfactual / unspecified = 50 / 1 / 4 / 13 (53 / 1 / 4 / 13 after round 13; 37 / 0 / 3 / 31 after round 11); Fig. 9 totals ATTENUATE / PRESERVE / AMPLIFY / GENERATE / uncharacterized = 17 / 1 / 10 / 1 / 39 (17 / 1 / 10 / 1 / 42 after round 13; 16 / 0 / 10 / 2 / 43 after round 11). Each block also gives operator by `operator_basis`, the abstract-level fairness basis and dimension grid, `group_named_in_abstract` and the number of full-text-verified entries. The grids over all 68 and 108 coded entries are printed too and kept under the `unfiltered_*` keys. Run `python -I figure_counts.py`. |
| `bibkeys.json` | arXiv id (or DOI) to bibliography key for the 44 admitted papers, with the source of the venue metadata. |
| `build_corpus_extended.py` | Writes `../corpus/corpus_master_extended.json` from the includes of `screen_final.jsonl`, `screen2_final.jsonl`, `screen4_final.jsonl`, `screen11_final.jsonl` and `screen13_final.jsonl`, with each record's `category` from `strict_rule.jsonl`. Run `python -I build_corpus_extended.py [--bib REFERENCES.bib]`; without a bibliography, year and venue fall back to the pool's date and "arXiv preprint". |
| `operator_validation.jsonl`, `*_final.prevalidation.jsonl` | Round 4 (10 November 2026): one further adjudication pass (Claude Opus) re-checked the 56 entries with a substantive operator against the stricter evidence rule in `CODEBOOK.md` ("Operator evidence requirement"); 10 changed, 46 confirmed. One row per validated entry; the `*_final.jsonl` coding files carry the result and the new fields `operator_validated` and `perturbation_sensitivity`, and the `prevalidation` files keep the earlier coding. Figure 9 totals moved from 17/2/22/15/48 to 18/0/18/12/56 (before the round-6 rule below). |
| `eligibility_recheck.jsonl`, `screen_final.preelig.jsonl` | Round 5 (10 November 2026): the eligibility amendment of `CODEBOOK.md` Part F, which separates corpus eligibility from locus-grid eligibility, applied by one adjudication pass (Claude Opus) to the 7 extension records excluded on criterion iii or on the transfer test; 4 were admitted without a locus tag. `ADJUDICATION_LOG.md`, round 5, also records the check of the original cohort against the amended rule (no record removed). |
| `strict_rule.jsonl`, `*_final.prestrict.jsonl` | Round 6 (10 November 2026): one strict rule for both cohorts (`CODEBOOK.md` Part G), applied by one adjudication pass (Claude Opus). (a) A topical paper must report a fairness finding about a demographic, protected or social group on LLM decisions or behavior bearing on agents, directly or through the transfer clause; 27 topical papers that fail (24 original, 3 extension) become `contextual-mechanism-precursor`, 19 original prior-art surveys with no agent scope become `contextual`, and one prior-art record that reports its own measurements becomes topical. (b) A locus entry is counted in Figures 8 and 9 only if its paper is topical, its finding is measured at that locus, and it is coded `demographic` = yes; 40 of 104 entries leave the figures. (c) GENERATE needs comparable upstream evidence at the entry's locus (a cue-free condition does not count), and no operator is copied across a paper's loci; 10 operators were recoded. One line per paper and per entry with reason and quote; the coding files gain `grid_eligible` (and `operator_prestrict`, `strict_rule_note` on recoded entries), and the `prestrict` files keep the earlier coding. Lists are in `ADJUDICATION_LOG.md`, round 6. |
| `*_final.preround7.jsonl`, `strict_rule.preround7.jsonl` | Round 7: the C1 row of the codebook's transfer test (A4) listed "search results", which R1 places at C2 (returned content). With A4 aligned to R1, one adjudication pass (Claude Opus) re-checked every C1 entry and every multi-locus grid entry for a finding measured at the entry's own locus (Part G (b), item 2). Six entries leave the figures (four at C1 measured on returned content, two at C2 whose finding lies at C3 or C5), and the `nguyen2025social` GENERATE reason now states the source's unit (conversations with no earlier stereotyped answer). The coding files carry `grid_eligible` = false and a `strict_rule_note`; changed `strict_rule.jsonl` lines keep `reason_preround7` or `operator_reason_preround7`. Details in `ADJUDICATION_LOG.md`, round 7. |

### `human_validation/`: human check of the coding, stage 1 (15 November 2026)

Two external annotators, neither of them an author, labeled independently and by hand, without AI tools, blind to
the model labels and to each other. T1: all 108 coded entries (96 papers), in random order (seed 20261113); per entry,
locus support, grid eligibility, fairness dimension, operator, and the basis of a substantive operator (a human-only
field). T2: 40 of the 228 extension records screened at the draw (seed 20261114; 20 admitted, 20 excluded), with verdict
and primary locus. The coders labeled from title and abstract only: the sheets they returned are an earlier version of
the kit without the full-text column, and neither coder recorded full-text use. The guide included here is the current
version, which adds a full-text rule and a `used_fulltext` column that these coders did not have. Coder identities are
withheld; the files call them coder1 and coder2.

Stage 1 only. The 40 field-level disagreements between the coders (listed by `score_human.py` in an adjudication
sheet, not released) have not been adjudicated, and the 59 entries whose final labels were decided from the full text
have not been relabelled by humans from the full text. Agreement with the model on those 59 entries is therefore not a
test of the full-text decisions: the coders read only the abstract.

| File | What it is |
|---|---|
| `coder1_T1.csv`, `coder2_T1.csv` | Each coder's T1 labels, keyed by `item_id`: `locus_supported`, `grid_eligible`, `fairness_dimension`, `operator`, `operator_basis` (blank only when the operator is UNCHARACTERIZED), `confidence`, `notes`. |
| `coder1_T2.csv`, `coder2_T2.csv` | Each coder's T2 labels, keyed by `item_id`: `verdict`, `primary_locus`, `confidence`, `notes`. |
| `items_T1.csv` | `item_id` to paper (`paper_id`, arXiv id or other identifier; `bibkey`), `locus`, `cohort`, `is_primary_locus`, and `evidence_stratum`: `fulltext` for the 59 entries whose count-determining fields were decided from the full text under `extension/CODEBOOK.md` Part H (`fulltext_checked` in the coding files; 44 of the 68 grid entries after R6), `abstract_only` for the other 49. The model labels compared are the final labels in `extension/*_final.jsonl` and `extension/strict_rule.jsonl`. |
| `items_T2.csv` | `item_id` to `record_id` (arXiv id), the stratum at the draw, and the status now: one record drawn as excluded (2601.17492) was admitted in round 11 after full-text re-adjudication, and is compared under its current verdict. |
| `agreement.json`, `agreement_report.md` | Output of `score_human.py`: unweighted Cohen's kappa with bootstrap 95% interval (2,000 resamples, seed 20261115), percent agreement and confusion matrices for coder1 vs coder2 and each coder vs the model, on T1 overall and by evidence stratum and on T2. Coder1 vs coder2 kappa: locus support 0.94, grid eligibility 0.85, fairness dimension 0.83, operator 0.86, operator basis 0.80 (34 entries both coders gave a basis), screening verdict 0.96, primary locus 0.96, admitted 1.00. Coder vs model, against the model labels after the R6 re-adjudication of 2026-12-04: abstract-only stratum 0.70 to 0.92 per field; full-text stratum fairness dimension 0.19 and 0.13, grid eligibility 0.47 and 0.43, operator 0.78 and 0.73. R6 removed three entries from the grid that both coders had marked grid-eligible; against the earlier labels grid eligibility over all 108 entries was 0.75 and 0.74 (now 0.69 and 0.68), abstract-only 0.70 to 0.96 and full-text grid eligibility 0.54 and 0.50. The model's locus-support value is derived from `strict_rule.jsonl` and is undefined for 26 entries, which are skipped in that comparison. |
| `HUMAN_LABELING_GUIDE.md` | The coders' instructions, with rules tagged to `extension/CODEBOOK.md` sections (current version; see above). |
| `score_human.py` | The scorer (standard library plus `openpyxl`). It reads the coders' original sheets and an answer key built from the `extension/` coding files, neither of which is in this folder, so it does not run from this folder as is; the CSV files hold the same labels. |

## Screening totals, initial and amended

Rounds 1 and 3 screened 226 records (103 + 123), and round 8 two more (228). Initial verdicts: 33 admitted (31 topical, 2 prior-art) in
round 1 and 2 topical in round 3, 35 in all; 191 excluded. The round-5 eligibility amendment
(`eligibility_recheck.jsonl`, `CODEBOOK.md` Part F) re-checked the 7 round-1 records excluded on criterion iii or
on the transfer test: 4 were admitted (topical, no locus tag), 3 stay excluded. Amended totals: 39 admitted
(37 topical, 2 prior-art), 187 excluded. Round 8 admitted its 2 records as topical, so the extension cohort was 41
(39 topical, 2 prior-art). Round 11 screened one new record (229 screened blind by both coders) and re-adjudicated
one round-1 exclusion from its full text; both are admitted as topical, so the extension cohort was 43 (41 topical,
2 prior-art). Round 13 admitted one prior-art review (230 screened blind by both coders), so the extension cohort is 44
(41 topical, 3 prior-art) and 186 screened records are excluded. The strict rule of Part G
(`strict_rule.jsonl`) then assigns every record of both cohorts a final category. Final categories of the 246 records in
`../corpus/corpus_master_extended.json`: 114 topical, 12 prior-art, 92 contextual, 28 contextual-mechanism-precursor;
the original 202 split 76 / 9 / 92 / 25 and the 44 extension records 38 / 3 / 0 / 3 (round 11 moved
`madigan2025emergent` from contextual to topical and `wang2026observations` from topical to precursor, both from
their full texts). The locus grids of
Figures 8 and 9 (`extension/figure_counts.json`, `extended_corpus` key) count only entries of topical
papers that are measured at their own (corrected) locus and coded `demographic` = yes: 68 entries from 66 papers
(35 entries from 34 original papers, 33 from 32 added papers), against 108 coded entries (106 before round 11,
104 before round 8). *Note (2026-12-04, R6 own-emission re-adjudication, see `extension/ADJUDICATION_LOG.md`):* three entries (`xu2026ducx` C4, `seshadri2026lost` / 2601.17087 C5, `mirza2025malibu` C3) left the grid, which stood at 71 entries from 68 papers (37 from 35 original papers, 34 from 33 added papers) from round 11 to that date. After R6, 44 of the 68 grid entries have their count-determining fields decided from the
full text, 23 from their abstracts (which name the group and the compared quantity) and 1 (a book) from the authors'
summary; every entry records which, with a URL and a deciding quote (`fulltext_checked`, `fulltext_check_url`,
`fulltext_check_quote` or `fulltext_check_basis`). Evidence type under Part H8: 21 direct LLM-agent, 42 non-agentic
LLM, 5 non-LLM.

## What is not released

The original single-rater, per-paper fairness-dimension and operator labels that the figures carried
before the extension are not released; their column totals are given in the supplement, beside the
dual-coded totals, for comparison.

## License and citation

Code is released under the MIT License. Data files are released under CC BY 4.0. If you use them,
please cite the survey.

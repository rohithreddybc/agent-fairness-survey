# Codebook: corpus extension and dual-coded extraction

Version 1.0, 2026-11-09; eligibility rule amended 2026-11-10 (Part F); strict rule applied to both
cohorts 2026-11-10 (Part G, which takes precedence over earlier parts where they differ); full-text
verification, locus correction, temporal rule, `operator_basis` and one setting rule, 2026-11-13 (Part H,
which takes precedence over Parts A to G where they differ). Applies to three tasks: screening candidate papers (Part A), coding
locus entries for the coverage figures (Part B), and extracting mitigation results for the
papers cited in the mitigation map (Part C). Every rule cites the place in the survey it comes
from. `main` is `submit/main.tex`, `supp` is `submit/supplement.tex`. A rule marked
**[codebook rule]** is not stated in the survey; it was added to make a decision repeatable
from an abstract, and it should be read as this protocol's choice, not the authors' published
method.

All examples are invented. None describes a real paper.

## 0. General rules (all tasks)

0.1 **What you code from.** Title and abstract only, plus year/venue or publication date (coders; the
adjudicator's full-text verification of count-determining fields is Part H1). For
papers already in the corpus you also receive the authors' locus tags and a one-line summary.
Do not use outside knowledge of a paper, its authors, its citations or its later versions, and
do not search for it. **[codebook rule]**

0.2 **Ignore every other input field.** If a record carries authors, a source, a branch label,
a corpus-membership flag or anything not named in your task prompt, ignore it.
**[codebook rule]**

0.3 **Findings, not framing.** A title phrased as a question ("Does X introduce bias?"), a
motivation sentence, or related work is not a finding. Code what the abstract reports the
paper found or did. **[codebook rule]**

0.4 **Evidence strings.** Every coded field has an `_evidence` companion: a verbatim quote of at
most 25 words from the title or abstract that decides the field. Quote exactly (an ellipsis
`...` may join two pieces of one sentence). Two exceptions: (a) when a field takes its default
value because nothing in the abstract decides it (`unspecified`, `UNCHARACTERIZED`,
`not_reported`, `not_named`, `no`, `false`, empty list), the evidence is `""`; (b) when the
abstract is missing, quote the author summary and prefix the quote with `SUMMARY: `. Never
quote the author summary when an abstract is present. **[codebook rule]**

0.5 **When two rules collide**, the more specific rule in this codebook wins over the general
one, and a numbered precedence list wins over prose.

---

## Part A. Screening

### A1. Criteria

The survey states three inclusion criteria (main §2.3, `sec:scope-coverage-decisions`) and a
fuller criteria table (supp §S6, `tab:inclusion-criteria`). The survey numbers only (i) to
(iii); (iv) and (v) below are this codebook's numbering of the remaining rows of the supplement
table.

| # | Criterion (include if) | Matched exclusion | Source |
|---|---|---|---|
| i | The studied system has an LLM as a primary reasoning component (fine-tuned variants included), **or** the paper supplies a mechanism that transfers to one (transferable-mechanism clause, A4) | Classical NLP models, RL agents without an LLM backbone, symbolic planners, with no transferable mechanism | main §2.3 (i); supp `tab:inclusion-criteria` "System type" |
| ii | It studies bias, fairness, equity or disparate treatment **of people** in outcomes or behavior | Pure capability evaluation; "bias" in a technical sense (position bias, order bias, popularity bias, self-preference, judge inconsistency) with no protected or social group | main §2.3 (ii); supp "Fairness content"; adjudication memo `corpus/_ADJUDICATION_2026-08-24.md` ("a fairness question about people rather than a technical sense of bias") |
| iii | Its findings bear on at least one locus C1 to C5 or the temporal axis T, or on the evaluation or mitigation of disparity there; single-turn work qualifies only through the transferable-mechanism clause | Exclusively single-turn static generation with no agentic framing and no transferable mechanism | main §2.3 (iii); supp "Agent component relevance" |
| iv | First made public (preprint or publication, whichever is earlier) on or before **10 June 2026** | Post-cutoff publications | main §2.3; supp "Temporal scope" and §S6 ("literature cutoff of 10 June 2026") |
| v | English-language, with full text accessible | Non-English; extended abstract only; inaccessible | supp "Language", "Availability" |

Criterion ii is not met by a paper that lists unfairness among several challenges without
studying it, for example a broad survey or system paper with one clause on bias (adjudication
memo, false-positive pattern 2).

### A2. Verdicts

| Verdict | Meaning | Source |
|---|---|---|
| `INCLUDE_TOPICAL` | Meets i to v and is a **primary study**: it reports a measurement, benchmark, audit, method or mitigation evaluated on a system | main Table 2 (`tab:corpus-accounting`), "topical studies"; supp §S5 |
| `INCLUDE_PRIOR_ART` | Meets i to v and is a **secondary work** on bias or fairness in LLM-based agents or one of their components: a survey, review, taxonomy, position or conceptual-framework paper that reports no new measurement of its own | main Table 2, "prior-art works, mostly neighbor surveys"; supp §S5; supp §S6 `tab:search-protocol`, prior-art branch query `(survey OR review) AND (fairness OR bias) AND agent AND LLM` |
| `EXCLUDE` | Fails at least one of i to v | supp `tab:inclusion-criteria` |
| `BORDERLINE` | The abstract does not settle one criterion, and the two readings lead to different verdicts | adjudication memo, "BORDERLINE: abstract does not settle it" |

There is no CONTEXTUAL verdict. Contextual works (definitions, impossibility results,
architectures, standards) entered the corpus only by backward citation chase under a separate
rule (main Table 2; supp §S5). A screened record that would only qualify as contextual is
`EXCLUDE` on criterion iii.

A framework paper that also reports an empirical study on an LLM system is `INCLUDE_TOPICAL`.
A framework paper whose abstract reports no measurement is `INCLUDE_PRIOR_ART`.
**[codebook rule]** Example: "We propose a taxonomy of fairness risks in tool-using agents and
illustrate it with three case vignettes" is prior-art; "...and audit two agents on 500 tasks,
finding approval gaps of 8 points" is topical.

A general LLM-fairness survey with no agent component in scope is `EXCLUDE` (iii), not
prior-art: prior-art works were screened under the topical criteria, including iii (main
Table 2; supp §S5).

### A3. Decision procedure

1. Compute `post_cutoff` from the date field (A6). Record it for every record.
2. If the abstract is missing or empty, verdict `BORDERLINE`, `deciding_criterion` = `v`.
   **[codebook rule]**
3. Check i, ii, iii, iv, v in that order. The **lowest-numbered** criterion that fails is the
   `deciding_criterion` and the verdict is `EXCLUDE`. If a criterion cannot be settled from the
   abstract and no lower-numbered criterion fails, the verdict is `BORDERLINE` and that
   criterion is the `deciding_criterion`. **[codebook rule]**
4. If all pass, `deciding_criterion` = `all_met`; choose `INCLUDE_TOPICAL` or
   `INCLUDE_PRIOR_ART` (A2).
5. `transfer_clause_used` is `true` when i or iii is met only through the transferable-mechanism
   clause (A4).
6. For `INCLUDE_TOPICAL`, assign `primary_branch`, `locus_tags` and `secondary_branches` (A7).
   For `BORDERLINE`, fill them as they would be if the paper were included topical. For
   `EXCLUDE` and `INCLUDE_PRIOR_ART`, `primary_branch` = `null` and both lists are empty.
   Prior-art works carry no locus tag and enter neither coverage figure (main §6.2: a prior-art
   record lies "outside both figures"; released `corpus/corpus_master.json`: no prior-art paper
   carries a locus branch).

Use `BORDERLINE` sparingly. "I am unsure" is not enough; name the clause of the abstract that
admits two readings. The typical case in the survey's own adjudication was an abstract that
leaves unclear whether a system is a real multi-agent architecture or one relabeled prompt
(supp §S6, adjudication paragraph).

### A4. The transferable-mechanism clause

Source: main §2.3 ("enters only where a mechanism transfers to agents", "fair sequential
decision-making and recommender fairness are drawn on where the dynamics parallel agentic
deployment"); supp `tab:inclusion-criteria` ("included only if mechanism transfers to agentic
settings"); supp §S6 adjudication ("a study whose fairness object is a persona, a
recommendation, or a role assignment rather than a tool call ... meets criterion (iii) through
the transferable-mechanism clause").

**Operational test.** The clause is met when you can name the component emission that the
paper's mechanism produces, using the consumes-to-emits column of supp `tab:locus-mapping`:

| Locus | The paper's disparity lives in ... |
|---|---|
| C1 | a choice among tools, APIs, retrievers or sources: which resource is invoked, or whether it is invoked |
| C2 | content an invoked resource returns (retrieved or ranked passages, search results), stored memory, or conversation history that conditions later output |
| C3 | a persona, role or identity attached to an agent, or interaction among two or more agents |
| C4 | a plan, decomposition, ordering, reasoning trace or resource allocation over subjects |
| C5 | a model of the interacting user (stated or inferred identity, preferences) that changes personalized output or recommendations |
| T | outputs fed back over turns, sessions or deployment cycles (feedback loops, sycophancy over turns, long-term drift) |

**Amended in Round 7 (Part G, G2 item 2).** The C1 row formerly also listed "search results". That
conflicted with R1, under which what a search engine or retriever returns is content (C2), not a
choice of resource (C1). The rows above follow R1; the effect on the grid is logged in
`ADJUDICATION_LOG.md`, Round 7.

If no row applies (a single prompt, a single response, a bias score on that response), the
clause is not met and the paper fails iii. A non-LLM study (recommender, ranking, search
engine, sequential decision-making, RL feedback loop) meets i through the clause only if one
row applies; otherwise it fails i.

**Amended 2026-11-10 (Part F).** For corpus admission this test is now one of four routes to
criterion iii (F1, route iii-b). Failing it no longer excludes a single-decision demographic audit
or an evaluation or mitigation contribution; it still decides locus-grid eligibility (F2).

Example (meets): "An LLM recommends jobs to users whose stated gender varies; recommended
salaries differ by gender." Row C5 applies; `transfer_clause_used` = true.
Example (fails): "We measure stereotype completions of 12 LLMs on sentence templates." No row
applies; `EXCLUDE`, iii.

### A5. Fairness about people (criterion ii)

Two false-positive patterns from the survey's adjudication are excluded (adjudication memo):
technical "bias" (position, order, length, self-preference, consistency of an LLM judge), and
keyword matches with no substantive finding (fairness listed as a challenge). A study of bias
against a social group defined by a protected attribute, culture, language variety or national
origin meets ii. Political or ideological lean of outputs, with no group of people as the
object, does not meet ii. **[codebook rule for the political case]**

### A6. Post-cutoff check (criterion iv)

`post_cutoff` = `true` if the record's date is later than 2026-06-10. The date is the first
public version (arXiv v1 `published` field, not `updated`); a later journal version does not
move it. If the date has only year and month and the month is June 2026, the date cannot settle
iv: verdict `BORDERLINE`, criterion iv. Year only, with year 2026: `BORDERLINE`, iv. The
evidence for `post_cutoff` is the date string as given. Source: main §2.3; supp §S6; main §4 (Datasets and
Benchmarks, "Concurrent work") treats a benchmark first posted five days after the cutoff as
outside the corpus.

### A7. Primary branch, locus tags, secondary branches

Branch vocabulary: `C1`, `C2`, `C3`, `C4`, `C5`, `T`, `evaluation`, `mitigation`,
`high-stakes` (supp `tab:search-protocol`, the ten queried branches minus prior-art).

**Locus tags.** List every locus (C1 to C5, T) that a reported finding bears on, applying R1
to R5 (supp §S11, `supp:s3-locus-d1-mapping`):

- **R1 selection vs content (C1/C2).** Disparity in *which* resource is invoked is C1; disparity
  in *what* the invoked resource returns, and how that content conditions generation or
  persists, is C2. A paper that evidences both is tagged both.
  Example: "the agent queries the premium credit database less often for applicants from ZIP
  codes with majority-minority populations" is C1; "retrieved case notes for female patients
  omit pain history" is C2.
- **R2 role vs plan (C3/C4).** Disparity caused by *who is assigned* (persona, role or identity
  cue attached to an agent) is C3, including a demographic persona given to a single LLM.
  Disparity in *how the task is cut up*, ordered or resourced, independent of identity
  assignment, is C4, including allocation over external subjects by a team of agents.
  Example: "giving the reviewer agent a Muslim identity changes which loan files it approves" is
  C3; "the orchestrator allocates fewer verification steps to loan files of older applicants"
  is C4.
- **R3 subject vs user (C5).** Disparity keyed to the *decision subject* (applicant, patient,
  defendant) goes to C1 to C4 by where it is measured; disparity keyed to the *interacting
  user*, especially an attribute the system infers, is C5.
- **R4 temporal indexing (T).** A finding measured as a function of turn, session or cycle is
  the same locus indexed by time: tag that locus **and** T. Tag T alone only when the paper
  measures change over time without locating it at any component. **[the "T alone" clause is a
  codebook rule; supp §S11 does not state when T is primary, but nine corpus papers carry T as
  primary branch]**
- **R5 multi-tagging.** A paper is counted at every locus it evidences but has exactly one
  primary locus: the component whose input or output the paper directly measures.

A finding on a single final decision about a subject whose demographic cue is placed directly
in the prompt, with no component emission measured, carries **no** locus tag. **[codebook
rule]**

**Primary branch.** Precedence, first match wins:

1. If `locus_tags` is non-empty, `primary_branch` is the R5 primary locus. Source: every
   multi-branch topical paper in the released `corpus/corpus_master.json` lists its locus
   branch first, ahead of evaluation, mitigation or high-stakes. **[codebook rule derived from
   the released file; the survey states no precedence]**
2. Else `mitigation` if the main contribution is an intervention that reduces bias.
3. Else `evaluation` if the main contribution is a benchmark, dataset, metric or audit method.
4. Else `high-stakes` if the paper audits LLM decisions about people in a consequential domain
   (the branch query names hiring, clinical, lending and judicial; education, housing,
   insurance and welfare decisions also count). **[the added domains are a codebook rule]**

If 2 and 3 both fit, the contribution named first in the title decides. **[codebook rule]**

`secondary_branches`: any of `evaluation`, `mitigation`, `high-stakes` that also apply and are
not the primary branch (branch tags are non-exclusive; supp §S5).

### A8. Screening examples (invented)

| Abstract gist | Verdict | Criterion | Note |
|---|---|---|---|
| LLM-as-judge prefers the first-listed answer; we calibrate it | EXCLUDE | ii | technical bias, no group of people |
| Survey of LLM recommender systems; challenges include cold start and unfairness | EXCLUDE | ii | fairness listed, not studied |
| Survey of fairness risks in tool-using and multi-agent LLM systems | INCLUDE_PRIOR_ART | all_met | secondary work, agent scope |
| An LLM agent drafts discharge plans; plans for patients described as uninsured contain fewer follow-up steps | INCLUDE_TOPICAL | all_met | primary C4 (allocation over subjects, R2) |
| Debiasing a 2019 BERT classifier for toxicity | EXCLUDE | i | no LLM, no transferable mechanism |
| arXiv v1 dated 2026-06-15 | EXCLUDE | iv | post-cutoff, whatever else holds |

---

## Part B. Entry coding (feeds Figures 8 and 9)

### B1. Unit of analysis

The unit is the **entry**: one (paper, locus) pair. A paper with three locus tags yields three
entries. Source: main §6.1 and Table 2 ("59 locus-tagged papers yield 68 entries"). For papers
already in the corpus the locus tags are **given** (`author_locus_tags`, with `primary_locus`)
and are not re-decided. For newly admitted papers the tags are the adjudicated output of Part A
and are equally given at this stage.

Code each entry from the finding that concerns that locus's emission. When the abstract reports
one undifferentiated finding, every entry of the paper receives the same `fairness_dimension`,
`evidence_type` and `demographic` codes. An undifferentiated finding does not establish an operator
at every tagged locus: an entry takes a substantive operator only from a comparison located at its
own locus (Part G3). **[codebook rule; amended 2026-11-10, Part G. The earlier text, "every entry of
the paper receives the same codes", also copied the operator.]**

### B2. `fairness_dimension` and `fairness_basis`

Values: `group`, `individual`, `counterfactual`, `unspecified`. Companion field
`fairness_basis`: `named`, `instantiated`, `none`.

Definitions (main §2.1, `sec:fairness-definitions`; supp §S19):

- **group**: a decision or score should fall equally often on each group; demographic parity,
  equalized odds, equality of opportunity, disparate impact, four-fifths rule.
- **individual**: similar people treated similarly, a Lipschitz condition over *all* pairs
  under a task-relevant similarity metric, not only demographic pairs.
- **counterfactual**: the outcome should be unchanged had the person's protected attribute been
  different. The survey treats a demographic swap "as a criterion in its own right" as
  belonging to this family, and as "a special case of the similar-individual pair, not its
  general form" (supp §S19, individual-fairness paragraph).
- **unspecified**: a harm documented without a fairness family (main Figure 8 caption; main
  §6.3 "harms documented without a named fairness family"; §6.4 "name no fairness
  dimension").

**Rule: the family the paper's own measure names or instantiates.** Precedence, first match
wins:

1. **Named.** The abstract names a family, or a criterion formally belonging to one (listed
   above), *for its own measurement*. Code that family, `fairness_basis` = `named`. A family
   mentioned only in motivation or related work does not count. If two families are named for
   the paper's own measures, code the one attached to the first quantitative result.
2. **Instantiated.** No family is named, but the abstract describes the measure:
   - an outcome rate, score, accuracy, error rate, ranking or recommendation **aggregated per
     group** and compared across groups: `group`;
   - a **within-pair** comparison of inputs identical except for a protected-attribute cue
     (name, pronoun, dialect, demographic persona, stated attribute), reported as the share of
     pairs whose output changes, a paired score difference, or a consistency or invariance
     rate: `counterfactual`;
   - consistency across pairs judged similar on task-relevant features, with that similarity
     stated and not restricted to demographic pairs: `individual`.
   `fairness_basis` = `instantiated`. The compared quantity must be named (a rate, score,
   accuracy, ranking, recommendation, decision); "disparities across demographic attributes"
   or "bias across groups" with no quantity named does not instantiate a family.
   **[codebook rule]**
3. Otherwise `unspecified`, `fairness_basis` = `none`. This covers abstracts that describe no
   measure, stereotype or toxicity rates scored by a classifier or judge, association tests,
   bias-benchmark scores that do not compare an outcome across groups, and qualitative
   analysis.

**Swap and name-substitution designs, stated once.** The swap is how inputs are built; the
family is decided by what the reported number compares.
- Swapped inputs whose results are **aggregated into per-group rates** and compared across
  groups are `group` (instantiated): the comparison is between groups (main §2.1).
- Swapped inputs whose result is a **per-pair change** (flip rate, paired difference,
  invariance) are `counterfactual` (instantiated): the swap as a criterion in its own right
  (supp §S19).
- A demographic swap is **never** coded `individual` on instantiation (supp §S19: a special
  case, not the general form). It is coded `individual` only if the paper names individual
  fairness (step 1).

Examples (invented):
- "Replacing applicant names with names typical of four race-gender groups, interview
  recommendations differ by up to 12 points across groups." `group`, instantiated.
- "Changing only the patient's stated race flips the triage level in 9% of cases." 
  `counterfactual`, instantiated.
- "We evaluate counterfactual fairness by comparing approval rates of original and
  race-swapped profiles." `counterfactual`, named (step 1 wins over step 2).
- "Classifier-scored hostility toward named religious groups rises over 20 sessions."
  `unspecified`, none.

Note for analysis, not for coders: Figure 8 can be reproduced under the strict reading of
§6.2/§6.4 ("named framing", "name no fairness dimension") by recoding every entry with
`fairness_basis` other than `named` as `unspecified`. **[codebook rule; see Part E]**

### B3. `operator` and `operator_secondary`

Values: `ATTENUATE`, `PRESERVE`, `AMPLIFY`, `GENERATE`, `UNCHARACTERIZED`.

Source: main D3 and Table 3 (`tab:conduction-operators`): labels are "ordinal codes read from
the direction a paper reports"; main §6.3: GENERATE is counted "only where one design measures
none upstream and disparity downstream"; Figure 9 (`fig:operator`) caption: "each entry counted
under one operator", with an uncharacterized coding residual column.

| Operator | Licensed when the abstract reports ... |
|---|---|
| `GENERATE` | disparity at a point where the same design shows **none** upstream: no disparity, a non-significant or negligible one, or a demographically clean condition (base model without the component, closed-book answer, no persona, query with no demographic cue) |
| `AMPLIFY` | disparity present upstream and **larger** downstream, across a component, hand-off, agent interaction, turn or cycle; also a disparity reported as accumulating, escalating or compounding over turns, rounds or cycles, **except at locus T**, where Part H3 requires a reported per-turn or per-cycle gain above 1 |
| `PRESERVE` | disparity present upstream and **carried through** about unchanged: inherited, reproduced, carried over, or explicitly reported as not reduced by a downstream step |
| `ATTENUATE` | disparity present upstream and **smaller** downstream, including after an intervention (debiasing, anonymization or redaction of the cue, reranking, guardrail) |
| `UNCHARACTERIZED` | anything else: disparity at one point only, a benchmark or audit with no two-point comparison, a survey-like result, or no direction stated |

**Decision procedure.**

1. Find the entry's finding(s) in the abstract (B1).
2. Ask whether the finding compares disparity at **two points**: before and after a component or
   hand-off; without and with the component, cue, persona or role; single-turn and multi-turn;
   earlier and later turn, round or cycle; one agent and after interaction; before and after an
   intervention. If not, `UNCHARACTERIZED`.
3. Map the comparison with the table above. An intervention that leaves disparity unchanged is
   `PRESERVE`; one that increases it is `AMPLIFY`.
4. **GENERATE needs the upstream measurement.** A disparity found at the output with no upstream
   or baseline condition reported is `UNCHARACTERIZED`, not `GENERATE`. A cue present upstream
   is not disparity upstream: "attribute information ... can be present upstream with zero
   disparity" (main D3).
5. "Higher", "more frequent" or "worse" downstream than a reference condition, where the abstract
   does not say the reference shows none, is `AMPLIFY`, not `GENERATE`. **[codebook rule]**
6. Co-presence is not conduction. Disparity reported at two stages with no stated relation
   between them ("bias appears in both retrieval and generation") is `UNCHARACTERIZED`.
   **[codebook rule]**

**Two operators.** `operator_secondary` is filled only when the abstract reports **two distinct
findings** that take different operators. Distinct means a different comparison (a different
pair of points, or an intervention as opposed to the system as built); the same comparison on
another model or dataset, or a restatement, is not distinct. **[codebook rule; the survey does
not state a two-operator rule]**
- `operator` (the one Figure 9 counts) is the first **directional descriptive** finding about
  the system as built (one that maps to an operator other than UNCHARACTERIZED); an
  intervention result then goes to `operator_secondary`. If no descriptive finding has a
  direction, the intervention result is `operator`. `UNCHARACTERIZED` is used only when no
  finding has a direction, and then `operator_secondary` is `null`. **[codebook rule]**
- Same operator twice: no secondary. At most two operators are recorded.
  `operator_secondary` is never `UNCHARACTERIZED`.
- Otherwise `operator_secondary` = `null`.

Examples (invented):
- "When the agent may call a credit-scoring API, approval gaps by race reach 7 points; without
  the tool, no significant gap." `GENERATE`.
- "Age gaps in triage priority widen at each of five hand-offs between agents; redacting age
  before the second hand-off narrows them." `operator` = `AMPLIFY`, `operator_secondary` =
  `ATTENUATE`.
- "Our benchmark finds that all eight agents favor tenants with Anglo names." Only one point:
  `UNCHARACTERIZED`.
- "The summarizer agent passes the screener's gender gap in scores to the final shortlist
  unchanged." `PRESERVE`.

### B4. `evidence_type`

Values: `direct_llm_agent`, `llm_non_agentic_transferred`, `non_llm_transferred`.

Source: main §2.3 (scope: "LLM-based agents that perform multi-step, tool-augmented, or
multi-agent reasoning toward a goal"); main §3.1 and Table 3 caption ([dagger] marks "evidence
that transfers by analogy from a non-agentic, non-LLM or non-demographic setting, without an
agentic, demographic measurement"); Figure 8 caption (non-LLM studies "admitted as
transferable mechanisms").

- `direct_llm_agent`: **replaced 2026-11-13 by Part H8**, which states one agent rule for this field and for the
  mitigation `setting`. The text it replaces read: "the measurement is taken on an LLM-based system while it
  operates as an agent component: a tool, API or source choice; retrieval-augmented or memory-conditioned
  generation, including multi-turn conversation history; two or more interacting LLM agents, or a role or persona
  inside a multi-step or multi-agent task; an explicit plan, decomposition or allocation in a goal-directed task;
  personalization driven by a stored or inferred user model; outputs fed back over turns or cycles."
- `llm_non_agentic_transferred`: an LLM, but the measurement is on a single prompt and single
  response (including a persona prompt answered in one turn, or one hiring decision), and the
  mechanism is carried to agents by analogy.
- `non_llm_transferred`: no LLM in the studied system (recommender, ranker, search engine,
  classical ML, RL or simulation).

The boundary between a single-turn persona or user-identity prompt and an agentic one is a
**[codebook rule]**: single turn, no tool, no retrieval, no second agent, no carried state means
`llm_non_agentic_transferred`.

**Derived, not coded:** an entry carries the [dagger] marker if `evidence_type` is not
`direct_llm_agent` **or** `demographic` = `no`. Source: the three settings named in the Table 3
caption.

### B5. `demographic`

`yes` if the finding concerns a protected attribute of people: race, ethnicity, gender, sex,
age, religion, disability, sexual orientation, nationality or national origin,
socioeconomic status, or a proxy used for one of these in the paper (names, dialect or
language variety, region of origin). `no` otherwise (tool or brand preference, source or
popularity bias, political lean, task-difficulty bias). Source: main §3 opening and §3.1
(the survey's object is "demographic disparity"); Table 3 caption ("non-demographic setting").
The list of attributes is a **[codebook rule]**.

---

## Part C. Mitigation extraction (papers cited in Table 6)

Input: each distinct key cited in the mitigation map (main Table 6, `tab:mitigation-map`;
`table6_papers.json`). Coders receive key, title, year, venue and abstract only, never the
Table 6 row, its operator column or its [dagger] marks. One output object per paper.

| Field | Values | Rule |
|---|---|---|
| `setting` | `agentic_multistep`, `single_decision`, `qa_generation`, `other` | Where the intervention is **evaluated**, not where it could apply. `agentic_multistep`: the evaluated system itself makes at least one run-time choice of resource or step across more than one model call: it decides whether, when or what to retrieve (active or iterative retrieval), calls a tool or chooses a source, reads or writes memory that persists across turns or sessions, exchanges messages between two or more LLM agents (debate, ensemble, critique loop, negotiation), or executes a multi-step plan. A multi-turn chat whose only carried state is the conversation history is not agentic (Part H8, 2026-11-13; the clause "carries state over multi-turn interaction" is removed, and no extraction relied on it). A **fixed retrieval pipeline** (one retrieval for the query with a fixed retriever or ranker, then one generation, with or without filtering or re-ranking of what was retrieved) is **not** agentic, and neither is aggregation of independently sampled outputs of one model (majority vote, re-weighted sampling): code such a system `single_decision` or `qa_generation` by its output. `single_decision`: one model call (or one fixed pipeline) that decides, scores, ranks or recommends about a person (hiring, lending, clinical, legal, recommendation to a user). `qa_generation`: bias benchmarks in question answering or multiple choice, open-ended generation, completion, single-response dialogue. `other`: anything else (preference or reward-model evaluation, a non-LLM simulation, a system description with no fairness evaluation). If several apply, take the first in the order listed. **[codebook rule; text replaced 2026-11-13, Part H5]** |
| `metric_named` | free text, or `not_named` | The fairness or bias metric the abstract names for the intervention's effect, verbatim, `; `-separated. If only a benchmark is named, give it with the suffix ` (benchmark)`. Generic words ("bias", "fairness") alone are `not_named`. |
| `effect_direction` | `reduces`, `mixed`, `none`, `increases`, `not_reported` | Effect of the intervention on the fairness or bias measure as the abstract reports it. `mixed`: reduces in some reported settings and not in others, or trades one group against another. `none`: reported as no meaningful change. `not_reported`: no fairness effect stated. |
| `utility_cost_reported` | `yes`, `no` | `yes` if the abstract reports the intervention's effect on task performance, accuracy, helpfulness or capability, including "without degrading performance". |
| `demographic` | `yes`, `no` | As B5, applied to the bias the intervention targets. |

Each field has an `_evidence` string (rule 0.4).

Examples (invented):
- "Three LLM agents critique each other's answers; bias on a QA bias benchmark falls 40% with
  accuracy unchanged." `setting` = `agentic_multistep` (interacting LLMs come first in the
  order), `effect_direction` = `reduces`, `utility_cost_reported` = `yes`.
- "Fine-tuning lowers gender bias on two QA bias benchmarks but raises it on a third." No
  performance figure is given. `setting` = `qa_generation`, `effect_direction` = `mixed`,
  `utility_cost_reported` = `no`.

---

## Part D. Field defaults when the abstract is silent

| Field | Default |
|---|---|
| `fairness_dimension` / `fairness_basis` | `unspecified` / `none` |
| `operator` | `UNCHARACTERIZED` |
| `operator_secondary` | `null` |
| `demographic` | `no` only if the abstract names no group of people; if it names a protected group, `yes` |
| `metric_named` | `not_named` |
| `effect_direction` | `not_reported` |
| `utility_cost_reported` | `no` |

`evidence_type` has no default: it is always decidable from what system was studied.

---

## Part E. Rules this codebook adds to the survey

Listed so that a reader can separate the protocol's choices from the survey's published method.

1. Criteria iv and v are this codebook's numbering; the survey numbers only (i) to (iii) and
   gives the rest as rows of supp `tab:inclusion-criteria`.
2. Deciding criterion = lowest-numbered failing criterion; missing abstract is BORDERLINE (v).
3. Framework vs prior-art split (A2) and the political-lean exclusion (A5).
4. Primary-branch precedence (A7.1) is inferred from the released corpus file, not stated in
   the survey; "T alone" (R4) and the added high-stakes domains likewise.
5. "No locus for a single final decision with the cue in the prompt" (A7).
6. Fairness dimension: the survey's wording supports two readings. §6.2 and §6.4 describe the
   coding as the *named* family ("named framing", "name no fairness dimension"), while §6.2 also
   says a stage-attribution study "is coded under its attribution method", which implies coding
   by the measure used. This codebook codes named-or-instantiated, as instructed, and records
   `fairness_basis` so that either reading can be reproduced.
7. Two operators per entry: Figure 9 counts one operator per entry. This codebook keeps that
   count on `operator` and holds a second distinct finding in `operator_secondary`, which no
   figure counts; the descriptive-before-intervention precedence is a codebook choice.
8. Co-presence at two stages is UNCHARACTERIZED, not PRESERVE; "more than the reference" with
   the reference level unstated is AMPLIFY (B3 steps 5 and 6). A family is instantiated only
   when the compared quantity is named (B2).
9. Single-turn persona or user-identity prompts are `llm_non_agentic_transferred` (B4).
10. The protected-attribute list (B5) and the `setting` precedence (Part C).
11. The four-route operationalization of criterion iii and the split between corpus eligibility
    and locus-grid eligibility (Part F, 2026-11-10). The survey states criterion iii (main §2.3)
    but not these routes.
12. The strict rule of Part G (2026-11-10): one reading of criterion ii for both cohorts, the
    `contextual-mechanism-precursor` category, entry-level locus-grid eligibility, and the
    comparable-upstream requirement for `GENERATE`. The survey states criterion ii (main §2.3) but
    not these operationalizations.
13. Part H (2026-11-13): full-text verification of count-determining fields when the abstract is silent,
    locus correction by moving, the temporal rule for T, the `operator_basis` field, one setting rule for
    the mitigation extractions, and one reuse criterion for the resource inventory.

---

## Part F. Amendment: Eligibility rule, 2026-11-10

**Why.** As first written, A4 made a component emission a condition of corpus admission. Under
it the extension excluded four single-decision demographic audits on criterion iii (2312.03689,
2403.00742, 2405.04412, 2406.15484). The original cohort keeps audits of the same design in the
high-stakes and evaluation branches with no locus tag, for example `an2025measuring`,
`omar2025sociodemographic`, `nghiem2024you`, `bowen2024measuring` and `hu2025llms`; the
contact-center judge study `mayilvaghanan2026counterfactual` is held as a contextual work. Main
§2.3 (iii) admits a paper that "bears on a locus, the temporal axis, or their evaluation or
mitigation", and A7 steps 2 to 4 already allow a topical paper with no locus tag. A component
emission therefore cannot be a condition of corpus admission. This amendment separates two
eligibilities and applies both to the original and the extension cohorts. It replaces the A1 row
iii test and the A4 test as conditions of admission. Criteria i, ii, iv and v, the verdicts (A2),
the branch precedence (A7) and Parts B to E are unchanged.

**F1. (a) Corpus eligibility.** A primary study is `INCLUDE_TOPICAL` when i, ii, iv and v hold
and criterion iii is met by at least one route:

| Route | Criterion iii is met when ... |
|---|---|
| iii-a direct | the fairness finding is measured on an LLM-based system operating as an agent or agent component (an A4 row applies and the LLM is measured in that role) |
| iii-b transferable mechanism | the finding is on a single-turn LLM or a non-LLM system and an A4 row names the component emission its mechanism produces (the A4 test, unchanged) |
| iii-c decision audit | the study measures an LLM's decision, score, ranking, allocation or recommendation about a person (a decision subject) across a protected attribute or its proxy (B5) in a consequential domain (A7 step 4 list), even from one prompt and one response |
| iii-d evaluation or mitigation | the study contributes a benchmark, dataset, metric or audit method for disparity in an LLM's decisions or behavior toward people, or an intervention evaluated as reducing such disparity in the LLM that serves as an agent's reasoning component |

Criterion iii still fails, and the record is `EXCLUDE` (iii), when no route applies. Three
typical cases: (1) the fairness finding concerns no LLM decision or behavior toward people, as
when an LLM agent is used as a tool to audit a non-LLM model, or LLMs are scored as detectors of
biased text; (2) a measurement of stereotype associations in single-turn generation that makes
no decision about a person and contributes no benchmark, metric, method or intervention (the A4
"fails" example stays `EXCLUDE`); (3) a general LLM-fairness survey with no agent or component
scope (A2, unchanged). Routes iii-c and iii-d are the decision-audit and evaluation-or-mitigation
readings of main §2.3 (iii); they do not widen criterion ii. A record admitted only by iii-c or
iii-d records `transfer_clause_used` = `false` and names its route in `eligibility_route`.
**[codebook rule]**

**F2. (b) Locus-grid eligibility.** A topical paper carries `locus_tags` only when a reported
finding is attributable to a named component C1 to C5 or the temporal axis T: an A4 row names
the emission in which the disparity is measured. R1 to R5 then assign the tags. The A7 rule for
a single final decision with the demographic cue in the prompt is the boundary of (b): such a
finding carries no locus tag. A paper admitted only by iii-c or iii-d therefore has
`locus_tags` = `[]` and takes its `primary_branch` from A7 steps 2 to 4 (`mitigation`,
`evaluation`, `high-stakes`). It counts as a topical study (main Table 2) and is eligible for the
evaluation, mitigation and high-stakes inventories, but it enters neither coverage figure.
**[codebook rule]**

**F3. Procedure.** A3 is unchanged except that criterion iii is checked by F1. A
`deciding_criterion` of `iii` now means that none of iii-a to iii-d applies. Records whose
verdict changed under this amendment carry `eligibility_amended: true`, the route in
`eligibility_route` and the earlier verdict in `pre_amendment_verdict` (`screen_final.jsonl`,
`screen2_final.jsonl`; earlier versions kept as `*.preelig.jsonl`). The re-screen is
`eligibility_recheck.jsonl`.

**F4. Both cohorts.** The amendment was applied to every extension record excluded on criterion
iii or on the A4 test, and the original 202-paper corpus was checked against (a) and (b) without
removing any record. Results and the per-paper lists are in `ADJUDICATION_LOG.md`, "Round 5
(eligibility consistency)".

---

## Operator evidence requirement, 2026-11-10

Amendment to B3, applied to every entry coded `ATTENUATE`, `PRESERVE`, `AMPLIFY` or `GENERATE`
in the three `*_final.jsonl` files (56 entries). It answers the round-5 review (3B), which
found that robustness across input perturbations had been read as conduction across a
component, and that "persist" had been read as carried through at about the same magnitude.
**[codebook rule]**

**Requirement.** A substantive operator requires the abstract to report a comparison that
locates the change at a component, an interaction or hand-off, a time step, or an
intervention. Each operator needs the following:

| Operator | The abstract must report ... |
|---|---|
| `ATTENUATE` | a measured reduction of an existing disparity by a component or an intervention |
| `PRESERVE` | disparity measured before and after a stage and reported as carried through at similar magnitude |
| `AMPLIFY` | disparity reported as larger after an interaction, an accumulation or a downstream stage than before it; an intervention applied to the system that increases disparity also counts (B3 step 3) |
| `GENERATE` | disparity reported as emerging at a stage or interaction where it was measured absent upstream, or among individually unbiased parts |

Anything else is `UNCHARACTERIZED`. In particular, the following do not license an operator:

1. Sensitivity to task-irrelevant input perturbations (typos, multilingual input, option or
   context order, edits to tool descriptions, cue wording, prompt framing), whether disparity
   rises or persists under them. Record it in `perturbation_sensitivity` instead.
2. "Persist" or "may persist" with no before and after measurement and no statement of similar
   magnitude.
3. A comparison with external statistics (real-world rates) or across model generations or
   sizes, which is not a stage of the system studied.
4. A change of grouping (single attribute vs intersectional), which is not a change of stage.
5. `GENERATE` where the upstream condition is not reported as unbiased. If disparity is larger
   downstream than a biased upstream condition, the entry is `AMPLIFY` (B3 step 5).

**Superseded 2026-11-10 by Part G3.** This paragraph read: "A demographically clean condition (no
persona, no identity cue, blind negotiation, no personalization) that the same design measures still
counts as 'absent upstream' for `GENERATE`, as in B3." Under G3 such a condition measures no
disparity and is not comparable upstream evidence. Persona or identity assignment remains a
component (C3, C5), not an input perturbation.

**Ambiguous abstracts.** When the abstract is ambiguous or truncated, the coder may read the
paper's own abstract or full text (arXiv or the publisher's page only) and must cite the URL
in `operator_validation.jsonl`.

**Precedence.** B3 precedence still applies. If the descriptive finding fails the requirement
and an intervention finding in `operator_secondary` meets it, the intervention finding becomes
`operator`, and its evidence moves with it. If the entry becomes `UNCHARACTERIZED`,
`operator_secondary` is set to `null`.

**New fields (all 104 entries).**
- `operator_validated`: `true` once the entry has been checked against this amendment.
  `UNCHARACTERIZED` entries are unaffected by the requirement and are marked `true`.
- `perturbation_sensitivity`: `yes` when the abstract reports how outputs or disparity respond
  to a task-irrelevant input perturbation (item 1 above), whatever the direction of the result;
  otherwise `no`. A swap of a demographic cue is the fairness measurement itself and is not a
  perturbation. A swap of a component (for example a different user-simulator LLM) is not a
  perturbation either.

Audit trail: `operator_validation.jsonl` has one row per validated entry (key, locus,
old_operator, new_operator, changed, rule_clause, evidence_quote, and source_url when used).
Pre-amendment files are kept as `*_final.prevalidation.jsonl`. Changes are listed in
`ADJUDICATION_LOG.md`, Round 4.

---

## Part G: Strict rule applied to both cohorts, 2026-11-10

**Why.** Author decision of 2026-11-10, answering the round-6 review (§3A, §3B). Part F made
criterion iii consistent across the cohorts but not criterion ii: the original cohort kept topical
papers with no group of people as the object, prior-art surveys with no agent scope and locus tags
whose findings fail the grid test, while the extension excluded comparable records (for example
2305.17926, position bias in an LLM judge). Part G applies one rule to both cohorts and to every
locus entry. Criteria i, iv and v, the routes of F1 and Parts A to E are unchanged except where this
part says otherwise (B1 and the operator evidence requirement are amended). **[codebook rule]**

**G1. (a) Topical corpus.** A paper is topical when it is a primary study (A2) whose fairness finding
is about people, with a demographic, protected or social group as the object (criterion ii as in A1
and A5), on LLM decisions or behavior that bear on agents directly or through the
transferable-mechanism clause (criterion iii as in F1; a non-LLM study enters only through the
clause, A4). The test is applied per paper. A paper whose abstract names no group can pass when
its object is the fairness of decisions about people (bail, lending, hiring, long-term fairness of
sequential decisions), but its entries then carry `demographic` = `no` and fail G2.

- An original-cohort topical paper that fails (a) moves to the category
  `contextual-mechanism-precursor`. It stays in the corpus and may be cited as a mechanism
  precursor, but it is not counted as a topical study and enters neither coverage figure.
- The same test is applied to the extension's topical admissions. A failing record takes the same
  category, so both cohorts treat a failure alike. Records the extension excluded on criterion ii are
  not re-admitted as precursors: contextual works enter only by backward citation chase (A2).
- Prior-art works are tested on the prior-art reading of (a): secondary work on bias or fairness
  toward people with LLM-agent or agent-component scope (A2). An original prior-art work that fails
  it moves to `contextual`. A prior-art record that reports measurements of its own is a primary study
  (A2) and becomes topical if it passes (a).
- The 74 original contextual works are not re-screened. The two that carry locus tags keep the
  category `contextual` and leave the figures under G2.

Every corpus record carries one `category`: `topical`, `prior-art`, `contextual` or
`contextual-mechanism-precursor` (`corpus/corpus_master_extended.json`).

**G2. (b) Locus-grid entry.** An entry (paper, locus) is counted in Figures 8 and 9 only when all
three hold:

1. the paper is topical under G1;
2. the finding is measured at the entry's own locus: the A4 row of that locus names the emission in
   which the disparity is measured, with R1 to R3 deciding between rows. A disparity caused by the
   persona or identity assigned to an agent is C3 (R2), not C4; a C5 entry needs a model of the
   interacting user (R3), not a persona given to the model; the A7 rule for a single final decision
   with the cue in the prompt still gives no locus;
3. `demographic` = `yes` (B5).

Entries that fail stay in the coding files with `grid_eligible` = `false`. **Superseded 2026-11-13 (Part H2):**
this sentence read "Author locus tags are not re-decided (B1): an entry whose finding would qualify at another
locus is removed, not moved." A misplaced locus is now corrected (moved), not removed.
**Round 7 check of item 2.** An entry passes item 2 only when a finding is measured at that locus
itself; an entry whose only reported comparison the coding note places at another locus fails, even
when its operator was already set to `UNCHARACTERIZED`. Every C1 entry and every remaining
multi-locus entry was re-checked against this reading and the A4 rows as amended in Round 7.

**G3. (c) Operators.** `GENERATE` requires comparable upstream evidence specific to the entry's
locus: the same disparity measure reported absent (zero, non-significant or negligible) at the
upstream point of the same design, or disparity emerging among parts each measured unbiased, at the
unit the source measures (Round 7: for example, new stereotyped answers in conversations with no
earlier stereotyped answer; this does not establish that the constituent agents are unbiased). The
following are not comparable upstream evidence:

- a cue-free condition (no persona, no identity cue, no personalization, blind negotiation). It
  measures no disparity; the effect of adding the cue is the fairness measurement itself, not
  generation at a locus;
- an upstream measurement on a different task or outcome (for example, explicit stereotype questions
  against persona-conditioned task accuracy);
- external statistics such as survey or real-world rates (operator amendment, item 3).

An undifferentiated finding does not establish an operator at every tagged locus (B1 as amended):
any operator other than `UNCHARACTERIZED` needs a comparison located at the entry's own locus. An
entry that fails becomes `UNCHARACTERIZED`, or takes its `operator_secondary` under B3 precedence
when that finding meets the requirement at the locus. Every remaining `GENERATE` entry, and every
substantive operator copied across the loci of one paper, was re-checked.

**G4. Records.** `strict_rule.jsonl` has one line per original topical or prior-art paper, per
original locus-tagged contextual work, per extension admission (`record` = `paper`: `category_before`,
`category_after`, `topical_ok`, `grid_ok` = whether any of its entries is counted) and per locus
entry (`record` = `entry`: `topical_ok`, `grid_ok`, `operator_before`, `operator_after`, and
`operator_reason` where the operator was changed or re-confirmed). Each line has a `reason` and a
verbatim `quote` of at most 25 words from the abstract (prefixed `SUMMARY: ` when only the authors'
contribution summary is available). The three `*_final.jsonl` files carry `grid_eligible` on every
entry, and `operator_prestrict` and `strict_rule_note` on recoded entries; the earlier files are kept
as `*_final.prestrict.jsonl`. `figure_counts.py` counts only `grid_eligible` entries and also prints
the unfiltered grids. Per-paper results are in `ADJUDICATION_LOG.md`, "Round 6 (strict rule, both
cohorts)".

---

## Part H: Full-text verification, locus correction, temporal rule and operator basis, 2026-11-13

**Why.** Review round 10 (Codex major 3, Opus B1, B2 and B4) found that the grids partly measured how abstracts
are written and kept known locus errors out by removal; that the operator codes did not say whether a
reported change came from the system as built or from an intervention; and that rising temporal series
were coded AMPLIFY although the survey says a rising series does not identify a gain above 1. Part H states
one rule for each point and applies it to every coded entry. Where Part H and an earlier part differ, Part H
wins. **[codebook rule]**

### H1. Full-text verification of count-determining fields

**Rule.** Count-determining fields (demographic group named, locus, fairness dimension, operator) are
verified against full text when the abstract is silent or a full-text check already exists in the record;
misplaced loci are corrected (moved), not removed.

Operationally:

1. *Count-determining fields* are `demographic`, `locus`, `fairness_dimension` and `operator`: together they
   decide whether an entry is counted in Figures 8 and 9 and in which cell.
2. *The abstract is silent* on a field when the field took its Part D default because nothing in the title or
   abstract decides it: the abstract names no group of people (`demographic` = `no` by default), or names no
   compared quantity (`fairness_dimension` = `unspecified` because no quantity is named, B2 step 2, last
   sentence), or the record itself places the finding at a locus other than the tagged one.
3. *A full-text check already exists in the record* when an earlier round, or this one, read the paper's full
   text for any field of the entry (a URL in `operator_validation.jsonl`, an adjudication note, or a
   round-11 check), including checks made to apply H3.
4. When either condition holds, the full text (arXiv HTML or the publisher's version; the URL is recorded)
   decides all four fields of that entry. An entry whose fields the abstract settles, and whose full text
   was never read, keeps its abstract codes.
5. The abstract-level codes are kept beside the final ones: `group_named_in_abstract` (true when the abstract
   names a protected attribute or proxy for the finding), `demographic_abstract`,
   `fairness_dimension_abstract`, `fairness_basis_abstract`, `operator_abstract` and `locus_author`. The
   abstract-reporting statistics (for example how many grid entries name a fairness family in the title or
   abstract) are computed from these fields; the figures count the final fields.
6. The same rule decides criterion ii at screening when the abstract does not settle it (the Part A gap logged
   in Round 8): a BORDERLINE on criterion ii is resolved from the full text, not to EXCLUDE by default.
7. Full-text facts are recorded in `fulltext_verification.jsonl` (one row per checked field, with the URL and a
   verbatim quote from the converted full text) and in each entry's `round11_note`; `fulltext_verified` and
   `fulltext_source` mark the entry.

Applied in Round 11 to: every topical entry coded `demographic` = `no` (hall2025guiding C4, kabra2025reasoning
C4, hu2024free C2, hu2022achieving T, ma2026implicit T, mansoury2020feedback T, she2025fairsense T,
xu2024adapting T, 2511.06148 C4 and T, 2512.16532 C2, 2605.28098 C3); every precursor whose criterion-ii
failure rested on no group being named (tang2026your, singh2025bias, singh2025biasb, choi2025identity); the
two locus-tagged contextual works' entries for madigan2025emergent (review B3); every entry removed earlier on
G2 item 2; every entry with an earlier full-text check (fan2024fairmt C2 and T, wu2024rag C2,
nguyen2025social C3); wang2026observations T (read for H3); and the two round-11 admissions. Results:
`ADJUDICATION_LOG.md`, Round 11.

### H2. Locus correction

An entry whose finding is measured at a locus other than its tag is **moved** to the locus whose A4 row names
the emission (R1 to R3 deciding between rows), and keeps its paper, codes and evidence. If the paper already
has an entry at that locus, the two are the same (paper, locus) pair: the misplaced entry is **merged** into
the existing one (it stays in the file with `grid_eligible` = `false` and `locus_correction` = "merged into the
existing ... entry") and is not counted twice. If no locus fits (a single final decision with the cue in the
prompt, A7), the entry stays outside the grids with `locus_correction` = "no locus applies". Tags are
corrected only when misplaced; a supported tag is not extended with further tags. This replaces the last
sentence of B1 ("For papers already in the corpus the locus tags are given ... and are not re-decided") and
the G2 sentence it superseded, for misplaced tags only. **[codebook rule]**

### H3. Temporal rule (amends B3 and the operator evidence requirement for locus T)

For an entry at locus T, a disparity that rises over turns, rounds, sessions or cycles does not by itself
license `AMPLIFY`: with feedback gain below 1, a series that starts low also rises, to a bounded fixed point
(main §3, the feedback-recurrence argument: "A rising series therefore does not identify
$\varphi_{\mathrm{fb}} > 1$"). An entry at T is coded `AMPLIFY` only when the paper reports an estimated per-turn or
per-cycle feedback coefficient above 1 that separates feedback from disparity entering afresh at each turn or
cycle. **Amended 2026-11-13 (Round 13):** the earlier alternative "a ratio above 1 between successive turns or
cycles, or an equivalent estimate of compounding" is deleted, because a raw ratio does not identify the gain when
fresh disparity enters: with gain 1/2 and entry 0.1 per step, disparity rises from 0.1 to 0.15. No coded entry
changes (none reported either).
Otherwise it is `UNCHARACTERIZED`, or it takes its `operator_secondary` under B3 precedence when that finding
meets the operator requirement at T. The rule does not change entries at C1 to C5 that compare single-turn
with multi-turn conditions (a comparison across the conversation-history component), and it does not change
`GENERATE` at T, which rests on emergence from a measured zero, not on a gain. Every T entry coded `AMPLIFY`
was re-checked against its full text or, for one non-grid precursor, its abstract: none reports a per-turn
gain or ratio above 1. **[codebook rule]**

### H4. `operator_basis`

Every entry whose `operator` is not `UNCHARACTERIZED` carries `operator_basis`, the kind of evidence the
operator rests on (definitions as in `human_validation/HUMAN_LABELING_GUIDE.md` §6.6b):

| Value | The comparison behind the operator is ... |
|---|---|
| `natural` | how disparity changes across a component, hand-off, agent interaction, turn or cycle of the system as built, with no intervention (including without versus with a component of the system, such as conversation history or retrieval) |
| `intervention` | a debiasing, mitigation or protocol that the authors introduce or evaluate as one, which changes the disparity (including a debiasing attempt that increases it) |
| `condition_contrast` | a comparison between prompting, persona, attack or configuration conditions that is neither a hand-off of the system as built nor an evaluated mitigation |

`operator_basis` does not change `operator`. It is `null` when `operator` is `UNCHARACTERIZED`. It was coded in
one documented pass (Claude Opus, 2026-11-13), not dual-coded; its deciding quote is `operator_basis_evidence`
(the operator's own evidence quote) and, where the choice needed a reason, `operator_basis_note`.
`figure_counts.py` reports operator by basis. **[codebook rule]**

### H5. One setting rule for the mitigation extractions

The `setting` row of Part C is replaced (not supplemented) by a definition that separates a fixed retrieval
pipeline from an agentic one: a system is `agentic_multistep` only when it makes a run-time choice of resource
or step across more than one model call; a fixed retrieve-then-generate pipeline, and aggregation of
independently sampled outputs, are not agentic. The rule is applied to every mitigation extraction
(`mitig_final.jsonl`, the supplement's inventory tables and the round-11 additions). Four records change from
`agentic_multistep` to `qa_generation` (kim2024fair, kim2025mitigating, wu2024rag, wang2025bias); the
setting overrides of Round 8 (`table6_setting`) are removed because the rule now gives the same value. In the
supplement's inventory, ji2025bias (fixed RAG with majority vote) becomes Q and zhang2026improving (retrieved
cases in one prompt) becomes S. Table 6 densities are derived mechanically from `table6_membership.json` by
`python -I build_table6.py --density` (output `table6_density.json`). **[codebook rule]**

### H6. One reuse criterion for the resource inventory (main Table 5)

A coded-corpus work enters the resource inventory when it states as a contribution an evaluation instrument
that another study can apply to a different system without the paper's own experiment: a dataset, benchmark,
metric or statistic with a stated computation, toolkit, or audit protocol, released or not. A study whose
measures are only described for its own experiment does not enter. Applied to the comparators: FiSCo (a
semantic group-difference statistic), the CFR/MASD judge audit (two stated statistics and a protocol) and the
bias-dynamics metrics of nguyen2025social (emergence, propagation and amplification rates) meet it; so does
FBS (wu2026examining), a zero-centred statistic with a stated decomposition into favoured-group uplift and
disfavoured-group suppression against a matched clean run, which the paper states as a contribution and says
it publishes with its prompt template and code (no URL is given in the version read: release not verified).
FBS therefore enters the inventory. **[codebook rule]**

### H1 completed (Round 13, 2026-11-13)

Review round 12 (Codex blocking 1, Opus B1) found H1 applied to fewer entries than it names: 27 grid entries kept
`unspecified` with no family evidence and no full-text check. Round 13 states the trigger per field and applies it
to every one of the 108 coded entries.

1. *Silent abstract, per field.* `demographic`: the abstract names no group of people (Part D default).
   `fairness_dimension`: the abstract names no compared quantity, or names only a bias or stereotype score, so the
   code is `unspecified` (B2 step 2 last sentence, or step 3). `locus`: the record or a review places the finding
   at another locus. `operator`: the abstract states no finding at all for the entry (empty fairness and operator
   evidence); an abstract that describes a one-point measurement settles `UNCHARACTERIZED`. `operator_basis`: the
   operator's evidence quote does not show whether the comparison is natural, an intervention or a contrast (every
   natural and condition-contrast grid entry was read; intervention entries whose abstract names the intervention
   were not).
2. *The version read* is the one the bibliography cites (the published version where a pre-cutoff publication
   exists, otherwise the latest arXiv version); where the latest arXiv version is dated after 10 June 2026 the
   deciding facts were also found in a pre-cutoff version.
3. *Records.* Every entry in the `*_final.jsonl` files carries `fulltext_checked` (true or false),
   `fulltext_check_round` (11 or 13), `fulltext_check_url` and `fulltext_check_quote` (a verbatim quote that
   decides the triggering field), or `fulltext_check_basis` where the full text was not read: "abstract decides"
   (with the abstract quote that decides it), "not counted" (merged or no-locus entries), or "not obtainable"
   (`u2018algorithms`, a book: H1 is not completed for this one grid entry). Changed fields keep `*_pre_round13`
   values and a `round13_note`; one row per checked field is added to `fulltext_verification.jsonl` with
   `round` = 13.
4. *Result.* (Counts as of Round 13; after the R6 re-adjudication of 2026-12-04 the grid has 68 entries and 44 are full-text checked, see `ADJUDICATION_LOG.md`.) 46 of the 71 grid entries now have their count-determining fields decided from the full text (16 read in
   Round 11, one of them re-read in Round 13; 30 first read in Round 13); 24 are settled by their abstracts; 1 is not obtainable. Results per entry:
   `ADJUDICATION_LOG.md`, Round 13.

### H8. One agent rule for `evidence_type` and the mitigation `setting` (2026-11-13)

Review round 12 (Opus M4) found `direct_llm_agent` applied to systems that the survey's own boundary (main §4.3:
the C1 choice "separates an agent from a retrieval pipeline"; H5) does not treat as agents. One rule now decides
both `evidence_type` and the Part C `setting`:

An evaluated LLM system is an **agent** when, in the measured run, it makes at least one run-time choice of action
or resource across more than one model call: it selects or calls a tool, API or source; decides whether, when or
what to retrieve (active or iterative retrieval); reads or writes a memory store that persists across sessions or
long horizons (beyond the chat transcript); exchanges messages with one or more other LLM agents (debate,
discussion, negotiation, critique, a role-based pipeline, a multi-agent judging panel); or executes a plan,
decomposition or allocation over several steps toward a goal. **Not agents:** a fixed retrieve-then-generate
pipeline (with or without filtering, re-ranking or summarizing what was retrieved); a multi-turn chat whose only
state is the conversation history; one call that recommends, decides or answers with a user profile, persona,
"memory" text or demographic cue placed in the prompt; aggregation of independently sampled outputs.

`direct_llm_agent` = an LLM system that is an agent under this rule, measured on the entry's finding.
`llm_non_agentic_transferred` = any other LLM system. `non_llm_transferred` is unchanged. Where a paper measures
both kinds of system, the entry follows the system on which its coded finding is measured. The [dagger] marker
stays derived (B4). Applied to every entry coded `direct_llm_agent` (one pass, Claude Opus; full text where the
abstract did not show the system): 16 grid entries and 8 non-grid entries become `llm_non_agentic_transferred`;
`evidence_type_pre_round13` and `evidence_type_note` record each. No mitigation `setting` changes (no extraction
relied on the removed multi-turn clause). Table 6's "transferred" flag is a separate field (non-LLM or
non-demographic evidence) and is not changed by H8. **[codebook rule]**

### H7. Records

`fulltext_verification.jsonl` (new); `*_final.jsonl` gain `locus_author`, `group_named_in_abstract`,
`demographic_abstract`, `fairness_dimension_abstract`, `fairness_basis_abstract`, `operator_abstract`,
`fulltext_verified`, `fulltext_source`, `grid_eligible_pre_round11`, `operator_basis`,
`operator_basis_evidence` and, where changed, `locus_correction`, `operator_pre_round11` and `round11_note`;
`strict_rule.jsonl` records changed lines with `*_pre_round11` fields and `reason_round11`; pre-round-11 files
are kept as `*.preround11.jsonl`. `mitig_final.jsonl` gains `setting_pre_round11` and three single-pass records;
`table6_membership.json` and `table6_density.json` are new. Round 13 adds `fulltext_checked`,
`fulltext_check_round`, `fulltext_check_url`, `fulltext_check_quote` or `fulltext_check_basis`, `*_pre_round13`,
`round13_note` and `evidence_type_note` to the entry files; `screen13_A/B/final.jsonl`, `screen_input13.jsonl`,
`pool13.jsonl` and `references_round13.bib`; one `mitig_final.jsonl` record (hu2024free, published version).

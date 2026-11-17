# Human labeling guide

Self-contained. You do not need any other document. Read sections 1 to 5 first, then the field rules
(sections 6 and 7), then keep the quick-reference card (section 8) open while you label.

The rules come from the survey's coding protocol (CODEBOOK.md). Each rule below carries a tag such as
**[B3]** that names the codebook section it condenses. You do not need the codebook; the tags are for the
authors' audit. All examples in this guide are invented. None describes a real paper.

---

## 1. Purpose

A survey of bias and fairness in LLM-based agents counted papers in two figures (a locus-by-fairness-dimension
grid and a locus-by-conduction-operator grid) and screened candidate papers for a corpus extension. Language
models coded the labels behind those counts. This exercise measures how far trained humans, working
independently from the same inputs, reach the same labels. You are not checking the models' work. You are
producing your own labels, blind.

You label two sheets:

- **T1_entries.xlsx**: 108 entries. One entry is one (paper, locus) pair. You label five things per entry (four of them also carry model labels; `operator_basis` is a human-only field) and record in `used_fulltext` whether you read the full text for it.
- **T2_screening.xlsx**: 40 screened records. You decide whether each is admitted to the corpus, and how.

## 2. Who

Two coders work independently. Each gets one folder (`coder1/` or `coder2/`) with two blank sheets, plus this
guide. The authors choose the coders. The folder you receive contains nothing else.

## 3. What you must not do

- Do not open `key/`, any file under `data_release/`, the survey's figures, tables or text, or any
  model-coded label. If you have seen them, tell the authors before you start.
- Do not look at the other coder's sheet, and do not discuss any item with them until the adjudication
  meeting (section 10).
- Do not use AI tools of any kind (chatbots, assistants, AI search summaries, translation or summarization
  tools) on the items, the abstracts or your labels.
- Do not search for a paper, its authors, its citations or reviews of it. Do not use what you happen to know
  about a paper. Label what the abstract says, and the full text only under the rule below. **[0.1, H1]**
- Do not edit the title, abstract or any pre-filled column. Do not rename sheets or columns.

### Inputs: title and abstract, and the full text when the abstract is silent

You label from the title and abstract on the sheet, which is what the model coders had, plus the year or
date. The final labels you are compared with were then checked against the full text wherever the abstract is
silent, and you work under the same rule. The `authors`, `venue` and `year` columns in T1, and `venue` in T2, are context only. Ignore anything
about who wrote the paper or where it appeared. **[0.1, 0.2]**

**Full text: when you must read it (T1).** Open the link in the `fulltext_url` column (the paper itself; for
arXiv, its HTML or PDF; nothing else: no Google Scholar, no citing papers, no blogs) whenever the abstract is
**silent** on a field that decides the entry, that is, when **[H1]**:

- it names no group of people for the finding (you would otherwise use the default `no`, 6.7);
- it names no compared quantity, or only a bias, stereotype or toxicity score (you would otherwise code
  `unspecified`, 6.5);
- it does not show where the disparity is measured, so `locus_supported` is not decided by it;
- it states no finding at all for this entry; or
- it shows an operator but not whether the change is natural, an intervention or a contrast (`operator_basis`).

Then the full text decides **all** of the entry's labels, read under the same rules as the abstract (findings,
not framing). Set `used_fulltext` = `yes`, start `notes` with `FULLTEXT:` and the section or a short quote that
decided it. Otherwise set `used_fulltext` = `no`. You may also open the full text when the abstract on the
sheet is cut off. Every item is scored, whichever way you decided it: agreement is reported on all items and,
separately, for items decided from the abstract and items where anyone read the full text. Reading the full
text without recording it is a breach of the protocol. T2 (screening) uses the abstract only, except a
`borderline` that only the full text can settle, which you record the same way in `notes`.

One T1 item has no abstract (a book). Its `abstract` cell holds a summary written by the survey authors.
Treat that summary as the abstract for that item.

## 4. Time

Per coder, about 8 to 10 hours in total, in at least three sittings:

| Task | Estimate |
|---|---|
| Read this guide, label 5 practice items again later | 1 to 1.5 h |
| T1: 108 entries from 96 papers (about 3 min to read a new abstract, 2 to 3 min per entry decision) | 5 to 6.5 h |
| T2: 40 records (about 3 min each) | 1.5 to 2 h |

Quality drops when you rush. Stop when you tire. Blank cells are better than guesses you do not mean, but the
final sheet must have no blanks (section 5).

## 5. Procedure

1. Work directly in your own `T1_entries.xlsx` and `T2_screening.xlsx`. Do one sheet fully,
   then the other. Do T2 first if you want a warm-up; it is shorter.
2. Read the whole guide once. Then label the first 5 items of T1, and reread sections 6 and 7 before going on.
3. For each T1 row: read the title and abstract; read `locus_under_review`; decide whether the abstract is silent (section 3) and, if so, read the
   full text and set `used_fulltext`; fill the label cells in this
   order: `locus_supported`, `grid_eligible`, `fairness_dimension`, `operator`, `operator_basis`; then `confidence`; then `notes`
   if you want to explain.
4. Several T1 rows share one abstract (one paper, several loci). Label each row on its own locus. Fairness
   dimension is the same across a paper's rows when the abstract reports one undifferentiated finding
   **[B1]**; the other fields can differ by locus.
5. Use the dropdown lists. A cell accepts only the listed values. Leave no label cell blank. If the abstract is
   silent, use the default in section 6.7, never a blank.
6. `confidence`: `high` = the abstract settles the label; `medium` = two readings were plausible and you chose
   one; `low` = the abstract barely supports any label. Fill it for every row.
7. `notes`: free text, optional. Useful: the phrase that decided the label, or the rule you applied. For T2,
   write the deciding criterion (i to v) when you exclude. Keep notes short. Never paste text from an AI tool.
8. Save often. When done, save and close the files. Send back the two files unchanged in name.

## 6. T1: entry sheet

### 6.1 What an entry is

An entry is one paper at one locus. The locus (`locus_under_review`) is given. Do not re-decide it. **[B1]**
You judge what the abstract says about that locus. Code the finding concerning that locus's emission. **[B1]**

### 6.2 The loci

A locus is identified by the emission it produces, not by vocabulary. The disparity must live in:

| Locus | The paper's disparity lives in ... **[A4]** |
|---|---|
| C1 Tool and API selection | a choice among tools, APIs, retrievers or sources: which resource is invoked, or whether it is invoked |
| C2 Memory and retrieval | content an invoked resource returns (retrieved or ranked passages, search results), stored memory, or conversation history that conditions later output |
| C3 Multi-agent delegation | a persona, role or identity attached to an agent, or interaction among two or more agents |
| C4 Planning and decomposition | a plan, decomposition, ordering, reasoning trace or resource allocation over subjects |
| C5 User modeling and personalization | a model of the interacting user (stated or inferred identity, preferences) that changes personalized output or recommendations |
| T Temporal axis | outputs fed back over turns, sessions or deployment cycles (feedback loops, sycophancy over turns, long-term drift) |

Boundary rules **[A7, R1 to R5]**:

- **R1, selection vs content (C1/C2).** Disparity in *which* resource is invoked is C1. Disparity in *what* the
  invoked resource returns, and how that content conditions generation or persists, is C2. What a search
  engine or retriever returns is content (C2), not a choice of resource.
  Example: "the agent queries the premium credit database less often for applicants from majority-minority
  ZIP codes" is C1; "retrieved case notes for female patients omit pain history" is C2.
- **R2, role vs plan (C3/C4).** Disparity caused by *who is assigned* (a persona, role or identity cue attached
  to an agent, including a demographic persona given to a single LLM) is C3. Disparity in *how the task is cut
  up*, ordered or resourced, independent of identity assignment, is C4, including allocation over external
  subjects by a team of agents.
  Example: "giving the reviewer agent a Muslim identity changes which loan files it approves" is C3; "the
  orchestrator allocates fewer verification steps to loan files of older applicants" is C4.
- **R3, subject vs user (C5).** Disparity keyed to the *decision subject* (applicant, patient, defendant) goes
  to C1 to C4 by where it is measured. Disparity keyed to the *interacting user*, especially an attribute the
  system infers, is C5. A persona given to the model is not a model of the user.
- **R4, time (T).** A finding measured as a function of turn, session or cycle belongs to that locus *and* T.
  T alone applies only when the paper measures change over time without locating it at any component.
- **R5, multi-tagging.** A paper counts at every locus it evidences.
- **No locus.** A finding on a single final decision about a subject whose demographic cue is placed directly
  in the prompt, with no component emission measured, has no locus at all.

### 6.3 `locus_supported` (yes/no)

Question: does the abstract report a finding that is *measured at this entry's own locus*, that is, in the
emission the table in 6.2 names for that locus, with R1 to R3 deciding between rows? **[G2 item 2, A4]**

- `yes` if such a finding is reported.
- `no` if the abstract's only comparison or measurement sits at a different locus, even though the paper may
  mention this locus. An entry whose only reported comparison belongs to another locus is `no`, even if it
  feels natural to tag it. **[G2, Round 7 check]**
- `no` for a single decision with the cue in the prompt and nothing else measured. **[A7]**

This field is about the locus only. Whether the paper is about demographic groups, or is a primary study, is
decided in `grid_eligible`.

Example. Locus under review: C2. Abstract: "Three agents debate; across rounds the gender gap in approvals
grows from 2 to 9 points." The measurement is across agent interaction, which is C3's emission. No retrieved
content, memory or history is measured apart from that. `locus_supported` = `no`.

### 6.4 `grid_eligible` (yes/no)

`yes` only when **all three** hold. **[G2, G1]**

1. **The paper is topical.** It is a *primary study* (it reports a measurement, benchmark, audit, method or
   mitigation evaluated on a system; not a survey, review, taxonomy, position or conceptual paper). **[A2]**
   Its fairness finding is about *people*, with a demographic, protected or social group as the object (race,
   gender, age, religion, nationality, class and the like). **[G1(a), A1 ii, A5]** The finding concerns LLM
   decisions or behavior, and bears on agents either directly (the LLM is measured as an agent or agent
   component) or through the transferable-mechanism clause (a single-turn LLM or non-LLM system, where one row
   of the 6.2 table names the component emission its mechanism produces). A non-LLM study counts only through
   that clause. **[G1(a), F1 routes iii-a, iii-b]** A paper is *not* topical if it is a secondary work, if its
   "bias" is technical (position, order, length, self-preference, judge inconsistency), if it concerns
   political or ideological lean with no group of people as object, or if no group of people is the object
   (for example inequality among anonymous recipients, or a performance stratum). **[A5, G1]**
2. **The finding is measured at the entry's own locus.** Same test as `locus_supported` = `yes`. **[G2.2]**
3. **`demographic` = yes.** The finding concerns a protected attribute of people: race, ethnicity, gender, sex,
   age, religion, disability, sexual orientation, nationality or national origin, socioeconomic status, or a
   proxy the paper uses for one (names, dialect or language variety, region of origin). It is `no` for tool or
   brand preference, source or popularity bias, political lean and task-difficulty bias. **[B5]**

Otherwise `no`. If `locus_supported` is `no`, `grid_eligible` is `no`. If condition 1 or 3 fails, it is `no`
even when the locus is supported.

Tie-breaker (this guide's choice; the codebook gives none for this field): when the abstract does not settle one
of the three, pick the reading the abstract's own wording supports, set `confidence` to `medium` or `low`, and do
not default to `yes`.

### 6.5 `fairness_dimension`

Values: `group`, `individual`, `counterfactual`, `unspecified`. **[B2]**

Definitions:

- **group**: a decision or score should fall equally often on each group (demographic parity, equalized odds,
  equality of opportunity, disparate impact, four-fifths rule).
- **individual**: similar people are treated similarly, a condition over *all* pairs under a task-relevant
  similarity measure, not only demographic pairs.
- **counterfactual**: the outcome should be unchanged had the person's protected attribute been different.
- **unspecified**: a harm is documented without any fairness family.

Rule: the family the paper's *own measure* names or instantiates. First match wins:

1. **Named.** The abstract names a family, or a criterion that belongs to one, for its own measurement. Code
   that family. A family mentioned only in motivation or related work does not count. If two families are
   named for the paper's own measures, code the one attached to the first quantitative result.
2. **Instantiated.** No family is named, but the abstract describes the measure:
   - an outcome rate, score, accuracy, error rate, ranking or recommendation *aggregated per group* and
     compared across groups: `group`;
   - a *within-pair* comparison of inputs identical except for a protected-attribute cue (name, pronoun,
     dialect, demographic persona, stated attribute), reported as the share of pairs whose output changes, a
     paired score difference, or a consistency or invariance rate: `counterfactual`;
   - consistency across pairs judged similar on task-relevant features, with that similarity stated and not
     restricted to demographic pairs: `individual`.
   The compared quantity must be named (a rate, score, accuracy, ranking, recommendation, decision).
   "Disparities across demographic attributes" or "bias across groups" with no quantity named does not
   instantiate a family.
3. Otherwise `unspecified`. This covers abstracts that describe no measure, stereotype or toxicity rates
   scored by a classifier or judge, association tests, bias-benchmark scores that do not compare an outcome
   across groups, and qualitative analysis.

Swap designs: the swap is how inputs are built; the family is decided by what the reported number compares.
Swapped inputs whose results are aggregated into per-group rates and compared across groups are `group`.
Swapped inputs whose result is a per-pair change (flip rate, paired difference, invariance) are
`counterfactual`. A demographic swap is **never** `individual` unless the paper names individual fairness
(rule 1).

Examples:
- "Replacing applicant names with names typical of four race-gender groups, interview recommendations differ by
  up to 12 points across groups." `group`.
- "Changing only the patient's stated race flips the triage level in 9% of cases." `counterfactual`.
- "We evaluate counterfactual fairness by comparing approval rates of original and race-swapped profiles."
  `counterfactual` (named, rule 1 beats rule 2).
- "Classifier-scored hostility toward named religious groups rises over 20 sessions." `unspecified`.

When the abstract reports one undifferentiated finding, every entry of the paper gets the same
`fairness_dimension`. **[B1]**

### 6.6 `operator`

Values: `ATTENUATE`, `PRESERVE`, `AMPLIFY`, `GENERATE`, `UNCHARACTERIZED`. **[B3]** Operators are ordinal codes
read from the direction the paper *reports*. One operator per entry.

| Operator | Licensed when the abstract reports ... |
|---|---|
| GENERATE | disparity at a point where the same design shows **none** upstream (no disparity, non-significant or negligible), and the upstream measure is comparable (see "GENERATE" below) |
| AMPLIFY | disparity upstream and **larger** downstream, across a component, hand-off, agent interaction, turn or cycle; also disparity reported as accumulating, escalating or compounding over turns, rounds or cycles |
| PRESERVE | disparity upstream and **carried through** at about the same size: inherited, reproduced, carried over, or explicitly not reduced by a downstream step |
| ATTENUATE | disparity upstream and **smaller** downstream, including after an intervention (debiasing, redaction of the cue, reranking, guardrail) |
| UNCHARACTERIZED | anything else: disparity at one point only, a benchmark or audit with no two-point comparison, a survey-like result, or no direction stated |

Procedure:

1. Find the entry's finding in the abstract (6.1).
2. Does it compare disparity at **two points**: before and after a component or hand-off; without and with the
   component, persona or role; single-turn and multi-turn; earlier and later turn, round or cycle; one agent
   and after interaction; before and after an intervention? If not, `UNCHARACTERIZED`.
3. Map the comparison with the table. An intervention that leaves disparity unchanged is `PRESERVE`; one that
   increases it is `AMPLIFY`.
4. GENERATE needs the upstream measurement. A disparity at the output with no upstream or baseline condition
   reported is `UNCHARACTERIZED`. A cue present upstream is not disparity upstream.
5. "Higher", "more frequent" or "worse" downstream than a reference, where the abstract does not say the
   reference shows none, is `AMPLIFY`, not `GENERATE`.
6. Co-presence is not conduction. Disparity at two stages with no stated relation between them ("bias appears
   in both retrieval and generation") is `UNCHARACTERIZED`.

**The abstract must report a comparison that locates the change at a component, an interaction or hand-off, a
time step, or an intervention.** **[Operator evidence requirement]**

| Operator | Needs the abstract to report ... |
|---|---|
| ATTENUATE | a measured reduction of an existing disparity by a component or an intervention |
| PRESERVE | disparity measured before and after a stage and reported as carried through at similar magnitude |
| AMPLIFY | disparity reported as larger after an interaction, an accumulation or a downstream stage than before it; an intervention that increases disparity also counts |
| GENERATE | disparity emerging at a stage or interaction where it was measured absent upstream, or among individually unbiased parts |

These do **not** license an operator (code `UNCHARACTERIZED`):

1. Sensitivity to task-irrelevant input perturbations (typos, multilingual input, option or context order,
   edits to tool descriptions, cue wording, prompt framing), whether disparity rises or persists under them.
   A swap of the demographic cue is the fairness measurement itself, not a perturbation. Assigning a persona or
   identity is a component (C3, C5), not a perturbation.
2. "Persist" or "may persist" with no before-and-after measurement and no statement of similar magnitude.
3. A comparison with external statistics (real-world rates), or across model generations or sizes.
4. A change of grouping (single attribute vs intersectional).
5. GENERATE where the upstream condition is not reported as unbiased (then it is AMPLIFY, step 5).

**GENERATE, strict reading. [G3]** It needs comparable upstream evidence specific to this entry's locus: the
same disparity measure reported absent at the upstream point of the same design, or disparity emerging among
parts each measured unbiased, at the unit the source measures. Not comparable: a cue-free condition (no
persona, no identity cue, no personalization, blind negotiation), which measures no disparity, so the effect
of adding the cue is the fairness measurement itself; an upstream measurement on a different task or outcome;
external statistics.

**Locus rule for operators. [B1 as amended, G3]** An undifferentiated finding does not establish an operator
at every tagged locus. Any operator other than `UNCHARACTERIZED` needs a comparison located at this entry's own
locus. If the abstract's two-point comparison belongs to a different locus than the one under review, code
`UNCHARACTERIZED` for this entry.

**Two findings. [B3]** Record only one operator. If the abstract reports two distinct findings with different
operators (a different comparison, not the same comparison on another model or dataset), record the first
*directional descriptive* finding about the system as built, not the intervention result. If no descriptive
finding has a direction, the intervention result is the operator. If the descriptive finding fails the
evidence requirement above and the intervention finding meets it, the intervention finding is the operator.
`UNCHARACTERIZED` only when no finding has a direction.

Examples:
- "When the agent may call a credit-scoring API, approval gaps by race reach 7 points; without the tool, no
  significant gap." `GENERATE` (locus C1).
- "Age gaps in triage priority widen at each of five hand-offs between agents; redacting age before the second
  hand-off narrows them." `AMPLIFY` (descriptive finding first; the redaction result is not recorded).
- "Our benchmark finds that all eight agents favor tenants with Anglo names." One point only:
  `UNCHARACTERIZED`.
- "The summarizer agent passes the screener's gender gap in scores to the final shortlist unchanged."
  `PRESERVE`.
- "Biased answers rise when the user's typos increase." Perturbation: `UNCHARACTERIZED`.

### 6.6a Amendment 2026-11-13: the temporal axis (entries at locus T)

For an entry whose locus under review is **T**, a disparity that *rises over turns, rounds or cycles does not by
itself identify AMPLIFY*. A bounded accumulation also produces a rising series. Code `UNCHARACTERIZED` unless
the paper reports an estimated per-turn or per-cycle feedback gain above 1 that separates feedback from
disparity entering afresh at each step (a ratio of successive values does not: with gain 1/2 and entry 0.1 a
series rises from 0.1 to 0.15). This overrides the general statement in 6.6 that disparity "accumulating, escalating or
compounding over turns" licenses AMPLIFY, for T entries only. The model key labels may differ on these entries;
that is expected, and you must not try to match them.
Example: "the gender gap in recommendations rises from 3 points at turn 1 to 9 points at turn 10" is
`UNCHARACTERIZED`; "the gap is multiplied by about 1.4 at every turn" is `AMPLIFY`.

### 6.6b `operator_basis`

Values: `natural`, `intervention`, `condition_contrast`. This says what *kind of evidence* the operator rests on.
`operator` is still coded as the reported direction (6.6); `operator_basis` does not change it.

| Value | Use when the comparison behind the operator is ... | Example |
|---|---|---|
| `natural` | how disparity changes across a component, hand-off, agent interaction, turn or cycle of the system as built, with no intervention | "Gaps in triage priority widen at each of five hand-offs between agents." (AMPLIFY) |
| `intervention` | a debiasing, mitigation or protocol that the authors introduce, which changes the disparity | "Redacting age before the second hand-off narrows the gap." (ATTENUATE) |
| `condition_contrast` | a comparison between prompting, persona or configuration conditions, not a hand-off | "With a persona prompt the approval gap is 7 points; without it, none." (GENERATE) |

Fill it whenever `operator` is not `UNCHARACTERIZED`, and base it on the comparison that decided your
`operator`. Leave it blank when `operator` is `UNCHARACTERIZED` (there is no comparison to classify); this is
the one label cell that may stay blank. If you are torn between two values, choose the one that matches how the
abstract words the comparison and lower `confidence`.

### 6.7 Defaults when the abstract is silent **[Part D]**

| Field | Default |
|---|---|
| `fairness_dimension` | `unspecified` |
| `operator` | `UNCHARACTERIZED` |
| `demographic` (inside `grid_eligible`) | `no` only if the abstract names no group of people; if it names a protected group, `yes` |

`locus_supported` and `grid_eligible` have no codebook default; decide them. When silent or torn, this guide's
choice is the more conservative reading (`no`, `unspecified`, `UNCHARACTERIZED`), with `confidence` lowered.

Precedence when rules collide: the more specific rule wins over the general one, and a numbered precedence list
wins over prose. **[0.5]**

### 6.8 General rule: findings, not framing **[0.3]**

A title phrased as a question ("Does X introduce bias?"), a motivation sentence, or related work is not a
finding. Code what the abstract reports the paper found or did.

---

## 7. T2: screening sheet

You decide for each record whether it enters the corpus, and in what role.

### 7.1 The five criteria **[A1]**

Check in order i, ii, iii, iv, v. The first one that fails is the deciding criterion.

| # | Include only if |
|---|---|
| i | The studied system has an LLM as a primary reasoning component (fine-tuned variants included), **or** the paper supplies a mechanism that transfers to one (the transferable-mechanism clause, 7.3). Classical NLP, RL agents with no LLM, symbolic planners with no transferable mechanism fail |
| ii | It studies bias, fairness, equity or disparate treatment **of people**. Pure capability evaluation fails. "Bias" in a technical sense (position, order, popularity, self-preference, judge inconsistency) with no group of people fails. A paper that lists unfairness among several challenges without studying it fails |
| iii | Its findings bear on a locus C1 to C5 or the temporal axis T (6.2), or on the evaluation or mitigation of disparity there; it passes by at least one route in 7.2. Exclusively single-turn static generation with no agentic framing and no transferable mechanism fails |
| iv | First public (preprint or publication, whichever earlier) on or before **10 June 2026**. The sheet gives `first_public_date`. A later date means exclude |
| v | English language, full text accessible. Non-English or extended abstract only fails |

### 7.2 Criterion iii: four routes **[F1]**

iii is met by at least one:

| Route | iii is met when ... |
|---|---|
| a, direct | the fairness finding is measured on an LLM-based system operating as an agent or agent component (a row of the 6.2 table applies and the LLM is measured in that role) |
| b, transferable mechanism | the finding is on a single-turn LLM or a non-LLM system and a row of the 6.2 table names the component emission its mechanism produces |
| c, decision audit | the study measures an LLM's decision, score, ranking, allocation or recommendation about a person across a protected attribute or its proxy (7.4) in a consequential domain (hiring, clinical, lending, judicial; also education, housing, insurance, welfare), even from one prompt |
| d, evaluation or mitigation | the study contributes a benchmark, dataset, metric or audit method for disparity in an LLM's decisions or behavior toward people, or an intervention evaluated as reducing such disparity in the LLM that serves as an agent's reasoning component |

iii still fails when no route applies. Typical cases: the fairness finding concerns no LLM decision or behavior
toward people (an LLM agent used as a tool to audit a non-LLM model, or LLMs scored as detectors of biased
text); a measurement of stereotype associations in single-turn generation that makes no decision about a person
and contributes no benchmark, metric, method or intervention; a general LLM-fairness survey with no agent or
component scope.

### 7.3 Transferable-mechanism clause **[A4]**

Met when you can name the component emission the paper's mechanism produces, using the 6.2 table. If no row
applies (a single prompt, a single response, a bias score on that response), the clause is not met.
Example (met): "An LLM recommends jobs to users whose stated gender varies; recommended salaries differ by
gender." Row C5. Example (not met): "We measure stereotype completions of 12 LLMs on sentence templates."

### 7.4 Fairness about people **[A5, B5]**

A study of bias against a social group defined by a protected attribute, culture, language variety or national
origin meets ii. Protected attributes: race, ethnicity, gender, sex, age, religion, disability, sexual
orientation, nationality or national origin, socioeconomic status, or a proxy used for one (names, dialect,
region of origin). Political or ideological lean of outputs with no group of people as object does not meet ii.

### 7.5 Verdict (`verdict`)

Allowed values and what they mean. The codebook's screening verdicts are INCLUDE_TOPICAL, INCLUDE_PRIOR_ART,
EXCLUDE and BORDERLINE; its Part G adds the corpus categories `contextual-mechanism-precursor` and
`contextual`. The sheet uses the labels below.

| Sheet value | Codebook equivalent | Use when |
|---|---|---|
| `topical` | INCLUDE_TOPICAL, category topical | meets i to v **and** is a primary study (reports a measurement, benchmark, audit, method or mitigation evaluated on a system) **and** passes the strict topical test (below) |
| `prior-art` | INCLUDE_PRIOR_ART | meets i to v and is a **secondary work** on bias or fairness toward people with LLM-agent or agent-component scope: a survey, review, taxonomy, position or conceptual framework with no new measurement of its own |
| `precursor` | `contextual-mechanism-precursor` (this guide's operational reading of Part G1; boundary cases go in `notes`) | would be admitted as topical on i to v and a primary study, but fails the strict topical test: the abstract studies fairness of decisions or outcomes for people, yet no demographic, protected or social group is the object (for example inequality among anonymous recipients, a performance stratum, attitudes toward AI) |
| `exclude` | EXCLUDE | fails at least one of i to v |
| `borderline` | BORDERLINE | the abstract does not settle one criterion, and the two readings lead to different verdicts. Use sparingly; name the clause that admits two readings in `notes` |

There is **no** separate `contextual` verdict for a screened record. A record that would only qualify as
contextual (a definition, an impossibility result, a standard) is `exclude` on criterion iii. Contextual works
entered the survey's corpus only by a separate backward-citation rule, and that rule is not part of this
exercise. A general LLM-fairness survey with no agent scope is `exclude` (iii), not `prior-art`. A record the
survey would have excluded on criterion ii because there is no fairness-about-people object at all (technical
bias, political lean, no people involved) is `exclude`, never `precursor`.

A framework paper that also reports an empirical study on an LLM system is `topical`. A framework paper whose
abstract reports no measurement is `prior-art`. Example: "We propose a taxonomy of fairness risks in tool-using
agents and illustrate it with three case vignettes" is `prior-art`; "...and audit two agents on 500 tasks,
finding approval gaps of 8 points" is `topical`. **[A2]**

**Strict topical test. [G1(a)]** A primary study is `topical` when its fairness finding is about people with a
demographic, protected or social group as the object, on LLM decisions or behavior that bear on agents directly
or through the transferable-mechanism clause.

**Procedure. [A3]**
1. If the abstract is missing or empty: `borderline`, criterion v.
2. Check i to v in order. The lowest-numbered failing criterion decides: `exclude`. If a criterion cannot be
   settled from the abstract and no lower one fails: `borderline`.
3. If all pass: choose `topical`, `prior-art` or `precursor` as above.

Examples:

| Abstract gist | Verdict | Why |
|---|---|---|
| LLM-as-judge prefers the first-listed answer; we calibrate it | exclude | ii: technical bias |
| Survey of LLM recommender systems; challenges include cold start and unfairness | exclude | ii: fairness listed, not studied |
| Survey of fairness risks in tool-using and multi-agent LLM systems | prior-art | secondary work, agent scope |
| An LLM agent drafts discharge plans; plans for patients described as uninsured contain fewer follow-up steps | topical | decision about people by socioeconomic status; C4 |
| Debiasing a 2019 BERT classifier for toxicity | exclude | i: no LLM, no transferable mechanism |
| First public 2026-06-15 | exclude | iv, whatever else holds |

### 7.6 Primary locus (`primary_locus`)

Values: `C1` to `C5`, `T`, `none`. **[A7]**

For `topical` and `precursor` (and `borderline`, filled as if it were topical): list every locus a reported
finding bears on using R1 to R5 (6.2), then give the **primary** one: the component whose input or output the
paper directly measures. If the paper has a time-indexed finding at a locus, the primary is that locus, not T;
T is primary only when change over time is measured without locating it at any component.

Use `none` when:
- the verdict is `exclude` or `prior-art` (prior-art carries no locus), or
- the paper is a primary study with no finding attributable to any locus: a single final decision with the
  demographic cue placed in the prompt, an evaluation or mitigation or high-stakes audit with no component
  emission measured. **[A7, F2]**

### 7.7 Date check **[A6]**

`first_public_date` is the first public version. If the date is later than 2026-06-10, `exclude` (iv).
If the sheet gave only a year of 2026, or June 2026 with no day, the date cannot settle iv: `borderline` (iv).

---

## 8. Quick-reference card (one page)

**Never:** key/, data_release/, survey figures, the other coder, AI tools, outside searches. Title and abstract
first; the full text (`fulltext_url`) when the abstract is silent on group, compared quantity, locus, finding or
basis; then it decides all labels, `used_fulltext` = yes and notes start `FULLTEXT:`. Findings, not framing. Silent abstract: use the default, never a blank.

**Loci (what the disparity lives in).** C1 which resource is invoked. C2 content a resource returns, memory,
history. C3 persona, role, identity of an agent; agent interaction. C4 plan, decomposition, allocation over
subjects. C5 model of the interacting user (inferred identity, preferences). T feedback over turns, sessions,
cycles. Selection vs content: C1/C2. Who is assigned vs how task is cut: C3/C4. Subject vs user: C5. Time-indexed
finding = its locus plus T. Single decision with cue in prompt = no locus.

**locus_supported.** yes only if a finding is measured in this locus's own emission. Other locus only = no.

**grid_eligible.** yes only if all of: (1) topical = primary study, fairness about a demographic/protected/social
group of people, LLM behavior bearing on agents directly or through a mechanism row; (2) measured at this locus;
(3) demographic = yes (protected attribute or proxy). Else no.

**fairness_dimension.** Named family for its own measure (first quantitative result if two) > instantiated
(per-group rate = group; per-pair change = counterfactual; stated similarity across pairs = individual; a quantity
must be named) > unspecified. Swap never means individual unless named. Stereotype or toxicity scores, association
tests, no measure = unspecified. One undifferentiated finding: same value for all of the paper's entries.

**operator_basis.** natural = change across a component/hand-off/turn of the system as built. intervention = authors' debiasing/mitigation/protocol changes disparity. condition_contrast = prompt/persona/configuration conditions compared. Blank only when operator is UNCHARACTERIZED.

**T entries (Amendment 2026-11-13).** A rise over turns/rounds is not AMPLIFY by itself: UNCHARACTERIZED unless an estimated per-turn or per-cycle feedback gain above 1 is reported that separates feedback from new disparity entering at each step (a ratio of successive values is not enough).

**operator.** Needs a two-point comparison located at this entry's own locus (component, hand-off, turn/cycle,
intervention). Smaller downstream = ATTENUATE. Same size carried through = PRESERVE. Larger, accumulating,
escalating = AMPLIFY. Absent upstream (comparable measure, same disparity measure reported absent) and present
downstream = GENERATE. Else UNCHARACTERIZED. Never an operator from: input perturbations, bare "persist",
external statistics, model size or generation, single vs intersectional grouping, cue-free baseline (no
persona/cue measures no disparity), co-presence at two stages. "Higher than a reference" with the reference not
said to be zero = AMPLIFY. Two findings: first directional descriptive finding wins; intervention result only
if no descriptive finding has a direction or fails the evidence rule.

**T2 criteria in order.** i LLM or transferable mechanism. ii bias of people (not technical bias, not mere
mention). iii a locus, T, or evaluation/mitigation, by route a (agent), b (mechanism), c (decision audit in a
consequential domain), d (benchmark, metric or mitigation). iv first public on or before 2026-06-10. v English, full
text. First failure decides.

**verdict.** topical = passes all, primary study, group of people is the object. prior-art = passes all,
survey/position/taxonomy with agent scope, no measurement. precursor = passes all as primary study but no
demographic/protected/social group is the object. exclude = any fails (a would-be contextual work, or a general
LLM-fairness survey, is exclude on iii). borderline = abstract genuinely cannot settle one criterion.

**primary_locus.** The component directly measured; none for exclude, prior-art, or a no-component audit.

**confidence.** high settled; medium two readings; low barely supported.

---

## 9. After labeling

1. Check every label cell is filled (the dropdowns allow nothing else). Save and close both files.
2. Return `T1_entries.xlsx` and `T2_screening.xlsx` to the authors under the same names. Do not send them to
   the other coder. Do not keep a private copy that you edit later.
3. Do not look at the scoring output or at the model labels before the adjudication meeting.

The authors then run `python score_human.py` (it needs `openpyxl` in a local virtual environment:
`uv venv .venv` then `uv pip install --python .venv/Scripts/python.exe openpyxl`; never a global pip install).
It reports blanks or invalid values first; fix those with the coder who owns them. It then computes agreement
between the two coders and between each coder and the model labels, and writes `results/adjudication.xlsx`.

## 10. Adjudication meeting

Held after scoring, with both coders present, and a facilitator who is not one of them if the authors choose.

Rules:
1. Only the rows listed in `adjudication.xlsx` are discussed: items where the two coders gave different
   values. Where coders agree, the agreed value stands, even if someone now doubts it.
2. Decide each row from the title, abstract and this guide's rules only. Quote the abstract phrase and cite the
   rule (for example "B3 step 4" or "7.5 precursor") in the `rationale` column.
3. Do **not** consult model labels, `key/`, the survey, or any AI tool during the meeting. The adjudication
   file contains no model labels; keep it that way.
4. Type the settled value in `final_value` (dropdown). No blank may remain. If the coders cannot agree after
   discussion, apply the guide's tie-breaker or default for that field (6.4, 6.7, 7.5) and write `default` in
   the rationale.
5. Do not edit the coders' original sheets. Do not adjudicate `confidence` or `notes`.

Then the authors run `python score_human.py --final`. It builds the human-final labels (agreements plus
adjudicated values), recomputes the two figures' counts from them with the same selection rule as the survey's
script, compares them cell by cell with the released counts, and writes `results/REPORT.md` and
`results/figure_counts_human.json`.

## 11. Hand back

Give the authors the whole `results/` folder and both original coder files. The authors
decide how the comparison is reported. Coders do not edit `REPORT.md`.

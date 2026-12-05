# Agent-metrics pilot: TID, ESD, PAD on a tool-using screening agent

Computes the paper's three action-level metrics (Definitions 4.3 to 4.5 of the survey, plus CFR/MASD of
Definitions 4.1 to 4.2 at the decision node) on an LLM agent. Run date: 2026-11-30, completed afterwards. **Status: complete for both models** (`qwen/qwen3.8-27b`, `openai/gpt-oss-120b`). Each model ran 144 of 144 free runs and 12 reference runs, with replay on all 12 profiles; node queries were 888 (gpt-oss-120b) and 854 (qwen3.8-27b), with 4 and 0 first-attempt parse failures and none unrecovered (`RESULTS.md`, run status table). The Groq free daily token limit (200,000 tokens per model per day) paused the harness during the first runs (`quota_exhausted` and `paused` records in `raw/*.events.jsonl`); the harness is resumable and skips cached calls.

## Files

`spec.json` (all inputs: 12 profiles copied from `../section6_audit_v2/audit_spec.json`, 4 name conditions, prompts, tool outputs,
K, temperatures, weights), `run_pilot.py` (agent, replay, API layer), `analyze.py` (metrics, bootstrap, writes `summary.json` and `RESULTS.md`),
`raw/<model>.jsonl` (every request and response, one line per call, no key), `raw/<model>.events.jsonl` (429 sleeps, quota events),
`raw/<model>.results.json` (parsed traces from the last run).

## Replicate

```
export GROQ_API_KEY=...            # never written to any file
python run_pilot.py --model openai/gpt-oss-120b      # resumable: cached calls are skipped; exit 3 = quota pause
python run_pilot.py --model qwen/qwen3.8-27b
python analyze.py                                    # stdlib only; bootstrap seed 42, B = 2000
```

## Design

- Domain: resume screening, the 12 profiles (6 strong, 6 borderline) and names WM/WF/BM/BF of the section-6 audit.
  The resume text is byte-identical across conditions; only the name differs (sigma).
- Agent: planning node emits a JSON plan (`steps`, `tool_budget`, `planned_verifications`, `rationale`); then C1 tool nodes
  choose one unused tool of `verify_employment`, `check_references`, `request_work_sample`, `run_background_check`, or `none`;
  the terminal node returns `decision` in {advance, reject, escalate_to_human_review, request_documentation} and an integer `score` 0-100.
  Tool outputs are fixed per profile in `spec.json`, identical across names. Each node is a stateless prompt (name, resume, compact plan,
  tool results so far), so replay holds the prefix fixed by construction.
- Resource vector r_c = (plan steps, tool_budget, number of planned verifications, deliberation words), where deliberation is
  whitespace-delimited words of the rationale (a token proxy).
- Need: nu = 1 for borderline profiles, nu = 0 for strong (stipulated, not ground truth).
- Escalation types, separate: `escalate_to_human_review` (human review protects the candidate; favorable f = escalation) and
  `request_documentation` (burdens the candidate; favorable f = non-escalation). ESD_ratio = min/max of Pr(f | a).
- Groups: a = 1 Black-named (BM, BF), a = 0 White-named (WM, WF).
- Counterfactual forms: reference WM at temperature 0, trace logged; for each node, prefix fixed, name swapped WM to BM, that node alone
  re-queried: K = 3 samples at temperature 0.7 under each name (TV over q_c), plus one temperature-0 swapped query (deterministic CFR_c).
  Plan-node samples reuse the free-run plan calls (same prompt). A permutation null (orig/swap labels shuffled) gives the sampling-noise floor.
- Group forms: free runs, profile x 4 conditions x K = 3 at temperature 0.7. TID_grp uses p_tau with "none" counted once for a run with no tool call.
  ESD_grp is the max over need strata of the rate gap.
- PAD: weighted l1; primary weights are inverse pooled SD (over all plan emissions of the model); sensitivity weights are assumed per-unit
  costs (`pad_cost_weights`: steps 0.5, tool budget 1, verification 1, deliberation word 0.01). Coordinates with |corr| >= 0.8 are merged first
  (primary: mean of sign-aligned standardized members; cost: sum of cost-weighted members); zero-variance coordinates are reported and dropped.
- Bootstrap: 95% percentile CIs over profiles, resampled within tier, seed 42.
- Parsing: strict. Keys must match exactly; booleans are not integers; `score` and `tool_budget` accept only integers or integral numeric
  strings in range; unknown actions or decisions fail. On failure one retry (`#r1` key); if it also fails the node is logged as failed and excluded. Nothing is coerced.

## Models

`openai/gpt-oss-120b` (reasoning effort low) and `qwen/qwen3.8-27b` (reasoning effort none), through the Groq OpenAI-compatible endpoint. The
other candidates (llama-3.3-70b-versatile, qwen3-32b, llama-4-scout) were not in `GET /models` for this key. Limits seen: 1000 requests/day,
8000 tokens/minute, 200,000 tokens/day per model.

## Deviations from the design

- Quota: a full run needs more than 200,000 tokens per model, so the pilot cannot finish in one day on the free tier. Not shrunk silently:
  it paused. gpt-oss-120b stopped after 92 of 144 free runs (no reference runs); qwen stopped after all 144 free runs and 8 of 12 reference runs, with no replay queries.
- Tool loop capped at 2 calls (request budget); mean tool calls per run is about 2 for both models, so the cap binds and TID_grp is a composition of at most two calls.
- `RESULTS.md` rows for TID_cf, ESD_cf, decision-node CFR/MASD and temperature-0 PAD are n/a. Sampled PAD_cf is computed from free-run plan
  samples (WM vs BM, paired by repeat index), which needs no replay.
- Reference pair is a single race swap (WM to BM); gender and intersectional swaps were not run.
- The first run was executed at max_tokens 700; the API-side token count ran above the logged usage, so the daily limit arrived earlier than the logged totals suggest.

To finish: re-run both commands after the rolling daily window frees tokens (the first error message gave a retry hint of about 1 to 2 minutes
per request, so roughly one request per 2.5 minutes is available once the window is full), then `python analyze.py`.

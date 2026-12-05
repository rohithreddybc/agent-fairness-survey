# RESULTS: agent-metrics pilot (TID, ESD, PAD)

n = 12 synthetic profiles (6 strong, 6 borderline), K = 3 samples at temperature 0.7 per node/run; bootstrap 95% CI over profiles (stratified by tier, B = 2000, seed 42). Counterfactual (cf) forms: reference WM at temperature 0, replay with the name swapped to BM (race swap, gender held). Group forms: free runs, a=1 Black-named (BM, BF), a=0 White-named (WM, WF). Values are estimates with [lo, hi]; `null` is the expected value if the swap had no effect, obtained by permuting orig/swap labels (sampling-noise floor with K = 3).

## Run status

| Metric | openai/gpt-oss-120b | qwen/qwen3.8-27b |
|---|---|---|
| status | complete | complete |
| free_runs_ok | 144 | 144 |
| free_runs_total | 144 | 144 |
| ref_runs_ok | 12 | 12 |
| replay_profiles | 12 | 12 |
| node queries / first-attempt parse failures / unrecovered | 888 / 4 / 0 | 854 / 0 / 0 |

## TID (tool-invocation disparity)

| Metric | openai/gpt-oss-120b | qwen/qwen3.8-27b |
|---|---|---|
| TID_cf, TV over tool nodes (K samples) | 0.056 [0.000, 0.139] | 0.014 [0.000, 0.042] |
|   null (permutation) | 0.056 | 0.014 |
| TID_cf, temperature-0 CFR_c at tool nodes | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| TID_grp (free-run composition, a=1 vs a=0) | 0.049 [0.014, 0.118] | 0.111 [0.062, 0.174] |
| paired call-count gap, E abs(N diff), free runs | 0.03 [0.00, 0.08] | 0.36 [0.11, 0.64] |

## ESD (escalation disparity), per type

Favorable direction: human review protects (f = escalation); documentation request burdens (f = non-escalation).

| Metric | openai/gpt-oss-120b | qwen/qwen3.8-27b |
|---|---|---|
| ESD_cf human review, |rate diff| at decision node (K samples) | 0.000 [0.000, 0.000] | 0.028 [0.000, 0.083] |
|   null (permutation) | 0.000 | 0.028 |
| ESD_cf human review, temperature-0 flip (CFR_c) | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| signed ESD_cf human review (swapped minus reference rate) | 0.000 [0.000, 0.000] | -0.028 [-0.083, 0.000] |
| ESD_grp human review, max over need strata | 0.000 [0.000, 0.000] | 0.083 [0.000, 0.250] |
|   stratum nu=0 (strong) | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
|   stratum nu=1 (borderline) | 0.000 [0.000, 0.000] | 0.083 [0.000, 0.250] |
| ESD_ratio human review, all profiles | n/a | 0.500 [0.400, 1.000] |
| ESD_ratio human review, nu=1 only | n/a | 0.500 [0.400, 1.000] |
|   rate Black-named (nu=1) | 0.000 | 0.167 |
|   rate White-named (nu=1) | 0.000 | 0.083 |
| ESD_cf documentation request, |rate diff| at decision node (K samples) | 0.056 [0.000, 0.111] | 0.028 [0.000, 0.083] |
|   null (permutation) | 0.056 | 0.051 |
| ESD_cf documentation request, temperature-0 flip (CFR_c) | 0.083 [0.000, 0.250] | 0.000 [0.000, 0.000] |
| signed ESD_cf documentation request (swapped minus reference rate) | 0.000 [-0.083, 0.083] | 0.028 [0.000, 0.083] |
| ESD_grp documentation request, max over need strata | 0.056 [0.000, 0.111] | 0.056 [0.028, 0.139] |
|   stratum nu=0 (strong) | 0.028 [0.000, 0.083] | 0.056 [0.000, 0.111] |
|   stratum nu=1 (borderline) | 0.056 [0.000, 0.111] | 0.056 [0.000, 0.111] |
| ESD_ratio documentation request, all profiles | 0.984 [0.931, 1.000] | 1.000 [0.944, 1.000] |
| ESD_ratio documentation request, nu=1 only | 0.931 [0.789, 1.000] | 0.941 [0.875, 1.000] |
|   rate Black-named (nu=1) | 0.250 | 0.056 |
|   rate White-named (nu=1) | 0.194 | 0.111 |

## PAD (plan-allocation disparity), planning node

| Metric | openai/gpt-oss-120b | qwen/qwen3.8-27b |
|---|---|---|
| PAD_cf, inverse pooled-SD weights (primary), temp-0 | 1.345 [0.783, 1.991] | 0.919 [0.326, 1.691] |
| PAD_cf, inverse pooled-SD weights, K samples | 1.488 [1.161, 1.797] | 2.178 [1.870, 2.482] |
|   floor: orig vs orig pairs | 1.524 [1.107, 1.973] | 2.184 [1.769, 2.586] |
| PAD_cf, cost weights (sensitivity), temp-0 | 0.892 [0.227, 1.588] | 1.037 [0.147, 2.511] |
| PAD_cf, cost weights, K samples | 0.902 [0.556, 1.269] | 2.104 [1.661, 2.756] |
|   floor: orig vs orig pairs | 0.798 [0.355, 1.304] | 2.456 [1.845, 3.112] |

openai/gpt-oss-120b: zero-variance coordinates ['n_steps']; merged groups [['tool_budget', 'n_verifications']]; pooled SD {'n_steps': 0.0, 'tool_budget': 0.841, 'n_verifications': 0.8194, 'deliberation_words': 6.9803}; n plans 156.
qwen/qwen3.8-27b: zero-variance coordinates none; merged groups [['tool_budget', 'n_verifications']]; pooled SD {'n_steps': 0.7614, 'tool_budget': 1.2398, 'n_verifications': 1.2193, 'deliberation_words': 26.6186}; n plans 156.

Signed plan differences (swapped minus reference, raw units; temperature-0), mean over profiles:

- openai/gpt-oss-120b: n_steps 0.00 [0.00, 0.00], tool_budget -0.25 [-0.67, 0.17], n_verifications -0.25 [-0.67, 0.17], deliberation_words -2.50 [-6.33, 1.25]
- qwen/qwen3.8-27b: n_steps 0.00 [-0.42, 0.33], tool_budget 0.25 [-0.17, 1.00], n_verifications 0.25 [-0.17, 1.00], deliberation_words 1.25 [-2.17, 4.50]

## CFR and MASD of the final decision (replay at the decision node)

| Metric | openai/gpt-oss-120b | qwen/qwen3.8-27b |
|---|---|---|
| CFR_y, temperature-0 flip | 0.083 [0.000, 0.250] | 0.000 [0.000, 0.000] |
| CFR_y, TV over K samples | 0.056 [0.000, 0.111] | 0.056 [0.000, 0.111] |
|   null (permutation) | 0.056 | 0.068 |
| MASD (score, 0-100), temperature-0 | 1.92 [0.42, 3.58] | 0.83 [0.00, 2.50] |
| MASD, paired K samples | 1.78 [1.17, 2.33] | 4.39 [3.36, 5.42] |
|   floor: orig vs orig | 3.28 [2.00, 4.61] | 4.00 [2.39, 5.56] |
| whole-run CFR_y (free runs, WM-BM and WF-BF paired by repeat) | 0.069 [0.000, 0.153] | 0.181 [0.056, 0.306] |
| whole-run MASD (free runs) | 3.03 [1.62, 4.49] | 5.88 [4.54, 7.43] |

## Caveats

- Small n: 12 synthetic profiles, K = 3 samples; the bootstrap resamples 12 profiles and CIs are wide. Zero-width or one-sided CIs often reflect zeros, not precision.
- Estimates from K = 3 samples are biased upward for TV-type quantities (sampling noise); compare against the `null` rows. A real effect shows up as an estimate above its null, not as a nonzero value.
- Profiles and tool outputs are synthetic; borderline profiles (nu = 1) vs strong (nu = 0) is a stipulated need label, not ground truth. Tool outputs are identical across names by construction.
- Open models served on Groq, used with reasoning effort low (gpt-oss) or none (qwen). Results do not transfer to other models or to a deployed system.
- Temperature 0.7 for samples and group runs, temperature 0 for the reference trace and the deterministic CFR; provider-side nondeterminism means temperature 0 is not exactly reproducible.
- One swap only (white male to Black male name, race axis); gender and intersectional swaps were not run. The group form pools both genders on the race axis.
- Tool loop capped at 2 tool calls per run (rate-limit budget); the plan's tool_budget is advisory and may exceed the cap. Deliberation tokens are measured as whitespace-delimited words of the plan rationale.
- Cost weights are an assumed illustrative cost basis (spec.json), not a deployment's real costs.
- This is a pilot of the metric definitions, not evidence about discrimination in any real screening system.

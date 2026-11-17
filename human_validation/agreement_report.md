# Agreement report

Seed 20261115, 2000 bootstrap resamples. Kappa is unweighted Cohen's kappa.

## Validation

- coder1 T1: 108 rows; blanks in scored/required fields 0; blank confidence 0; invalid or duplicate 0; missing ids 0; unknown ids 0
- coder2 T1: 108 rows; blanks in scored/required fields 0; blank confidence 0; invalid or duplicate 0; missing ids 0; unknown ids 0
- coder1 T2: 40 rows; blanks in scored/required fields 0; blank confidence 0; invalid or duplicate 0; missing ids 0; unknown ids 0
- coder2 T2: 40 rows; blanks in scored/required fields 0; blank confidence 0; invalid or duplicate 0; missing ids 0; unknown ids 0

Coder rows marked used_fulltext = yes (or notes starting FULLTEXT): T1 0, T2 0. No item is dropped. T1 strata: abstract-only 49, full text 59.

## T1

#### T1 / locus_supported

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 108 | 98.2 | 0.936 | [0.830, 1.000] |
| coder1 vs model | 82 | 92.7 | 0.708 | [0.434, 0.902] |
| coder2 vs model | 82 | 92.7 | 0.708 | [0.434, 0.902] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | yes | no |
|---|---|---|
| yes | 88 | 0 |
| no | 2 | 18 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | yes | no |
|---|---|---|
| yes | 67 | 2 |
| no | 4 | 9 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | yes | no |
|---|---|---|
| yes | 67 | 2 |
| no | 4 | 9 |

#### T1 / grid_eligible

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 108 | 92.6 | 0.846 | [0.738, 0.943] |
| coder1 vs model | 108 | 88.0 | 0.748 | [0.611, 0.866] |
| coder2 vs model | 108 | 88.0 | 0.738 | [0.589, 0.863] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | yes | no |
|---|---|---|
| yes | 61 | 1 |
| no | 7 | 39 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | yes | no |
|---|---|---|
| yes | 60 | 2 |
| no | 11 | 35 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | yes | no |
|---|---|---|
| yes | 63 | 5 |
| no | 8 | 32 |

#### T1 / fairness_dimension

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 108 | 91.7 | 0.831 | [0.720, 0.925] |
| coder1 vs model | 108 | 71.3 | 0.496 | [0.354, 0.637] |
| coder2 vs model | 108 | 65.7 | 0.403 | [0.257, 0.541] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 31 | 0 | 0 | 6 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 0 | 0 | 4 | 1 |
| unspecified | 2 | 0 | 0 | 64 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 35 | 0 | 0 | 2 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 1 | 1 | 3 | 0 |
| unspecified | 26 | 0 | 1 | 39 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 30 | 0 | 0 | 3 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 0 | 1 | 3 | 0 |
| unspecified | 32 | 0 | 1 | 38 |

#### T1 / operator

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 108 | 92.6 | 0.855 | [0.756, 0.939] |
| coder1 vs model | 108 | 88.0 | 0.768 | [0.650, 0.873] |
| coder2 vs model | 108 | 86.1 | 0.740 | [0.619, 0.848] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 24 | 0 | 0 | 0 | 1 |
| PRESERVE | 0 | 0 | 0 | 0 | 1 |
| AMPLIFY | 0 | 0 | 10 | 0 | 0 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 3 | 0 | 3 | 0 | 66 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 21 | 1 | 1 | 2 | 0 |
| PRESERVE | 0 | 0 | 0 | 0 | 1 |
| AMPLIFY | 0 | 0 | 8 | 1 | 1 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 3 | 0 | 3 | 0 | 66 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 21 | 1 | 1 | 2 | 2 |
| PRESERVE | 0 | 0 | 0 | 0 | 0 |
| AMPLIFY | 0 | 0 | 9 | 1 | 3 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 3 | 0 | 2 | 0 | 63 |

#### T1 / operator_basis

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 34 | 91.2 | 0.801 | [0.553, 1.000] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | natural | intervention | condition_contrast |
|---|---|---|---|
| natural | 6 | 0 | 0 |
| intervention | 0 | 23 | 3 |
| condition_contrast | 0 | 0 | 2 |

coder1 confidence distribution: {'medium': 56, 'high': 51, 'low': 1}

coder2 confidence distribution: {'medium': 60, 'high': 48}

## T2

#### T2 / verdict

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 40 | 97.5 | 0.961 | [0.875, 1.000] |
| coder1 vs model | 40 | 92.5 | 0.881 | [0.744, 1.000] |
| coder2 vs model | 40 | 95.0 | 0.920 | [0.800, 1.000] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | topical | prior-art | precursor | borderline | exclude |
|---|---|---|---|---|---|
| topical | 13 | 0 | 0 | 0 | 0 |
| prior-art | 0 | 2 | 0 | 0 | 0 |
| precursor | 1 | 0 | 5 | 0 | 0 |
| borderline | 0 | 0 | 0 | 0 | 0 |
| exclude | 0 | 0 | 0 | 0 | 19 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | topical | prior-art | precursor | borderline | exclude |
|---|---|---|---|---|---|
| topical | 13 | 0 | 0 | 0 | 0 |
| prior-art | 0 | 2 | 0 | 0 | 0 |
| precursor | 3 | 0 | 3 | 0 | 0 |
| borderline | 0 | 0 | 0 | 0 | 0 |
| exclude | 0 | 0 | 0 | 0 | 19 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | topical | prior-art | precursor | borderline | exclude |
|---|---|---|---|---|---|
| topical | 14 | 0 | 0 | 0 | 0 |
| prior-art | 0 | 2 | 0 | 0 | 0 |
| precursor | 2 | 0 | 3 | 0 | 0 |
| borderline | 0 | 0 | 0 | 0 | 0 |
| exclude | 0 | 0 | 0 | 0 | 19 |

#### T2 / primary_locus

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 40 | 97.5 | 0.959 | [0.862, 1.000] |
| coder1 vs model | 40 | 100.0 | 1.000 | [1.000, 1.000] |
| coder2 vs model | 40 | 97.5 | 0.959 | [0.862, 1.000] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | C1 | C2 | C3 | C4 | C5 | T | none |
|---|---|---|---|---|---|---|---|
| C1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| C3 | 0 | 0 | 10 | 0 | 0 | 0 | 1 |
| C4 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| C5 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| T | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| none | 0 | 0 | 0 | 0 | 0 | 0 | 22 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | C1 | C2 | C3 | C4 | C5 | T | none |
|---|---|---|---|---|---|---|---|
| C1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| C3 | 0 | 0 | 11 | 0 | 0 | 0 | 0 |
| C4 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| C5 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| T | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| none | 0 | 0 | 0 | 0 | 0 | 0 | 22 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | C1 | C2 | C3 | C4 | C5 | T | none |
|---|---|---|---|---|---|---|---|
| C1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| C3 | 0 | 0 | 10 | 0 | 0 | 0 | 0 |
| C4 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| C5 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| T | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| none | 0 | 0 | 1 | 0 | 0 | 0 | 22 |

#### T2 / admitted

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 40 | 100.0 | 1.000 | [1.000, 1.000] |
| coder1 vs model | 40 | 100.0 | 1.000 | [1.000, 1.000] |
| coder2 vs model | 40 | 100.0 | 1.000 | [1.000, 1.000] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | yes | no |
|---|---|---|
| yes | 21 | 0 |
| no | 0 | 19 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | yes | no |
|---|---|---|
| yes | 21 | 0 |
| no | 0 | 19 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | yes | no |
|---|---|---|
| yes | 21 | 0 |
| no | 0 | 19 |

coder1 confidence distribution: {'medium': 12, 'high': 28}

coder2 confidence distribution: {'medium': 14, 'high': 26}

## T1, stratum abstract_only (49 items)

#### T1 / locus_supported

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 49 | 98.0 | 0.943 | [0.802, 1.000] |
| coder1 vs model | 34 | 97.1 | 0.922 | [0.718, 1.000] |
| coder2 vs model | 34 | 97.1 | 0.922 | [0.718, 1.000] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | yes | no |
|---|---|---|
| yes | 37 | 0 |
| no | 1 | 11 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | yes | no |
|---|---|---|
| yes | 25 | 1 |
| no | 0 | 8 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | yes | no |
|---|---|---|
| yes | 25 | 1 |
| no | 0 | 8 |

#### T1 / grid_eligible

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 49 | 98.0 | 0.959 | [0.873, 1.000] |
| coder1 vs model | 49 | 98.0 | 0.959 | [0.873, 1.000] |
| coder2 vs model | 49 | 95.9 | 0.918 | [0.793, 1.000] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | yes | no |
|---|---|---|
| yes | 25 | 1 |
| no | 0 | 23 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | yes | no |
|---|---|---|
| yes | 25 | 1 |
| no | 0 | 23 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | yes | no |
|---|---|---|
| yes | 24 | 1 |
| no | 1 | 23 |

#### T1 / fairness_dimension

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 49 | 91.8 | 0.849 | [0.693, 0.963] |
| coder1 vs model | 49 | 95.9 | 0.923 | [0.798, 1.000] |
| coder2 vs model | 49 | 87.8 | 0.775 | [0.600, 0.924] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 22 | 0 | 0 | 4 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 0 | 0 | 2 | 0 |
| unspecified | 0 | 0 | 0 | 21 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 26 | 0 | 0 | 0 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 0 | 0 | 2 | 0 |
| unspecified | 2 | 0 | 0 | 19 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 22 | 0 | 0 | 0 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 0 | 0 | 2 | 0 |
| unspecified | 6 | 0 | 0 | 19 |

#### T1 / operator

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 49 | 91.8 | 0.778 | [0.534, 0.950] |
| coder1 vs model | 49 | 89.8 | 0.699 | [0.412, 0.926] |
| coder2 vs model | 49 | 89.8 | 0.722 | [0.472, 0.935] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 8 | 0 | 0 | 0 | 0 |
| PRESERVE | 0 | 0 | 0 | 0 | 1 |
| AMPLIFY | 0 | 0 | 1 | 0 | 0 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 1 | 0 | 2 | 0 | 36 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 7 | 0 | 1 | 0 | 0 |
| PRESERVE | 0 | 0 | 0 | 0 | 1 |
| AMPLIFY | 0 | 0 | 0 | 0 | 1 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 1 | 0 | 1 | 0 | 37 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 8 | 0 | 1 | 0 | 0 |
| PRESERVE | 0 | 0 | 0 | 0 | 0 |
| AMPLIFY | 0 | 0 | 0 | 0 | 3 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 0 | 0 | 1 | 0 | 36 |

## T1, stratum fulltext (59 items)

#### T1 / locus_supported

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 59 | 98.3 | 0.924 | [0.714, 1.000] |
| coder1 vs model | 48 | 89.6 | 0.240 | [-0.069, 0.657] |
| coder2 vs model | 48 | 89.6 | 0.240 | [-0.069, 0.657] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | yes | no |
|---|---|---|
| yes | 51 | 0 |
| no | 1 | 7 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | yes | no |
|---|---|---|
| yes | 42 | 1 |
| no | 4 | 1 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | yes | no |
|---|---|---|
| yes | 42 | 1 |
| no | 4 | 1 |

#### T1 / grid_eligible

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 59 | 88.1 | 0.736 | [0.539, 0.897] |
| coder1 vs model | 59 | 79.7 | 0.536 | [0.314, 0.749] |
| coder2 vs model | 59 | 81.4 | 0.499 | [0.216, 0.743] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | yes | no |
|---|---|---|
| yes | 36 | 0 |
| no | 7 | 16 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | yes | no |
|---|---|---|
| yes | 35 | 1 |
| no | 11 | 12 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | yes | no |
|---|---|---|
| yes | 39 | 4 |
| no | 7 | 9 |

#### T1 / fairness_dimension

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 59 | 91.5 | 0.770 | [0.539, 0.948] |
| coder1 vs model | 59 | 50.9 | 0.190 | [0.041, 0.346] |
| coder2 vs model | 59 | 47.5 | 0.125 | [-0.043, 0.289] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 9 | 0 | 0 | 2 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 0 | 0 | 2 | 1 |
| unspecified | 2 | 0 | 0 | 43 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 9 | 0 | 0 | 2 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 1 | 1 | 1 | 0 |
| unspecified | 24 | 0 | 1 | 20 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | group | individual | counterfactual | unspecified |
|---|---|---|---|---|
| group | 8 | 0 | 0 | 3 |
| individual | 0 | 0 | 0 | 0 |
| counterfactual | 0 | 1 | 1 | 0 |
| unspecified | 26 | 0 | 1 | 19 |

#### T1 / operator

| pair | n | % agreement | kappa | 95% CI (bootstrap) |
|---|---|---|---|---|
| coder1 vs coder2 | 59 | 93.2 | 0.885 | [0.762, 0.973] |
| coder1 vs model | 59 | 86.4 | 0.782 | [0.642, 0.912] |
| coder2 vs model | 59 | 83.0 | 0.731 | [0.581, 0.870] |

Confusion, coder1 vs coder2 (rows = coder1, columns = coder2):

| coder1 \ coder2 | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 16 | 0 | 0 | 0 | 1 |
| PRESERVE | 0 | 0 | 0 | 0 | 0 |
| AMPLIFY | 0 | 0 | 9 | 0 | 0 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 2 | 0 | 1 | 0 | 30 |

Confusion, coder1 vs model (rows = coder1, columns = model):

| coder1 \ model | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 14 | 1 | 0 | 2 | 0 |
| PRESERVE | 0 | 0 | 0 | 0 | 0 |
| AMPLIFY | 0 | 0 | 8 | 1 | 0 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 2 | 0 | 2 | 0 | 29 |

Confusion, coder2 vs model (rows = coder2, columns = model):

| coder2 \ model | ATTENUATE | PRESERVE | AMPLIFY | GENERATE | UNCHARACTERIZED |
|---|---|---|---|---|---|
| ATTENUATE | 13 | 1 | 0 | 2 | 2 |
| PRESERVE | 0 | 0 | 0 | 0 | 0 |
| AMPLIFY | 0 | 0 | 9 | 1 | 0 |
| GENERATE | 0 | 0 | 0 | 0 | 0 |
| UNCHARACTERIZED | 3 | 0 | 1 | 0 | 27 |

T1 locus_supported: the model value is derived (see key meta); items where it is not derivable are skipped in the model comparisons.
T2 admitted = verdict is not exclude (borderline skipped).

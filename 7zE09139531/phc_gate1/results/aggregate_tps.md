# Gate 1 aggregate

records: 1080  ok: 1080  rejected/error: 0


integrity: {'records': 1080, 'unique_cells': 1080, 'duplicate_cells': 0, 'run_ids_present': 1080, 'unique_run_ids': 1080}

seeds-per-group histogram: {5: 216}

config signature (kernel,n,dtype,n_train): {"('tps', 5, 'float64', 5000)": 1080}


## Test RMSE by configuration

| target | geometry | param | solver | seeds | train | val | test | acc | rej | wall s | max cond |
|---|---|---|---|---|---|---|---|---|---|---|---|
| affine | multishell_condopt | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.04 | 1.11e+02 |
| affine | multishell_condopt | A0 | fixed_gn | 5 | 0.00044 | 0.00046 | 0.00047 | 8.0 | 0.0 | 1.04 | 1.11e+02 |
| affine | multishell_condopt | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.09 | 1.11e+02 |
| affine | multishell_condopt | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.03 | 1.11e+02 |
| affine | multishell_condopt | Q1 | fixed_gn | 5 | 0.00044 | 0.00046 | 0.00047 | 8.0 | 0.0 | 1.04 | 1.11e+02 |
| affine | multishell_condopt | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.09 | 1.11e+02 |
| affine | multishell_condopt | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.03 | 1.11e+02 |
| affine | multishell_condopt | Q2 | fixed_gn | 5 | 0.00155 | 0.00159 | 0.00162 | 8.0 | 0.0 | 1.07 | 1.11e+02 |
| affine | multishell_condopt | Q2 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.09 | 1.11e+02 |
| affine | multishell_condopt | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.02 | 1.11e+02 |
| affine | multishell_condopt | QW | fixed_gn | 5 | 0.00155 | 0.00159 | 0.00162 | 8.0 | 0.0 | 1.06 | 1.11e+02 |
| affine | multishell_condopt | QW | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.07 | 1.11e+02 |
| affine | multishell_fixed | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.01 | 2.28e+02 |
| affine | multishell_fixed | A0 | fixed_gn | 5 | 0.00002 | 0.00002 | 0.00002 | 8.0 | 0.0 | 1.04 | 2.28e+02 |
| affine | multishell_fixed | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.08 | 2.28e+02 |
| affine | multishell_fixed | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| affine | multishell_fixed | Q1 | fixed_gn | 5 | 0.00002 | 0.00002 | 0.00002 | 8.0 | 0.0 | 1.07 | 2.28e+02 |
| affine | multishell_fixed | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.12 | 2.28e+02 |
| affine | multishell_fixed | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.03 | 2.28e+02 |
| affine | multishell_fixed | Q2 | fixed_gn | 5 | 0.00003 | 0.00004 | 0.00004 | 8.0 | 0.0 | 1.05 | 2.28e+02 |
| affine | multishell_fixed | Q2 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.10 | 2.28e+02 |
| affine | multishell_fixed | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.01 | 2.28e+02 |
| affine | multishell_fixed | QW | fixed_gn | 5 | 0.00003 | 0.00004 | 0.00004 | 8.0 | 0.0 | 1.03 | 2.28e+02 |
| affine | multishell_fixed | QW | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.07 | 2.28e+02 |
| affine | one_shell | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.63 | 1.00e+00 |
| affine | one_shell | A0 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.43 | 1.00e+00 |
| affine | one_shell | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 6.2 | 1.8 | 0.44 | 1.00e+00 |
| affine | one_shell | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| affine | one_shell | Q1 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| affine | one_shell | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.4 | 2.6 | 0.46 | 1.00e+00 |
| affine | one_shell | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| affine | one_shell | Q2 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| affine | one_shell | Q2 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.4 | 2.6 | 0.43 | 1.00e+00 |
| affine | one_shell | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| affine | one_shell | QW | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| affine | one_shell | QW | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.6 | 2.4 | 0.43 | 1.00e+00 |
| interaction | multishell_condopt | A0 | direct | 5 | 0.33174 | 0.33422 | 0.33613 | 1.0 | 0.0 | 1.06 | 1.11e+02 |
| interaction | multishell_condopt | A0 | fixed_gn | 5 | 0.33180 | 0.33406 | 0.33603 | 8.0 | 0.0 | 1.08 | 1.11e+02 |
| interaction | multishell_condopt | A0 | trust_lm | 5 | 0.33174 | 0.33422 | 0.33613 | 8.0 | 0.0 | 1.11 | 1.11e+02 |
| interaction | multishell_condopt | Q1 | direct | 5 | 0.33174 | 0.33422 | 0.33613 | 1.0 | 0.0 | 1.05 | 1.11e+02 |
| interaction | multishell_condopt | Q1 | fixed_gn | 5 | 0.33180 | 0.33406 | 0.33603 | 8.0 | 0.0 | 1.08 | 1.11e+02 |
| interaction | multishell_condopt | Q1 | trust_lm | 5 | 0.33174 | 0.33422 | 0.33613 | 8.0 | 0.0 | 1.12 | 1.11e+02 |
| interaction | multishell_condopt | Q2 | direct | 5 | 0.33174 | 0.33422 | 0.33613 | 1.0 | 0.0 | 1.02 | 1.11e+02 |
| interaction | multishell_condopt | Q2 | fixed_gn | 5 | 0.33193 | 0.33401 | 0.33595 | 8.0 | 0.0 | 1.06 | 1.11e+02 |
| interaction | multishell_condopt | Q2 | trust_lm | 5 | 0.33174 | 0.33421 | 0.33613 | 8.0 | 0.0 | 1.09 | 1.11e+02 |
| interaction | multishell_condopt | QW | direct | 5 | 0.33174 | 0.33422 | 0.33613 | 1.0 | 0.0 | 1.03 | 1.11e+02 |
| interaction | multishell_condopt | QW | fixed_gn | 5 | 0.33193 | 0.33401 | 0.33595 | 8.0 | 0.0 | 1.06 | 1.11e+02 |
| interaction | multishell_condopt | QW | trust_lm | 5 | 0.33174 | 0.33421 | 0.33613 | 8.0 | 0.0 | 1.13 | 1.11e+02 |
| interaction | multishell_fixed | A0 | direct | 5 | 0.33195 | 0.33421 | 0.33605 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| interaction | multishell_fixed | A0 | fixed_gn | 5 | 0.33195 | 0.33415 | 0.33602 | 8.0 | 0.0 | 1.05 | 2.28e+02 |
| interaction | multishell_fixed | A0 | trust_lm | 5 | 0.33195 | 0.33421 | 0.33605 | 8.0 | 0.0 | 1.10 | 2.28e+02 |
| interaction | multishell_fixed | Q1 | direct | 5 | 0.33195 | 0.33421 | 0.33605 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| interaction | multishell_fixed | Q1 | fixed_gn | 5 | 0.33195 | 0.33415 | 0.33602 | 8.0 | 0.0 | 1.06 | 2.28e+02 |
| interaction | multishell_fixed | Q1 | trust_lm | 5 | 0.33195 | 0.33421 | 0.33605 | 8.0 | 0.0 | 1.10 | 2.28e+02 |
| interaction | multishell_fixed | Q2 | direct | 5 | 0.33195 | 0.33421 | 0.33605 | 1.0 | 0.0 | 1.04 | 2.28e+02 |
| interaction | multishell_fixed | Q2 | fixed_gn | 5 | 0.33197 | 0.33410 | 0.33598 | 8.0 | 0.0 | 1.08 | 2.28e+02 |
| interaction | multishell_fixed | Q2 | trust_lm | 5 | 0.33195 | 0.33421 | 0.33605 | 8.0 | 0.0 | 1.11 | 2.28e+02 |
| interaction | multishell_fixed | QW | direct | 5 | 0.33195 | 0.33421 | 0.33605 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| interaction | multishell_fixed | QW | fixed_gn | 5 | 0.33197 | 0.33410 | 0.33598 | 8.0 | 0.0 | 1.08 | 2.28e+02 |
| interaction | multishell_fixed | QW | trust_lm | 5 | 0.33195 | 0.33421 | 0.33605 | 8.0 | 0.0 | 1.17 | 2.28e+02 |
| interaction | one_shell | A0 | direct | 5 | 0.33297 | 0.33336 | 0.33525 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| interaction | one_shell | A0 | fixed_gn | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | A0 | trust_lm | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| interaction | one_shell | Q1 | direct | 5 | 0.33297 | 0.33336 | 0.33525 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| interaction | one_shell | Q1 | fixed_gn | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| interaction | one_shell | Q1 | trust_lm | 5 | 0.33297 | 0.33336 | 0.33525 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| interaction | one_shell | Q2 | direct | 5 | 0.33297 | 0.33336 | 0.33525 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| interaction | one_shell | Q2 | fixed_gn | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | Q2 | trust_lm | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | QW | direct | 5 | 0.33297 | 0.33336 | 0.33525 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| interaction | one_shell | QW | fixed_gn | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | QW | trust_lm | 5 | 0.33297 | 0.33336 | 0.33525 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| multiscale | multishell_condopt | A0 | direct | 5 | 0.19675 | 0.19768 | 0.19751 | 1.0 | 0.0 | 1.02 | 1.11e+02 |
| multiscale | multishell_condopt | A0 | fixed_gn | 5 | 0.19678 | 0.19761 | 0.19742 | 8.0 | 0.0 | 1.07 | 1.11e+02 |
| multiscale | multishell_condopt | A0 | trust_lm | 5 | 0.19675 | 0.19768 | 0.19751 | 8.0 | 0.0 | 1.09 | 1.11e+02 |
| multiscale | multishell_condopt | Q1 | direct | 5 | 0.19675 | 0.19768 | 0.19751 | 1.0 | 0.0 | 1.00 | 1.11e+02 |
| multiscale | multishell_condopt | Q1 | fixed_gn | 5 | 0.19678 | 0.19761 | 0.19742 | 8.0 | 0.0 | 1.05 | 1.11e+02 |
| multiscale | multishell_condopt | Q1 | trust_lm | 5 | 0.19675 | 0.19768 | 0.19751 | 8.0 | 0.0 | 1.08 | 1.11e+02 |
| multiscale | multishell_condopt | Q2 | direct | 5 | 0.19675 | 0.19768 | 0.19751 | 1.0 | 0.0 | 1.02 | 1.11e+02 |
| multiscale | multishell_condopt | Q2 | fixed_gn | 5 | 0.19697 | 0.19776 | 0.19742 | 8.0 | 0.0 | 1.06 | 1.11e+02 |
| multiscale | multishell_condopt | Q2 | trust_lm | 5 | 0.19675 | 0.19768 | 0.19750 | 8.0 | 0.0 | 1.10 | 1.11e+02 |
| multiscale | multishell_condopt | QW | direct | 5 | 0.19675 | 0.19768 | 0.19751 | 1.0 | 0.0 | 1.02 | 1.11e+02 |
| multiscale | multishell_condopt | QW | fixed_gn | 5 | 0.19697 | 0.19776 | 0.19742 | 8.0 | 0.0 | 1.05 | 1.11e+02 |
| multiscale | multishell_condopt | QW | trust_lm | 5 | 0.19675 | 0.19768 | 0.19750 | 8.0 | 0.0 | 1.08 | 1.11e+02 |
| multiscale | multishell_fixed | A0 | direct | 5 | 0.19403 | 0.19501 | 0.19468 | 1.0 | 0.0 | 1.03 | 2.28e+02 |
| multiscale | multishell_fixed | A0 | fixed_gn | 5 | 0.19403 | 0.19498 | 0.19467 | 8.0 | 0.0 | 1.07 | 2.28e+02 |
| multiscale | multishell_fixed | A0 | trust_lm | 5 | 0.19403 | 0.19501 | 0.19468 | 8.0 | 0.0 | 1.10 | 2.28e+02 |
| multiscale | multishell_fixed | Q1 | direct | 5 | 0.19403 | 0.19501 | 0.19468 | 1.0 | 0.0 | 1.01 | 2.28e+02 |
| multiscale | multishell_fixed | Q1 | fixed_gn | 5 | 0.19403 | 0.19498 | 0.19467 | 8.0 | 0.0 | 1.04 | 2.28e+02 |
| multiscale | multishell_fixed | Q1 | trust_lm | 5 | 0.19403 | 0.19501 | 0.19468 | 8.0 | 0.0 | 1.10 | 2.28e+02 |
| multiscale | multishell_fixed | Q2 | direct | 5 | 0.19403 | 0.19501 | 0.19468 | 1.0 | 0.0 | 1.03 | 2.28e+02 |
| multiscale | multishell_fixed | Q2 | fixed_gn | 5 | 0.19404 | 0.19491 | 0.19463 | 8.0 | 0.0 | 1.07 | 2.28e+02 |
| multiscale | multishell_fixed | Q2 | trust_lm | 5 | 0.19403 | 0.19501 | 0.19468 | 8.0 | 0.0 | 1.11 | 2.28e+02 |
| multiscale | multishell_fixed | QW | direct | 5 | 0.19403 | 0.19501 | 0.19468 | 1.0 | 0.0 | 1.01 | 2.28e+02 |
| multiscale | multishell_fixed | QW | fixed_gn | 5 | 0.19404 | 0.19491 | 0.19463 | 8.0 | 0.0 | 1.03 | 2.28e+02 |
| multiscale | multishell_fixed | QW | trust_lm | 5 | 0.19403 | 0.19501 | 0.19468 | 8.0 | 0.0 | 1.08 | 2.28e+02 |
| multiscale | one_shell | A0 | direct | 5 | 0.20044 | 0.20020 | 0.19949 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| multiscale | one_shell | A0 | fixed_gn | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| multiscale | one_shell | A0 | trust_lm | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.43 | 1.00e+00 |
| multiscale | one_shell | Q1 | direct | 5 | 0.20044 | 0.20020 | 0.19949 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| multiscale | one_shell | Q1 | fixed_gn | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| multiscale | one_shell | Q1 | trust_lm | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| multiscale | one_shell | Q2 | direct | 5 | 0.20044 | 0.20020 | 0.19949 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| multiscale | one_shell | Q2 | fixed_gn | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| multiscale | one_shell | Q2 | trust_lm | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| multiscale | one_shell | QW | direct | 5 | 0.20044 | 0.20020 | 0.19949 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| multiscale | one_shell | QW | fixed_gn | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| multiscale | one_shell | QW | trust_lm | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| negative_control | multishell_condopt | A0 | direct | 5 | 0.99527 | 1.00394 | 1.00415 | 1.0 | 0.0 | 1.06 | 1.11e+02 |
| negative_control | multishell_condopt | A0 | fixed_gn | 5 | 0.99537 | 1.00359 | 1.00402 | 8.0 | 0.0 | 1.08 | 1.11e+02 |
| negative_control | multishell_condopt | A0 | trust_lm | 5 | 0.99527 | 1.00394 | 1.00415 | 8.0 | 0.0 | 1.11 | 1.11e+02 |
| negative_control | multishell_condopt | Q1 | direct | 5 | 0.99527 | 1.00394 | 1.00415 | 1.0 | 0.0 | 1.05 | 1.11e+02 |
| negative_control | multishell_condopt | Q1 | fixed_gn | 5 | 0.99537 | 1.00359 | 1.00402 | 8.0 | 0.0 | 1.08 | 1.11e+02 |
| negative_control | multishell_condopt | Q1 | trust_lm | 5 | 0.99527 | 1.00394 | 1.00415 | 8.0 | 0.0 | 1.11 | 1.11e+02 |
| negative_control | multishell_condopt | Q2 | direct | 5 | 0.99527 | 1.00394 | 1.00415 | 1.0 | 0.0 | 1.02 | 1.11e+02 |
| negative_control | multishell_condopt | Q2 | fixed_gn | 5 | 0.99567 | 1.00339 | 1.00372 | 8.0 | 0.0 | 1.09 | 1.11e+02 |
| negative_control | multishell_condopt | Q2 | trust_lm | 5 | 0.99527 | 1.00392 | 1.00414 | 8.0 | 0.0 | 1.15 | 1.11e+02 |
| negative_control | multishell_condopt | QW | direct | 5 | 0.99527 | 1.00394 | 1.00415 | 1.0 | 0.0 | 1.03 | 1.11e+02 |
| negative_control | multishell_condopt | QW | fixed_gn | 5 | 0.99567 | 1.00339 | 1.00372 | 8.0 | 0.0 | 1.05 | 1.11e+02 |
| negative_control | multishell_condopt | QW | trust_lm | 5 | 0.99527 | 1.00392 | 1.00414 | 8.0 | 0.0 | 1.11 | 1.11e+02 |
| negative_control | multishell_fixed | A0 | direct | 5 | 0.99517 | 1.00432 | 1.00420 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| negative_control | multishell_fixed | A0 | fixed_gn | 5 | 0.99518 | 1.00418 | 1.00416 | 8.0 | 0.0 | 1.05 | 2.28e+02 |
| negative_control | multishell_fixed | A0 | trust_lm | 5 | 0.99517 | 1.00432 | 1.00420 | 8.0 | 0.0 | 1.09 | 2.28e+02 |
| negative_control | multishell_fixed | Q1 | direct | 5 | 0.99517 | 1.00432 | 1.00420 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| negative_control | multishell_fixed | Q1 | fixed_gn | 5 | 0.99518 | 1.00418 | 1.00416 | 8.0 | 0.0 | 1.10 | 2.28e+02 |
| negative_control | multishell_fixed | Q1 | trust_lm | 5 | 0.99517 | 1.00432 | 1.00420 | 8.0 | 0.0 | 1.13 | 2.28e+02 |
| negative_control | multishell_fixed | Q2 | direct | 5 | 0.99517 | 1.00432 | 1.00420 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| negative_control | multishell_fixed | Q2 | fixed_gn | 5 | 0.99520 | 1.00401 | 1.00412 | 8.0 | 0.0 | 1.05 | 2.28e+02 |
| negative_control | multishell_fixed | Q2 | trust_lm | 5 | 0.99517 | 1.00432 | 1.00420 | 8.0 | 0.0 | 1.09 | 2.28e+02 |
| negative_control | multishell_fixed | QW | direct | 5 | 0.99517 | 1.00432 | 1.00420 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| negative_control | multishell_fixed | QW | fixed_gn | 5 | 0.99520 | 1.00401 | 1.00412 | 8.0 | 0.0 | 1.05 | 2.28e+02 |
| negative_control | multishell_fixed | QW | trust_lm | 5 | 0.99517 | 1.00432 | 1.00420 | 8.0 | 0.0 | 1.11 | 2.28e+02 |
| negative_control | one_shell | A0 | direct | 5 | 0.99899 | 1.00043 | 1.00085 | 1.0 | 0.0 | 0.41 | 1.00e+00 |
| negative_control | one_shell | A0 | fixed_gn | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| negative_control | one_shell | A0 | trust_lm | 5 | 0.99899 | 1.00043 | 1.00085 | 7.8 | 0.2 | 0.42 | 1.00e+00 |
| negative_control | one_shell | Q1 | direct | 5 | 0.99899 | 1.00043 | 1.00085 | 1.0 | 0.0 | 0.43 | 1.00e+00 |
| negative_control | one_shell | Q1 | fixed_gn | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| negative_control | one_shell | Q1 | trust_lm | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| negative_control | one_shell | Q2 | direct | 5 | 0.99899 | 1.00043 | 1.00085 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| negative_control | one_shell | Q2 | fixed_gn | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| negative_control | one_shell | Q2 | trust_lm | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| negative_control | one_shell | QW | direct | 5 | 0.99899 | 1.00043 | 1.00085 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| negative_control | one_shell | QW | fixed_gn | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| negative_control | one_shell | QW | trust_lm | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | multishell_condopt | A0 | direct | 5 | 0.08257 | 0.08413 | 0.08195 | 1.0 | 0.0 | 1.07 | 1.11e+02 |
| rotated_ridge | multishell_condopt | A0 | fixed_gn | 5 | 0.08258 | 0.08406 | 0.08191 | 8.0 | 0.0 | 1.08 | 1.11e+02 |
| rotated_ridge | multishell_condopt | A0 | trust_lm | 5 | 0.08257 | 0.08413 | 0.08195 | 8.0 | 0.0 | 1.10 | 1.11e+02 |
| rotated_ridge | multishell_condopt | Q1 | direct | 5 | 0.08257 | 0.08413 | 0.08195 | 1.0 | 0.0 | 1.05 | 1.11e+02 |
| rotated_ridge | multishell_condopt | Q1 | fixed_gn | 5 | 0.08258 | 0.08406 | 0.08191 | 8.0 | 0.0 | 1.06 | 1.11e+02 |
| rotated_ridge | multishell_condopt | Q1 | trust_lm | 5 | 0.08257 | 0.08413 | 0.08195 | 8.0 | 0.0 | 1.10 | 1.11e+02 |
| rotated_ridge | multishell_condopt | Q2 | direct | 5 | 0.08257 | 0.08413 | 0.08195 | 1.0 | 0.0 | 1.01 | 1.11e+02 |
| rotated_ridge | multishell_condopt | Q2 | fixed_gn | 5 | 0.08261 | 0.08401 | 0.08188 | 8.0 | 0.0 | 1.07 | 1.11e+02 |
| rotated_ridge | multishell_condopt | Q2 | trust_lm | 5 | 0.08257 | 0.08413 | 0.08195 | 8.0 | 0.0 | 1.22 | 1.11e+02 |
| rotated_ridge | multishell_condopt | QW | direct | 5 | 0.08257 | 0.08413 | 0.08195 | 1.0 | 0.0 | 1.03 | 1.11e+02 |
| rotated_ridge | multishell_condopt | QW | fixed_gn | 5 | 0.08261 | 0.08401 | 0.08188 | 8.0 | 0.0 | 1.07 | 1.11e+02 |
| rotated_ridge | multishell_condopt | QW | trust_lm | 5 | 0.08257 | 0.08413 | 0.08195 | 8.0 | 0.0 | 1.11 | 1.11e+02 |
| rotated_ridge | multishell_fixed | A0 | direct | 5 | 0.08259 | 0.08405 | 0.08188 | 1.0 | 0.0 | 1.07 | 2.28e+02 |
| rotated_ridge | multishell_fixed | A0 | fixed_gn | 5 | 0.08259 | 0.08403 | 0.08186 | 8.0 | 0.0 | 1.08 | 2.28e+02 |
| rotated_ridge | multishell_fixed | A0 | trust_lm | 5 | 0.08259 | 0.08405 | 0.08188 | 8.0 | 0.0 | 1.16 | 2.28e+02 |
| rotated_ridge | multishell_fixed | Q1 | direct | 5 | 0.08259 | 0.08405 | 0.08188 | 1.0 | 0.0 | 1.12 | 2.28e+02 |
| rotated_ridge | multishell_fixed | Q1 | fixed_gn | 5 | 0.08259 | 0.08403 | 0.08186 | 8.0 | 0.0 | 1.11 | 2.28e+02 |
| rotated_ridge | multishell_fixed | Q1 | trust_lm | 5 | 0.08259 | 0.08405 | 0.08188 | 8.0 | 0.0 | 1.17 | 2.28e+02 |
| rotated_ridge | multishell_fixed | Q2 | direct | 5 | 0.08259 | 0.08405 | 0.08188 | 1.0 | 0.0 | 1.04 | 2.28e+02 |
| rotated_ridge | multishell_fixed | Q2 | fixed_gn | 5 | 0.08260 | 0.08401 | 0.08186 | 8.0 | 0.0 | 1.08 | 2.28e+02 |
| rotated_ridge | multishell_fixed | Q2 | trust_lm | 5 | 0.08259 | 0.08405 | 0.08188 | 8.0 | 0.0 | 1.10 | 2.28e+02 |
| rotated_ridge | multishell_fixed | QW | direct | 5 | 0.08259 | 0.08405 | 0.08188 | 1.0 | 0.0 | 1.02 | 2.28e+02 |
| rotated_ridge | multishell_fixed | QW | fixed_gn | 5 | 0.08260 | 0.08401 | 0.08186 | 8.0 | 0.0 | 1.10 | 2.28e+02 |
| rotated_ridge | multishell_fixed | QW | trust_lm | 5 | 0.08259 | 0.08405 | 0.08188 | 8.0 | 0.0 | 1.12 | 2.28e+02 |
| rotated_ridge | one_shell | A0 | direct | 5 | 0.08818 | 0.08970 | 0.08675 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| rotated_ridge | one_shell | A0 | fixed_gn | 5 | 0.08818 | 0.08970 | 0.08675 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| rotated_ridge | one_shell | A0 | trust_lm | 5 | 0.08818 | 0.08970 | 0.08675 | 8.0 | 0.0 | 0.43 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | direct | 5 | 0.08818 | 0.08970 | 0.08675 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | fixed_gn | 5 | 0.08818 | 0.08970 | 0.08675 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | trust_lm | 5 | 0.08818 | 0.08970 | 0.08675 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | direct | 5 | 0.08818 | 0.08970 | 0.08675 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | fixed_gn | 5 | 0.08818 | 0.08970 | 0.08675 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | trust_lm | 5 | 0.08818 | 0.08970 | 0.08675 | 8.0 | 0.0 | 0.46 | 1.00e+00 |
| rotated_ridge | one_shell | QW | direct | 5 | 0.08818 | 0.08970 | 0.08675 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| rotated_ridge | one_shell | QW | fixed_gn | 5 | 0.08818 | 0.08970 | 0.08675 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| rotated_ridge | one_shell | QW | trust_lm | 5 | 0.08818 | 0.08970 | 0.08675 | 8.0 | 0.0 | 0.44 | 1.00e+00 |
| smooth_additive | multishell_condopt | A0 | direct | 5 | 0.07477 | 0.07626 | 0.07552 | 1.0 | 0.0 | 1.07 | 1.11e+02 |
| smooth_additive | multishell_condopt | A0 | fixed_gn | 5 | 0.07478 | 0.07625 | 0.07553 | 8.0 | 0.0 | 1.09 | 1.11e+02 |
| smooth_additive | multishell_condopt | A0 | trust_lm | 5 | 0.07477 | 0.07626 | 0.07552 | 8.0 | 0.0 | 1.15 | 1.11e+02 |
| smooth_additive | multishell_condopt | Q1 | direct | 5 | 0.07477 | 0.07626 | 0.07552 | 1.0 | 0.0 | 1.04 | 1.11e+02 |
| smooth_additive | multishell_condopt | Q1 | fixed_gn | 5 | 0.07478 | 0.07625 | 0.07553 | 8.0 | 0.0 | 1.08 | 1.11e+02 |
| smooth_additive | multishell_condopt | Q1 | trust_lm | 5 | 0.07477 | 0.07626 | 0.07552 | 8.0 | 0.0 | 1.15 | 1.11e+02 |
| smooth_additive | multishell_condopt | Q2 | direct | 5 | 0.07477 | 0.07626 | 0.07552 | 1.0 | 0.0 | 1.02 | 1.11e+02 |
| smooth_additive | multishell_condopt | Q2 | fixed_gn | 5 | 0.07481 | 0.07623 | 0.07551 | 8.0 | 0.0 | 1.07 | 1.11e+02 |
| smooth_additive | multishell_condopt | Q2 | trust_lm | 5 | 0.07477 | 0.07626 | 0.07552 | 8.0 | 0.0 | 1.07 | 1.11e+02 |
| smooth_additive | multishell_condopt | QW | direct | 5 | 0.07477 | 0.07626 | 0.07552 | 1.0 | 0.0 | 1.02 | 1.11e+02 |
| smooth_additive | multishell_condopt | QW | fixed_gn | 5 | 0.07481 | 0.07623 | 0.07551 | 8.0 | 0.0 | 1.09 | 1.11e+02 |
| smooth_additive | multishell_condopt | QW | trust_lm | 5 | 0.07477 | 0.07626 | 0.07552 | 8.0 | 0.0 | 1.14 | 1.11e+02 |
| smooth_additive | multishell_fixed | A0 | direct | 5 | 0.07384 | 0.07535 | 0.07478 | 1.0 | 0.0 | 1.00 | 2.28e+02 |
| smooth_additive | multishell_fixed | A0 | fixed_gn | 5 | 0.07385 | 0.07534 | 0.07480 | 8.0 | 0.0 | 1.03 | 2.28e+02 |
| smooth_additive | multishell_fixed | A0 | trust_lm | 5 | 0.07384 | 0.07535 | 0.07478 | 8.0 | 0.0 | 1.07 | 2.28e+02 |
| smooth_additive | multishell_fixed | Q1 | direct | 5 | 0.07384 | 0.07535 | 0.07478 | 1.0 | 0.0 | 1.01 | 2.28e+02 |
| smooth_additive | multishell_fixed | Q1 | fixed_gn | 5 | 0.07385 | 0.07534 | 0.07480 | 8.0 | 0.0 | 1.06 | 2.28e+02 |
| smooth_additive | multishell_fixed | Q1 | trust_lm | 5 | 0.07384 | 0.07535 | 0.07478 | 8.0 | 0.0 | 1.08 | 2.28e+02 |
| smooth_additive | multishell_fixed | Q2 | direct | 5 | 0.07384 | 0.07535 | 0.07478 | 1.0 | 0.0 | 1.01 | 2.28e+02 |
| smooth_additive | multishell_fixed | Q2 | fixed_gn | 5 | 0.07385 | 0.07534 | 0.07478 | 8.0 | 0.0 | 1.05 | 2.28e+02 |
| smooth_additive | multishell_fixed | Q2 | trust_lm | 5 | 0.07384 | 0.07535 | 0.07478 | 8.0 | 0.0 | 1.06 | 2.28e+02 |
| smooth_additive | multishell_fixed | QW | direct | 5 | 0.07384 | 0.07535 | 0.07478 | 1.0 | 0.0 | 1.01 | 2.28e+02 |
| smooth_additive | multishell_fixed | QW | fixed_gn | 5 | 0.07385 | 0.07534 | 0.07478 | 8.0 | 0.0 | 1.06 | 2.28e+02 |
| smooth_additive | multishell_fixed | QW | trust_lm | 5 | 0.07384 | 0.07535 | 0.07478 | 8.0 | 0.0 | 1.13 | 2.28e+02 |
| smooth_additive | one_shell | A0 | direct | 5 | 0.11282 | 0.11264 | 0.11289 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| smooth_additive | one_shell | A0 | fixed_gn | 5 | 0.11282 | 0.11264 | 0.11289 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | A0 | trust_lm | 5 | 0.11282 | 0.11264 | 0.11289 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | direct | 5 | 0.11282 | 0.11264 | 0.11289 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | fixed_gn | 5 | 0.11282 | 0.11264 | 0.11289 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | trust_lm | 5 | 0.11282 | 0.11264 | 0.11289 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | direct | 5 | 0.11282 | 0.11264 | 0.11289 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | fixed_gn | 5 | 0.11282 | 0.11264 | 0.11289 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | trust_lm | 5 | 0.11282 | 0.11264 | 0.11289 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | QW | direct | 5 | 0.11282 | 0.11264 | 0.11289 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| smooth_additive | one_shell | QW | fixed_gn | 5 | 0.11282 | 0.11264 | 0.11289 | 8.0 | 0.0 | 0.39 | 1.00e+00 |
| smooth_additive | one_shell | QW | trust_lm | 5 | 0.11282 | 0.11264 | 0.11289 | 7.8 | 0.2 | 0.41 | 1.00e+00 |

## Required parity (spec §17): max |pred difference| < 1e-9

| pair | target | geometry | solver | seed | max abs diff | pass |
|---|---|---|---|---|---|---|
| A0/Q1 | affine | one_shell | direct | 0 | 1.332e-14 | PASS |
| A0/Q1 | affine | one_shell | direct | 1 | 9.770e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 2 | 9.326e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 3 | 6.106e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 4 | 1.188e-14 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 0 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 1 | 4.441e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 2 | 4.441e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 3 | 2.776e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 4 | 4.441e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 0 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 1 | 1.110e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 2 | 4.441e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 3 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 0 | 4.441e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 1 | 1.332e-15 | PASS |
| Q2/QW | affine | one_shell | direct | 2 | 8.882e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 3 | 1.332e-15 | PASS |
| Q2/QW | affine | one_shell | direct | 4 | 3.109e-15 | PASS |
| Q2/QW | affine | one_shell | fixed_gn | 0 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | fixed_gn | 1 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | fixed_gn | 2 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | fixed_gn | 3 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | fixed_gn | 4 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | trust_lm | 0 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | trust_lm | 1 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | trust_lm | 2 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | trust_lm | 3 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | trust_lm | 4 | 0.000e+00 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 0 | 6.617e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 1 | 3.508e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 2 | 8.971e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 3 | 7.949e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 4 | 5.684e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 0 | 2.220e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 1 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 2 | 6.661e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 3 | 2.665e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 4 | 1.776e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 0 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 1 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 2 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 3 | 6.661e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 4 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 0 | 1.101e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 1 | 1.248e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 2 | 1.497e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 3 | 6.350e-14 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 4 | 2.340e-13 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 0 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 1 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 2 | 8.882e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 3 | 1.166e-15 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 4 | 2.665e-15 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 0 | 0.000e+00 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 1 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 2 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 3 | 0.000e+00 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 4 | 0.000e+00 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 0 | 1.792e-13 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 1 | 6.084e-14 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 2 | 1.132e-13 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 3 | 1.350e-13 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 4 | 1.115e-13 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 0 | 1.443e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 1 | 8.882e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 2 | 2.665e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 3 | 6.661e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 4 | 2.220e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 0 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 1 | 8.882e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 2 | 2.776e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 3 | 2.220e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 4 | 8.882e-16 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 0 | 5.823e-14 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 1 | 1.016e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 2 | 1.070e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 3 | 3.331e-14 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 4 | 1.539e-13 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 0 | 4.219e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 1 | 5.662e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 2 | 8.438e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 3 | 1.998e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 4 | 7.550e-15 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 0 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 1 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 2 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 3 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 4 | 4.441e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 0 | 2.387e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 1 | 1.665e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 2 | 3.109e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 3 | 2.665e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 4 | 4.219e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 1 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 2 | 4.441e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 3 | 1.665e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 4 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 0 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 1 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 2 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 3 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 4 | 2.220e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 0 | 2.554e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 1 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 2 | 2.220e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 3 | 2.109e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 4 | 4.441e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 1 | 2.776e-17 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 2 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 3 | 2.776e-17 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 4 | 5.551e-17 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 1 | 2.220e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 2 | 0.000e+00 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 4 | 5.551e-17 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 0 | 5.551e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 1 | 4.929e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 2 | 7.117e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 3 | 1.482e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 4 | 4.430e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 0 | 1.332e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 1 | 1.110e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 2 | 6.661e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 3 | 4.441e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 4 | 1.110e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 0 | 8.327e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 1 | 6.661e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 2 | 8.882e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 3 | 1.110e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 4 | 6.661e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 0 | 2.565e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 1 | 2.109e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 2 | 7.788e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 3 | 2.559e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 4 | 8.349e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 0 | 5.551e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 1 | 4.441e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 2 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 3 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 4 | 1.776e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 0 | 9.992e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 1 | 6.661e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 2 | 2.220e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 3 | 8.882e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 4 | 6.661e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 0 | 2.998e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 1 | 2.146e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 2 | 4.619e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 3 | 1.765e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 4 | 5.340e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 0 | 2.179e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 1 | 9.992e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 2 | 1.665e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 3 | 1.027e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 4 | 1.332e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 0 | 1.388e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 1 | 1.082e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 2 | 1.665e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 3 | 1.554e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 4 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 0 | 7.194e-14 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 1 | 3.927e-14 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 2 | 1.648e-13 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 3 | 2.376e-14 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 4 | 1.081e-13 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 0 | 4.441e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 1 | 1.554e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 2 | 1.055e-14 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 3 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 4 | 3.553e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 0 | 1.082e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 1 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 2 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 3 | 2.220e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 4 | 1.332e-15 | PASS |
| A0/Q1 | interaction | one_shell | direct | 0 | 1.631e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 1 | 9.454e-17 | PASS |
| A0/Q1 | interaction | one_shell | direct | 2 | 1.475e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 3 | 1.631e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 4 | 1.162e-16 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 1 | 2.429e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 2 | 8.847e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 3 | 5.551e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 4 | 7.980e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 1 | 4.944e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 2 | 9.714e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 3 | 6.245e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 4 | 8.500e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 0 | 7.980e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 1 | 4.727e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 2 | 4.510e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 3 | 4.163e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 4 | 4.163e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 0 | 1.821e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 1 | 4.163e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 2 | 2.776e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 3 | 3.123e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 4 | 3.643e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 0 | 2.082e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 1 | 2.255e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 2 | 2.082e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 3 | 3.469e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 4 | 3.816e-17 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 0 | 2.803e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 1 | 9.749e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 2 | 2.297e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 3 | 4.295e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 4 | 2.054e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 0 | 1.284e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 1 | 1.405e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 2 | 5.551e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 3 | 1.447e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 4 | 9.576e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 0 | 1.402e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 1 | 6.523e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 2 | 9.714e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 3 | 2.498e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 4 | 7.433e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 0 | 3.664e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 1 | 4.233e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 2 | 1.090e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 3 | 1.818e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 4 | 8.230e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 0 | 2.491e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 1 | 9.437e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 2 | 9.506e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 3 | 1.171e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 4 | 7.078e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 0 | 1.013e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 1 | 9.853e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 2 | 3.473e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 3 | 5.690e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 4 | 1.013e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 0 | 6.828e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 1 | 5.385e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 2 | 1.066e-14 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 3 | 2.436e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 4 | 2.581e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 0 | 3.123e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 1 | 9.714e-16 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 2 | 1.726e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 3 | 4.940e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 4 | 1.277e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 0 | 4.177e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 1 | 5.912e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 2 | 3.934e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 3 | 9.104e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 4 | 1.471e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 0 | 1.314e-13 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 1 | 4.775e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 2 | 7.216e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 3 | 7.369e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 4 | 4.029e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 0 | 1.193e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 1 | 7.841e-16 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 2 | 2.609e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 3 | 5.759e-16 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 4 | 1.221e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 0 | 1.060e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 1 | 3.865e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 2 | 3.220e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 3 | 7.633e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 4 | 5.159e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 0 | 2.387e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 1 | 4.274e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 2 | 3.275e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 3 | 4.441e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 4 | 4.330e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 0 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 1 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 2 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 3 | 3.331e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 0 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 1 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 2 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 3 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 0 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 1 | 9.437e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 2 | 9.992e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 3 | 1.221e-15 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 4 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 0 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 1 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 2 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 4 | 2.776e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 0 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 1 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 2 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 4 | 5.551e-17 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 0 | 3.900e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 1 | 3.542e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 2 | 4.474e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 3 | 1.829e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 4 | 5.507e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 0 | 8.049e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 1 | 1.221e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 2 | 5.551e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 3 | 3.331e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 4 | 9.992e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 0 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 1 | 6.106e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 2 | 1.665e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 3 | 5.551e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 4 | 8.327e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 0 | 6.758e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 1 | 1.152e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 2 | 3.841e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 3 | 3.852e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 4 | 1.185e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 0 | 8.049e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 1 | 3.331e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 2 | 2.776e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 3 | 6.661e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 4 | 5.551e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 0 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 1 | 4.441e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 2 | 3.608e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 3 | 4.441e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 4 | 5.551e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 0 | 2.209e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 1 | 3.342e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 2 | 1.575e-13 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 3 | 2.454e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 4 | 5.540e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 0 | 7.772e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 1 | 8.882e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 2 | 2.887e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 3 | 1.110e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 4 | 2.887e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 0 | 5.551e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 1 | 1.221e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 2 | 3.331e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 3 | 5.551e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 4 | 7.772e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 0 | 2.276e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 1 | 6.972e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 2 | 9.814e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 3 | 2.826e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 4 | 5.251e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 0 | 9.437e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 1 | 3.997e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 2 | 5.551e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 3 | 6.661e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 4 | 1.776e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 0 | 1.610e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 1 | 1.554e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 2 | 8.882e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 3 | 1.610e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 4 | 3.220e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 0 | 7.216e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 1 | 1.665e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 2 | 4.885e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 3 | 2.220e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 4 | 3.456e-15 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 1 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 2 | 2.220e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 1 | 5.551e-17 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 2 | 0.000e+00 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 0 | 3.331e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 1 | 5.551e-17 | PASS |
| Q2/QW | multiscale | one_shell | direct | 2 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 3 | 1.318e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 1 | 5.551e-17 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 2 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 1 | 5.551e-17 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 2 | 2.220e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 4 | 5.551e-17 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 0 | 7.327e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 1 | 1.532e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 2 | 5.485e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 3 | 1.854e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 4 | 1.821e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 0 | 1.499e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 1 | 1.443e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 2 | 2.554e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 3 | 1.554e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 4 | 1.943e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 0 | 9.992e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 1 | 1.055e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 2 | 1.665e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 3 | 9.992e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 4 | 9.992e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 0 | 3.364e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 1 | 5.551e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 2 | 1.350e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 3 | 4.957e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 4 | 2.642e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 0 | 1.499e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 1 | 8.049e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 2 | 1.665e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 3 | 5.551e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 4 | 5.551e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 0 | 1.221e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 1 | 1.055e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 2 | 1.721e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 3 | 5.274e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 4 | 8.882e-16 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 0 | 1.266e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 1 | 6.495e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 2 | 8.094e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 3 | 2.270e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 4 | 6.317e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 0 | 1.110e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 1 | 5.551e-16 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 2 | 1.665e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 3 | 2.442e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 4 | 2.998e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 0 | 2.887e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 1 | 8.882e-16 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 2 | 1.221e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 3 | 1.332e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 4 | 2.887e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 0 | 2.187e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 1 | 8.826e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 2 | 8.660e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 3 | 2.692e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 4 | 5.640e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 0 | 2.442e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 1 | 7.772e-16 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 2 | 7.772e-16 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 3 | 8.882e-16 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 4 | 2.054e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 0 | 1.110e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 1 | 9.992e-16 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 2 | 2.776e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 3 | 6.106e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 4 | 1.971e-15 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 0 | 2.220e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 1 | 2.776e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 2 | 1.804e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 3 | 4.094e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 4 | 2.429e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 0 | 1.388e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 1 | 1.249e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 2 | 4.510e-17 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 3 | 1.665e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 4 | 2.168e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 0 | 1.527e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 1 | 1.665e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 2 | 6.592e-17 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 3 | 1.457e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 4 | 2.151e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 0 | 6.245e-17 | PASS |
| Q2/QW | negative_control | one_shell | direct | 1 | 1.527e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 2 | 5.551e-17 | PASS |
| Q2/QW | negative_control | one_shell | direct | 3 | 1.735e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 4 | 1.353e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 0 | 1.249e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 1 | 1.249e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 2 | 8.327e-17 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 3 | 1.527e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 4 | 3.643e-17 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 0 | 8.327e-17 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 1 | 1.180e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 2 | 1.457e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 3 | 1.041e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 4 | 6.418e-17 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 0 | 5.065e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 1 | 2.900e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 2 | 4.552e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 3 | 3.386e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 4 | 8.299e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 0 | 2.498e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 1 | 2.859e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 2 | 4.489e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 3 | 1.943e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 4 | 5.274e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 0 | 3.275e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 1 | 2.220e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 2 | 5.690e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 3 | 1.943e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 4 | 2.165e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 0 | 2.788e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 1 | 1.152e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 2 | 4.619e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 3 | 2.404e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 4 | 8.432e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 0 | 2.970e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 1 | 2.748e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 2 | 6.578e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 3 | 3.331e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 4 | 5.551e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 0 | 5.412e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 1 | 2.734e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 2 | 5.503e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 3 | 3.386e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 4 | 4.108e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 0 | 1.438e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 1 | 6.023e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 2 | 1.288e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 3 | 1.832e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 4 | 3.042e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 0 | 6.023e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 1 | 5.801e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 2 | 1.049e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 3 | 3.553e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 4 | 6.328e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 0 | 9.104e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 1 | 7.550e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 2 | 1.010e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 3 | 8.271e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 4 | 1.243e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 0 | 3.264e-13 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 1 | 9.492e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 2 | 6.417e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 3 | 1.013e-13 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 4 | 2.684e-13 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 0 | 3.067e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 1 | 3.483e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 2 | 6.384e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 3 | 4.441e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 4 | 5.163e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 0 | 9.076e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 1 | 8.438e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 2 | 1.665e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 3 | 1.305e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 4 | 1.676e-14 | PASS |

parity comparisons: 540, failures: 0


## Status counts

| status | count |
|---|---|
| ok | 1080 |

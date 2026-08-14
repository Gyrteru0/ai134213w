# Gate 1 aggregate

records: 1080  ok: 1080  rejected/error: 0


integrity: {'records': 1080, 'unique_cells': 1080, 'duplicate_cells': 0, 'run_ids_present': 1080, 'unique_run_ids': 1080}

seeds-per-group histogram: {5: 216}

config signature (kernel,n,dtype,n_train): {"('softtps0.1', 5, 'float64', 5000)": 1080}


## Test RMSE by configuration

| target | geometry | param | solver | seeds | train | val | test | acc | rej | wall s | max cond |
|---|---|---|---|---|---|---|---|---|---|---|---|
| affine | multishell_condopt | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.07 | 1.24e+02 |
| affine | multishell_condopt | A0 | fixed_gn | 5 | 0.00035 | 0.00037 | 0.00037 | 8.0 | 0.0 | 1.17 | 1.24e+02 |
| affine | multishell_condopt | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.14 | 1.24e+02 |
| affine | multishell_condopt | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.09 | 1.24e+02 |
| affine | multishell_condopt | Q1 | fixed_gn | 5 | 0.00035 | 0.00037 | 0.00037 | 8.0 | 0.0 | 1.15 | 1.24e+02 |
| affine | multishell_condopt | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.32 | 1.24e+02 |
| affine | multishell_condopt | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.12 | 1.24e+02 |
| affine | multishell_condopt | Q2 | fixed_gn | 5 | 0.00153 | 0.00157 | 0.00160 | 8.0 | 0.0 | 1.32 | 1.24e+02 |
| affine | multishell_condopt | Q2 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.23 | 1.24e+02 |
| affine | multishell_condopt | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.11 | 1.24e+02 |
| affine | multishell_condopt | QW | fixed_gn | 5 | 0.00153 | 0.00157 | 0.00160 | 8.0 | 0.0 | 1.15 | 1.24e+02 |
| affine | multishell_condopt | QW | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.15 | 1.24e+02 |
| affine | multishell_fixed | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.06 | 2.67e+02 |
| affine | multishell_fixed | A0 | fixed_gn | 5 | 0.00002 | 0.00002 | 0.00002 | 8.0 | 0.0 | 1.14 | 2.67e+02 |
| affine | multishell_fixed | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.14 | 2.67e+02 |
| affine | multishell_fixed | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.05 | 2.67e+02 |
| affine | multishell_fixed | Q1 | fixed_gn | 5 | 0.00002 | 0.00002 | 0.00002 | 8.0 | 0.0 | 1.07 | 2.67e+02 |
| affine | multishell_fixed | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.13 | 2.67e+02 |
| affine | multishell_fixed | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.13 | 2.67e+02 |
| affine | multishell_fixed | Q2 | fixed_gn | 5 | 0.00003 | 0.00004 | 0.00004 | 8.0 | 0.0 | 1.16 | 2.67e+02 |
| affine | multishell_fixed | Q2 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.14 | 2.67e+02 |
| affine | multishell_fixed | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.03 | 2.67e+02 |
| affine | multishell_fixed | QW | fixed_gn | 5 | 0.00003 | 0.00004 | 0.00004 | 8.0 | 0.0 | 1.14 | 2.67e+02 |
| affine | multishell_fixed | QW | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.19 | 2.67e+02 |
| affine | one_shell | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.63 | 1.00e+00 |
| affine | one_shell | A0 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| affine | one_shell | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 6.2 | 1.8 | 0.44 | 1.00e+00 |
| affine | one_shell | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.42 | 1.00e+00 |
| affine | one_shell | Q1 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| affine | one_shell | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.2 | 2.8 | 0.46 | 1.00e+00 |
| affine | one_shell | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| affine | one_shell | Q2 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| affine | one_shell | Q2 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.0 | 3.0 | 0.45 | 1.00e+00 |
| affine | one_shell | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| affine | one_shell | QW | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| affine | one_shell | QW | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.2 | 2.8 | 0.44 | 1.00e+00 |
| interaction | multishell_condopt | A0 | direct | 5 | 0.33174 | 0.33422 | 0.33613 | 1.0 | 0.0 | 1.02 | 1.24e+02 |
| interaction | multishell_condopt | A0 | fixed_gn | 5 | 0.33179 | 0.33406 | 0.33604 | 8.0 | 0.0 | 1.07 | 1.24e+02 |
| interaction | multishell_condopt | A0 | trust_lm | 5 | 0.33174 | 0.33422 | 0.33613 | 8.0 | 0.0 | 1.20 | 1.24e+02 |
| interaction | multishell_condopt | Q1 | direct | 5 | 0.33174 | 0.33422 | 0.33613 | 1.0 | 0.0 | 1.35 | 1.24e+02 |
| interaction | multishell_condopt | Q1 | fixed_gn | 5 | 0.33179 | 0.33406 | 0.33604 | 8.0 | 0.0 | 1.10 | 1.24e+02 |
| interaction | multishell_condopt | Q1 | trust_lm | 5 | 0.33174 | 0.33422 | 0.33613 | 8.0 | 0.0 | 1.08 | 1.24e+02 |
| interaction | multishell_condopt | Q2 | direct | 5 | 0.33174 | 0.33422 | 0.33613 | 1.0 | 0.0 | 1.02 | 1.24e+02 |
| interaction | multishell_condopt | Q2 | fixed_gn | 5 | 0.33192 | 0.33401 | 0.33595 | 8.0 | 0.0 | 1.06 | 1.24e+02 |
| interaction | multishell_condopt | Q2 | trust_lm | 5 | 0.33174 | 0.33421 | 0.33613 | 8.0 | 0.0 | 1.09 | 1.24e+02 |
| interaction | multishell_condopt | QW | direct | 5 | 0.33174 | 0.33422 | 0.33613 | 1.0 | 0.0 | 1.01 | 1.24e+02 |
| interaction | multishell_condopt | QW | fixed_gn | 5 | 0.33192 | 0.33401 | 0.33595 | 8.0 | 0.0 | 1.05 | 1.24e+02 |
| interaction | multishell_condopt | QW | trust_lm | 5 | 0.33174 | 0.33421 | 0.33613 | 8.0 | 0.0 | 1.07 | 1.24e+02 |
| interaction | multishell_fixed | A0 | direct | 5 | 0.33195 | 0.33421 | 0.33605 | 1.0 | 0.0 | 1.31 | 2.67e+02 |
| interaction | multishell_fixed | A0 | fixed_gn | 5 | 0.33195 | 0.33415 | 0.33602 | 8.0 | 0.0 | 1.33 | 2.67e+02 |
| interaction | multishell_fixed | A0 | trust_lm | 5 | 0.33195 | 0.33421 | 0.33605 | 8.0 | 0.0 | 1.09 | 2.67e+02 |
| interaction | multishell_fixed | Q1 | direct | 5 | 0.33195 | 0.33421 | 0.33605 | 1.0 | 0.0 | 1.05 | 2.67e+02 |
| interaction | multishell_fixed | Q1 | fixed_gn | 5 | 0.33195 | 0.33415 | 0.33602 | 8.0 | 0.0 | 1.07 | 2.67e+02 |
| interaction | multishell_fixed | Q1 | trust_lm | 5 | 0.33195 | 0.33421 | 0.33605 | 8.0 | 0.0 | 1.09 | 2.67e+02 |
| interaction | multishell_fixed | Q2 | direct | 5 | 0.33195 | 0.33421 | 0.33605 | 1.0 | 0.0 | 1.00 | 2.67e+02 |
| interaction | multishell_fixed | Q2 | fixed_gn | 5 | 0.33196 | 0.33410 | 0.33599 | 8.0 | 0.0 | 1.03 | 2.67e+02 |
| interaction | multishell_fixed | Q2 | trust_lm | 5 | 0.33195 | 0.33421 | 0.33605 | 8.0 | 0.0 | 1.06 | 2.67e+02 |
| interaction | multishell_fixed | QW | direct | 5 | 0.33195 | 0.33421 | 0.33605 | 1.0 | 0.0 | 1.00 | 2.67e+02 |
| interaction | multishell_fixed | QW | fixed_gn | 5 | 0.33196 | 0.33410 | 0.33599 | 8.0 | 0.0 | 1.05 | 2.67e+02 |
| interaction | multishell_fixed | QW | trust_lm | 5 | 0.33195 | 0.33421 | 0.33605 | 8.0 | 0.0 | 1.11 | 2.67e+02 |
| interaction | one_shell | A0 | direct | 5 | 0.33297 | 0.33336 | 0.33525 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| interaction | one_shell | A0 | fixed_gn | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | A0 | trust_lm | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| interaction | one_shell | Q1 | direct | 5 | 0.33297 | 0.33336 | 0.33525 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | Q1 | fixed_gn | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| interaction | one_shell | Q1 | trust_lm | 5 | 0.33297 | 0.33336 | 0.33525 | 7.6 | 0.4 | 0.41 | 1.00e+00 |
| interaction | one_shell | Q2 | direct | 5 | 0.33297 | 0.33336 | 0.33525 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| interaction | one_shell | Q2 | fixed_gn | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | Q2 | trust_lm | 5 | 0.33297 | 0.33336 | 0.33525 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| interaction | one_shell | QW | direct | 5 | 0.33297 | 0.33336 | 0.33525 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| interaction | one_shell | QW | fixed_gn | 5 | 0.33297 | 0.33336 | 0.33525 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | QW | trust_lm | 5 | 0.33297 | 0.33336 | 0.33525 | 7.8 | 0.2 | 0.42 | 1.00e+00 |
| multiscale | multishell_condopt | A0 | direct | 5 | 0.19667 | 0.19760 | 0.19743 | 1.0 | 0.0 | 1.01 | 1.24e+02 |
| multiscale | multishell_condopt | A0 | fixed_gn | 5 | 0.19669 | 0.19753 | 0.19734 | 8.0 | 0.0 | 1.05 | 1.24e+02 |
| multiscale | multishell_condopt | A0 | trust_lm | 5 | 0.19667 | 0.19760 | 0.19743 | 8.0 | 0.0 | 1.10 | 1.24e+02 |
| multiscale | multishell_condopt | Q1 | direct | 5 | 0.19667 | 0.19760 | 0.19743 | 1.0 | 0.0 | 1.06 | 1.24e+02 |
| multiscale | multishell_condopt | Q1 | fixed_gn | 5 | 0.19669 | 0.19753 | 0.19734 | 8.0 | 0.0 | 1.08 | 1.24e+02 |
| multiscale | multishell_condopt | Q1 | trust_lm | 5 | 0.19667 | 0.19760 | 0.19743 | 8.0 | 0.0 | 1.12 | 1.24e+02 |
| multiscale | multishell_condopt | Q2 | direct | 5 | 0.19667 | 0.19760 | 0.19743 | 1.0 | 0.0 | 1.05 | 1.24e+02 |
| multiscale | multishell_condopt | Q2 | fixed_gn | 5 | 0.19687 | 0.19765 | 0.19733 | 8.0 | 0.0 | 1.08 | 1.24e+02 |
| multiscale | multishell_condopt | Q2 | trust_lm | 5 | 0.19667 | 0.19760 | 0.19742 | 8.0 | 0.0 | 1.10 | 1.24e+02 |
| multiscale | multishell_condopt | QW | direct | 5 | 0.19667 | 0.19760 | 0.19743 | 1.0 | 0.0 | 1.01 | 1.24e+02 |
| multiscale | multishell_condopt | QW | fixed_gn | 5 | 0.19687 | 0.19765 | 0.19733 | 8.0 | 0.0 | 1.08 | 1.24e+02 |
| multiscale | multishell_condopt | QW | trust_lm | 5 | 0.19667 | 0.19760 | 0.19742 | 8.0 | 0.0 | 1.06 | 1.24e+02 |
| multiscale | multishell_fixed | A0 | direct | 5 | 0.19388 | 0.19486 | 0.19453 | 1.0 | 0.0 | 1.00 | 2.67e+02 |
| multiscale | multishell_fixed | A0 | fixed_gn | 5 | 0.19388 | 0.19483 | 0.19452 | 8.0 | 0.0 | 1.06 | 2.67e+02 |
| multiscale | multishell_fixed | A0 | trust_lm | 5 | 0.19388 | 0.19486 | 0.19453 | 8.0 | 0.0 | 1.09 | 2.67e+02 |
| multiscale | multishell_fixed | Q1 | direct | 5 | 0.19388 | 0.19486 | 0.19453 | 1.0 | 0.0 | 1.01 | 2.67e+02 |
| multiscale | multishell_fixed | Q1 | fixed_gn | 5 | 0.19388 | 0.19483 | 0.19452 | 8.0 | 0.0 | 1.07 | 2.67e+02 |
| multiscale | multishell_fixed | Q1 | trust_lm | 5 | 0.19388 | 0.19486 | 0.19453 | 8.0 | 0.0 | 1.08 | 2.67e+02 |
| multiscale | multishell_fixed | Q2 | direct | 5 | 0.19388 | 0.19486 | 0.19453 | 1.0 | 0.0 | 0.99 | 2.67e+02 |
| multiscale | multishell_fixed | Q2 | fixed_gn | 5 | 0.19388 | 0.19476 | 0.19448 | 8.0 | 0.0 | 1.04 | 2.67e+02 |
| multiscale | multishell_fixed | Q2 | trust_lm | 5 | 0.19388 | 0.19486 | 0.19453 | 8.0 | 0.0 | 1.10 | 2.67e+02 |
| multiscale | multishell_fixed | QW | direct | 5 | 0.19388 | 0.19486 | 0.19453 | 1.0 | 0.0 | 1.02 | 2.67e+02 |
| multiscale | multishell_fixed | QW | fixed_gn | 5 | 0.19388 | 0.19476 | 0.19448 | 8.0 | 0.0 | 1.03 | 2.67e+02 |
| multiscale | multishell_fixed | QW | trust_lm | 5 | 0.19388 | 0.19486 | 0.19453 | 8.0 | 0.0 | 1.07 | 2.67e+02 |
| multiscale | one_shell | A0 | direct | 5 | 0.20044 | 0.20020 | 0.19949 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| multiscale | one_shell | A0 | fixed_gn | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| multiscale | one_shell | A0 | trust_lm | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.44 | 1.00e+00 |
| multiscale | one_shell | Q1 | direct | 5 | 0.20044 | 0.20020 | 0.19949 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| multiscale | one_shell | Q1 | fixed_gn | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| multiscale | one_shell | Q1 | trust_lm | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| multiscale | one_shell | Q2 | direct | 5 | 0.20044 | 0.20020 | 0.19949 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| multiscale | one_shell | Q2 | fixed_gn | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.39 | 1.00e+00 |
| multiscale | one_shell | Q2 | trust_lm | 5 | 0.20044 | 0.20020 | 0.19949 | 7.8 | 0.2 | 0.40 | 1.00e+00 |
| multiscale | one_shell | QW | direct | 5 | 0.20044 | 0.20020 | 0.19949 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| multiscale | one_shell | QW | fixed_gn | 5 | 0.20044 | 0.20020 | 0.19949 | 8.0 | 0.0 | 0.39 | 1.00e+00 |
| multiscale | one_shell | QW | trust_lm | 5 | 0.20044 | 0.20020 | 0.19949 | 7.8 | 0.2 | 0.40 | 1.00e+00 |
| negative_control | multishell_condopt | A0 | direct | 5 | 0.99526 | 1.00395 | 1.00415 | 1.0 | 0.0 | 1.01 | 1.24e+02 |
| negative_control | multishell_condopt | A0 | fixed_gn | 5 | 0.99535 | 1.00362 | 1.00403 | 8.0 | 0.0 | 1.09 | 1.24e+02 |
| negative_control | multishell_condopt | A0 | trust_lm | 5 | 0.99526 | 1.00395 | 1.00415 | 8.0 | 0.0 | 1.09 | 1.24e+02 |
| negative_control | multishell_condopt | Q1 | direct | 5 | 0.99526 | 1.00395 | 1.00415 | 1.0 | 0.0 | 1.02 | 1.24e+02 |
| negative_control | multishell_condopt | Q1 | fixed_gn | 5 | 0.99535 | 1.00362 | 1.00403 | 8.0 | 0.0 | 1.07 | 1.24e+02 |
| negative_control | multishell_condopt | Q1 | trust_lm | 5 | 0.99526 | 1.00395 | 1.00415 | 8.0 | 0.0 | 1.10 | 1.24e+02 |
| negative_control | multishell_condopt | Q2 | direct | 5 | 0.99526 | 1.00395 | 1.00415 | 1.0 | 0.0 | 1.05 | 1.24e+02 |
| negative_control | multishell_condopt | Q2 | fixed_gn | 5 | 0.99564 | 1.00339 | 1.00374 | 8.0 | 0.0 | 1.06 | 1.24e+02 |
| negative_control | multishell_condopt | Q2 | trust_lm | 5 | 0.99526 | 1.00393 | 1.00414 | 8.0 | 0.0 | 1.06 | 1.24e+02 |
| negative_control | multishell_condopt | QW | direct | 5 | 0.99526 | 1.00395 | 1.00415 | 1.0 | 0.0 | 0.99 | 1.24e+02 |
| negative_control | multishell_condopt | QW | fixed_gn | 5 | 0.99564 | 1.00339 | 1.00374 | 8.0 | 0.0 | 1.04 | 1.24e+02 |
| negative_control | multishell_condopt | QW | trust_lm | 5 | 0.99526 | 1.00393 | 1.00414 | 8.0 | 0.0 | 1.05 | 1.24e+02 |
| negative_control | multishell_fixed | A0 | direct | 5 | 0.99517 | 1.00429 | 1.00418 | 1.0 | 0.0 | 1.03 | 2.67e+02 |
| negative_control | multishell_fixed | A0 | fixed_gn | 5 | 0.99517 | 1.00417 | 1.00415 | 8.0 | 0.0 | 1.04 | 2.67e+02 |
| negative_control | multishell_fixed | A0 | trust_lm | 5 | 0.99517 | 1.00429 | 1.00418 | 8.0 | 0.0 | 1.07 | 2.67e+02 |
| negative_control | multishell_fixed | Q1 | direct | 5 | 0.99517 | 1.00429 | 1.00418 | 1.0 | 0.0 | 1.01 | 2.67e+02 |
| negative_control | multishell_fixed | Q1 | fixed_gn | 5 | 0.99517 | 1.00417 | 1.00415 | 8.0 | 0.0 | 1.04 | 2.67e+02 |
| negative_control | multishell_fixed | Q1 | trust_lm | 5 | 0.99517 | 1.00429 | 1.00418 | 8.0 | 0.0 | 1.08 | 2.67e+02 |
| negative_control | multishell_fixed | Q2 | direct | 5 | 0.99517 | 1.00429 | 1.00418 | 1.0 | 0.0 | 0.99 | 2.67e+02 |
| negative_control | multishell_fixed | Q2 | fixed_gn | 5 | 0.99520 | 1.00400 | 1.00411 | 8.0 | 0.0 | 1.05 | 2.67e+02 |
| negative_control | multishell_fixed | Q2 | trust_lm | 5 | 0.99517 | 1.00429 | 1.00418 | 8.0 | 0.0 | 1.07 | 2.67e+02 |
| negative_control | multishell_fixed | QW | direct | 5 | 0.99517 | 1.00429 | 1.00418 | 1.0 | 0.0 | 1.00 | 2.67e+02 |
| negative_control | multishell_fixed | QW | fixed_gn | 5 | 0.99520 | 1.00400 | 1.00411 | 8.0 | 0.0 | 1.04 | 2.67e+02 |
| negative_control | multishell_fixed | QW | trust_lm | 5 | 0.99517 | 1.00429 | 1.00418 | 8.0 | 0.0 | 1.08 | 2.67e+02 |
| negative_control | one_shell | A0 | direct | 5 | 0.99899 | 1.00043 | 1.00085 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| negative_control | one_shell | A0 | fixed_gn | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| negative_control | one_shell | A0 | trust_lm | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| negative_control | one_shell | Q1 | direct | 5 | 0.99899 | 1.00043 | 1.00085 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| negative_control | one_shell | Q1 | fixed_gn | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| negative_control | one_shell | Q1 | trust_lm | 5 | 0.99899 | 1.00043 | 1.00085 | 7.8 | 0.2 | 0.42 | 1.00e+00 |
| negative_control | one_shell | Q2 | direct | 5 | 0.99899 | 1.00043 | 1.00085 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| negative_control | one_shell | Q2 | fixed_gn | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| negative_control | one_shell | Q2 | trust_lm | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| negative_control | one_shell | QW | direct | 5 | 0.99899 | 1.00043 | 1.00085 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| negative_control | one_shell | QW | fixed_gn | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| negative_control | one_shell | QW | trust_lm | 5 | 0.99899 | 1.00043 | 1.00085 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | multishell_condopt | A0 | direct | 5 | 0.08257 | 0.08413 | 0.08195 | 1.0 | 0.0 | 1.01 | 1.24e+02 |
| rotated_ridge | multishell_condopt | A0 | fixed_gn | 5 | 0.08258 | 0.08406 | 0.08191 | 8.0 | 0.0 | 1.04 | 1.24e+02 |
| rotated_ridge | multishell_condopt | A0 | trust_lm | 5 | 0.08257 | 0.08413 | 0.08195 | 8.0 | 0.0 | 1.06 | 1.24e+02 |
| rotated_ridge | multishell_condopt | Q1 | direct | 5 | 0.08257 | 0.08413 | 0.08195 | 1.0 | 0.0 | 1.01 | 1.24e+02 |
| rotated_ridge | multishell_condopt | Q1 | fixed_gn | 5 | 0.08258 | 0.08406 | 0.08191 | 8.0 | 0.0 | 1.04 | 1.24e+02 |
| rotated_ridge | multishell_condopt | Q1 | trust_lm | 5 | 0.08257 | 0.08413 | 0.08195 | 8.0 | 0.0 | 1.08 | 1.24e+02 |
| rotated_ridge | multishell_condopt | Q2 | direct | 5 | 0.08257 | 0.08413 | 0.08195 | 1.0 | 0.0 | 1.03 | 1.24e+02 |
| rotated_ridge | multishell_condopt | Q2 | fixed_gn | 5 | 0.08261 | 0.08401 | 0.08187 | 8.0 | 0.0 | 1.09 | 1.24e+02 |
| rotated_ridge | multishell_condopt | Q2 | trust_lm | 5 | 0.08257 | 0.08413 | 0.08195 | 8.0 | 0.0 | 1.08 | 1.24e+02 |
| rotated_ridge | multishell_condopt | QW | direct | 5 | 0.08257 | 0.08413 | 0.08195 | 1.0 | 0.0 | 1.02 | 1.24e+02 |
| rotated_ridge | multishell_condopt | QW | fixed_gn | 5 | 0.08261 | 0.08401 | 0.08187 | 8.0 | 0.0 | 1.03 | 1.24e+02 |
| rotated_ridge | multishell_condopt | QW | trust_lm | 5 | 0.08257 | 0.08413 | 0.08195 | 8.0 | 0.0 | 1.07 | 1.24e+02 |
| rotated_ridge | multishell_fixed | A0 | direct | 5 | 0.08259 | 0.08405 | 0.08188 | 1.0 | 0.0 | 1.01 | 2.67e+02 |
| rotated_ridge | multishell_fixed | A0 | fixed_gn | 5 | 0.08259 | 0.08403 | 0.08186 | 8.0 | 0.0 | 1.07 | 2.67e+02 |
| rotated_ridge | multishell_fixed | A0 | trust_lm | 5 | 0.08259 | 0.08405 | 0.08188 | 8.0 | 0.0 | 1.06 | 2.67e+02 |
| rotated_ridge | multishell_fixed | Q1 | direct | 5 | 0.08259 | 0.08405 | 0.08188 | 1.0 | 0.0 | 1.00 | 2.67e+02 |
| rotated_ridge | multishell_fixed | Q1 | fixed_gn | 5 | 0.08259 | 0.08403 | 0.08186 | 8.0 | 0.0 | 1.04 | 2.67e+02 |
| rotated_ridge | multishell_fixed | Q1 | trust_lm | 5 | 0.08259 | 0.08405 | 0.08188 | 8.0 | 0.0 | 1.06 | 2.67e+02 |
| rotated_ridge | multishell_fixed | Q2 | direct | 5 | 0.08259 | 0.08405 | 0.08188 | 1.0 | 0.0 | 1.01 | 2.67e+02 |
| rotated_ridge | multishell_fixed | Q2 | fixed_gn | 5 | 0.08259 | 0.08401 | 0.08185 | 8.0 | 0.0 | 1.06 | 2.67e+02 |
| rotated_ridge | multishell_fixed | Q2 | trust_lm | 5 | 0.08259 | 0.08405 | 0.08188 | 8.0 | 0.0 | 1.15 | 2.67e+02 |
| rotated_ridge | multishell_fixed | QW | direct | 5 | 0.08259 | 0.08405 | 0.08188 | 1.0 | 0.0 | 1.05 | 2.67e+02 |
| rotated_ridge | multishell_fixed | QW | fixed_gn | 5 | 0.08259 | 0.08401 | 0.08185 | 8.0 | 0.0 | 1.06 | 2.67e+02 |
| rotated_ridge | multishell_fixed | QW | trust_lm | 5 | 0.08259 | 0.08405 | 0.08188 | 8.0 | 0.0 | 1.08 | 2.67e+02 |
| rotated_ridge | one_shell | A0 | direct | 5 | 0.08815 | 0.08967 | 0.08673 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| rotated_ridge | one_shell | A0 | fixed_gn | 5 | 0.08815 | 0.08967 | 0.08673 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| rotated_ridge | one_shell | A0 | trust_lm | 5 | 0.08815 | 0.08967 | 0.08673 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | direct | 5 | 0.08815 | 0.08967 | 0.08673 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | fixed_gn | 5 | 0.08815 | 0.08967 | 0.08673 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | trust_lm | 5 | 0.08815 | 0.08967 | 0.08673 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | direct | 5 | 0.08815 | 0.08967 | 0.08673 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | fixed_gn | 5 | 0.08815 | 0.08967 | 0.08673 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | trust_lm | 5 | 0.08815 | 0.08967 | 0.08673 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| rotated_ridge | one_shell | QW | direct | 5 | 0.08815 | 0.08967 | 0.08673 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| rotated_ridge | one_shell | QW | fixed_gn | 5 | 0.08815 | 0.08967 | 0.08673 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| rotated_ridge | one_shell | QW | trust_lm | 5 | 0.08815 | 0.08967 | 0.08673 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| smooth_additive | multishell_condopt | A0 | direct | 5 | 0.07437 | 0.07588 | 0.07514 | 1.0 | 0.0 | 1.01 | 1.24e+02 |
| smooth_additive | multishell_condopt | A0 | fixed_gn | 5 | 0.07439 | 0.07587 | 0.07515 | 8.0 | 0.0 | 1.09 | 1.24e+02 |
| smooth_additive | multishell_condopt | A0 | trust_lm | 5 | 0.07437 | 0.07588 | 0.07514 | 8.0 | 0.0 | 1.11 | 1.24e+02 |
| smooth_additive | multishell_condopt | Q1 | direct | 5 | 0.07437 | 0.07588 | 0.07514 | 1.0 | 0.0 | 1.00 | 1.24e+02 |
| smooth_additive | multishell_condopt | Q1 | fixed_gn | 5 | 0.07439 | 0.07587 | 0.07515 | 8.0 | 0.0 | 1.05 | 1.24e+02 |
| smooth_additive | multishell_condopt | Q1 | trust_lm | 5 | 0.07437 | 0.07588 | 0.07514 | 8.0 | 0.0 | 1.11 | 1.24e+02 |
| smooth_additive | multishell_condopt | Q2 | direct | 5 | 0.07437 | 0.07588 | 0.07514 | 1.0 | 0.0 | 1.01 | 1.24e+02 |
| smooth_additive | multishell_condopt | Q2 | fixed_gn | 5 | 0.07441 | 0.07584 | 0.07513 | 8.0 | 0.0 | 1.03 | 1.24e+02 |
| smooth_additive | multishell_condopt | Q2 | trust_lm | 5 | 0.07437 | 0.07588 | 0.07514 | 8.0 | 0.0 | 1.07 | 1.24e+02 |
| smooth_additive | multishell_condopt | QW | direct | 5 | 0.07437 | 0.07588 | 0.07514 | 1.0 | 0.0 | 1.07 | 1.24e+02 |
| smooth_additive | multishell_condopt | QW | fixed_gn | 5 | 0.07441 | 0.07584 | 0.07513 | 8.0 | 0.0 | 1.06 | 1.24e+02 |
| smooth_additive | multishell_condopt | QW | trust_lm | 5 | 0.07437 | 0.07588 | 0.07514 | 8.0 | 0.0 | 1.09 | 1.24e+02 |
| smooth_additive | multishell_fixed | A0 | direct | 5 | 0.07349 | 0.07500 | 0.07443 | 1.0 | 0.0 | 1.09 | 2.67e+02 |
| smooth_additive | multishell_fixed | A0 | fixed_gn | 5 | 0.07350 | 0.07499 | 0.07445 | 8.0 | 0.0 | 1.10 | 2.67e+02 |
| smooth_additive | multishell_fixed | A0 | trust_lm | 5 | 0.07349 | 0.07500 | 0.07443 | 8.0 | 0.0 | 1.14 | 2.67e+02 |
| smooth_additive | multishell_fixed | Q1 | direct | 5 | 0.07349 | 0.07500 | 0.07443 | 1.0 | 0.0 | 1.03 | 2.67e+02 |
| smooth_additive | multishell_fixed | Q1 | fixed_gn | 5 | 0.07350 | 0.07499 | 0.07445 | 8.0 | 0.0 | 1.08 | 2.67e+02 |
| smooth_additive | multishell_fixed | Q1 | trust_lm | 5 | 0.07349 | 0.07500 | 0.07443 | 8.0 | 0.0 | 1.09 | 2.67e+02 |
| smooth_additive | multishell_fixed | Q2 | direct | 5 | 0.07349 | 0.07500 | 0.07443 | 1.0 | 0.0 | 1.08 | 2.67e+02 |
| smooth_additive | multishell_fixed | Q2 | fixed_gn | 5 | 0.07350 | 0.07499 | 0.07443 | 8.0 | 0.0 | 1.08 | 2.67e+02 |
| smooth_additive | multishell_fixed | Q2 | trust_lm | 5 | 0.07349 | 0.07500 | 0.07443 | 8.0 | 0.0 | 1.11 | 2.67e+02 |
| smooth_additive | multishell_fixed | QW | direct | 5 | 0.07349 | 0.07500 | 0.07443 | 1.0 | 0.0 | 1.03 | 2.67e+02 |
| smooth_additive | multishell_fixed | QW | fixed_gn | 5 | 0.07350 | 0.07499 | 0.07443 | 8.0 | 0.0 | 1.05 | 2.67e+02 |
| smooth_additive | multishell_fixed | QW | trust_lm | 5 | 0.07349 | 0.07500 | 0.07443 | 8.0 | 0.0 | 1.07 | 2.67e+02 |
| smooth_additive | one_shell | A0 | direct | 5 | 0.11272 | 0.11255 | 0.11278 | 1.0 | 0.0 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | A0 | fixed_gn | 5 | 0.11272 | 0.11255 | 0.11278 | 8.0 | 0.0 | 0.44 | 1.00e+00 |
| smooth_additive | one_shell | A0 | trust_lm | 5 | 0.11272 | 0.11255 | 0.11278 | 7.8 | 0.2 | 0.45 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | direct | 5 | 0.11272 | 0.11255 | 0.11278 | 1.0 | 0.0 | 0.42 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | fixed_gn | 5 | 0.11272 | 0.11255 | 0.11278 | 8.0 | 0.0 | 0.46 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | trust_lm | 5 | 0.11272 | 0.11255 | 0.11278 | 7.8 | 0.2 | 0.44 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | direct | 5 | 0.11272 | 0.11255 | 0.11278 | 1.0 | 0.0 | 0.45 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | fixed_gn | 5 | 0.11272 | 0.11255 | 0.11278 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | trust_lm | 5 | 0.11272 | 0.11255 | 0.11278 | 7.6 | 0.4 | 0.45 | 1.00e+00 |
| smooth_additive | one_shell | QW | direct | 5 | 0.11272 | 0.11255 | 0.11278 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| smooth_additive | one_shell | QW | fixed_gn | 5 | 0.11272 | 0.11255 | 0.11278 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | QW | trust_lm | 5 | 0.11272 | 0.11255 | 0.11278 | 7.8 | 0.2 | 0.44 | 1.00e+00 |

## Required parity (spec §17): max |pred difference| < 1e-9

| pair | target | geometry | solver | seed | max abs diff | pass |
|---|---|---|---|---|---|---|
| A0/Q1 | affine | one_shell | direct | 0 | 5.329e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 1 | 1.243e-14 | PASS |
| A0/Q1 | affine | one_shell | direct | 2 | 4.552e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 3 | 7.550e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 4 | 5.135e-15 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 0 | 5.551e-17 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 1 | 4.441e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 2 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 3 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 4 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 0 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 1 | 4.441e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 2 | 2.776e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 3 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 4 | 2.220e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 0 | 1.776e-15 | PASS |
| Q2/QW | affine | one_shell | direct | 1 | 1.332e-15 | PASS |
| Q2/QW | affine | one_shell | direct | 2 | 6.661e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 3 | 3.331e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 4 | 8.882e-16 | PASS |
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
| A0/Q1 | affine | multishell_fixed | direct | 0 | 4.508e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 1 | 8.615e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 2 | 1.337e-13 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 3 | 6.262e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 4 | 1.079e-13 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 0 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 1 | 2.498e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 2 | 1.332e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 3 | 1.110e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 4 | 2.665e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 0 | 8.882e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 1 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 2 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 3 | 6.661e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 4 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 0 | 1.683e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 1 | 3.098e-14 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 2 | 6.972e-14 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 3 | 8.418e-14 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 4 | 1.652e-13 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 0 | 6.661e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 1 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 2 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 3 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 4 | 8.882e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 0 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 1 | 1.110e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 2 | 2.776e-17 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 3 | 2.776e-17 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 4 | 5.551e-17 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 0 | 1.472e-13 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 1 | 1.319e-13 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 2 | 7.017e-14 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 3 | 1.025e-13 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 4 | 1.243e-13 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 0 | 1.332e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 1 | 1.332e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 2 | 1.110e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 3 | 2.054e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 4 | 3.553e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 0 | 6.661e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 1 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 2 | 2.220e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 3 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 4 | 8.882e-16 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 0 | 4.405e-14 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 1 | 7.749e-14 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 2 | 3.548e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 3 | 7.683e-14 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 4 | 6.883e-14 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 0 | 3.109e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 1 | 3.109e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 2 | 1.199e-14 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 3 | 3.997e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 4 | 2.665e-15 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 0 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 1 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 2 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 3 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 4 | 4.441e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 0 | 1.066e-14 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 1 | 2.665e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 2 | 2.554e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 3 | 3.997e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 4 | 5.052e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 0 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 1 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 2 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 3 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 0 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 1 | 1.110e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 2 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 3 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 4 | 3.331e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 0 | 8.604e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 1 | 1.027e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 2 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 3 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 4 | 2.998e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 0 | 2.220e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 1 | 2.776e-17 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 2 | 5.551e-17 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 4 | 0.000e+00 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 1 | 0.000e+00 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 2 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 0 | 2.220e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 1 | 2.487e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 2 | 4.524e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 3 | 3.153e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 4 | 8.105e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 0 | 1.443e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 1 | 1.110e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 2 | 1.110e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 3 | 7.772e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 4 | 3.220e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 0 | 6.661e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 1 | 8.882e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 2 | 6.661e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 3 | 1.221e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 4 | 5.551e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 0 | 2.309e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 1 | 1.510e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 2 | 8.021e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 3 | 1.665e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 4 | 3.908e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 0 | 1.221e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 1 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 2 | 2.887e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 3 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 4 | 8.882e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 0 | 1.471e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 1 | 8.882e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 2 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 3 | 6.661e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 4 | 1.332e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 0 | 3.220e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 1 | 1.787e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 2 | 3.753e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 3 | 3.619e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 4 | 4.685e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 0 | 2.789e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 1 | 6.106e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 2 | 8.882e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 3 | 1.887e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 4 | 2.109e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 0 | 1.443e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 1 | 8.882e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 2 | 2.665e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 3 | 1.943e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 4 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 0 | 2.448e-14 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 1 | 4.577e-14 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 2 | 2.531e-14 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 3 | 3.453e-14 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 4 | 1.392e-13 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 0 | 2.248e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 1 | 1.554e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 2 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 3 | 9.992e-16 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 4 | 2.665e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 0 | 1.471e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 1 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 2 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 3 | 8.882e-16 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 4 | 2.220e-15 | PASS |
| A0/Q1 | interaction | one_shell | direct | 0 | 1.804e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 1 | 7.980e-17 | PASS |
| A0/Q1 | interaction | one_shell | direct | 2 | 2.004e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 3 | 1.769e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 4 | 1.665e-16 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 0 | 1.041e-16 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 1 | 1.175e-16 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 2 | 3.469e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 3 | 4.163e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 4 | 9.021e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 0 | 1.145e-16 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 1 | 1.028e-16 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 2 | 5.204e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 3 | 1.713e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 4 | 9.021e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 0 | 5.551e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 1 | 1.388e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 2 | 3.816e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 3 | 5.725e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 4 | 2.776e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 0 | 1.735e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 1 | 2.645e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 2 | 5.204e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 3 | 3.469e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 4 | 5.204e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 0 | 2.082e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 1 | 2.776e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 2 | 6.245e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 3 | 3.469e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 4 | 3.816e-17 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 0 | 1.880e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 1 | 1.138e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 2 | 3.358e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 3 | 8.726e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 4 | 8.431e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 0 | 3.678e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 1 | 7.008e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 2 | 4.025e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 3 | 1.790e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 4 | 5.967e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 0 | 5.274e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 1 | 1.004e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 2 | 1.096e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 3 | 1.235e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 4 | 7.338e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 0 | 1.191e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 1 | 1.481e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 2 | 1.703e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 3 | 3.042e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 4 | 8.278e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 0 | 2.116e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 1 | 5.169e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 2 | 1.166e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 3 | 1.135e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 4 | 1.700e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 0 | 2.109e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 1 | 9.437e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 2 | 4.552e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 3 | 1.478e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 4 | 1.027e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 0 | 7.438e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 1 | 3.941e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 2 | 7.452e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 3 | 6.883e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 4 | 4.413e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 0 | 4.774e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 1 | 1.860e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 2 | 1.457e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 3 | 2.554e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 4 | 2.012e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 0 | 9.159e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 1 | 2.609e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 2 | 4.052e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 3 | 4.718e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 4 | 4.052e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 0 | 6.264e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 1 | 2.048e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 2 | 1.209e-13 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 3 | 6.339e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 4 | 3.447e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 0 | 1.582e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 1 | 7.633e-16 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 2 | 1.055e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 3 | 9.159e-16 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 4 | 1.305e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 0 | 7.647e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 1 | 4.621e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 2 | 3.345e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 3 | 1.037e-14 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 4 | 1.835e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 0 | 2.887e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 1 | 6.883e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 2 | 3.886e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 3 | 3.331e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 4 | 3.331e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 1 | 3.331e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 2 | 1.388e-17 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 3 | 4.441e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 1 | 5.551e-17 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 2 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 4 | 1.665e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 0 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 1 | 6.661e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 2 | 3.886e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 3 | 5.274e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 4 | 9.437e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 1 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 2 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 3 | 1.665e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 4 | 0.000e+00 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 0 | 8.327e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 1 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 2 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 3 | 1.665e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 4 | 0.000e+00 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 0 | 3.580e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 1 | 2.165e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 2 | 3.864e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 3 | 3.220e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 4 | 2.054e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 0 | 9.159e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 1 | 4.441e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 2 | 9.437e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 3 | 6.106e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 4 | 4.441e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 0 | 8.882e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 1 | 4.718e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 2 | 3.331e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 3 | 6.661e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 4 | 4.441e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 0 | 8.382e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 1 | 2.154e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 2 | 2.509e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 3 | 6.684e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 4 | 4.596e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 0 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 1 | 4.441e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 2 | 4.996e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 3 | 1.055e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 4 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 0 | 3.331e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 1 | 7.494e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 2 | 1.665e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 3 | 4.441e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 4 | 6.661e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 0 | 2.154e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 1 | 1.765e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 2 | 1.832e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 3 | 6.206e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 4 | 5.540e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 0 | 6.661e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 1 | 1.887e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 2 | 9.992e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 3 | 1.776e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 4 | 1.221e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 0 | 2.331e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 1 | 1.443e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 2 | 6.661e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 3 | 4.996e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 4 | 1.221e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 0 | 4.646e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 1 | 8.371e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 2 | 1.775e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 3 | 4.385e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 4 | 3.375e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 0 | 2.470e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 1 | 3.775e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 2 | 7.883e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 3 | 2.109e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 4 | 1.665e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 0 | 4.163e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 1 | 2.554e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 2 | 1.055e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 3 | 7.772e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 4 | 2.331e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 0 | 8.882e-16 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 1 | 1.582e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 2 | 7.438e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 3 | 1.998e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 4 | 1.360e-15 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 0 | 2.220e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 1 | 5.551e-17 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 2 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 4 | 2.220e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 0 | 5.551e-17 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 1 | 2.776e-17 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 2 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 0 | 1.665e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 1 | 5.551e-17 | PASS |
| Q2/QW | multiscale | one_shell | direct | 2 | 2.220e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 3 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 1 | 2.776e-17 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 2 | 5.551e-17 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 3 | 2.776e-17 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 1 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 2 | 0.000e+00 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 3 | 1.388e-17 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 0 | 3.830e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 1 | 5.995e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 2 | 9.781e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 3 | 1.482e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 4 | 1.710e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 0 | 1.277e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 1 | 4.441e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 2 | 8.327e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 3 | 1.193e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 4 | 5.551e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 0 | 1.554e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 1 | 6.661e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 2 | 1.166e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 3 | 7.494e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 4 | 1.721e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 0 | 2.820e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 1 | 1.898e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 2 | 1.023e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 3 | 1.171e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 4 | 1.366e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 0 | 1.332e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 1 | 5.551e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 2 | 1.110e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 3 | 1.221e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 4 | 5.551e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 0 | 9.992e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 1 | 2.165e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 2 | 2.331e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 3 | 4.441e-16 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 4 | 8.327e-16 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 0 | 2.554e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 1 | 6.439e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 2 | 2.092e-13 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 3 | 1.216e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 4 | 2.309e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 0 | 2.720e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 1 | 1.166e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 2 | 6.550e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 3 | 1.388e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 4 | 1.998e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 0 | 2.276e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 1 | 2.776e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 2 | 1.887e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 3 | 2.165e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 4 | 2.331e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 0 | 3.142e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 1 | 1.066e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 2 | 1.006e-13 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 3 | 2.576e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 4 | 3.575e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 0 | 1.443e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 1 | 3.886e-16 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 2 | 3.553e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 3 | 1.249e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 4 | 1.998e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 0 | 1.776e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 1 | 2.776e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 2 | 3.331e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 3 | 3.442e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 4 | 4.552e-15 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 0 | 1.527e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 1 | 3.296e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 2 | 3.678e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 3 | 7.216e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 4 | 2.637e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 0 | 1.735e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 1 | 1.353e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 2 | 1.214e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 3 | 1.735e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 4 | 2.463e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 0 | 1.960e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 1 | 1.596e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 2 | 6.939e-17 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 3 | 1.943e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 4 | 2.880e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 0 | 1.388e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 1 | 1.665e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 2 | 4.163e-17 | PASS |
| Q2/QW | negative_control | one_shell | direct | 3 | 2.498e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 4 | 1.388e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 0 | 1.596e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 1 | 8.327e-17 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 2 | 6.245e-17 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 3 | 1.006e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 4 | 6.939e-17 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 0 | 1.041e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 1 | 1.388e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 2 | 1.006e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 3 | 9.021e-17 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 4 | 3.469e-17 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 0 | 3.247e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 1 | 3.136e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 2 | 1.821e-14 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 3 | 2.054e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 4 | 4.982e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 0 | 2.623e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 1 | 3.136e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 2 | 5.558e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 3 | 2.665e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 4 | 2.706e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 0 | 4.885e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 1 | 1.929e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 2 | 6.217e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 3 | 1.693e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 4 | 4.330e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 0 | 3.851e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 1 | 4.685e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 2 | 6.173e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 3 | 4.430e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 4 | 3.297e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 0 | 3.900e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 1 | 2.387e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 2 | 4.947e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 3 | 2.470e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 4 | 6.134e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 0 | 5.301e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 1 | 2.442e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 2 | 4.247e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 3 | 3.109e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 4 | 3.275e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 0 | 1.409e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 1 | 9.270e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 2 | 7.883e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 3 | 9.881e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 4 | 3.575e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 0 | 5.246e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 1 | 8.216e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 2 | 9.437e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 3 | 3.331e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 4 | 5.274e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 0 | 1.057e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 1 | 4.996e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 2 | 6.661e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 3 | 7.772e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 4 | 9.923e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 0 | 1.125e-13 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 1 | 3.697e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 2 | 2.991e-13 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 3 | 1.128e-13 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 4 | 1.160e-13 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 0 | 2.331e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 1 | 2.304e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 2 | 6.328e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 3 | 3.719e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 4 | 3.886e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 0 | 1.543e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 1 | 9.992e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 2 | 8.549e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 3 | 6.439e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 4 | 2.565e-14 | PASS |

parity comparisons: 540, failures: 0


## Status counts

| status | count |
|---|---|
| ok | 1080 |

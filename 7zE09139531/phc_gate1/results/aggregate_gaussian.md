# Gate 1 aggregate

records: 1080  ok: 1080  rejected/error: 0


integrity: {'records': 1080, 'unique_cells': 1080, 'duplicate_cells': 0, 'run_ids_present': 1080, 'unique_run_ids': 1080}

seeds-per-group histogram: {5: 216}

config signature (kernel,n,dtype,n_train): {"('gaussian', 5, 'float64', 5000)": 1080}


## Test RMSE by configuration

| target | geometry | param | solver | seeds | train | val | test | acc | rej | wall s | max cond |
|---|---|---|---|---|---|---|---|---|---|---|---|
| affine | multishell_condopt | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.02 | 1.18e+02 |
| affine | multishell_condopt | A0 | fixed_gn | 5 | 0.00255 | 0.00266 | 0.00261 | 8.0 | 0.0 | 1.06 | 1.18e+02 |
| affine | multishell_condopt | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.20 | 1.18e+02 |
| affine | multishell_condopt | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.02 | 1.18e+02 |
| affine | multishell_condopt | Q1 | fixed_gn | 5 | 0.00255 | 0.00266 | 0.00261 | 8.0 | 0.0 | 1.08 | 1.18e+02 |
| affine | multishell_condopt | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.10 | 1.18e+02 |
| affine | multishell_condopt | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.11 | 1.18e+02 |
| affine | multishell_condopt | Q2 | fixed_gn | 5 | 0.00379 | 0.00390 | 0.00386 | 8.0 | 0.0 | 1.13 | 1.18e+02 |
| affine | multishell_condopt | Q2 | trust_lm | 5 | 0.00002 | 0.00002 | 0.00002 | 8.0 | 0.0 | 1.13 | 1.18e+02 |
| affine | multishell_condopt | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.02 | 1.18e+02 |
| affine | multishell_condopt | QW | fixed_gn | 5 | 0.00379 | 0.00390 | 0.00386 | 8.0 | 0.0 | 1.07 | 1.18e+02 |
| affine | multishell_condopt | QW | trust_lm | 5 | 0.00002 | 0.00002 | 0.00002 | 8.0 | 0.0 | 1.11 | 1.18e+02 |
| affine | multishell_fixed | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.03 | 1.06e+03 |
| affine | multishell_fixed | A0 | fixed_gn | 5 | 0.00058 | 0.00060 | 0.00059 | 8.0 | 0.0 | 1.09 | 1.06e+03 |
| affine | multishell_fixed | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.12 | 1.06e+03 |
| affine | multishell_fixed | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.03 | 1.06e+03 |
| affine | multishell_fixed | Q1 | fixed_gn | 5 | 0.00058 | 0.00060 | 0.00059 | 8.0 | 0.0 | 1.04 | 1.06e+03 |
| affine | multishell_fixed | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.06 | 1.06e+03 |
| affine | multishell_fixed | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.01 | 1.06e+03 |
| affine | multishell_fixed | Q2 | fixed_gn | 5 | 0.00119 | 0.00123 | 0.00121 | 8.0 | 0.0 | 1.08 | 1.06e+03 |
| affine | multishell_fixed | Q2 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.08 | 1.06e+03 |
| affine | multishell_fixed | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 1.00 | 1.06e+03 |
| affine | multishell_fixed | QW | fixed_gn | 5 | 0.00119 | 0.00123 | 0.00121 | 8.0 | 0.0 | 1.03 | 1.06e+03 |
| affine | multishell_fixed | QW | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 1.09 | 1.06e+03 |
| affine | one_shell | A0 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.62 | 1.00e+00 |
| affine | one_shell | A0 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| affine | one_shell | A0 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 6.6 | 1.4 | 0.43 | 1.00e+00 |
| affine | one_shell | Q1 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| affine | one_shell | Q1 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.44 | 1.00e+00 |
| affine | one_shell | Q1 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.2 | 2.8 | 0.44 | 1.00e+00 |
| affine | one_shell | Q2 | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| affine | one_shell | Q2 | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| affine | one_shell | Q2 | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.0 | 3.0 | 0.44 | 1.00e+00 |
| affine | one_shell | QW | direct | 5 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| affine | one_shell | QW | fixed_gn | 5 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| affine | one_shell | QW | trust_lm | 5 | 0.00000 | 0.00000 | 0.00000 | 5.6 | 2.4 | 0.44 | 1.00e+00 |
| interaction | multishell_condopt | A0 | direct | 5 | 0.33236 | 0.33401 | 0.33592 | 1.0 | 0.0 | 1.02 | 1.18e+02 |
| interaction | multishell_condopt | A0 | fixed_gn | 5 | 0.33246 | 0.33377 | 0.33579 | 8.0 | 0.0 | 1.06 | 1.18e+02 |
| interaction | multishell_condopt | A0 | trust_lm | 5 | 0.33244 | 0.33387 | 0.33586 | 8.0 | 0.0 | 1.11 | 1.18e+02 |
| interaction | multishell_condopt | Q1 | direct | 5 | 0.33236 | 0.33401 | 0.33592 | 1.0 | 0.0 | 1.01 | 1.18e+02 |
| interaction | multishell_condopt | Q1 | fixed_gn | 5 | 0.33246 | 0.33377 | 0.33579 | 8.0 | 0.0 | 1.04 | 1.18e+02 |
| interaction | multishell_condopt | Q1 | trust_lm | 5 | 0.33244 | 0.33387 | 0.33586 | 8.0 | 0.0 | 1.08 | 1.18e+02 |
| interaction | multishell_condopt | Q2 | direct | 5 | 0.33236 | 0.33401 | 0.33592 | 1.0 | 0.0 | 1.06 | 1.18e+02 |
| interaction | multishell_condopt | Q2 | fixed_gn | 5 | 0.33252 | 0.33370 | 0.33571 | 8.0 | 0.0 | 1.24 | 1.18e+02 |
| interaction | multishell_condopt | Q2 | trust_lm | 5 | 0.33244 | 0.33386 | 0.33586 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| interaction | multishell_condopt | QW | direct | 5 | 0.33236 | 0.33401 | 0.33592 | 1.0 | 0.0 | 1.05 | 1.18e+02 |
| interaction | multishell_condopt | QW | fixed_gn | 5 | 0.33252 | 0.33370 | 0.33571 | 8.0 | 0.0 | 1.05 | 1.18e+02 |
| interaction | multishell_condopt | QW | trust_lm | 5 | 0.33244 | 0.33386 | 0.33586 | 8.0 | 0.0 | 1.07 | 1.18e+02 |
| interaction | multishell_fixed | A0 | direct | 5 | 0.33236 | 0.33401 | 0.33592 | 1.0 | 0.0 | 1.04 | 1.06e+03 |
| interaction | multishell_fixed | A0 | fixed_gn | 5 | 0.33245 | 0.33381 | 0.33583 | 8.0 | 0.0 | 1.04 | 1.06e+03 |
| interaction | multishell_fixed | A0 | trust_lm | 5 | 0.33244 | 0.33386 | 0.33586 | 8.0 | 0.0 | 1.08 | 1.06e+03 |
| interaction | multishell_fixed | Q1 | direct | 5 | 0.33236 | 0.33401 | 0.33592 | 1.0 | 0.0 | 1.03 | 1.06e+03 |
| interaction | multishell_fixed | Q1 | fixed_gn | 5 | 0.33245 | 0.33381 | 0.33583 | 8.0 | 0.0 | 1.05 | 1.06e+03 |
| interaction | multishell_fixed | Q1 | trust_lm | 5 | 0.33244 | 0.33386 | 0.33586 | 8.0 | 0.0 | 1.06 | 1.06e+03 |
| interaction | multishell_fixed | Q2 | direct | 5 | 0.33236 | 0.33401 | 0.33592 | 1.0 | 0.0 | 1.01 | 1.06e+03 |
| interaction | multishell_fixed | Q2 | fixed_gn | 5 | 0.33249 | 0.33374 | 0.33578 | 8.0 | 0.0 | 1.06 | 1.06e+03 |
| interaction | multishell_fixed | Q2 | trust_lm | 5 | 0.33244 | 0.33386 | 0.33586 | 8.0 | 0.0 | 1.07 | 1.06e+03 |
| interaction | multishell_fixed | QW | direct | 5 | 0.33236 | 0.33401 | 0.33592 | 1.0 | 0.0 | 1.02 | 1.06e+03 |
| interaction | multishell_fixed | QW | fixed_gn | 5 | 0.33249 | 0.33374 | 0.33578 | 8.0 | 0.0 | 1.04 | 1.06e+03 |
| interaction | multishell_fixed | QW | trust_lm | 5 | 0.33244 | 0.33386 | 0.33586 | 8.0 | 0.0 | 1.08 | 1.06e+03 |
| interaction | one_shell | A0 | direct | 5 | 0.33300 | 0.33333 | 0.33522 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | A0 | fixed_gn | 5 | 0.33300 | 0.33333 | 0.33522 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | A0 | trust_lm | 5 | 0.33300 | 0.33333 | 0.33522 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| interaction | one_shell | Q1 | direct | 5 | 0.33300 | 0.33333 | 0.33522 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| interaction | one_shell | Q1 | fixed_gn | 5 | 0.33300 | 0.33333 | 0.33522 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| interaction | one_shell | Q1 | trust_lm | 5 | 0.33300 | 0.33333 | 0.33522 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| interaction | one_shell | Q2 | direct | 5 | 0.33300 | 0.33333 | 0.33522 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | Q2 | fixed_gn | 5 | 0.33300 | 0.33333 | 0.33522 | 8.0 | 0.0 | 0.64 | 1.00e+00 |
| interaction | one_shell | Q2 | trust_lm | 5 | 0.33300 | 0.33333 | 0.33522 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| interaction | one_shell | QW | direct | 5 | 0.33300 | 0.33333 | 0.33522 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| interaction | one_shell | QW | fixed_gn | 5 | 0.33300 | 0.33333 | 0.33522 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| interaction | one_shell | QW | trust_lm | 5 | 0.33300 | 0.33333 | 0.33522 | 7.8 | 0.2 | 0.42 | 1.00e+00 |
| multiscale | multishell_condopt | A0 | direct | 5 | 0.12110 | 0.12172 | 0.12109 | 1.0 | 0.0 | 1.09 | 1.18e+02 |
| multiscale | multishell_condopt | A0 | fixed_gn | 5 | 0.12182 | 0.12252 | 0.12145 | 8.0 | 0.0 | 1.10 | 1.18e+02 |
| multiscale | multishell_condopt | A0 | trust_lm | 5 | 0.12114 | 0.12174 | 0.12105 | 8.0 | 0.0 | 1.12 | 1.18e+02 |
| multiscale | multishell_condopt | Q1 | direct | 5 | 0.12110 | 0.12172 | 0.12109 | 1.0 | 0.0 | 1.11 | 1.18e+02 |
| multiscale | multishell_condopt | Q1 | fixed_gn | 5 | 0.12182 | 0.12252 | 0.12145 | 8.0 | 0.0 | 1.16 | 1.18e+02 |
| multiscale | multishell_condopt | Q1 | trust_lm | 5 | 0.12114 | 0.12174 | 0.12105 | 8.0 | 0.0 | 1.10 | 1.18e+02 |
| multiscale | multishell_condopt | Q2 | direct | 5 | 0.12110 | 0.12172 | 0.12109 | 1.0 | 0.0 | 1.02 | 1.18e+02 |
| multiscale | multishell_condopt | Q2 | fixed_gn | 5 | 0.13177 | 0.13275 | 0.13107 | 8.0 | 0.0 | 1.11 | 1.18e+02 |
| multiscale | multishell_condopt | Q2 | trust_lm | 5 | 0.12114 | 0.12174 | 0.12104 | 8.0 | 0.0 | 1.09 | 1.18e+02 |
| multiscale | multishell_condopt | QW | direct | 5 | 0.12110 | 0.12172 | 0.12109 | 1.0 | 0.0 | 1.06 | 1.18e+02 |
| multiscale | multishell_condopt | QW | fixed_gn | 5 | 0.13177 | 0.13275 | 0.13107 | 8.0 | 0.0 | 1.09 | 1.18e+02 |
| multiscale | multishell_condopt | QW | trust_lm | 5 | 0.12114 | 0.12174 | 0.12104 | 8.0 | 0.0 | 1.09 | 1.18e+02 |
| multiscale | multishell_fixed | A0 | direct | 5 | 0.11742 | 0.11796 | 0.11742 | 1.0 | 0.0 | 1.03 | 1.06e+03 |
| multiscale | multishell_fixed | A0 | fixed_gn | 5 | 0.11746 | 0.11797 | 0.11734 | 8.0 | 0.0 | 1.12 | 1.06e+03 |
| multiscale | multishell_fixed | A0 | trust_lm | 5 | 0.11746 | 0.11799 | 0.11738 | 8.0 | 0.0 | 1.11 | 1.06e+03 |
| multiscale | multishell_fixed | Q1 | direct | 5 | 0.11742 | 0.11796 | 0.11742 | 1.0 | 0.0 | 1.04 | 1.06e+03 |
| multiscale | multishell_fixed | Q1 | fixed_gn | 5 | 0.11746 | 0.11797 | 0.11734 | 8.0 | 0.0 | 1.08 | 1.06e+03 |
| multiscale | multishell_fixed | Q1 | trust_lm | 5 | 0.11746 | 0.11799 | 0.11738 | 8.0 | 0.0 | 1.12 | 1.06e+03 |
| multiscale | multishell_fixed | Q2 | direct | 5 | 0.11742 | 0.11796 | 0.11742 | 1.0 | 0.0 | 1.06 | 1.06e+03 |
| multiscale | multishell_fixed | Q2 | fixed_gn | 5 | 0.11832 | 0.11893 | 0.11790 | 8.0 | 0.0 | 1.13 | 1.06e+03 |
| multiscale | multishell_fixed | Q2 | trust_lm | 5 | 0.11746 | 0.11799 | 0.11738 | 8.0 | 0.0 | 1.16 | 1.06e+03 |
| multiscale | multishell_fixed | QW | direct | 5 | 0.11742 | 0.11796 | 0.11742 | 1.0 | 0.0 | 1.08 | 1.06e+03 |
| multiscale | multishell_fixed | QW | fixed_gn | 5 | 0.11832 | 0.11893 | 0.11790 | 8.0 | 0.0 | 1.08 | 1.06e+03 |
| multiscale | multishell_fixed | QW | trust_lm | 5 | 0.11746 | 0.11799 | 0.11738 | 8.0 | 0.0 | 1.10 | 1.06e+03 |
| multiscale | one_shell | A0 | direct | 5 | 0.20045 | 0.20012 | 0.19952 | 1.0 | 0.0 | 0.42 | 1.00e+00 |
| multiscale | one_shell | A0 | fixed_gn | 5 | 0.20045 | 0.20012 | 0.19952 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| multiscale | one_shell | A0 | trust_lm | 5 | 0.20045 | 0.20012 | 0.19952 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| multiscale | one_shell | Q1 | direct | 5 | 0.20045 | 0.20012 | 0.19952 | 1.0 | 0.0 | 0.38 | 1.00e+00 |
| multiscale | one_shell | Q1 | fixed_gn | 5 | 0.20045 | 0.20012 | 0.19952 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| multiscale | one_shell | Q1 | trust_lm | 5 | 0.20045 | 0.20012 | 0.19952 | 7.6 | 0.4 | 0.41 | 1.00e+00 |
| multiscale | one_shell | Q2 | direct | 5 | 0.20045 | 0.20012 | 0.19952 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| multiscale | one_shell | Q2 | fixed_gn | 5 | 0.20045 | 0.20012 | 0.19952 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| multiscale | one_shell | Q2 | trust_lm | 5 | 0.20045 | 0.20012 | 0.19952 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| multiscale | one_shell | QW | direct | 5 | 0.20045 | 0.20012 | 0.19952 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| multiscale | one_shell | QW | fixed_gn | 5 | 0.20045 | 0.20012 | 0.19952 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| multiscale | one_shell | QW | trust_lm | 5 | 0.20045 | 0.20012 | 0.19952 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| negative_control | multishell_condopt | A0 | direct | 5 | 0.99567 | 1.00376 | 1.00398 | 1.0 | 0.0 | 1.05 | 1.18e+02 |
| negative_control | multishell_condopt | A0 | fixed_gn | 5 | 0.99602 | 1.00301 | 1.00353 | 8.0 | 0.0 | 1.06 | 1.18e+02 |
| negative_control | multishell_condopt | A0 | trust_lm | 5 | 0.99596 | 1.00309 | 1.00370 | 8.0 | 0.0 | 1.08 | 1.18e+02 |
| negative_control | multishell_condopt | Q1 | direct | 5 | 0.99567 | 1.00376 | 1.00398 | 1.0 | 0.0 | 1.02 | 1.18e+02 |
| negative_control | multishell_condopt | Q1 | fixed_gn | 5 | 0.99602 | 1.00301 | 1.00353 | 8.0 | 0.0 | 1.08 | 1.18e+02 |
| negative_control | multishell_condopt | Q1 | trust_lm | 5 | 0.99596 | 1.00309 | 1.00370 | 8.0 | 0.0 | 1.12 | 1.18e+02 |
| negative_control | multishell_condopt | Q2 | direct | 5 | 0.99567 | 1.00376 | 1.00398 | 1.0 | 0.0 | 1.06 | 1.18e+02 |
| negative_control | multishell_condopt | Q2 | fixed_gn | 5 | 0.99619 | 1.00291 | 1.00328 | 8.0 | 0.0 | 1.08 | 1.18e+02 |
| negative_control | multishell_condopt | Q2 | trust_lm | 5 | 0.99596 | 1.00309 | 1.00369 | 8.0 | 0.0 | 1.13 | 1.18e+02 |
| negative_control | multishell_condopt | QW | direct | 5 | 0.99567 | 1.00376 | 1.00398 | 1.0 | 0.0 | 1.05 | 1.18e+02 |
| negative_control | multishell_condopt | QW | fixed_gn | 5 | 0.99619 | 1.00291 | 1.00328 | 8.0 | 0.0 | 1.08 | 1.18e+02 |
| negative_control | multishell_condopt | QW | trust_lm | 5 | 0.99596 | 1.00309 | 1.00369 | 8.0 | 0.0 | 1.15 | 1.18e+02 |
| negative_control | multishell_fixed | A0 | direct | 5 | 0.99567 | 1.00378 | 1.00399 | 1.0 | 0.0 | 1.31 | 1.06e+03 |
| negative_control | multishell_fixed | A0 | fixed_gn | 5 | 0.99598 | 1.00308 | 1.00366 | 8.0 | 0.0 | 1.21 | 1.06e+03 |
| negative_control | multishell_fixed | A0 | trust_lm | 5 | 0.99596 | 1.00308 | 1.00371 | 8.0 | 0.0 | 1.20 | 1.06e+03 |
| negative_control | multishell_fixed | Q1 | direct | 5 | 0.99567 | 1.00378 | 1.00399 | 1.0 | 0.0 | 1.17 | 1.06e+03 |
| negative_control | multishell_fixed | Q1 | fixed_gn | 5 | 0.99598 | 1.00308 | 1.00366 | 8.0 | 0.0 | 1.20 | 1.06e+03 |
| negative_control | multishell_fixed | Q1 | trust_lm | 5 | 0.99596 | 1.00308 | 1.00371 | 8.0 | 0.0 | 1.22 | 1.06e+03 |
| negative_control | multishell_fixed | Q2 | direct | 5 | 0.99567 | 1.00378 | 1.00399 | 1.0 | 0.0 | 1.09 | 1.06e+03 |
| negative_control | multishell_fixed | Q2 | fixed_gn | 5 | 0.99608 | 1.00307 | 1.00353 | 8.0 | 0.0 | 1.05 | 1.06e+03 |
| negative_control | multishell_fixed | Q2 | trust_lm | 5 | 0.99596 | 1.00309 | 1.00371 | 8.0 | 0.0 | 1.10 | 1.06e+03 |
| negative_control | multishell_fixed | QW | direct | 5 | 0.99567 | 1.00378 | 1.00399 | 1.0 | 0.0 | 1.06 | 1.06e+03 |
| negative_control | multishell_fixed | QW | fixed_gn | 5 | 0.99608 | 1.00307 | 1.00353 | 8.0 | 0.0 | 1.28 | 1.06e+03 |
| negative_control | multishell_fixed | QW | trust_lm | 5 | 0.99596 | 1.00309 | 1.00371 | 8.0 | 0.0 | 1.18 | 1.06e+03 |
| negative_control | one_shell | A0 | direct | 5 | 0.99899 | 1.00037 | 1.00081 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| negative_control | one_shell | A0 | fixed_gn | 5 | 0.99899 | 1.00037 | 1.00081 | 8.0 | 0.0 | 0.45 | 1.00e+00 |
| negative_control | one_shell | A0 | trust_lm | 5 | 0.99899 | 1.00037 | 1.00081 | 7.8 | 0.2 | 0.42 | 1.00e+00 |
| negative_control | one_shell | Q1 | direct | 5 | 0.99899 | 1.00037 | 1.00081 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| negative_control | one_shell | Q1 | fixed_gn | 5 | 0.99899 | 1.00037 | 1.00081 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| negative_control | one_shell | Q1 | trust_lm | 5 | 0.99899 | 1.00037 | 1.00081 | 7.8 | 0.2 | 0.42 | 1.00e+00 |
| negative_control | one_shell | Q2 | direct | 5 | 0.99899 | 1.00037 | 1.00081 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| negative_control | one_shell | Q2 | fixed_gn | 5 | 0.99899 | 1.00037 | 1.00081 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| negative_control | one_shell | Q2 | trust_lm | 5 | 0.99899 | 1.00037 | 1.00081 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| negative_control | one_shell | QW | direct | 5 | 0.99899 | 1.00037 | 1.00081 | 1.0 | 0.0 | 0.43 | 1.00e+00 |
| negative_control | one_shell | QW | fixed_gn | 5 | 0.99899 | 1.00037 | 1.00081 | 8.0 | 0.0 | 0.50 | 1.00e+00 |
| negative_control | one_shell | QW | trust_lm | 5 | 0.99899 | 1.00037 | 1.00081 | 7.6 | 0.4 | 0.58 | 1.00e+00 |
| rotated_ridge | multishell_condopt | A0 | direct | 5 | 0.08771 | 0.08939 | 0.08639 | 1.0 | 0.0 | 1.06 | 1.18e+02 |
| rotated_ridge | multishell_condopt | A0 | fixed_gn | 5 | 0.08774 | 0.08935 | 0.08638 | 8.0 | 0.0 | 1.12 | 1.18e+02 |
| rotated_ridge | multishell_condopt | A0 | trust_lm | 5 | 0.08772 | 0.08937 | 0.08638 | 8.0 | 0.0 | 1.13 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q1 | direct | 5 | 0.08771 | 0.08939 | 0.08639 | 1.0 | 0.0 | 1.04 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q1 | fixed_gn | 5 | 0.08774 | 0.08935 | 0.08638 | 8.0 | 0.0 | 1.07 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q1 | trust_lm | 5 | 0.08772 | 0.08937 | 0.08638 | 8.0 | 0.0 | 1.12 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q2 | direct | 5 | 0.08771 | 0.08939 | 0.08639 | 1.0 | 0.0 | 1.04 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q2 | fixed_gn | 5 | 0.08775 | 0.08934 | 0.08636 | 8.0 | 0.0 | 1.08 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q2 | trust_lm | 5 | 0.08772 | 0.08937 | 0.08638 | 8.0 | 0.0 | 1.11 | 1.18e+02 |
| rotated_ridge | multishell_condopt | QW | direct | 5 | 0.08771 | 0.08939 | 0.08639 | 1.0 | 0.0 | 1.03 | 1.18e+02 |
| rotated_ridge | multishell_condopt | QW | fixed_gn | 5 | 0.08775 | 0.08934 | 0.08636 | 8.0 | 0.0 | 1.12 | 1.18e+02 |
| rotated_ridge | multishell_condopt | QW | trust_lm | 5 | 0.08772 | 0.08937 | 0.08638 | 8.0 | 0.0 | 1.13 | 1.18e+02 |
| rotated_ridge | multishell_fixed | A0 | direct | 5 | 0.08771 | 0.08939 | 0.08639 | 1.0 | 0.0 | 1.04 | 1.06e+03 |
| rotated_ridge | multishell_fixed | A0 | fixed_gn | 5 | 0.08773 | 0.08936 | 0.08638 | 8.0 | 0.0 | 1.06 | 1.06e+03 |
| rotated_ridge | multishell_fixed | A0 | trust_lm | 5 | 0.08772 | 0.08937 | 0.08638 | 8.0 | 0.0 | 1.09 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q1 | direct | 5 | 0.08771 | 0.08939 | 0.08639 | 1.0 | 0.0 | 1.01 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q1 | fixed_gn | 5 | 0.08773 | 0.08936 | 0.08638 | 8.0 | 0.0 | 1.05 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q1 | trust_lm | 5 | 0.08772 | 0.08937 | 0.08638 | 8.0 | 0.0 | 1.13 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q2 | direct | 5 | 0.08771 | 0.08939 | 0.08639 | 1.0 | 0.0 | 1.04 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q2 | fixed_gn | 5 | 0.08774 | 0.08935 | 0.08637 | 8.0 | 0.0 | 1.09 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q2 | trust_lm | 5 | 0.08772 | 0.08937 | 0.08638 | 8.0 | 0.0 | 1.09 | 1.06e+03 |
| rotated_ridge | multishell_fixed | QW | direct | 5 | 0.08771 | 0.08939 | 0.08639 | 1.0 | 0.0 | 1.03 | 1.06e+03 |
| rotated_ridge | multishell_fixed | QW | fixed_gn | 5 | 0.08774 | 0.08935 | 0.08637 | 8.0 | 0.0 | 1.09 | 1.06e+03 |
| rotated_ridge | multishell_fixed | QW | trust_lm | 5 | 0.08772 | 0.08937 | 0.08638 | 8.0 | 0.0 | 1.11 | 1.06e+03 |
| rotated_ridge | one_shell | A0 | direct | 5 | 0.09328 | 0.09509 | 0.09155 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| rotated_ridge | one_shell | A0 | fixed_gn | 5 | 0.09328 | 0.09509 | 0.09155 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | one_shell | A0 | trust_lm | 5 | 0.09328 | 0.09509 | 0.09155 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | direct | 5 | 0.09328 | 0.09509 | 0.09155 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | fixed_gn | 5 | 0.09328 | 0.09509 | 0.09155 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | trust_lm | 5 | 0.09328 | 0.09509 | 0.09155 | 8.0 | 0.0 | 0.44 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | direct | 5 | 0.09328 | 0.09509 | 0.09155 | 1.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | fixed_gn | 5 | 0.09328 | 0.09509 | 0.09155 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | trust_lm | 5 | 0.09328 | 0.09509 | 0.09155 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | one_shell | QW | direct | 5 | 0.09328 | 0.09509 | 0.09155 | 1.0 | 0.0 | 0.40 | 1.00e+00 |
| rotated_ridge | one_shell | QW | fixed_gn | 5 | 0.09328 | 0.09509 | 0.09155 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| rotated_ridge | one_shell | QW | trust_lm | 5 | 0.09328 | 0.09509 | 0.09155 | 7.6 | 0.4 | 0.42 | 1.00e+00 |
| smooth_additive | multishell_condopt | A0 | direct | 5 | 0.09091 | 0.09011 | 0.09170 | 1.0 | 0.0 | 1.03 | 1.18e+02 |
| smooth_additive | multishell_condopt | A0 | fixed_gn | 5 | 0.09101 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.10 | 1.18e+02 |
| smooth_additive | multishell_condopt | A0 | trust_lm | 5 | 0.09095 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.12 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q1 | direct | 5 | 0.09091 | 0.09011 | 0.09170 | 1.0 | 0.0 | 1.03 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q1 | fixed_gn | 5 | 0.09101 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.08 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q1 | trust_lm | 5 | 0.09095 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.15 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q2 | direct | 5 | 0.09091 | 0.09011 | 0.09170 | 1.0 | 0.0 | 1.07 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q2 | fixed_gn | 5 | 0.09102 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.12 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q2 | trust_lm | 5 | 0.09095 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.13 | 1.18e+02 |
| smooth_additive | multishell_condopt | QW | direct | 5 | 0.09091 | 0.09011 | 0.09170 | 1.0 | 0.0 | 1.02 | 1.18e+02 |
| smooth_additive | multishell_condopt | QW | fixed_gn | 5 | 0.09102 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.05 | 1.18e+02 |
| smooth_additive | multishell_condopt | QW | trust_lm | 5 | 0.09095 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.09 | 1.18e+02 |
| smooth_additive | multishell_fixed | A0 | direct | 5 | 0.09091 | 0.09011 | 0.09170 | 1.0 | 0.0 | 1.03 | 1.06e+03 |
| smooth_additive | multishell_fixed | A0 | fixed_gn | 5 | 0.09097 | 0.09008 | 0.09165 | 8.0 | 0.0 | 1.05 | 1.06e+03 |
| smooth_additive | multishell_fixed | A0 | trust_lm | 5 | 0.09096 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.18 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q1 | direct | 5 | 0.09091 | 0.09011 | 0.09170 | 1.0 | 0.0 | 1.02 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q1 | fixed_gn | 5 | 0.09097 | 0.09008 | 0.09165 | 8.0 | 0.0 | 1.04 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q1 | trust_lm | 5 | 0.09096 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.09 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q2 | direct | 5 | 0.09091 | 0.09011 | 0.09170 | 1.0 | 0.0 | 1.04 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q2 | fixed_gn | 5 | 0.09100 | 0.09009 | 0.09165 | 8.0 | 0.0 | 1.08 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q2 | trust_lm | 5 | 0.09095 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.10 | 1.06e+03 |
| smooth_additive | multishell_fixed | QW | direct | 5 | 0.09091 | 0.09011 | 0.09170 | 1.0 | 0.0 | 1.04 | 1.06e+03 |
| smooth_additive | multishell_fixed | QW | fixed_gn | 5 | 0.09100 | 0.09009 | 0.09165 | 8.0 | 0.0 | 1.08 | 1.06e+03 |
| smooth_additive | multishell_fixed | QW | trust_lm | 5 | 0.09095 | 0.09009 | 0.09166 | 8.0 | 0.0 | 1.11 | 1.06e+03 |
| smooth_additive | one_shell | A0 | direct | 5 | 0.13189 | 0.13092 | 0.13222 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| smooth_additive | one_shell | A0 | fixed_gn | 5 | 0.13189 | 0.13092 | 0.13222 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| smooth_additive | one_shell | A0 | trust_lm | 5 | 0.13189 | 0.13092 | 0.13222 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | direct | 5 | 0.13189 | 0.13092 | 0.13222 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | fixed_gn | 5 | 0.13189 | 0.13092 | 0.13222 | 8.0 | 0.0 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | trust_lm | 5 | 0.13189 | 0.13092 | 0.13222 | 8.0 | 0.0 | 0.42 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | direct | 5 | 0.13189 | 0.13092 | 0.13222 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | fixed_gn | 5 | 0.13189 | 0.13092 | 0.13222 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | trust_lm | 5 | 0.13189 | 0.13092 | 0.13222 | 7.8 | 0.2 | 0.41 | 1.00e+00 |
| smooth_additive | one_shell | QW | direct | 5 | 0.13189 | 0.13092 | 0.13222 | 1.0 | 0.0 | 0.39 | 1.00e+00 |
| smooth_additive | one_shell | QW | fixed_gn | 5 | 0.13189 | 0.13092 | 0.13222 | 8.0 | 0.0 | 0.40 | 1.00e+00 |
| smooth_additive | one_shell | QW | trust_lm | 5 | 0.13189 | 0.13092 | 0.13222 | 8.0 | 0.0 | 0.42 | 1.00e+00 |

## Required parity (spec §17): max |pred difference| < 1e-9

| pair | target | geometry | solver | seed | max abs diff | pass |
|---|---|---|---|---|---|---|
| A0/Q1 | affine | one_shell | direct | 0 | 3.131e-14 | PASS |
| A0/Q1 | affine | one_shell | direct | 1 | 8.327e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 2 | 1.288e-14 | PASS |
| A0/Q1 | affine | one_shell | direct | 3 | 9.104e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 4 | 5.940e-15 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 0 | 1.388e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 1 | 0.000e+00 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 2 | 4.441e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 3 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 4 | 4.441e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 1 | 1.110e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 2 | 0.000e+00 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 4 | 2.220e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 0 | 1.110e-15 | PASS |
| Q2/QW | affine | one_shell | direct | 1 | 1.332e-15 | PASS |
| Q2/QW | affine | one_shell | direct | 2 | 2.220e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 3 | 4.441e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 4 | 1.721e-15 | PASS |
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
| A0/Q1 | affine | multishell_fixed | direct | 0 | 3.474e-11 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 1 | 1.267e-11 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 2 | 1.611e-11 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 3 | 1.204e-11 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 4 | 3.662e-11 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 0 | 1.377e-14 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 1 | 6.661e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 2 | 7.327e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 3 | 1.776e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 4 | 8.327e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 0 | 5.412e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 1 | 9.992e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 2 | 6.245e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 3 | 6.661e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 4 | 1.249e-15 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 0 | 1.350e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 1 | 1.252e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 2 | 1.741e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 3 | 1.319e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 4 | 1.008e-13 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 0 | 4.441e-15 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 1 | 3.331e-15 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 2 | 4.441e-15 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 3 | 4.441e-15 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 4 | 3.109e-15 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 0 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 1 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 2 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 3 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 4 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 0 | 5.884e-11 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 1 | 1.986e-11 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 2 | 2.411e-11 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 3 | 4.974e-12 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 4 | 4.612e-12 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 0 | 1.199e-14 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 1 | 1.332e-14 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 2 | 9.881e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 3 | 6.994e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 4 | 8.049e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 0 | 1.332e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 1 | 8.882e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 2 | 6.106e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 3 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 4 | 1.332e-15 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 0 | 3.988e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 1 | 1.019e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 2 | 1.130e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 3 | 2.061e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 4 | 1.141e-13 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 0 | 1.688e-14 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 1 | 3.553e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 2 | 3.775e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 3 | 6.661e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 4 | 4.219e-15 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 0 | 1.776e-15 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 1 | 4.441e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 2 | 6.106e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 3 | 6.106e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 4 | 8.882e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 0 | 6.661e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 1 | 3.997e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 2 | 4.219e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 3 | 3.664e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 4 | 4.441e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 1 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 2 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 4 | 4.441e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 1 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 2 | 1.110e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 3 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 4 | 0.000e+00 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 0 | 5.551e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 1 | 6.661e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 2 | 7.772e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 3 | 7.772e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 4 | 1.998e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 0 | 2.776e-17 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 1 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 2 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 4 | 0.000e+00 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 0 | 5.551e-17 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 1 | 0.000e+00 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 2 | 2.220e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 4 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 0 | 2.303e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 1 | 1.329e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 2 | 3.646e-12 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 3 | 7.029e-12 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 4 | 2.101e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 0 | 3.109e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 1 | 7.022e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 2 | 5.551e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 3 | 2.220e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 4 | 2.998e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 0 | 8.882e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 1 | 1.249e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 2 | 2.442e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 3 | 8.882e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 4 | 1.665e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 0 | 1.719e-13 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 1 | 3.160e-13 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 2 | 1.428e-13 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 3 | 1.618e-13 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 4 | 2.062e-13 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 0 | 2.498e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 1 | 1.038e-14 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 2 | 1.554e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 3 | 1.665e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 4 | 4.441e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 0 | 1.554e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 1 | 9.992e-16 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 2 | 2.998e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 3 | 1.665e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 4 | 3.553e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 0 | 9.659e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 1 | 7.442e-12 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 2 | 4.717e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 3 | 1.421e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 4 | 4.913e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 0 | 1.443e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 1 | 2.831e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 2 | 3.331e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 3 | 1.332e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 4 | 2.276e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 0 | 3.053e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 1 | 1.110e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 2 | 1.998e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 3 | 1.055e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 4 | 2.887e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 0 | 3.709e-12 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 1 | 1.286e-12 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 2 | 3.773e-13 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 3 | 4.386e-13 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 4 | 1.052e-12 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 0 | 1.443e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 1 | 2.665e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 2 | 1.776e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 3 | 4.552e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 4 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 0 | 2.498e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 1 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 2 | 1.776e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 3 | 1.110e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 4 | 2.331e-15 | PASS |
| A0/Q1 | interaction | one_shell | direct | 0 | 5.898e-17 | PASS |
| A0/Q1 | interaction | one_shell | direct | 1 | 1.318e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 2 | 1.665e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 3 | 2.776e-17 | PASS |
| A0/Q1 | interaction | one_shell | direct | 4 | 6.939e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 0 | 1.180e-16 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 1 | 5.768e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 2 | 6.072e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 3 | 6.245e-17 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 4 | 9.021e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 0 | 1.214e-16 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 1 | 5.811e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 2 | 5.291e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 3 | 5.204e-17 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 4 | 9.194e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 0 | 2.776e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 1 | 1.041e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 2 | 6.072e-18 | PASS |
| Q2/QW | interaction | one_shell | direct | 3 | 3.123e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 4 | 3.123e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 0 | 4.163e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 1 | 1.388e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 2 | 1.119e-16 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 3 | 2.082e-17 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 4 | 2.776e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 0 | 1.388e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 1 | 2.776e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 2 | 1.128e-16 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 3 | 2.082e-17 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 4 | 1.908e-17 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 0 | 2.516e-11 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 1 | 2.251e-11 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 2 | 8.684e-12 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 3 | 7.224e-12 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 4 | 1.042e-10 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 0 | 7.633e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 1 | 1.249e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 2 | 7.772e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 3 | 6.661e-16 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 4 | 2.276e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 0 | 3.580e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 1 | 1.998e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 2 | 1.749e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 3 | 1.110e-15 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 4 | 8.216e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 0 | 3.254e-13 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 1 | 6.414e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 2 | 1.793e-13 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 3 | 1.469e-13 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 4 | 3.743e-13 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 0 | 5.412e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 1 | 7.494e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 2 | 9.714e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 3 | 4.718e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 4 | 8.327e-16 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 0 | 3.372e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 1 | 4.385e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 2 | 2.762e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 3 | 1.721e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 4 | 8.826e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 0 | 1.943e-10 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 1 | 5.050e-11 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 2 | 3.197e-11 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 3 | 2.457e-11 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 4 | 1.185e-10 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 0 | 9.714e-16 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 1 | 8.882e-16 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 2 | 2.359e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 3 | 6.661e-16 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 4 | 7.772e-16 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 0 | 2.720e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 1 | 8.604e-16 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 2 | 3.220e-15 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 3 | 9.992e-16 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 4 | 9.437e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 0 | 3.122e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 1 | 1.640e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 2 | 1.588e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 3 | 1.059e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 4 | 7.240e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 0 | 1.138e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 1 | 4.441e-16 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 2 | 8.465e-16 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 3 | 4.441e-16 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 4 | 9.437e-16 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 0 | 1.749e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 1 | 1.554e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 2 | 1.610e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 3 | 3.386e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 4 | 1.077e-14 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 0 | 2.859e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 1 | 5.829e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 2 | 3.969e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 3 | 7.994e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 4 | 3.997e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 0 | 8.327e-17 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 1 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 2 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 3 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 1 | 2.220e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 2 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 3 | 1.665e-16 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 4 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 0 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 1 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 2 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 3 | 5.551e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 4 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 0 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 1 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 2 | 2.776e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 3 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 0 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 1 | 0.000e+00 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 2 | 6.939e-18 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 3 | 5.551e-17 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 0 | 8.811e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 1 | 1.594e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 2 | 4.751e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 3 | 3.341e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 4 | 6.720e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 0 | 5.301e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 1 | 1.110e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 2 | 1.332e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 3 | 1.943e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 4 | 2.498e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 0 | 7.772e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 1 | 3.331e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 2 | 7.772e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 3 | 9.992e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 4 | 2.165e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 0 | 8.404e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 1 | 8.249e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 2 | 2.269e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 3 | 4.180e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 4 | 4.019e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 0 | 5.995e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 1 | 1.193e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 2 | 2.776e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 3 | 2.109e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 4 | 8.327e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 0 | 1.055e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 1 | 1.138e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 2 | 8.882e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 3 | 6.106e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 4 | 8.327e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 0 | 3.066e-11 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 1 | 4.012e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 2 | 1.180e-11 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 3 | 2.052e-11 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 4 | 1.046e-11 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 0 | 3.664e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 1 | 4.441e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 2 | 2.609e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 3 | 4.552e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 4 | 1.527e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 0 | 2.776e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 1 | 1.166e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 2 | 2.470e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 3 | 5.551e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 4 | 4.718e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 0 | 8.399e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 1 | 1.906e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 2 | 3.924e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 3 | 7.601e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 4 | 3.451e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 0 | 2.998e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 1 | 5.551e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 2 | 1.332e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 3 | 3.053e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 4 | 1.360e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 0 | 6.661e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 1 | 2.942e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 2 | 4.996e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 3 | 8.882e-16 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 4 | 2.776e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 0 | 2.554e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 1 | 1.471e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 2 | 3.331e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 3 | 7.772e-16 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 4 | 1.332e-15 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 0 | 5.551e-17 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 1 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 2 | 5.551e-17 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 0 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 1 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 2 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 0 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 1 | 5.551e-17 | PASS |
| Q2/QW | multiscale | one_shell | direct | 2 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 3 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 0 | 0.000e+00 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 1 | 2.776e-17 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 2 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 3 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 4 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 0 | 5.551e-17 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 1 | 2.776e-17 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 2 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 3 | 1.110e-16 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 4 | 1.110e-16 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 0 | 2.711e-11 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 1 | 1.438e-11 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 2 | 4.960e-12 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 3 | 6.015e-12 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 4 | 2.492e-11 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 0 | 1.465e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 1 | 7.105e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 2 | 8.882e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 3 | 3.553e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 4 | 1.465e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 0 | 9.770e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 1 | 7.550e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 2 | 7.994e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 3 | 2.887e-15 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 4 | 7.105e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 0 | 1.643e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 1 | 1.252e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 2 | 7.905e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 3 | 1.421e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 4 | 5.773e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 0 | 3.553e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 1 | 9.770e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 2 | 9.326e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 3 | 6.217e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 4 | 1.021e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 0 | 2.665e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 1 | 9.770e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 2 | 2.220e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 3 | 3.109e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 4 | 1.066e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 0 | 6.122e-11 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 1 | 1.786e-11 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 2 | 8.565e-12 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 3 | 8.017e-11 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 4 | 2.405e-11 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 0 | 6.217e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 1 | 1.243e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 2 | 7.550e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 3 | 2.665e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 4 | 5.329e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 0 | 7.105e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 1 | 3.553e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 2 | 5.773e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 3 | 6.217e-15 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 4 | 5.329e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 0 | 5.080e-13 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 1 | 6.048e-13 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 2 | 6.417e-13 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 3 | 5.498e-13 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 4 | 4.663e-13 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 0 | 1.066e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 1 | 3.553e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 2 | 9.326e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 3 | 3.553e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 4 | 5.329e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 0 | 7.105e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 1 | 4.441e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 2 | 1.776e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 3 | 7.105e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 4 | 7.105e-15 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 0 | 1.891e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 1 | 2.082e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 2 | 2.862e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 3 | 2.498e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 4 | 1.874e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 0 | 1.266e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 1 | 1.804e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 2 | 1.769e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 3 | 1.735e-16 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 4 | 1.665e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 0 | 1.180e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 1 | 1.804e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 2 | 2.047e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 3 | 1.596e-16 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 4 | 1.804e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 0 | 9.021e-17 | PASS |
| Q2/QW | negative_control | one_shell | direct | 1 | 6.939e-17 | PASS |
| Q2/QW | negative_control | one_shell | direct | 2 | 4.163e-17 | PASS |
| Q2/QW | negative_control | one_shell | direct | 3 | 1.145e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 4 | 8.327e-17 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 0 | 1.943e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 1 | 6.939e-17 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 2 | 1.735e-16 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 3 | 8.327e-17 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 4 | 3.322e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 0 | 1.943e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 1 | 7.286e-17 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 2 | 1.388e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 3 | 1.180e-16 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 4 | 2.758e-16 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 0 | 2.184e-10 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 1 | 4.067e-11 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 2 | 4.719e-11 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 3 | 6.132e-11 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 4 | 3.424e-10 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 0 | 3.386e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 1 | 3.608e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 2 | 7.050e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 3 | 4.108e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 4 | 9.104e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 0 | 6.772e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 1 | 2.165e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 2 | 1.699e-14 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 3 | 3.775e-15 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 4 | 4.774e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 0 | 2.493e-12 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 1 | 2.793e-13 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 2 | 1.564e-12 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 3 | 1.070e-12 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 4 | 6.719e-13 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 0 | 1.971e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 1 | 1.332e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 2 | 2.109e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 3 | 2.109e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 4 | 2.803e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 0 | 2.581e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 1 | 3.331e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 2 | 7.994e-15 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 3 | 1.033e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 4 | 1.665e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 0 | 7.435e-10 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 1 | 1.293e-10 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 2 | 1.216e-10 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 3 | 1.295e-10 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 4 | 2.107e-10 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 0 | 5.662e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 1 | 4.663e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 2 | 6.217e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 3 | 5.995e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 4 | 1.776e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 0 | 9.437e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 1 | 2.998e-15 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 2 | 2.265e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 3 | 1.110e-14 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 4 | 4.219e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 0 | 2.630e-11 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 1 | 2.343e-12 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 2 | 5.433e-12 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 3 | 1.788e-12 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 4 | 1.449e-11 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 0 | 2.331e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 1 | 2.609e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 2 | 2.665e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 3 | 1.776e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 4 | 1.776e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 0 | 7.994e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 1 | 5.718e-15 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 2 | 3.575e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 3 | 1.776e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 4 | 2.265e-14 | PASS |

parity comparisons: 540, failures: 0


## Status counts

| status | count |
|---|---|
| ok | 1080 |

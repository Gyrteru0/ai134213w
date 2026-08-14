# Gate 1 aggregate

records: 672  ok: 672  rejected/error: 0


## Test RMSE by configuration

| target | geometry | param | solver | seeds | train | val | test | acc | rej | wall s | max cond |
|---|---|---|---|---|---|---|---|---|---|---|---|
| affine | multishell_condopt | A0 | direct | 3 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| affine | multishell_condopt | A0 | fixed_gn | 3 | 0.01446 | 0.01600 | 0.01545 | 8.0 | 0.0 | 1.29 | 1.18e+02 |
| affine | multishell_condopt | A0 | trust_lm | 3 | 0.00011 | 0.00012 | 0.00012 | 8.0 | 0.0 | 1.30 | 1.18e+02 |
| affine | multishell_condopt | Q1 | direct | 3 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| affine | multishell_condopt | Q1 | fixed_gn | 3 | 0.01446 | 0.01600 | 0.01545 | 8.0 | 0.0 | 1.25 | 1.18e+02 |
| affine | multishell_condopt | Q1 | trust_lm | 3 | 0.00011 | 0.00012 | 0.00012 | 8.0 | 0.0 | 1.26 | 1.18e+02 |
| affine | multishell_condopt | Q2 | direct | 3 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| affine | multishell_condopt | Q2 | fixed_gn | 3 | 0.00843 | 0.00930 | 0.00900 | 8.0 | 0.0 | 1.33 | 1.18e+02 |
| affine | multishell_condopt | Q2 | trust_lm | 3 | 0.00023 | 0.00026 | 0.00025 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| affine | multishell_condopt | QW | direct | 3 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| affine | multishell_condopt | QW | fixed_gn | 3 | 0.00843 | 0.00930 | 0.00900 | 8.0 | 0.0 | 1.26 | 1.18e+02 |
| affine | multishell_condopt | QW | trust_lm | 3 | 0.00023 | 0.00026 | 0.00025 | 8.0 | 0.0 | 1.29 | 1.18e+02 |
| affine | multishell_fixed | A0 | direct | 4 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.09 | 8.28e+02 |
| affine | multishell_fixed | A0 | fixed_gn | 3 | 0.00685 | 0.00767 | 0.00736 | 8.0 | 0.0 | 1.31 | 1.06e+03 |
| affine | multishell_fixed | A0 | trust_lm | 4 | 0.00001 | 0.00001 | 0.00001 | 7.5 | 0.0 | 1.08 | 8.28e+02 |
| affine | multishell_fixed | Q1 | direct | 3 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| affine | multishell_fixed | Q1 | fixed_gn | 3 | 0.00685 | 0.00767 | 0.00736 | 8.0 | 0.0 | 1.30 | 1.06e+03 |
| affine | multishell_fixed | Q1 | trust_lm | 3 | 0.00001 | 0.00002 | 0.00002 | 8.0 | 0.0 | 1.31 | 1.06e+03 |
| affine | multishell_fixed | Q2 | direct | 3 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| affine | multishell_fixed | Q2 | fixed_gn | 3 | 0.00668 | 0.00738 | 0.00714 | 8.0 | 0.0 | 1.33 | 1.06e+03 |
| affine | multishell_fixed | Q2 | trust_lm | 3 | 0.00008 | 0.00009 | 0.00009 | 8.0 | 0.0 | 1.34 | 1.06e+03 |
| affine | multishell_fixed | QW | direct | 4 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.09 | 8.28e+02 |
| affine | multishell_fixed | QW | fixed_gn | 3 | 0.00668 | 0.00738 | 0.00714 | 8.0 | 0.0 | 1.34 | 1.06e+03 |
| affine | multishell_fixed | QW | trust_lm | 4 | 0.00006 | 0.00007 | 0.00007 | 7.5 | 0.0 | 1.04 | 8.28e+02 |
| affine | one_shell | A0 | direct | 4 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.65 | 1.00e+00 |
| affine | one_shell | A0 | fixed_gn | 3 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.81 | 1.00e+00 |
| affine | one_shell | A0 | trust_lm | 4 | 0.00000 | 0.00000 | 0.00000 | 6.8 | 0.8 | 0.82 | 1.00e+00 |
| affine | one_shell | Q1 | direct | 3 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| affine | one_shell | Q1 | fixed_gn | 3 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.72 | 1.00e+00 |
| affine | one_shell | Q1 | trust_lm | 3 | 0.00000 | 0.00000 | 0.00000 | 7.0 | 1.0 | 1.09 | 1.00e+00 |
| affine | one_shell | Q2 | direct | 3 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| affine | one_shell | Q2 | fixed_gn | 3 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.75 | 1.00e+00 |
| affine | one_shell | Q2 | trust_lm | 3 | 0.00000 | 0.00000 | 0.00000 | 6.0 | 2.0 | 1.30 | 1.00e+00 |
| affine | one_shell | QW | direct | 4 | 0.00000 | 0.00000 | 0.00000 | 1.0 | 0.0 | 0.04 | 1.00e+00 |
| affine | one_shell | QW | fixed_gn | 3 | 0.00000 | 0.00000 | 0.00000 | 8.0 | 0.0 | 0.73 | 1.00e+00 |
| affine | one_shell | QW | trust_lm | 4 | 0.00000 | 0.00000 | 0.00000 | 6.0 | 1.5 | 0.95 | 1.00e+00 |
| interaction | multishell_condopt | A0 | direct | 3 | 0.32627 | 0.33783 | 0.33761 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| interaction | multishell_condopt | A0 | fixed_gn | 3 | 0.32718 | 0.33597 | 0.33578 | 8.0 | 0.0 | 1.35 | 1.18e+02 |
| interaction | multishell_condopt | A0 | trust_lm | 3 | 0.32666 | 0.33706 | 0.33704 | 8.0 | 0.0 | 1.38 | 1.18e+02 |
| interaction | multishell_condopt | Q1 | direct | 3 | 0.32627 | 0.33783 | 0.33761 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| interaction | multishell_condopt | Q1 | fixed_gn | 3 | 0.32718 | 0.33597 | 0.33578 | 8.0 | 0.0 | 1.33 | 1.18e+02 |
| interaction | multishell_condopt | Q1 | trust_lm | 3 | 0.32666 | 0.33706 | 0.33704 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| interaction | multishell_condopt | Q2 | direct | 3 | 0.32627 | 0.33782 | 0.33761 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| interaction | multishell_condopt | Q2 | fixed_gn | 3 | 0.32746 | 0.33566 | 0.33561 | 8.0 | 0.0 | 1.27 | 1.18e+02 |
| interaction | multishell_condopt | Q2 | trust_lm | 3 | 0.32669 | 0.33698 | 0.33679 | 8.0 | 0.0 | 1.29 | 1.18e+02 |
| interaction | multishell_condopt | QW | direct | 3 | 0.32627 | 0.33782 | 0.33761 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| interaction | multishell_condopt | QW | fixed_gn | 3 | 0.32746 | 0.33566 | 0.33561 | 8.0 | 0.0 | 1.33 | 1.18e+02 |
| interaction | multishell_condopt | QW | trust_lm | 3 | 0.32669 | 0.33698 | 0.33679 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| interaction | multishell_fixed | A0 | direct | 4 | 0.32484 | 0.33365 | 0.33801 | 1.0 | 0.0 | 0.10 | 8.28e+02 |
| interaction | multishell_fixed | A0 | fixed_gn | 3 | 0.32696 | 0.33657 | 0.33619 | 8.0 | 0.0 | 1.35 | 1.06e+03 |
| interaction | multishell_fixed | A0 | trust_lm | 4 | 0.32535 | 0.33256 | 0.33756 | 7.5 | 0.0 | 1.09 | 8.28e+02 |
| interaction | multishell_fixed | Q1 | direct | 3 | 0.32630 | 0.33778 | 0.33759 | 1.0 | 0.0 | 0.12 | 1.06e+03 |
| interaction | multishell_fixed | Q1 | fixed_gn | 3 | 0.32696 | 0.33657 | 0.33619 | 8.0 | 0.0 | 1.36 | 1.06e+03 |
| interaction | multishell_fixed | Q1 | trust_lm | 3 | 0.32670 | 0.33701 | 0.33702 | 8.0 | 0.0 | 1.32 | 1.06e+03 |
| interaction | multishell_fixed | Q2 | direct | 3 | 0.32630 | 0.33778 | 0.33759 | 1.0 | 0.0 | 0.12 | 1.06e+03 |
| interaction | multishell_fixed | Q2 | fixed_gn | 3 | 0.32726 | 0.33596 | 0.33576 | 8.0 | 0.0 | 1.73 | 1.06e+03 |
| interaction | multishell_fixed | Q2 | trust_lm | 3 | 0.32670 | 0.33697 | 0.33690 | 8.0 | 0.0 | 1.81 | 1.06e+03 |
| interaction | multishell_fixed | QW | direct | 4 | 0.32484 | 0.33365 | 0.33800 | 1.0 | 0.0 | 0.09 | 8.28e+02 |
| interaction | multishell_fixed | QW | fixed_gn | 3 | 0.32726 | 0.33596 | 0.33576 | 8.0 | 0.0 | 1.30 | 1.06e+03 |
| interaction | multishell_fixed | QW | trust_lm | 4 | 0.32535 | 0.33253 | 0.33747 | 7.5 | 0.0 | 0.98 | 8.28e+02 |
| interaction | one_shell | A0 | direct | 4 | 0.32838 | 0.32800 | 0.33496 | 1.0 | 0.0 | 0.04 | 1.00e+00 |
| interaction | one_shell | A0 | fixed_gn | 3 | 0.32943 | 0.33320 | 0.33452 | 8.0 | 0.0 | 0.77 | 1.00e+00 |
| interaction | one_shell | A0 | trust_lm | 4 | 0.32838 | 0.32800 | 0.33496 | 7.5 | 0.0 | 0.54 | 1.00e+00 |
| interaction | one_shell | Q1 | direct | 3 | 0.32943 | 0.33320 | 0.33452 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| interaction | one_shell | Q1 | fixed_gn | 3 | 0.32943 | 0.33320 | 0.33452 | 8.0 | 0.0 | 0.70 | 1.00e+00 |
| interaction | one_shell | Q1 | trust_lm | 3 | 0.32943 | 0.33320 | 0.33452 | 8.0 | 0.0 | 0.74 | 1.00e+00 |
| interaction | one_shell | Q2 | direct | 3 | 0.32943 | 0.33320 | 0.33452 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| interaction | one_shell | Q2 | fixed_gn | 3 | 0.32943 | 0.33320 | 0.33452 | 8.0 | 0.0 | 0.68 | 1.00e+00 |
| interaction | one_shell | Q2 | trust_lm | 3 | 0.32943 | 0.33320 | 0.33452 | 8.0 | 0.0 | 0.70 | 1.00e+00 |
| interaction | one_shell | QW | direct | 4 | 0.32838 | 0.32800 | 0.33496 | 1.0 | 0.0 | 0.04 | 1.00e+00 |
| interaction | one_shell | QW | fixed_gn | 3 | 0.32943 | 0.33320 | 0.33452 | 8.0 | 0.0 | 0.72 | 1.00e+00 |
| interaction | one_shell | QW | trust_lm | 4 | 0.32838 | 0.32800 | 0.33496 | 7.5 | 0.0 | 0.56 | 1.00e+00 |
| multiscale | multishell_condopt | A0 | direct | 3 | 0.11920 | 0.12969 | 0.12337 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| multiscale | multishell_condopt | A0 | fixed_gn | 3 | 0.14378 | 0.14922 | 0.14726 | 8.0 | 0.0 | 1.27 | 1.18e+02 |
| multiscale | multishell_condopt | A0 | trust_lm | 3 | 0.11947 | 0.12880 | 0.12279 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| multiscale | multishell_condopt | Q1 | direct | 3 | 0.11920 | 0.12969 | 0.12337 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| multiscale | multishell_condopt | Q1 | fixed_gn | 3 | 0.14378 | 0.14922 | 0.14726 | 8.0 | 0.0 | 1.25 | 1.18e+02 |
| multiscale | multishell_condopt | Q1 | trust_lm | 3 | 0.11947 | 0.12880 | 0.12279 | 8.0 | 0.0 | 1.26 | 1.18e+02 |
| multiscale | multishell_condopt | Q2 | direct | 3 | 0.11920 | 0.12969 | 0.12337 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| multiscale | multishell_condopt | Q2 | fixed_gn | 3 | 0.16802 | 0.17414 | 0.17240 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| multiscale | multishell_condopt | Q2 | trust_lm | 3 | 0.11952 | 0.12841 | 0.12262 | 8.0 | 0.0 | 1.43 | 1.18e+02 |
| multiscale | multishell_condopt | QW | direct | 3 | 0.11920 | 0.12969 | 0.12337 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| multiscale | multishell_condopt | QW | fixed_gn | 3 | 0.16802 | 0.17414 | 0.17240 | 8.0 | 0.0 | 1.84 | 1.18e+02 |
| multiscale | multishell_condopt | QW | trust_lm | 3 | 0.11952 | 0.12841 | 0.12262 | 8.0 | 0.0 | 1.30 | 1.18e+02 |
| multiscale | multishell_fixed | A0 | direct | 3 | 0.11543 | 0.12568 | 0.11976 | 1.0 | 0.0 | 0.12 | 1.06e+03 |
| multiscale | multishell_fixed | A0 | fixed_gn | 3 | 0.11906 | 0.12557 | 0.12200 | 8.0 | 0.0 | 1.27 | 1.06e+03 |
| multiscale | multishell_fixed | A0 | trust_lm | 3 | 0.11569 | 0.12481 | 0.11921 | 8.0 | 0.0 | 1.32 | 1.06e+03 |
| multiscale | multishell_fixed | Q1 | direct | 3 | 0.11543 | 0.12568 | 0.11976 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| multiscale | multishell_fixed | Q1 | fixed_gn | 3 | 0.11906 | 0.12557 | 0.12200 | 8.0 | 0.0 | 1.33 | 1.06e+03 |
| multiscale | multishell_fixed | Q1 | trust_lm | 3 | 0.11569 | 0.12481 | 0.11921 | 8.0 | 0.0 | 1.32 | 1.06e+03 |
| multiscale | multishell_fixed | Q2 | direct | 3 | 0.11543 | 0.12568 | 0.11976 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| multiscale | multishell_fixed | Q2 | fixed_gn | 3 | 0.14242 | 0.14786 | 0.14609 | 8.0 | 0.0 | 1.32 | 1.06e+03 |
| multiscale | multishell_fixed | Q2 | trust_lm | 3 | 0.11570 | 0.12467 | 0.11912 | 8.0 | 0.0 | 1.27 | 1.06e+03 |
| multiscale | multishell_fixed | QW | direct | 3 | 0.11543 | 0.12568 | 0.11976 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| multiscale | multishell_fixed | QW | fixed_gn | 3 | 0.14242 | 0.14786 | 0.14609 | 8.0 | 0.0 | 1.28 | 1.06e+03 |
| multiscale | multishell_fixed | QW | trust_lm | 3 | 0.11570 | 0.12467 | 0.11912 | 8.0 | 0.0 | 1.28 | 1.06e+03 |
| multiscale | one_shell | A0 | direct | 3 | 0.20064 | 0.20490 | 0.20273 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| multiscale | one_shell | A0 | fixed_gn | 3 | 0.20064 | 0.20490 | 0.20273 | 8.0 | 0.0 | 0.79 | 1.00e+00 |
| multiscale | one_shell | A0 | trust_lm | 3 | 0.20064 | 0.20490 | 0.20273 | 8.0 | 0.0 | 0.75 | 1.00e+00 |
| multiscale | one_shell | Q1 | direct | 3 | 0.20064 | 0.20490 | 0.20273 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| multiscale | one_shell | Q1 | fixed_gn | 3 | 0.20064 | 0.20490 | 0.20273 | 8.0 | 0.0 | 0.72 | 1.00e+00 |
| multiscale | one_shell | Q1 | trust_lm | 3 | 0.20064 | 0.20490 | 0.20273 | 8.0 | 0.0 | 0.72 | 1.00e+00 |
| multiscale | one_shell | Q2 | direct | 3 | 0.20064 | 0.20490 | 0.20273 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| multiscale | one_shell | Q2 | fixed_gn | 3 | 0.20064 | 0.20490 | 0.20273 | 8.0 | 0.0 | 0.71 | 1.00e+00 |
| multiscale | one_shell | Q2 | trust_lm | 3 | 0.20064 | 0.20490 | 0.20273 | 8.0 | 0.0 | 0.70 | 1.00e+00 |
| multiscale | one_shell | QW | direct | 3 | 0.20064 | 0.20490 | 0.20273 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| multiscale | one_shell | QW | fixed_gn | 3 | 0.20064 | 0.20490 | 0.20273 | 8.0 | 0.0 | 0.69 | 1.00e+00 |
| multiscale | one_shell | QW | trust_lm | 3 | 0.20064 | 0.20490 | 0.20273 | 8.0 | 0.0 | 0.68 | 1.00e+00 |
| negative_control | multishell_condopt | A0 | direct | 3 | 0.98532 | 1.01164 | 1.01471 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| negative_control | multishell_condopt | A0 | fixed_gn | 3 | 0.98766 | 1.00562 | 1.00966 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| negative_control | multishell_condopt | A0 | trust_lm | 3 | 0.98630 | 1.00998 | 1.01358 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| negative_control | multishell_condopt | Q1 | direct | 3 | 0.98532 | 1.01164 | 1.01471 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| negative_control | multishell_condopt | Q1 | fixed_gn | 3 | 0.98766 | 1.00562 | 1.00966 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| negative_control | multishell_condopt | Q1 | trust_lm | 3 | 0.98630 | 1.00998 | 1.01358 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| negative_control | multishell_condopt | Q2 | direct | 3 | 0.98532 | 1.01163 | 1.01470 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| negative_control | multishell_condopt | Q2 | fixed_gn | 3 | 0.98861 | 1.00461 | 1.00887 | 8.0 | 0.0 | 1.27 | 1.18e+02 |
| negative_control | multishell_condopt | Q2 | trust_lm | 3 | 0.98638 | 1.00961 | 1.01284 | 8.0 | 0.0 | 1.27 | 1.18e+02 |
| negative_control | multishell_condopt | QW | direct | 3 | 0.98532 | 1.01163 | 1.01470 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| negative_control | multishell_condopt | QW | fixed_gn | 3 | 0.98861 | 1.00461 | 1.00887 | 8.0 | 0.0 | 1.27 | 1.18e+02 |
| negative_control | multishell_condopt | QW | trust_lm | 3 | 0.98638 | 1.00961 | 1.01284 | 8.0 | 0.0 | 1.27 | 1.18e+02 |
| negative_control | multishell_fixed | A0 | direct | 3 | 0.98535 | 1.01170 | 1.01474 | 1.0 | 0.0 | 0.12 | 1.06e+03 |
| negative_control | multishell_fixed | A0 | fixed_gn | 3 | 0.98693 | 1.00776 | 1.01124 | 8.0 | 0.0 | 1.30 | 1.06e+03 |
| negative_control | multishell_fixed | A0 | trust_lm | 3 | 0.98634 | 1.00998 | 1.01366 | 8.0 | 0.0 | 1.29 | 1.06e+03 |
| negative_control | multishell_fixed | Q1 | direct | 3 | 0.98535 | 1.01170 | 1.01474 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| negative_control | multishell_fixed | Q1 | fixed_gn | 3 | 0.98693 | 1.00776 | 1.01124 | 8.0 | 0.0 | 1.32 | 1.06e+03 |
| negative_control | multishell_fixed | Q1 | trust_lm | 3 | 0.98634 | 1.00998 | 1.01366 | 8.0 | 0.0 | 1.29 | 1.06e+03 |
| negative_control | multishell_fixed | Q2 | direct | 3 | 0.98535 | 1.01169 | 1.01474 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| negative_control | multishell_fixed | Q2 | fixed_gn | 3 | 0.98790 | 1.00562 | 1.00951 | 8.0 | 0.0 | 1.28 | 1.06e+03 |
| negative_control | multishell_fixed | Q2 | trust_lm | 3 | 0.98635 | 1.00981 | 1.01329 | 8.0 | 0.0 | 1.27 | 1.06e+03 |
| negative_control | multishell_fixed | QW | direct | 3 | 0.98535 | 1.01169 | 1.01474 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| negative_control | multishell_fixed | QW | fixed_gn | 3 | 0.98790 | 1.00562 | 1.00951 | 8.0 | 0.0 | 1.26 | 1.06e+03 |
| negative_control | multishell_fixed | QW | trust_lm | 3 | 0.98635 | 1.00981 | 1.01329 | 8.0 | 0.0 | 1.27 | 1.06e+03 |
| negative_control | one_shell | A0 | direct | 3 | 0.99625 | 1.00315 | 1.00354 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| negative_control | one_shell | A0 | fixed_gn | 3 | 0.99625 | 1.00315 | 1.00354 | 8.0 | 0.0 | 0.74 | 1.00e+00 |
| negative_control | one_shell | A0 | trust_lm | 3 | 0.99625 | 1.00315 | 1.00354 | 8.0 | 0.0 | 0.75 | 1.00e+00 |
| negative_control | one_shell | Q1 | direct | 3 | 0.99625 | 1.00315 | 1.00354 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| negative_control | one_shell | Q1 | fixed_gn | 3 | 0.99625 | 1.00315 | 1.00354 | 8.0 | 0.0 | 0.74 | 1.00e+00 |
| negative_control | one_shell | Q1 | trust_lm | 3 | 0.99625 | 1.00315 | 1.00354 | 8.0 | 0.0 | 0.79 | 1.00e+00 |
| negative_control | one_shell | Q2 | direct | 3 | 0.99625 | 1.00315 | 1.00354 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| negative_control | one_shell | Q2 | fixed_gn | 3 | 0.99625 | 1.00315 | 1.00354 | 8.0 | 0.0 | 0.75 | 1.00e+00 |
| negative_control | one_shell | Q2 | trust_lm | 3 | 0.99625 | 1.00315 | 1.00354 | 8.0 | 0.0 | 0.81 | 1.00e+00 |
| negative_control | one_shell | QW | direct | 3 | 0.99625 | 1.00315 | 1.00354 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| negative_control | one_shell | QW | fixed_gn | 3 | 0.99625 | 1.00315 | 1.00354 | 8.0 | 0.0 | 0.75 | 1.00e+00 |
| negative_control | one_shell | QW | trust_lm | 3 | 0.99625 | 1.00315 | 1.00354 | 8.0 | 0.0 | 0.84 | 1.00e+00 |
| rotated_ridge | multishell_condopt | A0 | direct | 3 | 0.08858 | 0.09063 | 0.08887 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| rotated_ridge | multishell_condopt | A0 | fixed_gn | 3 | 0.08892 | 0.09042 | 0.08860 | 8.0 | 0.0 | 1.31 | 1.18e+02 |
| rotated_ridge | multishell_condopt | A0 | trust_lm | 3 | 0.08863 | 0.09071 | 0.08879 | 8.0 | 0.0 | 1.33 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q1 | direct | 3 | 0.08858 | 0.09063 | 0.08887 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q1 | fixed_gn | 3 | 0.08892 | 0.09042 | 0.08860 | 8.0 | 0.0 | 1.31 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q1 | trust_lm | 3 | 0.08863 | 0.09071 | 0.08879 | 8.0 | 0.0 | 1.30 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q2 | direct | 3 | 0.08858 | 0.09063 | 0.08887 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q2 | fixed_gn | 3 | 0.08887 | 0.09032 | 0.08857 | 8.0 | 0.0 | 1.32 | 1.18e+02 |
| rotated_ridge | multishell_condopt | Q2 | trust_lm | 3 | 0.08864 | 0.09066 | 0.08873 | 8.0 | 0.0 | 1.32 | 1.18e+02 |
| rotated_ridge | multishell_condopt | QW | direct | 3 | 0.08858 | 0.09063 | 0.08887 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| rotated_ridge | multishell_condopt | QW | fixed_gn | 3 | 0.08887 | 0.09032 | 0.08857 | 8.0 | 0.0 | 1.30 | 1.18e+02 |
| rotated_ridge | multishell_condopt | QW | trust_lm | 3 | 0.08864 | 0.09066 | 0.08873 | 8.0 | 0.0 | 1.39 | 1.18e+02 |
| rotated_ridge | multishell_fixed | A0 | direct | 3 | 0.08859 | 0.09061 | 0.08887 | 1.0 | 0.0 | 0.12 | 1.06e+03 |
| rotated_ridge | multishell_fixed | A0 | fixed_gn | 3 | 0.08876 | 0.09051 | 0.08863 | 8.0 | 0.0 | 1.37 | 1.06e+03 |
| rotated_ridge | multishell_fixed | A0 | trust_lm | 3 | 0.08864 | 0.09069 | 0.08879 | 8.0 | 0.0 | 1.34 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q1 | direct | 3 | 0.08859 | 0.09061 | 0.08887 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q1 | fixed_gn | 3 | 0.08876 | 0.09051 | 0.08863 | 8.0 | 0.0 | 1.34 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q1 | trust_lm | 3 | 0.08864 | 0.09069 | 0.08879 | 8.0 | 0.0 | 1.27 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q2 | direct | 3 | 0.08859 | 0.09061 | 0.08887 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q2 | fixed_gn | 3 | 0.08881 | 0.09037 | 0.08857 | 8.0 | 0.0 | 1.28 | 1.06e+03 |
| rotated_ridge | multishell_fixed | Q2 | trust_lm | 3 | 0.08864 | 0.09067 | 0.08876 | 8.0 | 0.0 | 1.32 | 1.06e+03 |
| rotated_ridge | multishell_fixed | QW | direct | 3 | 0.08859 | 0.09061 | 0.08887 | 1.0 | 0.0 | 0.11 | 1.06e+03 |
| rotated_ridge | multishell_fixed | QW | fixed_gn | 3 | 0.08881 | 0.09037 | 0.08857 | 8.0 | 0.0 | 1.36 | 1.06e+03 |
| rotated_ridge | multishell_fixed | QW | trust_lm | 3 | 0.08864 | 0.09067 | 0.08876 | 8.0 | 0.0 | 1.41 | 1.06e+03 |
| rotated_ridge | one_shell | A0 | direct | 3 | 0.09388 | 0.09439 | 0.09449 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| rotated_ridge | one_shell | A0 | fixed_gn | 3 | 0.09388 | 0.09439 | 0.09449 | 8.0 | 0.0 | 0.75 | 1.00e+00 |
| rotated_ridge | one_shell | A0 | trust_lm | 3 | 0.09388 | 0.09439 | 0.09449 | 8.0 | 0.0 | 0.73 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | direct | 3 | 0.09388 | 0.09439 | 0.09449 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | fixed_gn | 3 | 0.09388 | 0.09439 | 0.09449 | 8.0 | 0.0 | 0.70 | 1.00e+00 |
| rotated_ridge | one_shell | Q1 | trust_lm | 3 | 0.09388 | 0.09439 | 0.09449 | 8.0 | 0.0 | 0.89 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | direct | 3 | 0.09388 | 0.09439 | 0.09449 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | fixed_gn | 3 | 0.09388 | 0.09439 | 0.09449 | 8.0 | 0.0 | 0.75 | 1.00e+00 |
| rotated_ridge | one_shell | Q2 | trust_lm | 3 | 0.09388 | 0.09439 | 0.09449 | 8.0 | 0.0 | 0.76 | 1.00e+00 |
| rotated_ridge | one_shell | QW | direct | 3 | 0.09388 | 0.09439 | 0.09449 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| rotated_ridge | one_shell | QW | fixed_gn | 3 | 0.09388 | 0.09439 | 0.09449 | 8.0 | 0.0 | 0.69 | 1.00e+00 |
| rotated_ridge | one_shell | QW | trust_lm | 3 | 0.09388 | 0.09439 | 0.09449 | 8.0 | 0.0 | 0.72 | 1.00e+00 |
| smooth_additive | multishell_condopt | A0 | direct | 3 | 0.08657 | 0.09543 | 0.09352 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| smooth_additive | multishell_condopt | A0 | fixed_gn | 3 | 0.08691 | 0.09501 | 0.09311 | 8.0 | 0.0 | 1.31 | 1.18e+02 |
| smooth_additive | multishell_condopt | A0 | trust_lm | 3 | 0.08665 | 0.09544 | 0.09333 | 8.0 | 0.0 | 1.35 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q1 | direct | 3 | 0.08657 | 0.09543 | 0.09352 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q1 | fixed_gn | 3 | 0.08691 | 0.09501 | 0.09311 | 8.0 | 0.0 | 1.27 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q1 | trust_lm | 3 | 0.08665 | 0.09544 | 0.09333 | 8.0 | 0.0 | 1.49 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q2 | direct | 3 | 0.08657 | 0.09543 | 0.09352 | 1.0 | 0.0 | 0.12 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q2 | fixed_gn | 3 | 0.08699 | 0.09480 | 0.09292 | 8.0 | 0.0 | 1.29 | 1.18e+02 |
| smooth_additive | multishell_condopt | Q2 | trust_lm | 3 | 0.08667 | 0.09530 | 0.09320 | 8.0 | 0.0 | 1.34 | 1.18e+02 |
| smooth_additive | multishell_condopt | QW | direct | 3 | 0.08657 | 0.09543 | 0.09352 | 1.0 | 0.0 | 0.11 | 1.18e+02 |
| smooth_additive | multishell_condopt | QW | fixed_gn | 3 | 0.08699 | 0.09480 | 0.09292 | 8.0 | 0.0 | 1.28 | 1.18e+02 |
| smooth_additive | multishell_condopt | QW | trust_lm | 3 | 0.08667 | 0.09530 | 0.09320 | 8.0 | 0.0 | 1.29 | 1.18e+02 |
| smooth_additive | multishell_fixed | A0 | direct | 4 | 0.08028 | 0.08657 | 0.08630 | 1.0 | 0.0 | 0.09 | 8.28e+02 |
| smooth_additive | multishell_fixed | A0 | fixed_gn | 3 | 0.08683 | 0.09521 | 0.09328 | 8.0 | 0.0 | 1.32 | 1.06e+03 |
| smooth_additive | multishell_fixed | A0 | trust_lm | 4 | 0.08036 | 0.08665 | 0.08613 | 7.5 | 0.0 | 1.09 | 8.28e+02 |
| smooth_additive | multishell_fixed | Q1 | direct | 3 | 0.08658 | 0.09540 | 0.09354 | 1.0 | 0.0 | 0.12 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q1 | fixed_gn | 3 | 0.08683 | 0.09521 | 0.09328 | 8.0 | 0.0 | 1.36 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q1 | trust_lm | 3 | 0.08667 | 0.09542 | 0.09335 | 8.0 | 0.0 | 1.34 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q2 | direct | 3 | 0.08658 | 0.09540 | 0.09354 | 1.0 | 0.0 | 0.12 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q2 | fixed_gn | 3 | 0.08695 | 0.09493 | 0.09303 | 8.0 | 0.0 | 1.29 | 1.06e+03 |
| smooth_additive | multishell_fixed | Q2 | trust_lm | 3 | 0.08667 | 0.09535 | 0.09328 | 8.0 | 0.0 | 1.29 | 1.06e+03 |
| smooth_additive | multishell_fixed | QW | direct | 4 | 0.08028 | 0.08657 | 0.08630 | 1.0 | 0.0 | 0.09 | 8.28e+02 |
| smooth_additive | multishell_fixed | QW | fixed_gn | 3 | 0.08695 | 0.09493 | 0.09303 | 8.0 | 0.0 | 1.26 | 1.06e+03 |
| smooth_additive | multishell_fixed | QW | trust_lm | 4 | 0.08036 | 0.08659 | 0.08609 | 7.5 | 0.0 | 1.02 | 8.28e+02 |
| smooth_additive | one_shell | A0 | direct | 4 | 0.12711 | 0.13111 | 0.13033 | 1.0 | 0.0 | 0.04 | 1.00e+00 |
| smooth_additive | one_shell | A0 | fixed_gn | 3 | 0.12910 | 0.13298 | 0.13376 | 8.0 | 0.0 | 0.73 | 1.00e+00 |
| smooth_additive | one_shell | A0 | trust_lm | 4 | 0.12711 | 0.13111 | 0.13033 | 7.5 | 0.0 | 0.59 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | direct | 3 | 0.12910 | 0.13298 | 0.13376 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | fixed_gn | 3 | 0.12910 | 0.13298 | 0.13376 | 8.0 | 0.0 | 0.74 | 1.00e+00 |
| smooth_additive | one_shell | Q1 | trust_lm | 3 | 0.12910 | 0.13298 | 0.13376 | 8.0 | 0.0 | 0.79 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | direct | 3 | 0.12910 | 0.13298 | 0.13376 | 1.0 | 0.0 | 0.05 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | fixed_gn | 3 | 0.12910 | 0.13298 | 0.13376 | 8.0 | 0.0 | 0.75 | 1.00e+00 |
| smooth_additive | one_shell | Q2 | trust_lm | 3 | 0.12910 | 0.13298 | 0.13376 | 8.0 | 0.0 | 0.73 | 1.00e+00 |
| smooth_additive | one_shell | QW | direct | 4 | 0.12711 | 0.13111 | 0.13033 | 1.0 | 0.0 | 0.04 | 1.00e+00 |
| smooth_additive | one_shell | QW | fixed_gn | 3 | 0.12910 | 0.13298 | 0.13376 | 8.0 | 0.0 | 0.70 | 1.00e+00 |
| smooth_additive | one_shell | QW | trust_lm | 4 | 0.12711 | 0.13111 | 0.13033 | 7.5 | 0.0 | 0.62 | 1.00e+00 |

## Required parity (spec §17): max |pred difference| < 1e-9

| pair | target | geometry | solver | seed | max abs diff | pass |
|---|---|---|---|---|---|---|
| A0/Q1 | affine | one_shell | fixed_gn | 0 | 1.978e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 1 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | fixed_gn | 2 | 8.882e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 0 | 3.856e+00 | FAIL |
| A0/Q1 | affine | one_shell | trust_lm | 1 | 2.220e-16 | PASS |
| A0/Q1 | affine | one_shell | trust_lm | 2 | 1.110e-16 | PASS |
| Q2/QW | affine | one_shell | fixed_gn | 0 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | fixed_gn | 1 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | fixed_gn | 2 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | trust_lm | 0 | 3.856e+00 | FAIL |
| Q2/QW | affine | one_shell | trust_lm | 1 | 0.000e+00 | PASS |
| Q2/QW | affine | one_shell | trust_lm | 2 | 0.000e+00 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 0 | 3.109e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 1 | 5.745e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | fixed_gn | 2 | 2.665e-15 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 0 | 3.856e+00 | FAIL |
| A0/Q1 | affine | multishell_fixed | trust_lm | 1 | 4.441e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | trust_lm | 2 | 9.992e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 0 | 8.882e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 1 | 2.220e-16 | PASS |
| Q2/QW | affine | multishell_fixed | fixed_gn | 2 | 6.106e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 0 | 3.856e+00 | FAIL |
| Q2/QW | affine | multishell_fixed | trust_lm | 1 | 8.882e-16 | PASS |
| Q2/QW | affine | multishell_fixed | trust_lm | 2 | 8.049e-16 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 0 | 3.553e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 1 | 4.885e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | fixed_gn | 2 | 1.776e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 0 | 1.776e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 1 | 4.385e-15 | PASS |
| A0/Q1 | affine | multishell_condopt | trust_lm | 2 | 2.220e-15 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 0 | 8.882e-16 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 1 | 6.661e-16 | PASS |
| Q2/QW | affine | multishell_condopt | fixed_gn | 2 | 8.882e-16 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 0 | 2.887e-15 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 1 | 2.109e-15 | PASS |
| Q2/QW | affine | multishell_condopt | trust_lm | 2 | 1.332e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 0 | 4.841e-14 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 1 | 4.990e-14 | PASS |
| A0/Q1 | smooth_additive | one_shell | fixed_gn | 2 | 4.385e-14 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 0 | 1.595e+00 | FAIL |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 1 | 1.398e-11 | PASS |
| A0/Q1 | smooth_additive | one_shell | trust_lm | 2 | 2.435e-13 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 0 | 1.799e-14 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 1 | 4.730e-14 | PASS |
| Q2/QW | smooth_additive | one_shell | fixed_gn | 2 | 1.643e-14 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 0 | 1.595e+00 | FAIL |
| Q2/QW | smooth_additive | one_shell | trust_lm | 1 | 1.851e-12 | PASS |
| Q2/QW | smooth_additive | one_shell | trust_lm | 2 | 1.438e-13 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 0 | 7.327e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 1 | 3.866e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | fixed_gn | 2 | 8.105e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 0 | 1.679e+00 | FAIL |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 1 | 4.226e-12 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | trust_lm | 2 | 3.486e-12 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 0 | 1.554e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 1 | 1.887e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | fixed_gn | 2 | 2.776e-15 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 0 | 1.679e+00 | FAIL |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 1 | 5.136e-13 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | trust_lm | 2 | 4.060e-13 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 0 | 1.338e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 1 | 1.277e-14 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | fixed_gn | 2 | 8.660e-15 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 0 | 1.397e-12 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 1 | 3.277e-12 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | trust_lm | 2 | 2.342e-12 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 0 | 2.665e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 1 | 4.996e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | fixed_gn | 2 | 1.887e-15 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 0 | 9.294e-13 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 1 | 9.442e-13 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | trust_lm | 2 | 4.938e-13 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 0 | 5.590e-14 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 1 | 7.808e-14 | PASS |
| A0/Q1 | interaction | one_shell | fixed_gn | 2 | 8.018e-14 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 0 | 3.060e-02 | FAIL |
| A0/Q1 | interaction | one_shell | trust_lm | 1 | 8.147e-12 | PASS |
| A0/Q1 | interaction | one_shell | trust_lm | 2 | 1.902e-11 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 0 | 1.608e-13 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 1 | 4.918e-14 | PASS |
| Q2/QW | interaction | one_shell | fixed_gn | 2 | 6.240e-14 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 0 | 3.060e-02 | FAIL |
| Q2/QW | interaction | one_shell | trust_lm | 1 | 8.254e-12 | PASS |
| Q2/QW | interaction | one_shell | trust_lm | 2 | 1.934e-11 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 0 | 4.971e-14 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 1 | 5.314e-14 | PASS |
| A0/Q1 | interaction | multishell_fixed | fixed_gn | 2 | 4.358e-14 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 0 | 7.422e-02 | FAIL |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 1 | 4.013e-12 | PASS |
| A0/Q1 | interaction | multishell_fixed | trust_lm | 2 | 1.062e-11 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 0 | 1.082e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 1 | 7.605e-15 | PASS |
| Q2/QW | interaction | multishell_fixed | fixed_gn | 2 | 1.085e-14 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 0 | 7.076e-02 | FAIL |
| Q2/QW | interaction | multishell_fixed | trust_lm | 1 | 1.850e-12 | PASS |
| Q2/QW | interaction | multishell_fixed | trust_lm | 2 | 2.208e-12 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 0 | 4.166e-14 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 1 | 2.065e-14 | PASS |
| A0/Q1 | interaction | multishell_condopt | fixed_gn | 2 | 5.515e-14 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 0 | 4.616e-12 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 1 | 8.659e-12 | PASS |
| A0/Q1 | interaction | multishell_condopt | trust_lm | 2 | 4.886e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 0 | 7.924e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 1 | 9.770e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | fixed_gn | 2 | 6.883e-15 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 0 | 2.229e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 1 | 1.212e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | trust_lm | 2 | 1.930e-12 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 0 | 5.318e-14 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 1 | 2.748e-14 | PASS |
| A0/Q1 | rotated_ridge | one_shell | fixed_gn | 2 | 2.864e-14 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 0 | 1.541e-12 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 1 | 2.647e-12 | PASS |
| A0/Q1 | rotated_ridge | one_shell | trust_lm | 2 | 7.363e-13 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 0 | 2.695e-14 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 1 | 1.776e-14 | PASS |
| Q2/QW | rotated_ridge | one_shell | fixed_gn | 2 | 2.531e-14 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 0 | 2.650e-13 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 1 | 2.487e-12 | PASS |
| Q2/QW | rotated_ridge | one_shell | trust_lm | 2 | 9.688e-13 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 0 | 2.137e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 1 | 1.382e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | fixed_gn | 2 | 1.354e-14 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 0 | 1.224e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 1 | 3.748e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | trust_lm | 2 | 2.485e-12 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 0 | 2.165e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 1 | 1.776e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | fixed_gn | 2 | 3.775e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 0 | 6.548e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 1 | 4.579e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | trust_lm | 2 | 2.880e-13 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 0 | 3.164e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 1 | 8.271e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | fixed_gn | 2 | 7.494e-15 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 0 | 1.531e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 1 | 1.654e-12 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | trust_lm | 2 | 1.397e-12 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 0 | 4.108e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 1 | 1.860e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | fixed_gn | 2 | 1.832e-15 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 0 | 5.482e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 1 | 4.658e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | trust_lm | 2 | 7.527e-13 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 0 | 4.663e-14 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 1 | 9.437e-14 | PASS |
| A0/Q1 | multiscale | one_shell | fixed_gn | 2 | 1.571e-14 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 0 | 9.052e-12 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 1 | 9.522e-12 | PASS |
| A0/Q1 | multiscale | one_shell | trust_lm | 2 | 3.210e-13 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 0 | 1.799e-14 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 1 | 4.335e-14 | PASS |
| Q2/QW | multiscale | one_shell | fixed_gn | 2 | 2.648e-14 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 0 | 5.172e-12 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 1 | 6.194e-12 | PASS |
| Q2/QW | multiscale | one_shell | trust_lm | 2 | 3.043e-12 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 0 | 1.599e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 1 | 1.499e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | fixed_gn | 2 | 3.020e-14 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 0 | 3.491e-12 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 1 | 3.697e-12 | PASS |
| A0/Q1 | multiscale | multishell_fixed | trust_lm | 2 | 5.986e-12 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 0 | 4.885e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 1 | 1.588e-14 | PASS |
| Q2/QW | multiscale | multishell_fixed | fixed_gn | 2 | 4.885e-15 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 0 | 6.401e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 1 | 4.414e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | trust_lm | 2 | 7.083e-13 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 0 | 1.821e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 1 | 1.910e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | fixed_gn | 2 | 2.753e-14 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 0 | 1.295e-12 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 1 | 3.213e-12 | PASS |
| A0/Q1 | multiscale | multishell_condopt | trust_lm | 2 | 1.373e-12 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 0 | 6.883e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 1 | 1.310e-14 | PASS |
| Q2/QW | multiscale | multishell_condopt | fixed_gn | 2 | 9.659e-15 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 0 | 9.095e-13 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 1 | 8.864e-13 | PASS |
| Q2/QW | multiscale | multishell_condopt | trust_lm | 2 | 3.726e-13 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 0 | 1.368e-13 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 1 | 2.322e-13 | PASS |
| A0/Q1 | negative_control | one_shell | fixed_gn | 2 | 1.573e-13 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 0 | 9.609e-11 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 1 | 3.299e-11 | PASS |
| A0/Q1 | negative_control | one_shell | trust_lm | 2 | 1.989e-11 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 0 | 2.110e-13 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 1 | 1.470e-13 | PASS |
| Q2/QW | negative_control | one_shell | fixed_gn | 2 | 2.450e-13 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 0 | 3.460e-11 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 1 | 6.310e-12 | PASS |
| Q2/QW | negative_control | one_shell | trust_lm | 2 | 1.117e-11 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 0 | 2.105e-13 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 1 | 3.268e-13 | PASS |
| A0/Q1 | negative_control | multishell_fixed | fixed_gn | 2 | 3.735e-13 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 0 | 1.996e-11 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 1 | 1.045e-11 | PASS |
| A0/Q1 | negative_control | multishell_fixed | trust_lm | 2 | 1.011e-11 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 0 | 5.351e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 1 | 1.343e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | fixed_gn | 2 | 2.742e-14 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 0 | 1.146e-11 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 1 | 4.859e-12 | PASS |
| Q2/QW | negative_control | multishell_fixed | trust_lm | 2 | 3.452e-12 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 0 | 2.873e-13 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 1 | 3.573e-13 | PASS |
| A0/Q1 | negative_control | multishell_condopt | fixed_gn | 2 | 1.336e-13 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 0 | 1.657e-11 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 1 | 1.636e-11 | PASS |
| A0/Q1 | negative_control | multishell_condopt | trust_lm | 2 | 3.703e-11 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 0 | 1.732e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 1 | 3.686e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | fixed_gn | 2 | 4.230e-14 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 0 | 6.207e-12 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 1 | 1.039e-11 | PASS |
| Q2/QW | negative_control | multishell_condopt | trust_lm | 2 | 6.646e-12 | PASS |
| A0/Q1 | affine | one_shell | direct | 0 | 3.856e+00 | FAIL |
| A0/Q1 | affine | one_shell | direct | 1 | 4.441e-15 | PASS |
| A0/Q1 | affine | one_shell | direct | 2 | 2.776e-15 | PASS |
| Q2/QW | affine | one_shell | direct | 0 | 3.856e+00 | FAIL |
| Q2/QW | affine | one_shell | direct | 1 | 4.441e-16 | PASS |
| Q2/QW | affine | one_shell | direct | 2 | 2.220e-16 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 0 | 3.856e+00 | FAIL |
| A0/Q1 | affine | multishell_fixed | direct | 1 | 1.186e-11 | PASS |
| A0/Q1 | affine | multishell_fixed | direct | 2 | 3.950e-12 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 0 | 3.856e+00 | FAIL |
| Q2/QW | affine | multishell_fixed | direct | 1 | 1.423e-13 | PASS |
| Q2/QW | affine | multishell_fixed | direct | 2 | 9.637e-14 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 0 | 1.291e-11 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 1 | 1.269e-11 | PASS |
| A0/Q1 | affine | multishell_condopt | direct | 2 | 4.718e-12 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 0 | 1.580e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 1 | 1.110e-13 | PASS |
| Q2/QW | affine | multishell_condopt | direct | 2 | 1.035e-13 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 0 | 1.595e+00 | FAIL |
| A0/Q1 | smooth_additive | one_shell | direct | 1 | 2.054e-15 | PASS |
| A0/Q1 | smooth_additive | one_shell | direct | 2 | 1.332e-15 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 0 | 1.595e+00 | FAIL |
| Q2/QW | smooth_additive | one_shell | direct | 1 | 6.661e-16 | PASS |
| Q2/QW | smooth_additive | one_shell | direct | 2 | 2.220e-16 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 0 | 1.679e+00 | FAIL |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 1 | 3.220e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_fixed | direct | 2 | 3.053e-11 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 0 | 1.679e+00 | FAIL |
| Q2/QW | smooth_additive | multishell_fixed | direct | 1 | 2.771e-13 | PASS |
| Q2/QW | smooth_additive | multishell_fixed | direct | 2 | 2.087e-13 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 0 | 6.245e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 1 | 8.146e-11 | PASS |
| A0/Q1 | smooth_additive | multishell_condopt | direct | 2 | 6.345e-11 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 0 | 1.947e-12 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 1 | 1.175e-12 | PASS |
| Q2/QW | smooth_additive | multishell_condopt | direct | 2 | 2.011e-12 | PASS |
| A0/Q1 | interaction | one_shell | direct | 0 | 3.060e-02 | FAIL |
| A0/Q1 | interaction | one_shell | direct | 1 | 1.631e-16 | PASS |
| A0/Q1 | interaction | one_shell | direct | 2 | 1.180e-16 | PASS |
| Q2/QW | interaction | one_shell | direct | 0 | 3.060e-02 | FAIL |
| Q2/QW | interaction | one_shell | direct | 1 | 2.949e-17 | PASS |
| Q2/QW | interaction | one_shell | direct | 2 | 3.816e-17 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 0 | 9.139e-02 | FAIL |
| A0/Q1 | interaction | multishell_fixed | direct | 1 | 1.178e-10 | PASS |
| A0/Q1 | interaction | multishell_fixed | direct | 2 | 5.371e-11 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 0 | 9.134e-02 | FAIL |
| Q2/QW | interaction | multishell_fixed | direct | 1 | 5.694e-13 | PASS |
| Q2/QW | interaction | multishell_fixed | direct | 2 | 2.853e-13 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 0 | 3.413e-10 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 1 | 2.225e-10 | PASS |
| A0/Q1 | interaction | multishell_condopt | direct | 2 | 9.317e-11 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 0 | 3.599e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 1 | 4.314e-12 | PASS |
| Q2/QW | interaction | multishell_condopt | direct | 2 | 2.795e-12 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 0 | 1.166e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 1 | 3.164e-15 | PASS |
| A0/Q1 | rotated_ridge | one_shell | direct | 2 | 4.663e-15 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 0 | 2.220e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 1 | 1.110e-16 | PASS |
| Q2/QW | rotated_ridge | one_shell | direct | 2 | 4.441e-16 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 0 | 3.872e-11 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 1 | 1.923e-11 | PASS |
| A0/Q1 | rotated_ridge | multishell_fixed | direct | 2 | 2.187e-11 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 0 | 1.653e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 1 | 7.450e-14 | PASS |
| Q2/QW | rotated_ridge | multishell_fixed | direct | 2 | 1.056e-13 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 0 | 9.423e-11 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 1 | 5.889e-11 | PASS |
| A0/Q1 | rotated_ridge | multishell_condopt | direct | 2 | 2.575e-11 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 0 | 5.792e-13 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 1 | 1.433e-12 | PASS |
| Q2/QW | rotated_ridge | multishell_condopt | direct | 2 | 6.330e-13 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 0 | 3.886e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 1 | 1.887e-15 | PASS |
| A0/Q1 | multiscale | one_shell | direct | 2 | 9.992e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 0 | 3.331e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 1 | 1.665e-16 | PASS |
| Q2/QW | multiscale | one_shell | direct | 2 | 5.551e-17 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 0 | 5.268e-11 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 1 | 5.934e-11 | PASS |
| A0/Q1 | multiscale | multishell_fixed | direct | 2 | 3.497e-11 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 0 | 5.143e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 1 | 1.650e-13 | PASS |
| Q2/QW | multiscale | multishell_fixed | direct | 2 | 3.184e-13 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 0 | 1.061e-10 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 1 | 1.086e-10 | PASS |
| A0/Q1 | multiscale | multishell_condopt | direct | 2 | 7.554e-11 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 0 | 1.887e-12 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 1 | 3.631e-12 | PASS |
| Q2/QW | multiscale | multishell_condopt | direct | 2 | 3.622e-12 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 0 | 2.151e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 1 | 5.204e-16 | PASS |
| A0/Q1 | negative_control | one_shell | direct | 2 | 4.163e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 0 | 5.551e-17 | PASS |
| Q2/QW | negative_control | one_shell | direct | 1 | 1.388e-16 | PASS |
| Q2/QW | negative_control | one_shell | direct | 2 | 1.943e-16 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 0 | 2.696e-10 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 1 | 1.778e-10 | PASS |
| A0/Q1 | negative_control | multishell_fixed | direct | 2 | 3.650e-10 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 0 | 2.582e-12 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 1 | 1.215e-12 | PASS |
| Q2/QW | negative_control | multishell_fixed | direct | 2 | 6.426e-13 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 0 | 8.202e-10 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 1 | 2.266e-10 | PASS |
| A0/Q1 | negative_control | multishell_condopt | direct | 2 | 6.634e-10 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 0 | 1.222e-11 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 1 | 1.725e-11 | PASS |
| Q2/QW | negative_control | multishell_condopt | direct | 2 | 1.106e-11 | PASS |

parity comparisons: 324, failures: 24


## Status counts

| status | count |
|---|---|
| ok | 672 |

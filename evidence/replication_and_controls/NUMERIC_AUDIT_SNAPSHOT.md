# Numeric audit snapshot (generated from stored trajectory-level CSVs)

Recomputed means/SD/exact permutation p/two-sided for late_norm_split; no manual numbers.

## 1UBQ_combined (n rows 24)
| arm | n | init mean | late mean ± SD | R mean ± SD |
|---|---:|---:|---:|---:|
|heat|8|9.051|11.685 ± 1.092|0.486 ± 0.179|
|pressure|8|9.458|9.653 ± 0.795|0.116 ± 0.100|
|sham|8|8.286|9.251 ± 0.917|0.097 ± 0.127|
- exact permutation heat−pressure: abs mean diff=2.0320, count=6/12870, p=0.000466
- exact permutation heat−sham: abs mean diff=2.4333, count=2/12870, p=0.000155

## 1PGB_combined (n rows 24)
| arm | n | init mean | late mean ± SD | R mean ± SD |
|---|---:|---:|---:|---:|
|heat|8|7.624|8.183 ± 2.063|0.275 ± 0.268|
|pressure|8|8.285|8.127 ± 1.288|0.136 ± 0.135|
|sham|8|7.714|8.492 ± 1.528|0.067 ± 0.263|
- exact permutation heat−pressure: abs mean diff=0.0565, count=12194/12870, p=0.947475
- exact permutation heat−sham: abs mean diff=0.3084, count=9422/12870, p=0.732090

## 1VII_combined (n rows 24)
| arm | n | init mean | late mean ± SD | R mean ± SD |
|---|---:|---:|---:|---:|
|heat|8|9.784|12.621 ± 1.823|0.538 ± 0.264|
|pressure|8|10.349|10.449 ± 2.389|0.114 ± 0.169|
|sham|8|9.420|11.024 ± 2.392|0.138 ± 0.240|
- exact permutation heat−pressure: abs mean diff=2.1720, count=798/12870, p=0.062005
- exact permutation heat−sham: abs mean diff=1.5969, count=1986/12870, p=0.154312

## 1CRN_combined (n rows 24)
| arm | n | init mean | late mean ± SD | R mean ± SD |
|---|---:|---:|---:|---:|
|heat|8|6.557|7.330 ± 2.157|0.256 ± 0.172|
|pressure|8|6.278|6.101 ± 1.119|0.024 ± 0.109|
|sham|8|6.332|6.234 ± 1.058|0.197 ± 0.187|
- exact permutation heat−pressure: abs mean diff=1.2288, count=2292/12870, p=0.178089
- exact permutation heat−sham: abs mean diff=1.0955, count=2844/12870, p=0.220979

## Energy gradient summaries (ΔPE, ΔKE, total, per atom; mean±SD)
| file/condition | n | dPE | dKE | dEtotal | dE/atom |
|---|---:|---:|---:|---:|---:|
|energy_matched_energy.csv:heat310|3|10080.421 ± 229.885|6456.143 ± 165.746|16536.565 ± 394.567|0.319 ± 0.006|
|energy_matched_energy.csv:heat320|3|20299.675 ± 240.774|12891.113 ± 50.010|33190.788 ± 273.334|0.641 ± 0.004|
|ubq_energy_gradient_energy.csv:heat310|3|3237.810 ± 90.657|2025.941 ± 45.636|5263.750 ± 111.851|0.325 ± 0.007|
|ubq_energy_gradient_energy.csv:heat320|3|6337.687 ± 31.568|4082.356 ± 25.456|10420.043 ± 54.158|0.643 ± 0.003|
|ubq_energy_gradient_energy.csv:heat420|3|35235.889 ± 171.639|24185.185 ± 101.315|59421.074 ± 261.954|3.667 ± 0.017|
|pgb_energy_gradient_energy.csv:heat310|3|2004.479 ± 28.061|1273.902 ± 58.483|3278.382 ± 84.480|0.304 ± 0.008|
|pgb_energy_gradient_energy.csv:heat320|3|4255.332 ± 97.477|2697.782 ± 65.792|6953.114 ± 163.071|0.645 ± 0.015|
|pgb_energy_gradient_energy.csv:heat420|3|23441.054 ± 69.942|16069.515 ± 48.488|39510.569 ± 117.696|3.663 ± 0.005|
|panel_energy_vii_pgb.csv:1PGB_remote|4|15965.231 ± 176.667|10623.948 ± 103.315|26589.179 ± 260.477|2.469 ± 0.011|
|panel_energy_vii_pgb.csv:1VII_local|4|11997.177 ± 77.229|8016.719 ± 67.341|20013.895 ± 139.705|2.487 ± 0.017|
|panel_energy_vii_pgb.csv:1VII_remote|4|12019.817 ± 100.577|8016.653 ± 82.602|20036.471 ± 172.580|2.489 ± 0.021|

## Mechanism summary recomputed

### ramachandran_basin_per_trajectory.csv
`mean_shift`, `mean_JS`, `mean_basinTV`, `delta_R`, `delta_entropy`

| | protein | cohort | arm|mean_shift | mean_JS | mean_basinTV | delta_R | delta_entropy|
|---|---|---|---|---|---|---|---|
|1CRN | local | heat | 0.0848 | 0.0612 | 0.0618 | 0.001 | -0.0006|
|1CRN | local | pressure | 0.0439 | 0.0344 | 0.0304 | 0.0009 | -0.0024|
|1CRN | local | sham | 0.0816 | 0.058 | 0.0646 | -0.0011 | 0.0003|
|1CRN | remote | heat | 0.1119 | 0.0759 | 0.0786 | -0.0007 | 0.0019|
|1CRN | remote | pressure | 0.0558 | 0.0417 | 0.0351 | -0.0006 | -0.0023|
|1CRN | remote | sham | 0.0669 | 0.0432 | 0.04 | -0.0014 | 0.0028|
|1PGB | heat420 | heat | 0.1539 | 0.1216 | 0.112 | 0.0017 | -0.0044|
|1PGB | remote | heat | 0.0743 | 0.0598 | 0.0501 | 0.0003 | -0.0033|
|1PGB | remote | pressure | 0.1115 | 0.0815 | 0.074 | 0.0009 | 0.0081|
|1PGB | remote | sham | 0.0841 | 0.0592 | 0.062 | -0.0021 | 0.0082|
|1UBQ | heat420 | heat | 0.1489 | 0.1082 | 0.095 | 0.0021 | 0.0016|
|1UBQ | local | heat | 0.1248 | 0.1022 | 0.1158 | -0.0016 | 0.0055|
|1UBQ | local | pressure | 0.108 | 0.0761 | 0.0908 | -0.0014 | 0.004|
|1UBQ | local | sham | 0.0972 | 0.0727 | 0.0817 | -0.0049 | 0.0103|
|1UBQ | remote | heat | 0.1308 | 0.1013 | 0.1092 | 0.0011 | -0.0035|
|1UBQ | remote | pressure | 0.0878 | 0.0705 | 0.0814 | -0 | -0.0017|
|1UBQ | remote | sham | 0.0876 | 0.0682 | 0.0797 | 0.0004 | -0.0031|
|1VII | heat420 | heat | 0.1437 | 0.117 | 0.0972 | 0.001 | 0.0105|
|1VII | local | heat | 0.0871 | 0.0674 | 0.0658 | -0.0004 | 0.0038|
|1VII | local | pressure | 0.0853 | 0.0706 | 0.0569 | 0.002 | 0.0039|
|1VII | local | sham | 0.0825 | 0.0702 | 0.0479 | 0.0025 | -0.011|
|1VII | remote | heat | 0.1322 | 0.0965 | 0.0774 | -0.001 | -0.0054|
|1VII | remote | pressure | 0.0736 | 0.0626 | 0.0443 | 0.0007 | 0.0036|
|1VII | remote | sham | 0.1005 | 0.0793 | 0.059 | 0.0002 | 0.0097|

### hbond_rewiring_per_trajectory.csv
``

| | protein | cohort | arm||
|---|---|---|
|1CRN | remote | heat|
|1CRN | remote | sham|
|1PGB | heat420 | heat|
|1PGB | remote | heat|
|1PGB | remote | sham|
|1UBQ | heat420 | heat|
|1UBQ | local | heat|
|1UBQ | local | sham|
|1UBQ | remote | heat|
|1UBQ | remote | sham|
|1VII | remote | heat|
|1VII | remote | sham|

### heavy_contact_per_trajectory.csv
`native_lost_frac`

| | protein | cohort | arm|native_lost_frac|
|---|---|---|---|
|1CRN | local | heat | 0.0205|
|1CRN | local | pressure | 0.0134|
|1CRN | local | sham | 0.0196|
|1CRN | remote | heat | 0.0299|
|1CRN | remote | pressure | 0.0169|
|1CRN | remote | sham | 0.0113|
|1PGB | heat420 | heat | 0.0683|
|1PGB | remote | heat | 0.0265|
|1PGB | remote | pressure | 0.0265|
|1PGB | remote | sham | 0.0256|
|1UBQ | heat420 | heat | 0.0383|
|1UBQ | local | heat | 0.0456|
|1UBQ | local | pressure | 0.0325|
|1UBQ | local | sham | 0.0311|
|1UBQ | remote | heat | 0.0486|
|1UBQ | remote | pressure | 0.0273|
|1UBQ | remote | sham | 0.0368|
|1VII | local | heat | 0.04|
|1VII | local | pressure | 0.0555|
|1VII | local | sham | 0.0342|
|1VII | remote | heat | 0.0573|
|1VII | remote | pressure | 0.0317|
|1VII | remote | sham | 0.0391|

### basin_kinetics_per_trajectory.csv
`switch_rate_base`, `switch_rate_late`

| | protein | cohort | arm|switch_rate_base | switch_rate_late|
|---|---|---|---|---|
|1CRN | local | heat | 0.086 | 0.0857|
|1CRN | local | pressure | 0.0894 | 0.0859|
|1CRN | local | sham | 0.0916 | 0.0918|
|1CRN | remote | heat | 0.085 | 0.0853|
|1CRN | remote | pressure | 0.0903 | 0.086|
|1CRN | remote | sham | 0.0868 | 0.0909|
|1PGB | heat420 | heat | 0.0933 | 0.0961|
|1PGB | remote | heat | 0.1063 | 0.102|
|1PGB | remote | pressure | 0.0962 | 0.1076|
|1PGB | remote | sham | 0.1058 | 0.1068|
|1UBQ | heat420 | heat | 0.1342 | 0.1322|
|1UBQ | local | heat | 0.1416 | 0.1401|
|1UBQ | local | pressure | 0.1429 | 0.1442|
|1UBQ | local | sham | 0.1344 | 0.1405|
|1UBQ | remote | heat | 0.1448 | 0.1373|
|1UBQ | remote | pressure | 0.1426 | 0.1414|
|1UBQ | remote | sham | 0.1383 | 0.1368|
|1VII | local | heat | 0.0637 | 0.061|
|1VII | local | pressure | 0.0588 | 0.0611|
|1VII | local | sham | 0.061 | 0.0579|
|1VII | remote | heat | 0.0565 | 0.0511|
|1VII | remote | pressure | 0.0517 | 0.0566|
|1VII | remote | sham | 0.0495 | 0.0587|

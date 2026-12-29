# Energy and thermal-history audit of local 1UBQ trajectories (~22:00, 2026-12-29)

Script101 over state.csv every1ps (850 rows=baseline200ps+perturb150ps+recovery500ps); outputs `stats_results/energy_temperature_audit_1ubq_per_trajectory.csv` and `energy_temperature_audit_1ubq_timecourse.csv` (25 trajectories: standard local1UBQ heat/pressure/sham seeds1101–1104 + coil/helix_local heat/sham seeds1701–1703).

## What is logged and what is not
- `Temperature (K)`: instantaneous kinetic temperature reported by StateDataReporter (includes thermostat coupling; not a spatial temperature map).
- `Potential Energy (kJ/mole)`: **total-system potential energy (protein+water+ions)** from the force field; **NOT deposited energy or heat**. It includes bonded/nonbonded/solvent interactions and changes with thermostat/barostat.
- `Density (g/mL)`: total system density; volume proxy for barostat/box response; not direct barostat work.
- Not available in existing runner logs: separate protein vs water potential/kinetic energies, protein-water energy flux, direct thermostat/barostat work counters, spatial temperature profile. Therefore this is a total-system energy/temperature consistency audit, not an energy-deposition measurement; do not claim microscopic energy equivalence heat vs pressure. A dedicated new runner with force-group energy decomposition would be required for protein/solvent split (future).

## Stage means±SD across seeds
| condition | arm | n | T baseline K | T perturb K | T recovery first50ps K | T recovery50–150ps K | T recovery late150–500ps K | ΔPE perturb−baseline kJ/mol | ΔPE recovery late−baseline kJ/mol | Δdensity perturb−baseline g/mL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|standard local1UBQ|heat|4|300.249±.153|379.917±.174|302.604±.234|300.321±.436|300.193±.219|+24088±124|−32.6±86.3|−.035±.000|
|standard local1UBQ|pressure|4|300.242±.185|300.436±.129|300.166±.557|300.425±.255|300.284±.089|−2692.6±38.3|−4.9±68.9|+.145±.001|
|standard local1UBQ|sham|4|300.349±.116|300.499±.227|300.415±.468|300.041±.245|300.393±.246|+49.7±107.9|+45.2±43.8|−.000±.001|
|coil restraint (local3060)|heat|3|300.210±.142|380.140±.236|302.154±.474|300.313±.225|300.267±.160|+24063±68.1|+1.1±92.6|−.035±.001|
|coil restraint (local3060)|sham|3|300.360±.120|300.557±.201|300.133±.367|300.364±.222|300.475±.074|+18.3±123.8|+4.0±110.1|−.001±.001|
|helix_local (local3060)|heat|3|300.312±.066|379.882±.210|302.249±.471|300.260±.140|300.237±.288|+24063±27.9|−22.6±69.0|−.034±.001|
|helix_local (local3060)|sham|3|300.211±.085|300.317±.288|300.416±.348|300.128±.426|300.357±.260|+83.97±22.2|+52.3±38.6|0.000±.000|

## Observations/caveats
1. **Heat vs pressure are physically distinct perturbations:** standard heat raises total-system PE by ~24,088 kJ/mol during the 150ps pulse and lowers density by−.035 g/mL; pressure raises density +.145 g/mL and lowers PE−2,693 kJ/mol. The magnitudes/forms are not energy-matched; heat is not just a different coordinate for the same perturbation. Do not claim heat-specific memory vs generic energy; our claim remains heat-dose/protocol residual vs tested pressure protocol.
2. **Bulk T trajectories of coil and helix_local heat are very similar** (perturb ~380K; recovery first50ps302.154 vs302.249K; by50–150ps both~300.26–300.31K), yet coil heat late residual amplitude is lower than helix_local. Thus the coil amplitude attenuation is not explained by a large bulk temperature difference between restraint conditions, though thermostat/restraint coupling histories differ.
3. **Total PE returns to baseline by late recovery in all arms:** standard heat ΔPE late−baseline−32.6±86 kJ/mol; coil heat+1.1±92.6; helix heat−22.6±69; sham drifts tens kJ/mol. The late structural residual (late_norm~8–11) is not accompanied by a persistent total-PE excess; consistent with a redistribution among near-isoenergetic/local substates rather than stored excess potential energy. This does not prove entropy neutrality or free-energy equality; no free energy was computed; total PE noise/cancellation and solvent contributions matter.
4. **Heat thermostat/barostat history:** heat T early recovery slightly above300K (302.2–302.6 first50ps) while pressure/sham remain~300.2–300.4K; matched-quench experiments specifically address bulk T early recovery without eliminating residual (quench1UBQ380 T first100ps301.59/301.55/301.60K, residual heat11.277 vs pressure8.883/sham8.201). Still energy transfer mechanism/thermostat history not matched; remain explicit limitation.
5. **Restraint energy adds another coupling:** coil/helix restraint potential energies differ (~73 vs32 kJ/mol baseline), heat perturb raises them differently (coil+15.6, helix+6.4); thermostatted system total PE still returns near baseline because thermostat compensates; this is why explicit restraint energy/force must be reported and why global-stiffness control/timing controls are required.

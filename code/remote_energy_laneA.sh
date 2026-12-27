#!/bin/bash
# Use lane A once pressure705 long-tail finishes to run mild-heat energy-matched controls in parallel with panel on lane B.
while [ ! -f /root/md/out_long_tail/pressure_seed705/done.json ]; do sleep 60; done
mkdir -p /root/md/out_energy
for T in 320 310; do
  mkdir -p /root/md/out_energy/heat$T
  python3 /root/md/04_pilot_generic.py --pdb /root/md/4AKE.pdb --chain A --outdir /root/md/out_energy/heat$T --seeds 911 912 913 --arms heat --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T $T --padding-nm 0.9 --frame-ps 2 --platform CUDA >> /root/md/energy_laneA.log 2>&1
done
echo ENERGY_LANEA_DONE >> /root/md/energy_laneA.log

#!/bin/bash
# 1PGB thermal-transition mapping lane B: 410 K and extra 420 K, seeds921-926 each (n=6 each).
cd /root/md
for T in 410 420; do
  mkdir -p /root/md/out_pgb_grid/heat$T
  python3 /root/md/04_pilot_generic.py --pdb /root/md/PDB/1PGB.pdb --chain A --outdir /root/md/out_pgb_grid/heat$T --seeds 921 922 923 924 925 926 --arms heat --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T $T --padding-nm 0.9 --frame-ps 2 --platform CUDA >> /root/md/pgb_grid_B.log 2>&1
done
echo PGB_GRID_B_DONE >> /root/md/pgb_grid_B.log

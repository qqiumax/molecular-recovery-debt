#!/bin/bash
# Queue CHARMM36/TIP3P second-forcefield 1UBQ heat380/pressure/sham (seeds1801-1803) after helix-control causal torsion batch completes.
cd /root/md
while true; do
  if grep -q "CAUSAL_HELIX_DONE" /root/md/causal_torsion_helix.log 2>/dev/null; then break; fi
  sleep 30
done
mkdir -p /root/md/out_charmm36_1ubq
python3 /root/md/92_forcefield_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_charmm36_1ubq --seeds 1801 1802 1803 --arms heat pressure sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --pressure-bar 5000 --padding-nm 0.9 --frame-ps 2 --platform CUDA > /root/md/charmm36_1ubq.log 2>&1
echo CHARMM36_1UBQ_DONE >> /root/md/charmm36_1ubq.log

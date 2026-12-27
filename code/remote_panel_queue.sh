#!/bin/bash
# After quench control completes on lane B, run a small multi-protein panel (4 folds) with short 500-ps recovery protocol.
while [ ! -f /root/md/out_quench/sham_seed903/done.json ]; do sleep 60; done
mkdir -p /root/md/out_panel /root/md/PDB
for pdb in 1UBQ 1PGB 1CRN 1VII; do
  mkdir -p /root/md/out_panel/$pdb
  python3 /root/md/04_pilot_generic.py --pdb /root/md/PDB/$pdb.pdb --chain A --outdir /root/md/out_panel/$pdb --seeds 1001 1002 1003 1004 --arms sham heat pressure --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --padding-nm 0.9 --frame-ps 2 --platform CUDA >> /root/md/panel.log 2>&1
done
echo PANEL_ALL_DONE >> /root/md/panel.log

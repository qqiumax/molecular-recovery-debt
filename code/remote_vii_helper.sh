#!/bin/bash
# After lane-A energy-matched batch finishes, run 1VII panel on lane A in parallel with main panel queue.
while ! grep -q ENERGY_LANEA_DONE /root/md/energy_laneA.log 2>/dev/null; do sleep 60; done
if [ "$(find /root/md/out_panel/1VII -name done.json 2>/dev/null | wc -l)" -lt 12 ]; then
  mkdir -p /root/md/out_panel/1VII
  python3 /root/md/04_pilot_generic.py --pdb /root/md/PDB/1VII.pdb --chain A --outdir /root/md/out_panel/1VII --seeds 1001 1002 1003 1004 --arms sham heat pressure --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --padding-nm 0.9 --frame-ps 2 --platform CUDA >> /root/md/panel.log 2>&1
  echo VII_HELPER_DONE >> /root/md/panel.log
fi

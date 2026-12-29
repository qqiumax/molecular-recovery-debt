#!/bin/bash
# Queue helix-control causal torsion-restraint experiment on remote RTX4090 after the 1UBQ380 matched quench batch completes.
cd /root/md
while true; do
  n=$(find /root/md/out_quench_1ubq380 -name done.json 2>/dev/null | wc -l)
  running=$(ps -eo cmd | grep -c "[3]0_long_tail_runner.py")
  if [ "$n" -ge 9 ] && [ "$running" -eq 0 ]; then break; fi
  sleep 30
done
mkdir -p /root/md/out_causal_torsion/helix
python3 /root/md/87_torsion_restraint_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_torsion/helix --seeds 1701 1702 1703 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "23,24,25,26,27,28,29,30,31,32,33,34,57,58,59" --restraint-k 680 > /root/md/causal_torsion_helix.log 2>&1
echo CAUSAL_HELIX_DONE >> /root/md/causal_torsion_helix.log

#!/bin/bash
# New 24h RTX4090 sequential research queue. Waits for CHARMM36 to finish, then:
# 1) 4AKE coil-vs-helix causal generalization (prespecified evenly spaced nonterminal DSSP sets; k total curvature matched to1UBQ 20400)
# 2) 1UBQ coil stiffness dose-response k100 and k600 (same coil34; exploratory causal generality)
# 3) independent-platform 1UBQ coil/helix replication seeds1704-1706 (reported separately, not pooled with local primary)
cd /root/md || exit 1
while true; do
  n=$(find /root/md/out_charmm36_1ubq -name done.json 2>/dev/null | wc -l)
  p=$(pgrep -f "92_forcefield_runner.py" | wc -l)
  if [ "$n" -ge 9 ] && [ "$p" -eq 0 ]; then break; fi
  sleep 30
done
echo "CHARMM36_DONE $(date -Iseconds)" >> /root/md/new24_queue_status.log
COIL4AKE="8,10,12,26,41,43,56,58,60,73,79,85,87,89,100,102,104,122,127,129,131,136,139,141,144,148,150,155,157,159,189,191,199,201"
HELIX4AKE="13,20,33,44,51,64,71,93,115,161,168,175,183,204,211"
COIL1UBQ="7,8,9,10,11,17,18,19,20,21,35,36,37,38,39,40,46,47,50,51,52,53,54,56,60,61,62,63,64,65,72,73,74,75"
HELIX1UBQ="23,24,25,26,27,28,29,30,31,32,33,34,57,58,59"
python3 87_torsion_restraint_runner.py --pdb /root/md/PDB/4AKE.pdb --chain A --outdir /root/md/out_causal_4ake/coil --seeds 1901 1902 1903 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$COIL4AKE" --restraint-k 300 > /root/md/causal_4ake_coil.log 2>&1
echo "COIL4AKE_DONE $(date -Iseconds)" >> /root/md/new24_queue_status.log
python3 87_torsion_restraint_runner.py --pdb /root/md/PDB/4AKE.pdb --chain A --outdir /root/md/out_causal_4ake/helix --seeds 1901 1902 1903 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$HELIX4AKE" --restraint-k 680 > /root/md/causal_4ake_helix.log 2>&1
echo "HELIX4AKE_DONE $(date -Iseconds)" >> /root/md/new24_queue_status.log
python3 87_torsion_restraint_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_dose/k100 --seeds 1951 1952 1953 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$COIL1UBQ" --restraint-k 100 > /root/md/causal_dose_k100.log 2>&1
echo "DOSE_K100_DONE $(date -Iseconds)" >> /root/md/new24_queue_status.log
python3 87_torsion_restraint_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_dose/k600 --seeds 1951 1952 1953 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$COIL1UBQ" --restraint-k 600 > /root/md/causal_dose_k600.log 2>&1
echo "DOSE_K600_DONE $(date -Iseconds)" >> /root/md/new24_queue_status.log
python3 87_torsion_restraint_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_repl/coil --seeds 1704 1705 1706 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$COIL1UBQ" --restraint-k 300 > /root/md/causal_repl_coil.log 2>&1
echo "REPL_COIL_DONE $(date -Iseconds)" >> /root/md/new24_queue_status.log
python3 87_torsion_restraint_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_repl/helix --seeds 1704 1705 1706 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$HELIX1UBQ" --restraint-k 680 > /root/md/causal_repl_helix.log 2>&1
echo "REPL_HELIX_DONE $(date -Iseconds)" >> /root/md/new24_queue_status.log
echo "ALL_REMOTE_QUEUE_DONE $(date -Iseconds)" >> /root/md/new24_queue_status.log

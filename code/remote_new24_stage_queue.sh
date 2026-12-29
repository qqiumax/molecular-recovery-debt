#!/bin/bash
# Second remote queue (runs after main remote_new24_queue finishes): timing-specific and non-target region controls.
cd /root/md || exit 1
while true; do
  if grep -q "ALL_REMOTE_QUEUE_DONE" /root/md/new24_queue_status.log 2>/dev/null; then break; fi
  sleep 30
done
echo "STAGE_QUEUE_START $(date -Iseconds)" >> /root/md/new24_stage_status.log
COIL1UBQ="7,8,9,10,11,17,18,19,20,21,35,36,37,38,39,40,46,47,50,51,52,53,54,56,60,61,62,63,64,65,72,73,74,75"
HELIX1UBQ="23,24,25,26,27,28,29,30,31,32,33,34,57,58,59"
NONTARGET="1,2,3,4,5,6,12,13,14,15,16,22,41,42,43,44,45,48,49,55,66,67,68,69,70,71,76"
# 1) coil restraint only during recovery (k=0 through perturbation; active at recovery)
python3 99_torsion_restraint_staged_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_staged/recovery_coil --seeds 1701 1702 1703 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$COIL1UBQ" --restraint-k 300 --restraint-mode recovery > /root/md/causal_recovery_coil.log 2>&1
echo "RECOVERY_COIL_DONE $(date -Iseconds)" >> /root/md/new24_stage_status.log
# 2) helix restraint only during recovery
python3 99_torsion_restraint_staged_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_staged/recovery_helix --seeds 1701 1702 1703 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$HELIX1UBQ" --restraint-k 680 --restraint-mode recovery > /root/md/causal_recovery_helix.log 2>&1
echo "RECOVERY_HELIX_DONE $(date -Iseconds)" >> /root/md/new24_stage_status.log
# 3) coil restraint only during perturbation, then released for recovery (tests H1 development-stage necessity)
python3 99_torsion_restraint_staged_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_staged/perturb_coil --seeds 1701 1702 1703 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$COIL1UBQ" --restraint-k 300 --restraint-mode perturb_only > /root/md/causal_perturb_coil.log 2>&1
echo "PERTURB_COIL_DONE $(date -Iseconds)" >> /root/md/new24_stage_status.log
# 4) spatially distributed non-target region control: all27 residues outside coil and helix target sets; 52 torsions; k=20400/52=392.3077 so total curvature matched to coil/helix20400
python3 99_torsion_restraint_staged_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_causal_nontarget/region --seeds 1701 1702 1703 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$NONTARGET" --restraint-k 392.3076923076923 --restraint-mode all > /root/md/causal_nontarget_region.log 2>&1
echo "NONTARGET_REGION_DONE $(date -Iseconds)" >> /root/md/new24_stage_status.log
echo "STAGE_QUEUE_ALL_DONE $(date -Iseconds)" >> /root/md/new24_stage_status.log

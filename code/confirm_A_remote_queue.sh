#!/bin/bash
# Confirmation A (user-authorized 2026-12-30): recovery-only coil vs recovery-only helix, new seeds, remote RTX4090.
cd /root/md || exit 1
COIL1UBQ="7,8,9,10,11,17,18,19,20,21,35,36,37,38,39,40,46,47,50,51,52,53,54,56,60,61,62,63,64,65,72,73,74,75"
HELIX1UBQ="23,24,25,26,27,28,29,30,31,32,33,34,57,58,59"
echo "CONFIRM_A_REMOTE_START $(date -Iseconds)" >> /root/md/confirm_A_remote_status.log
python3 99_torsion_restraint_staged_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_confirm_A/recovery_coil --seeds 2001 2002 2003 2004 2005 2006 2007 2008 2009 2010 2011 2012 2013 2014 2015 2016 2017 2018 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$COIL1UBQ" --restraint-k 300 --restraint-mode recovery > /root/md/confirm_A_remote_coil.log 2>&1
echo "CONFIRM_A_REMOTE_COIL_DONE $(date -Iseconds)" >> /root/md/confirm_A_remote_status.log
python3 99_torsion_restraint_staged_runner.py --pdb /root/md/PDB/1UBQ.pdb --chain A --outdir /root/md/out_confirm_A/recovery_helix --seeds 2001 2002 2003 2004 2005 2006 2007 2008 2009 2010 2011 2012 2013 2014 2015 2016 2017 2018 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues "$HELIX1UBQ" --restraint-k 680 --restraint-mode recovery > /root/md/confirm_A_remote_helix.log 2>&1
echo "CONFIRM_A_REMOTE_HELIX_DONE $(date -Iseconds)" >> /root/md/confirm_A_remote_status.log
echo "CONFIRM_A_REMOTE_ALL_DONE $(date -Iseconds)" >> /root/md/confirm_A_remote_status.log

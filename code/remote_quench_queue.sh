#!/bin/bash
# After sham705 tail completes and frees lane B, run short strong-thermostat quench control (recovery first100ps friction10/ps then1/ps).
while [ ! -f /root/md/out_long_tail/sham_seed705/done.json ]; do sleep 60; done
mkdir -p /root/md/out_quench
python3 /root/md/30_long_tail_runner.py --pdb /root/md/4AKE.pdb --chain A --outdir /root/md/out_quench --seeds 901 902 903 --arms heat pressure sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --pressure-bar 5000 --padding-nm 0.9 --frame-ps-early 2 --frame-ps-tail 2 --gamma 1 --recovery-quench-ps 100 --quench-friction 10 --platform CUDA > /root/md/quench.log 2>&1

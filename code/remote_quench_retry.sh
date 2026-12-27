#!/bin/bash
# Wait for the first (old-code) quench process to exit after heat_seed901, then rerun corrected quench runner (skips done.json).
while pgrep -f "30_long_tail_runner.py.*out_quench" >/dev/null; do sleep 20; done
cd /root/md
nohup python3 /root/md/30_long_tail_runner.py --pdb /root/md/4AKE.pdb --chain A --outdir /root/md/out_quench --seeds 901 902 903 --arms heat pressure sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --pressure-bar 5000 --padding-nm 0.9 --frame-ps-early 2 --frame-ps-tail 2 --gamma 1 --recovery-quench-ps 100 --quench-friction 10 --platform CUDA > /root/md/quench2.log 2>&1 &

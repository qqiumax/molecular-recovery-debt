$ErrorActionPreference = 'Stop'
$feas = 'D:\workspace\research\molecular-recovery-debt\05-analysis\feasibility'
$confirm = 'D:\workspace\research\molecular-recovery-debt\05-analysis\confirm'
$py = 'D:\workspace\research\tools\openmm_cuda_win\Scripts\python.exe'
$runner = Join-Path $confirm '99_torsion_restraint_staged_runner.py'
$pdb = 'D:\workspace\research\molecular-recovery-debt\04-data\raw\pdb\panel\1UBQ.pdb'
$status = Join-Path $feas 'negative_control_local_status.log'
"NO_RESTRAINT_LOCAL_START $(Get-Date -Format o)" | Add-Content $status
# Pure unrestrained negative control: same staged runner/protocol, no --restraint-residues, same local confirm seeds2101-2106, heat/sham.
& $py $runner --pdb $pdb --chain A --outdir (Join-Path $feas 'out_negative_control_local\no_restraint') --seeds 2101 2102 2103 2104 2105 2106 --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA *> (Join-Path $feas 'negative_control_local.log')
"NO_RESTRAINT_LOCAL_DONE $(Get-Date -Format o)" | Add-Content $status

$ErrorActionPreference = 'Stop'
$feas = 'D:\workspace\research\molecular-recovery-debt\05-analysis\feasibility'
$confirm = 'D:\workspace\research\molecular-recovery-debt\05-analysis\confirm'
$py = 'D:\workspace\research\tools\openmm_cuda_win\Scripts\python.exe'
$runner = Join-Path $confirm '99_torsion_restraint_staged_runner.py'
$pdb = 'D:\workspace\research\molecular-recovery-debt\04-data\raw\pdb\panel\1UBQ.pdb'
$coil = '7,8,9,10,11,17,18,19,20,21,35,36,37,38,39,40,46,47,50,51,52,53,54,56,60,61,62,63,64,65,72,73,74,75'
$helix = '23,24,25,26,27,28,29,30,31,32,33,34,57,58,59'
$status = Join-Path $feas 'confirm_A_local_status.log'
$seeds = @('2101','2102','2103','2104','2105','2106')
# wait for the last staged non-target control to finish before using local GPU
while ($true) {
    $done = @(Get-ChildItem (Join-Path $feas 'out_causal_local_staged\nontarget_region') -Recurse -Filter 'done.json' -ErrorAction SilentlyContinue).Count
    if ($done -ge 6) { break }
    Start-Sleep -Seconds 30
}
Start-Sleep -Seconds 10
"CONFIRM_A_LOCAL_START $(Get-Date -Format o)" | Add-Content $status
& $py $runner --pdb $pdb --chain A --outdir (Join-Path $feas 'out_confirm_A\recovery_coil') --seeds @seeds --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues $coil --restraint-k 300 --restraint-mode recovery *> (Join-Path $feas 'confirm_A_local_coil.log')
"CONFIRM_A_LOCAL_COIL_DONE $(Get-Date -Format o)" | Add-Content $status
& $py $runner --pdb $pdb --chain A --outdir (Join-Path $feas 'out_confirm_A\recovery_helix') --seeds @seeds --arms heat sham --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --padding-nm 0.9 --frame-ps 2 --platform CUDA --restraint-residues $helix --restraint-k 680 --restraint-mode recovery *> (Join-Path $feas 'confirm_A_local_helix.log')
"CONFIRM_A_LOCAL_HELIX_DONE $(Get-Date -Format o)" | Add-Content $status
"CONFIRM_A_LOCAL_ALL_DONE $(Get-Date -Format o)" | Add-Content $status

# Independent validation branch prereg — Track A/D low-dimensional directional residual (written before launching fresh seeds, 2026-12-27 ~00:00 Asia/Shanghai)

> Status: branch preregistration for an exploratory-derived hypothesis, NOT a change to G2-locked primary (Track P remains reported as locked). G3 temporarily passed 2026-12-26 with user note that additional MD may be added later; this adds a fresh independent batch.

## Why this batch
In the existing 24 trajectories, post-hoc Track D/actual-descriptor scalar summaries showed a heat-specific directional residual: decoded-token retention heat≈0.788, pressure≈0.384, sham≈0.566; actual pre-quantization descriptor retention heat≈0.816, pressure≈0.384, sham≈0.533; heat vs pressure exact p=.00016; pseudo-heldout seeds505–508 logistic BA for low-dim A_lo/D_lo 0.833–1.0 vs high-dim raw-token primary near chance. That is exploratory/post-unblinding. This brand-new seed batch tests whether the low-dimensional directional residual signal replicates.

## Protocol (same as S4 batch; nothing tuned on outcomes)
- System: 4AKE adenylate kinase chain A, Amber14/TIP3P, 0.9 nm padding, 0.15 M NaCl, OpenMM 8.6.1 OpenCL mixed, identical to `04_pilot_generic.py`.
- `sham`, `heat` (380 K,150 ps), `pressure` (5000 bar,150 ps); **fresh independent seeds 601–608**, S=8/arm, 24 trajectories.
- Per trajectory: minimize → **2000 ps unrecorded warm-up at 300 K/1 bar** → recorded baseline 200 ps → perturb 150 ps → recovery 500 ps; DCD every 2 ps (425 frames); same analysis blocks (P=5 frames=10 ps): baseline20, perturb15, recovery early25, late25.

## Primary validation endpoint (freeze now; two related low-dim readouts tested hierarchically)
1. **Track D-token primary**: `decoded_retention = mean_r dot(Δμ_late, unit(Δμ_pert)) / mean_r ||Δμ_pert||` from full-token `decode_all` (as in Track D); **two-group heat vs pressure** one-sided exact Mann–Whitney (expected heat>pressure), α=.05. Also report heat vs sham, pressure vs sham, AUC, Cliff delta.
2. **Control mechanism readout**: `actual_retention` from pre-quantization 256-D ENSEMBITS descriptors (same formula); same heat vs pressure test. This is a control/supporting endpoint, not a replacement for token readout.
3. **3-class exploratory logistic**: low-dim D_lo (mean norm/cos/proj + retained) and A_lo (init/late norm, cos/proj/retention), L2 logistic, nested leave-one-seed-out with inner C selection as in all-tracks exploratory; report BA, permutation p (10,000) and compare with batch501–508 results. Because pressure-vs-sham was weak in discovery, 3-class BA is supportive only; the directional retention heat-vs-pressure contrast is the primary replication test.

## Success/failure
- Replication considered supported if fresh seeds reproduce direction and significance on Track D-token primary (one-sided MW p<.05, heat>pressure; AUC≥.80; same direction vs sham) and actual_retention control agrees; 3-class low-dim BA > chance/permutation p<.05 is supportive. Report effect sizes/CIs; no changing endpoint if negative.
- If heat vs pressure difference disappears in fresh seeds, the discovery-track signal is not confirmed (report as false lead/exploratory); G2 primary negative remains reported separately.
- Seeds 601–608 are not used for any prior selection; data management/QC threshold same as prereg-S4-batch.md. GPU wall estimate ~24 h; finish before Monday peak; API work must stop during Mon–Fri 09–12/14–18.

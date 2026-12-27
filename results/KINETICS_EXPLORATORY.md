# Exploratory recovery kinetics / autocorrelation on existing 3-ns 4AKE long-recovery trajectories

**Date:** 2026-12-27 ~21:15. Script `39_long_recovery_autocorrelation.py`; outputs `long_recovery_results/long_recovery_kinetics_per_traj.csv`, `long_recovery_orientational_curves.csv`. n=4 seeds/arm, 12 trajectories, 335 frames at10 ps.

Per-frame ENSEMBITS actual 256-D descriptors. Recovery fluctuations around each trajectory's own recovery mean (frames35:335, 300 frames=3ns): global normalized autocorrelation; approximate integrated autocorrelation τ (lags10–1000 ps, truncated at1000 ps, lower bound) and ESS. Orientational projection C(t)=mean_r[ΔX_t(r)·ΔP(r)/||ΔP||]/mean_r||ΔP|| onto initial perturbation direction; single-exponential fits are **not identifiable** because curves show a persistent plateau (many fitted τ hit bounds 20 ns or vary widely); report descriptive values, not half-lives.

| Arm | ACF 10 ps | ACF 50 ps | ACF 100 ps | ACF 500 ps | approx ESS/300 frames | C early (first50 ps) | C mid (1.25–1.5ns) | C late (last250 ps) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| heat | .116±.006 | .065±.007 | .045±.006 | .002±.004 | 178.5±7.4 | .736±.072 | .615±.065 | .610±.093 |
| pressure | .104±.007 | .058±.006 | .038±.005 | .001±.002 | 187.2±6.4 | .477±.053 | .351±.055 | .329±.048 |
| sham | .106±.008 | .058±.006 | .040±.005 | .002±.001 | 185.5±6.7 | .579±.076 | .426±.044 | .429±.061 |

Observations:
- Heat recovery fluctuation autocorrelation is only slightly higher than pressure/sham at short lags (10 ps .116 vs .104/.106; 100 ps .045 vs .038/.040), ESS slightly lower (178.5 vs187.2/185.5). This small kinetic slowing cannot by itself explain the large persistent directional offset.
- The heat orientational projection has a much larger non-decaying plateau from1.5 to3 ns (.615→.610), while pressure drops to .329 and sham .429; curves are not single-exponential, so earlier exploratory τ≈0.6 ns fits are not reliable half-lives.
- This supports a largely persistent/very-slowly relaxing residual offset over3ns rather than a simple exponential decay with measurable half-life. Still finite-time, n=4/arm, and self-aligned; not proof of permanent memory.

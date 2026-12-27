# 数据说明（provenance）— molecular-recovery-debt

> 每份数据用 `rcp manifest add <file> --source "..."` 登记；`rcp check` 会重算哈希，改了文件就会报。

## 文件清单

| 文件 | 类型 | 来源/访问号 | 生成时间 |
|---|---|---|---|
| [`raw/pdb/1aki/1AKI.pdb`](raw/pdb/1aki/1AKI.pdb) | raw 结构 | RCSB PDB `1AKI`（鸡蛋清溶菌酶，129 aa，含 78 个晶体水） | 2026-12-25 下载 |
| [`raw/pdb/4ake/4AKE.pdb`](raw/pdb/4ake/4AKE.pdb) | raw 结构 | RCSB PDB `4AKE`（E. coli 腺苷酸激酶，apo 开放态，链 A/B + 147 个晶体水）；pilot 只用链 A | 2026-12-25 下载 |
| [`raw/public/atlas/info.tsv`](raw/public/atlas/info.tsv) | raw 公共索引 | ATLAS v2 索引 TSV（1938 行）；仅用于候选筛选，**未下载轨迹**；CC-BY-NC 4.0 | 2026-12-25 下载 |
| [`../05-analysis/feasibility/01_openmm_thermo_smoke.py`](../05-analysis/feasibility/01_openmm_thermo_smoke.py) | 脚本 | 本项目自写；删除晶体水、加氢、TIP3P 溶剂化、OpenMM NPT 温度/压力设定点测试 | 2026-12-25 |
| [`../05-analysis/feasibility/out_1aki_smoke/summary.json`](../05-analysis/feasibility/out_1aki_smoke/summary.json) | derived 工程日志 | 上述脚本输出；20,563 atoms，6 阶段，seed 20261225 | 2026-12-25 |
| [`../05-analysis/feasibility/out_1aki_smoke/state.csv`](../05-analysis/feasibility/out_1aki_smoke/state.csv) | derived 工程日志 | 每 250 步的温度/密度/速度（StateDataReporter） | 2026-12-25 |
| [`../05-analysis/feasibility/out_1aki_smoke/stage_summary.json`](../05-analysis/feasibility/out_1aki_smoke/stage_summary.json) | derived 工程汇总 | 由 state.csv 按阶段算的均值/SD；仅工程 smoke | 2026-12-25 |
| [`../05-analysis/feasibility/out_pilot_1aki/summary.json`](../05-analysis/feasibility/out_pilot_1aki/summary.json) | derived 工程日志 | 1AKI 多 seed 短 pilot：3 arms × 3 seeds × 400 ps/轨迹；见 feasibility README §02 | 2026-12-25 |
| [`../05-analysis/feasibility/out_pilot_1aki/analysis/pilot_token_summary.csv`](../05-analysis/feasibility/out_pilot_1aki/analysis/pilot_token_summary.csv) | derived token 汇总 | ENSEMBITS L0 token blocks；仅工程/方差 pilot，非确认性 | 2026-12-25 |
| [`../05-analysis/feasibility/out_pilot_1aki/analysis/pilot_geometry_summary.csv`](../05-analysis/feasibility/out_pilot_1aki/analysis/pilot_geometry_summary.csv) | derived 几何汇总 | DCD 蛋白骨架 RMSD/Rg；仅 pilot 描述 | 2026-12-25 |
| [`../05-analysis/feasibility/out_pilot_1aki/analysis/pilot_residue_jsd_recovery_late.csv`](../05-analysis/feasibility/out_pilot_1aki/analysis/pilot_residue_jsd_recovery_late.csv) | derived 残基表 | 每轨迹 recovery_late vs baseline token JSD；仅 pilot 描述 | 2026-12-25 |
| [`../05-analysis/feasibility/out_pilot_4ake/summary.json`](../05-analysis/feasibility/out_pilot_4ake/summary.json) | derived 工程日志 | 4AKE 腺苷酸激酶链 A 短 pilot：2 seeds × 3 arms × 500 ps/轨迹 | 2026-12-25 |
| [`../05-analysis/feasibility/out_pilot_4ake/analysis/pilot_token_summary.csv`](../05-analysis/feasibility/out_pilot_4ake/analysis/pilot_token_summary.csv) | derived token 汇总 | 4AKE token 描述性汇总；仅 pilot，非确认性 | 2026-12-25 |
| [`../05-analysis/feasibility/out_pilot_4ake/analysis/pilot_geometry_summary.csv`](../05-analysis/feasibility/out_pilot_4ake/analysis/pilot_geometry_summary.csv) | derived 几何汇总 | 4AKE 骨架 RMSD/Rg；仅 pilot | 2026-12-25 |
| [`../05-analysis/feasibility/out_pilot_4ake/analysis/pilot_residue_jsd_recovery_late.csv`](../05-analysis/feasibility/out_pilot_4ake/analysis/pilot_residue_jsd_recovery_late.csv) | derived 残基表 | 4AKE 每轨迹 recovery_late vs baseline token JSD；仅 pilot | 2026-12-25 |
| [`prereg-S4-batch.md`](prereg-S4-batch.md) | 预注册 | 4AKE S4 批次（24 条：3 arms × seeds 501–508；2 ns warm-up→200/150/500 ps；锁定分析+探索性解释） | 2026-12-25 23:45 |
| [`../05-analysis/confirm/results/qc_summary.csv`](../05-analysis/confirm/results/qc_summary.csv) | derived QC 表 | 24 条预注册批次逐轨迹技术 QC（done、帧数、温度/密度、体积、pass flag） | 2026-12-26 |
| [`../05-analysis/confirm/results/qc_report.json`](../05-analysis/confirm/results/qc_report.json) | derived QC 汇总 | 24/24 pass，0 排除；详见 feasibility README §05 | 2026-12-26 |
| [`public-md-datasets.md`](public-md-datasets.md) | 选源备忘 | 公开 MD 资源检索记录；**未下载任何公共轨迹** | 2026-12-25 |

## 来源

- 1AKI：RCSB PDB，https://files.rcsb.org/download/1AKI.pdb ，下载日期 2026-12-25。仅用作 OpenMM 工程 smoke test 的模型蛋白；**不是首版科学体系选定**。
- 公开 MD 轨迹库（ATLAS、mdCATH、GPCRmd、MISATO、MDRepo 等）：已完成文献/门户速查，见 [`public-md-datasets.md`](public-md-datasets.md)；本轮没有批量下载任何轨迹。许可注意：ATLAS 下载页标注 CC-BY-NC 4.0（非商用）。
- 计算生成：本地 OpenMM smoke，无外包/委托。
- 合规：纯计算 + 公开数据，不涉及伦理审批。

## 生成方式（能重跑的关键）

- 环境：Windows；Python 3.12.10；OpenMM **8.6.1.dev-b399af4**；OpenCL 平台，Precision=mixed；NVIDIA GeForce RTX 3060 Laptop GPU 6GB。
- 命令（在本项目根目录下）：`python 05-analysis/feasibility/01_openmm_thermo_smoke.py`
- 参数：PDB 1AKI；删 HOH；Amber14 (`amber14-all.xml`, `amber14/tip3pfb.xml`)；加氢 pH 7.0；TIP3P 溶剂化 padding 0.9 nm、0.15 M NaCl；PME、1.0 nm cutoff、HBonds 约束、rigidWater；MonteCarloBarostat（初始 1 bar/300 K，频率 25）；LangevinMiddleIntegrator T=300 K、γ=1/ps、dt=2 fs、constraintTolerance=1e-5；随机种子 **20261225**；Minimize 500 iter；各阶段 5–10 ps（见脚本/README）。
- 温度设定点：`LangevinMiddleIntegrator.setTemperature`（330 K 热阶段，后回 300 K）。
- 压力设定点：OpenMM 8.6 全局参数名 **`MonteCarloPressure`**（先探测 `Context.getParameters()`；不是旧文档里的 `MonteCarloBarostat1_Pressure`）。500 bar 压力阶段后回 1 bar。
- 脚本输出：`summary.json`（阶段末状态 + 速度）、`state.csv`（每 250 步 StateDataReporter）、`stage_summary.json`（阶段均值/SD，由状态日志离线汇总）。
- 多 seed 短 pilot：`python 05-analysis/feasibility/02_pilot_1aki_multiseed.py --seeds 101 202 303 --arms sham heat pressure`；每轨迹独立 build/minimize/20 ps equil，然后 baseline 50 ps → perturb 150 ps → recovery 200 ps（heat=380 K，pressure=5000 bar，sham 全 300 K/1 bar）。DCD 每 2 ps 一帧（200 帧/轨迹，全部原子约 20,545 个/轨迹；蛋白前 n_prot 原子用于分析）。GPU 墙钟 2801.6 s 完成 9 条。
- Token 汇总：`python 05-analysis/feasibility/03_pilot_token_analysis.py`（冻结 ENSEMBITS `bioemu_cath_misato_lam10`；P=5 帧/块；描述性结果与限制见 feasibility README §02，**不得当确认性结论**）。
- 4AKE 腺苷酸激酶 pilot：`python 05-analysis/feasibility/04_pilot_generic.py --pdb ...\4AKE.pdb --chain A --outdir ...\out_pilot_4ake --seeds 111 222 --arms sham heat pressure --equil-ps 20 --baseline-ps 100 --perturb-ps 150 --recovery-ps 250 --heat-T 380 --pressure-bar 5000 --padding-nm 0.9 --frame-ps 2`。确切为 6 条轨迹、3.0 ns、4221.8 s 完成。Token 汇总：`python 05-analysis/feasibility/05_pilot_4ake_token_analysis.py`（等 n=10 blocks；仅 pilot，非确认性）。
- S4 预注册批次：同一 generic runner，`--outdir ...\out_confirm_4ake --seeds 501 502 503 504 505 506 507 508 --arms sham heat pressure --equil-ps 2000 --baseline-ps 200 --perturb-ps 150 --recovery-ps 500 --heat-T 380 --pressure-bar 5000 --padding-nm 0.9 --frame-ps 2`。24 条全部完成，总墙钟 85986.9 s。Token/微环境/几何特征提取脚本在 `05-analysis/confirm/01–03_*.py`；QC `06_s4_qc.py`。

## 清洗规则

- 1AKI 原始结构有蛋白链 + 78 个晶体水；脚本删除所有 `HOH/WAT`，不删除任何蛋白残基，由 Modeller 加氢后加新溶剂。蛋白 129 残基，溶剂化后 20,563 原子。
- 不涉及样本人群/缺失值插补；工程 smoke 只有 1 条技术轨迹，不做统计推断、不当作恢复债结果。

## 版本变更

| 日期 | 变更 | 影响范围 |
|---|---|---|
| 2026-12-25 | 首次建立：下载 1AKI；跑通 OpenMM 温度/压力执行器 smoke；完成公开 MD 资源速查 | 仅 S4 可行性阶段，无科学结论 |

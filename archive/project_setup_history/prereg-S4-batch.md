# S4 确认性/探索性批次预注册（4AKE；写入时间 2026-12-25 23:45 Asia/Shanghai，启动前）
> 本文件只登记 S4 样本/数据/操作定义；分析判据以 G2 锁定的 [methods.md](../03-methods/methods.md) 为准，不在本文件改动。若本文件与锁定的 methods 冲突，以 methods 为准。

## 1. 体系与建模

- 蛋白：**E. coli 腺苷酸激酶 adenylate kinase，PDB 4AKE 链 A**，214 aa，无配体开放态（apo）。删除原结构链 B 与所有晶体水；保留链 A 全部 214 残基。
- 建模：OpenMM 8.6.1.dev-b399af4，Amber14 (`amber14-all.xml`) + TIP3P (`amber14/tip3pfb.xml`)，加氢 pH 7.0，`Modeller.addSolvent` TIP3P、padding 0.9 nm、0.15 M NaCl；PME，非键 cutoff 1.0 nm，HBonds 约束，rigidWater；MonteCarloBarostat 初始 1 bar/300 K、频率 25；LangevinMiddleIntegrator γ=1 ps^-1、dt=2 fs、constraintTolerance=1e-5。OpenCL 平台 Precision=mixed，RTX 3060 Laptop 6GB。
- 每条轨迹独立建模（`addSolvent` 水量随机；约 51k 原子）、独立 minimize（≤1000 iter）和独立平衡；轨迹之间的原子数差异只来自水量，蛋白原子序固定（前 3341 个原子）。

## 2. 时间线（每条轨迹，从 crystal 坐标开始）

1. **未记录 warm-up/equilibration**：300 K、1 bar，**2000 ps**（`--equil-ps 2000`）。依据：3 ns sham 参考（seed 301）显示 backbone RMSD 在 0.5–2 ns 约 2.0–2.2 Å 平台、token 多样性在 1.5–2 ns 稳定到约 1.64–1.66；初始 500 ps 明显偏高（1.85），故弃去前 2 ns。
2. **记录阶段**（DCD 每 2 ps 一帧，共 425 帧；StateDataReporter 每 1 ps）：
   - `baseline`：**200 ps**（100 帧 = 20 个 token blocks，每 block P=5 帧=10 ps）
   - `perturb`：**150 ps**（75 帧 = 15 blocks）
   - `recovery`：**500 ps**（250 帧 = 50 blocks；late-recovery = 恢复段后 1/2 = 最后 250 ps = 25 blocks）
3. 温度/压力设定：`LangevinMiddleIntegrator.setTemperature` 与全局参数 `MonteCarloPressure`；recording 起点从进入 baseline 开始。

## 3. 分组、扰动剂量与 seed

- **arms（K=3）**：
  - `sham`：全程 300 K / 1 bar；
  - `heat`：perturb 阶段 380 K / 1 bar（150 ps），其余同 sham；
  - `pressure`：perturb 阶段 300 K / 5000 bar（150 ps），其余同 sham。
- 剂量依据：4AKE 500 ps pilot 中 380 K、5000 bar 都产生清楚的盒子体积响应（heat +6%、pressure −12%）和高于 sham 的 perturb 期 RMSD，且撤去后体积回到 baseline；不作为 H1 证据。
- **独立 seed 列表（每个 arm 同一组，配对设计）：501, 502, 503, 504, 505, 506, 507, 508**。每 arm S=8（G2 锁定起始计划）；不增不减。每轨迹 integrator seed=seed，初速度 seed=seed+1000（`--seed-equil-offset 1000`）。
- 计划输出目录：`05-analysis/feasibility/out_confirm_4ake/{sham,heat,pressure}_seed{501..508}/`；每轨迹 `traj.dcd`、`state.csv`、`done.json`；总汇总 `summary.json`。目标 24 条独立轨迹，总 GPU ~68.4 ns（含 warm-up），预计 ~23–25 h（65–70 ns/day；实际以 done.json 为准）。

## 4. 功效/探索性定位（基于 pre-run 模拟）

- 已在启动前运行 `08_power_sim_pilot.py` 的乐观 3 类高斯模拟（P=428 独立单位方差特征，类均值仅在 2 维子空间分离，L2 logistic C=1，300 reps/格；不是实际蛋白数据）：在 δ=0.4–1.0、S=4–16/类下，balanced accuracy 均值约 0.33–0.42，达到 BA≥0.80 的频率在测试格内为 0/300。该设定把 428 个残基特征视为独立同分布噪声，可能偏保守；但说明**以 p≈428、S=8/arm，主分类器要达到 BA≥0.80 很可能是低功效的**。
- 按 G2 锁定 methods §3：若在可承受 S 下功效 <0.80，则**只报效应量与 CI 的探索性结果，不宣称 H1 成立**。本批次因此按“**锁定分析流程 + 探索性解释**”执行：仍收集 S=8/arm 数据并按锁定主检验计算（BA、置换 p、ΔBA vs 连续几何/仅幅度、seed 级散点、CI），但功效模拟提示先验上不太可能达到实用门槛；不把未达门槛包装成阳性，也不因结果调整 S/判据。若最终要宣称确证性 H1，需要另行设计更高功效的确认批次并走 lock 更新/用户批准。

## 5. QC 与排除（写入于看结果前）

- **技术失败**（可排除并报告原因/计数）：模拟崩溃/NaN/能量发散；轨迹未完成（无 done.json 或 DCD≠425 帧）；integrator 不稳定。
- **执行器失败**（该轨迹作为技术失败记录，不进入主分析）：heat 的 perturb 阶段平均温度 <360 K（目标 380 K，阶段 150 ps 足够升温）；pressure 的 perturb 阶段平均盒子体积未比该轨迹 baseline 均值下降 ≥3%；sham/heat 出现非预期压力；任何阶段报告错误。所有排除逐条列在 `summary.json`/QC 表。
- **结构变化不排除**：若热/压力导致不可逆展开、聚集或 Rg/RMSD 大幅变化，按锁定 methods 作为“有效但不可恢复”的结局保留在主分析中；另报告其 QC/几何描述，不偷偷剔除。报告 intention-to-run 24 条。
- 所有原始数据与结果用 `rcp manifest add` 登记；密码/隐私无涉及。

## 6. 未改动的锁定判据（摘要，详见 methods）

- 主终点：late-recovery（recovery 后 1/2）残基级 token JSD 向量 + 化学微环境偏移；配体不参与。
- 主分类器：L2 正则化多项式 logistic，嵌套 leave-one-seed-out 选 C；标签置换 ≥10,000 次；α=0.05 单侧；SESOI balanced accuracy ≥0.80；相对仅初始幅度/连续几何 ΔBA 的 CI 不跨 0。
- 次要/探索：连续几何（RMSD/Rg/接触/φψχ1）、token 同义归并、残基级图、恢复曲线；FDR q<0.05 仅作次要探索。
- 不改主终点/分类器/阈值；任何偏离走 `rcp lock --update --reason` 并告知用户。

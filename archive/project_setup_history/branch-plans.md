# Parallel exploratory tracks — 4AKE recovery-debt (2026-12-26)

> G2 锁定的 primary 照实报告、不重新解释、不删改；本文件列出并行探索的独立发现路径（不是“主次的借口”，各自按同一证据标准评估）。在看过前 12 条部分汇总后新增/确认的路径一律标 **EXPLORATORY / post-unblinding**；任何确证性声明需要独立 held-out 验证或 fresh prereg batch。

## Track P（G2 锁定 primary，原样报告）
- features：raw L0 token JSD per residue [214] + standardized microenv shift score [214]；L2 multinomial logistic，nested leave-one-seed-out，S=8/arm。
- 输出：`final_results/classification_results.json`；无论结果是否 > 基线，不删改。

## Track D（decoded-token 几何向量；plan: decoded_token_secondary_plan.md）
- 重 token 化保存完整 `(L0,L1,L2)` → `decode_all` → 256-D 向量；per-residue baseline→late 的 Δμ 大小/方向/token 相似度感知 Wasserstein 距离。
- 检验：同一套 leave-one-seed-out 逻辑；与 raw JSD、geometry baseline 比；看是否读出扰动类别。

## Track G（连续几何残余指纹；已在 n=12 部分数据看到强信号 → 需独立验证）
- features（预写于此、不再看结果调参）：per-residue late-vs-baseline backbone displacement（Kabsch 后）[214] + 初始扰动幅度标量（token perturb mean JSD、geometry perturb RMSD change、global ΔRg/ΔRMSD）。
- 模型：与 primary 同一 L2 logistic 嵌套 leave-one-seed-out。
- 独立验证思路：seeds 501–504 已被部分看过；**seeds 505–508 尚未看到结果**，可先冻结 Track G pipeline 后在 505–508 上单独评估（必须先把模型/特征/阈值固定再揭盲），或再生成 fresh seeds。任何结论写成“连续几何残余指纹能/不能反推扰动类别”，与 token 主终点分开报告。

## Track F（融合 / 增量）
- raw token + decoded geometry + continuous geometry 融合；检验在 geometry baseline 之上是否有增量；避免过拟合，仍用嵌套 CV；明确 exploratory。

## Track M（残基级机制图）
- 对 Track G / Track D 的残基贡献做定位（哪些残基的位移最区分 heat/pressure/sham）；FDR q<0.05 仅探索；与 4AKE 结构域/铰链区对照解释，仅作假设生成。

## Track X（后续独立扰动类型/体系）
- pH / 脱水-再水合等新扰动轴（需单独实现与预注册）；必要时第二个蛋白作为外部验证。

## 报告纪律
- Track P 与 Track D/G/F 分开写结果；不以某条探索路径阳性去修改 Track P 的阈值/判据；不隐藏阴性；所有阈值/特征选择/置换次数留档。
- 若多条路径给出不同答案，按“表示层依赖”如实写（例如 raw token 无增量但连续几何/解码几何可推断），并用独立数据验证后再升格 discovery。

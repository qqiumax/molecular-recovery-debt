# -*- coding: utf-8 -*-
"""Generate desktop dossier (docx + md): stepwise evolution of the research conclusions (internal documentary material)."""
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT
DESK=r"C:\Users\max\Desktop"; os.makedirs(DESK,exist_ok=True)
base=os.path.join(DESK,"科研结论演化纪要_2026-12-29")
TITLE="科研结论演化纪要：从一个未成立的 tokenizer“记忆”假说，到热脉冲诱导的可逆 backbone 亚态重分配"
SUBTITLE="项目 molecular-recovery-debt ｜ 版本 2026-12-29 00:30（Asia/Shanghai）｜ 内部文书/史料素材，非最终论文、非同行评审材料"
blocks=[]
def H1(t): blocks.append(("h1",t))
def H2(t): blocks.append(("h2",t))
def P(t): blocks.append(("p",t))
def B(t): blocks.append(("b",t))
def T(headers,rows,note=None): blocks.append(("table",(headers,rows,note)))

P("说明：本纪要按时间顺序记录研究结论如何被数据、对照和外部批评一步步改写。它刻意保留“当时的过强表述—随后被削弱/收回”的过程，用于答辩、项目汇报、文书写作或方法学复盘。所有数值以本地分析记录为准；部分最新实验（1PGB dense grid、1PGB420强quench、PGB pressure8000分析）在快照时仍在进行/待分析，文中明确标注，不当作已完成结论。")
H1("一、最初的问题：检验“分子恢复债务”与 tokenizer 压力记忆（12月25–27日）")
P("项目出发点不是现在的机制问题，而是：冻结的 ENSEMBITS tokenizer 表征是否编码了蛋白经历过的热/机械压力历史；也就是说，一段局部几何词的“token 身份/序列”是否保留了压力类型甚至方向信息。最初假说包括 token-ID 分类、跨拟合方向模板/子空间、残基/token 热点等。")
P("早期token级分类、方向模板和热点并没有给出可迁移的压力历史记忆；部分早期结果还受到单位错误（token µm、DCD Å vs nm）影响。但这些阴性结果迫使我们换问题：不是“tokenizer是否记住”，而是“蛋白轨迹本身在恢复后期留下了什么几何变化，为什么有些蛋白留下、有些不留下？”这是整个项目第一次问题重构，也是后续发现的起点。")
H1("二、第一个稳固现象：4AKE与1UBQ的heat late残余（12月27–28日凌晨）")
P("在修正单位并严格区分方向性度量与方向无关度量后，两个独立蛋白出现了可重复的信号：短热脉冲（380K、150 ps）后，late recovery 的方向无关局部几何残余（late_norm_split）高于pressure5000bar和sham，而初始扰动（init）相近甚至heat更低；随后用独立CA RMSD（不经ENSEMBITS）验证。")
T(["证据块","关键结果","意义与独立程度"],[
["4AKE final validation24（seeds601–608，每arm n=8）","实际方向性R：heat .8514 / pressure .4005 / sham .5824，exact p=.0001554，AUC1.0；late_norm heat10.276 / pressure8.334 / sham8.558，AUC.969，exact p=.000622；init heat8.305≈pressure8.251（p=.798）；独立CA RMSD heat1.706 vs pressure1.254/sham1.289（p=.0148/.0379）","discovery501–508同方向；ANCOVA控制init后heat−sham validation adjusted +1.440[.618,2.262],p=.0016；多窗口稳；同时有方向无关late_norm与独立物理量，phenomenon稳。"],
["1UBQ remote1001–1004 + local CUDA1101–1104（每arm n=8）","late_norm heat11.685±1.092 / pressure9.653±.795 / sham9.251±.917；AUC.984；旧报告exact p=.00062/.00016，numeric audit统一口径重算为p=.000466/.000155；init heat9.051低于pressure9.458（p=.328）；独立CA RMSD heat1.413 vs .988/.988 Å（p=.0207/.0104）","第二个独立蛋白、两个GPU平台；ANCOVA init-adjusted heat−sham +2.131[1.095,3.168],p=.0004；7个late窗口heat−sham+2.15..+3.19、p≤.0003；decoded token representation同样支持。"],
["4AKE quench初试（n=3/arm）","强γ=10/ps前100ps quench后heat late10.58 vs pressure8.27/sham8.11；早期恢复T约301–302K","提示4AKE残余不只是bulk余温；但仅单蛋白n3；标准protocol早期heat T仍高约+1K；1PGB420 quench直到12月29凌晨才启动、尚无结果。"]],note="阶段结论1（当时）：短热脉冲在至少两个独立蛋白上留下可复现、方向无关、物理测量可验证的late残余。")
H1("三、边界、第一次降级与“意外观察”的前夜（12月28日）")
P("随后把同一协议用于更多小型模式蛋白，结果并不整齐：1VII remote/localtrend但p不显著、torsion和contact方向在本地/远端不一致；1CRN远程较强、本地衰减；1AKI 3ns长恢复只有很弱方向性R、magnitude阴性。原先根据remote-only边界蛋白算出的“跨蛋白rho=1/Pearson.907通用机制律”被明确撤回——它建立在未完全复现的1VII/1CRN远程数据上。")
P("1PGB是另一个冷门：380K下老4090 n4和新4090独立n4合并n=8，heat8.183±2.063 / pressure8.127±1.288 / sham8.492±1.528，AUC.469，numeric audit exact p=.9475/.7321——在380K明确阴性。当时很容易把它写成“不可响应蛋白”，但能量/剂量梯度实验改变了故事。")
H1("四、关键意外：1PGB在420K从“阴性”变成强阳性")
P("为了理解为什么同样heat energy/atom（约+2.47–2.49 kJ/mol/atom）在4AKE/1UBQ有效而1PGB380K无效，我们做了heat310/320/380/420与pressure2500/5000/8000梯度。1PGB380仍低；但420K n=3中heat late_norm达到12.041±1.668（单条13.042,12.966,10.116），R_split .602±.277；独立CA RMSD也到1.225 Å，而380K只有约.62–.67 Å（heat/pressure/sham同类）。")
P("更重要的是，在1PGB从380到420的同一转变中，三条原本“不同表示”的结构读出同时升高：Ramachandran basin TV .050→.112、JS .059→.122；H-bond normTV .063→.085、强H-bond丢失比例.032→.104；heavy-atom contact normTV .028→.050、native lost .027→.068、平均native contact occupancy .955→.901（脚本78重算）。同一转变里coil的torsion shift从.102升到.247、TV .214，而helix仍只有.052/TV .001。这个within-protein switch是项目最有原创性的意外发现。")
H2("当时越过证据的过强版本（后来被修正）")
P("阶段报告NIGHT（commit8425a70/ a1708ae）曾用较强措辞：把1PGB称为sharp threshold，把三种读出称为“three independent structural readouts”，把状态称为quasi-equilibrium/detailed-balance-like，把coil/strand/low-packing统称为结构选择性，并一度暗示“420K下多种蛋白都会跨阈值”。这些表述在当时有解释力，但超出了n3 at420、同一轨迹读出和结构混杂所能支撑的范围。")
H1("五、外部GPT critique与立即修订（12月28日约23:30）")
P("把NIGHT报告交给GPT审阅后，gptrecommendations.md给出关键批评。我们全部接受并做了两类响应：改写claim和新增实验/分析。")
B("① “threshold尚未建立”：n3 at420、DAC平滑非线性也可能；要求dense grid（390/400/410/420 n≥6）与模型比较，扩展1UBQ过渡区。")
B("② 三个readout是convergent而非independent proofs；同一轨迹、无时间先后、无因果干预，不能说Hbond/packing变化“导致”torsion变化。")
B("③ “quasi-equilibrium/detailed balance/热力学自由能”用短窗口证明不了；只能称sampled recovery interval内可逆、无强kinetic trapping/directed flux。")
B("④ 温度混淆严重：需要1PGB420/380等强quench与完整T(t)，不能拿4AKE380单点泛化。")
B("⑤ structural selectivity未控制混杂：必须联合模型控制DSSP、packing、SASA/exposure、baseline torsion、蛋白、剂量等，并在ss内部比较low/high packing。")
B("⑥ 不同蛋白raw residual magnitude不可直接比（descriptor scale差异）；必须同时报CA RMSD等物理量和蛋白内contrast。")
B("⑦ 缺第二force field/水模型、independently sampled starting conformations、causal intervention、held-out预测；需要区分primary/validation/mechanism/secondary/exploratory，并做多重性/统计报告。")
P("GPT当时评估：threshold-gated机制比最初molecular recovery debt/tokenizer故事更有趣、更可能发表，但“Q1 potential credible but conditional；Q1 readiness not yet”。我们接受这一判断。")
H1("六、critique之后的新数据：每一组都在筛/杀假说（12月28深夜–12月29日00:30）")
H2("6.1 1UBQ heat320独立复验：确认真subthreshold，支持剂量窗口而非单调奇怪异常")
P("remote heat320 seeds911–913 n3 late8.949±1.389/R.044；新增本地RTX3060 CUDA heat320 seeds1301–1304 n4 late9.030±.818/R.218、energy/atom.636±.012。合并n7 heat320 late≈9.0/R≈.14，与1UBQ sham9.251、pressure5000 9.653同类；而heat380/420为11.69/12.33。故1UBQ阈值区间在320–380K之间；此前remote heat310 n3 late10.82/R.187更可能是n3小样本噪声，不据此声称310>320的生物学。")
H2("6.2 1VII420与1CRN420：threshold普适性没有通过")
P("1VII420 n3：late13.838±4.549（18.499,13.607,9.409）、R.435±.189、energy/atom3.67；basin shift.1437/JS.1170/TV.0972比380强一些，但没有1PGB式干净off→on；phenotype方差巨大、仍hetero/borderline。1CRN420 n3：late7.351±2.145、R.295±.303、energy/atom3.66，与1CRN380 7.330±2.157/R.256几乎一样；独立CA RMSD .653±.157 vs 380的.628，**完全无跳变**。因此“420K下多蛋白普遍跨阈值”被否定；1PGB是唯一干净within-protein switch，1UBQ/4AKE在380已过阈值，1CRN/1VII不按420响应。")
H2("6.3 1PGB local CUDA heat400 n4：出现中间态，sharp step越来越不像")
P("local RTX3060 CUDA heat400 seeds1301–1304：late9.561±1.153（8.124,10.889,9.892,9.339）、R.398±.254、energy/atom3.074±.011、CA RMSD .742±.114 Å（.783,.882,.671,.631）。对比380K heat late8.183/R.275/CA~.620，controls .64–.67；420K remote late12.041/R.602/CA1.225。三个独立量（late_norm、R_split、CA RMSD）都处在380与420之间。当前证据更支持**steep/smooth/gradual dose-response**，而不是已证明的sharp step threshold；“threshold-like gating”措辞可保留，但sharp threshold应降级/等待remote dense grid model comparison。")
H2("6.4 Controlled residue-level model：低packing独立机制被否掉，helix-vs-coil和baseline mobility保留")
P("按GPT要求做n=1299 residue-condition rows的OLS（控制ss + within-protein packing heavy-contact density + SASA exposure + baseline torsion resultant R + protein FE + condition FE）：helix vs coil的mean shift−.0209（p=.0047, cluster-robust<.001）、TV−.0526（p<.001）仍稳健；baseline R z系数−.0791(p<.001，R越低/mobile→shift越大)；但packing density z≈0（shift+.0004,p=.93; TV+.0051,p=.165），SASA仅classic弱显著、cluster-robust p=.16/.28，strand vs coil TV无差异(p=.70)。within-ss low-vs-high packing平均看似positive，但1PGB coil方向相反。于是收回“低packing密度独立承载残余”；更稳的结构原理改为：**non-helical coil/loop + baseline torsional mobility-dependent redistribution**，而不是静态packing law。")
H2("6.5 Coupling与cooperativity：两个被测试后被降级的物理假说")
P("Torsion–contact动态耦合：1UBQ heat380/420 / 1VII有轻度升高，但1PGB heat420的baseline abs corr.0932→late.0931（Δ−.0001），高耦合残基比例.0395，完全没有伴随threshold phenotype增强；说明coupling enhancement不是必要机制，降级为supp negative。Contact cooperativity/covariance PR：baseline top covariance在1PGB/1VII反而高于1UBQ、PR更低，但阈值排序不跟随；late PR变化方向不一致；简单native-contact graph已几乎全连通；故baseline cooperativity/fragility不是简单阈值预测因子。相对地，native heavy-contact occupancy loss在420很清楚（1PGB .955→.901）。")
H2("6.6 其它物理验证：不是整体膨胀/去折叠，basin边界和late窗口都更稳")
P("CA RMSD的late own-mean≈baseline thermal（没有late局部broadening）；SASA总变化很小且方向不一致，DSSP helix/strand/coil fractions变化|Δ|≤.02→不是global unfolding/expansion。Basin边界旋转±10°/JS bins24–72下，1UBQ两批/1CRN/1VII的heat−sham contrast方向稳定；1PGB380≈0/负，420远高于380。Late最后325ps basin TV在1UBQ heat和1PGB420稳定不衰减；1PGB420/1UBQ420 switch rates仍高、forward/reverse flux平衡（1PGB420 β↔PPII215.7/217.3），无kinetic trapping/directed flow。以上支持folded-state reversible substate redistribution over sampled window，仍不证明equilibrium/detailed balance。")
H2("6.7 Numeric audit：p值口径统一")
P("新增脚本84从trajectory-level CSV直接重算headline数字，发现旧report部分exact p口径/精度不一（结论方向不变）：1UBQ combined heat−pressure p=.000466、heat−sham=.000155；1PGB380 p=.9475/.7321；1VII p=.062/.154；1CRN p=.178/.221。最终report将统一引用audit重算值并注明检验口径；4AKE final24保留其validation脚本exact p（.0001554/.000622）并注明不同cohort/统计量。")
H1("七、到2026-12-29 00:30为止的结论分层（tightened version）")
H2("A. 主论文应保留的稳健结论（Tier A）")
B("A1 短热脉冲在4AKE与1UBQ导致稳健的late方向无关几何残余，显著高于pressure/sham，控制initial、独立CA RMSD、多窗口均支持；pressure tested doses（2500–8000bar）无同等残余（1PGB pressure8000 remote已完成待下载分析；严格work/energy匹配仍有caveat）。")
B("A2 1PGB在380K robust negative（combined n8）、420K strong positive（n3 pending dense grid），且独立CA RMSD同步跳升；local heat400 n4中间态。这是protein-specific steep/threshold-like transition的proof-of-principle，但sharp threshold尚未证明。")
B("A3 Residual伴随稳固的backbone Ramachandran substate population redistribution（TV/JS；非R/熵升高、非全局展开、非简单broadening）；boundary/bin/stationarity/kinetics都支持“sampled window内可逆population shift”，不是kinetic trap或单向流。")
B("A4 Controlled model中稳健结构原则：α-helix buffered；coil/loop carry最大redistribution；baseline torsional mobility低的residues更易shift/TV；**静态低packing密度独立作用未成立**。")
B("A5 Native heavy-contact occupancy loss与Hbond turnover/convergent structural readout在heat/420出现，伴随torsion shift；这些是convergent not independent proofs，不能说已证明因果。")
H2("B. 支持性/边界/探索（Tier B–C）")
B("1UBQ heat dose窗口（320 subthreshold→380/420 positive）；4AKE heat310–420梯度；1PGB pressure2500低残余；4AKE380 quench n3；temperature audit；1VII/1CRN边界hetero；1AKI阴性；50ns n1探索；PGB dense grid/quench在跑。")
H2("C. 已收回/降级/阴性（不再作为主论文positive mechanism）")
B("C1 sharp threshold已证明、quasi-equilibrium/detailed balance/热力学ΔG已证明、three independent proofs、Hbond/packing→torsion因果链：全部收回或降级为hypothesis/exploratory。")
B("C2 低packing密度独立决定responsiveness：controlled model null（p=.93/.13），收回。")
B("C3 torsion–contact dynamic coupling是threshold必要coherence机制：1PGB420不增反微降，降级。")
B("C4 baseline contact cooperativity/PR/fragility预测threshold：negative/不稳定，supp。")
B("C5 tokenizer压力历史分类/token-ID/hotspot/方向模板、single-residue heat hotspot、baseline RMSF/slow PCA/B-factor/static features预测、local hydration、DCCM：阴性/不重复/仅supp或methods。")
B("C6 早期错误/撤回：token µm、energy Å/nm、1PGB“uniformly insensitive”、remote-only rho=1/Pearson.907、token502/C-term hotspot、quench日志bug、温度回归inconclusive：只作methods/appendix史料，不进主论证。")
H1("八、当前一句话结论")
P("短热脉冲在4AKE和1UBQ留下稳健、可逆、无熵增/无整体膨胀的folded-state coil/loop backbone substate重分配，并伴随native接触与Hbond turnover；1PGB从380K无响应到420K在late residual、R_split、物理CA RMSD、torsion/contact/Hbond读出上同步增强（400K为中间态），支持“蛋白特异steep threshold-like gating + 非helix/baseline torsional plasticity依赖的亚态重分配”机制假说——但sharp threshold、因果性、低packing独立作用、动态coupling必要性和跨蛋白普适性均未建立。")
H1("九、仍待完成（截至快照，均不作为已完成结论）")
B("① 1PGB dense grid heat390/400/410/420 seeds921–926 n6（new4090两lane运行中；完成后需拟合linear/quadratic/4PL logistic/change-point模型、bootstrap transition不确定性）；本地heat400 n4已完成但作为独立GPU中点复验。")
B("② 本地CUDA 1PGB heat420强quench seeds1401–1403（γ10/ps前100ps）刚启动，尚无结果；仍需1PGB380和1UBQ等quench对照。")
B("③ PGB pressure8000 remote已完成但尚未下载分析；pressure总work/能量匹配仍需谨慎。")
B("④ 第二force field/水模型（如CHARMM36m vs相容AMBER/TIP3P）及independent starting conformations：尚未做，是最重要独立验证缺口。")
B("⑤ Causal intervention：predefined coil/strand native-contact stabilization vs helix/energy/random controls；尚未做。")
B("⑥ Held-out baseline predictor（trained without outcome leakage）与multi-seed长时恢复（区分slow tail vs persistent shifted distribution）；尚未做。")
B("⑦ 最终报告数字统一审计、scripts/docs/data清单与阶段性GitHub同步（本次~grid完成后按用户安排执行）。")
H1("十、这段演化本身的方法学价值（文书可用的叙事线）")
B("1. 从“阴性/失败的token假说”里识别出有价值的异常：当原始假设失败时，不是停下，而是追踪残余现象并换问题。")
B("2. 一个意外的within-protein dose switch（1PGB380阴性→420阳性）比单纯多找一个阳性蛋白更有力，因为它控制了蛋白静态结构；但它也立即要求更密剂量网格，避免把未知形状误讲成sharp threshold。")
B("3. 每一步都主动找反例/对照：pressure/sham、initial匹配、CA RMSD物理量、边界蛋白、失败复现、controlled模型；好结论不是靠堆positive tests，而是靠能被杀死的claim留下来。")
B("4. 外部批评把故事从“over-strong mechanism”拉回可辩护的版本：低packing独立机制、coupling必要性、三维独立proof、equilibrium自由能都被降级；留下的机制更窄但更真：non-helical baseline torsional mobility + reversible substate redistribution + collective contact/Hbond accompaniment，加上1PGB steep dose transition的发现。")
B("5. 公开史料（报告、脚本、CSV、claims ledger、trials/negatives）比“只展示成功”的叙事更有学术信用；这也是本纪要保留失败与修订记录的原因。")
H1("附录：本地主要文档索引")
B("项目报告：PROJECT_REPORT_2026-12-28_NIGHT.md；PROJECT_REPORT_2026-12-28.md；PROJECT_REPORT_2026-12-27.md。")
B("筛选/账本：05-analysis/confirm/MAIN_PAPER_EVIDENCE_TRIAGE.md；CLAIM_LEDGER.md；gptrecommendations.md。")
B("机制文档：THRESHOLD_MECHANISM_420.md；CONTROLLED_STRUCTURAL_MODEL.md；ALT_METRICS_420_RESULTS.md；BASIN_SENSITIVITY_RESULTS.md；LATE_STATIONARITY_EXPLORATORY.md；SASA_DSSP_VALIDATION.md；TORSION_CONTACT_COUPLING_EXPLORATORY.md；CONTACT_COOPERATIVITY_EXPLORATORY.md；RAMACHANDRAN_MECHANISM_EXPLORATORY.md；HBOND_REWIRING_EXPLORATORY.md；HEAVY_ATOM_CONTACT_EXPLORATORY.md；TEMPERATURE_RECOVERY_CHECK.md。")
B("数值/脚本：05-analysis/confirm/84_numeric_audit.py → stats_results/NUMERIC_AUDIT_SNAPSHOT.md；76–83系列CPU验证脚本；79_threshold_dose_response.py（待grid完整后拟合）。公开仓库：github.com/qqiumax/molecular-recovery-debt（最近阶段push commit5da53f1，之后新CPU验证待下一次阶段同步）。")

# ---------- Markdown ----------
md=[f"# {TITLE}",f"*{SUBTITLE}*",""]
for kind,val in blocks:
 if kind=="h1": md += ["## "+val,""]
 elif kind=="h2": md += ["### "+val,""]
 elif kind=="p": md += [val,""]
 elif kind=="b": md += ["- "+val,""]
 elif kind=="table":
  headers,rows,note=val; md += ["| "+" | ".join(headers)+" |","|"+"---|"*len(headers)]; md += ["| "+" | ".join(str(x).replace("|","\\|") for x in row)+" |" for row in rows]; 
  if note: md += ["",f"*{note}*"]
  md += [""]
open(base+".md","w",encoding="utf8").write("\n".join(md))
# ---------- DOCX ----------
doc=Document(); sec=doc.sections[0]; sec.left_margin=sec.right_margin=Inches(.8); sec.top_margin=sec.bottom_margin=Inches(.7)
# set default fonts
st=doc.styles["Normal"]; st.font.name="Microsoft YaHei"; st.font.size=Pt(10.5); st._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
for sty in ["Heading 1","Heading 2","Title"]:
 try:
  s=doc.styles[sty]; s.font.name="Microsoft YaHei"; s._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
 except Exception: pass
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run(TITLE); r.bold=True; r.font.size=Pt(17); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei"); r.font.color.rgb=RGBColor(0x1F,0x3A,0x5F)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run(SUBTITLE); r.italic=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor(0x55,0x55,0x55); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
doc.add_paragraph()
for kind,val in blocks:
 if kind=="h1":
  p=doc.add_paragraph(); r=p.add_run(val); r.bold=True; r.font.size=Pt(13.5); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei"); r.font.color.rgb=RGBColor(0x1F,0x4E,0x79); p.paragraph_format.space_before=Pt(10); p.paragraph_format.space_after=Pt(4)
 elif kind=="h2":
  p=doc.add_paragraph(); r=p.add_run(val); r.bold=True; r.font.size=Pt(11.5); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei"); r.font.color.rgb=RGBColor(0x2E,0x5E,0x7E); p.paragraph_format.space_before=Pt(6); p.paragraph_format.space_after=Pt(2)
 elif kind=="p":
  p=doc.add_paragraph(val); p.paragraph_format.space_after=Pt(5); p.paragraph_format.line_spacing=1.15
 elif kind=="b":
  p=doc.add_paragraph(val,style="List Bullet"); p.paragraph_format.space_after=Pt(3); p.paragraph_format.line_spacing=1.1
 elif kind=="table":
  headers,rows,note=val; tb=doc.add_table(rows=1,cols=len(headers)); tb.style="Light Grid Accent 1"; tb.alignment=WD_TABLE_ALIGNMENT.CENTER
  for i,h in enumerate(headers):
   c=tb.rows[0].cells[i]; c.text=""; r=c.paragraphs[0].add_run(h); r.bold=True; r.font.size=Pt(8.5); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
  for row in rows:
   cells=tb.add_row().cells
   for i,x in enumerate(row):
    cells[i].text=""; r=cells[i].paragraphs[0].add_run(str(x)); r.font.size=Pt(8); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
  if note:
   p=doc.add_paragraph(); r=p.add_run(note); r.italic=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor(0x44,0x44,0x44)
doc.save(base+".docx")
print(base+".docx"); print(base+".md")

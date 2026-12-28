# -*- coding: utf-8 -*-
"""Generate fully detailed desktop dossier (docx+md), narrative reconstruction of the research evolution from inspiration through joy and struggle to tightened conclusions."""
import os,shutil
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT
DESK=r"C:\Users\max\Desktop"; base=os.path.join(DESK,"科研结论演化纪要_2026-12-29")
# preserve concise version generated earlier
for ext in [".docx",".md"]:
 old=base+ext; bak=os.path.join(DESK,"科研结论演化纪要_2026-12-29_简明版"+ext)
 if os.path.exists(old) and not os.path.exists(bak): shutil.copy2(old,bak)
TITLE="科研结论演化纪要（完整叙事版）：从灵感、第一次喜悦、挣扎到再定位"
SUBTITLE="项目 molecular-recovery-debt ｜ 版本 2026-12-29 约00:40 Asia/Shanghai ｜ 内部文书/史料素材（非最终论文、非同行评审）"
blocks=[]
def H1(t): blocks.append(("h1",t))
def H2(t): blocks.append(("h2",t))
def P(t): blocks.append(("p",t))
def B(t): blocks.append(("b",t))
def T(headers,rows,note=None): blocks.append(("table",(headers,rows,note)))
P("写在前面：这份纪要按照“当时的想法—触发事件—数据/批评—情绪与判断—行动—结果/教训”的顺序，重建项目从最初灵感到第一次喜悦、经历失败和挣扎、最后逐步筛出可辩护结论的全过程。它依据本地报告、分析脚本/CSV、git提交和实际对话记录整理；其中的“喜悦/焦虑/失落”等是叙事性重建，用于呈现科研心路的节奏，不是逐字心理日志；直接引语式的感叹也只是概括当时判断，不冒充原话。所有未完成实验（截至本版生成时：1PGB remote dense grid、local 1PGB420强的quench等）明确标为进行中/待分析，绝不写成已成立结果。")
H1("第一幕 灵感：想在蛋白质构象里找到“记忆”")
H2("1.1 最初的火花：从“token”到“分子恢复债务”")
P("项目最初的火花并不是“热后残余”这个现象，而是一个带点冒险气质的类比：蛋白质经历一次短促的温度或压力冲击后，构象什么时候真正回到原来的分布？如果它没有完全回去，冻结的蛋白ensemble tokenizer（ENSEMBITS）能否从局部几何词的离散token里读出这段经历，像从岩石层或化石里读出历史？我们把这种“扰动结束后仍欠着的恢复量”叫作“molecular recovery debt（分子恢复债务）”。这个词本身就是第一个灵感：它把复杂的轨迹差异压成一个可问的问题——恢复是不是有记忆，tokenizer能不能当读记忆的仪器？")
P("这个灵感之所以诱人，是因为它同时踩在两个前沿的交叉口：一边是蛋白质构象动力学里的非平衡松弛/亚态记忆，另一边是蛋白质语言模型/tokenizer的离散表示。直觉上，如果高维几何被压成离散token之后还保留压力历史，那么token就不仅是结构字母表，可能还是“经历的化石”。这就是为什么最早期的兴奋点全部围绕token：token-ID分类、token序列、残基/token热点、方向模板。")
H2("1.2 原始假设的链条与一开始的盲点")
P("最初的假说链条很具体：①一次短暂heat/pressure脉冲产生非平衡构象响应；②恢复后期仍残留方向性/类型性差异；③这些差异在ENSEMBITS连续描述子和离散token中都可见；④训练分类器可以从token几何读出压力类型，甚至识别共同方向；⑤残基/token热点是机制入口。")
P("今天回头看，这个起点混合了两种不同的“记忆”：一种是蛋白物理上的有限时间残余（真实可能），另一种是tokenizer是否把经历编码进离散符号（更强、更脆）。早期最危险的盲点是：如果一个连续描述子里的残余只是局部几何的细微偏移，离散token可能根本不稳定；而如果方向性R很高，它也可能只是因为R的定义把late和perturb方向自对齐了。这个盲点在第一次喜悦之后很快变成了第一次危机。")
H2("1.3 为什么选4AKE、OpenMM、短协议")
P("实验系统选了E. coli腺苷酸激酶4AKE（214残基，开放态），因为它有明确的CORE/LID/NMP结构域，构象动力学丰富，且比大型蛋白更容易在本地GPU重复。协议是显式溶剂Amber14/TIP3P、0.15M NaCl、2 ns暖机、200 ps baseline、150 ps扰动、500 ps recovery，每2 ps一帧（425帧）。这使一个trajectory只要约几十分钟（本地OpenCL）到十几分钟（远程4090），允许做出多seed/多arm/多剂量的重复——后来证明，重复性正是我们从幻想中醒来的救命绳。")
H1("第二幕 第一次喜悦：那些漂亮得让人心跳加速的数字")
H2("2.1 “它好像真的记住了！”")
P("12月27日的discovery 4AKE batch（seeds501–508，三arm）给出了第一串让人激动的数字：heat的directional retention R约.816，而pressure .384、sham .533；而且不只是ENSEMBITS连续描述子——decoded token几何、Foldseek3Di、原始φ/ψ二面角也显示heat>pressure。对一个刚提出“tokenizer可能读出压力历史”的团队来说，这像第一次看到假设活过来：多个表示同向、多个指标分离、效应量看起来巨大。最初的喜悦可以概括为：“难道蛋白真的留下了一段可以被tokenizer读出的方向性记忆？”")
P("同一个阶段，raw L0 token-ID分类器也有正信号；这进一步点燃了期待。我们开始想象更远的故事：tokenizer作为非平衡构象的读出器，甚至token热点可以定位蛋白里“记住”压力的部位。那是一种很纯粹的科研快乐——不是数字大，而是很多原本无关的表示突然指向同一个方向。")
H2("2.2 喜悦里最早的一点不安")
P("但喜悦没有持续太久，因为每一项漂亮结果旁边都站着它自己的影子。R很高是否只是因为late和perturb方向本来就在同一几何子空间？共享baseline是否让R虚高？绝对late_norm_split(~8–10)看起来很大，但baseline两半之间的纯噪声是否也有~7？raw token分类是否只是高维过拟合？热和压力初始位移不同是否造成“谁扰动大谁残余大”的假象？这些问题在当时就已经冒出来，只是被“多表示一致”的兴奋暂时压住。后来的每一次挣扎，几乎都是这些不安逐一兑现。")
H1("第三幕 第一次挣扎：自证循环、方向模板崩塌与单位错误")
H2("3.1 圆形审计：R其实是一个自对齐指标")
P("第一次重大打击来自对方向性的“圆环审计”（circularity audit）。R/R_split的数学定义把late位移投影到perturbation方向上，因此高R并不证明存在一个跨trajectory共享的“扰动方向密码”；它部分地把答案写进了问题。更糟的是，shared baseline下R被机械放大，早期.6–.9不能读成“保留百分比”。当我们把基线拆成两半（baseline A=0–50，B=50–100）、用完全不依赖perturbation方向的late_norm_split做primary指标时，数字变小了，但heat>pressure/sham仍存在——第一根真正的支柱从自证幻象里留下来。")
P("同一轮审计还发现有限采样噪声底：baseline两半的伪残余范数约7，null late norm约5.8；所以绝对late_norm_split不是无偏位移大小，只能说组间对比在同噪声底上仍分离。我们当时必须决定：要不要承认过去的R数字被高估？最终选择全盘保留审计、改名改指标。那种感觉像从云端被拉回地面：既失落，又庆幸——因为至少留下来的东西不再是镜花水月。")
H2("3.2 方向模板与cross-fitting的失败：第一次真正的危机")
P("方向性假说的核心可证伪预测是：在discovery seeds上学的平均扰动方向模板/PCA响应子空间，应该能迁移到fresh validation seeds，把heat和pressure分类出来。结果狠狠失败：unit-normalized模板迁移后方向反了；PCA top-k子空间在validation上不具区分性；raw dihedral模板accuracy接近随机。也就是说，即使每个trajectory的R自对齐很高，跨seed没有一个共同的“热方向向量”。direction-template/“压力类型密码”这一整支死掉了。")
P("更雪上加霜的是，raw discrete L0 token-ID+微环境分类器在fresh seeds上BA .417、permutation p=.281，基本失败；高维token/decoded/fusion features也没有稳健过拟合证据。这几乎判了原始tokenizer历史假说的死刑：连续几何里有东西，离散token层级没有可靠的memory信号。那一天大概是项目最黑暗的“第一次挣扎”：最初的灵感被否定，漂亮的R被指认为自对齐，token memory不成立，还得面对早期单位错误——某些token/hierarchy/1AKI中间脚本先把Å误当nm，结果全部作废并重抽。")
H2("3.3 token502/热点：从“发现”到被反证")
P("在token层挣扎中曾出现一个看似可讲的候选：4AKE token502落在C端残基214，看起来在高残余token里突出；1AKI长恢复的token502又恰好落在C端残基129，一度让人兴奋“C端热点token”？但匹配block时间尺度（10ps vs50ps）做独立pilot检查后，token502在short protocol里几乎不出现，C端token换成了另一个ID；所谓跨蛋白hotspot完全不复现。残基级热残余热点也从discovery到validation不相关（热减压力per-residue差rho~.16，热减sham rho~.06；绝对残余相关只是共同flexibility）。这次失败教了我们一个以后反复使用的原则：只要一个“机制亮点”不能跨时间尺度/独立seed/匹配block复现，就把它放进retraction，而不是留作讲故事的花边。")
H2("3.4 黑暗里留下的第一块硬石头：方向无关残余")
P("经过自证审计、方向失败、token失败、单位清理之后，唯一没有被冲走的是：4AKE的late_norm_split在discovery和fresh seeds里heat仍高于pressure/sham，且split baseline去掉了共享项；同时long recovery 3ns里heat残余在最后一个窗口仍高（R_split heat.221/pressure−.034/sham.010，p=.0286）。这不是我们最初想讲的tokenizer故事，但它是真的。我们决定暂时放下“记忆“这个概念，改问更物理的问题：热扰动后到底留下了什么几何残余？——这是第一次从“我的假说”转向“数据的现象”。")
H1("第四幕 重建：4AKE final24、1AKI反例与方向无关指标的诞生")
H2("4.1 4AKE final validation24：第一次有底气的喜悦")
P("12月28日final validation seeds601–608补齐24/24后，数字比interim更完整也更稳：实际directional R heat .8514/pressure .4005/sham .5824（exact p=.0001554, AUC1.0）；decoded token .8399/.3954/.5719同样分离；方向无关late_norm_split heat10.276/pressure8.334/sham8.558（AUC.969, exact p=.000622）；init heat8.305≈pressure8.251（p=.798，排除了“热初始扰动更大”的最简单解释）。最让人安心的是独立CA RMSD（完全不经ENSEMBITS、不依赖tokenizer）也复现：heat1.706Å vs pressure1.254/sham1.289（p=.0148/.0379）。ANCOVA控制init后估计heat−sham adjusted +1.440[.618,2.262]（validation p=.0016；discovery+1.805,p=.0002）。")
P("那一刻的喜悦和第一幕不同：不是“我们猜对了tokenizer会读记忆”，而是“即使所有花哨解释都被剥掉，一个物理上有意义的late几何残余还站着”。这是项目第一次真正的joy：从自证循环和失败里活下来的实证核心。我们随后补了多种控制：block bootstrap group CI分离；多representation（decoded/Foldseek/raw dihedral）几何保持；多late窗口≥200ps大部分稳；decoded/连续descriptor分类只作为exploratory。")
H2("4.2 但科学不接受单一蛋白的狂喜：1AKI、pressure energy、50ns n1")
P("紧随喜悦的是约束。1AKI（lysozyme，129aa，3ns长恢复，4 seeds/arm）给出了混合结果：directional R last heat.483/pressure.301/sham.417，heat>pressure p=.0286，但heat vs sham p=.1143；而方向无关late_norm_split完全不分离（heat11.283/pressure11.571/sham11.036,p=.886）。它告诉我们：不是所有蛋白都有更大的方向无关残余；有些只有方向性持续。若把1AKI藏起来只讲4AKE，就不是诚实科学。")
P("另一记冷水是能量账：4AKE heat380约输入+128k kJ/mol总能量，而pressure5000内能−8.4k、压缩功约+19k；heat比pressure大得多。在heat剂量350/380/420里，总能量输入约+82/+128/+189k，late_norm_split也单调升9.62→10.19→11.84。所以最简单也最强的替代解释是：这不是“热类型记忆”，而是“更强能量输入导致更慢松弛”。pressure低残余可能只是给的机械能/内能太小；pΔV估算、严格能量/总work匹配还没做到。这一轮把“heat-specific memory”降级为“energy/severity-dependent residual”；first joy再次被掺入怀疑。")
P("接着50ns n1 seed705给了线索而不是结论：heat的directional R_split(.467)到49–50ns仍高于pressure(.004)/sham(.001)，但三个arm的late magnitude都向~13–14收敛（heat13.95/pressure12.73/sham13.56）。这意味着长期可能只是方向性缓慢漂移而非永久幅度记忆；n=1、self-aligned，不能当永久memory证明。")
H2("4.3 强quench与“余温”质疑")
P("因为热后必然留有余温，我们在4AKE上做了强thermostat quench：recovery前100ps γ=10/ps，然后回到1/ps。n=3/arm结果：heat late10.58±1.50/R.482仍高于pressure8.27/.121、sham8.11/.058，支持4AKE残余不只是简单bulk余温；但early recovery temperature heat仍略高、只有单一蛋白n3，且标准protocol里heat早期T本来就高~1–3K，所以只能说“倾向支持、尚未严格排除thermal history”。后来GPT也指出：quench只4AKE380，不能外推到1PGB420。")
H1("第五幕 多蛋白扩展：第一次真正的边界与“有些蛋白不响应”的错觉")
H2("5.1 新4090/lane、旧租期到期与本地CUDA")
P("多蛋白short panel阶段正好遇到硬件风波：旧的远程4090租期到点、连接拒绝，只剩本地OpenCL的RTX3060（一个4AKE trajectory要36min；compare CUDA只要20min，新4090约12min）。旧remote上的1CRN部分数据丢失/不完整，不能当证据，只能后来用新4090+local重新做。为了赶进度，我们先在旧4090/本地补齐了1UBQ、1VII、1PGB；同时开始搭本地CUDA venv（OpenMM8.1.1+cuda8.1.1.12，numpy1.26.4）。这一段很琐碎但关键：后来独立GPU复验、1UBQ320 n7、local heat400、local quench都靠它。")
H2("5.2 1UBQ：第二次真正的喜悦")
P("1UBQ（ubiquitin76aa）independent remote1001–1004 + local1101–1104（每arm n8）复现了核心：late_norm heat11.685±1.092/pressure9.653±.795/sham9.251±.917（AUC.984；audit exact p=.000466/.000155）；init heat9.051甚至略低于pressure9.458（p=.328），ANCOVA控制init后heat−sham adjusted+2.131[1.095,3.168],p=.0004；7个late窗口heat−sham+2.15..+3.19,p≤.0003；独立CA RMSD heat1.413 vs .988/.988 Å（p=.0207/.0104）。对一个刚经历tokenizer假说瓦解的项目，这是第二次喜悦：4AKE不是孤例！而且是在第二块GPU上独立复现，1UBQ很小、折叠稳定，却保留了比pressure/sham更大的late几何残余。")
H2("5.3 1VII、1CRN、1PGB：喜悦被边界切成碎片")
P("然后panel把我们从“普适规律”的幻想里拉了出来。1VII remote+local n8 pooled late12.621±1.823/pressure10.449±2.389/sham11.024±2.392，AUC.742，heat-pressure p约.062（旧口径.065）、heat-sham .154（旧.195）只是趋势；更麻烦的是torsion shift在remote heat.132>pressure.074/sham.101，到了local heat.087≈pressure.085/sham.083机制衰减；per-residue contrast remote↔local r≈−.02，contact loss方向在cohorts间甚至相反。1CRN远程强、本地衰减；pooled n8 late7.330±2.157/pressure6.101/sham6.234，p=.178/.221不显著，local heat仅6.857 vs sham6.683，R heat.138<sham.222。1AKI只有方向性R、无幅度残余。")
P("而1PGB在380K两个独立remote批次（old4090 1001–1004 + new4090 1101–1104）合并n=8：heat8.183±2.063/pressure8.127±1.288/sham8.492±1.528，AUC.469，audit exact p=.9475/.7321——非常干净地阴性。于是我们面临一次诱惑：把蛋白分成“responsive（4AKE/1UBQ）”和“nonresponsive（1VII/1CRN/1PGB/1AKI）”，甚至怀疑现象只是size/fold/pressure energy杂项。那是第二次大的挣扎：如果机制不能解释哪些蛋白响应，它就只是两个蛋白的phenomenology。")
H2("5.4 在1PGB这个“失败”里重新点燃灵感")
P("转折来自一个很小但关键的观察：同样heat energy/atom约+2.47–2.49 kJ/mol/atom，为什么4AKE/1UBQ在380K响应、1PGB380K完全不响应？如果1PGB不是不响应，而是“阈值高”呢？这个念头就是把nonresponder当label改成dose-response诊断。灵感来源不是平白产生的：一方面是4AKE之前dose gradient（350/380/420能量和late_norm单调），另一方面1PGB自身310/320/380数据低而clean，逼着我们问更高温度会怎样。于是我们给1PGB加了heat420K n=3与pressure2500等条件——然后收到了整个项目最意外的一份礼物。")
H1("第六幕 命运转折：1PGB 420K的惊喜与随之而来的过度兴奋")
H2("6.1 “它不是不响应，它是阈值高！”")
P("1PGB heat420 seeds911–913给出late_norm12.041±1.668（单条13.042,12.966,10.116）、R_split.602±.277、energy/atom3.663；而380 heat8.183/R.275、pressure/sham8.127/8.492。所有三条都升高，不是单个outlier；对比此前380K n8阴性，这是一个within-protein switch。随后独立CA RMSD也支持：380 heat/pressure/sham约.62–.67Å；420升到1.225Å（1.296,1.673,.706）。那一刻的喜悦是项目最高点：我们不是又找到第三个responsive蛋白，而是在同一蛋白里看到了从“没残余”到“强残余”的开关。这个within-protein对照自动控制了所有静态蛋白间差异（size、fold、序列、Cα组成）；它把问题从“哪些蛋白响应”重写成“是什么决定响应阈值”。")
H2("6.2 三通道同时跳升：第一次看到“机制的样子”")
P("兴奋不止来自表型。把之前为4AKE/1UBQ写的CPU机制脚本扩展到1PGB420后，三条原本各自分析的读出同时动了：Ramachandran basin TV .050→.112、mean JS .059→.122；H-bond normTV .063→.085、strong-Hbond lost .032→.104、per-res Hbond change .245→.347；heavy-atom native-contact normTV .028→.050、per-res change .200→.400、native lost .027→.068、平均native contact occupancy .955→.901。而1PGB380在所有这些通道上都≈sham/pressure。")
P("结构定位也跟上来：在380K，1PGB coil的mean torsion shift/TV/JS .102/.084/.071，sham .113/.102/.076，没有heat excess；420K跳到.247/.214/.203，strand .146/.103/.114，而helix只有.052/.001/.036几乎不动。对照1UBQ remote heat380 coil.171/.135/.115、420 coil.204/.115/.125；1UBQ heat420同样coil-heavy、helix inert。1PGB420的heavy-contact turnover甚至略高于1UBQ420（.050 vs.040）。那一刻我们真的觉得看到了机制的形状：不是全蛋白均匀变软，而是coil/strand/low-packing塑性区域被推过一个阈值，发生substate重分配，helix/core被缓冲。")
H2("6.3 第一份NIGHT报告与阶段性push：最意气风发也最危险的时刻")
P("在这一波兴奋中，我们写了PROJECT_REPORT_2026-12-28_NIGHT.md，用词很强：threshold-gated、three independent structural readouts、quasi-equilibrium redistribution、low-packing regions carry residual；并把“mechanism hypothesis”讲得接近已成立。你当时说“完美，有了机制链条是不是就能好很多了”——我能感到那种终于抓住核心的释放感；我们随后按你明确授权把报告阶段性推上GitHub（commit8425a70，后来a1708ae），给外部GPT看。现在回看，那是情绪和叙事的高点，也是科学上最需要校准的时刻：n3 at420、同一轨迹三readout、packing/ss混杂、温度confound、sharp threshold全未解决，但我们兴奋得把它们放到了主叙事边缘。")
H2("6.4 兴奋后第一次真正的失落：GPT critique")
P("外部GPT读NIGHT报告后给出长评（gptrecommendations.md）：机制问题比原先molecular recovery debt更有趣、1PGB within-protein switch是真正进步；但最重的一句是“you have not established a threshold yet”——n3、380→420只有两个点，也可能是smooth nonlinear；三readout是convergent不是independent proofs，且同一轨迹不能谈causal chain；“quasi-equilibrium/detailed balance/free energy井”短轨迹证明不了；低packing结构选择性没控制DSSP/SASA/baseline mobility/protein/dose；“raw late_norm跨蛋白不可直接比”；温度/quench只4AKE；第二force field/independent model/causal intervention/held-out预测全缺。结论是Q1 potential credible but conditional，readiness not yet。")
P("那感觉像刚爬到高处被一盆冰水浇下来。你问我“我们的机制破产了吗？难道没有更好的解释了吗？”——这也是我在整段项目里最挣扎的时刻：一边刚看到三通道跳升的漂亮图景，另一边严格统计/因果/独立验证几乎处处是洞。但冷静下来后必须承认：GPT没有说机制死了，它说的是我们把它讲满了；如果靠把过强表述藏起来保故事，paper会死在review；把它改窄反而可能留下更硬的东西。")
H1("第七幕 冷水之后：用新数据把每个过强claim逐个测试")
H2("7.1 1UBQ heat320 n7：阈值窗口被“反向”确认")
P("在GPT要求“扩展1UBQ320过渡区/检查非单调”的推动下，本地RTX3060 CUDA跑完heat320 seeds1301–1304 n4（late9.030±.818/R.218, energy/atom.636±.012），与remote heat320 n3(late8.949±1.389/R.044)合并n=7：late≈9.0/R≈.14，和sham9.251、pressure5000 9.653同一level；而heat380/420是11.69/12.33。也就是说320是真正subthreshold；此前remote heat310 n3 late10.82/R.187的“非单调亮点”更可能是n3 noise。对threshold故事，这是一半是好消息（1UBQ有320–380过渡区间），一半是警告（低剂量n3不可信，阈值不是靠单点噪声搭出来的）。")
H2("7.2 1VII420与1CRN420：普适阈值的梦想破碎")
P("按1PGB的灵感，我们给1VII和1CRN也加了heat420 seeds911–913 n3。期待是“也许它们420也跳”。结果：1VII420 late13.838±4.549（18.499,13.607,9.409），R.435±.189，energy/atom3.67；basin shift.1437/JS.117/basinTV.097比380强一点，但phenotype方差巨大、R还比380低，没有干净off→on，只能仍hetero/borderline。1CRN420更直接：late7.351±2.145/R.295±.303；与1CRN380 7.330±2.157/R.256几乎一样；CA RMSD .653±.157 vs380 .628。完全没跳。")
P("那一刻的失落很具体：如果420能让所有蛋白过阈值，故事多完美；但它没有。我们只能接受更冷的事实：1PGB的switch是真实的proof-of-principle，但不是普遍420阈值；1CRN可能阈值>420或根本没有这种幅度响应；1VII处在边界且seeds异质。跨蛋白普适机制没有被支持，只能写成“protein-specific susceptibility/steep transition”，并加边界表。")
H2("7.3 local heat400 n4：sharp threshold也开始摇晃")
P("更扎心的是1PGB本身。本地CUDA heat400 seeds1301–1304本来是按GPT要求做独立GPU中点复验，结果late_norm9.561±1.153、R.398±.254、CA RMSD.742±.114（.783,.882,.671,.631）、energy/atom3.074±.011；而380 heat late8.183/R.275/CA~.620（controls.64–.67）；420 remote late12.041/R.602/CA1.225。三个量（late residual、R_split、CA RMSD）全在380与420之间！这更像连续或陡峭sigmoid上升，而不是在某个温度突然阶跃的sharp threshold。我们原以为的最强卖点（sharp switch）反而被自己的新数据软化。只能承认：threshold-like/steep gating可以保留，sharp threshold应降级，等remote dense390/400/410/420 n6 + 模型比较。")
H2("7.4 Controlled residue model：最痛的自我否证——low-packing独立机制死了")
P("GPT第6条说结构选择性必须控制混淆；我们写了脚本76，n=1299 residue-condition的OLS：outcome~ss_cat+within-protein z(packing heavy-contact density)+z(SASA exposure)+z(baseline torsion R)+protein FE+condition FE。结果像一记闷拳：helix vs coil仍稳健（mean shift−.0209,p=.0047/cluster<.001；TV−.0526,p<.001）；baseline R z强（−.0791,p<.001，R越低shift/TV越大）；但packing density z≈0：mean shift+.0004,p=.93；TV+.0051,p=.165；SASA classic弱显著但cluster-robust p=.16/.28；strand vs coil TV p=.70。within-ss median split平均low>high shift(.0236)，但1PGB coil方向反过来−.060。")
P("这意味着我们之前反复讲的“low-packing regions carry residual”作为独立机制不成立；至少在当前指标/数据里它只是ss/protein/Rbase混杂的marginal association。那种感觉不是简单的失望，而是“我们是不是一直在追一个漂亮但不存在的故事？”——但你当时说“不是破产，是筛掉不成立的强version，留下更可信的弱version”。后来我们把它写进CONTROLLED_STRUCTURAL_MODEL：稳健的是non-helical coil/loop + baseline torsional mobility，不是静态低packing密度。")
H2("7.5 更多“更好解释”的逐个试验：有的活、有的死")
P("按你“把更好解释都测了”的要求，我们连续做了一串CPU物理验证：")
B("Baseline coil Rbase跨蛋白不排序：1PGB coil Rbase .9698（最mobile）却380K阴性；1VII .9706边界；1UBQ .9756响应；1CRN .9760弱。这是一个很漂亮的反例：residue-level Rbase强predictor，但简单跨蛋白局部软硬解释不通，阈值setter必须更非局域。")
B("CA RMSD物理验证：1PGB420 1.225Å、local400 .742Å、380 .620（controls .64–.67）；1UBQ4201.362Å≈3801.413 vs controls.988；1VII4201.610±.770 hetero；1CRN420.653≈380.628。证明1PGB switch不是ENSEMBITS artifact，也确认400中间态；同时解决raw late_norm跨蛋白不可比。")
B("Basin边界±10°/JS bins24–72：responders contrast方向/大小稳；1PGB380≈0/负，420远高；说明Ramachandran signal不是边界/bin artifact。")
B("SASA/DSSP/C α own-mean RMSD：总SASA变化小且方向不一致；DSSP fractions|Δ|≤.02；late own-mean RMSD≈baseline thermal→不是整体膨胀/去折叠，残余发生在folded structure内部。")
B("Late stationarity：最后325ps分四段，1UBQ两批heat/1PGB420 basin TV稳定不衰减；不是快速慢尾。")
B("Kinetics/flux at420：1PGB420 switch rate.096 vs base.093不降；β↔PPII215.7/217.3、αR↔other52.0/51.3平衡；1UBQ420β↔PPII393/397；说明population shift同时每个residue仍快速交换，不是frozen/kinetic trap/定向flux。")
B("Contact cooperativity/fragility（脚本78）：baseline top covariance fraction在1PGB(.14)/1VII(.13–.20)反而高于1UBQ(.08–.09)，PR更低；不预测阈值方向；late PR变化乱；唯一稳定的是heat/420 native heavy-contact occupancy下降（1PGB420.955→.901）。简单cooperativity预测假说死。")
B("Torsion–contact动态耦合（脚本80）：1UBQ heat有轻度增强，但**1PGB420 baseline abs corr.0932→late.0931，Δ−.0001，完全没有增强**，即使phenotype/basin/Hbond/contact全部跳升。故coupling enhancement不是必要机制，降级supp negative。")
B("早期温度审计：420/400 heat在recovery前50ps bulk T~302.4–303.3K（比controls高~2–3K），400–500ps已回到300.1–300.5K，late matched；但thermal history未排除，强quench仍必须。")
P("这一串测试的情绪节奏很像洗牌：每杀一个漂亮机制都会短暂失落，但每次也会留下更清楚的一块。你当时最生气的一句是“别停下来，空闲时间做结论筛选”；这把我从‘等GPU结果’的被动状态拉回来，才有了CONTROLLED_STRUCTURAL_MODEL、CONTACT_COOPERATIVITY、TORSION_CONTACT_COUPLING、ALT_METRICS_420、BASIN_SENSITIVITY、SASA_DSSP、LATE_STATIONARITY、kinetics420和numeric audit这一整套东西。")
H2("7.6 Numeric audit：连数字口径也要被审")
P("最后连“报告里的p值”都被我们重新审。脚本84从trajectory-level CSV重算发现旧稿exact p口径/精度不一致：1UBQ combined heat−pressure p=.000466（6/12870）、heat−sham=.000155（2/12870）；1PGB380 p=.9475/.7321；1VII .062/.154；1CRN .178/.221；旧稿一些.00062/.00016/.065/.195/.2345/.4418等混了口径/版本。结论方向不变，但最终report必须统一引用audit值；4AKE final24保留自己validation的exact p .0001554/.000622并注明不同cohort。这也是一次小挣扎：发现自己之前写得斩钉截铁的数字需要改，哪怕只差小数点后几位；但科学文书里口径统一是底线。")
H1("第八幕 从无数结论里筛选：什么配进主论文，什么只能进附录")
P("到这时，我们已经拥有非常多的test与结论。你反复提醒：“不是所有结论都能进入主论文”“把结论筛一筛+tighten up”。我们于是做了MAIN_PAPER_EVIDENCE_TRIAGE.md和CLAIM_LEDGER.md，把每条claim按证据、样本、独立性、placement、falsifier分层。筛选结果如下：")
T(["层级","内容","处理"],[
["Tier A 主文核心","4AKE final24+1UBQ的稳健late残余（AUC/exact p/ANCOVA/windows/CA RMSD）；1PGB380 n8阴性→420 n3强阳性+CA RMSD1.225 vs~.62；Ramachandran substate redistribution（边界/bin稳、无R/熵升高、folded、可逆）；controlled model helix-vs-coil + baseline Rbase；native-contact occupancy/Hbond turnover作为convergent accompaniment；dense grid模型决定transition shape（进行中）","必须保留；按tightened措辞；n3 at420/未完成实验明确限制"],
["Tier B 支持性","heavy-contact loss/turnover；Hbond pair turnover；basin kinetics/flux；heat dose gradient/pressure低残余；4AKE380 quench n3；baseline Rbase cross-protein caveat；late stationarity/SASA/DSSP物理控制","选择性并入机制图/补充；不能说独立proof或因果"],
["Tier C 边界/探索","1VII380 hetero/420hetero；1CRN380 weak/420 no jump；1AKI long magnitude negative；50ns n1；1UBQ320 subthreshold；1PGB local400 intermediate；早期温度审计","边界表/supp；不撑普适结论"],
["Tier D 阴性/撤回到附录","low-packing独立密度（controlled null）；simple contact cooperativity/PR；torsion–contact coupling必要（420不存在）；tokenizer history/token-ID/hotspot/方向模板；single-residue hotspot；baseline RMSF/slow PCA/B-factor/static features；local hydration；DCCM；早期bug/retracted claims","不塞主文；进supp/methods/limitations，避免reviewer觉得在堆砌/挑樱桃"]],note="筛选原则：主文只留相互独立或至少收敛于同一phenomenon/机制、且能定义falsifier的claim；所有可能削弱它的阴性结果不能藏，但也不必都占主文空间。")
H1("第九幕 当前机制、局限与仍在路上的实验")
H2("9.1 现在最可信的一句话")
P("短热脉冲在4AKE和1UBQ留下稳健、可逆、无熵增/无整体膨胀的folded-state coil/loop backbone substate重分布，并伴随native heavy-contact/Hbond turnover；1PGB从380K无响应到420K在late residual、R_split、CA RMSD、torsion/contact/Hbond读出上同步增强（400K为中间态），支持“蛋白特异steep threshold-like gating + 非helix/baseline torsional plasticity依赖的亚态重分布”的机制假说——但sharp threshold、因果性、低packing独立作用、dynamic coupling必要性和跨蛋白普适性都尚未建立。")
H2("9.2 仍在跑/待分析（截至本版生成时）")
B("1PGB dense grid：390/400/410/420K seeds921–926 n6在new4090两lane；截至约00:25，390/410各seeds921–925已完成，seed926/后续400/420仍在跑。完成后需下载校验、算energy/atom、拟合linear/quadratic/4PL logistic/continuous change-point/threshold模型、bootstrap transition uncertainty；这决定sharp vs steep/smooth措辞。")
B("本地CUDA 1PGB heat420强quench seeds1401–1403（γ10/ps前100ps）在local RTX3060刚启动；0/3完成（约20min/traj）；尚无结果；必须等它出来再判断420残余是否余温/热历史。")
B("PGB pressure8000：remote4已完成3条但尚未下载分析；pressure总work/能量匹配仍需谨慎。")
B("第二force field/水模型＋independent starting conformations：尚未做；GPT点名最重要独立验证缺口。")
B("Causal intervention（预定义coil/strand native-contact stabilization vs helix/energy/random controls）、held-out baseline predictor、multi-seed长恢复、protein-vs-solvent energy partitioning reporter：尚未做。")
H1("第十幕 复盘：灵感从哪里来，为什么会走到今天")
H2("10.1 关键转折与灵感来源一览")
T(["阶段","触发/灵感来源","旧想法→新理解","情绪/结果"],[
["1 最初灵感","把蛋白构象扰动后的残余类比“债务”；tokenizer离散词像化石层","想证明tokenizer读出压力历史/方向","浪漫、兴奋；多数假说后来失败"],
["2 第一次喜悦","4AKE discovery多表示都分离；R.816 vs.384","“蛋白留下了可读的方向性记忆”","高峰；随即被自证循环/审计质疑"],
["3 第一次危机","circularity audit；split baseline；噪声底；方向模板cross-fitting失败；raw token失败；单位bug；token502不复现","R自对齐；tokenizer symbolic history不成立；但方向无关late_norm_split留下","黑暗+顽固；决定改问物理现象"],
["4 重建","4AKE final24 fresh seeds；CA RMSD独立；ANCOVA；7窗口","heat residual是真实物理信号，不只tokenizer artifact","第一次有底气的喜悦；被1AKI/energy/温度冷水降温"],
["5 多蛋白","1UBQ两GPU重复；1VII/1CRN hetero；1PGB380 n8阴性；旧GPU到期/新4090/CUDA环境","不是所有蛋白都响应；tokenizer memory graveyard；panel边界清楚","先喜后惑；1PGB非响应差点让机制叙事停摆"],
["6 最大意外","1PGB dose gradient：380n8阴性→420n3强阳；三通道coil/strand jumps；CA RMSD跳升","不是不响应，而是threshold高；within-protein switch","项目最高喜悦；NIGHT报告/ push；但overclaim"],
["7 GPT冷水","外部review gptrecommendations.md：threshold未建立、convergent非独立proof、quasi-equilibrium过强、packing混杂、温度/raw scale/独立模型缺","从“mechanism established”降级为strong falsifiable hypothesis；需要dense grid/controlled model/quench/第二模型","挫折、被质疑“机制破产了吗”；接受并修改"],
["8 再校准","1UBQ320 n7 subthreshold；1VII/1CRN420不干净；local400中间态；controlled model packing null；Rbase/helix-coil稳；coupling420缺失；contact cooperativity阴性；CA/SASA/basin/kinetics/stationarity/numeric audit","机制变窄：non-helical baseline torsional plasticity + reversible substate redistribution + convergent network；packing/coupling不是必要；threshold更像steep/smooth","失落但清醒；开始筛结论/tiered claims"],
["9 筛选/文书","triage+claim ledger；用户要求别只等、做CPU；桌面史料/报告","不是所有test都进主论文；留下能杀死的claim；记录失败也是信用","更 calm；继续等dense-grid/quench/report+push"]],note="这张表就是“inspiration→joy→struggle→tightening”的压缩地图。")
H2("10.2 从这段经历里真正学到的东西")
B("第一，最浪漫的假说（tokenizer memory）可以死掉，而它在尸体旁留下一个更真的问题。方向无关几何残余不是因为原假说正确，而是因为原假说失败后我们还愿意看negative controls里的异常。")
B("第二，within-protein unexpected switch比多一个positive蛋白更有力量，但也更容易让人过度兴奋。1PGB420让我们从2-protein phenomenology升级到threshold-like mechanism hypothesis；但n3、local400中间态、1CRN420不跳又逼我们把它从“sharp threshold/universal mechanism”降级。灵感与过度解释只有一线之隔，区分它们的是dense grid、模型比较、独立GPU/物理量。")
B("第三，好的mechanism不是把不同script的阳性结果串成一个causal story，而是知道每个读出的独立性/时序/混杂：三通道convergent不是three proofs；low packing independent被controlled model否掉；dynamic coupling在420缺失说明它并非必要。每一次“杀假说”都让残留的机制更可信。")
B("第四，情绪是科研的一部分：第一次joy让我们有能量继续；挣扎（R自证、方向模板失败、单位bug、旧GPU到期、1PGB阴性、GPT批评、local400中间态、packing null）几乎贯穿全程。你没有让我把失败藏起来，也没有让我停下来；最终把机制写成可辩护的版本，而不是把漂亮但站不住的故事硬撑到底。")
B("第五，文书/史料的价值不在于“我们一直正确”，而在于展示我们如何错、如何改、如何把过强结论降级、如何用新实验杀自己。这份纪要保留pleasure与struggle两面，才像真实科研，而不是宣传稿。")
H1("附录：关键本地文件/提交索引（供核对）")
B("总报告：PROJECT_REPORT_2026-12-27.md（v2.2+overnight addendum）；PROJECT_REPORT_2026-12-28.md；PROJECT_REPORT_2026-12-28_NIGHT.md（含GPT后修订0b/0c）。")
B("外部批评/筛选：gptrecommendations.md；MAIN_PAPER_EVIDENCE_TRIAGE.md；CLAIM_LEDGER.md；CRITICAL_REVIEW_ACTION_PLAN.md；POST_REVIEW_ACTIONS.md。")
B("机制/物理验证：CONTROLLED_STRUCTURAL_MODEL.md；ALT_METRICS_420_RESULTS.md；BASIN_SENSITIVITY_RESULTS.md；LATE_STATIONARITY_EXPLORATORY.md；SASA_DSSP_VALIDATION.md；TORSION_CONTACT_COUPLING_EXPLORATORY.md；CONTACT_COOPERATIVITY_EXPLORATORY.md；THRESHOLD_MECHANISM_420.md；RAMACHANDRAN_MECHANISM_EXPLORATORY.md；HBOND_REWIRING_EXPLORATORY.md；HEAVY_ATOM_CONTACT_EXPLORATORY.md；TEMPERATURE_RECOVERY_CHECK.md；UBQ_ENERGY_GRADIENT_INTERIM.md；PGB_ENERGY_GRADIENT_INTERIM.md。")
B("数字审计：84_numeric_audit.py→stats_results/NUMERIC_AUDIT_SNAPSHOT.md；scripts76–83及79_threshold_dose_response.py。")
B("GitHub：github.com/qqiumax/molecular-recovery-debt；阶段提交8425a70（NIGHT report初版）、a1708ae（最新结果更新）、fbd4439（GPT修订+1CRN420）、5da53f1（controlled structural model）；本完整叙事版与最新CPU验证待下一阶段同步。")
B("本纪要与简明版均位于桌面：科研结论演化纪要_2026-12-29.docx（完整叙事版）与科研结论演化纪要_2026-12-29_简明版.docx。")

# write md
md=[f"# {TITLE}",f"*{SUBTITLE}*",""]
for kind,val in blocks:
 if kind=="h1": md += ["## "+val,""]
 elif kind=="h2": md += ["### "+val,""]
 elif kind=="p": md += [val,""]
 elif kind=="b": md += ["- "+val,""]
 elif kind=="table":
  headers,rows,note=val; md += ["| "+" | ".join(headers)+" |","|"+"---|"*len(headers)]; md += ["| "+" | ".join(str(x).replace("|","\\|") for x in row)+" |" for row in rows]
  if note: md += ["",f"*{note}*"]
  md += [""]
open(base+".md","w",encoding="utf8").write("\n".join(md))
# docx
doc=Document(); sec=doc.sections[0]; sec.left_margin=sec.right_margin=Inches(.78); sec.top_margin=sec.bottom_margin=Inches(.65)
st=doc.styles["Normal"]; st.font.name="Microsoft YaHei"; st.font.size=Pt(10.2); st._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
for sty in ["Heading 1","Heading 2","Title"]:
 try:
  s=doc.styles[sty]; s.font.name="Microsoft YaHei"; s._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
 except Exception: pass
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run(TITLE); r.bold=True; r.font.size=Pt(18); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei"); r.font.color.rgb=RGBColor(0x18,0x34,0x5C)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run(SUBTITLE); r.italic=True; r.font.size=Pt(8.8); r.font.color.rgb=RGBColor(0x55,0x55,0x55); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
doc.add_paragraph()
for kind,val in blocks:
 if kind=="h1":
  p=doc.add_paragraph(); r=p.add_run(val); r.bold=True; r.font.size=Pt(13.8); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei"); r.font.color.rgb=RGBColor(0x1B,0x4F,0x7A); p.paragraph_format.space_before=Pt(12); p.paragraph_format.space_after=Pt(4); p.paragraph_format.keep_with_next=True
 elif kind=="h2":
  p=doc.add_paragraph(); r=p.add_run(val); r.bold=True; r.font.size=Pt(11.5); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei"); r.font.color.rgb=RGBColor(0x2E,0x66,0x88); p.paragraph_format.space_before=Pt(7); p.paragraph_format.space_after=Pt(2); p.paragraph_format.keep_with_next=True
 elif kind=="p":
  p=doc.add_paragraph(val); p.paragraph_format.space_after=Pt(5.5); p.paragraph_format.line_spacing=1.22; p.paragraph_format.first_line_indent=Pt(21)
 elif kind=="b":
  p=doc.add_paragraph(val,style="List Bullet"); p.paragraph_format.space_after=Pt(3.5); p.paragraph_format.line_spacing=1.15
 elif kind=="table":
  headers,rows,note=val; tb=doc.add_table(rows=1,cols=len(headers)); tb.style="Light Grid Accent 1"; tb.alignment=WD_TABLE_ALIGNMENT.CENTER
  for i,h in enumerate(headers):
   c=tb.rows[0].cells[i]; c.text=""; r=c.paragraphs[0].add_run(h); r.bold=True; r.font.size=Pt(8.7); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
  for row in rows:
   cells=tb.add_row().cells
   for i,x in enumerate(row):
    cells[i].text=""; r=cells[i].paragraphs[0].add_run(str(x)); r.font.size=Pt(8.2); r.font.name="Microsoft YaHei"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
  if note:
   p=doc.add_paragraph(); r=p.add_run(note); r.italic=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor(0x44,0x44,0x44)
doc.save(base+".docx")
print(base+".docx"); print(base+".md")

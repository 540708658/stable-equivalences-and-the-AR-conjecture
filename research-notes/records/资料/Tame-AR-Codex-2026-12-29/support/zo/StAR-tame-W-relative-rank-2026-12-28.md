# 保留全部可接触遗漏顶点的有限秩子范畴

项目 2，2026 年 12 月 28 日。研究证明，待独立核对。以下是[迹商稿](StAR-tame-W-traceheart-2026-12-28.md)、[平方界](StAR-tame-W-square-2026-12-28.md)和[连接箭稿](StAR-tame-W-extension-2026-12-28.md)的结合。选管 $\mathcal U$ 如前，$\mathcal W\ne0$，$\Lambda$ 是实际端，$C=\Lambda/(K+\Lambda u\Lambda)$，$u,w,e$ 分别为选管、正交部分、混合的普通单模顶点和。这里允许一般非 (B) 管，不要求各个平移轨同长。使用实际端的有限根基清单及限制范畴的完备性。后者在原端是[完备稿](StAR-tame-W-completion-2026-12-28.md)的结论。迁移问题见末节。

## 1　保留哪些顶点

设
\[
 \mathcal R=\{X\in\operatorname{mod}C:\operatorname{soc}X
                         \text{ 只含 } e\text{ 上的单模}\}.
\]
即去掉最大 $w$ 支撑子模后不变的那些模。它对普通子模、直和项、扩张封闭。这里**保留**允许 $w$ 顶的对象。按迹商稿 (3)，对 $X,Y\in\mathcal R$，
\[
       \operatorname{Hom}_C(X,Y)=H(X,Y)=D(X,Y),
                 \quad I(X,Y)=0,\qquad \Phi(M_X,M_Y)=0 .             \tag{1}
\]
事实上第一变量可取任意 $C$ 模，因为 $Y$ 中没有非零的 $w$ 支撑子模。每件非零 $X\in\mathcal R$ 无投射、选管、正交部分直和项。投射由 (1) 排除，选管由迹商稿排除，正交部分用组成列上的 $b$ 加法及每个非零项均有混合底。对所有普通单模之和 $S$，$\Phi(M_S,M_X)=0$，因为 $u$ 部分限制为零，其余用 (1) 的上述加强。故平方界 (4) 使所有 $M_X$ 落在同一件有限限制清单的加性闭包内。此处说的是限制后的类型有限，未用 $\mathcal R$ 本身表示有限。

继承普通正合列称为普通结构。记 $Y^0$ 为最大 $w$ 支撑子模，$\bar Y=Y/Y^0$。这仍无 $w$ 底。每支 $Y\to X$、$X\in\mathcal R$ 唯一经 $\bar Y$ 分解。因此普通结构有足够的投射，全部不可分解投射为
\[
       Q_i=\overline{e_i C},\qquad i\in E=\{i:e_iCe\ne0\}.
\]
所有顶点投射只要非零即保留单顶。对 $X\in\mathcal R$，有 $\operatorname{Hom}(Q_i,X)=Xe_i$。取普通 $C$ 投射盖，再把源作上划线即得满射，其核为 $\mathcal R$ 的对象。故没有其他不可分解投射。

若 $i\in w$，则
\[
                     i\in E\quad\Longleftrightarrow\quad
                       e_i\Lambda(1-w)\ne0.                         \tag{2}
\]
非平凡方向要截出顶为 $S_i$、底在 $1-w$、其余均在 $w$ 的模。令
\[
       L=e_i\Lambda/(e_i J_\Lambda(1-w)J_\Lambda).
\]
在 $L$ 中，$L(1-w)\ne0$，因为若为零则右模 $e_i\Lambda(1-w)\Lambda$ 等于它乘根基，违反 Nakayama。$L(1-w)$ 在底中。任选其中一个简单子模，将 $L$ 商去与它交零的极大子模，所得 $X$ 顶为 $S_i$、单底为某个 $S_j$、其余均支撑于 $w$。此 $j$ 不在 $u$，否则由 $\mathcal U,\mathcal W$ 正交，$0\to S_j\to X\to X/S_j\to0$ 分裂。又此短列对 $\mathcal U$ 的 Hom 自动正合，因为商在 $\mathcal W$。迹商稿 §1 使 $X$ 是 $C$ 模，从而 $e_iCe\ne0$。另一方向显然。这里构造只需从 $e_i\Lambda$ 出发。

## 2　只需有限多个正交测试

在 $\mathcal R$ 内，称普通短列 $0\to Y\to N\to X\to0$ 为相对正合，若从每个 $R\in\mathcal W$ 测试都满。普通和稳定测试等价，因过投射箭可提升。按迹商稿 (3) 和限制稿 (1)，相对扩张正是
\[
              \mathcal E(X,Y)=J(X,\Sigma Y),\qquad
              \dim\mathcal E(X,Y)=d(Y,\tau X).                     \tag{3}
\]
这是一套正合结构，普通拉回推出及满射复合可直接验证。相对短列经限制 $M$ 后成为分裂短正合列，因为正交测试对移位封闭，$M_Y$ 内射。

**有限测试引理。** 在这一整类对象上可选固定有限批 $R_1,\ldots,R_a\in\mathcal W$ 代替所有 $R$。

取一件有限和 $M_*$ 包含 §1 中出现的所有不可分解限制项。对每种项 $P$，考虑 $M_*$ 到 $P$ 的全部根基箭。它们作为右 $\operatorname{End} M_*$ 模有限生成，因为此环右 Noether，取角即可。选择有限支组成 $M_*^l\to P$，其像即所有这类根基箭的像之和。这支箭不可能逐点满，否则逐点取对偶后从内射函子 $D_kP$ 出发的单箭分裂，原箭会裂满，违反根基性。$D_kP$ 内射是因为 $P$ 平坦，点值有限维保证反取对偶还原。故有一件 $R_P$，使 $P(R_P)$ 模去所有根基箭的像仍非零。

对 $\operatorname{add}M_*$ 中任一箭，若在这些 $R_P$ 上全满，则它裂满。否则取靶上某种 $P$ 的非零半单投影消去该箭的半单像，便得到一支到 $P$ 的裂满投影，与原箭合成在根基内，这在 $R_P$ 上不可能。用在 $M_N\to M_X$ 上即得引理。

因此相对投射也只有有限种。具体是普通投射及各
\[
       \overline{R_l/(R_l(K+\Lambda u\Lambda))}
\]
的不可分解项。它们对 $\mathcal R$ 表示普通测试，用全部基箭作右逼近再添普通投射盖即可。这证明了足够多和完备清单两件事。

相对投射维数至多一。对普通满射 $N\to X$，$D(X,\tau T)\to D(N,\tau T)$ 单，因 $H(\mathcal U,N)\to H(\mathcal U,X)$ 满。由 Serre 对偶 $\mathcal E(T,N)\to\mathcal E(T,X)$ 满。故任意两段相对扩张的 Yoneda 乘积为零，具体是把第二段沿前一段的满射提升。对一段以相对投射满到对象的短列作维数移转，即知核仍相对投射。

## 3　每个额外相对投射强制出现一种独有的限制项

记 $\mathcal P_0\subseteq\mathcal P_1$ 为普通和相对不可分解投射清单。对 $P\in\mathcal P_1\setminus\mathcal P_0$ 取普通结构中的右几乎分裂满射
\[
       0\longrightarrow Y\longrightarrow N\xrightarrow v P
                       \longrightarrow0,\qquad f:\Omega P\to Y .
\]
不需最小。给出存在性的直接理由。在 $\operatorname{mod} C$ 中取到 $P$ 的右几乎分裂箭。将其中项 $V$ 以一件 $\mathcal R$ 对象作右逼近。这样的逼近可以用 $I_e=\bigoplus_{i\in e}I_i^C$ 构造。将 $V$ 嵌入普通内射 $I(V)$，取从 $I_e$ 的若干份到 $I(V)$ 的全基箭，再取 $V$ 的原像。它是 $I_e$ 的有限和的子模，故在 $\mathcal R$ 中。$\mathcal R$ 的对象可嵌入 $I_e$ 的和，向 $I(V)$ 的箭沿嵌入延拓，故原像到 $V$ 是所需逼近。复合即为右几乎分裂箭，因 $P$ 非普通投射，普通投射盖经它分解，故它满。其核在 $\mathcal R$ 中。

置 $\gamma_P=[P]+[Y]-[N]$。对每个 $Z\in\mathcal R$，有
\[
 \boxed{\quad
     \epsilon(Z,\gamma_P)
       =\dim\big(M_{\Sigma f}\operatorname{Nat}(M_Z,M_P)\big)
         \quad\text{且}\quad
     \epsilon(P',\gamma_P)=[P'=P]\quad(P'\in\mathcal P_1).
 \quad}                                                             \tag{4}
\]
第一式用连接箭稿 (1)(3)，作 $\tau$ 的反向移位，因 $\mathbb S\Omega=\tau$。消掉的项由 $\Phi(M_{\Omega P},M_{\tau Z})=0$ 保证。第二式因为相对投射行对 $\mathcal R$ 就是普通 Hom，末箭右几乎分裂。

因此 $M_P$ 有一件不可分解直和项 $T_P$，在其中恰一次，在其他所有 $M_{P'}$ 中均不出现。确实右边的秩对源直和可加，值非负，在 $M_P$ 处恰为一。$M_{\Sigma f}$ 自身必非零，取它非零的一种源项即得。进一步，对所有 $Z\in\mathcal R$，
\[
                  \epsilon(Z,\gamma_P)=m_{T_P}(M_Z).               \tag{5}
\]
因为 $M_Z$ 裂入一件相对投射和的限制，故 (4) 的取值在所有可能限制项上已算完。$T_P$ 在普通投射限制中绝不出现。

## 4　极小相对分解的核其实是普通投射

设 $0\to L\xrightarrow a Q\to X\to0$ 为右极小的相对投射逼近列。则
\[
                         L\in\operatorname{add}\mathcal P_0 .       \tag{6}
\]
已知 $L$ 相对投射。若 $P$ 如 §3 且 $P\mid L$，则 $M_P\to M_Q$ 裂单。取左逆 $\beta$，写 $a_P:P\to Q$ 为限制。由 (4)，$M_{\Sigma f}\beta$ 在 $Q$ 中所有不同于 $P$ 的项上为零，在 $P$ 的每份上是 $M_{\Sigma f}$ 的标量倍。另一方面 $a_P$ 到每份 $P$ 的分量都不可逆，否则 $Q\to X$ 不是右极小。这些分量均经 $v$ 分解，故被 $\Sigma f$ 杀掉。这样 $M_{\Sigma f}=M_{\Sigma f}\beta M_{a_P}=0$，矛盾。

## 5　精确扣掉额外行

令 $r=\operatorname{rk}\epsilon|_{\mathcal R\times\mathcal R}$。则
\[
 \boxed{\quad
 r=|\mathcal P_1|,\qquad
 |E|=r-\operatorname{rk}\langle[M_X]:X\in\mathcal R\rangle
         +\operatorname{rk}\langle[M_Q]:Q\in\mathcal P_0\rangle .
 \quad}                                                             \tag{7}
\]
两个后秩都在同一限制分裂群计算。第一式的上界由相对分解和 $\epsilon$ 对相对正合可加，后者见连接箭稿 (1)，此时 $M_f=0$。下界用 (4) 和普通投射 $Q$ 的 $[Q]-[\operatorname{rad} Q]$ 列，它在相对投射行上也只命中 $Q$。故清单的行列配对在整数上幺模。第二式因为相对分解经 $M$ 后分裂，所有限制类由相对投射生成。按 (5)，每个额外投射各添一个独立整坐标，精确得到两秩之差。当所有正交顶点可接触时，$|E|=s(\Lambda)-|\mathcal S_u|$。否则 (2) 说明少了哪些点，不能忽略它们。

最后，由 (1) 及 $\nu$ 稳定，$\epsilon(X,\Omega Y)=0$ 对 $X,Y\in\mathcal R$ 成立。确实两项为 $d(X,\Omega Y)$ 和 $d(Y,\mathbb S X)$，都由 (1) 对偶为零。$\mathcal S_u$ 到 $\mathcal R$ 的列可有非零上三角块，反向 $\epsilon(X,S_u)=0$，且 $\epsilon(\Sigma X,S_u)=\epsilon(\Sigma S_u,X)=0$，由 $\mathcal R$ 无 $u$ 支撑和选管表直接得。因此 $\mathcal R,\mathcal S_u$ 及其一次悬移在全 $K_\epsilon$ 上给出 $2(r+|\mathcal S_u|)$ 个独立整类。等式 (7) 说明其中多出的行应怎样逐一扣回。即使所有点均接触，比较两套实际系统仍须证明扣除后所得数相同。全 $K_\epsilon$ 的秩没有被这里的有限性限制。

## 6　实际端及依赖

对普通加性稳定等价，以上计算固定在每一实际端自己的三角及普通模范畴内。选管和 $\mathcal W$ 由对象及双向正交恢复，$I,J$ 在 $\mathcal V$ 内由加性复合恢复。限制函子及其可表分解理想亦按加性资料传递，自然变换的线性由与标量自箭相容得出，有限点值拓扑下的完备性、Noether 性和有限提升性质随之传递。连接箭稿在第二端所需的充分多次评价、消层和有限批逼近，可直接在第二端作。全基评价以右逼近及其锥计算，有限批逼近只用稳定 Hom、交换方块与长正合，各维数在不可分解源上由模长恢复。也可在 (4) 中把非零实际 $\Sigma f$ 的复合秩直接用当地标量计算。

根基清单有限性用 [Chen–Chen–Wen–Xia](https://arxiv.org/pdf/2611.41684#page=24)。若在另一端借用 tame，另依赖逐维齐次性推出 tame 的逆命题，见 tame [第 1 稿 §5](../../tame/01-audit.md) 及[相关原文](https://arxiv.org/abs/1407.7576)。这条依赖可在只使用已知端的有限上界时去掉。没有要求稳定等价自然交换悬移或保持指定三角。

## 7　可直接拿去计数的两层零误差族

这里有一条比 (7) 简短、依赖也少的结论。设 $Q=\bigoplus_{i\in E} Q_i$。则
\[
 \boxed{\qquad
    \Phi(M_{Q\oplus\Omega Q}, M_{Q\oplus\Omega Q})=0,\qquad
    \epsilon\big(Q_i,[Q_j]-[\operatorname{rad}Q_j]\big)=[i=j].
 \qquad}                                                            \tag{8}
\]
投射对 $\mathcal R$ 的普通 Hom 行为组成重数，第二式立即成立。第一式中同层用 (1)，$\Phi(M_{\Omega Q},M_Q)=0$ 来自
$I(\Omega Q,Q)=\operatorname{Ext}^1_C(Q,Q)=0$，因一切这类扩张的中项仍在 $\mathcal R$。反向用 $\mathbb S=\Omega\nu$ 的对偶和 $\nu$ 封闭。这里用 $\Omega$ 层而非同时保留全部移位。移位整个等式亦得 $\Phi(M_{Q\oplus\Sigma Q},M_{Q\oplus\Sigma Q})=0$。在全数值群中取行 $Q_i,\mathcal S_u$，列 $[Q_j]-[\operatorname{rad}Q_j],\mathcal S_u$，再将这整批同时追加一层悬移，按 §5 末段得到幺模表。因此在全部接触时，实际系统给出 **$2s(\Lambda)$ 个独立行，其限制合在一起的有限可表理想为零**。这个加强不依赖 §2 的有限测试、§3–4 的额外投射或根基清单有限性。

同样可从另一侧选择无 $w$ 顶的对象及相对的内射。两个方向可以分别取，尚未证明把两套零误差族放在一起仍然正交。特别不能用全 $K_\epsilon$ 的秩代替两层零误差族的秩。

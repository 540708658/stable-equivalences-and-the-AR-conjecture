# 极大选管后，每个正交直积分量至多容纳一条单模轨道

2026 年 12 月 28 日。此处改变非周期分支的选法。先取全部 (B) 管，再以移位相容为条件扩大到极大。全周期时从任何一条相容起始管作同样的事。始终在连通表示无限 tame 自入射端。极大管系 $\mathcal U$ 非空，$\mathcal W=\mathcal U^\perp$ 非零。极大性按管的包含关系，内部条件为 $b_C(V)=0$ 对所有所选管和管中对象成立。第 267 稿给补全性。允许两套系统各自的实际模范畴，稳定等价后 tame 的传递沿用第 273 稿第 2 节。

**结论。** 在 $\mathcal W$ 内按双向稳定 Hom 的无向连通性取分量。各分量均厚，且对 $\Sigma,\tau,\nu$ 稳定。对任一实际端，每个这样的分量或者没有普通单模，或者其普通单模恰为一整条 Nakayama 轨 $\mathcal O$。后一种分量恰等于 $\operatorname{thick}(\mathcal O)$。轨内一次箭构成单个有向圈，包括一顶点一环的可能。每条这样的轨与可见标号双向都有一次扩张，且不同轨间所有移位双向正交。

### 1　内部圈

$\mathcal W$ 只含周期管。若有非周期对象，用第 266 稿及全体 (B) 管已包含在内。每一管自动连通，Serre 箭给向 $\mathbb S$ 像的非零箭，所以连通分量对 $\tau,\mathbb S,\Sigma,\nu$ 稳定。它们之间全移位双向正交，分量加性闭包是厚子范畴。商去无关直积后以下均取右模。

任一 $\mathcal W$ 单模都在秩二管口。全周期情形用第 284 稿，非周期情形对原来仅取 (B) 的选法用同一稿，因扩大后留下的正交项本来已经正交。取其 $\nu$ 轨 $\mathcal O$。轨外有普通单模，因全体单模不可能都在正交部分。若轨内没有一次箭，取轨中各件所在管和全部移位。第 170 稿的 $E$ 余项在其内部全部为零。详细地，只需核对口间的 $E$。两件 $S_i,S_j\in\mathcal O$ 之间的 $H$ 及其与 $\tau S_j$ 的配对分别给单位阵和零矩阵，后者由 AR 对偶。$E$ 在这些位置均为零。同时平移不改 $E$，$\tau^2$ 固定各件，故覆盖这批管的全部口。由 $E(X,Y)=E(Y,\mathbb S X)$ 及 $\Sigma^2=\tau^{-1}\nu$ 覆盖任意相对移位。各管本在 $\mathcal W$，可添入 $\mathcal U$，矛盾。

轨内每点出度和入度相同且恒定。由 tame 分离图的一次箭矩阵算子范数至多二，而原箭图强连通，必各为一。若等于二，在只支撑该轨的全一列上内部已经取满范数，再有外来箭便会突破。轨内后继记作 $g$。只删本轨，$e$ 为其余顶点，记
\[
    D=e\Lambda e,\quad \Gamma=\Lambda/\Lambda e\Lambda,\quad
    R X=Xe,\quad F V=V\otimes_D e\Lambda,\quad
    I V=\operatorname{Hom}_D(\Lambda e,V),\quad K=\operatorname{im}(F\to I).
\]
$D$ 表示无限，因为 $\mathcal U$ 中所有对象的顶底都在 $e$，经 $K R$ 恢复，而 $\mathcal U$ 含无穷多不可分解项。$\Gamma$ 是各顶点同一投射长 $n\ge2$ 的自入射 Nakayama 代数。由第 227 稿 (1)(2) 和第 228 稿第 1 节，
\[
                  g^{n+1}=\nu^{-1}\quad\text{于 }\mathcal O .        \tag{1}
\]
回顾原因，$\Gamma$ 投射 $G_j$ 满足 $\tau^2G_j=G_j$，因为它在本轨单模上的逐次全一次扩张由 $\tau^2$ 保持。故 $\operatorname{Ext}^2_\Lambda(G_j,S_t)$ 对 $t\in\mathcal O$ 消失，由对偶后 $\Gamma$ 内射性。于是 $\operatorname{Ext}^2_\Lambda(S_j,S_t)$ 的维数同时为 $[t=g^n j]$ 和 $[j=g\nu t]$。由 $\nu$ 传递得 $g$ 为一个圈。

### 2　角内管和原选管

记 $W_j=e_j\Lambda e$，$\mathcal E$ 为角内含 $W_j$ 的稳定管及其全体移位。这里调用第 227 稿 (2)(3) 及第 164、257 稿的角输入。各 $W_j$ 非零、不可分解、两两不同，$\tau_D$ 置换这些项，$\nu_D$ 作用传递，$D$ 连通。诸 $W_j$ 在 $\Omega_D$ 下周期，所在管满足 (B)，故 $\mathcal E$ 为有限批 (B) 管。每一条管的全体口均被 $\nu_D$ 轨或其移位遍及。精确地说，先把每个 $W_j$ 换成同射线口，$\nu_D$ 仍传递且 $\tau_D$ 稳定，故所涉管上的**全部**口都出现。再对移位作同一论证。特别地，
\[
                        \mathcal E\text{ 内没有 }D\text{ 的普通单模}.    \tag{2}
\]
不然该单模的 $\nu_D$ 轨会占据同管某一准长的全部位置，与第 170 稿 (4) 的空口矛盾。

$\mathcal U$ 中全部对象及移位的顶底皆在 $e$ 上。其极小投射分解和内射分解只用角内顶点。限制给 $R\mathcal U$ 的对象与全部移位，且 $F=I=K$ 在这些对象上逐件还原。对投射盖和下一步投射表示作限制即可核对 $F$，内射表示给 $I$。伴随的稳定版本还给出与各 $W_j$ 及移位双向正交，可由第 84 稿 (3) 的 $F\to I$ 核余核直接读出。于是与整个 $\mathcal E$ 正交。$R\mathcal U$ 是 $D$ 内的一批完整稳定管。可用第 219 稿的几乎分裂逼近论证，或用下述双向检验。

对任一条 $D$ 内周期管 $C$ 不在 $\mathcal E$ 中，$C$ 的全部移位与 $\mathcal E$ 正交，因为后者满足 (B)。第 257 稿第 2 节给 $F=I=K$，且 $F$ 保持各次移位、平移及整管的几乎分裂列。普通正合性由 $D_k(e\Lambda)$ 只含角内投射与 $W_j$ 的置换和，故该处 $\operatorname{Tor}_1=0$。非分裂及两端根基杀扩张沿全忠实的 $F$ 保持，故确是几乎分裂列。于是该管给原端整管。反过来 $R\mathcal U$ 逐件周期，与 $\mathcal E$ 正交，故按此检验必为整管的并。记该并为 $\mathcal U_0$。

于是
\[
                  \mathcal U_D=\mathcal U_0\sqcup\mathcal E           \tag{3}
\]
是角内的极大相容管系。内部相容由旧管的移位与两向 Hom 恢复以及 (B) 得到。若可扩大，额外各管的全部移位与两批均正交，故可按上述检验回原端添入，矛盾。因而 $\mathcal U_D$ 包括角内全部 (B) 管。确实 (B) 管与任何周期管的 $E$ 余项为零，可连同移位同时添入。记 $\mathcal W_D=\mathcal U_D^\perp$，则其中只含角内周期对象。

### 3　整个正交部分的直积分解

有分解
\[
     \boxed{\quad
       \mathcal W=\operatorname{thick}_\Lambda(\mathcal O)
                         \ \oplus\ F\mathcal W_D .\quad}              \tag{4}
\]
在右侧第二部分 $F$ 给出稳定加性全忠实且与移位相容的嵌入。并且对 $\mathcal W$ 内的约化对象有
\[
           X\in\operatorname{thick}_\Lambda(\mathcal O)
                         \ \Longleftrightarrow\ RX\in\mathcal E.     \tag{5}
\]
右侧均在稳定意义理解。

事实上，$\mathcal E=\operatorname{thick}_D(\bigoplus W_j)$。一向由 $\tau_D$、移位和 AR 三角逐层生成，另一向由 (B) 管的正交性及封闭性。这里后一封闭性也可按第 170 稿的余项公式核查。若所有方向的 $b$ 为零则对象周期，且与其余各周期管的全移位正交时不能有那些管的项。这两项条件都对三角封闭。于是 $RX\in\mathcal E$ 给出原稳定范畴的厚条件，因投射限制只添 $W_j$，普通限制正合。它含 $\mathcal O$。反向，$F W_j$ 在 $\operatorname{thick}(\mathcal O)$，因 $F W_j\to e_j\Lambda$ 的核余核全由 $\mathcal O$ 滤过。$F$ 送任一普通短列后的不正合部也在外点，故送 $\mathcal E$ 进该厚部分。最后用 $F R X\to X$ 的核余核再得反向，证 (5)。

若 $X\in\mathcal W$，则 $RX$ 与 $\mathcal U_0$ 双向正交。比如对 $V\in\mathcal U_0$ 有
\[
              H_D(V,RX)=H_\Lambda(FV,X)
\]
由伴随，过外点投射分解的额外损失为零，因 $H_D(V,W_j)=0$。另一向用 $I$。$\mathcal U_D$ 中的全部 (B) 管或在 $\mathcal U_0$ 或在 $\mathcal E$。只由和 $\mathcal U_0$ 正交还需排除 $RX$ 在仅被 $\mathcal E$ 方向检出的非周期项。为此对每条 $\mathcal E$ 管的每个方向，在角内取与它同方向而不在 $\mathcal E$ 的一条齐次管，第 267 稿给无穷条可选。由极大性和补全性，这些齐次管全在 $\mathcal U_0$。故 $RX$ 在角内全部 (B) 方向取值零，只能周期。遂 $RX\in\mathcal E\oplus\mathcal W_D$。

若 $X$ 不可分解，且 $RX$ 中有 $\mathcal W_D$ 的非零项 $V$，则 $\eta_V:FV\to IV$ 同构。由 $V\to RX\to V$ 的两支伴随，$FV$ 裂入 $X$，必有 $X=FV$。反过来 $F\mathcal W_D$ 与 $\mathcal U$ 及 $\mathcal O$ 全移位双向正交，由稳定全忠实及其各移位的顶底可知。这证明 (4)。

### 4　单模总数上的排重

$\operatorname{thick}(\mathcal O)$ 连通，因为 $\nu$ 轨全在同一个分量，且该分量厚。任一其他 $\mathcal W$ 单模是角内单模的 $K$ 像，若在此分量中，(5) 会使角内单模落在 $\mathcal E$，与 (2) 矛盾。于是每个分量至多一轨，且同一分量无其他正交单模。不同分量的箭及移位箭均为零，选管与正交项亦然。普通箭图强连通，故每个这样的轨都与可见标号双向有箭。

在此还有内在判据。分量内再取与 $\mathcal O$ 零次双向正交的满子范畴，恰为 $K(\mathcal E)$，作为加性范畴与角内那批有限条管的整个稳定 Hom 表相同。这由 (5)、顶底都在 $e$ 上的判据及 $K$ 稳定全忠实得到。此处不宣称两端的角相同。另一个系统可能在本分量中不放标号，或先验上选取另一条轨。本稿给出的是每个系统各自的单轨上限与厚分量判据。


# 两个相邻次数的有限可表消失能把秩一项定位到普通单模

项目 2，2026 年 12 月 28 日。研究证明，待复核。沿用[标号稿](StAR-tame-W-labels-2026-12-28.md)与[短角稿](StAR-tame-W-short-2026-12-28.md)的假设。全取 (B) 管，有非周期对象且 $\mathcal W\ne0$。先在某个实际模范畴证明，设没有普通单模落在 $\mathcal U$ 内。$S_*$ 为全体普通单模之和，$D$ 是一般像，$\mathbb S=\Sigma\tau$。写
\[
    \mathcal N=\{M_S:S\text{ 是单位置混合单模}\}.
\]
按有向限制项计，每件只用一次。$\mathcal D$ 为其中两件取相反号而共用一个位置的那些项，$\mathcal E$ 为两件取相反号且位置不同时其中在迹商 $C$ 有出箭的一件。按短角稿 §3，后一情形是一个定向 $A_2$ 直因子。令 $d_0=|\mathcal D|/2$，$c_0=|\mathcal E|$。令 $\mathcal T_1$ 为具有实际混合代表 $P=M_X$ 的秩一限制项，且
\[
             \Phi(P,M_{S_*})=\Phi(\Omega P,M_{S_*})=0 .             \tag{1}
\]
可表的单模分量也在测试里。总秩一意味着正规化只在一点取一，即 $\sum b_i(X)=1$。

**结论。**
\[
           \boxed{\qquad
             \mathcal T_1=(\Sigma\mathcal N)\ \sqcup\
                            \mathcal D\ \sqcup\ \mathcal E,
             \qquad |\mathcal T_1|=a+2d_0+c_0 .\qquad}              \tag{2}
\]
尤其若单位置混合单模 $S$ 在 $C$ 没有出箭且不与另一标号共用管口，则有单位置混合单模 $T$ 和一件主管口 $U$，给出普通短列
\[
                        0\to T\to U\to S\to0 .                      \tag{3}
\]
这里的 (3) 同时识别底与顶，绝非仅说两种限制相同。仍未把 $\mathcal T_1$ 当成与系统无关的集合。

## 1　截到普通顶刚要更换的那一步

取 $P=M_X$ 满足 (1)，方向为 $i$。选该方向的主管 $C_i$，若全为齐次管，就任选一条，取 $X_t=T_{C_i}^t X$。按 tame [第 180 稿](../../tame/180-mouth-rotations.md)和[第 181 稿](../../tame/181-unit-rank-distance.md)，这些对象不可分解，且
\[
           U_t\xrightarrow{\alpha_t} X_t\to X_{t+1}\to\Sigma U_t
\]
为口评价三角，$U_t$ 是本步唯一取值一的口。$M_{X_t}=P$ 到同构，因为选管与 $\mathcal W$ 双向正交。$\Omega$ 后同理。由于 (1)，对 $L=X_t,\Omega X_t$，
\[
                      h(L,S)=d(L,S)+d(S,\mathbb S L)                \tag{4}
\]
对所有单模 $S$ 成立。对 $w$ 单模两项都零。

同一个 $L$ 中这两类贡献不可能同时出现，即便允许两件不同单模。若一般非零的 $L\to S$ 和 $S'\to\mathbb S L$ 都存在，将前者施 $\mathbb S$ 后复合。经过的中项在一般方向只有一维，复合仍一般非零，违反 $d(S',\mathbb S S)=0$。最后这一消失因两单模间仅有标量或零，Serre 对偶箭若存在是几乎消失箭。$L$ 的普通顶总非零，所以每步恰有一类出现，且 $h(L,S)$ 就是顶重数。

$d(X_t,S_*)$ 随 $t$ 不增，充分正时为零，充分负时严格正。前者由评价公式，后两者由整圈是一次一般变换及充分多次一般评价的消失和增长，见 tame 第 180–182 稿。取最后一个正值下标 $n$，记
\[
                    Y=X_n,\quad Y^+=X_{n+1},\quad U=U_n .
\]
普通 $\alpha:U\to Y$ 满。确实 $H(Y,S)=D(Y,S)$，任何经 $\alpha$ 后为零的箭都经 $Y^+$ 分解，而 $D(Y^+,S)=0$，因此到单模的普通箭在前接 $\alpha$ 时单。任意约化源到单模都没有非零过投射箭，所以普通顶满。于是
\[
                         \ker\alpha=\Omega Y^+                     \tag{5}
\]
到同构，因不可分解非投射的 $U$ 不含可分出的投射内射项。$U$ 的普通顶按标号稿只有一件混合单模或同口相反号两件，也包括单独一件双位置混合单模的可能。

## 2　$\Omega Y$ 的顶来自第二项时

设有 $d(S',\tau Y)>0$。取顶箭 $Y\to S$，与 $S'\to\tau Y$ 一般非零复合到 $\tau S$。故 $d(S',\tau S)>0$，按标号稿这要求 $S,S'$ 为不同位置的相反号，且 $d(S',\tau S)=1$。$S$ 属 $\mathcal E$。

说明 $S'\to\tau S$ 的限制可逆。两端限制相同。在主管上从 $S'$ 沿正评价移动最少 $b$ 步到 $\tau S$ 的位置，$0\le b<r_i$，得 $Z$。由于移动前没有经过目标位置，
\[
                    \epsilon(Z,\tau S)=\epsilon(S',\tau S)=1 .
\]
这里第二项 $d(\tau S,\tau S')=0$。两者位置及有向项一致，故 $Q(Z,\tau S)=2$，反向 $\epsilon$ 也为一。两向一般非零箭合成在唯一的一维一般像上非零，故非幂零，得到同构。于是取 $b$ 步的评价复合再接此同构，就有一支限制可逆的一般非零箭。任意另一支因 $d=1$ 与它相差非零倍和 $I$ 箭，后者限制在 $\Phi$ 内，故仍可逆。上述两箭的复合正是这样的一支箭。因中间限制秩一，已得 $M_Y=M_S$。又因 $U\to Y\to S$ 在普通顶非零，$v(Y)=v(S)$，所以 $Q(Y,S)=2$。$d(Y,S)=1$，由两向一般非零再得 $Y=S$。以上同构均指同构类。

## 3　$\Omega Y$ 的顶来自第一项时

若 $d(\Omega Y^+,T)>0$ 对某件单模成立，同时 $d(S',\mathbb S Y^+)>0$ 对某 $S'$ 成立。因 $\mathbb S Y^+=\nu\Omega Y^+$，两支箭经同一个秩一中项复合到 $\nu T$ 非零，故 $\Omega Y^+=T$。于是 $P=\Sigma M_T$。

若 $d(\Omega Y^+,S_*)=0$，将 §1 的顶满论证用于 $\Omega\alpha$，得 $\Omega\alpha:\Omega U\to\Omega Y$ 也普通满。这里可任取由投射盖比较得到的代表，因顶映射不受经投射箭影响。若 $U$ 与 $Y$ 顶相同，比较投射盖时提升为同构，核间的满射也为单射，必使 $\alpha$ 同构，矛盾。所以 $U$ 顶是两件，而 $Y$ 顶只含一件，记为 $S$，属于 $\mathcal D$。

验证这就给 $Y=S$。因相反号也用于普通单模，$S$ 本身满足 (1)。$d(S',\tau S)=0$ 对所有单模成立，见短角稿 §3。对 $S$ 取同一口的评价 $U\to S$，可直接取 $\alpha$ 后接顶投影。这一步后全部 $d(-,S_*)$ 都为零，因唯一初值是恒等，已被口检出。若 $\Omega T_{C_i} S$ 是普通单模，则 $U\to S$ 的普通核是单模。$U$ 长二、顶有两件，违反不可分解性。因此前段论证迫使 $\Omega U\to\Omega S$ 普通满。经 $\Omega Y$ 分解的稳定箭在普通顶上也满，于是 $\Omega Y\to\Omega S$ 普通满。$Y\to S$ 在顶上同构，故 $Y=S$。

## 4　反向及不重叠

任一 $T$ 属于单位置混合单模时，$\Sigma M_T$ 满足 (1)，由 $\mathbb S\Sigma=\nu$ 和双向正交。$\mathcal D,\mathcal E$ 中每件本身也满足 (1)，因为相反项已在同一系统中，$\Phi(\Omega P,M_{S_*})$ 对偶为 $\Phi(M_{S_*},\tau P)$。由前三节已得并集等式。

对给定 $P$，所有表示它的混合秩一对象仅相差管口移动。确实先对齐管口位置，再作整数次整圈，使 $\epsilon$ 的值恰为一，这是因为每一整圈改变一。反向值也为一，由 $Q=2$ 得两者同构。所以 $Y$ 由 $P$ 唯一决定。若 $P=M_S$ 来自实际单位置混合单模，取 $X=S$，其下一步 $d(-,S_*)$ 已零，故 $Y=S$。

若 $P=\Sigma M_T$，可取 $X=\Sigma T$。此时 $d(X,S_*)=0$，因为 $H(T,\Omega S)$ 仅含几乎消失箭。在前一步 $\Omega X_{-1}$ 到 $T$ 有一般非零箭，由 $X_{-1}\to X$ 施 $\Omega$ 得到。若 $d(X_{-1},S_*)=0$，用 §3 第一段同型的复合得 $\Omega X_{-1}$ 也是普通单模，且与 $T$ 有同一限制项，故等于 $T$。这违反一步移动必改变对象，因整圈改变 $\epsilon$。所以此时 $Y=X_{-1}$，且 $\Omega Y^+=T$。

若 $P$ 同时来自 $\mathcal D$，(5) 使 $U$ 长二，与双顶矛盾。若同时来自 $\mathcal E$，记另一项为 $S'$。此时 $Y=S$，$U\to S$ 顶同构，合痕比较给 $\Omega S\twoheadrightarrow T$。§2 的 $d(S',\tau S)=1$ 及 (4) 的两类互斥性使 $\Omega S$ 只能以 $S'$ 为顶，故 $T=S'$。于是 $\Omega M_S=\tau M_S$，再施 $\Omega$ 得 $\Omega^2 M_S=M_S$，故 $\nu M_S=\tau M_S=M_{S'}$。$\nu$ 置换普通单模及这些限制项，因有向项不重，必交换 $S,S'$。这将倒转唯一的定向箭，矛盾。于是 (2) 是不交并。

最后，若 $S$ 在 $C$ 中无出箭，迹商稿 (3) 给 $\Phi(\Omega M_S,M_{S_*})=0$，故 $M_S\in\mathcal T_1$。若再排除共口，(2) 使它来自 $\Sigma\mathcal N$，由 (5) 给出 (3)。共口时沿 §3 的另一个分支，不能断言口长二。

## 5　允许选管单模时的集合公式

(2) 也适用于普通单模中有 $u$ 项的情形。此时 (3) 只在先删 $u$ 的角中使用。为避免把给定的加性稳定等价当成保三角，逐边在各自实际端做以下操作。若需要在另一端调用 tame，依赖逐维齐次性的逆命题和 tame [第 1 稿 §5](../../tame/01-audit.md)。

记 $\theta=1-u,\ D'=\theta\Lambda\theta$，$R$ 为限制，$F,I'$ 为左、右伴随，$K$ 表示中间延拓。依赖 tame [第 165 稿 (5)](../../tame/165-tube-ranks.md)、[第 166 稿 §1](../../tame/166-periodic-audit.md) 和[第 169 稿 §§6–7](../../tame/169-compress-tubes.md)。仅删选管的全部单模时，选管一一对应，角中无选管单模，方向不合并，$K$ 保持方向秩。角的普通单模对应剩余原单模。角没有表示有限块，因这类块的全部项经 $K$ 周期，不能含混合点，也不能只含 $w$ 点，原端 $u,w$ 间没有一次扩张，每个 $w$ 连通分支均接触未删的混合点。记角的两类管为 $\mathcal U',\mathcal W'$。

**限制项保持。** 角外投射限制在 $\mathcal U'$ 内，由 tame [第 164 稿 §5](../../tame/164-restrict-directions.md)。任意 $V\in\mathcal W'$ 及其各移位对它们双向正交，故 $FV=KV=I'V$，并有普通箭上的自然同构
\[
                         H_\Lambda(FV,X)=H_{D'}(V,RX).
\]
经原端投射的箭限制后只多出经角外投射限制的项，均为零，反向用 $F$ 保投射。因 $R\mathcal U\subset\mathcal U'$，所以 $FV\in\mathcal W$。反向任意 $W\in\mathcal W$ 的所有移位均与所删单模双向正交，$W=KRW$，由 $K\mathcal U'\subset\mathcal U$ 及稳定全忠实知 $RW\in\mathcal W'$。这里无投射项的模限制后仍无投射项，因其被底消去，且 $\operatorname{soc}D'=\theta(\operatorname{soc}\Lambda)\theta$，后式也可由各个保留投射的单底及 Nakayama 稳定性直接看出。上述对应在两套正交部分上与合痕相容，因 $W$ 的完整极小投射分解只用保留的顶点，限制后仍为角上极小分解，比较映射也随之限制。

从而 $M_X$ 与 $M_{RX}$ 对应，限制项上的移位用移动测试源传递。若 $X$ 为混合秩一，$RX$ 中去掉选管部分后仍恰有一件混合项，因方向秩由第 166 稿 (1) 保持，且 $M_X$ 不能有可表直和项。反向用 $K$。于是两边实际秩一限制项、$\mathcal T_1$ 及 $\mathcal N$ 均一一对应，删去的普通单模在限制上全为零。

**迹商保持。** 可直接判断相反号两件的共口关系及异口定向。事实上
\[
 \operatorname{tr}_{\mathcal U'}D'
    =\theta(\operatorname{tr}_{\mathcal U}\Lambda)\theta
      \ \supseteq\ \theta\Lambda u\Lambda\theta,\qquad
 D'/\operatorname{tr}_{\mathcal U'}D'\ \simeq\ C .                  \tag{6}
\]
前一等式用 $R\mathcal U\subset\mathcal U'$、$K\mathcal U'\subset\mathcal U$ 及 $RK=1$。任意 $RU\to D'$ 按伴随正是 $U\to I'D'=\theta\Lambda$ 的限制，因 $\theta\Lambda$ 是保留的投射内射模之和。包含关系由 $u\Lambda\theta\in\mathcal U'$ 及左乘 $\theta\Lambda u$ 得到。最后从 $\Lambda$ 取商即可。依短角稿 §3，相反号两件在 $C$ 为两个孤点或一个定向 $A_2$，恰好区分共口和异口并读出定向。故两套定义的 $\mathcal D,\mathcal E$ 也逐项对应，(2) 成立。(6) 在同一个实际端证明，不需要两个不同系统删点后的角稳定等价。

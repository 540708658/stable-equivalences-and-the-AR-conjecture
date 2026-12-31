# 混合顶和混合底之间的置换及中间单模的两次上界

项目 2，2026 年 12 月 28 日。研究稿，待独立核对。使用[两次消失稿](StAR-tame-W-threshold-2026-12-28.md)、[短角稿](StAR-tame-W-short-2026-12-28.md)及[单底稿](StAR-tame-W-semichain-2026-12-28.md)的输入。取全部 (B) 管，有非周期对象且 $\mathcal W\ne0$，在一个实际端用右模。先假设没有普通单模属于选管。写 $\Lambda$ 为本端代数，$C=\Lambda/\operatorname{tr}_{\mathcal U}\Lambda$，$e,w$ 分别为混合单模和正交单模的顶点和。$S_*$ 为全部普通单模之和。

对混合单模 $S$ 定义 $L_S$ 为最大单顶 $S$ 且其余字母均在 $w$ 的模，$R_S$ 对偶为最大单底 $S$ 且其余字母均在 $w$ 的模。二者均为 $C$ 模。令 $N^\circ$ 为单位置混合单模中**不与另一件共用管口**的那些，故 $|N^\circ|=a-2d_0$。相反项占不同口的两件仍在其中。

## 1　逐顶给出单底

有一个与 $\nu$ 交换的置换 $\pi$ 作用于 $N^\circ$。每个 $S\in N^\circ$ 对应一件实际模 $E_S$，满足
\[
 \begin{gathered}
   \operatorname{top}E_S=S,\qquad\operatorname{soc}E_S=T=\pi S,\\
   E_S/T=L_S,\qquad\operatorname{rad}E_S=R_T,\qquad
   B_S:=\operatorname{rad}L_S= R_T/T .                               \tag{1}
 \end{gathered}
\]
$B_S$ 只含 $w$ 字母，可以为零。分两种来源。

* 在 $eCe$ 内 $S$ 有出箭时，$T$ 是该箭所到之点，$E_S=e_SC=D_k(Ce_T)$。
* 在 $eCe$ 内 $S$ 没有出箭时，$E_S$ 是一个主管口，$M_{L_S}\simeq\Sigma M_T$，$M_{R_T}\simeq\Omega M_S$。此时 $T$ 在 $eCe$ 没有入箭，且 $L_S=e_SC,\ R_T=D_k(Ce_T)$。

第一种由短角稿 (3)(4) 即得。确实其根基仅含一个混合字母 $T$，且 $D_k(Ce_T)$ 中能有其他混合字母的部分正是去掉根基时丢掉的顶 $S$。也可将 $R_T$ 嵌入该内射，若像不含在根基内，就因单顶而满，违反混合字母总数。

## 2　没有出箭时为什么由一个管口补上

置 $Y=L_S=e_SC$。它是单位置的混合砖，$v(Y)=v(S)$。所有到普通单模的稳定箭仅有一维顶投影，且能被所用管口检出，由[迹商稿 (2)(3)](StAR-tame-W-traceheart-2026-12-28.md) 即得。又因 $Y$ 为 $C$ 投射，
\[
            \Phi(M_Y,M_{S_*})=\Phi(\Omega M_Y,M_{S_*})=0 .
\]
第二式对 $\Omega Y$ 使用 $I(\Omega Y,Z)=I(Y,\Sigma Z)$ 和迹商稿 (3)。若 $Y\ne S$，其普通底有 $w$ 单模，故 $M_Y$ 不可能是一件混合单模的限制。若 $Y=S$，因排除了共口以及 $eCe$ 出箭，亦不在两次消失稿的 $\mathcal D,\mathcal E$ 中。故 $M_Y=\Sigma M_T$，其中 $T$ 是单位置混合单模。

这里 $Y$ 正是两次消失稿 §1 的最后正值处，因为所用口 $U$ 到 $Y$ 的评价已杀掉唯一的 $d(Y,S_*)$。该稿 §4 给普通短列
\[
                             0\to T\to U\to L_S\to0 .               \tag{2}
\]
$U$ 的顶只有 $S$ 一份，由不共口及管口值表。底只有 $T$ 一份。事实上普通底不含 $w$ 字母，因正交，若 $L_S\ne S$ 则它的底只有 $w$ 字母。若 $L_S=S$ 则 (2) 为不可分解的长二模。于是 $T$ 也不共口，因其在 $\mathbb S^{-1}U$ 处的口值就是在 $U$ 上的普通底重数，分别对整套单模使用 Serre 对偶。

令 $R=\operatorname{rad}U$。由 $0\to T\to R\to B_S\to0$ 知 $R$ 在 $C$ 内，因为 $B_S\in\mathcal W$，从选管测试此短列自动正合。以下验证 $R$ 是 $C$ 内射。对任一单模 $V$，取
\[
                   f\in\operatorname{Ext}^1_C(V,R)=I(V,\Sigma R).
\]
将其后接到 $\Sigma U$ 后为零。理由是该复合消去从所有选管对象来的箭，特别是从 $\mathbb S^{-1}\Sigma U$ 来的箭，Serre 配对完美。故 $f$ 经 $S\to\Sigma R$ 分解。若 $V\ne S$ 立即为零，若 $V=S$ 也只能为零，因连接箭 $S\to\Sigma R$ 在一般方向上为同构，由 $U$ 及全部移位周期可知。这证明 $R=D_k(Ce_T)$。它只有一个混合字母，故 $R=R_T$ 且 $T$ 无角内入箭。限制 (2) 及 $0\to R\to U\to S\to0$ 即得两次移位公式。

第一类箭已是部分单射。第二类的靶没有第一类入箭，且 $M_{R_T}\simeq\Omega M_S$ 及有向限制项不重复，使第二类自身单射。有限集合上的单射即置换。第二类的靶由 $M_{L_S}=\Sigma M_T$ 唯一确定，第一类由角内箭确定，两者都和 $\nu$ 交换。秩一管若有不同选择，只需要靶的唯一性。

## 3　一次和两次出现的数目

对 $j\in w$，有
\[
 \boxed{\qquad
    c_j:=\sum_{S\in N^\circ}[B_S:S_j]
        =\dim eC e_j=\dim e_j C e\ \le2 .\qquad}                   \tag{3}
\]
第一等式因为每件 $e_SC$ 中所有 $w$ 字母都在 $B_S$，双位置与共口的孤点没有这些字母。第二等式由对应的 $D_k(Ce_T)$ 和 (1) 对 $T$ 求和。最后 $e_j C e=Q_j e$，$Q_j$ 为[相对秩稿 §1](StAR-tame-W-relative-rank-2026-12-28.md)中的投射。非零时单底稿 (2) 给界。甚至有
\[
     \sum_{S}[B_S:S_j]=2\quad\Longrightarrow\quad
          l(Q_j)=0 .
\]
这允许同一中间标号在一个 $B_S$ 内重复，也允许它在两条不同的连接中各出现一次。若有不可接触的点，它的 $c_j$ 为零，不能将出现总数直接当成 $z_w$。按相对秩稿 (2)，零值恰为 $e_j\Lambda e=0$。

## 4　带选管单模

有选管普通单模时，(1) 的管口短列只对删掉这些单模的实际角作断言。两次消失稿 (6) 给相同的迹商及相反号分类，$L_S,R_T,B_S$ 都可直接在这个商中定义，故 (3) 的等式和上界仍在原商成立。这里 $c_j=0$ 的判据改按相对秩稿 (2) 用 $e_j\Lambda(1-w)=0$。尚未从 (3) 得到两套系统的同步总数。

# 齐次测试给出的四倍 Cartan 不等式

2026 年 12 月 28 日。继续[第 151 稿](151-positive-corner.md)的 $\mathcal U,\mathcal B,\widehat P_i,\widehat I_i$ 及角的投射组成列矩阵 $K$。以下一律不要求实际对端。先在正权的全部单方向上同时计算，再作合痕轨道和。

## 1　每个方向的顶、底和组成

在正权方向集 $D$ 上写 $\sigma$ 为合痕置换，$P$ 为其置换矩阵。正标号集为 $E$，相对 Cartan 阵为 $C$。设
\[
    B=(b_y(Z_i))_{y\in D,i\in E},\quad
    T_y=\operatorname{top}(G_y),\quad S_y=\operatorname{soc}(G_y),
                     \quad N_y=d(G_y).
\]
$G_y$ 表示第 142 稿的一般对象，取上式的一般值。顶、底的支撑都在 $E$，写成 $E$ 上的列。$T_y=B^t e_y$。相对组成的一般值也存在，由第 24 稿的有限矩阵和过投射秩公式，普通秩及普通组成列按有限分层给出。对偶与合痕传递给
\[
        S_y=T_{\sigma y},\qquad
         N_y+N_{\sigma y}=C_{*,E}T_y .                              \tag{1}
\]
第一式用 $h(Z_i,G_y)=h(G_y,\mathbb S Z_i)=h(\mathbb S^{-1}G_y,Z_i)$，在 $\tau G_y=G_y$ 时 $\mathbb S^{-1}G_y=\Omega G_y$。各 $G_y$ 自身是平移周期，所以 $b_D(G_y)=0$。

对一个 $\sigma$ 轨道 $o$ 置
\[
            v_o=\sum_{y\in o}T_y=\sum_{y\in o}S_y,\qquad
              \sum_{y\in o}N_y=\tfrac12 C_{*,E}v_o .               \tag{2}
\]
非负权 $\theta$ 在每轨常数且在 $D$ 上为正，故第 152 稿的 $v$ 是 $v_o$ 的严格正线性组合。

## 2　先满到最大投射，再读核

记 $\widehat P(t)=\bigoplus\widehat P_i^{t_i}$，$\widehat I(t)$ 同理。有
\[
   G_y\twoheadrightarrow\widehat P(T_y),\qquad
            \widehat I(S_y)\lhook\joinrel\longrightarrow G_y         \tag{3}
\]
两支相对满、单射。这是各自的存在性，没有规定它们之间的复合。

事实上 $\widehat P_i$ 到顶的相对满射在 (1) 型取等三角上使各选定方向的测试满到顶，即第 151 稿 (1)。对一般 $G_y$，本次有限多个所需秩同时达到一般值，故 $H(G_y,\widehat P_i)\to H(G_y,Z_i)$ 满。提升各基箭即得第一支。第二支用相对单底和 Serre 对偶，因为方向集也在 $\mathbb S^{\pm1}$ 下封闭。对 $G_y$ 本身没有使用取等假设。

取第一支的相对核 $L_y$。第 151 稿的上同调函子 $R$ 在 $G_y$ 及其移位上为零，故
\[
           b_D(L_y)=P B K T_y,\qquad
                  d_E(L_y)=(N_y)_E-KT_y .
\]
用逐行上界 $b_D(L_y)\le B d_E(L_y)$。对第二支取相对余核作对偶计算，得逐项不等式
\[
 \boxed{\quad B(N_y)_E\ge(I+P)BK T_y,\qquad
                 B(N_y)_E\ge(I+P^{-1}) B K^t S_y .\quad}           \tag{4}
\]
这里 $P$ 作用于方向行，不能改成标号上的 $\nu$。

## 3　四倍界与同时计数

在 (4) 的方向行上按轨道 $u$ 求和，再在 $y$ 上按 $o$ 求和，用 (2) 消去组成列，得到
\[
 \boxed{\qquad v_u^t C_{E,E} v_o
           \ \ge\ 4\max\{v_u^t K v_o,\ v_u^t K^t v_o\} .
                 \qquad}                                          \tag{5}
\]
所以对任意两个非负轨道组合都有同一不等式。特别
\[
              v^t K v\le
                    \min\{c,\tfrac14 v^t C_{E,E}v\}.               \tag{6}
\]
第一项由第 152 稿，需要 $a^2\le c e$ 的端环界。第二项完全不需要这样的上界。相比只用第 151 稿 (4) 对 $v,v$ 得到的二倍界，这里系数提高到四。没有把 (5) 说成 $C_{E,E}\ge 4K$ 的逐项不等式。

若 $D$ 取单一轨道，$v=v_o$，全列是整数，令 $p$ 为它命中的点数，$N$ 为有限角一次箭总数，则
\[
             4(p+N)\le4v^t K v\le v^t C_{E,E} v .
\]
因为 $K$ 包含每个投射的顶和第一层根基。可用第 152 稿 (3) 给出的跨组代价替换 $N$ 的粗下界。这里右侧用的是同一候选系统的相对 Cartan 阵与同一方向集，不能当成不依赖系统的常数。

## 4　极值时恢复两层完整的正组成列

若 $v^t C_{E,E}v=4v^t K v$，则
\[
            (N_y)_E=KT_y+K^tS_y\quad(y\in D),\qquad
           C_{E,E}v_o=2(K+K^t)v_o\quad(\text{所有 }o).             \tag{7}
\]
证明。因权在 $D$ 上全正，(4) 第一式中各项差值均为零。故 $L_y$ 取等，且其底为 $S_y$ 的子列。任一取等对象 $L$ 有支撑在 $E$ 的底 $s$ 时，都相对单入 $\widehat I(s)$。确实从全底到各份 $\widehat I_i$ 的底箭由第 151 稿 §4 的对偶延拓性提升，所得箭在全底上单。因此
\[
                   d_E(L_y)\le K^t S_y .
\]
按 $\theta_y$ 加权，再左乘 $v^t$，两侧都等于 $v^tKv$，所有正行权也严格正，故每列相等。由于 $K^t\ge I$，底不能少任何一项。对偶计算同样适用。由 (2) 即得 (7)。

还有一个范畴结论。$L_y$ 去掉所有零值顶后，在 $\mathcal B$ 中同构于相应内射和 $I^\mathcal B(S_y)$。由上段的单射与正组成列相等，先对两边去掉零值顶，映入目标的箭由第 151 稿 §2 提升，仍是相对单射，等长故同构。没有断言原来的零点坐标必须相等。


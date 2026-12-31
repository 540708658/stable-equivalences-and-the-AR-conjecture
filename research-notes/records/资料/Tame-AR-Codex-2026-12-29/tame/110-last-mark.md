# 末端只有两处的标记连接

2026 年 12 月 28 日。继续[第 109 稿](109-rank-four.md)的同轨长实际端。这里只假定 $m\ge3$，用 $Q$ 记折叠图。设出现一条特殊连接
\[
            a\xrightarrow{\beta}i\xrightarrow{\gamma}j
                      \xrightarrow{\epsilon}a
\]
及另一支 $\delta:i\to j$，或经中点的 $\eta:i\to t,\theta:t\to j$。第一张三角形活跃，选中连接不参与二次乘积。双箭的方向按[第 49 稿 §2](49-orthogonal-contraction.md)选普通基。考虑外点 $a$ 的另一对位置仅有一环，或只接折返 $a\to v\to a$ 的情况。证明两种均不可能。

## 1. 外点只有环

设环为 $\alpha$。若其平方给非零二次首项，则四个被禁止的相邻对为
\[
                   \beta\gamma,\quad\gamma\epsilon,\quad
                         \epsilon\beta,\quad \alpha^2 .
\]
没有其他同长替代。按长度再按字典序取对子路径封闭的普通基。从 $j$ 出发，非空基路径都沿
\[
           j\to a\xrightarrow{\alpha}a\to i
                  \xrightarrow{\delta\text{ 或 }\eta\theta} j
\]
的前缀行进，允许重复，最长字必止于折叠标号 $j$。所以该投射中 $j$ 比 $i$ 多出现一次。但 $(Q-Q^t)C=0$ 的 $a$ 行给两者相等。矛盾。

若环平方不给首项，改用[第 45 稿 (5)](45-all-layers.md)。$R_l$ 计折叠普通第 $l$ 根基层。有
\[
        R_2^t x=2y,\quad x,y\ge0,\quad \|x\|=\|y\|
                       \quad\Longrightarrow\quad R_3^t x\le Q^t y .
\]
计算 $R_3$ 下界时，先禁三种有首项的二段，剩余三步路径仅需扣掉无二次首项的极小关系数。理由是按普通端点取二次投影的独立系数及其核。若组合落在三次幂，二次部分独立的关系的常数系数全零。其前后接箭的三次项已在所禁二段中。这同时避免把两个二次首项的重叠重复扣除。

**直接双箭。** 排序 $a,i,j$。有
\[
            R_2=\begin{pmatrix}1&1&1\\1&0&0\\1&0&0\end{pmatrix},
                      \qquad x=y=(2,1,1)^t .
\]
止于 $a$ 的三步路至少保留各一个从 $a,i,j$ 出发的方向。具体地 $\alpha^3,\beta\delta\epsilon$ 至多被一个剩余 $a\to a$ 关系扣去一个，$\delta\epsilon\alpha,\epsilon\alpha^2$ 各无剩余关系可扣。于是 $(R_3^t x)_a\ge4>3=(Q^t y)_a$。

**菱形。** 排序 $a,i,j,t$。有
\[
 R_2=\begin{pmatrix}1&1&0&1\\0&0&1&0\\1&0&0&0\\1&0&0&0\end{pmatrix},
           \qquad x=(2,0,1,1)^t,\quad y=(2,1,0,1)^t .
\]
止于 $i$ 的 $\alpha^2\beta,\epsilon\alpha\beta$ 都存留。$j\to i$ 的唯一极小关系已有二次首项 $\epsilon\beta$。故 $(R_3^t x)_i\ge3>2=(Q^t y)_i$。此处无需知道环的立方是否存留。

## 2. 外点只接折返

在 $a$ 变异。按[第 55 稿 §2](55-removing-tails.md)，唯一可能的附加修正在 $v$ 的环位置。不修正会有带环三入三出的 $v$ 邻接另一二入点，违反范数界。于是得到
\[
          v\to i\to a\to v,\qquad
          v\to a\to j\to v,\qquad
          i\to j\ \text{或}\ i\to t\to j .
\]
所列两张三角恰是全部可能三次项。这里两端的外点同为 $v$，不能套用一般连接的再压缩。

用三层型，首末层全一，中层在 $a,v$ 取二，其余取一。仅看平方和减两项一次箭数，直接情形得 $-4$，菱形得 $-3$。所以直接时两张都活跃。菱形若至多一张活跃，则须恰好取等。但对首层的 $t$ 坐标求偏导为 $2-1=1$，因为 $t$ 不参与乘积。这与严格正点取到零矛盾。故两张都活跃。

没有其他同长替代，禁止两张面的全部转弯。$j$ 的基路径只能沿
\[
                  j\to v\to i\to j
           \qquad\text{或}\qquad j\to v\to i\to t\to j
\]
重复取前缀。最长者止于 $j$，故 $C_{jj}=1+C_{ij}$。直接时 $a$ 行在 $Q-Q^t$ 中给 $i,j$ 相等，菱形亦可用 $t$ 行。矛盾。

本稿只排除了特定实际局部图，未把所有小秩端假定为周期曲面代数。


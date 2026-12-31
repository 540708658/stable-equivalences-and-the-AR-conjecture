# 全体周期管的投射补项、相对组成列和整秩关系

2026 年 12 月 28 日。沿用第 178 稿。普通端 $A$ 与第 24 稿的一套任意系统 $\mathcal Z=(Z_i)$ 相比较。$d,p,K,P$ 表示该系统的相对组成列、过投射秩、投射组成阵和 Nakayama 置换阵，故 $K^t=KP$。以 $K$ 替换通常的字母 $C$，因为本稿把 $C$ 用于周期管。$\gamma_C(Y)$ 为 $Y$ 在管 $C$ 内的不可分解直和项总数，按重数计，不乘准长。令
\[
 \eta_C=(\gamma_C(Z_i))_i,\qquad
 N_C=\bigoplus_{U\text{ 在 }C\text{ 的口上}}U,\qquad
 G_C=\text{第 178 稿的一般齐次管口}.
\]
含 $G_C$ 的值逐个取一般值，固定有限批可同时实现。两份一般参数独立选取。写 $\Sigma=\Omega^{-1}$。管上 $\tau$ 不改变所在管，故 $P\eta_{\Omega C}=\eta_{\Sigma C}$。

## 1　全周期位置的精确公式

对每条周期管、每个稳定对象 $Y$ 都有
\[
 \boxed{\begin{aligned}
      d(N_C)-d(G_C)&=K\eta_{\Sigma C}=K^t\eta_{\Omega C},\\
      p(Y,N_C)-p(Y,G_C)&=d(Y)^t\eta_{\Omega C}-\gamma_{\Omega C}(Y),\\
      p(N_C,Y)-p(G_C,Y)&=\eta_{\Sigma C}^t d(Y)-\gamma_{\Sigma C}(Y).
 \end{aligned}}                                                     \tag{1}
\]
特别普通单模系统下，第 178 稿的形式族的一般纤维，除该齐次管口以外，**其投射直和项正是 $\Sigma C$ 中每个普通单模的投射盖各一次**，没有其他项。它们不由所用的参数族任意选择。

证明。先用普通端。一般纤维投射部分按顶的列记为 $a$，下标 $A$ 表示普通量。第 178 稿 (1) 的单侧递推对每个固定 $Y$ 有
\[
 H_0(V_l,Y)=l\big(H_0(N_C,Y)-\gamma_C(Y)\big)+O_Y(1),
 \quad
 H_0(Y,V_l)=l\big(H_0(Y,N_C)-\gamma_C(Y)\big)+O_Y(1).
\]
每个固定层的一处缺额，在同一编号的长度 $rl$ 上被扣 $l+O(1)$ 次。普通同态矩阵用一元 Smith 形，得
\[
 \begin{aligned}
 H_0(N_C,Y)-H_0(G_C,Y)&=a^t d_A(Y)+\gamma_C(Y),\\
 H_0(Y,N_C)-H_0(Y,G_C)&=d_A(Y)^t P_A^{-1}a+\gamma_C(Y).             \tag{2}
 \end{aligned}
\]
取 $Y$ 为普通单模，第一式左侧也是稳定量的差，因为两份源都去掉了投射。第 165、178 稿给出
\[
 \begin{aligned}
 h(N_C,Y)-h(G_C,Y)&=\gamma_C(Y)+\gamma_{\Sigma C}(Y),\\
 h(Y,N_C)-h(Y,G_C)&=\gamma_C(Y)+\gamma_{\Omega C}(Y).               \tag{3}
 \end{aligned}
\]
第二式用 Serre 对偶。故 $a=\eta_{\Sigma C}^A$。式 (2) 减 (3) 给出两式过投射秩。第一式组成列由一般纤维与 $N_C$ 有相同普通组成列得到，因为 (1) 的加项网格短列对组成列逐步相加，$d_A(V_l)=l\,d_A(N_C)$。也可在 (2) 用投射作测试。

再按第 24 稿的矩阵 $M,\Phi,\Pi$ 改用 $\mathcal Z$。普通公式给
\[
  \Phi(N_C)-\Phi(G_C)
    =M\binom{\eta^A_{\Sigma C}}0-\binom0{\eta_{\Omega C}}.
\]
乘 $M^{-1}$ 后取后半列就是 $K^t\eta_{\Omega C}$。代入第 24 稿 §2 的 $p$ 定义，$\Pi^{-1}M^{-1}=M^{-t}$，普通 $d_A(Y)^t\eta^A_{\Omega C}$ 恰被消去，余下 (1) 第二式。第三式用 $p(Y,Z)=p(Z,\nu Y)$ 换向。没有在抽象系统上构造普通投射或假设另一端有模范畴实现。

## 2　求和和逐点界

对任何有限管集 $\mathcal F$ 和全部 $Y$，(1) 给
\[
 \sum_{C\in\mathcal F}\big(\gamma_C(Y)+p(Y,N_{\Sigma C})\big)
   =\sum_{C\in\mathcal F}p(Y,G_{\Sigma C})
       +\sum_{i:Z_i\in\bigcup\mathcal F}d_i(Y).                    \tag{4}
\]
若 $\mathcal F$ 覆盖全部周期标号管，右端末项即 $Y$ 的相对周期组成因子总数。可同时取两套系统的支撑并集。所有标号代入 $Y$ 时，过投射秩均零。两套系统比较时不能先认定 $p$ 在同一对象上取值相同。

还有一个不必预先知道 $\eta$ 的检验。对所有稳定对象
\[
 \sum_{i:Z_i\in C}d_i(Y)\ \ge\
               \gamma_C(Y)-p(Y,G_{\Sigma C}).
\]
特别相对一般过投射秩在右侧为零时，管内每个不可分解直和项至少贡献一个该管的相对组成因子。若一条管中没有本系统标号，则对该管中的任一不可分解 $Y$ 都有 $p(Y,G_{\Sigma C})\ge1$。因此一般纤维即便稳定正交，也不能将其过投射项一起丢掉。

## 3　什么时候两管之间的无限指标差是一个有限整秩关系

在第 10、159 稿的整秩群 $R$ 和三角关系 $\beta$ 下，
\[
 \boxed{\quad
 \chi_C=\chi_D
 \quad\Longleftrightarrow\quad
 \gamma_C-\gamma_D\in R,\quad
   \beta(\gamma_C-\gamma_D)=[N_C]-[N_D] .
 \quad}                                                           \tag{5}
\]
这里指对**全部实际箭**取值，不只对恒等箭。$R$ 中的成员只需有限多支实际箭的整组合。管指标差一般不是一支非负箭秩。

证明。第 165 稿 (1) 在第一层给
\[
                 \gamma_C(\beta r)=r(N_C)-\chi_C(r).
\]
设两斜率相等，写 $\gamma=\gamma_C-\gamma_D,\ V=N_C-N_D$。则对每个 $r\in R$ 有 $\gamma(\beta r)=r(V)$。对普通短正合列的连接箭 $f$，取第二变量为 $V$ 的普通逆变 Hom，三项交错和是 $r_f(\tau^{-1}V)=r_f(V)$，由 Serre 对偶及整口和的平移不变性。故 $H_0(-,V)-\gamma$ 在普通模上对所有短列可加，这里 $\gamma$ 在投射上取零。它有形式 $d_A(-)^t w$，$w$ 为整数列。在投射上测试得 $d_A(V)=K_A^t w$。由第 10 稿 (1) 即得右侧。反向用第 159 稿 (8) 及 $\tau^{-1}V=V$ 立得。证毕。

同一证明也适用于有限支撑整数族 $(a_C)$，
\[
  \sum a_C\chi_C=0\quad\Longleftrightarrow\quad
   \gamma=\sum a_C\gamma_C\in R,\quad
   \beta\gamma=\sum a_C[N_C].
\]
在右侧的每个实际或相对系统中都有
\[
 d(\beta\gamma)=K^t\sum a_C\eta_{\Omega C}.
\]
这里用第 24 稿的 $k_i=r_{\Omega f}(Z_i)$，因 $\gamma(\Sigma Z_i)=\sum a_C\gamma_{\Omega C}(Z_i)$。因此同一秩关系能直接在任一系统的各周期标号上取值。第 178 稿不用于 (5) 的证明。

## 4　与总数的距离

记 $v=\sum_C\eta_C$，只在周期标号上取一，故 $\|v\|^2=z$。式 (1) 把每个特殊管与一般纤维的组成列差锁定为投射列的和，式 (4) 给出不按准长加权的精确组成因子式。式 (5) 进一步表明同斜率的各管间可作有限整秩比较。但在换系统时，$K$、$d$ 及 $\eta_C$ 均会变化。不能由两套系统共享斜率直接推出 $z$ 不变，更不能只解 $K^t\eta$ 而忽略 Cartan 核。

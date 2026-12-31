# 只在自身及移位闭包内部正交的管，若出现在不可约箭的锥上就自动满足 (B)

2026 年 12 月 28 日。$A$ 为代数闭域上的有限维 tame 自入射代数。以下证明只用实际管、有限层、稳定三角和箭秩。没有要求预先把该管变形成一般参数族，不需要判定若干管的斜率是否相同。部分思路与项目 2 的[选管稿 §§1–4](../support/zo/StAR-tame-orthogonal-tubes-2026-12-28.md)有关，这里给一条以同一条管反复评价的证明。

## 1　只用一条管

给定稳定管 $C$，令 $\mathcal U$ 是它的合痕轨上所有管的加性闭包。称本稿的内部条件成立，若
\[
           h(U,V)=[U=V]+[\mathbb S U=V]
                               \qquad (U,V\text{ 为其中的口}).        \tag{1}
\]
由第 170 稿这等价于这些管彼此的 $E$ 余项为零，亦即 $b_C(\mathcal U)=0$，其中 $b_C(X)=\chi_C(1_X)$ 用第 165 稿斜率。记 $\mathcal V$ 为不含 $\mathcal U$ 直和项的对象，$\mathcal N$ 为不含周期直和项的对象。设
\[
 D_C(X,Y)=H(X,Y)/\{g:\chi_C(g)=0\},\quad
 d_C=\dim D_C,\qquad \epsilon_C(X,Y)=d_C(X,Y)-d_C(Y,\tau X).
\]
这里下标 $C$ 按一条**实际管**定义。即使它不是 (B) 管也适用。

**定理。** 设 $f:X\to Y$ 是非周期不可分解对象间的不可约箭。若 $W=\Omega\operatorname{Cone} f$ 是周期口，且所在管 $C$ 满足 (1)，则 $C$ 满足 (B)。这里 (B) 要求对**任意固定周期对象** $P$ 有 $h(N_l(C),P)$ 随 $l$ 有界。

## 2　从同一条管的高层取得满插值

对 $X,Y\in\mathcal V$，第 165 稿给出
\[
 \operatorname{rk}H(N_l(C),g)
   = l\chi_C(g)-\sum_j\min(l,j)[\Omega\operatorname{Cone} g:C_j].     \tag{2}
\]
故 $\chi_C(g)=0$ 当且仅当 $g$ 在该管每项上求值为零。可用这一共同核取商，特别一般满的箭在 $D_C$ 的前复合单，一般单的箭在后复合单。也可由 (2) 的秩极限直接计算，满秩意味着损失 $O(1)$，非零斜率经过复合不变。

取 $T$ 为第 180 稿在 $C$ 所有口上同时全基评价的锥。其证明在 $\mathcal V$ 中成立。核对如下。各口间按 (1) 只有同构和几乎消失两块，故对 $C$ 的口值 $v_U=h(U,-)$ 循 $\tau^{-1}$ 旋转，其他 $\mathcal U$ 管的口值不变。评价箭 $q:X\to TX$ 的锥及移位在 $\mathcal U$ 中，故对这些管的全部斜率列不变。比较各条管的口值和与其斜率，第 165 稿 (2) 的非负有限修正排除 $TX$ 的 $\mathcal U$ 项。$T$ 与 $\tau$ 交换。沿用第 180 稿 (3)，令 $t_C$ 指同时在全部口上的求值像维数，则
\[
 \begin{split}
 d_C(TX,Y)&=d_C(X,Y)-t_C(X,Y),\\
 \epsilon_C(TX,Y)&=\epsilon_C(X,Y)-\sum_{U\in C}v_U(X)v_U(Y).
 \end{split}                                                        \tag{3}
\]
第一式用 (2) 和 $q$ 在斜率上满。第二式用 $\Sigma U=\mathbb S\tau^{-1}U$，(2) 保证 $D_C$ 的核既杀从每个口来的箭，也被到各 $\Sigma U$ 的箭所杀。对固定期间的周期对象 $P\in\mathcal V$，$T^n P$ 仍周期，因为 $T$ 与 $\tau$ 交换。

关键断言是对固定 $X,Y\in\mathcal V$ 有
\[
                     d_C(T^nY,X)=0\qquad(n\gg0).                    \tag{4}
\]
令 $Q_n:Y\to T^nY$ 为评价箭的复合。它消去从 $C$ 的准长不超过 $n$ 的全部对象到 $Y$ 的箭。确实第一步消掉所有口，准长 $l$ 的对象在一条三角中是一个口与准长 $l-1$ 项的扩张。若首先消去从该口来的箭，余箭经准长 $l-1$ 项分解，归纳即可。故任何 $g:T^nY\to X$ 的 $gQ_n$ 都在前 $n$ 层求值为零。$H(Y,X)$ 有限维，在这些层上的共同核最终已是 (2) 的核。前接 $Q_n$ 在 $D_C$ 上单，故 (4)。

现在对 $X,Y$ 固定取 $n$ 大到 $d_C(T^nY,\tau X)=d_C(T^nY,\tau TX)=0$。用 (3) 得
\[
 \begin{aligned}
 t_C(X,T^nY)
   &=\epsilon_C(X,T^nY)-\epsilon_C(TX,T^nY)\\
   &=\sum_{U\in C}v_U(X)v_U(T^nY).
 \end{aligned}                                                       \tag{5}
\]
这正是口上全部矩阵的总维数。因此从 $X$ 到 $T^nY$ 的箭可以在所有口**同时**指定任意矩阵。不从各矩阵投影分别满推出联合满。

## 3　若有外部周期配对，单管 Euler 在平移上有界

若 $C$ 不是 (B) 管，则有周期对象 $P$ 满足 $b_C(P)>0$，可取 $P\in\mathcal V$。对任何 $X\in\mathcal V$，取 $P$ 的全部有限平移的充分多份之和 $Y$，使每个口上 $v_U(Y)\ge\max_V v_V(X)$。由 (5) 可取 $u:X\to P'=T^nY$ 在全部口同时单，由 (2) 取 $l=1$ 得
\[
                  \chi_C(u)=b_C(X),\qquad P'\text{ 周期}.           \tag{6}
\]
所以对任意固定 $Z\in\mathcal V$ 有
\[
                  d_C(\tau^m Z,X)\le h(\tau^m Z,P')=O_{X,Z}(1)
                                   \qquad(m\in\mathbb Z).           \tag{7}
\]
平移不改变整层秩，交换变量再用 (7) 得 $\epsilon_C(\tau^m Z,X)$ 也对所有 $m$ 有界。这一结论没有要求 $X$ 或 $Z$ 周期。

## 4　不可约箭产生相反的线性增长

现设 $W=\Omega\operatorname{Cone} f$ 在 $C$ 的口。$f$ 在 $\chi_C$ 上一般可逆，因为 $W,\Sigma W$ 的 $b_C$ 均为零。写 $W\to X\xrightarrow fY\xrightarrow c\Sigma W$。对任意 $Z\in\mathcal N$，有
\[
                \epsilon_C(X,Z)-\epsilon_C(Y,Z)=h(W,Z).            \tag{8}
\]
证明。前接 $f$ 在 $D_C$ 上单，其余核正是 $H(X,Z)\to H(W,Z)$ 的像。因为 $D_C$ 核在口上求值为零，这一限制秩没有损失。后接 $\tau f$ 同理，其余核正是 $H(Z,\tau Y)\to H(Z,\mathbb S W)$ 的像，利用 Serre 对偶及 (2) 消掉核中的箭。两秩之和为 $h(W,Z)$，详见第 194 稿 (2) 的相邻两项。这次得到等号，不要求 $h(W,X)=1$。

由稳定 AR 网格有不可约箭 $g:Y\to\tau^{-1}X$。它在 $\chi_C$ 上也一般可逆。事实上两端 $b_C$ 相等。若 $g$ 在此斜率上不是一般单，则其三角首箭在 $C$ 充分高层有非零求值。第 203 稿 (1) 令 $g$ 的连接箭经 $\Sigma C$ 中的对象分解，由 (1) 知该箭 $\chi_C$ 为零。故 $g$ 一般满，矛盾。由双向复合单性，$\epsilon_C(Y,Z)-\epsilon_C(\tau^{-1}X,Z)\ge0$。合起来给
\[
          \epsilon_C(X,Z)-\epsilon_C(\tau^{-1}X,Z)\ge h(W,Z).
\]
把两箭同时做 $\tau^{-m}$，固定 $Z=X$。右侧为 $h(\tau^{-m}W,X)$，非负且在 $C$ 秩的每个倍数处至少一，因为三角首箭非零。左侧相加望远镜消去，故 $\epsilon_C(\tau^{-m}X,X)$ 向负无穷发散。与 (7) 矛盾。这就证明了定理。

**范围。** 本稿给非 (B) 管的一个独立判据。若某非 (B) 管出现在非周期不可约箭的锥上，则它与自身合痕轨的周期余项必有严格正值。单靠任意一族中的一般对象没有推出对全部周期对象的消失。

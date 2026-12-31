# 联合一般像上的遗传正合结构与逐箭网格等式

项目 2，2026 年 12 月 28 日。新研究证明，待独立核查。代数闭域上有限维基本 tame 自入射代数，稳定范畴 $\mathcal T$，$H$ 表示它的 Hom，$\mathbb S=\Sigma\tau$。本稿加强 tame [第 187 稿](../../tame/187-euler-mesh.md)对 Euler 差的网格可加性。区别是先证明求值核中的箭可以在原三角上提升，所得结果可用于全部指定分解的扩张，而网格上直接算出一般像本身的缺额。

## 1　范畴和可用的扩张

取任一方向子集 $D\subseteq\mathscr H$，不要求合痕稳定。以 $\mathcal B$ 记全部满足有界性 (B) 的稳定管的加性闭包，以 $\mathcal B_D$ 记方向在 $D$ 中的部分。取 $\mathcal V$ 为没有任何 $\mathcal B$ 直和项的对象。它允许有其他周期项。令
\[
 K(X,Y)=\{g:X\to Y:\chi_i(g)=0\ (i\in D)\},\quad
 \mathcal C=\mathcal V/K,\quad \bar H(X,Y)=H(X,Y)/K(X,Y).
\]
$\dim\bar H=d_D$。$\mathcal C$ 等价于只取在 $D$ 上至少一个正值的不可分解项的加性闭包并除去同一个理想。被杀掉的直和项变成零，留下的不可分解对象和同构类都不合并，因为 $K$ 在它们的加性闭包中落在根基。它是 Krull–Schmidt 范畴。$\tau$ 在 $\mathcal C$ 上为自等价。

对 $X,Y\in\mathcal V$ 写
\[
 \mathcal E(X,Y)=[\Sigma\mathcal B_D](X,\Sigma Y)
          \subseteq H(X,\Sigma Y).
\]
即连接箭悬移回去后经 $D$ 中有界管分解。对任意有限批禁用的有界管，均可以只用避开这批管的各方向的一般齐次口实现同一子空间。由 Serre 配对有自然同构
\[
             \mathcal E(X,Y)\simeq \bar H(Y,\tau X)^*.              \tag{1}
\]
这里用 $\mathbb S\Omega X=\tau X$。因此 $\mathcal E$ 对两变量都通过 $\mathcal C$，例如 $g\in K(Z,X)$ 时 $\delta g=0$ 于原来稳定范畴，对每个 $\delta\in\mathcal E(X,Y)$ 成立。

说明[管口评价稿](StAR-tame-tube-evaluation-2026-12-28.md) (1)(2) 如何用于稍大的 $\mathcal V$。对任一有界管 $C$ 及 $f:X\to Y$，第 165 稿的分层秩式中 $X,\Omega Y$ 的该管重数仍为零，故 $\chi_C(f)=0$ 强制每层秩都零。因此 $K$ 的箭被每个该方向的实际管对象求值杀掉。Serre 对偶把在 $H(Y,\tau X)$ 上这样求得的共同核的正交补识别为 $[\mathcal B_D](\Omega X,Y)$。固定开集的一般口给同一交核，有限维使所用点数可取有限。$\mathcal B$ 及其补的直和项条件在 $\Omega,\tau$ 下均保持。这证明 (1) 的所有使用前提。

## 2　提升求值全零的箭

设
\[
          Y\xrightarrow{u}M\xrightarrow{v}X
                    \xrightarrow{\delta}\Sigma Y,\qquad
          X,Y\in\mathcal V,\quad\delta\in\mathcal E(X,Y).           \tag{2}
\]
则 $M\in\mathcal V$，且在每个一般方向上得到短正合列。更精确地，对任一固定周期 $P$，$H(P,-)$ 给出短正合列。确实 $\delta,\Omega\delta$ 均可用远离 $P$ 各项及其相邻移位的有界齐次口分解，故两支边界箭全零。对有界管每个口求值，再按整口求和，因两端没有该管或相邻悬移管项，端点均等于相应 $b_i$。中项的一般值也相加，故整口和没有任何额外项。第 165 稿的整口公式排除 $M$ 的全部有界管项。

对每个 $Z\in\mathcal V$，有
\[
 \boxed{\quad
        K(Z,M)\twoheadrightarrow K(Z,X),\qquad
        K(M,Z)\twoheadrightarrow K(Y,Z).
 \quad}                                                            \tag{3}
\]
证明第一式。在 $D$ 中选足够多一般齐次口向 $Z$ 全基评价，得 $L\to Z\xrightarrow q Z'\to\Sigma L$。可使 $d_D(Z',X)=0$。实际上 $H(Z',X)$ 经 $q$ 的像恰为在这批口上求值为零的箭，足够多时等于 $K(Z,X)$；又 $q$ 在一般处可逆。$Z'$ 仍属 $\mathcal V$，可把 $Z$ 的周期项先分开，在它们上所作评价为零并保留这些项。给定 $g\in K(Z,X)$，写成 $g=g'q$。由 (1)，$\delta g'=0$；故 $g'$ 可提升到 $Z'\to M$。再前接 $q$ 得 $g$ 的提升。因为 $v$ 在一般处只是满而非单，这一步还必须要求 $d_D(Z',M)=0$。可同时为 $X,M$ 选足够多口，故所得提升确在 $K(Z,M)$。

第二式可用对偶构造。取全基余评价所给 $q':Z''\to Z$，使 $d_D(Y,Z'')=d_D(M,Z'')=0$。对 $g\in K(Y,Z)$ 写 $g=q'g'$，$\Sigma g'\circ\delta=0$ 由 (1) 得到。沿 $u$ 延拓再后接 $q'$ 即得所需箭。存在这样的 $q'$，因为对足够多实际口 $G$ 用 $Z\to\bigoplus\mathbb S G$ 的全基余评价，$g$ 后接该箭为零恰当 $H(G,g)$ 全零，且 $q'$ 一般可逆。$\square$

## 3　六项正合与 Euler 差

对任意 (2) 和 $Z\in\mathcal V$，有
\[
 \boxed{
 0\to\bar H(Z,Y)\to\bar H(Z,M)\to\bar H(Z,X)
   \to\mathcal E(Z,Y)\to\mathcal E(Z,M)\to\mathcal E(Z,X)\to0 .
 }                                                                  \tag{4}
\]
同样有另一变量的正合列。前端单性由一般处单性。中间正合性用 (3) 从一支代表中减去求值全零的提升，再用通常长正合列。边界映射为实际复合 $g\mapsto\delta g$，落入 $\mathcal E$，由 (1) 杀掉 $K$，因而原长正合列仍给出边界处两侧正合。最后两处对偶用另一变量的前三项和 (1)，注意 $\tau$ 保持 $K$ 并平移 (2)。于是
\[
                     \epsilon_D(Z,M)
                       =\epsilon_D(Z,Y)+\epsilon_D(Z,X)             \tag{5}
\]
且另一变量也相加。不同方向集的 $\mathcal E$ 可能不同。本稿没有把对全部方向成立的分解同时视作只经单个方向的分解。

在 $\mathcal C$ 中，(2) 的前两箭是核余核对，$\mathcal E(X,Y)$ 中的类由所得核余核对唯一确定。为核对后一句，按 (4)，若某序列在商中分裂，则其连接类为零。若有两个同端点的核余核对同构，商中的中间同构可调整成原稳定范畴中的三角同构如下。先用 (3) 调整中间箭，使其与到 $X$ 的箭严格交换，补成原三角间的箭；所得 $Y$ 上的箭在商中为恒等，因商里 $u$ 是单，所以由 (1) 对连接类作用为恒等。无需选取原中间箭的逆。更一般这也证明任一首末项给定的交换图必带给连接类正确的推拉作用。反向由三角公理得到相同类给出的序列等价。


## 4　确实给出遗传正合范畴

声明 (2) 在商中的像及其同构列为容许短正合列。核余核对已由 (4) 给出。分裂列显然允许。沿任意首项箭作推出或沿末项箭作拉回，可先用原范畴中的连接类后合成悬移或前合成，再取三角。所得方块是商范畴中真正的推出或拉回。以末项箭 $X'\to X$ 的拉回为例，给定测试物到 $M$ 和 $X'$ 的相容箭，后者经新连接类为零，故由 (4) 提升到新中项；两支到 $M$ 的箭之差来自 $Y$，用它调节提升，唯一性同样由核单性。推出对偶。

还要核对容许满射的复合。设有三角
\[
    Y\to M\xrightarrow a X\xrightarrow{\delta}\Sigma Y,\qquad
    Z\to X\xrightarrow b W\xrightarrow{\eta}\Sigma Z
\]
都如 (2)。在商中拼接时，先在原范畴给中间对象补上被消去的直和项，分别补分裂短列，使两处的 $X$ 同构。约去零对象后同构能提升为稳定同构，因为在剩余对象上 $K$ 落在根基。这样可按所需的同构把 $X$ 识别。八面体给
\[
 Y\xrightarrow i L\xrightarrow j Z\to\Sigma Y,\qquad
 L\to M\xrightarrow{ba} W\xrightarrow{\theta}\Sigma L .
\]
第一个连接类是 $\delta$ 拉回，故属 $\mathcal E$，$L\in\mathcal V$。按相容符号有 $(\Sigma j)\theta=\eta$ 及 $\theta b=(\Sigma i)\delta$。由 (4) 提升 $\eta$ 得 $\theta_0\in\mathcal E(W,L)$，从而
\[
            \theta-\theta_0=(\Sigma i)\gamma,\quad
                            \gamma\in H(W,\Sigma Y).
\]
$\theta_0 b$ 被 $\Sigma j$ 杀掉，由 (4) 来自 $\mathcal E(X,Y)$。又 $H(X,\Sigma Y)\to H(X,\Sigma L)$ 的核来自第一三角的连接类，已在 $\mathcal E$ 内，故 $\gamma b\in\mathcal E(X,Y)$。其拉回到 $Z$ 是零，故另一变量的 (4) 给出 $\gamma_0\in\mathcal E(W,Y)$ 使 $\gamma b=\gamma_0 b$。最后 $\gamma-\gamma_0$ 经 $\eta$ 分解，亦在 $\mathcal E$ 中。这证明 $\theta\in\mathcal E$。容许单射的复合用对偶的八面体，整个证明只需两向 (4) 和连接类对推拉封闭。

至此给出正合结构。由 §3 连接类与容许扩张一一对应，直和及沿对角、余对角的推拉给通常 Baer 和，所以
\[
     \operatorname{Ext}^1_{\mathcal C}(X,Y)=\mathcal E(X,Y)
                                      =\bar H(Y,\tau X)^* .
\]
由 (4) 的最后一支满射，每个两步 Yoneda 扩张都可将一端的短列提升过另一端而归零。具体地，给定 $Y\to M\to X$ 和 $X\to N\to Z$ 两列，第二类可从 $\mathcal E(Z,M)$ 推出，拉回推出方块给出其与第一类的积为零。因此全部更高 Yoneda 扩张为零。只声称**遗传正合范畴**。它不必阿贝尔，不能直接套用遗传阿贝尔范畴分类。

## 5　AR 网格不丢失被命中的整个分支

设不可分解非周期对象 $V$ 在 $D$ 中被命中。它的稳定 AR 三角 $\tau V\to M\to V\xrightarrow\delta\mathbb S V$ 的连接箭在 $\mathcal E(V,\tau V)$ 内。确实 $\delta$ 对偶于 $H(\tau V,\tau V)$ 上的剩余除环泛函，$K$ 在其中属于根基，故由 (1) 得结论。推至商中为非分裂列，因 (4) 的连接箭将恒等送到非零类。右、左几乎分裂性由普通提升立即得到，端点不可分解，故仍极小。尤其若两端及某个中项都被命中，中项对应的全部不可约分量在商中线性独立模根基平方。一个箭若在原根基平方，其像也在商根基平方；反之上述几乎分裂列使被保留相邻顶点间的不可约箭维数不变。

对任意 $Z$ 有精确式
\[
 \boxed{\quad d_D(Z,\tau V)+d_D(Z,V)-d_D(Z,M)=[Z:V]_\oplus,\quad
 d_D(\tau V,Z)+d_D(V,Z)-d_D(M,Z)=[Z:\tau V]_\oplus.\quad}            \tag{6}
\]
因第一处 $H(Z,V)\to H(Z,\mathbb S V)$ 是由几乎消失箭给出的，秩恰为 $V$ 在 $Z$ 中的重数，另一处对偶。上述重数在商前后相同。若 $Z$ 不在 $\mathcal V$，先去掉有界管项即可。$V$ 不被命中时，本分支上 $d_D$ 恒零，因为每个 $b_i$ 对网格可加且平移不变，零从一个点传到全部相邻点。

因此对于同一非周期 AR 分支中活跃的任意**单一方向**，该分支上**每一条不可约箭的每个非零线性组合模根基平方**在此方向一般值下都非零。这一识别不要求全体单模都非周期、同一移位轨长或单位重数。不同方向各自的 $d_i$ 在此分支有完全相同的网格缺额，仍不应将它们简单相加。


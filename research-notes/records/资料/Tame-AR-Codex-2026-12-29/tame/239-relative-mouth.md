# 用有限两端的重数商判定正交部分的管口

2026 年 12 月 28 日。沿用第 232–237 稿。可见对象没有选管 $\mathcal U$ 及正交部分 $\mathcal W$ 的直和项。$\mathcal P$ 是限制 $M_X=H(-,X)|_{\mathcal W}$ 在模去有限可表分解后的幂等完备加性闭包，箭写为 $B(X,Y)$。这里在一个实际稳定范畴内论证。$\mathcal U$ 可以是全部 (B) 管，此时有非周期对象并假定 $\mathcal W\ne0$。

**更正。** 两端测试的第二项应为 $\tau Y$。因为 $Q^+_g(Z)$ 对偶于 $Q^-_{\tau g}(Z)$，所以 $Q^-_g(Z)$ 对偶于 $Q^+_g(\tau Z)$。本稿原先在指定测试对象及反向清单时把平移方向写反。下文已相应更正。若 $Q_g^+$ 是全范畴中 $P$ 的单函子，反向商取 $m_P(\tau Z)=m_{\tau^{-1}P}(Z)$，故第 240–243 稿的路径方向 $P\to\tau^{-1}P$ 不变。

## 1　只需检验两个对象

取三角
\[
          \Omega Y\xrightarrow b R\xrightarrow a X
                 \xrightarrow g Y\longrightarrow\Sigma R,
       \qquad R\in\mathcal W,\quad X,Y\ \text{可见}.
\]
写
\[
    Q_g^+(Z)=B(X,Z)/B(Y,Z)g,\qquad
    Q_g^-(Z)=B(Z,Y)/g B(Z,X).
\]
假定对 $G=X\oplus\tau Y$，$Q_g^+(G)$ 是单左 $B(G,G)$ 模。也可取更大的 $G$，在 $\mathcal P$ 中含这两项即可。无需假定 $g$ 在原范畴内不可约。则

* $R$ 不可分解，在稳定管内时必为管口。
* 对任何 $T\in\mathcal W$ 有两条蕴含
\[
 \boxed{\quad r:T\to R,\ ar\ne0\Rightarrow b\text{ 经 }r\text{ 分解},
 \qquad t:R\to T,\ tb\ne0\Rightarrow a\text{ 经 }t\text{ 分解}.\quad}    \tag{1}
\]
若 $\mathcal P$ 只有有限多个不可分解同构类，每一类都有这样的三角，且 $Q_g^+$ 在全 $\mathcal P$ 上读出它的重数。

**证明。** 所需输入为项目 2 [限制稿](../support/zo/StAR-tame-W-restriction-2026-12-28.md) (2) 和 [缺额稿](../support/zo/StAR-tame-W-defect-2026-12-28.md) (3)。简要核查所用部分。对 $g$ 的限制核 $N=\operatorname{im}M_a$ 有 $Q_g^+(Z)=B(N,M_Z)$，因为 $M_Z$ 和可表均内射，给 $N$ 上的箭作延拓，并将经可表分解的延拓减去。前接 $g$ 单，因杀掉 $M_g$ 的箭经 $P_{\Sigma R}$ 分解，若复合仅经有限可表分解，先用第 232 稿 (1) 将此复合提升为 $I$ 中的实际箭，该箭杀 $a$ 故经 $g$ 分解，因 $g$ 一般可逆所得的因子仍在 $I$。同理后接单。两侧余维是
\[
      \dim Q_g^+(Z)=\epsilon(X-Y,Z),\qquad
      \dim Q_g^-(Z)=\epsilon(Z,Y-X)=\dim Q_g^+(\tau Z).
\]
最后等号用 $\epsilon(Z,X)=-\epsilon(X,\tau Z)$ 的等价移位式，即 $\epsilon(Z,X)=-\epsilon(\tau^{-1}X,Z)$。两商 $Q_g^+(Z)$ 与 $Q_{\tau g}^-(Z)$ 对偶，配对用 $\beta M_a:R\to Z$ 与 $M_{\mathbb S b}\gamma:Z\to\mathbb S R$ 的 Serre 迹。由 Yoneda 及其对偶，分子的条件分别是后接 $b$ 或前接 $\mathbb S a$ 后属于 $J$，取正交补恰为对侧的 $I$ 所给分母。对 $Z$ 上自然变换可换位。这里只用这一对偶，未用缺额稿关于任意 $G$ 的满性定理。

取 $ar\ne0$，有三角
\[
       T\xrightarrow{ar}X\xrightarrow u Z\longrightarrow\Sigma T,
           \qquad h:Z\to Y,\quad hu=g
\]
并取与 $r,1_X$ 同一张三角间的箭。由八面体 $h$ 的纤维在 $\mathcal W$，$Z$ 没有 $\mathcal U$ 项。$Q_g^+(G)\to Q_u^+(G)$ 满且后者非零。后者在 $X$ 上已非零，否则 $1_X$ 在 $B$ 中经 $u$ 分解，故在 $M$ 的自然变换中亦可分解，因为有限可表分解在 $M_X$ 上为幂零理想。于是 $M_{ar}=0$，由 $T\in\mathcal W$ 得 $ar=0$。由单性，所述满射为同构。前接 $u$ 单，故 $Q_h^+(G)=0$。特别
\[
           \dim Q_h^-(Y)=\dim Q_h^+(\tau Y)=0 .
\]
这一步需把 $\tau Y$ 放入测试，仅有 $X$ 上的单性未必够用。

分掉 $Z$ 的 $\mathcal W$ 项后记 $h_v:Z_v\to Y$。纤维仍在 $\mathcal W$，且 $M_{h_v}$ 在 $B$ 中裂满。后接 $h_v$ 单，故它在 $B$ 中可逆。两端可见，故提升为自然同构。纤维本在 $\mathcal W$ 又被 $H(\mathcal W,-)$ 全部消去，故为零。于是 $h$ 是实际收缩，三角间的箭给 $b$ 经 $r$ 分解。用商的完美配对将单左模转成单右模，在相反范畴重复即得 (1) 另一侧。明确地，$Q_g^-(\tau^{-1} G)$ 是单右模，$\tau^{-1}G$ 包含 $Y,\tau^{-1}X$，恰为相反范畴所需两项。

$R$ 的每个非零直和项在 $a,b$ 上分量都非零，否则该项裂入可见端点的移位。代入包含箭即得不可分解。若准长大于一，取同管从口上升的路径 $r$ 与下降一步的 $t$，满足 $tr=0$，两者模无限根基非零。$ar=0$ 或 $tb=0$ 都将使相应路径经可见项分解，落入无限根基。因此 (1) 给矛盾。详见第 194 稿 §1。最后若 $\mathcal P$ 有有限加性生成元，取实际可见对象的和实现含该生成元的清单，按项目 2 [分裂稿 §1](../support/zo/StAR-tame-W-split-2026-12-28.md) 实现单模。在靶投掉 $\mathcal W$ 项仍给同一商，纤维仍在 $\mathcal W$，得到断言。

## 2　非零复合不能形成真圈

对若干满足 (1) 的三角，以 $a_j,b_j,R_j$ 表示其箭。若
\[
        r_j:R_{j+1}\to R_j,\qquad a_j r_j b_{j+1}\ne0 ,
\]
则沿这个顺序任意长的复合都满足 $a_0r_0\cdots r_n\ne0$。由右至左归纳，已知 $a_{j+1}r_{j+1}\cdots r_n\ne0$ 即使 $b_{j+1}$ 经此尾段分解。故这条链在普通维数有统一界时只能有有限多个非同构箭，用 Harada–Sai 引理于约化普通代表即可。

特别，设 $\phi=\Omega^i\nu^j$，$R$ 是平移周期口。任何非同构 $r:\phi R\to R$ 都满足
\[
                         a r\,(\phi b)=0 .                            \tag{2}
\]
否则反复施加 $\phi$ 得上述无限链。$\phi$ 保持 $\mathcal W$，且 $\Omega^{2d}R\simeq\nu^{-d}R$，其中 $d$ 为平移周期。基本代数上 $\nu$ 保持普通维数，故该链的维数有界。同理有限个三角间的圈在首尾相差 $\phi$ 时也成立。

(2) 只消去夹在两支箭中间的复合。它本身未推出 $ar=0$ 或 $r(\phi b)=0$，也未推出该管为 (B)。尤其不能将 (1) 擅自用于不在 $\mathcal W$ 的测试源或靶。


# 每个根基直和重数都是一支固定稳定箭的秩

2026 年 12 月 28 日。$A$ 为代数闭域上有限维基本自入射代数，去掉半单块。$S$ 是普通单模各一份之和，$\mathcal T=\underline{\operatorname{mod}}A$，$H$ 表示稳定 Hom，$\mathbb S$ 是稳定 Serre 函子。$M$ 总取无投射项的普通代表，$J=\operatorname{rad} A$。置
\[
   \mathcal D=\operatorname{ind}\operatorname{Fac} J,\qquad
   \mathcal D_0=\mathcal D\setminus\{\Omega S_i\},\qquad
   x(M)=\big([\operatorname{top}M],\,\langle MJ\rangle_\oplus\big).
\]
假设 $\mathcal D$ 有限。对 tame 自入射这由 [Chen–Chen–Wen–Xia，Proposition 5.2、Remark 5.3，第 24–26 页](https://arxiv.org/pdf/2611.41684#page=24) 及对偶给出。原文要求逐维平移非齐次有限，tame 蕴含该条件。全文均采用右模。

**定理。** 对每个 $Y\in\mathcal D_0$ 存在一支固定稳定箭 $f_Y$，对每个约化 $M$ 均有
\[
                  [MJ:Y]_\oplus=\operatorname{rk}H(M,f_Y).
                                                                    \tag{1}
\]
因此 $x(M)$ 每个坐标各是一支稳定箭的秩，不需先取若干秩的带号差。普通组成重数的每一坐标及普通总长度也各是一支稳定箭的秩。箭的选择依赖单模系，改变系统后不预设这些秩仍相同。

## 1　从普通根基到稳定子空间

$\mathcal D$ 不含投射，因投射若为 $J^m$ 的商便分裂进入 $A^m$ 的根基。每个 $MJ$ 是 $P_M J$ 的商。若某 $\Omega S_i=P_iJ$ 嵌入 $MJ$，把其到 $P_i$ 的包含沿 $M$ 延拓。约化性保证像仍在 $P_iJ$，故原嵌入分裂于 $M$，不可能包含在根基内。因此 $MJ\in\operatorname{add}\mathcal D_0$。

对 $Z\in\mathcal D$ 定义协变函子
\[
   T_Z(M)=\{v\in H(Z,M):p v=0\text{ 对全部 }p\in H(M,S)\}.
\]
由 Serre 完美配对等价地
\[
    T_Z=\ker\left[H(Z,-)\longrightarrow
       \bigoplus_{\alpha}H(\mathbb S^{-1}S,-)\right],              \tag{2}
\]
$\alpha$ 取 $H(\mathbb S^{-1}S,Z)$ 的一组基。这是对整个范畴的固定矩阵。因为约化源到单模的普通箭没有非零的过投射箭，$T_Z(M)$ 恰是 $\operatorname{Hom}_A(Z,MJ)$ 在 $H(Z,M)$ 中的像。

对 $Y\in\mathcal D_0$，用 $\rho$ 遍历 $Y\to Z$ 的范畴根基的一组基，作
\[
         L_Y(M)=T_Y(M)\Big/
                     \sum_{Z\in\mathcal D,\rho} T_Z(M)\rho .         \tag{3}
\]
可在普通根基中取基再投到稳定范畴。分母为普通 $\operatorname{rad}(Y,MJ)$ 的像，因 $MJ$ 由清单各项直和组成。分子对应的普通 Hom 投到稳定 Hom 的核亦在此根基中。确实若一支 $Y\to MJ$ 接入 $M$ 后经过投射 $P$，则 $Y\to P$ 的像落在 $PJ$ 内，$P\to M$ 把 $PJ$ 送到 $MJ$。所以原箭经 $PJ$ 分解，且 $Y$ 不是 $PJ$ 的任何不可分解项。这是 (3) 可以先模投射再取顶的关键。故
\[
              L_Y(M)=\operatorname{Hom}_A(Y,MJ)/
                               \operatorname{rad}(Y,MJ),\qquad
              \dim L_Y(M)=[MJ:Y]_\oplus .                          \tag{4}
\]

## 2　把这个子商写成单箭像

三角范畴有弱核和弱余核，有限表示协变函子构成阿贝尔范畴。由 (2)(3) 的有限性，$L_Y$ 有有限表示。写作 $H(V,-)\to H(U,-)\to L_Y\to0$，将给定 $U\to V$ 补成三角 $W\xrightarrow{g_Y}U\to V\to\Sigma W$。长正合列给
\[
           L_Y(M)\simeq\operatorname{im}H(g_Y,M).
\]
Serre 对偶后取 $f_Y=\mathbb S g_Y$ 即为 (1)。也可用这个构造避免对分子和分母分别选择基随 $M$ 变化的问题。

顶重数为 $h(M,S_i)$。因此普通组成重数
\[
      [M:S_i]=h(M,S_i)+\sum_{Y\in\mathcal D_0}
                                  [Y:S_i]\operatorname{rk}H(M,f_Y)
\]
由非负整系数相加，取相应直和箭即可。普通总长度同理。

## 3　相对使用和边界

给定一套实际对端单模的原像，$\mathcal D$ 在原端的描述为所有存在 $W\to Z$ 使 $H(Z,S)\to H(W,S)$ 单的不可分解 $Z$，其中 $W$ 取该系统合痕的有限直和，$S$ 用这一系统的和。因为这一条件在实际端恰是普通满射的顶判据。约化 $W$ 作为源使稳定到单模的箭等于普通箭。剔除稳定孤立块后，把 (2)(3) 直接用于该套系统，得到对端各根基重数，不要求稳定等价 $k$ 线性。取所有 $\alpha,\rho$ 的共同核与共同像和给出的子群本身是加性不变量，维数用端环长度或将箭的像搬回原端读出。

(1) 加强了第 125 稿的整恢复结论，提供另一证明。它不意味着两套单模系给出同样多的不同 $f_Y$，也没有证明一般时单模的数目就是独立秩函数数目。其直接用途是对任意箭秩的一步差界可逐坐标施于 $x$，并且给选管方向的比例性一个不经幺模消元的判据。

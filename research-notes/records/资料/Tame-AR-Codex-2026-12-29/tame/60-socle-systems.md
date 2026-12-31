# 去单底同构下稳定单模型系统的转移

2026 年 12 月 28 日。这个结果用于消去任意特征的单底修正。它本身不要求 tame、周期性、对称性或分次。未假设去单底同构诱导普通稳定等价。

## 1. 定理

设 $B,C$ 是代数闭域上有限维基本自入射代数，无半单块。已给定同构
\[
                    R=B/\operatorname{soc}B=C/\operatorname{soc}C ,
\]
使两边顶点标号一致，并假设投射顶到单底的置换 $\pi$ 相同。对右模，记 $P_i^B/\operatorname{rad}P_i^B=S_i$，
$\operatorname{soc}P_i^B=S_{\pi i}$，$C$ 同理。对单底任意采用相容幂等元的提升。

**结论。** 将约化模都视为 $R$ 模，则以下各项成立。

1. 若 $X$ 在固定维数向量的 $R$ 模簇内有开轨道，则 $\Omega_B X\simeq\Omega_C X$ 且 $\Omega_B^{-1}X\simeq\Omega_C^{-1}X$，同构均为实际 $R$ 模同构。对任意 $R$ 模 $Y$，两边的 $h(X,Y),h(Y,X)$ 以及相应的经投射分解维数各自相等。
2. 两边的稳定单模型系统是**同一批约化模族**。每个系统的全部整数移位对象、相对组成重数、各次扩张维数和 Nakayama 置换都保持。特别，只有一端的系统已由普通稳定等价实现时，另一端仍有该系统。
3. 在匹配置换的前提下，一端若已证明任意稳定单模型系统等数，另一端立即等数。这给原问题新增一类可直接转移的情形。

不能从本定理推出两边的任意稳定 Hom 同时相同，亦未构造稳定态射间的函子。匹配置换是本证明的输入。根基平方零时去单底只看见半单商，不能从它直接读出置换。

## 2. 同一个开轨道的两个核

无投射直和项等价于被单底理想消去。因为若从某个 $P_i$ 出发的箭在单底非零，这支箭必单，且由自入射性分裂。因而 $R$ 模就是共同的约化模类。

固定 $X$。写 $t=\operatorname{top}X$，$L=\operatorname{rad}X$。以 $t$ 为顶的三份投射记 $P^B,P^C,P^R$。取 $P^R\to X$ 的投射盖，沿两商拉回得到 $P^B\to X,P^C\to X$ 的投射盖。置
\[
        W_B=\operatorname{rad}P^B,\qquad W_C=\operatorname{rad}P^C .
\]
首先 $W_B\simeq W_C$ 为 $R$ 模。逐个顶点，
\[
          \operatorname{rad}P_i^B\simeq D_k(R e_{\pi i})
                                    \simeq\operatorname{rad}P_i^C .
\]
确实 $P_i^B$ 是 $D_k(B e_{\pi i})$，其根基为左投射模去单底之对偶。自入射基本代数的左右单底理想相同，例如用 Frobenius 泛函和 Nakayama 自同构保持根基即得。因而
$W_B/\operatorname{soc}W_B=\operatorname{rad}P^R=W_C/\operatorname{soc}W_C$
分别有自然识别。**没有要求所选 $W_B\simeq W_C$ 在这两个商上诱导恒等。**

其次，任意 $W_B\to L$ 的箭都杀掉投射单底。若某个 $\operatorname{rad}P_i^B$ 在底非零，就单入 $L\subset X$。将其逆向包含到 $P_i^B$ 的箭从这个子模延拓到 $X$。所得像在 $\operatorname{rad}P_i^B$ 内，否则满到投射，违反约化性。故原单入在 $X$ 中分裂，直和项却在根基内，不可能。$C$ 同理。因此
\[
 \operatorname{Hom}_R(W_B,L)
       \ \simeq\ \operatorname{Hom}_R(\operatorname{rad}P^R,L)
       \ \simeq\ \operatorname{Hom}_R(W_C,L) .                        \tag{1}
\]

记投射盖在根基上的限制为 $g:\operatorname{rad}P^R\twoheadrightarrow L$。它在 (1) 的中间空间内有开轨道，群是 $\operatorname{Aut}_R(P^R)\times\operatorname{Aut}_R L$。证明如下。在所有满射组成的开集中把 $a$ 送到 $P^R/\ker a$。商空间逐顶点选非零子式给局部正则坐标，所以得到模同构于 $X$ 的条件是开条件。两商同构时，投射盖提升同构给 $P^R$ 的自同构，限制到根基后诱导 $L$ 的换基，因此正是一个轨道。$L=0$ 时该空间为零，结论照常。

对 $B$ 的根基限制 $g_B$，这个开轨道仍包含于 $\operatorname{Aut}_R W_B\times\operatorname{Aut}_R L$ 的轨道。理由是 $P^R$ 上的自同构可提升到 $P^B$，按投射性提升后在顶可逆，故整体可逆，限制后即得。$C$ 端完全同理。于是 $g_B,g_C$ 在各自的 $W$ 上都有开轨道。现在任取 $R$ 同构 $W_B\simeq W_C$，这两条箭便在**同一个**线性空间内、对同一个群均为开轨道。线性空间不可约，它们同轨。取核得
\[
                    \Omega_B X=\ker g_B\simeq\ker g_C=\Omega_C X .
\]
左模上对 $D_kX$ 作同一证明（对偶在表示簇上保持开性），得到逆 syzygy 结论。

## 3. 稳定 Hom 与抽层

对任意 $R$ 模 $Y$，
\[
 p_B(Y,X)=\dim\operatorname{Hom}_B(Y,P^B)
                 -\dim\operatorname{Hom}_R(Y,\Omega_B X).
\]
前项由 $t$ 和 $\pi$ 及 $Y$ 的顶点维数给出，因为 $P_i^B$ 为底标号 $\pi i$ 的内射。后项由 §2 保持。因此 $p_C(Y,X)$ 同值。取对偶给 $p_B(X,Y)=p_C(X,Y)$。普通 Hom 本来就是 $R$ 上的 Hom，故稳定维数也相等。

令 $X=(X_1,\ldots,X_m)$ 现在为 $B$ 的稳定单模型系统。由[第 26 稿 §1](26-open-labels.md)，其每项在 $R$ 模簇内有开轨道。由前段，$X$ 在 $C$ 上仍稳定正交，且任一非零约化 $Y$ 都有某个 $h_C(X_i,Y)>0$。还需核查生成，单靠检测尚不够。

按[第 24 稿 §2](24-nakayama-positivity.md)取
\[
       \Phi(Y)=(d_R(Y),\, (p(X_i,Y))_i)^t,\qquad
       M=(\Phi(P_a),\Phi(X_i)) .
\]
这里 $d_R$ 在投射输入上直接用普通顶点维数列。两端投射维数列相同，$p(X_i,P_a)=\dim\operatorname{Hom}(X_i,P_a)$ 由 $\pi$ 确定。故两端的 $M$ 相同，在任意约化模上的 $\Phi$ 也相同。$M$ 在 $B$ 端已有整数逆，因此 $M^{-1}\Phi(Y)$ 的后 $m$ 个坐标 $d(Y)$ 在 $C$ 端非负，且只在稳定零对象上同时为零。这一步只用了列生成，未用 tame 正性。

在 $C$ 中取任一非零稳定箭 $X_i\to Y$ 补三角，第三项取约化代表 $Y'$。该箭在所有 $\mathcal T_C(X_j,-)$ 上单。短列的经投射分解核公式在 $C$ 内给
$d(Y)=e_i+d(Y')$，即使尚未证明生成也成立。故其坐标和逐步降一，有限步必到零。这证明 $X$ 是 $C$ 的稳定单模型系统。交换两端得逆结论。

$B$ 上的每个整数移位族仍是系统，逐个应用 §2 得到全部移位对象相同。稳定 Hom 维数结论于是给各阶扩张维数。两侧 Nakayama 都置换系统，且 $h(X_i,\Omega X_j)=\delta_{\nu i,j}$，故置换也相同。

## 4. 应用边界

本证明允许同时在若干不同的顶点改变单底项，甚至不需要给出变形参数族。特别在特征二，某些固定环的单底项无法在代数内换箭消除，只要另一个自入射实现具有同一去底商和同一顶到底置换，就能把本稿的系统转过去。相对判别配对和各层 $p(X_i,-)$ 无损保留。若需一次扩张的**实际乘法**，须在新端重新证明所需的秩，不能由本稿直接传递。

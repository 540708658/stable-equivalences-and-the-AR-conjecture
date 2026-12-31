# 删去无内箭的轨道后，从角恢复分次及平移平方的严格二择

项目 2，2026 年 12 月 28 日。参考 tame [第 84 稿](../../tame/84-corner-period.md)和[第 86 稿](../../tame/86-corner-growth.md)中诱导到余诱导的自然箭。本稿新步骤为恢复乘法及其分次、用普通二次扩张精确计算外点的稳定自箭、在无二次关系时识别提升失败所强迫的周期。研究证明，待独立审读。

## 1　结论

取代数闭域上的基本有限维自入射代数 $A$，无半单块，右模。约定 $\operatorname{soc}e_iA=S_{\pi i}$，故 $\nu S_i=S_{\pi^{-1}i}$。取非空真顶点集 $O$，对 $\pi$ 封闭，写 $f=\sum_{i\in O}e_i,\ e=1-f$。假设
\[
      \operatorname{Ext}^1_A(S_i,S_j)=0\qquad(i,j\in O).               \tag{1}
\]
这包含禁止自环，等价于 $A/AeA=k^O$。设
\[
       D=eAe,\qquad W_i=e_iAe\quad(i\in O),\qquad W=\bigoplus W_i .
\]
$D$ 仍自入射，无半单块。说代数有共同正单底次数，指有整数分次，顶点为零次，全部不可分解投射单底集中于同一严格正次数，其他次数不限。

**定理 A。** 给 $D$ 一个共同正单底次数为 $d$ 的分次。若每个 $W_i$ 可对该分次赋度，则存在同顶点自入射代数 $A_0$，其去底商和顶到底置换分别与 $A$ 相同，并有共同正单底次数 $d$。若 $A$ tame，则任意 sms 与普通单模等数，同一代数内部的 Nakayama 循环型也相同。与任意自入射代数普通加性稳定等价时，非投射单模等数。跨等价的循环型比较先删掉稳定孤立部分。

**定理 B。** 对任意 (1) 有
\[
       \boxed{\quad
        h_D(W_i,W_{\pi^{-1}j})
           =[j=\pi i]+\dim\operatorname{Ext}^2_A(S_i,S_j) .\quad}    \tag{2}
\]
$h_D$ 为稳定 Hom 维数。特别地，若只知道 $\operatorname{Ext}^2_A(S_i,S_{\pi i})=0$ 对 $i\in O$ 成立，则 $W_i$ 都是稳定砖。此时定理 A 在可赋度的情形可直接给出**原代数 $A$** 的分次，并保留 $D$ 上给定的分次。

若再有
\[
             \operatorname{Ext}^2_A(S_i,S_j)=0\qquad(i,j\in O),     \tag{3}
\]
则
\[
  \boxed{\quad \tau_D W_i\simeq W_i\quad\Longleftrightarrow\quad
                              \tau_A^2 S_i\simeq S_i .\quad}          \tag{4}
\]
尤其 $A$ tame、(1)(3) 成立、且 $O$ 中**每个** $S_i$ 均不被 $\tau_A^2$ 固定时，$A$ 有共同正单底次数当且仅当 $D$ 有。可以逐层使用，不要求全代数有某个周期。若 $O$ 为单一置换轨道，则提升受阻迫使该整个轨道被 $\tau_A^2$ 逐个固定。此处没有根据单模上的周期推定其他对象的周期。

更一般地在 (1) 下，若 $D$ 如定理 A、$A$ tame 且计数失败，则至少一个 $W_i$ 有被 $\tau_D$ 固定的不可分解项。若只要求 (1)，不能跳过“不可分解项”三字。

## 2　共同去底商在角上怎样写出

选 $D$ 上齐次次数 $d$ 的 Frobenius 泛函 $\ell$，只在 $e_vDe_{\pi v}$ 上取值。这里指 $\ell$ 消去次数非 $d$ 的向量。每个单底值非零已足够非退化。记 $\sigma$ 为相应自同构，$\ell(ab)=\ell(b\sigma a)$，它保次且 $\sigma e_v=e_{\pi v}$。即使没有给定分次，也可用不要求齐次的泛函。这样的泛函能在 $A$ 上延拓为 Frobenius 泛函，令其在 $fAf$ 的各单底非零且仍只用对应端点即得。其自同构限制到 $D$ 就是 $\sigma$。角自入射由 $e_v A e$ 的任一非零向量可沿 $eAe$ 乘到原来的单底直接看出。原单底仍在根基中，故无半单块。各 $W_i$ 被 $\operatorname{soc}D$ 杀掉，无投射项，且由 (1) 及非半单性知不为零。

置 $V_j=\operatorname{Hom}_D(W_j,D)$，$p(W_j,W_i)$ 在本稿表示经 $D$ 投射分解的**箭空间**。左乘给出识别
\[
 eAe_j=V_j,\qquad
 A/\Big(\bigoplus_{i\in O}\operatorname{soc} e_iA\Big)
  \ \simeq\
 \begin{pmatrix}
       D & \bigoplus_j V_j\\
       W & k^O+p(W,W)
 \end{pmatrix}\subseteq\operatorname{End}_D(D\oplus W).               \tag{5}
\]
第一式用 $Ae_j=(Ae_j)$ 的乘法限制，或用 Frobenius 对偶。若 $x\in eAe_j$ 消去 $W_j$，则按 (1) 它消去整个 $e_j\operatorname{rad} A$。这会把 $x$ 放入起点在 $e$、终点在 $f$ 的单底，故为零。又 $\dim eAe_j=\dim W_j=\dim V_j$，第一等号用 Frobenius 对偶及置换 $\pi$ 对角块的作用。右下块的核同理恰是外点单底，像为标量和全部经投射分解的箭，因为各根基元素都经 $e$ 分解。普通复合就是矩阵乘法。最后再模掉 $D$ 的单底即为 $A/\operatorname{soc}A$。

在每一件 $W_i$ 上取分次，逐个不可分解直和项换度到最小次数零。由上述延拓的自同构，存在普通 $\sigma$ 半线性同构 $W_i\to W_{\pi i}$。因此也存在**保次**的 $\sigma$ 半线性同构
\[
            \gamma_i:W_i\longrightarrow W_{\pi i},\qquad
                      \gamma_i(xb)=\gamma_i(x)\sigma b.              \tag{6}
\]
理由是扭转不改最小次数，分次不可分解项忘次仍不可分解，普通同构的分次不可分解只差整体换度，见[次数和稿 §7](StAR-socle-determinant-2026-12-28.md)。逐项匹配即可，不要求绕轨复合是恒等。给 (5) 的 Hom 取齐次箭分次，经投射分解的子空间齐次，可通过把经 $D$ 的复合分解成各次来验证。

## 3　外点单底的完整乘法

在 (5) 上给每个 $i\in O$ 加一条次数 $d$ 的单底向量 $\omega_i:i\to\pi i$，被根基两侧消去。仅补如下乘积的 $\omega_i$ 系数
\[
\begin{split}
  x\in W_i,\ y\in V_{\pi i}:&\qquad \ell(y(\gamma_i x)),\\
  u\in p(W_j,W_i),\ v\in p(W_{\pi i},W_j):&
       \qquad \sum_a \ell\big(y_a(v(\gamma_i x_a))\big)
                          \qquad\big(u=\sum_a x_a y_a\big).
\end{split}                                                         \tag{7}
\]
$xy$ 作为右模箭表示 $w\mapsto x y(w)$。第二式是采用 $x_a\in W_i,\ y_a\in V_j$ 的任意表达。将 $v$ 也写为 $\sum_b z_b t_b$ 后，该系数还可写成
\[
                 \sum_b\ell\big(t_b(\gamma_i(u z_b))\big).
\]
这由 $\ell(ab)=\ell(b\sigma a)$ 和 (6) 直接得到，说明它只依赖 $u,v$。两式均只在次数和 $d$ 时取值。

**结合性。** 只需检验根基三元组在外点单底的系数。把 $u\in p$ 写成经 $D$ 的乘积，(7) 的两个写法使端点可依次拆开。具体地，起终点在 $i,\pi i$ 时，两个中间位置为角内、角内，需检验 $\ell(y\gamma_i(xb))=\ell(b\,y(\gamma_i x))$，即 (6) 和 Frobenius 公式。若中间位置为角内、角外，则正是 (7) 的第一种展开，反过来为第二种展开。若两处都在角外，把第一项写成 $\sum x_a y_a$，两边均为 $\sum\ell(y_a(v w\gamma_i x_a))$，其中 $v,w$ 是后两项。其余系数由 (5) 负责。

**自入射性。** 角内的任一非零元素仍可接到本点单底。对角内到角外的非零 $y\in V_j$，先接 $W_j$ 使像非零，再接到单底。外点出发的 $x\in W_i$ 与 $V_{\pi i}$ 在 (7) 中非退化，因 $\ell\circ-$ 识别 $\operatorname{Hom}_D(W_{\pi i},D)$ 与向量空间对偶。若乘积在 (5) 还有一个 $p$ 分量，不能由单底系数非零直接判定已到单底。可按下述方式处理。给新代数定义泛函，在 $D$ 为 $\ell$、在外点单底为一，其余块为零。除去顶点及外点单底相配的部分，$W,V$ 两方向和 $D$ 块均非退化。对非零 $u\in p(W_j,W_i)$，取 $z\in W_j$ 使 $uz\ne0$，再取 $t\in V_{\pi i}$ 使 $\ell(t(\gamma_i(uz)))\ne0$，由第二种展开得与 $zt$ 配对非零。故泛函非退化。根基模去新加单底为 (5) 的根基，且新加单底被两边根基杀掉。每个投射的底于是正是所规定的简单模，得到 $A_0$。由 (5) 去底商相同。应用[去底商开轨道稿](StAR-socle-open-2026-12-28.md)和 tame [第 24–26 稿](../../tame/26-open-labels.md)得定理 A 的计数结论。


## 4　何时在原乘法上能直接赋度

若每个 $W_i$ 的稳定端环为 $k$，则 $A_0$ 可取与 $A$ 同构，且同构在 $D$ 上恒等。事实上 §2 的原延拓给出半线性同构 $\gamma_i^0$。选原外点单底向量使泛函值一，并在 $f(\operatorname{rad}A) f$ 上取 (5) 中 $p$ 块的线性提升，要求泛函在提升上为零。由原来的 Frobenius 等式和结合律，原乘法的单底系数就是 (7) 中用 $\gamma_i^0$ 得到的值。

逐个调整 (6) 的非零标量，使 $\gamma_i-\gamma_i^0$ 在扭转后的模之间经投射分解。两支的比是普通自同构，其稳定类是非零标量，故可如此选。将差写成
\[
             (\gamma_i-\gamma_i^0)(x)=\sum_a z_a\sigma(v_a x),
                \qquad z_a\in W_{\pi i},\ v_a\in V_i .
\]
则 (7) 第一式中新旧系数之差为
\[
            \sum_a \ell\big((v_a x)(y z_a)\big)
                   =\psi_i(xy),\qquad
       \psi_i(u)=\sum_a\ell\big(v_a(u z_a)\big).
\]
第二式中同理为 $\psi_i(uv)$。故只需把原来 $p(W_{\pi i},W_i)$ 中向量 $u$ 的提升送到新代数的 $u+\psi_i(u)\omega_i$，其他分块恒等，即给同构。这里新旧次序取 $\gamma_i$ 为新，提升向量的式子由对一对根基元素的乘积核对得到。

## 5　从外点二次扩张恢复限制的稳定 Hom

记
\[
 F(Y)=Y\otimes_D eA,\qquad I(Y)=\operatorname{Hom}_D(Ae,Y),\qquad
 K(Y)=\operatorname{im}\{F(Y)\xrightarrow{\eta_Y}I(Y)\},
 \quad L(Y)=\ker\eta_Y
\]
其中 $\eta_Y(y\otimes b)(w)=ybw$。$L(Y)$ 是被 $e$ 消掉的最大子模，$K(Y)$ 既由 $e$ 生成又没有支撑在 $O$ 上的非零子模。由 (5) 及投射的 Nakayama 对偶
\[
 (L(Y)e_j)^*\simeq\mathcal T_D(Y,W_{\pi^{-1}j}),\qquad
        (I(Y)/K(Y))e_j\simeq\mathcal T_D(W_j,Y) \quad(j\in O).       \tag{8}
\]
第二式即模掉经 $D$ 分解的箭。第一式对偶化 $Y\otimes_D eAe_j\to\operatorname{Hom}_D(W_j,Y)$，对偶源为 $\operatorname{Hom}_D(Y,D_k(eAe_j))$，$D_k(eAe_j)=W_{\pi^{-1}j}$。对偶像是经 $D_k D$ 分解的箭，因为 $eAe_j=\operatorname{Hom}_D(W_j,D)$，从 $D_k D$ 到 $D_k(eAe_j)$ 的所有箭均对应左模箭 $eAe_j\to D$，由有限生成投射 $eA$ 在原代数上的内射性延拓后均为右乘 $w\in W_j$。也可直接用交换左右后的 (5)。详见 tame [第 84 稿 (3)](../../tame/84-corner-period.md)。

有满射
\[
                     F(W_i)\longrightarrow e_i\operatorname{rad}A
\]
由乘法给出，满性用到 (1)。其核 $N_i$ 由外点单模组成，且
\[
          0\to N_i\to L(W_i)\to S_{\pi i}\to0.                       \tag{9}
\]
确实 $\operatorname{rad}P_i$ 中被 $e$ 消掉的最大子模就是单底，因为被 $e$ 消掉的模都半单；该单底的完整原像也被 $e$ 消掉。令 $Q\to W_i$ 为 $D$ 投射盖，$F(Q)\to F(W_i)$ 为 $A$ 投射盖，合成到 $\operatorname{rad}P_i$ 仍是投射盖。理由是生成全在角内，角内顶可由到单模的伴随计算。对每个 $Y$，有
\[
       \Omega_A F(Y)=K(\Omega_DY),\qquad
                  \Omega_A K(Y)=I(\Omega_DY).                       \tag{10}
\]
第一式沿投射盖取像，因为 $F(Q)$ 没有被 $e$ 消去的非零子模。第二式对 $D$ 的投射盖列用 $I$ 的左正合性和 $F(Q)=I(Q)$。这里 $F(Q)\to K(Y)$ 同样为投射盖。于是
\[
              0\to K(\Omega_D W_i)\to\Omega_A^2 S_i\to N_i\to0 .
\]
左项由角内顶生成，所以 $\Omega_A^2 S_i$ 在 $O$ 上的顶恰为 $N_i$，重数即普通二次扩张数。代入 (9)(8) 得 (2)。此处 (2) 的转置和 $\pi^{-1}$ 位置均按右模约定。

## 6　平移平方的识别

设 (3) 也成立。则 $N_i=0$ 且 $W_i$ 全体稳定正交。$P_j\to I(W_j)$ 由乘法给出，核为外点单底。其像在 $I(W_j)/K(W_j)$ 中正好给出普通恒等的稳定类，故由 (2)(8) 得
\[
               I(W_j)=P_j/\operatorname{soc}P_j=\Sigma_A S_{\pi j}.
\]
现在 (10) 给
\[
    \Omega_A S_i=F(W_i),\quad
    \Omega_A^2 S_i=K(\Omega_DW_i),\quad
    \Omega_A^3 S_i=I(\Omega_D^2 W_i).                                 \tag{11}
\]
$\nu_D W_i=W_{\pi^{-1}i}$ 由 (6) 的普通模版本。故 $\tau_D W_i=W_i$ 时，$\Omega_D^2 W_i=W_{\pi i}$，代入得 $\Omega_A^3 S_i=\Sigma_A S_{\pi^2 i}$，即 $\tau_A^2 S_i=S_i$。反向由此等式及 (11) 限制到 $e$ 立得。这里所有稳定同构在比较相应约化项时也是普通同构。还可直接读出
\[
  \dim\operatorname{Ext}^3_A(S_i,S_j)
             =h_D(W_j,\Omega_D^2 W_i)\qquad(i,j\in O),                \tag{12}
\]
因为 $I(Y)/K(Y)$ 给 $I(Y)$ 的全部外点顶。尤其 $j=\pi i$ 时右边为 $\dim\operatorname{Ext}^1_D(W_i,W_i)$。

## 7　非齐次限制项自动赋度

$D$ tame 或表示有限，这也由 $F$ 保持不可分解及同构反射、再按角上维数分层从 $A$ 的一参数族取回得到，见 tame [第 84 稿 §1](../../tame/84-corner-period.md)。对给定 $D$ 分次，让 $k^\times$ 按次数缩放代数，作用于固定维数的模。若不可分解 $Y$ 满足 $\tau_D Y\not\simeq Y$，其轨道有限，因每个固定维数只有有限个非齐次不可分解同构类，见 [Crawley–Boevey 的逐维齐次性定理，在 Chen 等文首的引用](https://arxiv.org/pdf/2611.41684#page=2)。$k^\times$ 为可除交换群，有限轨道上作用平凡。

这就给整数分次。取阶 $l$ 足够大且与特征互素的单位根 $\zeta$，取可逆线性变换 $g$ 使 $g(yb)=\zeta^a g(y)b$ 对所有 $b\in D_a$ 成立。$g$ 的广义特征空间按乘 $\zeta^a$ 转移，不可分解性使全部特征值在一条 $\langle\zeta\rangle$ 轨道中。非空位置数至多 $\dim Y$。令 $l$ 大于 $(2\max\{|a|:D_a\ne0\}+2)(\dim Y+1)$，沿圆周在足够长的空段中切开。非零作用不会越过切口，遂给整数分次。整个论证不要求特征零。

由 (4) 即得 §1 的逐层结论。反向将共同单底次数限制到 $\pi$ 稳定角即可。只有一个不可分解项时，提升真正失败必有该项齐次，但齐次本身不蕴涵失败。若在连续取角后只获得了另一个同去底商的分次完成，下一步不得把它当成原角，除非另证限制模及角乘法的相容性。§4 在稳定砖条件下消除了这一迭代障碍。


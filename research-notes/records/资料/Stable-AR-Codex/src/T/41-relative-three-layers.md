# 任意稳定正交族的三层参数界

2026 年 12 月 28 日。把[交叉复核稿 §2](40-cross-review.md)中用到的三层估计移到已知端。不假设正交族来自另一个模范畴，甚至不要求它生成或由 Nakayama 函子置换。

## 1. 定理

$A$ 是代数闭域 $k$ 上有限维 tame 自入射代数，$\mathcal T=\underline{\operatorname{mod}}A$。取有限族 $X_1,\ldots,X_m$ 满足
\[
              \dim_k\mathcal T(X_i,X_j)=\delta_{ij}.
\]
把 $\mathcal S=\operatorname{add}X$ 看成 $m$ 份有限维向量空间的积。用 $\Omega$ 表示合痕，令
\[
 E(Y,Z)=\mathcal T(\Omega Y,Z),\quad
 Q_{ij}=\dim E(X_i,X_j),\quad
 D_{ij}^{(2)}=\operatorname{rk}\left(
 \bigoplus_l E(X_i,X_l)\otimes E(X_l,X_j)
              \longrightarrow\mathcal T(\Omega^2X_i,X_j)\right),
\]
其中乘积为 $(\alpha,\beta)\mapsto\beta\,\Omega\alpha$。

**三层参数界。** 令 $A_0,B_0,C_0\in\mathcal S$ 的重数列为 $a,b,c$。考虑
\[
 \mathcal V(a,b,c)=\{(\alpha,\beta)\in E(A_0,B_0)\times E(B_0,C_0)
                                     \mid \beta\Omega\alpha=0\}.
\]
存在仅依赖 $A,X$ 的常数 $K$，使
\[
 \dim\mathcal V(a,b,c)\le
    \|a\|^2+\|b\|^2+\|c\|^2+K(|a|_1+|b|_1+|c|_1).                    \tag{1}
\]
实际上对所有非负实列都有
\[
 \boxed{\quad a^tQb+b^tQc
       \le\|a\|^2+\|b\|^2+\|c\|^2+a^tD^{(2)}c .\quad}                \tag{2}
\]
此外 (1) 可用于任一选定方向上乘积自动为零的子空间。若 $\nu$ 置换标号且轨长相同，可在 (2) 中逐轨取常值后除以轨长。特别地，若有折叠四周期，最后一项可放宽为 $c^tQa$，其中 $Q$ 此时指折叠矩阵。

证明的关键是从三层表示构造一个大小线性的稳定对象。固定这个对象之后，三层表示在逐层换基下只有有限多个同构类。一般不能只取两次箭的像和相继商，因为从第二层新生成元到第三层深处的箭仍可带参数。下文给出保留这些箭的商空间。

## 2. 按两次作用的像重排

在 $\mathcal S$ 中说 $f\in E(U,V)$ 张满 $V$，是指在所有 $E(X_i,X_j)$ 的基下，各系数矩阵的像在相应重数空间中共同张满。等价地，对每个 $j$，线性映射 $\mathcal T(V,X_j)\to\mathcal T(\Omega U,X_j)$ 单射。记所有像的和为 $\operatorname{im}_1 f$，所有系数矩阵的共同核为 $\ker_1 f$，它们均在 $\mathcal S$ 中取。这个记号不指三角范畴中的核或像。

给定 $(\alpha,\beta)$，选取分裂
\[
 \begin{split}
       B_0&=B_1\oplus B_2,\qquad B_1=\operatorname{im}_1\alpha,\\
       C_0&=C_2\oplus C_1\oplus C_{\rm free},\\
       C_2&=\operatorname{im}_1(\beta|_{B_1}),\qquad
       C_2\oplus C_1=\operatorname{im}_1\beta .
 \end{split}
\]
限制源时省略 $\Omega$。$C_{\rm free}$ 只需记重数。写
\[
       T=A_0\oplus B_2,\qquad U=B_1\oplus C_1,\qquad V=C_2.
\]
用 $F\in E(T,U)$ 的两个对角块记录 $\alpha$ 和 $\beta_{B_2,C_1}$，用 $G\in E(U,V)$ 记录 $\beta_{B_1,C_2}$，在 $C_1$ 上为零。于是 $F,G$ 分别张满 $U,V$，且 $G\Omega F=0$。

置 $D=\ker_1G\subset U$，$T_0=\ker_1(\operatorname{pr}_{U/D} F)\subset T$。故 $C_1\subset D$，$B_2\subset T_0$，$F_0=F|_{T_0}$ 取值于 $D$。还需记录
\[
 \eta\in\frac{ E(T_0,V) }
 {G\,\Omega\mathcal S(T_0,U)+\mathcal S(D,V)F_0}.                    \tag{3}
\]
取代表 $H$ 在 $B_2$ 上为 $\beta_{B_2,C_2}$，在 $T_0\cap A_0$ 上为零。此时 $T_0=(T_0\cap A_0)\oplus B_2$。

给 $A_0$ 标零次，$B_1,B_2$ 一次，$C_1,C_2$ 二次，$F,G,H$ 的系数矩阵都升一次。由这些**带次数**的资料及 $C_{\rm free}$ 可恢复原表示到逐层换基。确实，次数直接分出上述各块。改变 (3) 中的代表时只需取一次分量。第一种改动从 $B_2$ 向 $B_1$ 换基，第二种从 $C_1$ 向 $C_2$ 换基，均为块三角可逆变换，别的箭块不变。若 $H$ 在 $A_0\cap T_0$ 上为零，这两类次数相容的变换也不改变该零块。

## 3. 两个锥对象恢复忘次资料

在 $\mathcal T$ 中作三角
\[
        \Omega U\xrightarrow{G}V\xrightarrow j R\xrightarrow r U .
\]
则 $r$ 是 $R$ 到 $\mathcal S$ 的极小左逼近。具体地，对每个 $X_i$，复合 $r$ 给出同构
\[
               \mathcal T(U,X_i)\ \xrightarrow{\sim}\ \mathcal T(R,X_i).
                                                                         \tag{4}
\]
长正合列中右侧的满性来自 $G$ 张满 $V$。若 $\lambda:U\to X_i$ 在左侧的核中，则 $\Omega\lambda$ 经 $G$ 分解。故 $\Omega(\lambda F)=0$，由 $F$ 张满 $U$ 得 $\lambda=0$。此处没有排除 $\Omega X_i$ 本身属于 $\mathcal S$ 的情形。

因 $D$ 在 $G$ 的共同核中，可取 $u:D\to R$ 使 $ru$ 为包含。又因 $G\Omega F=0$，可取提升 $f:\Omega T\to R$，满足
\[
                  rf=F,\qquad f|_{\Omega T_0}=u F_0+j H.             \tag{5}
\]
约定旋转三角时采用相容的符号，零乘积条件不受影响。第二式的右端已经是所需限制的一个提升，在 $T_0$ 的一个补上另选即可。再作三角
\[
        \Omega T\xrightarrow f R\longrightarrow M\xrightarrow p T.
\]

现在固定 $T$ 的重数及 $M$ 的同构类。由 (4) 和 $F$ 张满，$\mathcal T(R,X_i)\to\mathcal T(\Omega T,X_i)$ 单射。故 $\mathcal T(T,X_i)\to\mathcal T(M,X_i)$ 满射。所有这样的 $p$ 在 $\operatorname{Aut}(T)$ 下彼此等价，因为其各组坐标给出固定向量空间的同样多个生成元。即使有冗余生成元，这句话仍成立。于是三角公理恢复 $R,f$ 到同构。由 (4) 再恢复 $r,U$，进而恢复 $V,G,j$。故 $F=rf$，以及 $D,T_0,F_0$ 都被确定。

最后从 $f|_{\Omega T_0}-u F_0$ 提出经 $j$ 的分解。长正合列给出的不唯一性恰在 $G\Omega\mathcal S(T_0,U)$ 内，因为 $\mathcal T(\Omega T_0,\Omega U)=\mathcal S(T_0,U)$。而 $u$ 的改动通过 $j$，只多出 $\mathcal S(D,V)F_0$。这正是 (3)。故从 $M$ 恢复的是忘次的 $(T,U,V,F,G,\eta)$ 同构类。不同的提升或补的选择不要求产生同构的 $M$，证明只用从每个可能的 $M$ 反推的方向。

## 4. 忘次后为何只有有限多种提升

这里给出适用于 (3) 的细节，因为直接在普通分次模上引用有限性不足以处理那个商。

取上述资料为对象。态射为三支 $\mathcal S$ 中的箭 $(a_T,a_U,a_V)$，交换 $F,G$，并满足
\[
 a_V H-H'\Omega(a_T|_{T_0})\in
      G'\Omega\mathcal S(T_0,U')+\mathcal S(D,V')F_0.                \tag{6}
\]
交换 $F,G$ 自动把 $D,T_0$ 送到对应子空间。因而 (6) 与代表无关，态射按三支箭逐项复合仍满足 (6)。例如右乘前一态射时，用 $F'_0\Omega(a_T|_{T_0})=(a_U|_D)F_0$。左乘后一态射时用它交换 $G'$。三支均可逆的态射有逆。

这是 Hom 有限的加性范畴。幂等元按三组重数空间分裂，$F,G$ 随之分块。$D,T_0$ 及 (3) 中的关系子空间也对各源靶块分别分解。幂等元交换 $\eta$ 意味着两个交叉块在商中为零，故可取分块对角的代表。各直和项仍满足张满条件。因此幂等元分裂，有 Krull–Schmidt 性质。保次数的版本同样如此。这里允许任意有限整数次数支撑，以便使用整体平移。

两个带次数对象间的忘次态射可以分成齐次态射之和。$F,G,H$ 升一次，(6) 右边是齐次子空间，故每个分量确实仍是态射。若两个忘次对象同构，取一对互逆箭，限制到第一个对象的某个分次不可分解项。将恒等的零次部分写成经第二个对象各分次不可分解项、次数互反的复合之和。局部端环保证某项是单位，所以相应两个分次不可分解项只差整体平移。忘次后消去这两个同构项，归纳即可。限定全部次数在 $0,1,2$ 时，平移可能性有限。

因此给定 $M$ 以及有关重数时，原三层表示只有有限个逐层同构类。注意没有把忘次资料等同于任一长度三的普通代数模，也没有要求稳定 Hom 的普通代表可同时分次化。

## 5. 参数计数

令 $N=|a|_1+|b|_1+|c|_1$。两个三角可用通常模的推出实现。分别把 $G,f$ 的普通代表与固定嵌入 $\Omega U\hookrightarrow P(U),\ \Omega T\hookrightarrow P(T)$ 合并取余核，即可用总维数至多 $KN$ 的普通模表示 $M$。代表含投射项也无妨，常数只依赖有限的标号族及其投射盖。

给定 $a,b,c$，各分拆维数只有有限多种。原表示和普通 $M$ 之间的上述对应是可构造的。可逐一引入基变换、补空间、普通模结构矩阵、交织箭和取余核矩阵作为变量。固定标号间的稳定箭取一组普通代表。含变动模的稳定等式可写成差经有限个自由模分解的存在条件，所需自由模可取源的内射包再补自由，维数有统一上界。稳定同构用互逆到经投射分解来检验。因而消去辅助变量后仍为可构造集。也可以只使用实际推出得到的 $M$ 的普通同构类。

由 tame 性，维数至多 $KN$ 的普通模由有限个参数维数至多 $KN$ 的族覆盖。每个参数点上，§§2–4 给出有限多个逐层换基轨道。纤维维数估计给 (1)。另一方面，零矩阵是解，方程至多 $a^tD^{(2)}c$ 条，变量有 $a^tQb+b^tQc$ 个。把三组重数同乘正整数，除以其平方并取极限，得 (2)。有理稠密性给实数版本。

## 6. 范围

本稿给出三层及以下的维数必要条件。只用 $A$ 的 tame 性和 $\mathcal S$ 的稳定正交性。没有用稳定等价的线性，也没有假设相对族为任何代数的单模。四层的一般版本涉及三项乘积的相容提升，尚不能直接引用此证明。

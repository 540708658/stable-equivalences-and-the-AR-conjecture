# 根基和去底重数之间的共同关系向量

项目 2 · 2026 年 12 月 27 日。[两次取迹稿](StAR-tame-two-traces-2026-12-27.md)有 $2h\le d+\operatorname{rk}[K,U]$。本篇证明
\[
          \boxed{\quad
               2h\le \operatorname{rk}[K,U]+\operatorname{rk}[R,T].
                   \quad}                                           \tag{1}
\]
第二项是未匹配点上的底、顶重数矩阵的**并秩**，至多 $d$。§2 给出一个只用较小矩阵的进一步扣除。结论对每个系数域、每个 Nakayama 特征空间成立。§3 给出能同时解释两次迹计算的同一张配对矩阵。

## 1　同一个坐标

代数闭域上取基本自入射 $A$ 的右模，删半单块。$X$ 只需满足正交和补投射项后普通滤过两个条件，无需实现另一端。用对偶 $D_k$ 过到左模时两条件仍成立。矩阵列只取 $h$ 个非单标号。令 $D,T,R$ 依次为 $X_i$ 的普通组成、顶、底重数列，行保留全部 $n$ 个顶点。$R,T$ 在已匹配点的行均零。$\Pi$ 是 $\nu$ 在单模上的置换矩阵，$C$ 的列取投射盖的普通组成，故 $C^\mathsf T=C\Pi$。

如两次取迹稿，$\mathcal D=\operatorname{ind}\operatorname{Fac} J_A$，$\mathcal D_0$ 删去 $W_v=\Omega S_v$。取 $\mathcal D_0$ 上的分裂重数矩阵
\[
        U_i=X_iJ,\quad K_i=\operatorname{tr}_{\mathcal D}\Omega X_i,
  \qquad U=(\langle U_i\rangle)_i,\quad K=(\langle K_i\rangle)_i.
\]
令 $\lambda_i$ 为 $\Omega X_i/K_i$ 的重数。对 $D_k X_i$ 在反代数上做同一操作，所得商的重数记 $\mu_i$，按相同顶点编号。令 $N$ 是两次取迹稿 (1) 在 $\Omega X$ 上的一次扩张矩阵，$N'$ 是在 $\Omega_{A^{\rm op}}D_kX$ 上的版本，均取非单原标号的主子阵。定义整矩阵
\[
      P=(I-N^\mathsf T)^{-1}R^\mathsf T,\qquad
      Q=(I-(N')^\mathsf T)^{-1}T^\mathsf T .                        \tag{2}
\]
二者非负。先只需单三角性，由两次取迹稿 §1 的高度证明。这里的 $P,Q$ 不表示投射对象。

**命题。** 若 $Ka=Ub$，则令
\[
                   v=D(a+b)-CTa,
\]
必有
\[
       a=Pv,\qquad b=Qv,\qquad
       v=Tb-\lambda a=Ra-\mu b,\qquad \Pi^{-1}Ta=Rb .              \tag{3}
\]

**证明。** $K_i$ 的底为 $P(X_i)$ 的底，因为 $\Omega X_i$ 含后者且迹包含全部单模子模。$U_i$ 的底为 $X_i$ 的底。于是有最后一个等式。比较普通组成向量有
\[
                  CTa-Da-\lambda a=Db-Tb .
\]
将稳定 Hom 测试的行用 $\nu X_j=X_{\rho j}$ 重排为 $H_{jZ}=h_A(X_{\rho^{-1}j},Z)$。于是 $HW=R^\mathsf T$，由两次取迹稿 (2) 有
\[
        HU=R^\mathsf TT,\qquad HK=I-N^\mathsf T+R^\mathsf T\lambda .
\]
代入关系得 $a=P(Tb-\lambda a)$。

用 $H_V=(\Sigma V)/\operatorname{soc}(\Sigma V)$，对 $\mathcal D_0$ 的每个 $V$ 作 $V\mapsto D_k H_V$。按[tame 第 28 稿 (1)–(3)](../../tame/28-trace-bijection.md)，这一逐项双射恰把 $K$ 变为左端的 $U^{\rm op}$，把 $U$ 变为左端的 $K^{\rm op}$。第一件用 $H_{K_i}=X_i/\operatorname{soc}X_i$。第二件也可直接用对偶变换两次等于原变换，因 $D_k(\Sigma V)=\Omega^{\rm op}D_kV$ 且去底对偶为根基。因此反向关系是 $K^{\rm op}b=U^{\rm op}a$，上段给
\[
 b=Q(Ra-\mu b),\qquad Ra-\mu b=D(a+b)-C^\mathsf T Rb .
\]
由 $C^\mathsf TRb=C\Pi Rb=CTa$ 得两边的 $v$ 相同。证毕。

由 (3)，全部关系列 $(a,b)$ 都在 $\binom P Q$ 的像中。后者的秩等于 $[R,T]$ 的秩，遂得 (1)。实际加性等价时各矩阵等变，先去稳定孤立块即可。对各特征空间，(1) 中的 $h$ 换为该空间中非单标号维数，秩都取限制后的秩。即使 $\nu$ 在清单外没有有限阶，所用两组有限支撑仍然封闭。

## 2　可直接扣掉的项

令
\[
       \mathcal L=
       \begin{pmatrix}
       I-TQ+\lambda P\\
       I-RP+\mu Q\\
       \Pi^{-1}TP-RQ\\
       I-D(P+Q)+CTP
       \end{pmatrix}.
\]
则
\[
       \boxed{\quad
            2h\le\operatorname{rk}[K,U]+\dim\ker\mathcal L,\qquad
            \dim\ker\mathcal L\le\operatorname{rk}[R,T].\quad}         \tag{4}
\]
第一个不等式由 (3) 中 $v$ 对关系的单射给出。第二个用 $\ker\mathcal L$ 上 $\binom P Q$ 单射，第一块即足以排除其核。末两行只须知道普通重数、Cartan 与两张一次扩张矩阵。计算中即使不加入首两行也有这两条不等式。

若有实际另一端，$N,N'$ 是[合痕迹商稿 (3)](StAR-tame-trace-quotient-2026-12-27.md)的两个遗传商箭图在非单原标号上的限制。两者都在 tame 情形满足该稿 (5)。例如在实数上，若 $Ka=Ub,\ Ra=0$，则 $a^\mathsf T(I-N^\mathsf T)a=a^\mathsf T R^\mathsf Tv=0$，故 $a$ 在对应半正定二次型的根中。若限制箭图的每个分量均为有限型，则 $a=0$。对偶的 $Tb=0$ 同理。

(4) 不能取代对 $[K,U]$ 本身的控制。即使 $\mathcal L$ 单射，也只是迫使 $K,U$ 全部列一起独立。

## 3　普通投射分解与同一配对

对任意约化 $M,Z$，有**实际子空间等式**
\[
           [\operatorname{proj}](M,ZJ)
                 =[\operatorname{proj}](M/\operatorname{soc}M,Z).     \tag{5}
\]
两边看作 $\operatorname{Hom}(M,Z)$ 的子空间。从约化 $M$ 到投射的箭杀底，给出左到右。从右边取 $M/\operatorname{soc}M\to P\to Z$，把第一支沿 $M/\operatorname{soc}M\hookrightarrow I(M)/\operatorname{soc}I(M)$ 延拓。后一个模没有投射项，故延拓像落在 $PJ$。复合到 $Z$ 后落入 $ZJ$，从 $I(M)$ 预合成即给左边的投射分解。这个证明在一般代数上对 $[\mathcal P]$ 也成立，条件是两模相对约化且 $I(M)\in\mathcal P$。在自入射情形可迭代到 $ZJ^a$ 与 $M/\operatorname{soc}^a M$。

对 $\mathcal D_0$ 上两项 $V,Z$ 定义
\[
            \mathcal B(V,Z)=\dim\operatorname{Hom}_A(H_V,Z)
                                       -p_A(\Sigma V,Z).
\]
这是非负整矩阵。若 $M$ 无单模和投射直和项、$M/\operatorname{soc}M=H_V$，则 $p_A(M,Z)=p_A(\Sigma V,Z)$，因为两者都等于
\[
         \dim\operatorname{Hom}(Z,\nu I(V))
                         -\dim\operatorname{Hom}(Z,\nu V).
\]
此处用 $p(M,Z)=p(Z,\nu M)$，并用 $I(V)=P(M)$，$\operatorname{tr}_{\mathcal D}\Omega M=V$。同样可对直和取值。由 (5) 有
\[
      \mathcal B^{\rm op}(D_kH_Z,D_kH_V)=\mathcal B(V,Z).
\]
确实左边扣去的项等于 $p_A(H_V,\Omega H_Z)$，而 $(\Omega H_Z)J=Z$。

沿用 §1 重排的 $H$，令 $\mathsf P_\rho e_i=e_{\rho i}$。则
\[
 \begin{split}
    \mathsf P_\rho K^\mathsf T \mathcal B U &=R^\mathsf T T,\\
    \mathsf P_\rho K^\mathsf T \mathcal B K &=I-N^\mathsf T+R^\mathsf T\lambda,\\
    \mathsf P_\rho^{-1} U^\mathsf T \mathcal B^\mathsf T U
                                     &=I-(N')^\mathsf T+T^\mathsf T\mu .
 \end{split}                                                        \tag{6}
\]
前两式只要验 $X_j$ 到 $U_i,K_i$ 的一切箭都杀底。到 $U_i$ 的箭接入 $X_i$ 后稳定零。到 $K_i$ 的箭接入 $\Omega\operatorname{top}X_i$ 后，继续到 $U_i$ 为零，而后一箭在 $h_A(X_j,-)$ 上可逆，故接入后已稳定零。这就证明了普通箭全杀底。此时 $\mathcal B$ 的第一项数出全部普通 Hom，扣除项恰是普通投射分解。末式在反代数上应用第二式即可。这里没有假定 $\mathcal B$ 对称或非退化。

## 4　把界用在真实的二次合痕自等价上

用[四例稿 §1](StAR-tame-four-examples-2026-12-27.md)的 $AA,BB$，取 $X_i=\Omega^2 S_i$，右模箭矩阵为 $Q_0$。两底代数对称、周期四，故 $T=Q_0,\ R=Q_0^\mathsf T$。此处 $T_{vi}=\dim\operatorname{Ext}^2(S_i,S_v)=\dim\operatorname{Ext}^1(S_v,S_i)$，而底取自 $\Omega S_i$ 的投射盖。每一项的顶底均长二。

此时 $\Omega X_i=\Sigma S_i=P_i/\operatorname{soc}P_i$，迹只到根基。若有箭从投射根基满到该模，由于投射根基顶长二，不可能是同构。它杀单底，故像被 $\operatorname{soc}^2 A$ 消去，然而 $P_i/\operatorname{soc}P_i$ 不被消去。这里利用 $J\operatorname{soc}^2 A\subseteq\operatorname{soc}A$，可用两侧根基幂的零化子在对称代数上相同看出。该模顶为单，以上排除从迹达到顶，故 $\lambda=I$。任何从 $\Sigma S_i$ 经单顶到非单 $X_j$ 的箭都落在 $X_jJ$，因而稳定零。确实从 $P_i$ 提升到 $P(X_j)$ 后像落在根基，故杀掉 $P_i$ 的底，提升便下降到 $\Sigma S_i$。故 $N=0$。在对偶端 $D_kX_i\simeq\Omega_{\rm op}^2 D_kS_i$，故 $\mu=I,N'=0$。

[精确秩脚本](../../checks/other/StAR-tame-joint-check.py)仅用前三块。结果如下。
 
| 底图 | 系数域 | $\operatorname{rk} Q_0$ | $\operatorname{rk}[R,T]$ | $\dim\ker\mathcal L$ |
|---|---|---:|---:|---:|
| $AA$ | $\mathbb Q$ | 11 | 12 | 0 |
| $AA$ | $\mathbb F_2$ | 9 | 11 | 0 |
| $BB$ | $\mathbb Q$ | 10 | 10 | 0 |
| $BB$ | $\mathbb F_2$ | 8 | 9 | 0 |

因此模二时 (1) 比只用 $d$ 各多扣一点，(4) 进而说明即使在模二下每例的两组列也是一起独立的。三份覆盖取轨道和基时同样成立。理由是极小投射盖在忘次后仍极小，因根基齐次，合痕和余合痕以及顶底都可忘次。迹也如此，按次数拆分所有从投射根基来的箭即可。故对应的 $\Omega X$ 投下去是底端的 $\Sigma S$，迹商投下去为相应单模；$N,N'$ 消失由忘次后各次稳定 Hom 的直和分解得到。在上述覆盖中作用在顶点及清单上的轨长相同，故按轨道和的转置也对应。

这里特意固定一个真实等价来检验扣除项。它同时说明，不能把 $[K,U]$ 的并秩压到 $h$ 作为一般引理，实际例中并秩可达 $2h$。四例对未知等价的等数结论仍由三层上界及折叠签名给出。

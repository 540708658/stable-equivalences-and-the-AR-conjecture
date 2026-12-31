# 有限 weak SMS 与 socle 变形

2026 年 12 月 13 日。以下是项目内推导，采用有限维右模。这里不要求代数是 tame，也不要求两边的稳定范畴等价。底域 \(k\) 任意，第 5 节用稳定管恢复置换时另取代数闭域。代数均取基本自入射代数，去掉半单直因子。有限 weak SMS 指有限正交稳定砖组 \(\mathcal S\)，使每个非零稳定对象都向其中某项有非零稳定态射。稳定砖的端环允许是除环。SMS 要求由该族通过有限扩张生成稳定范畴。记 \(P_i=e_iA\)，用 \(\pi_A\) 表示由 \(\operatorname{soc}P_i\simeq S_{\pi_A i}\) 给定的置换。

## 1. 结论

设有代数同构 \(A/\operatorname{soc} A\simeq B/\operatorname{soc} B\)，把两个商都记为 \(C\)，并按此同构标记顶点。若 \(\pi_A=\pi_B\)，则在无投射项的普通代表上，\(A,B\) 有完全相同的有限 weak SMS，也有完全相同的 SMS。更确切地，若 \(X\) 是其中一端的有限 weak SMS 的一项，则
\[
 \Omega_A X\simeq\Omega_B X \quad\text{作为 }C\text{-模},
 \qquad
 \dim_k\underline{\operatorname{Hom}}_A(M,X)
 =
 \dim_k\underline{\operatorname{Hom}}_B(M,X)
 \quad(M\in\mathrm{mod}\,C).
\]
迭代后各整数次合冲、余合冲的同构类也相同。等式比较的是维数。本论证没有给出任意两个对象之间的态射空间的自然同构，也没有断言两边经投射分解的态射理想相同。

这个结论把[主记录 §24](../稳定AR猜想-研究记录-2026-11-21.md) 中的开轨道观察用于两个相邻的合冲。关于经投射分解的映射，可对照对称性稿件 §3 和 §4（main.tex，包外引用） 中的构造。本节不需要该稿中关于具体稳定等价的结论。

## 2. 一参数族和开轨道

无投射直和项的 \(A\)-模恰好是 \(C\)-模。事实上，若 \(x\operatorname{soc} A\ne 0\)，则某个 \(P_i\to xA\) 在单的本质 socle 上非零。这是单射，因 \(P_i\) 内射而分裂。反过来每个非零投射模都受到 \(\operatorname{soc} A\) 的非零作用。

设 \(X\in\mathcal S\)，其中 \(\mathcal S\) 为有限 weak SMS。取在 \(t=0\) 处正则、底空间自由的有限秩 \(C\)-模族，特殊纤维为 \(X\)。则它在 \(k[t]_{(t)}\) 上为常值族。这里直接使用 biserial 计数稿件的一参数族引理（sms-cardinality.tex，包外引用）（标签 `lem:family`）的证明。该证明不需要 biserial 或 split 假设。为明确扩域问题，重述如下。

对任意有限扩域 \(E/k\)，限制标量与扩张标量互为左右伴随，因为 \(D_k E\cong E\) 作为 \(E\)-模。两者保持投射，所以
\[
 \underline{\operatorname{Hom}}_{A_E}(N,Y_E)
      \cong \underline{\operatorname{Hom}}_A(\operatorname{Res}N,Y)
\]
作为 \(k\)-空间成立。非零 \(C_E\)-模限制回去仍无投射项，故有某个 \(Y\in\mathcal S\) 使这里的空间非零。这不需要 \(\operatorname{soc}(A_E)=(\operatorname{soc} A)_E\)。

让 \(M\) 在该族内变化。普通 \(\operatorname{Hom}_C(M,Y)\) 是矩阵的核，经投射分解的部分是复合映射
\[
 \operatorname{Hom}_A(M,A)\otimes_k\operatorname{Hom}_A(A,Y)
          \longrightarrow \operatorname{Hom}_k(M,Y)
\]
的像。前一因子可通过固定的 Frobenius 同构 \(A_A\simeq D({}_AA)\) 写成固定底向量空间的对偶，逆映射在模的作用矩阵上正则。因此普通 Hom 维数上半连续，经投射分解的部分的维数下半连续。

因 \(\mathcal S\) 有限，可在同一非空开集上使所有矩阵取泛秩。选一个闭点，剩余域有限于 \(k\)，故存在 \(Y\) 使泛纤维到 \(Y\) 的稳定 Hom 非零。局部环上的普通 Hom 是自由模，约化后嵌入特殊纤维的普通 Hom，因为作为矩阵能被 \(t\) 整除的映射除以 \(t\) 后仍是模映射。这个约化空间的维数等于泛纤维的普通 Hom 维数，严格大于经投射分解部分的泛秩，因而也严格大于其特殊秩。故有一个族上的映射在特殊纤维上稳定非零。正交性给出 \(Y=X\)，而普通端环局部、稳定端环为除环，故特殊纤维上的映射可逆。于是整个局部族同构于常值族。

若 \(k\) 代数闭，还可直接说明 \(X\) 的换基轨道在 \(\operatorname{rep}_{\mathbf d}(C)\) 中开，其中 \(\mathbf d=\dim X\) 为维数向量。在 \(X\) 的一个开邻域内，对 \(Y\ne X\) 稳定 Hom 全为零，对 \(Y=X\) 稳定 Hom 维数至多一。由于每个 \(M\) 都是非零且无投射项的模，弱生成性强制最后一个维数为一。还可同时要求普通 Hom 维数不增、投射分解部分的维数不减，所以这两个维数也各自不变。于是 \(\operatorname{Hom}_C(M,X)\) 局部为向量丛，恒等映射可延拓为局部截面。行列式非零又给出一个开邻域，其中所有模都与 \(X\) 同构。换基即得整条轨道开。

因 \(\Omega_A\) 是稳定范畴的自等价，\(\Omega_A\mathcal S\) 也是有限 weak SMS。取极小投射盖的核作为代表，则 \(\Omega_A X\) 也有同样的一参数族性质。无须断言自扩张群为零。

## 3. 同时改变两个模

取 \(X\) 的投射盖 \(P_A\to X\)。在 \(B\) 端按相同的顶重数取 \(P_B\)。写
\[
 Q=P_A/\operatorname{soc}P_A=P_B/\operatorname{soc}P_B,\qquad
 V=\operatorname{rad}Q,\qquad K=\ker(Q\to X)\subseteq V .
\]
等号通过两边共同的 \(C\)-投射盖理解。对 \(R=A,B\) 分别有满射
\[
 q_R:\operatorname{rad}P_R\longrightarrow V,\qquad
 \ker q_R=\operatorname{soc}P_R.
\]
作为 \(C\)-模，\(\operatorname{rad}P_R\) 是 \(\operatorname{soc}P_R\) 的内射包。确实，\(P_R\) 中被 \(\operatorname{soc}R\) 零化的部分正是 \(\operatorname{rad}P_R\)，所以从 \(C\)-模到 \(P_R\) 的映射均落在该根基中，且 \(P_R\) 内射。其 socle 仍是本质子模。

由置换相同，存在 \(C\)-模同构 \(u:\operatorname{rad}P_A\to\operatorname{rad}P_B\)。它将 socle 送到 socle，故诱导 \(g\in G=\operatorname{Aut}_C(V)\)，满足 \(q_Bu=gq_A\)。关键是无须有 \(g=1\)。

对 \(h\in G\) 考虑
\[
 X_h=Q/hK,\qquad Z_h=q_A^{-1}(hK)\qquad(h\in G).
\]
取 \(h(t)=(1-t)1_V+tg\)。在 \(0,1\) 的公共开邻域上它可逆。子空间 \(h(t)K\) 组成常秩子丛，故以上商和逆像也局部给出自由模族。对 \(X_{h(t)}\) 在 \(0\) 处用第 2 节，对 \(Z_{g^{-1}h(t)}\) 在 \(1\) 处用第 2 节。得到在同一泛点上 \(X_{h(t)}\simeq X_{k(t)}\) 和 \(Z_{g^{-1}h(t)}\simeq(\Omega_A X)_{k(t)}\)。这里 \(P_B\to Q/hK\) 在扩域后仍是投射盖，因为其核在原投射根基的扩张内，该根基的作用仍幂零。于是泛点上有
\[
 (\Omega_B X)_{k(t)}\simeq q_B^{-1}(h(t)K)
      =u\big(q_A^{-1}(g^{-1}h(t)K)\big)\simeq(\Omega_A X)_{k(t)} .
\]
将同构及其逆在某个闭点同时特化，得到有限扩域上的同构。限制回 \(k\) 得两边相同份数的直和同构，Krull–Schmidt 定理给出原域上的同构。整个过程不需要在 \(k\) 内选一个额外的有理点。

对任意 \(C\)-模 \(M\)，由投射盖得到
\[
 \dim\underline{\operatorname{Hom}}_R(M,X)
  =\dim\operatorname{Hom}_C(M,X)
   -\dim\operatorname{Hom}_C(M,\operatorname{rad}P_R)
   +\dim\operatorname{Hom}_C(M,\Omega_R X).
\]
这里 \(R=A,B\)，且任何经投射分解的映射都经该投射盖分解。上式右边逐项相同。对 \(M=X\)，两边经投射分解的自同态理想均在 \(\operatorname{rad}\operatorname{End}_C(X)\) 中。\(A\) 端的理想因商为除环恰好等于这个根基，故同维数的 \(B\) 端理想也等于该根基。这样稳定端环在两端相同，\(\mathcal S\) 在 \(B\) 端也为有限 weak SMS。交换两端即得双向结论。对整个系统的整数次移位逐次应用上面的合冲等式即可，包括负次，因为 \(\Omega_B\) 可逆，且无投射项代表之间的稳定同构是普通同构。

## 4. 从有限 weak SMS 到 SMS

对任一有限 weak SMS，记
\[
 d_{\mathcal S}(M)=\sum_{X\in\mathcal S}
                \dim_{\underline{\operatorname{End}}(X)}
                             \underline{\operatorname{Hom}}(M,X).
\]
由 weak SMS 稿件中的定量判据（finite-weak-sms-biserial-261213.tex，包外引用）（标签 `thm:quantitative` 和 `prop:obstruction`），它是 SMS 当且仅当存在 \(c>0\)，使 \(d_{\mathcal S}(M)\ge c\dim_k M\) 对每个无投射项的模 \(M\) 成立。判据的一个方向是对单模的系统滤过应用稳定 Hom，再用顶控制总维数。另一方向用逐次逼近，若不能扩张生成，则存在无投射项的不可分解模 \(M_j\) 满足 \(d_{\mathcal S}(M_j)=1\)，维数无界。故第 3 节的等式也传递 SMS 性质。若只要传递有限 weak SMS 的项数，则无须用这个判据。

## 5. 从商代数恢复置换

记 \(V_i=\operatorname{rad}(e_i C)\)，\(I_j^C=D(Ce_j)\)。第 3 节给出
\[
 V_i\simeq I^C_{\pi_R i}/\operatorname{soc} I^C_{\pi_R i}\qquad(R=A,B).
\]
所以若 \(V_i\) 两两不同构，则上述同构自动迫使 \(\pi_A=\pi_B\)。

若 \(k\) 代数闭且 \(A\) 的稳定 Auslander–Reiten 箭图全由稳定管组成，\(V_i\) 的确两两不同构。对 \(P_i=e_i A\) 取几乎可裂列
\[
 0\longrightarrow\operatorname{rad}P_i
 \longrightarrow P_i\oplus(\operatorname{rad}P_i/\operatorname{soc}P_i)
 \longrightarrow P_i/\operatorname{soc}P_i\longrightarrow0 .
\]
这是投射内射模给出的标准几乎可裂列，见 Auslander–Reiten–Smalø, V.5.5。中间项去掉投射后就是 \(V_i\)。在秩为 \(r\) 的稳定管中，选取箭为 \((a,l)\to(a,l+1)\) 和 \((a,l+1)\to(a+1,l)\) 的坐标，\(a\in\mathbb Z/r\)。则 \((a,l)\) 的前驱中准长度最大的一个是 \((a-1,l+1)\)，因此前驱多重集唯一确定这个顶点。这对管口和秩一管也成立。不同的 \(P_i/\operatorname{soc}P_i\) 顶不同，故前驱多重集不同。

这同样适用于只要求各个 \(P_i/\operatorname{soc}P_i\) 在相应分支中由前驱多重集唯一确定的情形。在一般的 socle 等价下不能直接省略置换条件。例如 \(k[x]/(x^2)\times k[y]/(y^2)\) 与二点有向圈的根平方零代数有同一个商 \(k^2\)，但置换分别为恒等和对换，单模的合冲已经不同。该例只反驳逐项合冲不变，不反驳计数。

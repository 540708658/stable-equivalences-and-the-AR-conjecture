# 折叠签名给出的八整除定理

2026 年 12 月 27 日。用[乘 Cartan 前的秩变换](17-before-cartan.md)及 tame 正性，排除[第 15 稿](15-thresholds.md)中四个最小增大候选。本稿只要求普通加性稳定等价。$B$ 无须是曲面代数、覆盖或对称代数。以下一律先删除半单块和稳定孤立块，孤立点在计数时等量加回。$s$ 均指剩余的单模数。

**结论。** 若 $A$ 是 tame 自入射代数，$B$ 是任意与之加性稳定等价的自入射代数，且两端的单模 Nakayama 轨长全部等于同一个偶数 $q$，则
\[
                     s(B)-s(A)\in 8q\,\mathbb Z .                    \tag{1}
\]
另有 $q=1$ 的充分条件，见 §4。在 12、10 点底例及三个已构造的覆盖上，对任意特征均得下表。$t$ 指某个非负整数。

| 已知端 | $q$ | 对任意另一端的必要条件 | 原先的最小增大候选 | 目前同余允许的最小增大值 |
|---|---:|---|---:|---:|
| $AA$ | 1 | $s(B)=12+8t$ | 16 | 20 |
| $BB$ | 1 | $s(B)=10+8t$ | 14 | 18 |
| $A_{12,2}$ | 2 | $s(B)=24+16t$ | 32 | 40 |
| $A_{10,2}$ | 2 | $s(B)=20+16t$ | 28 | 36 |
| $A_{12,4}$ | 4 | $s(B)=48+32t$ | 64 | 80 |

最后一列仅指同余允许。表中仍未证明 $t=0$。第 15 稿所列的正整数矩阵因本稿的签名条件已不能来自这些实际等价。

## 1. 折叠前的双向整关系

设 $F:\mathcal T_A\to\mathcal T_B$ 为加性等价，$S_a,T_i$ 分别为单模，$X_i=F^{-1}T_i,Y_a=FS_a$ 均取无投射项代表。取基本代数的右模。$C_A,C_B$ 是投射组成列矩阵。记
\[
 D=(d_A X_i)_i,\qquad E=(d_B Y_a)_a,\qquad
 U_{ij}=p_A(X_i,X_j),\qquad V_{ab}=p_B(Y_a,Y_b),
\]
其中 $p$ 数普通 Hom 内经投射分解的子空间维数。这里 $D,E,U,V$ 是[第 17 稿](17-before-cartan.md)的 $D_X,E_S,U_0,V_0$。

有
\[
 \begin{split}
  ED=I+C_B^{\mathsf T}U,\qquad &DE=I+C_A^{\mathsf T}V,\\
  UE=D^{\mathsf T}V,\qquad &VD=E^{\mathsf T}U,\qquad
  C_A E^{\mathsf T}=D C_B .                                         \tag{2}
 \end{split}
\]
前四式直接来自第 17 稿 (1) 在 $X,S$ 两种列上的值。为核实最后一式，在全部分裂群上的
\[
 d_B(FZ)=E\,d_A Z-C_B^{\mathsf T}\big(p_A(X_i,Z)\big)_i
\]
中代入 $\langle S_a\rangle+\langle\Sigma S_a\rangle$。右边第一项为 $EC_A^{\mathsf T}e_a$。由 $0\to S_a\to I_a\to\Sigma S_a\to0$ 的核公式，$p$ 列为 $D^{\mathsf T}e_a-(h_A(X_i,S_a))_i$。左边为 $C_B^{\mathsf T}s_B(Y_a)$，其中底列 $s_B(Y_a)=(h_A(X_i,S_a))_i$。消去相同项后转置即得。这样证明不要求未匹配标号占满，也不要求 $C$ 可逆。

还需
\[
                    p_A(M,N)=p_A(N,\nu M) .                         \tag{3}
\]
选 $M$ 的投射盖和内射包，复合为 $P(M)\to I(M)$。$p_A(M,N)$ 是 $\operatorname{Hom}_A(I(M),N)\to\operatorname{Hom}_A(P(M),N)$ 的秩。对偶化，用投射的 Nakayama 对偶，变成从 $N$ 映到 $\nu P(M)\to\nu I(M)$ 的秩。这正数经投射到 $\nu M$ 的映射，因为投射分解可沿满射提升。对 $B$ 同理。

## 2. 整幺模矩阵及其签名

设两端单模轨长都为 $q$，暂时允许任意正 $q$。记 $a=s(A)/q,b=s(B)/q$。全部矩阵都与相应的 $\nu$ 置换相容。对一个等变矩阵 $M$，用 $[M]$ 表示在整轨和基上的限制。该矩阵的一个条目是固定行代表后沿列轨求和。折叠保持和与积，又因两边轨长相同，$[M^{\mathsf T}]=[M]^{\mathsf T}$。可由轨和矩阵 $R$ 满足 $R^{\mathsf T}R=qI$ 核对转置。

$C_A^{\mathsf T}=C_AP_A$，$P_A$ 在固定部分为恒等。故 $[C_A],[C_B]$ 对称。由 (3) 得 $[U],[V]$ 也对称。下式中只在这一个矩阵等式内省略方括号，所有项取折叠：
\[
 \mathcal B=
 \begin{pmatrix}C_A&D\\D^{\mathsf T}&U\end{pmatrix},\qquad
 \mathcal B^{-1}=
 \begin{pmatrix}-V&E^{\mathsf T}\\E&-C_B\end{pmatrix}.                \tag{4}
\]
逐块相乘，左上为 $DE-C_AV$，右上为 $C_AE^{\mathsf T}-DC_B$，左下为 $UE-D^{\mathsf T}V$，右下为 $(ED)^{\mathsf T}-UC_B$，由 (2) 得单位矩阵。因此 $\mathcal B$ 为**对称幺模整矩阵**。

$B$ 仍 tame，见[第 1 稿 §5](01-audit.md)。由[第 9 稿 §1](09-tame-index.md)，两端 Cartan 形在 $\nu$ 固定实空间都半正定。这里用到的泛分解定理为 [Plamondon–Yurikusa，Theorems 2.3、3.8](https://arxiv.org/pdf/2007.04215#page=5)。在整轨和基上原形为 $q[C]$，故 $[C_A],[C_B]$ 均半正定。

$\mathcal B$ 非退化，在前 $a$ 维坐标上半正定，所以正惯性指数至少 $a$。事实上沿负特征空间投影到正特征空间在该子空间上必单，负定子空间不含非零非负向量。同理 $\mathcal B^{-1}$ 在后 $b$ 维坐标上半负定，故负惯性指数至少 $b$。矩阵与逆矩阵的惯性相同，总维数 $a+b$，故
\[
                         \operatorname{sign}\mathcal B=a-b .          \tag{5}
\]
这个等式允许折叠 Cartan 形有任意维数的零空间。

## 3. 偶轨长时的无条件整除

任取 $\nu^q M\simeq M$，由 (3)
\[
         p(M,\nu^j M)=p(\nu^j M,\nu M)=p(M,\nu^{1-j}M).
\]
当 $q$ 偶时，$\mathbb Z/q$ 上 $j\mapsto 1-j$ 是无不动点的对合。对 $M=X_i$ 给出 $[U]$ 的每个对角元为偶数。对 $M=P_a$ 有 $p(P_a,\nu^jP_a)=\dim\operatorname{Hom}(P_a,\nu^jP_a)$，正给 $[C_A]$ 的对角和。故 (4) 是偶幺模整格的矩阵。由 [van der Blij 引理，见 Perutz 讲义 Corollary 1.13](https://web.ma.utexas.edu/users/perutz/GaugeTheory/L3.pdf#page=5)，其签名被八整除。结合 (5) 即得 (1)。

三个覆盖的共同轨长在[第 11 稿 §§1–3](11-covers.md)已由已知端的根基项传到任意另一端。也可用[第 13 稿](13-cross-audit.md)的等变分裂。因而这里没有把另一端是某个分次覆盖作为附加假设。

## 4. 对称已知端的充分条件

以下给出一种 $q=1$ 时验证偶性的方法。设已知端 $A$ 对称，具有 $\mathbb Z/2$ 分次，各顶点幂等元为零次。有一个对称非退化迹 $\lambda:A\to k$ 在零次部分为零。分次变号自同构 $\sigma$ 在一次部分取负，在零次部分为恒等。特征不为二时，再要求 $\sigma$ 的扭转逐对象固定 $\operatorname{Fac}J_A$ 中的同构类。特征二时不需这条附加要求。则
\[
                              s(B)\equiv s(A)\pmod 8 .                \tag{6}
\]

**第一步，单模原像是开集上的共同锥。** 对非单 $X_i$ 记 $W=\Omega_A\operatorname{top}_A X_i$，$R=\operatorname{rad}_A X_i$。两者在 $\operatorname{Fac}J_A$。由根基切分，存在稳定箭 $f:W\to R$ 使 $\operatorname{Cone}(f)\simeq X_i$，且 $FW\to FR$ 有普通单射代表，余核为 $T_i$。在有限维仿射空间 $\mathcal T_A(W,R)$ 中取
\[
        \mathcal O=\{g:\mathcal T_A(X_j,g)\text{ 对所有 }j\text{ 单}\}.
\]
这是含 $f$ 的非空 Zariski 开集，因为稳定复合在 $A$ 端对 $g$ 线性。对 $g\in\mathcal O$，任一 $Fg$ 的普通代表在每个单底上单，因而是单射。其余核组成向量总为 $d_B FR-d_B FW=e_i$。由[锥对象恢复](01-audit.md)得到 $\operatorname{Cone}(g)\simeq X_i$。这没有用 $F$ 在仿射空间上保持开集。

**一般推论。** 对任何逐对象固定 $W,R$ 的加性稳定自等价 $G$，有 $GX_i\simeq X_i$。在同一仿射空间再取要求 $\mathcal T_A(G^{-1}X_j,g)$ 全单的开集。用 $G^{-1}f$ 及源靶同构可知它非空。两个开集有公共点 $g$。此时 $g,Gg$ 在同构识别后均满足第一组单射条件，故它们的锥都是 $X_i$。由于 $G$ 保持锥对象，结论成立。这里甚至不要求 $G$ 线性。对 $\sigma$ 的扭转，匹配单模本来就固定，故所有 $X_i$ 均被固定。

**第二步，特征不为二时的分次。** 若 $\sigma$ 固定一个不可分解模 $M$ 的同构类，取一个可逆线性变换 $u$ 满足 $u(xa)=u(x)\sigma(a)$。$u^2$ 是普通模自同构，只有一个非零特征值，因为其广义特征空间为子模。取 $u^2$ 的逆平方根 $v$，可取为 $u^2$ 的多项式。事实上在唯一特征值处选平方根，再按幂零次数递推，每一步只除以一个非零的二倍根。于是 $vu$ 为对合，其正负特征空间给出 $M$ 的 $\mathbb Z/2$ 分次。对 $M=X_i$ 可用第一步，对 $P_a$ 用自然分次。

**第三步，偶性。** 取次数互补的齐次对偶基 $b_l,b_l^\vee$，即 $\lambda(b_l b_j^\vee)=\delta_{lj}$。对一个右模 $M$ 考虑
\[
     H:\operatorname{End}_k M\to\operatorname{End}_k M,\qquad
                    H(f)(x)=\sum_l f(xb_l)b_l^\vee .
\]
像正是经投射分解的自箭。具体地，将 $M$ 嵌入自由右模 $M_k\otimes_k A$，$x\mapsto\sum_l xb_l\otimes b_l^\vee$。这是右模箭，由迹对偶基恒等式得到，作用 $1\otimes\lambda$ 即回到 $x$。任一从 $M$ 经投射的箭可因投射内射性延拓到该自由模，再从这个自由模映到 $M$ 的箭都由某个 $f$ 给出。故 $\operatorname{rank}H=p_A(M,M)$。

矩阵迹给出对称双线性型 $\operatorname{tr}(H(f)g)$，因为交换两组对偶基并循环换位不改变和。迹配对非退化，所以它的秩为 $\operatorname{rank}H$。若 $M$ 已分次，则 $H$ 将每个次数送到相反的奇偶次数，型在两个同次块上各为零，两个交叉块互为转置，总秩为偶数。若特征二，不需要 $M$ 分次。可取零次基及其一次对偶合作为 $A$ 的基，交换两者即对偶基。此时 $\operatorname{tr}(H(f)f)$ 的各项两两相等而相消，交替型的秩为偶数。

对 $X_i,P_a$ 分别应用，即得 $U,C_A$ 对角全偶。由于 $A$ 对称，另一端的 $\nu$ 逐对象固定，故可在 (4) 取 $q=1$。再次由 (5) 和偶幺模签名得到 (6)。

## 5. 底例检验及界限

$AA,BB$ 取[第 11 稿 §4](11-covers.md)的二重分次。两种路径关系均齐次，单底路径都为一次。故取单底路径系数之和为对称迹满足 §4 所需的次数条件。对于 $\operatorname{Fac}J_A$，由[第 15 稿 §2](15-thresholds.md)，不可分解项只有投射根基、心模和串。前两类直接继承分次。每个串按字位置从一端开始逐步赋度，正字母加其度，逆字母减其度，即得分次。重复出现同一个顶点时按基位置分别赋度即可。于是变号扭转在此清单上逐对象固定。两底例均满足 (6)，对 $B$ 没有分次要求。

表中下界由[第 8 稿 §5](08-torsion-pairing.md)与[第 11 稿 §4](11-covers.md)给出，也可由折叠自由秩八结合非零的二阶挠部和八整除直接得到。后者要求折叠 Cartan 秩至少二，所以 $a,b\ge 10$，分别在余数四与二的情形得到 $b\ge 12$ 与 $b\ge10$。

**尚待解决。** 签名同余仍允许加八个单模轨道。若能把第 17 稿的实际秩差在固定子空间上压到至多七，即可排除表中一切增大值。上面的开集论证还表明，任何只固定根基清单的自等价都必须固定对端的单模原像。这个限制不依赖四周期或对称性。

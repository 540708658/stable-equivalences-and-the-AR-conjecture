# 正合提升何时保持整个 silting 复形

2026-12-18　拟遗传组研究稿，待独立复核。对照同调组《StAR-transfer》(1)–(9) 的去底商计算，先处理任意有限标号。最后用两个互相消去的理想给出混合扩张及移位检验。

## 1　任意标号、任意有界复形

底域代数闭，$A,B$ 基本自入射，无半单块，$F,G$ 为约化 Morita 型稳定等价的正合双伴随。任取有限个无投射项的不可分解标号 $Z$，其和仍写 $Z$。置
\[
 R_A=\operatorname{End}_A(A\oplus Z)^{op},\qquad
 R_B=\operatorname{End}_B(B\oplus FZ)^{op}.
\]
重复标号可基本化。把两边的模看成对应加性范畴上的逆变函子，$h_X$ 表示普通可表函子，$e$ 表示在 $A$ 取值的纯角。记 $P_i=Ae_i$，$\sigma$ 为顶到底的置换，
\[
 X_i=FS_i,\qquad Q_{ij}=\dim\mathcal P_B(X_j,X_i),\qquad
 GF=1\oplus K_A,\quad K_A=\bigoplus_{ij}(Ae_i\otimes_k e_jA)^{Q_{ij}}.
\]
最后的重数由 $GF S_j$ 到 $S_i$ 的投射因子化和伴随得到。

用 $G$ 预合成得 $\widehat F$，用 $F$ 预合成得 $\widehat G$。两者正合且保持投射，因为 $\widehat F h_X=h_{FX}$，反向同理。通过在可表函子上验证伴随再取投射展示，得到双伴随。对任意有界复形 $U,V$，有维数公式
\[
 \begin{aligned}
 &\dim\operatorname{Hom}_{D^b(R_B)}(\widehat F U,\widehat F V[t])\\
 &\quad=\dim\operatorname{Hom}_{D^b(R_A)}(U,V[t])\\
 &\qquad+\sum_{p,i,j}Q_{ij}
         \dim e_j H^p(eU)\cdot\dim e_i H^{p+t}(eV).                  \tag{1}
 \end{aligned}
\]
这里 $e_i$ 作用在 $A$-模上。特别对普通模保留全部正次扩张，$t\ne0$ 的附加项也适用于复形两端不同的情形。

**证明。** $\widehat G\widehat F$ 在函子 $V$ 上除恒等部分外，第 $(i,j)$ 种余项取 $X$ 时为
\[
                 D_k(e_jX)\otimes_k e_i(eV).
\]
第一因子为 $R_A$ 上的内射 $h_{P_{\sigma^{-1}j}}$。故余项复形按第二因子上同调分裂。取到这一内射的箭就是在 $P_j$ 取值再对偶，得 (1)。普通模的扩张比较由正合提升给出同构，可选 $GF$ 中单位为第一项嵌入，或用同一自然嵌入与稳定正则项的同构调整。

## 2　完整 silting 的精确判据

假设所有 $X_i$ 均非单。称 $T$ 为 silting 是指 $T\in K^b(R_A\text{-proj})$，无正次自身同态且厚生成整个投射同伦范畴。称仅满足正次消失为 presilting。

**定理。** 对 silting 复形 $T$，以下等价。
1. $\widehat F T$ 为 presilting。
2. 对每个 $A$ 的块，在该块上 $eT$ 的上同调只集中在一个次数，允许不同块次数不同。
3. 每个纯点的 $h_{P_i}$ 都有一个移位出现在 $\operatorname{add}T$。

条件成立时 $\widehat F T$ 是 silting。若 $T$ 是倾斜复形，条件成立时像也是倾斜复形。

**证明。** 对 $A$ 的每个点置 $D_i=\{p:e_i H^p(eT)\ne0\}$。这些集合都非空，若为空则 $\operatorname{Hom}(h_{P_i},T[*])$ 全零，与生成性矛盾。由 (1)，当 $Q_{ij}>0$ 时，第一条要求
\[
                           \max D_i\le\min D_j.                       \tag{2}
\]
每个 $j$ 出现在某个这样的有序对。否则 $GF S_j=S_j$，但 $X_j$ 非单，而 $G$ 正合且不杀掉任何单模，矛盾。投射因子化的 Nakayama 对偶给 $Q_{ij}=Q_{\sigma^{-1}j,i}$。也可直接在一侧通过投射覆盖、内射包的复合取对偶得到此式。因此由 $j\to i$ 可接 $i\to\sigma^{-1}j\to\sigma^{-1}i\to\cdots$ 回到 $j$，(2) 强迫各 $D_j$ 为单点 $\{p_j\}$，并且 $p_{\sigma j}=p_j$。

于是 $h_{P_i}[-p_i]$ 到 $T$ 以及反向都没有非零次箭。第一方向在 $P_i$ 取值，第二方向用 $h_{P_i}=D_k\operatorname{Hom}_A(P_{\sigma i},-)$。故可将这一项加入 $T$ 仍得 silting。由 [Aihara–Iyama，Theorem 2.27 和 Corollary 2.28](https://arxiv.org/pdf/1009.3370)，基本 silting 的不可分解项数固定，所以每项本来就在 $\operatorname{add}T$ 中。若 $i,j$ 间有箭，则必须再核对两个移位是否相同。单凭两个投射之间某一方向有箭，presilting 只给一个不等式。沿原代数箭图的有向路迭代，自入射连通块的箭图强连通，故块内移位相同。后一句也可直接由投射之间的 Nakayama 对偶得到，每一条非零箭都能按前述的置换规则接成有向闭路。由此得第一条蕴含第二、三条。

反过来，第三条下同样沿投射间的闭路得到块内移位相同。再用这些投射到 $T$ 及反向的正次消失，得第二条。$Q_{ij}>0$ 时 $X_i,X_j$ 所在的 $B$ 块相同，因而 $S_i,S_j$ 所在的 $A$ 块相同。具体地，$G$ 把一个块中各单模送到同一块中的不可分解，因为沿一次扩张可比较所在的块。对 $X_i$ 取任一单商，商映射在稳定范畴非零，故可用 $G$ 认出该块。第二条遂使 (1) 对自身的每个非零 $t$ 都没有余项。最后 $\widehat F$ 把全体可表函子送到一族包含 $h_{FZ}$ 及 $h_{FA}$ 的可表函子，$FA$ 是 $B$-投射生成元，故像厚生成。证毕。

对部分复形仍有 (1)、(2)，但不再能从生成性得到 $D_i$ 非空。若预先使用《QH-AR-trace》使各 $X_i$ 在每个点顶底均非零且全部非单，则所有 $Q_{ij}>0$。因为从任一顶到任一底得到非零非同构箭，按稳定正交必经投射分解。这时即使只取 presilting 子族，正次消失能提升也强迫 $eT$ 总体只在至多一个次数有上同调。所有纯点投射都可在该次数同时加入。这里未使用一般 presilting 一定能补成 silting 的断言。

## 3　为什么这会限制直接计数

在上述完整情形，所有 $h_{P_i}$ 的移位经提升后，以直和项计正好给出 $B$ 侧的全部 $m$ 个纯点投射移位。其余各非纯点不可分解项在去掉这些纯点后仍给出各自的一个不可分解项，且没有交叉识别。可直接核对如下。

在这一组复形及其像、反像的加性闭包中，商去经上述纯点移位直和分解的箭。两次复合与恒等之差是 §1 的余项，第二条使每个余项正是被商去的纯点移位直和。另一端同样成立，因 $B$ 角的上同调是对 $eT$ 施正合的 $F$，反向的余项亦然。故两个商加性等价，剩下的不可分解项逐一对应。有限 Krull–Schmidt 范畴中，商掉一部分不可分解项的加性闭包后，其他项的端环只模去根基内理想，且不会出现新的同构。

这样保留的是非纯点标号，原来的 $n$ 个投射恰在此处由 $m$ 个投射替换。直接把整个倾斜复形送到另一端后数项，不能绕过该处的计数差。这个限制不要求两端 Cartan 可逆，也不要求拟遗传或分次。


## 4　对任意商重复正合提升

取 $I\lhd A$，$H=A/I,\ L=\{a\in A:Ia=0\},\ C=A/L$，允许 $I,L$ 相交。此处 $C$ 与前两端代数记号无关。取 $Z=H$，不必删去与正则模重复的投射项。$R_A$ 中记 $h$ 为 $H$ 的幂等元，
\[
       hR_A h=H,\quad eR_A h=H,\quad hR_A e=L,\quad
       R_A/R_AhR_A=C .
\]
用 $\iota$ 表示 $C$-模充气，用 $j(W)=R_Ah\otimes_H W$。$j$ 正合并保持投射。两项复合在 $R_B$ 上分别为
\[
\begin{aligned}
 {\mathsf P}(Z')=\widehat F\iota Z'
     &=\mathcal P_B(T_B,FZ'),\\
 {\mathsf L}(W)=\widehat F j(W)
     &=\operatorname{Hom}_B(T_B,FH)\otimes_H W,\qquad T_B=B\oplus FH .
\end{aligned}                                                       \tag{3}
\]
第一行因 $\iota Z'$ 在 $\operatorname{add}(A\oplus H)$ 上取值为 $\mathcal P_A(-,Z')$。确实从 $H$ 经投射到 $Z'$ 的箭都为零，因为 $LZ'=0$。第二行先在 $H$ 处计算再取自由展示。亦可写 $\mathsf P(Z')=\operatorname{Hom}_C(\mathsf Q,Z')$，其中
\[
              \mathsf Q=GT_B/\operatorname{tr}_H(GT_B).
\]
$\operatorname{tr}_H(GT_B)$ 是被 $I$ 消去的整个子模，由在 $1_H$ 取值可知。$GT_B$ 属于 $\operatorname{add}(A\oplus H)$，故 $\mathsf Q$ 为左 $C$-投射。还有实际的右 $R_B$-模列
\[
     0\to\operatorname{Hom}_B(FH,T_B)\to GT_B\to\mathsf Q\to0.
\]
首箭用伴随及在 $1_H$ 取值。两项均为右投射，第二项由 $G$ 的张量实现得到。$H=A/J_A$ 时还原同调组《StAR-transfer》§1。

## 5　两组之间非零的方向

有正合列
\[
     0\to j(L)\longrightarrow R_A e\longrightarrow\iota C\to0 .     \tag{4}
\]
在 $e,h$ 取值分别为 $L\hookrightarrow A$ 和 $L\to L$。$j$ 的左侧导出计算无需有界性假设，因它正合并保投射。对 $\iota Z'$，$h$ 取值为零，故 $\mathbf R\operatorname{Hom}_{R_A}(j(W),\iota Z')=0$。由 (4) 得 $\operatorname{Ext}^{>0}_{R_A}(\iota C,\iota Z')=0$，故用 $C$-投射分解即可计算两件充气模间的全部扩张。两件 $j$ 像之间用 $h j=1$。再由 (1)，对 $q>0$ 得
\[
\begin{aligned}
 \operatorname{Ext}^q_{R_B}(\mathsf P Z',\mathsf P Z'')&=\operatorname{Ext}^q_C(Z',Z''),\\
 \operatorname{Ext}^q_{R_B}(\mathsf L W,\mathsf L W')&=\operatorname{Ext}^q_H(W,W'),\\
 \operatorname{Ext}^q_{R_B}(\mathsf L W,\mathsf P Z')&=0 .
\end{aligned}                                                       \tag{5}
\]
另一方向即使第一变量用正则模也可能非零。由 (4) 直接得
\[
\begin{aligned}
 \operatorname{Ext}^1_{R_B}(\mathsf P C,\mathsf L W)
   &=\operatorname{coker}\big(W\to\operatorname{Hom}_H(L,W)\big),\\
 \operatorname{Ext}^{q+1}_{R_B}(\mathsf P C,\mathsf L W)
   &=\operatorname{Ext}^{q}_H(L,W)\quad(q>0).
\end{aligned}                                                       \tag{6}
\]
首箭为 $w\mapsto(l\mapsto lw)$。不要求 $H$ 有限整体维数。

$L$ 作为左 $H$-模恰是 $D_k H$，由 Frobenius 线性型作用在 $a l$ 上即可识别。若再有 $I$ 在 Nakayama 自同构下稳定，则右作用给 $A/I\simeq\operatorname{End}_H(L)^{op}$，因其核为 $I$ 且维数相等。于是在 $W=L$ 时，(6) 只有一次可能非零，按向量空间即为
\[
              \operatorname{Ext}^1_{R_B}(\mathsf P C,\mathsf L L)
                           \simeq A/(I+L).                          \tag{7}
\]
其元素 $1$ 由提升 (4) 给出，若商为零则指零类。把《StAR-annihilator》的共同代数 $S$ 取在此处的 $A$，$I=SeS,\ L=SfS$，则 (7) 正是共同稳定端环 $\Delta$。两端消去的部分在 (7) 中可逐个识别。

当 $H$ 有限整体维数时，$\iota C\oplus j(L)[1]$ 是 $R_A$ 上的 silting。正次消失由上述计算给出，$L=D_k H$ 在有界导出范畴生成，(4) 补出 $R_A e$。将此复形整体提升，唯一可能的正次误差就是
\[
 \dim\operatorname{Hom}_{R_B}(\mathsf L L,\mathsf P C)
                    =\sum_{i,j}Q_{ij}\dim e_j L\cdot\dim e_i C .    \tag{8}
\]
故即使 (7) 的一次扩张已通过换度放在零次，另一方向的普通同态仍可给出非零正次。第 2 节说明换用更长的完整复形时，保留正次消失仍要逐个保留纯点投射的移位。这里不排除修改一部分像的微分或使用非完整子族。

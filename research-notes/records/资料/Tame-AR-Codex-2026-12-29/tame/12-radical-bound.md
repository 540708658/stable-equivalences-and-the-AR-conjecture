# 一般 tame 的有限上界及根基切分的分层方程

2026 年 12 月 27 日。设 $A$ 为基本 tame 自入射代数，$B$ 为任意基本自入射代数，$F:\mathcal T_A\to\mathcal T_B$ 为加性稳定等价。仍在代数闭域上取右模，除去半单及稳定孤立部分。记 $S_a$ 为 $A$ 的单模，$X_i$ 为 $B$ 单模 $T_i$ 在 $A$ 端的无投射项代表，$Y_a$ 为 $FS_a$ 的无投射项代表。将 $A$ 和 $B$ 的稳定不可分解对象同构类经 $F$ 识别，凡用普通模结构均注明在哪一端。

本稿给出只用已知端数据的有限上界，另给出能按实际对象收紧上界的整矩阵。这里用到的切分和单个顶层秩约束与此前重数缺额工作有关。本文从短正合列重证所需部分。涉及三角仅用锥对象和移位对象的传递。

## 1. 固定一份有限清单

若 $X_i\simeq S_a$，就称之为匹配。以 $D$ 表示 $A$ 未匹配标号，以 $E$ 表示 $B$ 未匹配标号。记 $d=|D|$、$h=|E|$。两套标号在各自的 Nakayama 置换下封闭。未匹配 $X_i$ 的顶与底都只支撑在 $D$。这是因为从简单模出发或到简单模的普通 Hom 在无投射项代表上就是稳定 Hom，而 $X_i$ 与各个已匹配单模互相正交。若有一边完全匹配，另一边也完全匹配，因为非零模总有单顶商。

定义两列不可分解模
\[
 \mathcal W_D=\{\Omega_A S_a:a\in D\},\qquad
 \mathcal V_D=\left\{V:
 \begin{array}{l}
 V\text{ 是 }\operatorname{Fac}(\bigoplus_a \operatorname{rad}P_a/\operatorname{soc}P_a)
     \text{ 中的不可分解模},\\
 \operatorname{soc} V\text{ 支撑在 }D,\quad V\not\simeq \Omega_A S_b\text{ 对任意 }b
 \end{array}\right\}.
\]
$\operatorname{Fac}$ 取有限个直和之后的任意商，清单按同构类计。$\mathcal V_D$ 有限，因为它包含在 $\operatorname{Fac}(\operatorname{rad}A)$ 中，见 [Chen–Chen–Wen–Xia，Proposition 5.2 与 Remark 5.3](https://arxiv.org/pdf/2611.41684#page=24)。两列都在 $\nu$ 下封闭。

对于 $i\in E$，令 $U_i=\operatorname{rad}_A X_i$、$L_i=\operatorname{top}_A X_i$、$W_i=\Omega_A L_i$。则 $U_i\in\operatorname{add}\mathcal V_D$，$W_i\in\operatorname{add}\mathcal W_D$。限制投射盖至根基给出满射 $W_i\to U_i$，并且投射的底在投射盖映射下消失，故前一个所属关系中有关商的要求成立。若某个 $\operatorname{rad}P_b$ 嵌入 $U_i$，复合到 $X_i$ 后由 $P_b$ 的内射性得到回缩 $X_i\to\operatorname{rad}P_b$，因为 $X_i$ 没有投射项。这与 $U_i\subsetneq X_i$ 和不可分解性矛盾。因此确可排除整列 $\Omega_A S_b$。

## 2. 上界及独立性

令 $\mathcal C=\mathcal W_D\sqcup\mathcal V_D$，取它生成的整数自由群 $\mathbb Z^\mathcal C$。定义
\[
 K e_i=\langle U_i\rangle-\langle W_i\rangle\qquad (i\in E).
\]
由[轨长传递稿 §1](11-covers.md)，在 $B$ 中有实际的非分裂短正合列
\[
               0\longrightarrow F W_i\longrightarrow F U_i
                  \xrightarrow{\pi_i}T_i\longrightarrow0.             \tag{1}
\]
$F$ 的值在此取无投射项代表。非分裂性也可直接看出。否则第一箭在稳定范畴可分裂单，原三角中 $U_i\to X_i$ 可分裂满。若它在稳定范畴可分裂满，则所取普通截面与包含复合后在 $\operatorname{End}_A X_i$ 中是恒等加非单位，因局部性成为单位，与真子模矛盾。

以 $D_B$ 为 $\mathcal C$ 各对象在 $B$ 的普通组成向量矩阵，$H_{jZ}=\dim_k\mathcal T_A(X_j,Z)$，$j$ 遍历全部 $B$ 标号，$Z\in\mathcal C$。有
\[
 (D_B)_{E,*} K=I_h,\qquad H K=0 .                                     \tag{2}
\]
第一式由 (1) 给出，第二式用非分裂性保证中间项的所有单底均落在核中。特别地 $K$ 是整的分裂单射，而且左逆与 $K$ 均与 Nakayama 作用相容。故
\[
 \boxed{\quad
 s(B)\le s(A)+|\mathcal V_D|-\operatorname{rank}_{\mathbb Q}H .
 \quad}                                                               \tag{3}
\]
只保留实际出现在各 $U_i$ 中的 $\mathcal V_D$ 项也成立。若 $D\ne\varnothing$，$H$ 每列非零，因此 $\operatorname{rank}H\ge1$。不需要知道 $B$ 的有限界为
\[
 s(B)\le s(A)+\max(0,|\mathcal V_{\rm all}|-1).                         \tag{4}
\]
对反代数取对偶得到另一界，故可在两个上界中取小。这个粗界可能远大于 $s(A)$。仅有清单的有限性尚未给出列尽它的长度上限。

**轨道条件。** 由分裂性，$\mathbb Z^E$ 是 $\mathbb Z^\mathcal C$ 作为带置换作用的整模的直和项。故另一端的单模置换阶整除本端 $\nu$ 在 $\mathcal W_{\rm all}\cup\mathcal V_{\rm all}$ 上的置换阶。这里不需要 $\nu$ 在全部稳定对象上阶有限。又可对任一素数 $p$ 在 $\overline{\mathbb F}_p$ 上检验 Jordan 块。给定 $b\ge0$ 及与 $p$ 互素的 $c\ge1$，计数所有长度 $l$ 满足 $v_p(l)=b$ 且 $c\mid l$ 的循环，则
\[
 \#\{\text{这样的 }E\text{ 循环}\}
 \le \#\{\text{这样的 }\mathcal C\text{ 循环}\}.                         \tag{5}
\]
因为一个 $l=p^b l'$ 循环在每个 $l'$ 次单位根处各有一个 $p^b$ 阶 Jordan 块，可取本原 $c$ 次单位根逐块比较。特别地当本端单模与清单全是长 $q$ 轨道时，另一端也只能有长 $q$ 轨道。此处对每个素数分别用 $c=1$ 即够。

## 3. 将约束细分到每一个底层

在 $B$ 取任一两侧理想 $I$。记 $Z[I]=\{z\in Z:zI=0\}$，$D_I$ 为各个 $FZ[I]$ 的组成列构成的矩阵。对 $i\in E$ 定义
\[
 \epsilon_i(I)=[\,\pi_i((F U_i)[I])\ne0\,].
\]
对其他标号记为零。则
\[
  \big(D_I-\operatorname{diag}(\epsilon_i(I))D_B\big) K=0.              \tag{6}
\]
这是 (1) 限制到被 $I$ 消去的子模所得，因为取该子模与单射求交相容，剩下的像不是零就是整个单模。当 $\epsilon_i(I)=0$ 时甚至有 $(FW_i)[I]\simeq (FU_i)[I]$ 的实际同构。所有 (6) 左侧系数矩阵的行空间之和仍消去 $K$，故可用它的秩替换 (3) 中的 $\operatorname{rank}H$。取 $I=\operatorname{rad}B$ 时就得到 $H$。

特别地，$I=(\operatorname{rad}B)^l$ 给出第 $l$ 重底。令 $a_i$ 为使 $\epsilon_i(I)=1$ 的最小 $l$。由非分裂性 $a_i\ge2$。记 $G_l$ 为第 $l$ 个底层的单模重数矩阵，则
\[
                       G_l K e_i=[l=a_i]e_i .                        \tag{7}
\]
因此把每个 $G_l$ 的第 $j$ 行中满足 $j\in E$ 且 $l=a_j$ 的行删去，余下所有行都消去 $K$。将这些余行叠成矩阵 $G'$。有 $\operatorname{rank}G'\ge\operatorname{rank}H$，并有
\[
                        s(B)\le s(A)+|\mathcal V_D|-\operatorname{rank}G'.       \tag{8}
\]
还可再加入不等于根基幂的理想所给的行。若只看每个 $l$ 上具有确切 Loewy 长度 $l$ 的列，所得各个剩余子矩阵的秩之和是 $\operatorname{rank}G'$ 的下界，因为按长度排列是分块上三角。

## 4. 不依赖短正合列选择的高度解释

令 $Y=\bigoplus_a Y_a$，在 $B$ 中记 $J=\operatorname{rad}B$。第 3 节的指标可写为
\[
  \epsilon_i(I)=
  [\,\operatorname{soc}_i Y\subseteq Y\,\operatorname{ann}_{\rm left}(I)\,],
  \qquad \operatorname{ann}_{\rm left}(I)=\{b\in B:bI=0\}.                 \tag{9}
\]
$\operatorname{soc}_i$ 指底的 $T_i$ 等型部分。下面说明在普通加性等价下为何可以用这个共同的 $Y$。

$X_i\to L_i$ 是到 $\operatorname{add}\{S_a\}$ 的极小左逼近，普通与稳定的相关映射空间一致。故其像 $T_i\to F L_i$ 在各 $Y_a$ 重数分量上给出 $\operatorname{Hom}_B(T_i,Y_a)$ 的基。这里不需等价本身 $k$ 线性，因为极小左逼近的刻画在加性等价下保持。另一方面，(1) 的连接箭 $T_i\to\Sigma FW_i\simeq F L_i$ 也具有这个性质。事实上 (1) 的三角从 $Ff$ 开始，第二箭与 $F(U_i\to X_i)$ 都是到同一个不可分解对象的非零弱余核，因而相差靶自同构。连接箭与 $F(X_i\to L_i)$ 是同一箭的弱余核。由于后者是极小的，两者靶对象同构，故相差自同构。到达 $F L_i$ 的源为单模，普通代表唯一；靶稳定自同构可用普通自同构表示。

于是 (1) 可按一支上述基箭 $c:T_i\to F L_i$ 从投射盖 $P(F L_i)\to F L_i$ 拉回。这来自短正合列扩张类与稳定连接箭的对应。条件 $\epsilon_i(I)=1$ 正是该单模的像落在 $P(F L_i)[I]$ 的投影内。对投射模 $P'$，$P'[I]=P'\operatorname{ann}_{\rm left}(I)$，由正则模取直和项即可验证。因此投影恰为 $(F L_i)\operatorname{ann}_{\rm left}(I)$。把 $c$ 的各基分量逐一检查就得到 (9)。

## 5. 留下的数值问题

若能证明消去 $K$ 的行空间秩至少为实际出现的 $|\mathcal V_D|$，就有 $h\le d$。若能在另一端重复，便闭合计数。目前只得到 (3)–(9)。同一种顶底重数可以在不同的不可分解模上出现，因此不能把不同列直接当作线性独立列。尤其 (7) 是**组成层**的等式，$l\ge a_i$ 时并未得到整个截断模的分裂。


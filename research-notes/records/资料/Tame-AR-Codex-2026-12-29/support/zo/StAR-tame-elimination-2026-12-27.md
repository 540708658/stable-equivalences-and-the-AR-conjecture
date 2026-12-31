# 直和项切分的整消元与普通顶上可达到的方向

项目 2 · 2026 年 12 月 27 日。接[切分单射复核](StAR-tame-split-2026-12-27.md)。本篇用右模。去掉孤立点，$A,B$ 为自入射基本代数，$F$ 为普通加性稳定等价。令 $D,E$ 为两端未匹配的单模标号，$d=|D|,h=|E|$，故 $s(B)-s(A)=h-d$。称 $U_i=X_iJ$，$W_i=\Omega(\operatorname{top}X_i)$，$i\in E$。另记 $W(v)=\Omega S_v$，$v\in D$。$\mathcal V$ 只取实际出现在各 $U_i$ 中的不同不可分解项，$p=|\mathcal V|$。本篇的 $\mathcal V$ 是模清单，非相对命题中的代数类。$W(v)$ 与 $\mathcal V$ 不交，因为 $W(v)$ 在去底商上内射，而 $X_i$ 不可分解。置
\[
 \mathcal C=\mathcal V\sqcup\{W(v):v\in D\},\quad
 H_{jZ}=\dim_k\underline{\operatorname{Hom}}_A(X_j,Z),\quad
 \ell_F(Z)=\sum_j d_{F,j}\langle Z\rangle .
\]
这里 $H$ 的行遍历所有标号。只用普通切分和 $H,d_F$ 的地方也可直接用相对条件 1、2 以及 $d$ 的对应公式。

## 1　每一种直和项都有不带分母的主元

任选 $\mathcal V_0\subseteq\mathcal V$，对每个 $V\in\mathcal V_0$ 选一次出现 $V\mid U_{i(V)}$ 和一支直和项包含。写
\[
  K_V=\Omega(X_{i(V)}/V),\qquad z_V=\langle V\rangle-\langle K_V\rangle .
\]
由真切分公式，$d_F z_V=e_{i(V)},\ H z_V=0$。特别地
\[
      \ell_F(K_V)=\ell_F(V)-1,\qquad
      \ell_F(K')<\ell_F(V) \quad(0\ne K'\mid K_V).
\]
于是取 $\mathcal V_0$ 行，按 $\ell_F$ 排列，$z_V$ 矩阵的子式为单位上三角。该结论不要求 $K_V\in\operatorname{Fac}J$，也没有把 $K_V$ 当作普通组成列。

令 $r_0$ 是不同 $i(V)$ 的个数，$l=|\mathcal V_0|$。把 $z_V$ 的清单外部分组成矩阵 $O$，只取 $Z\notin\mathcal C$ 的行。令 $L_0$ 是按 $i(V)$ 分组各自坐标和为零的格，$\lambda=\operatorname{rank}_{\mathbb Q}(O|_{L_0})$。则
\[
 \boxed{\quad h-d\le p-\operatorname{rank}H|_{\mathcal C}
                            -l+r_0+\lambda.\quad}                    \tag{1}
\]
确实 $L_0$ 上的组合同时在 $\ker d_F,\ker H$，再取 $O$ 的核得到秩 $l-r_0-\lambda$ 的独立关系，全部留在 $\mathcal C$。它们与原单射的 $h$ 列无交。式 (1) 只扣除实际的外部投影秩。若某一组只有一个 $V$，该组在这里还无收益。也可把外部投影的全部列留在同一张表里，并在扩大后的表上重新计算 $H$ 的秩。

对 $\nu$ 闭合有两种做法。可取所有已得关系的 $\nu$ 平移张成再逐特征空间计算。若每个 $V$ 已选的包含可按轨道传递且稳定子保持 $i(V)$ 及 $K_V$ 的同构类，则 $z$ 等变，(1) 逐特征空间直接成立。特别当 $\nu^q$ 逐对象固定且 $\mathcal V$ 的轨长均为 $q$，从每个轨道的一项开始选择即可。取固定空间版本时各个集合大小换成轨道数，$\lambda$ 只在固定部分计算。若同一轨道的选取无法等变，则不得预设分组矩阵等变。

## 2　去掉一个直和项，检验普通核是否仍在清单

若 $U_i=V\oplus V'$ 且两项都非零，另取 $V'$ 为真切分。由投射盖限制 $b_i:W_i\to U_i$ 得到
\[
    0\to K\to W_i\xrightarrow{\operatorname{pr}_V b_i} V\to0,
                  \qquad K=\Omega(X_i/V') .                       \tag{2}
\]
相应的两个切分向量之差为 $\langle W_i\rangle-\langle V\rangle-\langle K\rangle$。此列同时被 $H,d_F$ 杀掉，普通组成向量也为零。在 $B$ 上它同样有普通短正合列。事实上 $FW_i\to FU_i$ 的像是 $FU_i\to T_i$ 的核，限制到 $FV'$ 非零因而已满，所以向 $FV$ 投影满。其核是 $FV'\to T_i$ 的核，即 $FK$。这里可把第一箭选为 $F b_i$ 的普通代表，依据极小弱核唯一性作源的换基。

写 $W_i=W_*\oplus W_0$ 使 (2) 的满射在第一项右极小，在第二项为零。则 $K=K_*\oplus W_0$。若 $K_*\in\operatorname{Fac}J$，必有
\[
                      K_*\subseteq W_*J,\qquad
                  \operatorname{top}W_*\simeq\operatorname{top}V .      \tag{3}
\]
因为 $K_*$ 由若干 $W(v)$ 生成（此处允许全部普通顶点）。每个分量复合到 $W_*$ 在稳定商中必为零。否则 $\Omega$ 对单模的正交性使其中一个不可分解块是同构，将给出被满射杀掉的直和项。故复合落入 $W_*J$。反向不能从顶同构自动得到 $K_*\in\operatorname{Fac}J$。若有若干不同的被略项 $V$ 满足 $K$ 的直和项已在 $\mathcal C$，且所取 $V$ 上的 $K$ 项依一个严格次序下降，则这些差列同时整独立，可以并入 (1) 的关系矩阵后取联合秩。

## 3　留在有限清单内的全部含根基切分

本节改用 $\mathcal D=\operatorname{ind}\operatorname{Fac}J_A$ 的全部坐标，$A$ tame。给非单标号 $X_i$ 设 $T=\operatorname{top}X_i$。对半单子模 $T'\subsetneq T$，令 $N$ 为逆像。则
\[
  N\in\operatorname{Fac}J_A
   \ \Longleftrightarrow\
  T'=\sum_\alpha\operatorname{im}(W(v_\alpha)\to X_i\to T),          \tag{4}
\]
其中取有限支任意模箭，$v_\alpha$ 遍历全体普通点。必要性由满射。充分性用 $U_i\in\operatorname{Fac}J_A$，把其生成箭与所取各箭合并。在 (4) 中这些箭的顶分量可以完全在稳定范畴内计算，原因是约化模间经投射的箭杀顶。于是 $\Omega(X_i/N)=\Omega(T/T')$ 也在清单内。两个切分之差在普通组成向量上恰给出
\[
 D_A\big(\langle N\rangle-\langle\Omega(X_i/N)\rangle-j(e_i)\big)
                       =C_A[T'] .                                  \tag{5}
\]
这里 $D_A$ 记按 $A$ 的普通组成向量线性延拓。故[第 14 稿 (4)](../../tame/14-finite-relations.md) 中的 $b$ 至少是 (4) 全部可达到的 $C_A[T']$ 的联合秩。这个秩可以不构造 $N$ 而求出。不能再把这些行中已落在 $\ker D_A$ 内的关系重复扣除。

尤其当 $W(v)$ 的顶有两个不同单标号 $a,b$ 时，对线性空间 $H(W(v),X_i)$ 取复合到 $T$ 后的两块线性映射。若两核不同，至少有一个单独的标号可由一支箭达到。若两核互不包含则两者均能单独达到。若两核相同且映射非零，一支非零顶箭同时给出 $a,b$，在按 (5) 计数时只得 $C_A(e_a+e_b)$ 一列。所有这些说法都要再检查所得 $T'$ 真小于 $T$。取等长轨道时将可达到的列沿轨道求和作固定部分的下界。

## 4　两个检验的区别

(1) 的主元来自不同直和项。这些切分都在根基内，故其差的普通组成向量为零。式 (5) 使用的是含根基的真子模，在 $\ker D_A$ 之外提供方向。取共同清单后两组中普通组成向量非零且独立的部分可以同时计数。自然配对把 $H(X_j,U)$ 的秩换到 $H(X_i/U,\nu X_j)$，不会将这个秩变成两倍。中间箭任意跨顶分量都非零的断言也未用。

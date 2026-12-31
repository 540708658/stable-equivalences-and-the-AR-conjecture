# Okuyama 变异的投射分解秩公式与负惯性指数

2026 年 12 月 27 日。本文控制两族单模之间经投射分解的箭。改变一端的单模基时，整端秩的变化可以在一个小角代数上精确计算，角上使用的是通常模的限制和余合痕。定理允许任意自入射代数和任意 Nakayama 稳定顶点集。到计数一步才使用 tame。

## 1. 角上的精确变化

仍取基本代数的右模，删去半单块和稳定孤立块。用 $p_A(M,N)$ 数经投射分解的箭，$d_A$ 数通常组成向量，$\Sigma_A=\Omega_A^{-1}$。设 $E$ 是 Nakayama 稳定的一组顶点，$e$ 为其幂等元和，$f=1-e$，$K=C_{eAe}$，$P$ 为 $E$ 上的 Nakayama 置换矩阵。$K^{\mathsf T}=KP=PK$。角代数 $D=eAe$ 是自入射的，$e_iD=P_i e$ 的单底为 $S_{\pi^{-1}i}e$，因为 $E$ 对 $\pi$ 稳定，且每个非零子模都能在 $A$ 上乘到该底，末端乘 $e$ 仍非零。内射性也可由投射的 Nakayama 对偶限制到角上看出。特别 $\operatorname{soc}D=e(\operatorname{soc}A)e$，约化模限制后仍约化。

相对于 $f$ 上的单模作 [Dugas，§5，(5.1)、(5.3) 及 Corollary 5.2](https://arxiv.org/pdf/1207.7338#page=11) 的 Okuyama 变异。记新代数为 $A'$，从旧端到新端的导出等价及诱导的稳定等价均记 $G$。约定 $G^{-1}(P'_i)=P_i[-1]$ 对 $i\in E$。故 $e'A'e'=D$，其中 $e'$ 取同标号，角上的识别经由该投射复形的端环。新端自入射且标号上的 Nakayama 置换不变，由倾斜复形各项的置换及逼近极小性可见。对约化模 $M$ 定义列
\[
                  u_M=d_D(Me),\qquad v_M=d_D(\operatorname{soc}_D Me).
\]
下文 $GM$ 只取稳定像的约化代表。对任意两个约化模都有
\[
 \begin{split}
 (GM)e'&\simeq\Sigma_D(Me),\\
 p_{A'}(GM,GN)-p_A(M,N)
    &=v_M^{\mathsf T}K v_N-u_M^{\mathsf T}v_N-v_M^{\mathsf T}P^{-1}u_N\\
    &=p_D(\Sigma_D Me,\Sigma_D Ne)-p_D(Me,Ne).                         \tag{1}
 \end{split}
\]
因而可以直接迭代。连续对同一组标号作 $j$ 次这种变异，最后一行只把两个 $\Sigma_D$ 换为 $\Sigma_D^j$。逆变异给负次，同一识别下成立。

这里没有假定通常的角限制把一切投射送到投射，它一般不具备这个性质。$M$ 的约化代表是公式的一部分。

## 2. 证明数值公式

设新单模在旧稳定范畴中的原像族是 $R_i$。按上述 Dugas 公式，
\[
 R_i=(\operatorname{rad}P_i)eA\quad(i\in E),\qquad R_i=S_i\quad(i\notin E).
\]
在导出层第一种对应 $(P_i/R_i)[-1]$。确实，从 $S_i[-1]$ 到支撑在 $f$ 上的模 $Z$ 的箭由 $\operatorname{Hom}(\operatorname{rad}P_i,Z)$ 给出，唯一经过商 $\operatorname{rad}P_i/R_i$，这正给出极小逼近及其锥。$R_i$ 含 $P_i$ 的底，故内射包为 $P_i$。$P_i/R_i$ 向 $N$ 的箭等于 $Ne_i$ 中被 $e_i(\operatorname{rad}A)e$ 消掉的元素。因此
\[
       p_A(R_i,N)=u_{N,i}-v_{N,i}\quad(i\in E).
\]
在 $f$ 上则为零。特别 $R_i e=\operatorname{rad}(P_i e)$，其 $D$ 底在 $\pi^{-1}i$。

按 $E,f$ 排行列，记 $P_f$ 为其余置换，$P_A=P\oplus P_f$。记
\[
 C_A=\begin{pmatrix}K&L\\L^{\mathsf T}P^{-1}&C_f\end{pmatrix},
 \quad D_R=(d_A R_i)_i=\begin{pmatrix}K-I&0\\R&I\end{pmatrix},
 \quad U=(p_A(R_i,R_j))_{ij}=\begin{pmatrix}K-I-P^{-1}&0\\0&0\end{pmatrix}.
\]
由[第 17 稿](17-before-cartan.md)和[第 24 稿 §2](24-nakayama-positivity.md)，令
\[
 \mathcal M=\begin{pmatrix}C_A&D_R\\D_R^{\mathsf T}P_A^{-1}&U\end{pmatrix},
 \qquad
 \Phi(N)=(d_A N,\ u_N-v_N,\ 0)^{\mathsf T},
\]
末式按块拼成列。则 $\mathcal M^{-1}\Phi(N)$ 的后半是 $d_{A'}(GN)$，且
\[
  p_{A'}(GM,GN)=p_A(M,N)-
       \Phi(M)^{\mathsf T}\operatorname{diag}(P_A^{-1},P_A^{-1})
                  \mathcal M^{-1}\Phi(N).
\]
要核对最后的相对量正是实际秩，只需沿新端任意普通组成列逐层用第 24 稿 (2)。两者都在新单模处为零，每一步增量均是同一个稳定核维数。

写 $\mathcal M^{-1}\Phi(N)=(a,b,x,y)^{\mathsf T}$。最后一行给 $b=0$，第一行减第三行给 $P^{-1}(a+x)=v_N$。故
\[
     x=KP v_N-u_N,\qquad a=P v_N-x,\qquad
     y=d_{A'}(GN)|_f=d_A N|_f-L^{\mathsf T}v_N+
                                  (L^{\mathsf T}P^{-1}-R)x .
\]
代入即得 (1) 的第一条数值等式。第二条数值等式可以在 $D$ 上取 $E$ 为全部顶点重复此计算，此时 $G=\Sigma_D$。也可用余合痕短列两次直接展开。

## 3. 证明模同构并检查投射补项

在导出范畴取 $G(M)$ 的极小有下界内射分解 $I^\bullet$。倾斜复形在次数零、一，故 $G(M)$ 只有 $-1,0$ 次可能有上同调，$I^\bullet$ 从 $-1$ 次开始。用 $G^{-1}P_i'=P_i[-1]$ 计算上同调在 $e'$ 上的限制，得到
\[
                  H^{-1}(I^\bullet)e'=Me,\qquad H^0(I^\bullet)e'=0 .
\]
这是角模同构，因 $P_i[-1]$ 之间的箭就是角上的原箭。

$I^{-1}$ 的第 $i$ 种内射重数按底标号是 $\dim\operatorname{Hom}_{D^b(A')}(S'_i,G(M)[-1])$，极小性保证从单模来的箭在微分后为零。按 §2 对导出原像的计算，此数在 $f$ 上为零，在 $E$ 上为 $v_{M,i}$。所以 $I^{-1}e'$ 是 $Me$ 在 $D$ 上的内射包，包含是本质的，因为两者底重数相同。设 $Z=\ker(I^0\to I^1)$。于是有
\[
             0\longrightarrow Me\longrightarrow I^{-1}e'
                         \longrightarrow Ze'\longrightarrow0 .
\]
用 $I^{-1}\to Z$ 截断后模去完美复形，$Z$ 就代表稳定像 $GM$，可能另含投射项。上列给 $d_D(Ze')=KP v_M-u_M$，已与 §2 的 $d_D((GM)e')$ 完全相等。故删掉的投射项在角上的限制为零。这样得到 (1) 的模同构，迭代有据。

## 4. 负惯性指数与计数

设实际加性稳定等价 $F$ 从 tame 自入射 $A$ 到任意自入射 $B$，令 $X_i=F^{-1}T_i$，$Y_a=FS_a$。置
\[
                  U_{ij}=p_A(X_i,X_j),\qquad V_{ab}=p_B(Y_a,Y_b).
\]
用帽号表示在归一化的 Nakayama 轨道和基上取限制，$n_0,m_0$ 分别为两端单模轨道数。以 $i_+,i_-$ 记实对称矩阵的正负惯性指数。则
\[
 \boxed{\quad i_+(\widehat U)=i_+(\widehat V),\qquad
     m_0-n_0=i_-(\widehat U)-i_-(\widehat V).\quad}                  \tag{2}
\]
特别 $m_0\le n_0+i_-(\widehat U)$。若已知端 $\nu$ 逐对象固定，或两端单模有相同统一轨长，可由此直接限制单模总数。

证明。由[第 18 稿](18-signature.md)及[第 19 稿 §4](19-graded-signature.md)的归一化计算，折叠的对称矩阵 $\mathcal B$ 惯性为 $(n_0,m_0)$。其后 $m_0$ 维坐标子空间 $W$ 上是 $\widehat U$，正交补在逆矩阵的前 $n_0$ 个列向量基上是 $-\widehat V$。两限制的根基均为 $W\cap W^\perp$。把这个交及其对偶去掉形成双曲块，或取非退化部分后算剩余维数，得
\[
 n_0=i_+(\widehat U)+i_-(\widehat V)+\dim(W\cap W^\perp),\qquad
 m_0=i_-(\widehat U)+i_+(\widehat V)+\dim(W\cap W^\perp).
\]
分别与 $\widehat V$、$\widehat U$ 的总维数比较即得 (2)。

可以对 $A$ 作任意串上述变异而保持 $B$ 不动，每一步已知端仍 tame，等价仍是加性的，$n_0,m_0$ 不变。因此 (2) 中作为上界的负惯性指数可以对所有这些变异取最小值。(1) 使单个角的整个移位轨道可在原端计算。若另有 $m_0-n_0\in q\mathbb Z$，则只需某个结果上 $i_-(\widehat U)<q$ 即得 $m_0\le n_0$。这里 $q$ 表示已证明的整除数。

## 5. 最小二点角上的检验

设 $A$ 弱对称，所取两个点的 Cartan 块为 $\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$。两个方向各取一个非零根基元素，它们的两个乘积都是非零单底，因为投射的 Hom 对偶非退化。角代数因此是两点定向圈模去全部三步路径。约化限制 $X_i e$ 是两个单模和两种长二模的直和，记重数分别为 $a_i,b_i,r_i,s_i$，后两种按起点一、二排列。$D$ 上经投射分解的箭只在两种长二模之间、不同方向时各有一维，其余全零。余合痕把单模与长二模交换，两个方向可能互换，但下式不受影响。由 (1)，变异把 $U$ 换为
\[
              U'=U+a b^{\mathsf T}+b a^{\mathsf T}
                        -r s^{\mathsf T}-s r^{\mathsf T}.             \tag{3}
\]
所以不能只数两边互补路径各自非零的次数，限制中同时出现的单模直和项会抵消下降。

在[第 27 稿](27-filtered-obstruction.md)八面体球面的那个实际族，取第 2 节的两个点 $i,k$。两件非单标号各限制为一种长二模，方向相反，其他标号限制全零。(3) 把唯一一对非零的非对角元同时消掉，负惯性指数从一降到零。反过来，原单模族作一次相同变异会从零增至一。这两种情况都是真实稳定等价的例子。

**边界。** 本稿没有证明每一族标号都能通过变异使 $\widehat U$ 半正定。若每个非对角位置均为零，则还有直接计数法。任一顶点 $a$ 都在某个 $X_i$ 的顶和某个 $X_j$ 的底上出现，因为两向检测。若 $i\ne j$，沿 $X_i\to S_a\to X_j$ 的非零普通复合由稳定正交性必经投射分解，矛盾。因此每个顶点唯一对应一个标号，每个标号至少对应一个顶点，给出 $m\le n$。这个充分条件不要求 tame。


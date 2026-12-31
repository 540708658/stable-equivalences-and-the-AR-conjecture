# 稳定 Auslander–Reiten 猜想 · 证明导读与推广工具

[总导读](../START_HERE.json)　/　[排印版](Companion.pdf)　/　[LaTeX](Companion.tex)　/　[编号索引](../index/documents.jsonl)

## 1　多项式增长型的证明与复核顺序

固定代数闭域 $k$。代数均为有限维含幺 $k$ 代数，取有限维右模。
$\underline{\mathrm{mod}}\,A$ 表示模去经过投射模分解的态射所得的范畴，
$s(A)$ 表示非投射单模的同构类数。这里研究稳定等价下的计数问题。

**英文稿的主定理。** 若 $\underline{\mathrm{mod}}\,A$ 与 $\underline{\mathrm{mod}}\,B$
为 $k$ 线性等价，且 $A$ 具有多项式增长，则 $s(A)=s(B)$。
定理的表述不要求两端自入射，也不假设给定等价为三角等价或 Morita 型。

**复核状态。** 英文详证已写出全部论证。原稿首页保留审读提示，Part 14 和
Calculations A--F 仍待独立复核，主定理依赖这一分支。后面的 tame 推广是另行整理的研究稿。

### 如何读 55 页详证

| 位置 | 目标及转折点 |
| --- | --- |
| 第 1--2 页 | 用节点分离与 Frobenius 部分回到自入射情形。多项式增长在稳定等价和取幂等角下保持。第 2 页另述只要求原 Frobenius 部分有多项式增长的加强。 |
| Parts 1--3 | 在同一稳定范畴内比较两套单模。用可加结构恢复对象层面的平移与锥，再找相容管系。非周期对象由满足有界条件的管检出。 |
| Part 4，第 12 页 | 有选管且双向正交部分为零时，构造两套系统共用的遗传阿贝尔商。每套给出长度为 $2s$ 的满例外序列。 |
| Parts 5--9 | 若存在非零正交部分，以限制、完备化及实际余核构造参数族，得到指数下界，与多项式增长矛盾。 |
| Parts 10--13 | 无起始管时分析真角。借助相对 Cartan 正性、去底转移与分次签名，处理可删去无内箭轨道的情形。 |
| Part 14 及 A--F | 第 42--54 页。检查剩余轨道、根基层和乘法。尤其应核对从矩阵型及混合长短箭到指数增长商的每一步。 |

### 为什么还要研究一般 tame

记 $\mu(d)$ 为覆盖维数 $d$ 的不可分解模到有限例外所需的一参数族最少数。
Part 9 的式 (8) 在所构造的分支上给出常数 $C>0$，使充分大的 $n$ 满足

$$
                  \sum_{d\le Cn}\mu(d)\ \ge\ 2^n/n^3 .
$$

tame 只要求每个维数的族数有限，允许该下界。因此要继续计数，须读出正交部分的贡献。

> 主稿位于 01-proof。英文短稿为 4 页提纲，长稿为 55 页证明。以下 T 加数字表示 tame 笔记原编号，G 加数字表示 04-tools 中的专题编号。

## 2　正交部分怎样改变 Euler 配对

设 $A$ 连通、表示无限、基本、自入射且 tame。写 $\mathcal T=\underline{\mathrm{mod}}\,A$，
$H(X,Y)=\operatorname{Hom}_{\mathcal T}(X,Y)$，$h=\dim_k H$，$\Sigma=\Omega^{-1}$，
$\tau$ 为 Auslander–Reiten 平移，$\mathbb S=\Sigma\tau$。
一套标号指普通单模或实际稳定等价下另一端单模的约化原像。

### 选管与可见对象

令 $N_l(C)$ 为稳定管 $C$ 中准长 $l$ 的顶点之和，$b_C(Y)$ 为
$h(N_l(C),Y)$ 随 $l$ 的最终线性斜率。取非空、对移位封闭、已补全的相容管系，其加性闭包记为 $\mathcal U$。
相容指每条所选管 $C$ 对所有 $Y\in\mathcal U$ 有 $b_C(Y)=0$。
记 $\mathcal V$ 为无选管直和项的对象，$\mathcal W$ 为与 $\mathcal U$ 双向正交的对象。
称没有 $\mathcal U$ 或 $\mathcal W$ 中非零直和项的对象为可见对象。

### 有向信息

对 $X,Y\in\mathcal V$，令 $I(X,Y)$ 为被所有 $H(U,-)$ 消去的态射，$U\in\mathcal U$。
置 $D=H/I$，跨 $\mathcal U,\mathcal V$ 的定义按 Part 4 第 12 页的表延拓。写

$$
  d(X,Y)=\dim_k D(X,Y),\qquad \epsilon(X,Y)=d(X,Y)-d(Y,\tau X).
$$

令 $J(X,Y)=I(Y,\mathbb S X)^\perp$，取 Serre 配对下的正交补。限制
$M_X=H(-,X)|_{\mathcal W}$，记 $\Phi$ 为经有限个 $\mathcal W$ 上可表函子之直和分解的自然变换理想。对 $X,Y\in\mathcal V$，T276 给出

$$
 0\longrightarrow J(X,Y)\longrightarrow I(X,Y)
  \xrightarrow{\,f\mapsto M_f\,}\Phi(M_X,M_Y)\longrightarrow0 .
$$

因此在已选择管的射线上看不见的态射，仍可对正交部分起作用。

### 哪一步不能从 Part 4 照搬

在 $\mathcal F=\operatorname{mod}\mathcal T$ 中令 $h_X=H(-,X)$。对各管口 $U$ 的射线
$U_1,U_2,\ldots$ 取 $\Psi_U(L)=\varinjlim_l\operatorname{Hom}_{\mathcal F}(L,h_{U_l})$。
设 $\mathcal R=\mathcal F/\bigcap_U\ker\Psi_U$，$PX=\overline{h_X}$。
当 $\mathcal W=0$ 时，Part 4 的结论为 $\operatorname{rk} K_0(\mathcal R)=2s(A)$。

当 $\mathcal W\ne0$ 时，T277 得到 $\mathcal R$ 仍遗传，且 $X\in\mathcal V$ 时 $PX$ 为投射对象。
但 $\mathcal T/I\to\mathcal R$ 不满。若 $i$ 枚举一般方向，$r_C$ 为管秩，则

$$
 \operatorname{rk} K_0(\mathcal R)=\#\{i\}+\sum_{C\ \text{所选}}(r_C-1).
$$

此时不能把 $\epsilon$ 当作 $\mathcal R$ 的 Euler 形式。删去正交标号后，两层有向矩阵的单位上三角性只给出对象自由群上的独立性。满性失效发生在推广中，不影响 Part 4 原有的假设。

> 英文详证 Parts 1、3--5。T275 第 5 节按 T276 的修正版本阅读。原阿贝尔商、正交限制商与一般箭像的核应分别核对，见 T276--277。

## 3　带正交修正项的计数

本页假设 $\mathcal W\ne0$。所列结果保留各稿的前提，尚待独立复核。
对一张有限清单中的可见 $X,Y$，记 $Q(X,Y)=\epsilon(X,Y)+\epsilon(Y,X)$。
方向按一般管口求值的等价类划分，采用 Part 4 的定义。令
$v_C(X)=(h(U,X))_{U\text{ 为 } C\text{ 的口}}$，各坐标之和为 $b_{i(C)}(X)$。

### 从余维到计数

将可见限制模去 $\Phi$，在属于正交部分的正规化点上取完整矩阵格。
令 $\delta_{\mathcal W}(X,Y)$ 为这些格的直积模掉实际同时像的维数，
$\Delta_{\mathcal W}(X,Y)=\delta_{\mathcal W}(X,Y)+\delta_{\mathcal W}(Y,X)$。
不同点间可能有共同的标量条件，必须先取直积。T237 给出

$$
\begin{aligned}
 Q(X,Y)={}&2\sum_i b_i(X)b_i(Y)-\Delta_{\mathcal W}(X,Y)\\
 &-\sum_{C\ \text{所选}}\bigl(b_{i(C)}(X)b_{i(C)}(Y)-v_C(X)^t v_C(Y)\bigr).
\end{aligned}
$$

T275 将有限表中的不可分解项限制为总秩一或二。记 $n_t(X)$ 为点 $t$ 的矩阵秩，
$m_P(X)$ 为项 $P$ 的重数，$\ell_a=m_P-m_{P'}$ 为配对 $a=\{P,P'\}$ 的重数差。
则

$$
 \Delta_{\mathcal W}(X,Y)=\sum_t n_t(X)n_t(Y)
 -\sum_{P\text{ 为未配秩一项}}m_P(X)m_P(Y)-\sum_a\ell_a(X)\ell_a(Y).
$$

这只计算了对称化。恢复有向余核还需要 T276、T278 的平移方向。

### 两种选法必须分开

称对每个固定周期对象斜率为零的管为 (B) 管。存在非周期对象时，先取全部 (B) 管。
每个方向至多一条非齐次管，以它为主管，否则任选一条齐次管。T280 式 (5) 给出

$$
             \boxed{2s=\operatorname{rk} K_0(\mathcal R)+a+d_0+2z_w.}
$$

$a$ 为只占一个主管口位置的可见标号数，$d_0$ 为重复占用的位置数，
$z_w$ 为正交标号数。正增长率使用 T182、T185 的严格正性，不能略去。

扩大为极大相容管系后，T288 式 (4) 的写法为

$$
             \boxed{2s=\sum_{i\ \text{正}}r_i+a+d+2z_0.}
$$

正方向来自 (B) 管，$r_i$ 为其主管秩。$a,d$ 只计算非周期标号对正方向的单位置占用和重复位置。
$z_0$ 为所有不在 (B) 管中的周期标号数，可能包括新选管、周期可见和正交标号。
全周期时该式退化，不能据此收尾。

> T237 见 G14。T275、T280、T288 分别给出矩阵条件、两种平移行为及混合方向。两套系统的修正项之和相等仍待证明。

## 4　从正交分量回到实际单模

### 整数坐标的来源

在极大相容选管且 $\mathcal W\ne0$ 的条件下，按 T288 记 $E_i$ 为方向 $i$ 上属于正交部分的正规化点集。对可见标号，将口列减去均值后，方向上的剩余系数为

$$
               k_i=2-|E_i|-\sum_{C\in\mathcal U_i}(1-1/r_C).
$$

T280、T288 区分以下三种情形。

| 方向 | $|E_i|$ | 非齐次选管 | $k_i$ |
| --- | --- | --- | --- | --- | --- |
| 正方向 | 1 | 至多一条，主管秩 $r_i$ | $1/r_i$ |
| 零方向 I | 2 | 无 | 0 |
| 零方向 II | 1 | 两条秩二管 | 0 |

对于 II 型，取两条秩二管各自的两口之差 $u,u'$。两者模二同余，故
$(u+u')/2,(u-u')/2$ 都是整数。连同正方向口坐标和各配对差，得到
$Q(X,Y)=(\alpha(X),\alpha(Y))$。未配秩一项在实际可见标号中消失。
T288 第 2 节还说明如何加入选管标号。每个非正交实际标号有两个不同的非零坐标，各为 $\pm1$。选管标号可能有负的口坐标。

### 两项可直接检查的进展

**局部周期与实际对象。** T283 在指定的有限表和限制商中构造 $\tau^2$ 到恒等函子的自然同构。
T284 论证正交标号位于秩二管口。T285 在全周期、极大相容选管且 $\mathcal W\ne0$ 时，进一步对满足 $d(X,X)=1$、$d(X,\tau X)=0$ 的可见不可分解对象恢复 $\tau^2 X\simeq X$。不能直接从局部同构推出整体自然同构。

**正交分量。** T287 按双向稳定 Hom 的无向连通性分解 $\mathcal W$。对一套实际单模，每个分量或者不含单模，或者恰有一条 Nakayama 轨 $\mathcal O$，分量为 $\operatorname{thick}(\mathcal O)$。两套系统的占用情况仍须比较。

T289 研究单侧删除 $\mathcal O$。令 $e$ 为保留顶点和，$D=eAe$，$W_j=e_jAe$，$j\in\mathcal O$。
将位于本分量且与 $M_{\mathcal O}$ 双向 $\Phi$ 正交的不可分解非可表限制项记作 $\mathcal L_{\mathcal O}$。这些项与角内相关管口对应。
若 $q=|\mathcal O|$，该稿式 (3) 在 $W_j$ 准长二或一时分别给出 $|\mathcal L_{\mathcal O}|=2q$ 或 $q$。

### 同一分量的两端比较

T290 的新论证给出，若一端放入长度 $q$ 的轨，则该分量中另一套检测族的每一件标号 $X$ 都满足 $\nu^q X\simeq X$。若两端都有标号，互换两端得到轨长互相整除，故贡献相同。仅一端放入标号时，尚须解释其贡献在哪里补回。

> 配对与扩张见 T278--282、T286。分量、角内管口和单轨周期见 T287、T289--290。删轨本身没有给出两端角代数之间的稳定等价。

## 5　不依赖表示型的重数与秩

本页起另取基本自入射代数 $A,B$ 和 $k$ 线性加性稳定等价
$F:\underline{\mathrm{mod}}\,A\to\underline{\mathrm{mod}}\,B$。
先去掉半单块与稳定孤立块，后者在两端贡献相同的单模数。只对余下部分记 $n=s(A)$、$m=s(B)$。
Part 1 在对象层面恢复 $\tau,\Omega,\nu$ 和态射的锥，不要求 $F$ 是三角函子。

### 两套实际标号

令 $S_a,T_i$ 分别为 $A,B$ 的单模，$X_i=F^{-1}T_i$，$Y_a=FS_a$ 均取无投射直和项的代表。
$[Z]_A$ 为组成重数列，$C_A$ 的第 $a$ 列为 $[P_a]_A$，$P_a$ 是 $S_a$ 的投射盖。
记 $\mathcal P_A(L,N)$ 为经投射模分解的箭空间，$p_A(L,N)=\dim_k\mathcal P_A(L,N)$。在 $B$ 上同理。
以下固定**源作行、靶作列**，令

$$
 D=([X_i]_A)_i,\quad E=([Y_a]_B)_a,\quad
 U_{ij}=p_A(X_i,X_j),\quad V_{ab}=p_B(Y_a,Y_b).
$$

这里 $U,V$ 为 $m$ 阶和 $n$ 阶矩阵，$D$ 为 $n\times m$，$E$ 为 $m\times n$。
本页 $D$ 与第 2 页的一般箭像无关。

### 重数缺额

对一套稳定正交砖族 $\mathcal X$，假设由扩张、有限直和和直和项生成整个稳定范畴。
在三角 $X_i\to Z\to Z'\to\Sigma X_i$ 中用非零首箭逐步抽层至零，记标号的重数列为 $d_{\mathcal X}(Z)$。
按 G01，令 $L$ 的第 $i$ 列为 $\mathbf e_i+d_{\mathcal X}(\Sigma X_i)$，
$K$ 的第 $a$ 列为 $d_{\mathcal X}(S_a)$。三角 $R\xrightarrow f S\to T\to\Sigma R$ 及普通模 $Z$ 满足

$$
\begin{aligned}
 d_{\mathcal X}(R)+d_{\mathcal X}(T)-d_{\mathcal X}(S)
    &= L\bigl(\dim_k\ker H(X_i,f)\bigr)_i,\\
 d_{\mathcal X}(\underline Z)&=K[Z]_A-L\bigl(p_A(X_i,Z)\bigr)_i .
\end{aligned}
$$

对于实际原像 $X_i$，有 $d_{\mathcal X}(\underline Z)=[F\underline Z]_B$，右侧取约化代表。
于是 $K=E$，$L=C_B^t$。转置来自 $\Sigma T_i$ 使用内射包。对两端各用一次得

$$
 ED=I_m+C_B^t U,\qquad DE=I_n+C_A^t V.
$$

### 秩差

另有 $UE=D^t V$、$VD=E^t U$，见下页。故 $E:\ker V\to\ker U$ 和
$D:\ker U\to\ker V$ 互逆。两核等维，得到

$$
                    \boxed{n-m=\operatorname{rk} V-\operatorname{rk} U.}
$$

秩取在有理数或实数域上。核等维本身没有证明秩相等。

> G01 式 (2)、(5) 与 G10 第一节。G02 用左模并把源放在列上，对照时需转置。G06--07 的相对情形改为模掉经过投射内射模分解的箭。

## 6　幺模矩阵及逆矩阵的四个分块

令 $P_A^{\nu},P_B^{\nu}$ 分别为 Nakayama 函子在单模上的置换矩阵。
简写 $R=P_A^{\nu}$，$S=P_B^{\nu}$，$\Pi=\operatorname{diag}(R,S)$。
若 $\operatorname{soc} P_a\simeq S_{\pi(a)}$，则 $R\mathbf e_a=\mathbf e_{\pi^{-1}(a)}$。
同样规定 $S$。因此 $\nu$ 置换与投射顶到底的置换**方向相反**。
投射上的 Nakayama 对偶给出
$p_A(L,N)=p_A(N,\nu L)$，故

$$
 C_A^t=C_A R,\quad C_B^t=C_B S,\quad U^t=US,\quad V^t=VR.
$$

列出 $Z_*=(P_1,\ldots,P_n,X_1,\ldots,X_m)$，令 $M_{ij}=p_A(Z_i,Z_j)$。
由 $p_A(P_a,X_i)=[X_i:S_a]$ 得

$$
 M=\begin{pmatrix} C_A&D\\ D^tR^{-1}&U\end{pmatrix},
 \qquad M^t=M\Pi=\Pi M .
$$

### 为什么可以在 wild 情形取整逆

令 $\phi(Y)=(p_A(Z_i,Y))_i$。对普通短正合列 $0\to L\xrightarrow f Z\to N\to0$，
经过投射的箭可沿满射提升，因而

$$
 p_A(Y,Z)-p_A(Y,L)-p_A(Y,N)=\dim_k\ker H(Y,f).
$$

在标号抽层的三角中，把中项加上投射以得到短正合列。对 $Y=X_j$，右侧因稳定正交及首箭非零而为零。对投射 $Y$ 也为零。逐层归纳，$\phi(Z)$ 都在 $M$ 的整列格中。
取 $Z=S_a$ 得前 $n$ 个标准列，再对 $0\to X_i\to I(X_i)\to\Sigma X_i\to0$
应用上式得到后 $m$ 个标准列。因此 $M$ 幺模。这一步尚未用同构类的参数维数界。

### 确认逆矩阵的方向

Part 12 的缺额计算给出 $(M^{-1}\phi(Z))_{\rm last}=d_{\mathcal X}(\underline Z)$，
逆矩阵右下块为 $-C_B^t$。取 $Z=S_a$ 得左下块 $E$。
为核对左上块，设

$$
        p(Y,Z)=p_A(Y,Z)-\phi(Y)^tM^{-t}\phi(Z).
$$

这一差在第二变量为标号或投射时为零。沿标号抽层，第二项可加，第一项的缺额如上。
在 $B$ 端，首箭是单模到约化模的非零稳定箭，由普通单射表示，商模无投射直和项。
Part 1 识别商的稳定对象，故 $p_B(FY,FZ)$ 具有相同缺额，在第二变量为单模时也为零。
归纳得 $p(Y,Z)=p_B(FY,FZ)$。取 $Y=S_a,Z=S_b$ 得左上块 $-V^t$。
由转置关系补齐

$$
             \boxed{M^{-1}=\begin{pmatrix}-V^t&E^t S\\ E&-C_B^t\end{pmatrix}.}
$$

取 $MM^{-1}$ 的左下块，用 $R^{-1}V^t=V$ 得 $UE=D^tV$。
交换 $A,B$ 并以 $F^{-1}$ 代替 $F$，同理得 $VD=E^tU$。

> 依据英文详证 Part 1、Part 12 的 Defects and unimodularity、G10--11。此处显式写出未取轨道和之前的分块，避免在非弱对称情形丢失置换。

## 7　逐个 Nakayama 特征空间的惯性公式

本页与下页是按主稿和 G10--13 整理的推论，供独立复算。矩阵元素都是整数，
以下在复数上使用标准 Hermitian 内积，和底域的特征无关。

令 $\lambda$ 遍历 $R,S$ 的特征值之并，$A_\lambda=\ker(R-\lambda I)$、
$B_\lambda=\ker(S-\lambda I)$，维数分别为 $n_\lambda,m_\lambda$。缺少的空间取零。
选 $z^2=\lambda$，于是 $|z|=1$。由于 $M\Pi=\Pi M$，$M$ 与逆矩阵都保持
$A_\lambda\oplus B_\lambda$。下文各块均限制在对应特征空间上。由 $M^*=M\Pi$，

$$
 H_\lambda=z M\big|_{A_\lambda\oplus B_\lambda}
 \quad\text{为非退化 Hermitian 矩阵。}
$$

它的两个对角块是 $zC_A,zU$，逆矩阵的两个对角块是 $-zV,-zC_B$。
例如 $z^{-1}V^t=z^{-1}VR=zV$，这正是上页逆矩阵中转置的作用。

### 主块奇异时也能用的线性代数

令 $H$ 为非退化 Hermitian 形，$L$ 为第一段坐标子空间。
其 $H$ 正交补由 $H^{-1}$ 的后一组列向量张成，在该基下限制形是 $H^{-1}$ 的后一主块。
两限制的根基都等于 $L\cap L^{\perp_H}$，故零度相等。
分别取出两边的非退化部分后，剩下维数为根基维数两倍，含有该根基作半维全迷向子空间，
所以剩余部分是双曲形，签名为零。两限制形的签名之和因此等于 $\operatorname{sig} H$。

### 两次应用

以 $i_+,i_-,i_0$ 记正、负、零惯性指数，$\operatorname{sig}=i_+-i_-$。分别从两段坐标开始得

$$
\begin{aligned}
 \operatorname{sig} H_\lambda&=\operatorname{sig}(z C_A)-\operatorname{sig}(z C_B)=\operatorname{sig}(z U)-\operatorname{sig}(z V),\\
 i_0(z C_A)&=i_0(z C_B),\qquad i_0(z U)=i_0(z V).
\end{aligned}
$$

代入 $\operatorname{sig} L=\dim L-i_0(L)-2i_-(L)$，解得

$$
\boxed{\begin{aligned}
 n_\lambda-m_\lambda
   ={}&i_-(zC_A)-i_-(zC_B)\\
     &+i_-(zV)-i_-(zU).
\end{aligned}}
$$

对所有 $\lambda$ 求和才得到单模总数差。$\lambda=1$ 一般只计算轨道数。
若两端弱对称，只有 $\lambda=1$，取 $z=1$ 得

$$
    s(A)-s(B)=i_-(C_A)-i_-(C_B)+i_-(V)-i_-(U).
$$

> 本式分开显示 Cartan 形式和实际标号投射因子化形式的贡献。没有假定任一主块可逆或半正定，也没有据此证明两种贡献相抵。

## 8　奇数分次、删点与正性障碍

### 奇数单底次数给出的加强

设 $A$ 有整数分次，基本幂等元在零次。各投射盖的顶规范到零次后，单底同在一个奇数次数 $b$。
只对 $A$ 作此假设。Part 13 的开轨道及提升论证给标号分次，将最低次数置零。
以 $rZ$ 表示向上换度 $r$，令 $M(t)_{ij}=\sum_r p_{\rm gr}(rZ_i,Z_j)t^r$，
其中 $p_{\rm gr}$ 数保度且经分次投射分解的态射维数。分次抽层与对偶给

$$
 M(t)^{-1}\in M_{n+m}(\mathbb Z[t,t^{-1}]),\qquad
 M(t)^*=t^{-b}M(t)\Pi=t^{-b}\Pi M(t)\quad (|t|=1).
$$

对第 7 页的每个特征空间，$z e^{-\mathrm i b\theta/2}M(e^{\mathrm i\theta})$ 在
$0\le\theta\le2\pi$ 上连续、Hermitian 且非退化。端点互为负矩阵，签名恒定，故签名为零。于是

$$
 \boxed{\begin{aligned}
 n_\lambda-m_\lambda
   &=2\bigl(i_-(zC_A)-i_-(zC_B)\bigr)\\
   &=2\bigl(i_-(zV)-i_-(zU)\bigr).
 \end{aligned}}
$$

此推导不要求 $B$ 已分次或等价可分次提升。偶数 $b$ 时端点同号，上述推理失效。

### 半正定性在 wild 时确实失效

取三箭 Kronecker 箭图的路代数 $L$，平凡扩张 $A=L\ltimes D_k L$ 是对称代数，取次数 $0,1$。
商 $L$ 的表示 $(I,X,Y)$ 编码任意一对同阶矩阵的同时相似，给出自由二生成元代数模的全忠实正合嵌入。
故 $A$ 为 wild。此时

$$
       C_A=\begin{pmatrix}2&3\\3&2\end{pmatrix},\qquad
       (1,-1)C_A(1,-1)^t=-2 .
$$

这个例子只排除普遍半正定性。它没有给出稳定 AR 猜想的反例。

### 可以直接用于删点的公式

令 $e$ 为 Nakayama 稳定的顶点和，$D=eAe$。设 $k_e(X,Y)$ 为
$\mathcal P_A(X,Y)\to\operatorname{Hom}_D(Xe,Ye)$ 的核维数，$\zeta_e(X,Y)$ 为该核再模去其中经 $\operatorname{add}(eA)$ 分解的态射后的维数。G03 第 1 节给出

$$
 p_A(X,Y)=p_D(Xe,Ye)+k_e(X,Y)+k_e(Y,\nu X)-\zeta_e(X,Y).
$$

**尚缺的步骤。** 需用实际标号控制上述损失对负惯性的影响。重叠项不能省略，
单次变异的负惯性不单调。另一个问题是能否保留 Part 12 的二次扩张误差，直接比较两套系统中的贡献。两条思路都还没有给出一般计数定理。

> 分次见 G12、G16。角上的损失与非单调例子见 G03、G13。G08 的例子还表明，把实际标号扩大到任意测试对象可令配对秩失去统一上界。

# 局部 Frobenius 代数连通和的同时顶底限制与单列主理想

2026-12-16。独立推导，供复核。下文的分解只在去底商上要求。两个任意局部 Frobenius 代数的连通和是其中一种情形。先证一个不需要单列主理想的同时性结论，再用单列主理想排除全部多项系统。

## 1. 结论

取代数闭域 $k$ 上有限维基本非半单局部 Frobenius 代数 $A$，左模，$J=\operatorname{rad} A$，$I=\operatorname{soc} A=k\sigma$，$S=A/J$，$\mathcal T=\underline{\operatorname{mod}} A$。假设
\[
             J/I=\bar L\oplus\bar M                                     \tag{1}
\]
为两个非零双边理想的直和，且其中一个作为无幺代数有正整数分次。约定有正分次的是 $\bar L$。记 $L,M$ 为两理想在 $J$ 中的原像。

对非单不可分解无投射项模 $X$，写 $T_X=\operatorname{top}X$，$R_X=\operatorname{soc}X$，$t_X=\dim T_X$，$s_X=\dim R_X$。取 $N=L,M$，定义
\[
       a_N(X)=\dim\operatorname{im}((0:_X N)\longrightarrow T_X),
             \qquad
       b_N(X)=\dim R_X/(R_X\cap NX).
\]

**同时性。** 对任一不含 $S$ 的有限 weak SMS 中的每个成员，必恰有如下两种情形之一。
\[
 \begin{array}{c|cc}
              & a_L,\ a_M & b_L,\ b_M\\ \hline
      \text{第一种} &\text{均正}&\text{均零}\\
      \text{第二种} &\text{均零}&\text{均正}
 \end{array}                                                         \tag{2}
\]
若 $LM=0$，则所有成员必属同一种。只假设 (1) 时，若 $\operatorname{ann}(J^2)\subseteq J^2$，可在保留指定一个直和因子的同时更换另一个补，使 $LM=0$，因而也有整个系统的同时性。若 $\operatorname{ann}(J^2)\not\subseteq J^2$，已由 [一次生成元的定理](LOCAL-1a58f38ca5.md) 得到单项性。

**定理。** 在 (1) 下，另假设有 $x\in J\setminus J^2$，位于 $L$ 或 $M$，且 $xA$ 是单列右理想。置 $m=\dim xA$。当 $m\ge3$ 时，要求有 $y\in J$ 在 $A/I$ 中中心，满足
\[
                          xy\notin xJ^2 .                              \tag{3}
\]
则全部有限 weak SMS 恰为
\[
                             \{\Omega^q S\},\qquad q\in\mathbb Z .
\]
特别地，任意与 $A$ 普通稳定等价的有限维代数只有一种非投射单模。无需整个代数交换或对称，无需完整 SMS 的实现定理，特征不限。当 $A/I$ 交换时，(3) 对单列右理想自动满足。正分次的直和因子不必是含 $x$ 的一侧。

这里有限 weak SMS 意指有限稳定正交砖族，使每个非零稳定对象到其中某项有非零稳定映射。每次将全组同时施行 $\Omega^q$ 仍满足定义。均取无投射项的代表，故所有这些模都被 $I$ 消去。

## 2. 两个方向上的同时性

先证对 $N=L,M$ 分别有
\[
                            a_N(X)b_N(X)=0 .                           \tag{4}
\]
若两个数都非零，取 $Nv=0$ 而 $\bar v\ne0$ 于顶的向量 $v$，并取 $w\in R_X\setminus NX$。有 $z\in N\setminus J^2$，因为 (1) 的两个非零幂零直和因子各有非零的一次商。取 $J$ 上杀掉 $J^2$ 且在 $z$ 处取一的泛函 $\xi$，顶上在 $\bar v$ 处取一的泛函 $\ell$。把 $u\in J$ 的作用改为
\[
                     u_X+c\,\xi(u) w\ell\qquad(c\in k).
\]
所有二次乘积不变，因为 $R_X\subseteq JX$。所得均为无投射项的模。对 $c\ne0$，$z$ 的秩严格增加，因为 $zv=0$ 而 $w\notin zX$。这与 [有限弱生成给出的开集论证 §2](LOCAL-1a58f38ca5.md) 矛盾。

其次证明
\[
       a_L(X)=0\ \Longrightarrow\ b_M(X)>0,\qquad
       b_L(X)=0\ \Longrightarrow\ a_M(X)>0 .                           \tag{5}
\]
按 $\bar L$ 的正分次乘上 $c^d$，其中 $d$ 为齐次次数，固定 $\bar M$。这是 $A/I$ 的自同构。由同一开集论证，选可逆算子 $h$，使 $hz=c^d z h$ 对任意 $\bar L_d$ 的提升 $z$ 成立，且 $h$ 与 $M$ 的作用交换。设 $D$ 为最大齐次次数，可要求 $c^u\ne1$ 对 $1\le u\le D\dim X$ 均成立。即使底域为有限域的代数闭包，这也只排除有限多个值。

取一个出现在顶上的特征值 $\alpha$，使 $c^d\alpha$ 对 $1\le d\le D$ 均不在顶上出现。否则由顶上有限多个特征值走出一个圈，与 $c$ 的选取矛盾。在相应的广义特征空间中取非零顶向量的提升 $v$。若 $a_L(X)=0$，则 $Lv\ne0$。$Lv$ 是子模，全部位于上述 $c^d\alpha$ 的广义特征空间之和中。另一方面，在各广义特征空间中提升一组顶基，它们生成 $X$。$M$ 是理想且保持各空间，所以 $MX$ 只有顶上出现的特征值。故
\[
                            Lv\cap MX=0 .
\]
$Lv$ 含非零底，证明第一式。对 $D_k X$ 使用逆特征值和右模版本，即得第二式。的确，$a_N(D_kX)=b_N(X)$、$b_N(D_kX)=a_N(X)$ 由对偶取正交补直接得到。这里仅用同一缩放下的同构，不要求对偶后的系统给出另一侧的检测性。

由 (4)、(5)，若 $a_L=0$，则 $b_M>0$，再得 $a_M=0$ 及 $b_L>0$。若 $a_L>0$，则 $b_L=0$，再得 $a_M>0$ 及 $b_M=0$。这就是 (2)。

现设 $LM=0$。由 Frobenius 配对及维数，
\[
                  \{a\in A:La=0\}=M .
\]
若成员 $X$ 有 $a_L(X)>0$，取非零顶向量的一个被 $L$ 消去的提升。将它任意送到任一成员 $Y$ 的底，得到从顶到底的映射。该映射总经投射分解。对 $X\ne Y$ 用正交性，对 $X=Y$ 用其平方为零和稳定砖条件。所选提升在自由模中的像各坐标都被 $L$ 左乘消去，故落在 $M$ 中。于是 $R_Y\subseteq MY$，即 $b_M(Y)=0$，所有成员都属第一种。这就证明同时性。

## 3. 使一个方向的乘积在原代数中严格为零

假设 $\operatorname{ann}(J^2)\subseteq J^2$。先保留 $L$。令 $M'=\{a:La=0\}$，为双边理想，含 $I$ 且包含于 $J$。若 $z\in L\cap M'$，则 $Lz=0$ 且 $Mz\subseteq I$，故 $J^2 z=0$。由假设 $z\in J^2=L^2+M^2+I$，结合 $L\cap M=I$ 得 $z\in L^2+I$。因 $ML\subseteq I$，有 $Mz=0$，从而 $z\in I$。维数给出 $J/I=\bar L\oplus (M'/I)$，且 $M'/I$ 经投影同构于原 $\bar M$。

若需保留 $M$，取 $L'=\{a:aM=0\}$，同理得到 $(L'/I)\oplus\bar M$，而 $L'/I\cong\bar L$，仍有正分次。这两种做法只需要一个方向的交叉乘积为零。左右 $J^2$ 消去子相同由 Frobenius 对偶及 Nakayama 自同构保持 $J^2$ 得到。对原来的 (1)，分别保留 $L$ 或 $M$ 作此更换，便可知原两侧也分别具有同时性，再用 (2) 即可。

## 4. 从同时性到稳定 Hom 消失

若 $m=2$，则 $xJ=I$，于是 $xJ^2=0$，用前述一次生成元的定理即可。$m=1$ 不可能，因为 $x\notin J^2$ 而 $I\subseteq J^2$。设 $m\ge3$。由 (3) 和单列性，
\[
             xJ=xyA,\qquad xJ^d=xy^d A,\qquad
             xA=\langle x,xy,\ldots,xy^{m-1}\rangle_k .
\]
第二式由 $xJ^d=xyJ^{d-1}=yxJ^{d-1}$ 对 $d\ge2$ 归纳得到，使用 $[y,x]J=0$。因 $[y,A]\subseteq I$，有 $yx\equiv xy\bmod I$，以及 $y^j x=xy^j$ 对 $j\ge2$ 成立。于是 $Ax$ 含有 $m$ 个独立元 $x,yx,\ldots,y^{m-1}x$，它们张成 $xA$。由 Frobenius 完美配对 $\lambda((ax)b)=\lambda(a(xb))$，$\dim Ax=\dim xA$。故
\[
                Ax=xA,\qquad Jx=xJ,\qquad I=kxy^{m-1}.
\]
特别地，在任何被 $I$ 消去的模 $X$ 上，$xX$ 是子模，$JxX=yxX=xJX$。对 $xX$，被 $y$ 消去等价于被 $J$ 消去，因为 $Jx$ 由 $yx,\ldots,y^{m-1}x$ 张成。故
\[
          \dim xX/xJX=\dim(xX\cap R_X)=\min(t_X,s_X) .               \tag{6}
\]
前一等号数 $y$ 在 $xX$ 上的 Jordan 块，后一等号用 §2 中的扰动，令 $z=x$。若前两数严格小于 $t_X,s_X$，可取 $xv=0$ 的非零顶向量提升及 $w\in R_X\setminus xX$，再次迫使秩增加。

反设所有成员的所有合痕均非单。每一次合痕处，若为 (2) 第一种，就有被 $x$ 消去的非零顶向量提升。由 (6)，$t_X>s_X$。若为第二种，底不含于 $xX$，故 $t_X<s_X$。按 §3 和前述一次生成元的定理，可以假设每次整个系统的符号都相同。

选一次共同移位，使全组顶维数之和在所有整数次移位中最小。对移位后的每个成员 $X$，记 $K=\Omega X$。由于 $s_X=t_{\Omega^{-1}X}$，$s_K=t_X$，同时性给出
\[
                     t_X<s_X,\qquad t_K>s_K=t_X .                    \tag{7}
\]
取投射盖 $p:P=A^{t_X}\to X$，核为 $K$。在 $xP$ 中令
\[
                    R=K\cap xP,\qquad V=xK .
\]
由 (6)、(7) 得
\[
          \operatorname{soc}P\subseteq V\subseteq R\subseteq xJP .
\]
事实上 $(xK)\cap\operatorname{soc}K=\operatorname{soc}K=\operatorname{soc}P$，而若 $xu\in R$，则 $xp(u)=0$ 迫使 $p(u)\in JX$，故 $u\in JP$。

以下给出 [单列主理想计算 §3](LOCAL-9fbcd0d796.md) 在这里需要的非交换版本。由于 $y_X$ 是幂零的模自态射，稳定砖条件给出 $f:X\to P$ 使 $pf=y_X$。置 $h=y_P-fp$，则 $h(P)\subseteq K$ 且 $h|_K=y$。这里 $y_P$ 未必为 $A$-同态。但是
\[
                      h(xu)=x h(u)+(yx-xy)u\in V ,
\]
因为附加项在 $\operatorname{soc}P\subseteq V$ 中。$h$ 与左乘 $y$ 交换，故限制到 $xP$ 后是 $k[y]/(y^m)$-线性的。

把 $xP$ 写成 $k[y]/(y^m)$ 的 $t_X$ 份直和。取 Smith 基 $e_j$ 使 $R$ 的各项由 $y^{a_j}e_j$ 生成，其中 $1\le a_j\le m-1$。于是
\[
                    h(e_j)\equiv y e_j\pmod {y^{m-a_j} xP}.
\]
若 $2\le a_j\le m-2$，第 $j$ 分量与 $h(e_j)\in R$ 矛盾。若 $a_j=1$，则 $ye_j\in V$，因为 $y^{m-1}xP=\operatorname{soc}P\subseteq V$。若 $a_j=m-1$，相应生成元已经在底中。故 $R=V$。

取非零稳定对象 $Q=A/Ax$。按 $1$ 的像，有
\[
             \mathcal T(Q,X)
       \cong (\ker x_X)/\bigl(\{a\in A:xa=0\}X\bigr)
       \cong (K\cap xP)/xK =0 .
\]
第二个同构把 $p(u)$ 送到 $xu$ 的类，不要求 $x$ 在 $A$ 中中心。所有成员同时消失，与弱生成矛盾。因此某个共同移位包含 $S$。任一非零无投射项模到 $S$ 都有非零稳定顶商，故系统只有一项。反向由组成列及共同移位即得。

普通稳定等价将非投射单模组送到有限 weak SMS。此处只需加性等价，因无投射项模到普通单模的非零顶商不能经投射分解，且该单模不可能投射。至此定理得证。

## 5. 一个新覆盖的形状

任取有限维基本局部非半单 Frobenius 代数 $D$，以及
\[
                        B=k[x,y]/(x^2,y^m),\qquad m\ge3 .
\]
令 $A$ 为 $D,B$ 的连通和。具体地，先取两者到 $k$ 的纤维积，再商去两条选定底生成元之差。所得代数是局部 Frobenius 代数。两个根基交于共同的一维底，交叉乘积为零，在共同底上取一的泛函非退化。确切地说，非底的根基元至少有一侧分量不在底内，可用该侧的根基元左乘或右乘得到非零底元。若 $J(D)^2=0$，则 $J(D)$ 本身就是底，所得代数直接是 $B$，这种退化情形不在本例的 (1) 中。因此本例要求 $J(D)^2\ne0$。

$B$ 的去底根基有正分次。$xA=\langle x,xy,\ldots,xy^{m-1}\rangle$ 是单列，$y$ 在 $A$ 中中心，故定理适用。另一侧 $D$ 可以非交换，不要求任何分次。更一般地，可将 $B$ 换成任一有上述单列主理想和正分次去底根基的局部 Frobenius 代数。或者只要求 $D$ 的去底根基有正分次，把单列主理想放在未必有分次的另一侧。

为看出与 [由自身正次幂张成的判据 §4](LOCAL-18f919ca01.md) 的区别，可选 $D$ 为 $B$ 的另一份。此时 $\operatorname{ann}(J^2)\subseteq J^2$，因为在每一侧中，非零一次项可分别用 $y^{m-1}$ 或 $xy^{m-2}$ 乘到底。另一方面，对于任意 $u\in J\setminus J^2$，在一次层到二次层的乘法中，只要某侧的 $y$ 系数非零，与该侧 $x,y$ 的乘积就已给出秩二。若两侧的 $y$ 系数全为零，则 $u^2\in J^3$，但 $uJ\not\subseteq J^3$。两种情形都排除 $uA$ 由自身正次幂张成。若 $u\in J^2$ 且 $uA$ 由自身正次幂张成，则 $uJ=u^2 A\subseteq uJ^2$，Nakayama 引理给 $uJ=0$，也没有长度至少二的支路。

**复核边界。** (2) 对各次移位的意义是同一次内符号一致，未断言该种类与移位无关。(3) 只要求去底商中有相应中心元，不能从抽象单列性自动推出。去掉单列条件时，§2 的同时性仍成立，§4 的 (6) 与最后的 Smith 计算尚无一般替代。

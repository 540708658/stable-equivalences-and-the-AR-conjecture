# 等长角的自嵌入与任意项数的刚性 SMS

2026-12-16。研究稿。本篇分析一个两点伙伴会怎样改变**同一个**局部代数上的全部 SMS。只需要给定的等价和取角的同构，未假设每个 SMS 都由 Morita 型稳定等价实现。

设 $A$ 为代数闭域 $k$ 上长度 $L>1$ 的交换局部自入射代数，$B$ 为基本连通两点对称代数，点为 $e,f$。给定实际 Morita 型稳定等价 $\Phi:\underline{\mathrm{mod}}\,B\to\underline{\mathrm{mod}}\,A$。取右模。假设
\[
 eBe=A,\qquad C_B=\begin{pmatrix}L&Lq\\Lq&Lq^2+\varepsilon\end{pmatrix},
 \qquad \varepsilon=\pm1,\qquad q\in\mathbb Z_{>0}.
\]
两点均无环箭。设 $X=fBe$ 为稳定砖，写 $U=\Phi S_f$，$S$ 为 $A$ 的普通单模。假设 $\dim U$ 被 $L$ 整除，且等价在 $\mathbb Z/L$ 上由第一点给出的生成元映为 $\pm[S]$。本文把这些条件列出以方便单独核验。它们在特征零的[等长本原角论证](LOCAL-73e10e70cc.md)中由 $\delta_f=0,\ \delta_e=\pm1$ 给出。

**结论。** 在这样一个固定的 $A$ 上，对每个 $n\ge1$ 都有 $n+1$ 项的完整 SMS，各成员的一次自扩张均为零。这些系统可以安排成前 $n$ 项固定不动，每一步只把末项换成两项。前 $n$ 项的长度都被 $L$ 整除，末项长度模 $L$ 是 $\pm1$。前 $n$ 项还带有一个符号确定的整幺模形式。以下给出精确的秩一修正和各步的自由选择。

## 1. 全忠实自嵌入

对右 $A$-模 $Y$ 取中间延拓
\[
 cY=\operatorname{im}\big(Y\otimes_A eB\longrightarrow
                                   \operatorname{Hom}_A(Be,Y)\big),
 \qquad GY=\Phi(cY).
\]
由[双向取角](LOCAL-0f87993359.md) §1，$G$ 在稳定范畴上全忠实，其像是与 $U$ 双向稳定正交的全部对象。若 $\mathcal S$ 为完整 SMS，则 $\{U\}\cup G\mathcal S$ 仍为完整 SMS。没有要求 $G$ 与合痕交换。取 $i\in\mathbb Z$，以 $G\Omega^i$ 代替 $G$，两条性质都不变。

对任意 $Y,Z$，有单射
\[
     \operatorname{Ext}_A^1(GY,GZ)\longrightarrow
                              \operatorname{Ext}_A^1(Y,Z).             \tag{1}
\]
事实上，经 $\Phi$ 比较后，取 $e$ 分量。若以 $cY,cZ$ 为两端的扩张限制到 $e$ 后分裂，中间项的顶、底也仅支撑在 $e$ 上，故在 $c$ 的像中。此时限制后的截面由全忠实性提升，原扩张也分裂。还有
\[
 \dim\operatorname{Ext}_A^1(GY,U)=\dim\underline{\operatorname{Hom}}_A(Y,X),
 \qquad
 \dim\operatorname{Ext}_A^1(U,GY)=\dim\underline{\operatorname{Hom}}_A(X,Y).
                                                                    \tag{2}
\]
为此考察 $Y\otimes_A eB\to cY$ 的核。它被 $e$ 杀掉，因 $B/BeB=k$ 而为 $S_f$ 的直和。其 $f$ 分量为 $Y\otimes_A D_k X\to\operatorname{Hom}_A(X,Y)$ 的核。源维数为普通 $\operatorname{Hom}_A(Y,X)$ 的维数，像是经投射分解的映射，交换 $Y,X$ 不改变像的维数，由对称代数的换序配对即得。又 $Y\otimes_A eB$ 到 $S_f$ 的普通 Hom 和一次 Ext 均为零，因有只用 $eB$ 的投射呈示。于是得到第一式。对偶或用余诱导的余核得第二式。

任选整数列 $i_1,i_2,\ldots$，令
\[
     G_j=G\Omega^{i_j},\qquad H_0=1,\quad H_j=G_1\cdots G_j ,
      \qquad U_j=H_jU,\quad V_j=H_jS .
\]
函子从右向左作用。则
\[
                   U_0,U_1,\ldots,U_{n-1},V_n                       \tag{3}
\]
是完整 SMS，因从最右端起逐次利用上述构造。各 $U_j$ 由 (1) 刚性。末项若 $i_n=0$，则 $G_nS=\Phi S_e$，故也刚性。**以下构造一整条各项刚性的嵌套系统时取全部 $i_j=0$**。若只要求某个指定的 $n$，则前 $n-1$ 个移位可以任选，末次取零。任意末次移位仍有 (3) 及其余各项的刚性，不声称末项此时自动刚性。

在 $B$ 的稳定 Grothendieck 群中，$[S_f]=0$，因将第二个投射的列减去第一个投射列的 $q$ 倍得 $\varepsilon[S_f]$。而 $cY$ 的 $e$ 分量为 $Y$，故 $[GY]=\pm(\dim Y)[S]$。合痕改变符号，这就给出 (3) 的长度同余式。

## 2. 普通 Hom 的秩一修正

对任一可逆 Cartan 矩阵为 $C$ 的基本对称代数，记组成列为 $[Y]$，定义
\[
 D_C(Y,Z)=[Y]^{\mathsf T} C^{-1}[Z]-\dim\mathcal P(Y,Z).
\]
这里 $\mathcal P$ 是经投射分解的空间，$D_C$ 为对称双加性函数。换序配对可写成 $\langle y\alpha,z\beta\rangle=\lambda(\alpha(z)\beta(y))$，其中 $y\alpha:Z\to Y$，$z\beta:Y\to Z$ 均经代数本身分解，$\lambda$ 为对称化迹。由配对的一个变量可以任取 $z,\beta$ 得另一变量非零时必能检出，且两个变量可交换。换序的形式良定义，因为固定一个变量的分解时表达式只依赖另一变量的复合。这也给出 (2) 所用的维数等式。$D_C$ 对任一变量的投射直和项为零，可用在稳定分裂 Grothendieck 群上，不主张它对三角可加。

它在实际 Morita 型稳定等价下保持。为核对此点，取给出等价的双伴随双模 $N, D_k N$，设
\[
 N\otimes_A D_k N=B\oplus\bigoplus_{i,j}
                          (Be_i\otimes_k e_jB)^{a_{ij}} .
\]
对称代数可取对偶作双伴随，对偶给逆稳定等价。设 $\rho$ 为 $Y\mapsto Y\otimes_B N$ 在组成列上的矩阵，$R=(a_{ij})$。按双伴随，普通 Hom 维数的改变量为 $[Z]^{\mathsf T}R[Y]=[Y]^{\mathsf T}R[Z]$，因对称性及双模分解取对偶后 $R$ 对称，稳定 Hom 不变。因此 $\dim\mathcal P$ 也有同样改变量。代入 $B$ 的各对投射模，利用张量保投射得
\[
                       \rho^{\mathsf T} C_A^{-1}\rho=C_B^{-1}+R .
\]
确实左右各乘 $C_B$ 即是投射情形，且 $C_B$ 可逆。由此得 $D_{C_A}(\Phi Y,\Phi Z)=D_{C_B}(Y,Z)$。另由盖的短正合列有 $D_C(\Omega Y,\Omega Z)=D_C(Y,Z)$。可直接看 $\dim\mathcal P(\Omega Y,Z)=\dim\operatorname{Hom}(P_Y,Z)-\dim\operatorname{Hom}(Y,Z)$，从而
\[
       D_C(\Omega Y,Z)+D_C(Y,Z)=\dim\underline{\operatorname{Hom}}(Y,Z).
\]
由对称性及 Serre 对偶 $\underline{\operatorname{Hom}}(Z,\Omega Y)\cong D_k\underline{\operatorname{Hom}}(Y,Z)$ 即得同时移位的不变性。

在 $A$ 上省去下标 $C_A$，置 $b(Y)=D(Y,X)=q\dim Y-\dim\mathcal P(Y,X)$。$cY$ 的组成列为 $(\dim Y,\dim\mathcal P(Y,X))^{\mathsf T}$，因中间延拓的 $f$ 分量是经投射分解的映射。$c$ 在普通与稳定两种 Hom 上都全忠实，故不改变经投射分解的维数。由
\[
 (u,v)C_B^{-1}(u',v')^{\mathsf T}
        =uu'/L+\varepsilon(v-qu)(v'-qu')
\]
得到
\[
 \begin{aligned}
    D(U,U)&=\varepsilon,\\
    D(U,GY)&=-\varepsilon b(Y),\\
    D(GY,GZ)&=D(Y,Z)+\varepsilon b(Y)b(Z).                            \tag{4}
 \end{aligned}
\]
这里与 $S_f$ 的交叉普通 Hom 为零。式 (4) 也可理解为 $GY+b(Y)U$ 在分裂群中与 $U$ 正交，且两个这样的形式向量的配对为 $D(Y,Z)$。不能将减去的投射分解维数改成普通 Hom。

## 3. 整矩阵与实际伙伴

先不作任何新等价的构造。对系统 (3)，按所列顺序写出 $D$ 的矩阵 $D_n$。由 (4)，只用后列加前列的整数倍并作相应行变换，可将它化为
\[
             \operatorname{diag}(\underbrace{\varepsilon,\ldots,
                 \varepsilon}_{n},1/L).
                                                                    \tag{5}
\]
因为每步 $b$ 为整数，且移位不改变两项之间的 $D$。特别前 $n$ 项的子矩阵整幺模，符号由 $\varepsilon$ 决定。它们每项均为刚性且长度为 $L$ 的倍数。若 $d$ 为整个系统的长度列，普通 Hom 维数矩阵为
\[
                         I+dd^{\mathsf T}/L-D_n .
\]

进一步，(3) 整套可作为**同一个**实际 Morita 型稳定等价的全部单模像。这里给出理由，以免将任意完整 SMS 的实现当作已知。对任意一个基本对称代数 $D_0$ 到 $A$ 的实际等价 $\Psi$，可以套用[同时加点的证明 §4](LOCAL-ea53486200.md)，把原 $A$ 作为角放在本篇的 $B$ 中。这样得到一个代数 $B'$ 及从 $B'$ 到 $B$ 的实际稳定等价。其中新点单模像为 $S_f$，而其余单模像为 $c(\Psi L_i)$，$L_i$ 为 $D_0$ 的全部普通单模。该证明用的输入是角 $eBe=A$、$B/BeB=k$、$B$ 对称，及 $A\subseteq W=A\oplus P$ 依先前等价作出的分解，其中 $W$ 与 $D_0$ Morita 等价，$P$ 为投射双模。故同一扩角构造适用。变为右模只需对全部代数取对立。

为核对再迭代时的对称性，写 $B'=B\oplus(Be\otimes_A P\otimes_A eB)$，先不基本化。由 $X$ 为稳定砖，乘法 $Be\otimes_A eB\to BeB$ 同构，见[首次非零自扩张 §1](LOCAL-d720f5486a.md)。于是
\[
 B'e\otimes_W eB'=Be\otimes_A W\otimes_A eB
                      \xrightarrow{\sim} B'eB'.
\]
按 $W=A\oplus P$ 分解，第一部分是原同构，第二部分是恒等。取新本原幂等元 $g$ 表示商 $k$ 的点，可令 $g\le1-e$。取 $W$ 的全基本幂等元 $h$，基本化即取 $h+g$ 为角。这里在 $1-e$ 中除 $g$ 以外的投射都属于 $\operatorname{add}eB'$，因 $B'/B'eB'=k$。

置 $Y=gB'h$，视为右 $hWh\cong D_0$-模。上述乘法同构经 Morita 等价给出
\[
     hB'g\cong\operatorname{Hom}_{D_0}(Y,D_0),\qquad
     gB'h\otimes_{D_0} hB'g\cong\operatorname{rad}(gB'g).
\]
第一式由乘法配对给出，因为 $eB'\simeq\operatorname{Hom}_W(B'e,W)$，见同时加点证明或由 $B'e=Be\otimes_A W$ 和对称角的配对直接得到。$Y$ 稳定同构于 $\Psi^{-1}X$。确实，$(1-e)B'e=X\otimes_A W$ 在 $W$ 上经诱导得到，去掉了 $1-e-g$ 对应的投射直和项，基本化后即为所述对象。因此 $Y$ 为稳定砖，且无投射直和项。若有投射直和项，借助 $hB'g$ 的乘法配对，能把 $hB'$ 的非零投射直和项分裂进 $gB'$，与 $g$ 是新点矛盾。

由此基本化后得到的恰是对称代数的一点扩张
\[
           \begin{pmatrix}
             D_0 & Y^\vee\\
             Y   & kg\oplus(Y\otimes_{D_0}Y^\vee)
           \end{pmatrix},
 \qquad Y^\vee=\operatorname{Hom}_{D_0}(Y,D_0).
\]
乘法为求值及平衡张量，另外 $g$ 为第二角单位。它对称可由同时加点证明 §1 的迹直接检验。取 $D_0$ 的对称化迹 $\lambda$，第二角的张量上用 $y\otimes\alpha\mapsto\lambda(\alpha(y))$，并在 $g$ 上取零。张量到投射分解空间的核为一维，配对在该核上与 $g$ 非退化，因其对偶是恒等自映射的非零稳定类。其余配对由换序及对称化迹的非退化性给出。由此可以反复应用这一构造。

最后与 $\Phi$ 复合，新单模像正是 $U$。需要预移位时，先在 $\Psi$ 后复合 $\Omega_A^i$。此处合痕的实际 Morita 型实现可取正则双模的相应极小完全分辨率中的像。它两侧投射，与逆次合痕张量后稳定同构于正则双模，Krull–Schmidt 给出正则双模另加投射双模的分解。故逐次从内向外构造就实现 (3)。

## 4. Cartan 矩阵和可检验的限制

上述实现的 Cartan 矩阵就是 $D_n^{-1}$。在每一步，若旧 Cartan 矩阵为 $C$，$y$ 是 $Y$ 的组成列，则从右下角计算有
\[
             C'=\begin{pmatrix}
                     y^{\mathsf T}C^{-1}y+\varepsilon&y^{\mathsf T}\\
                     y&C
                 \end{pmatrix}.                                      \tag{6}
\]
最初 $C=(L)$。确实 $X$ 为稳定砖且 $\dim\operatorname{End}_A X=Lq^2+\varepsilon-1$，故 $D(X,X)=2-\varepsilon$。$Y$ 的同一数值由实际等价保持。于是新增角的维数为 $2+\dim\mathcal P(Y,Y)=y^{\mathsf T} C^{-1} y+\varepsilon$，这同时说明 $C'$ 可逆。旧点与新点的交叉列即为 $y$。在可逆情形，取全部单模，投射分解 Hom 都为零，由 §2 可知 $D_n$ 是其逆矩阵。还可直接在 (4) 中把 $b$ 的列写成 $C^{-1}y$ 再求逆，得到 (6)。因此这些伙伴同时保留一个等长角，Cartan 矩阵的行列式为 $\varepsilon^n L$。所有 $C$ 均具有整数合同对角形 $L,\varepsilon,\ldots,\varepsilon$。

**边界。** 这是从特殊两点伙伴推出的必要条件。它不产生第一个两点伙伴。单凭任意大小的正交族不能排除这里的情形，须使用完整生成、可同时实现、相互嵌套或整数配对等附加信息。尤其不应把第 14 项的无限半砖当作上述嵌套 SMS 的实例。

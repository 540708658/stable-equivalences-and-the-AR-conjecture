# 根基和合痕迹上的实际映射空间

项目 2，2026 年 12 月 28 日。基本有限维自入射 $k$ 代数 $A$ 无半单块，$k$ 代数闭，有限生成右模。$\mathcal T=\underline{\operatorname{mod}}A$，$\mathbb S=\Omega\nu$ 是稳定 Serre 函子。所有稳定对象取无投射直和项的代表。下文 §1–3 只用稳定正交，不要求等价、tame 或周期。目标是保留[共同切分稿 §3](StAR-tame-joint-cuts-2026-12-27.md)的数值配对背后的实际箭和复合。

## 1　两种子空间

取普通单模 $S_v$，令 $W_v=\Omega S_v$，$\mathcal S,\mathcal W$ 表示相应清单。写 $\mathcal D=\operatorname{ind}\operatorname{Fac}J_A$，$\mathcal D_0=\mathcal D\setminus\mathcal W$。以 $RZ$ 记到 $Z$ 的全部投射根基箭的像之和，$LZ=Z/RZ$。迹 $RZ$ 属于 $\operatorname{add}\mathcal D$，商 $LZ$ 半单。对 $\mathcal D_0$ 闭包中的 $V,V'$ 定义
\[
   \mathcal E(V,V')=\mathcal T(V,V')/[\mathcal W](V,V'),\qquad
   F(V)_v=\mathcal T(W_v,V).
\]
$F$ 是到按顶点分次的向量空间的加性函子。确实 $W_v$ 两两稳定正交，从 $W_v$ 到 $V$ 再到任何 $W_w$ 的复合为零，因为 $V$ 无 $W_v$ 直和项。故 $F$ 在商范畴上良定义。**不预设在整个商上忠实。**

给定没有单模直和项的约化 $X$，写
\[
    U_X=XJ_A,\quad K_X=R(\Omega X),\quad
    T_X=\operatorname{top} X,\quad B_X=\operatorname{soc} X,\quad
    A_X=L(\Omega X).
\]
将半单模与其按顶点分次的重数空间等同，分次线性映射记为 $\operatorname{Hom}_0$。有三角
\[
 \begin{split}
        \Omega T_X\xrightarrow{a_X}U_X\xrightarrow{u_X}X
                                  \longrightarrow T_X,\\
        \Omega A_X\xrightarrow{b_X}K_X\xrightarrow{v_X}\Omega X
                                  \longrightarrow A_X .             \tag{1}
 \end{split}
\]
$U_X,K_X$ 在 $\operatorname{add}\mathcal D_0$ 内，$v_X$ 是右 $\mathcal D$ 逼近，见[两次取迹稿 §§1–2](StAR-tame-two-traces-2026-12-27.md)。第一行从普通根基列旋转得到，第二行由迹列得到。

两支首箭在 $F$ 下分别给单射
\[
         T_X\hookrightarrow F U_X,\qquad
 0\longrightarrow A_X\longrightarrow F K_X
                   \xrightarrow{p_X} B_X\longrightarrow0 .         \tag{2}
\]
说明首个单射时直接使用 $\mathcal T(W_v,\Omega T_X)=\mathcal T(S_v,T_X)$。其前一项来自 $S_v\to X\to T_X$，因 $X$ 无单模项而为零。第二行同理，因为 $\operatorname{soc}(\Omega X)\subseteq K_X$。末端用 $\mathcal T(W_v,\Omega X)=\mathcal T(S_v,X)$ 和右逼近性。这两组数据记为 $P_X=(U_X,T_X)$ 和 $Q_X=(K_X,A_X)$，第二分量分别按 (2) 视为子空间。即使 $\Omega X$ 有单模项，推理仍成立。

## 2　矩形同构及一般误差

对这样的 $X,Y$ 定义
\[
  \theta_{XY}:\mathcal E(U_X,K_Y)\longrightarrow
                    \operatorname{Hom}_0(T_X,B_Y),\qquad
           f\longmapsto p_Y (Ff)|_{T_X}.                            \tag{3}
\]
映射在稳定范畴中由 $v_Y f a_X$ 取 $\Sigma$ 给出。设 $\mathcal I(M,N)$ 是稳定箭中同时在普通顶、普通底上为零的子空间。对约化模此定义良好。

**命题。** 对任意无单模、投射直和项的 $X,Y$ 有
\[
 \begin{split}
 \operatorname{coker}\theta_{XY}&\simeq[\mathcal S](X,Y)
                                       \quad\text{在 }\mathcal T\text{ 中},\\
 \ker\theta_{XY}&\simeq
       \mathcal T(X,\Omega Y)/[\mathcal S,\mathcal W](X,\Omega Y)
       \ \simeq\ D_k\mathcal I(\nu^{-1}Y,X).                         \tag{4}
 \end{split}
\]
因此若 $X_i$ 是任一 $\nu$ 稳定的稳定正交砖族的非单项，则
\[
 \boxed{\qquad
        \mathcal E(U_i,K_j)\xrightarrow[\theta_{ij}]{\ \sim\ }
                 \operatorname{Hom}_0(T_i,B_j)
                    \quad\text{对全部 }i,j .\qquad}                 \tag{5}
\]
特别地，$F$ 在这些矩形块上忠实。该结论不等于断言任意两个顶点分量可以非零地相乘。

**证明余核。** 从 $U_X$ 到 $\Omega Y$ 的每支稳定箭经 $v_Y$ 分解。故 (3) 的像等于从 $\mathcal T(U_X,\Omega Y)$ 到 $\mathcal T(\Omega T_X,\Omega Y)$ 的限制像，后者的余核正是 $\mathcal T(T_X,Y)\to\mathcal T(X,Y)$ 的像。到半单模的普通映射从顶分解，故等于所述理想。

**证明核。** 若 $v_Y f a_X=0$，则 $v_Y f=\gamma u_X$，其中 $\gamma:X\to\Omega Y$。反过来，任意 $\gamma$ 都可对 $\gamma u_X$ 经 $v_Y$ 取提升 $f$，两个提升之差经 $\Omega A_Y$ 分解。因此 $\gamma\mapsto[f]$ 给出到核的满射。若 $\gamma$ 经 $\mathcal S$ 分解，则 $\gamma u_X=0$。若 $\gamma$ 经 $\mathcal W$ 分解，则从该 $\mathcal W$ 项到 $\Omega Y$ 的箭可经 $v_Y$ 提升，故 $[f]=0$。反之，若 $[f]=0$，$\gamma u_X$ 经过某个 $W$ 分解。限制
\[
                   \mathcal T(X,W)\to\mathcal T(U_X,W)
\]
是同构。事实上 $\mathcal W=\mathbb S\mathcal S$，对偶映射是在底上取包含，$U_X$ 与 $X$ 具有同一底。故可从 $\gamma$ 中减去一个经 $W$ 分解的箭，使其在 $u_X$ 上为零，余下的箭经 $T_X$ 分解。即得第一个核公式。

在 Serre 识别 $\mathcal T(X,\Omega Y)=D_k\mathcal T(\nu^{-1}Y,X)$ 下，经 $\mathcal S$ 分解的子空间的零化子是后接任意 $X\to S$ 为零的箭，即顶上为零的箭。经 $\mathcal W$ 分解的子空间的零化子是预合成任意 $S\to\nu^{-1}Y$ 为零的箭，因为 $\mathcal W=\mathbb S\mathcal S$。取交完成 (4)。对所述正交族，$\nu^{-1}Y$ 仍在同一族，任何非零稳定箭都可逆，也就不能同时在顶底为零。经普通单模分解的箭也不可能是非单项的同构。得 (5)。

## 3　对角块与非对角复合

在 $\mathcal E$ 中取带子空间的对象 $(V,L)$，$L\subset F V$。从 $(V,L)$ 到 $(V',L')$ 的态射就是满足 $(Ff)L\subseteq L'$ 的 $f\in\mathcal E(V,V')$。由 (5)，从任何 $P_i$ 到任何 $Q_j$ 的这类态射为零，且全部线性障碍 $L\to F V'/L'$ 都能实现。

在两组各自内部有
\[
  \dim\operatorname{Hom}(P_i,P_j)
             =\dim\operatorname{Hom}(Q_i,Q_j)=\delta_{ij}.          \tag{6}
\]
比如 $P$ 组，保持子空间表示 $f a_i=a_j l$，由 (1) 可在第三项间补出稳定箭 $X_i\to X_j$。若 $i\ne j$ 它必为零，得 $u_j f=0$，所以 $f$ 经 $\Omega T_j$ 分解。若 $i=j$，减去补出箭的标量倍恒等即可归到前一情形。恒等在商中非零，因为 $U_i$ 非零且不含投射根基直和项。对 $Q$ 组使用 $\Omega X_i$ 完全相同。特别地，$F$ 在 $U$ 组、$K$ 组的全部内部态射空间上均忠实，因为若作用为零，已属于 (6) 的态射空间，且非零标量作用非零。这里 $K_i\ne0$ 用到迹包含全部单模子模，$F K_i\ne0$ 由 (2) 得到。

对任意 $Q_i\to P_j$ 的态射 $g$，仍可补出 $\Omega X_i\to X_j$。但该空间是 $\operatorname{Ext}^1_A(X_i,X_j)$，一般非零。不能沿用 (5)、(6) 的同一理由删去此块。其正向约束之一是，对每个 $f:U_j\to K_i$，若 $g$ 在 $F$ 上为零，则 $gf=0=fg$ 在 $\mathcal E$ 中成立，因为两组内部均已证明忠实。


## 4　真实子空间变动和同一中项的旗参数

现在假定 $A$ tame。给定约化 $Z$，不含 $W_v$ 直和项。令
\[
 V=RZ,\qquad a=[LZ],\qquad t=[\operatorname{top}Z],\qquad
 c_v=h_A(W_v,Z)=h_A(Z,\tau S_v).
\]
方括号取重数列。由 $RZ$ 包含全部单模子模和 $ZJ_A$，有 $t\ge a$ 且 $[FV]=a+c$。令 $e_F(V)$ 为 $\operatorname{End}_A V$ 在 $FV$ 上作用的像维数，定义
\[
                     q(Z)=e_F(V)-a^{\mathsf T}c .
\]
$Q_{vw}=\dim\operatorname{Ext}^1_A(S_v,S_w)$。若 $Z=0$，所有量取零。以下 $\xi_+,\xi_-$ 分别表示向量逐项的正部和负部的绝对值。

**定理。** 对任意实列 $0\le b\le c,\ 0\le d\le a$，且 $b,d$ 支撑不交，有
\[
 \boxed{\quad
 b^{\mathsf T}(c-t)+d^{\mathsf T}(a-c)
       \ \le\ q(Z)+\|b\|^2+\|d\|^2+d^{\mathsf T}Q b .\quad}        \tag{7}
\]
特别
\[
  \| (c-t)_+\|^2\le4q(Z),\qquad \|(a-c)_+\|^2\le4q(Z).              \tag{8}
\]
若 $t=a$，即 $RZ=ZJ_A$，且从 $(t-c)_+$ 的支撑没有箭到 $(c-t)_+$ 的支撑，则两平方和可直接相加。这最后两项假设不用于 (7)、(8)。

**证明第一步，变动的是全部扩张。** 先用整数 $b,d$，取 $l=a+b-d$。考虑
\[
 \mathscr A_l=\bigoplus_v\operatorname{Hom}_k(k^{l_v},F(V)_v)
       =\operatorname{Ext}^1_A\big(\bigoplus_v S_v^{l_v},V\big).
\]
每一点给出 $0\to V\to Z'\to S(l)\to0$，$S(l)=\bigoplus_v S_v^{l_v}$。同一组固定的 $V,S(l)$，两点代表同构的带子模对 $(Z',V)$ 当且仅当在 $\operatorname{Aut}V\times\prod_v\operatorname{GL}_{l_v}$ 同一轨道，该轨道维数至多 $e_F(V)+\|l\|^2$。后续只用非空开集，不要求每个点都来自极小逼近。起始的 $0\to V\to Z\to S(a)\to0$ 给出逐点单射，因而可以先按 $d$ 删除指定源方向，再按 $b$ 在所得像以外增加独立方向，得到 $l$ 的一个见证点。

**第二步，选择一个辅助中项。** 对上述见证点记删减时的中项为 $Z_-$，则 $Z_-\subset Z,\ Z_-\subset Z'$ 且 $Z/Z_-=S(d),\ Z'/Z_-=S(b)$。$R Z_-=V$，因为 $V$ 本来由投射根基生成，且 $RZ=V$。这个条件在 $\mathscr A_l$ 中固定 $S(a-d)\subset S(l)$ 后是开的。事实上它等价于每个连接映射
\[
     \operatorname{Hom}_A(W_v,S(a-d))\longrightarrow
                                   \operatorname{Ext}^1_A(W_v,V)
\]
均单，连接映射是将给定扩张沿箭拉回，对扩张类线性。另一方面
\[
       [V/Z'J_A]\le [V/Z_-J_A]\le t-a+Q^{\mathsf T}d .
\]
第一步因为 $Z_-J_A\subseteq Z'J_A\subseteq V$。第二步因为 $ZJ_A/Z_-J_A$ 是长一箭从被删的顶出发生成的半单模，它是 $\operatorname{rad}P(S(d))/\operatorname{rad}^2P(S(d))$ 的商。$[V/Z'J_A]$ 逐项的这个上界也在非空开集上成立，可在固定底空间用分块上三角矩阵记录扩张，根基像维数是矩阵秩。因此可在一个共同非空开集上保留两项性质。

**第三步，扣回同一份子模的重复旗。** 对开集中的点固定普通中项 $Z'$，记 $t'=[\operatorname{top}Z']$。辅助子模 $Z_-\subseteq Z'$ 由顶上的余维 $b$ 子空间给出，参数维数至多 $b^{\mathsf T}(t'-b)$。若要求 $RZ_-=V$，则选定 $Z_-$ 后 $V$ 唯一。反向对每个已实现的 $V$，在 $Z'/V=S(l)$ 内选择 $S(a-d)$ 的所有子空间。令 $Z_-$ 为其原像，$RZ_-=V$ 是上一步的非空开条件，故可行的旗维数恰为 $b^{\mathsf T}(a-d)$。于是给定 $Z'$ 时可行的 $V$ 的参数维数至多
\[
        b^{\mathsf T}(t'-b)-b^{\mathsf T}(a-d)
           =b^{\mathsf T}(t'-l)\le b^{\mathsf T}(t-a+Q^{\mathsf T}d).
\]
不要用 $RZ'\cap Z_-=RZ_-$ 代替这个证明。来自一个投射根基的多支顶分量可以同时进入新旧顶方向。

**第四步，取大重数。** 把 $Z,V,l,b,d$ 同时扩大 $p$ 倍。中项维数为原来 $p$ 倍，tame 的一参数定义按不可分解项拆分后给出有限多族，参数维数都是 $O(p)$。固定的 $p$ 下，旗、秩条件及模同构关系都是可构造的，可用各 Grassmann 簇的仿射图和换基矩阵记录。按中项代表和子模逐层计入参数维数，再计入第一步的轨道维数，得到
\[
 p^2 l^{\mathsf T}(a+c)
    \le O(p)+p^2\big(b^{\mathsf T}(t-a+Q^{\mathsf T}d)
                              +e_F(V)+\|l\|^2\big).
\]
其中 $e_F(V^p)=p^2e_F(V)$ 来自分块作用。除以 $p^2$ 取极限并代入 $l=a+b-d$，利用 $b^{\mathsf T}d=0$ 得 (7)。分母清去后同一证明适用于有理数，再用连续性。分别取 $b=(c-t)_+/2,d=0$ 及 $b=0,d=(a-c)_+/2$ 得 (8)。若要同时取这两个值，必须保留 $d^{\mathsf T}Q b$；在 $t=a$ 且所述箭不存在时，该项为零。


## 5　从正交系统扣除不可见的一次扩张

给定稳定正交砖族 $Z_i$，不含 $W_v$，允许 $Z_i$ 为普通单模。按列写 $T=(t_i)$、$C=(c_i)$、$L=(a_i)$，记 $V_i=R Z_i$，令
\[
  N_{ij}=\dim\ker\big(\mathcal T(Z_i,\Sigma Z_j)
                               \to\mathcal T(V_i,\Sigma Z_j)\big).
\]
若 $Z_i$ 是实际等价的单模原像，$N$ 就是相对遗传商的箭数，见[迹商稿](StAR-tame-trace-quotient-2026-12-27.md)。下面的估计对没有这个假设的正交族也成立。

**命题。** 对任意实列 $x\ge0$，(7) 可用于 $(a,c,t)=(Lx,Cx,Tx)$，把 $q$ 换为 $x^{\mathsf T}(I-N)x$。特别
\[
 \boxed{\quad
    \|[(C-T)x]_+\|^2 + 4x^{\mathsf T}Nx\le4\|x\|^2 .\quad}           \tag{9}
\]
第二组正部 $[(L-C)x]_+$ 有同样的不等式。原变量里 $C_{vi}-T_{vi}=h_A(Z_i,\tau S_v)-h_A(Z_i,S_v)$。这比只控制平移差多扣去 $4x^{\mathsf T}Nx$。若 $Z_i$ 也非单，可在反代数用 $Z'_i=D_k\Sigma Z_i$。此时 $Z'_i$ 不含反代数的投射根基，$t'_i=c_i,\ c'_i=t_i$，故对负部得到同样的界，但一次扩张矩阵要换为 $N'$。

**证明。** 对每对 $i,j$ 考虑 $F$ 所见的 $\operatorname{Hom}_A(V_i,V_j)$ 的像 $E_{ij}$。由 §3 同一证明，取其中保持 $a_i\to a_j$ 的映射，维数正是 $\delta_{ij}$。具体地，从三角 $\Omega LZ_i\to V_i\to Z_i\to LZ_i$ 补出 $Z_i\to Z_j$，减去可能的标量恒等以后，原箭经 $\Omega LZ_j$ 分解，因 $V_i$ 没有 $W_v$ 直和项，该箭在 $F$ 上为零。非零标量恒等在 $F$ 上非零，因为 $F V_i\twoheadrightarrow(h_A(W_v,Z_i))_v$ 对应的向量空间，而 $W_v$ 的全体检测稳定对象。

从 $E_{ij}$ 到 $\operatorname{Hom}_0(LZ_i,FV_j/LZ_j)$ 的限制再投影映射，余核维数为 $N_{ij}$。事实上 $FV_j/LZ_j$ 的各点是 $\mathcal T(W_v,Z_j)$。$V_j\to Z_j$ 是右逼近，故像等于 $\mathcal T(V_i,Z_j)\to\mathcal T(\Omega LZ_i,Z_j)$ 的像，接长正合列即得。因而
\[
                 \dim E_{ij}=a_i^{\mathsf T}c_j+\delta_{ij}-N_{ij}.
\]
整数重数时分块相加，得到 $q(\bigoplus_i Z_i^{x_i})=x^{\mathsf T}(I-N)x$，再齐次化即证。

**可直接使用的一项排除。** 若非负列 $x$ 满足 $x^{\mathsf T}(I-N)x=0$，则 $Lx\le Cx\le Tx$。特别可取 $N$ 中仿射连通分量的正空根。在该分量之外对 $x$ 加小正倍的单点还说明 $N$ 不可能在分量边界有箭，因为 $I-N$ 的二次型在非负列上非负。若 $[(C-T)x]_+$ 已达到 $2\|x\|$，支撑内必无 $N$ 箭。以上推论不要求轨长一致或任何周期。

**尚未得到的界。** (9) 只用于非负重数。把任意有正负号的缺失向量直接代入，或把两套 $N$ 作同一矩阵相加，都没有证明。单有 (5)、(9) 还没有给出一般的 $s(B)\le s(A)$。


# 两个角维数八和九的对称代数与严格不等式的反例

2026-12-16。研究推导及有理数核验，供复核。讨论《稳定AR猜想-交换局部端的对端中心与两点情形》§4 最后的拟议不等式。本文只反驳从其中的角与中心数据推出该不等式的做法。所构造的代数不与交换局部代数 Morita 型稳定等价，原因见 §5。没有得到稳定 AR 的反例。

## 1. 数据

在特征零代数闭域上构造一个连通基本对称代数 $B$，两点均无环箭。用右模，记 $E=e_1Be_1,\ F=e_2Be_2,\ X=e_2Be_1$。其 Cartan 矩阵为
\[
             C=\begin{pmatrix}8&8\\8&9\end{pmatrix}
              =8ww^{\mathsf T}+\delta^\perp(\delta^\perp)^{\mathsf T},
       \qquad w=(1,1)^{\mathsf T},\quad \delta=(1,0)^{\mathsf T},
       \qquad \delta^\perp=(0,-1)^{\mathsf T}.
\]
因而 $\det C=8,\ C\delta=8w,\ \delta^{\mathsf T}w=1$。两个角都交换。中心投到二角的像各为八维交换局部 Frobenius 代数，模底后相同。角间模 $X$ 两侧的零化理想均恰为相应角的单底，中心像的根基作用均经相应一侧的投射模分解。可是
\[
       \dim_k\mathcal P_E(X,X)=7
                    =\frac{(\dim_k X)^2}{\dim_k E}-1.                \tag{1}
\]
原来拟用的严格大于在此成为等号。用到的线性比较与中心乘法相容性也能直接构造，见 §4。它们并非来自等价双模。

## 2. 八维的角与八维的模

$E$ 的基为 $1,u,v,w_0,U,V,W,s$。$s$ 是单底。$u,v,w_0$ 与 $U,V,W$ 的乘法按列对偶，配对的值乘 $s$。大写字母两两乘积为零，$s$ 消去整个根基，且
\[
       u^2=w_0^2=0,\quad uv=W,\quad v^2=V,\quad
                    uw_0=V+s,\quad vw_0=U .                           \tag{2}
\]
按交换和单位补全乘法。三个小写字母的乘积只有 $uvw_0$ 和 $v^3$ 为 $s$，其余为零，故结合。取 $\lambda$ 读 $s$ 的系数，得到完美配对。记 $\mathfrak m=\operatorname{rad}E$。

在 $E^2$ 中取
\[
                  X=g_1 E+g_2 E,\qquad
                  g_1=(u,v),\qquad g_2=(v,w_0).
\]
置 $s_1=(s,0),s_2=(0,s)$，在本节它们是 $X$ 的底基。模的基除 $g_1,g_2,s_1,s_2$ 外还有
\[
       p=g_1u=(0,W),\quad q=g_1v=(W,V),\quad
       r=g_2v=(V,U),\quad l=g_2 w_0=(U,0).
\]
另有 $g_2u=q+s_2,\ g_1w_0=r+s_1$。这些向量按坐标线性无关，且其张成空间对作用封闭，故 $\dim X=8$。由两个生成元的坐标张成的理想为 $\mathfrak m$，得 $\operatorname{ann}_E X=ks$。

写 $Y=\operatorname{Hom}_E(X,E)$，$h_1,h_2$ 为两个坐标函数在 $X$ 上的限制。因 $E$ 内射，$h_1,h_2$ 生成 $Y$。记 $L_a$ 为 $a\in E$ 在 $X$ 上的乘法，$E_{ij}$ 为送 $g_j$ 到 $s_i$、消去其余基元的映射。有
\[
 \begin{aligned}
    L_U=E_{11},\qquad L_V=E_{12}+E_{21},\qquad L_W=E_{22},\\
    g_1h_1=L_u-E_{22},\quad g_2h_2=L_{w_0}-E_{11},\\
    g_2h_1=L_v+E_{21},\quad g_1h_2=L_v+E_{12}.
 \end{aligned}                                                       \tag{3}
\]
这里 $x h$ 指 $z\mapsto xh(z)$。可在 $g_1,g_2$ 上直接核对。经投射分解的映射由最后四个映射作为 $E$-模生成。再乘 $\mathfrak m$ 所得恰为 $L_{\mathfrak m^2}$，含前三个映射。因此 (3) 的差给出 $E_{21}-E_{12}$，合在一起就有全部 $E_{ij}$，并有 $L_u,L_v,L_{w_0}$。后三者从顶到中层的作用线性无关。故
\[
            P=\mathcal P_E(X,X)
             =\langle L_u,L_v,L_{w_0}\rangle
                         \oplus\langle E_{11},E_{12},E_{21},E_{22}\rangle .
\]
这是七维交换幂零代数，$P^2=L_{\mathfrak m^2}$，$P^3=0$。这就证明了 (1)。

还可手算 $\dim_k\operatorname{End}_E X=10$。由 $g_2u-g_1v$ 及 $g_1w_0-g_2v$ 的像在底中，每个自同态在顶上都是标量。减去标量后可任取两生成元的底分量，中层分量分别写作 $(a,b,c,d)$ 与 $(a',b',c',d')$，按 $p,q,r,l$ 排列。此时必须也只须有
\[
                        d'=c,\qquad c'=b,\qquad b'=a .
\]
确实，两条关系右端的底分量此时映为零。所有二次关系也自动满足，因 $\mathfrak m^2$ 消去 $\mathfrak m X$，而生成元的六个一次乘积模底只有上述两个关系。故维数 $1+4+8-3=10$，特别
\[
                         \dim_k\underline{\operatorname{End}}_E X=3. \tag{4}
\]

## 3. 构造整个对称代数

下面直接写出乘法。$P$ 上置
\[
               \langle xh,p_0\rangle=\lambda\big(h(p_0 x)\big),
                  \qquad x\in X,\ h\in Y,\ p_0\in P .
\]
对 $p_0=x'h'$，右边为 $\lambda(h(x')h'(x))$，故对两边对称且对第一变量的表示无关。由 $Y$ 对 $X$ 的分离性及 $\lambda$ 的完美配对，此型非退化。它也满足 $\langle a b,c\rangle=\langle a,b c\rangle$，只须取 $a=xh$。定义
\[
          F=k e_2\oplus P\oplus k t,\qquad
          (p+\alpha t)(q+\beta t)=p q+\langle p,q\rangle t ,
\]
$e_2$ 为单位。因上述相容性，$F$ 是交换局部 Frobenius 代数，底为 $kt$，对称化迹读 $t$ 的系数。$F$ 在 $X$ 上通过 $k1_X+P$ 作用，$Y$ 的右 $F$ 作用为预复合。

取分块向量空间
\[
                         B=\begin{pmatrix}E&Y\\X&F\end{pmatrix},
\]
两个角及角间作用都用已定义的乘法。其余两支乘法为
\[
                 h\cdot x=h(x),\qquad
                 x\cdot h=xh+\lambda(h(x))t\in F .                   \tag{5}
\]
验证结合律时，$(x\cdot h)x'=x h(x')$，而 $h(x)h'=h(x\cdot h')$，等号右边按预复合解释。$F$ 的根基作用与第二支乘法的相容性正是 $\langle xh,p_0\rangle$ 的定义及对称性。其余分别由 $E$-线性、$E$ 的交换性和对角块的结合律得到。两个角上的迹相加，在其余块取零。由 (5) 这是对称化迹，因为 $Y$ 与 $X$ 之间的配对为 $\lambda(h(x))$，它是完美的。

非对角元及两角的根基在 $B$ 的根基内。可由两个幂等元的角局部、且两种非对角乘积分别落在角的根基中看出这两个本原幂等元不等价，由此得到该断言。$YX=\mathfrak m$，因为所有坐标生成根基。$XY=\operatorname{rad}F$，因为投到 $P$ 已满，且 $t$ 可由 $s_1\cdot h_1$ 给出。确实 $s_1h_1$ 作为 $X$ 的算子为零。故两点均无环箭。$B$ 连通且维数 $8+9+8+8=33$。$F$ 在 $X$ 上的核为 $kt$，因为 $P$ 幂零且作为算子空间嵌入了 $\operatorname{End}_E X$。交换两角后，由 (8) 型的完美配对，$\mathcal P_F(Y,Y)$ 正是 $E$ 的根基在 $Y$ 上的作用像。

## 4. 中心与交换子商上的线性比较

由于两角均交换，中心恰为两角中在 $X$ 上作用相同的元素对。这个条件自动保证在 $Y$ 上相容。故中心维数九，在 $E$ 上投满，在 $F$ 上的像为
\[
                         R_2=k e_2\oplus L_{\mathfrak m}\oplus kt.
\]
两次投影的核各是另一角的底。$R_2$ 模去 $kt$ 后就是 $E/ks$，两角中心像的根基作用分别经投射模分解。为看出 $R_2$ 自身为 Frobenius 代数，下述比较也给出其乘法配对。

在 $V_B=\operatorname{rad}B/[B,B]$ 中，$E$ 的根基给出同构 $\mathfrak m\to V_B$。满性由 (5) 和交换子关系 $[x\cdot h]=[h(x)]$，以及非对角块属于交换子空间得到。单性由 $\dim B/[B,B]=\dim Z(B)=9$，或由 $Z(B)$ 到 $E$ 满及对称化迹得到。写 $\psi:V_B\to\mathfrak m$ 为逆。它将 $[t]$ 送到 $s$。若 $a\in\mathfrak m$，则 $z(a)=(a,L_a)\in Z(B)$，且对 $b\in\operatorname{rad}B$ 有
\[
                    \psi([b z(a)])=a\,\psi([b]).
\]
这是因为可将 $[b]$ 写在 $E$ 的根基内，而中心乘法保持交换子空间。由 (3)、(5) 得
\[
 \begin{aligned}
        \psi([L_u])&=u+W,\qquad
        \psi([L_v])=v-\tfrac12 V,\qquad
        \psi([L_{w_0}])=w_0+U,\\
        \psi([L_U])&=U,\qquad \psi([L_V])=V,\qquad \psi([L_W])=W.
 \end{aligned}                                                       \tag{6}
\]
后三式直接由前四个乘积算子再乘根基得到。可能的底系数由迹为零确定。于是两个中心投影在一次层均诱导系数一。$R_2$ 在该比较下与 $\mathfrak m$ 的乘法配对非退化，具体地 $L_u,L_v,L_{w_0}$ 与 $L_U,L_V,L_W$ 两两按列相乘为相应的 $t$ 或零，单位与 $t$ 也配对。故 $R_2$ 为 Frobenius 代数。

这里有实质的高阶差别。由 (6)，$L_u L_{w_0}-L_v^2$ 在 $F$ 中等于 $\tfrac52 t$，而 $uw_0-v^2=s$。确实，分别用 $u(w_0+U)$ 及 $v(v-\frac12 V)$ 计算即可。仅在一次层取相同的标量，不能把两个配对直接视为相同。上述 $w,\delta,\psi,z$ 只是实现特定数值条件、线性同构与乘法公式的数据，本文没有断言它们满足真实等价的其余全部高阶条件。

## 5. 实际等价怎样排除此例

直接由 [交换局部端的角限制](LOCAL-c8047ed3ab.md) 即可。因为 $Z(E)=E=e_1 Z(B)$，而 $X$ 非投射，若存在到任何交换局部非半单自入射代数的 Morita 型稳定等价，就有 $\dim_k\underline{\operatorname{End}}_E X=1$，与 (4) 矛盾。事实上 (10) 所给一次 Hochschild 上同调限制映射的核在本例恰为二维。

[有理数核验脚本](../VL/StAR-two-corners-8-9.py.txt) 仅使用 Python 标准库。在 $E$ 上直接列出两个生成元的全部倍数，按坐标行求 $Y$，按 $X$ 上的作用和迹坐标存储 $F$ 的根基。已检查全部 $33^3=35937$ 个基元三元组的结合律、对称化迹的非退化性、无环箭及中心维数。$B$ 及其根基各次幂的维数依次为
\[
                   33,\ 31,\ 27,\ 20,\ 12,\ 6,\ 2,\ 0 .
\]
另将消去本原幂等元的导子方程按基展开，$E$ 有 56 个未知数，方程秩 45。$B$ 有 256 个未知数，方程秩 236。相应内导子维数为对角块维数之和减中心维数，即 $0,8$。故 $\dim HH^1(E)=11,\ \dim HH^1(B)=12$。这与上面的二维核并不矛盾，说明限制的像有余维一。

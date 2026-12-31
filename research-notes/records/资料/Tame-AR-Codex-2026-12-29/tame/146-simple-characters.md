# 每个一般齐次秩确实就是一个单因子的重数

2026 年 12 月 28 日。[第 145 稿](145-intrinsic-families.md)的不可分解性先在能用模逐批实现的函数中成立。本稿证明在**所有**非负整值可加函数中也成立。因而[第 144 稿](144-universal-families.md)的有限长度商恰有 $|\mathscr H|$ 个单对象，每个都对应一条齐次方向。

## 1　从稳定函子提升到普通函子

记 $\mathcal B=\operatorname{mod}(\operatorname{mod} A)$ 为有限表示反变加性函子范畴，$\mathcal A=\operatorname{mod}\mathcal T$。前者有核与余核，后者可视作前者中在投射上取零的 Serre 子范畴。事实上稳定可表函子由普通可表函子模掉从投射盖来的像得到。反过来，普通有限表示函子若在投射上取零，其普通表示的末项满射可过稳定可表函子，原表示中的两项同时换成稳定可表函子仍给同一余核。

固定 $y\in\mathscr H$。对每个 $B\in\mathcal B$ 取 $F_y$ 一般满射所对应的模 $G$，置 $\psi(B)=\dim B(G)$ 的一般值。有限表示给可构造性，有限多个开条件可同时成立，故为整值非负可加函数。它在 $\mathcal A$ 上的限制就是 $\chi_y$。

若 $\chi_y=\chi_1+\chi_2$ 为非负整值可加函数的分解，则可取
\[
                \psi=\psi_1+\psi_2,\qquad \psi_j|_{\mathcal A}=\chi_j
                                                                       \tag{1}
\]
且 $\psi_j$ 仍非负整值可加。证明如下。商去 $\psi$ 的零子范畴后，$\mathcal B$ 成为长度范畴，每个对象的长度至多其 $\psi$。$\mathcal A$ 在该商中的像仍是 Serre 子范畴，且等于自身商去零子范畴。可用 Serre 商的箭表示核对，像中对象的子商由原对象的子商提升，两个原对象间箭的代表只用源的子对象和靶的商。各 $\chi_j$ 在零子范畴取零，故降到此像。给每个属于该像的单对象按 $\chi_1,\chi_2$ 分配其 $\psi$ 值，其他单对象的值全给第一项即可。沿组成列延拓再拉回即得 (1)。

## 2　任意正函数的状态

写 $T_M=M/MJ$，$R_M=MJ$，暂允许 $M$ 含投射项。对任一非负整值可加 $\varphi$ 于 $\mathcal B$，定义
\[
 t_i(\varphi)=\varphi\big(\operatorname{Hom}_A(-,S_i)\big),\quad
 u_D(\varphi)=\varphi\left(
   \frac{\operatorname{Hom}_A(R_{-},D)}
        {\operatorname{rad}_{\operatorname{add}\mathcal D}(R_{-},D)}
                                                   \right),\qquad D\in\mathcal D.
\]
这些确为有限表示函子。说明如下。$M\mapsto (MJ)^*$ 是 $(M^*)$ 到有限份 $M^*$ 的箭的像，取 $J$ 一组基作右乘再对偶。$M^*$ 由 $D_kA$ 表示。故 $\operatorname{Hom}_A(MJ,D)$ 是有限份此类函子的核，用有限组模同态条件即可。根基子函子是有限多个来自 $\operatorname{Hom}_A(MJ,D')$ 的像之和，后接清单中到 $D$ 的各根基箭基即可。$T_M$ 的版本同理。对 $\operatorname{add}\mathcal D$ 上的任何有限维反变加性函子 $V$，与 $R_-$ 复合仍有限表示，且
\[
                       \varphi(V(R_{-}))=\sum_D u_D(\varphi)\dim V(D).  \tag{2}
\]
因为 $\mathcal D$ 有限，这就是有限维端环的函子组成列，代数闭性给单因子在对应项上取一维。对普通顶有相同公式，使用 $t_i(\varphi)$。

记 $z_j=(t(\psi_j),u(\psi_j))$。由定义 $y=z_1+z_2$，按第 131 稿的完整坐标理解。$y$ 的 $\mathcal W=\Omega\mathcal S$ 部分为零，故两个非负列在该部分均为零。

## 3　普通 Hom 的一般下界在正函数上成立

对固定 $Y$，写 $L_{iD}$ 为由 $W_i=\Omega S_i\to D$ 的普通箭诱导的线性空间
\[
       \operatorname{Hom}_A(D,Y)\longrightarrow
                     \operatorname{Ext}^1_A(S_i,Y).
\]
取子空间 $V_D\subseteq\operatorname{Hom}_A(D,Y)$，记 $U_i=\sum_D L_{iD}V_D$。对任意 $\varphi$ 和 $z=(t,u)$ 如上，有
\[
 \varphi(\operatorname{Hom}_A(-,Y))\ \ge\
      \sum_i t_i\dim\operatorname{Hom}_A(S_i,Y)
               +\sum_D u_D\dim V_D-\sum_i t_i\dim U_i .              \tag{3}
\]
为避免把非自然的逐项分解代入函数，先把 $V_D$ 对清单中的所有前复合封闭。即在 $D'$ 处取所有 $D'\to D\to Y$ 的张成，第二支属于给定的 $V_D$。这只增加输入子空间，不改变任何 $U_i$，因为 $W_i\to D'\to D$ 仍是允许的箭。现在 $V$ 是清单上的反变子函子，$U$ 自然延拓为半单模上的反变子函子。用普通顶根基列给出的正合列
\[
 0\to\operatorname{Hom}(T_M,Y)\to\operatorname{Hom}(M,Y)
      \to\operatorname{Hom}(R_M,Y)
                   \xrightarrow{\partial}\operatorname{Ext}^1(T_M,Y).
\]
限制 $\partial$ 到 $V(R_M)$，像包含于 $U(T_M)$。事实上选投射盖计算连接箭就是前接 $W(t_M)\to R_M$ 再取扩张类。故其核在 $\varphi$ 下至少为输入值减输出值，结合 (2) 即 (3)。这一步只用投射盖算包含关系，没有要求为所有模函子地选投射盖。

对 $Y=S_a$，首项已等于左边，所以每个 $V$ 的后两项之差均非正。由于
$\operatorname{Ext}^1(S_i,S_a)=\operatorname{Hom}(W_i,S_a)$，这恰表示在模板
$\operatorname{Hom}(R,S_a)\to\operatorname{Hom}(W,S_a)$ 上第 126 稿 §3 的放大最小核极限为零。由放大正则引理，对所有充分大倍数可取单射。所有 $a$ 的开条件可同时满足，即放大后的 $W\to R$ 在普通顶上满，故为满射。由第 137 稿 §2 的饱和性，每个 $z_j$ 自身可行。

对一般 $Y$，取 (3) 右端的最大值，按第 136 稿 §1 及第 137 稿 §3，恰是 $H_Y^{\rm ord}(z)$。这是凸齐次函数。因此
\[
 \begin{aligned}
 H_Y^{\rm ord}(y)
 &=\psi(\operatorname{Hom}(-,Y))
     =\sum_j\psi_j(\operatorname{Hom}(-,Y))\\
 &\ge \sum_j H_Y^{\rm ord}(z_j)\ge H_Y^{\rm ord}(y).
 \end{aligned}                                                        \tag{4}
\]
所有不等式均取等，对每个 $j$ 及每个 $Y$ 均有一般值公式。

## 4　回到稳定箭与单因子

对任一稳定箭 $f:U\to V$，第 136 稿式 (1) 在 $K_0(\mathcal B)$ 上也成立，因为它由普通可表函子的像和核两个短正合列相减得到。故 (4) 蕴含
\[
                   \chi_j(F_f)=R_f(z_j).
\]
这说明每个 $\chi_j$ 都由一般满射逐批实现，又因 $\chi_j\le\chi_y$，在平移周期对象上取零。用第 145 稿的自由幺半群结论，只能有一个 $\chi_j$ 为零，另一个等于 $\chi_y$。

在第 144 稿的有限长度商上，非负整数加性函数由单对象上的值唯一给出。上述不可分解性意味着每个 $\chi_y$ 在恰一个单对象上取一，其余全零。不同 $y$ 给不同函数，而总和在非零对象上严格正。因此这些单对象已全部列尽。

**后果。** 对每个 $y$，有一个实际稳定箭 $f_y$ 满足
\[
                         \chi_z(F_{f_y})=[z=y].
\]
取对应单对象在商前的代表，再用像函子表示即可。于是第 144 稿式 (1) 中的每个系数都是一支固定箭的非负复合秩增长。这里的单对象是有限表示函子商中的单对象，还没有将其与原代数的普通单模配对。


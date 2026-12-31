# 两尾斜率落在同一个相对 Euler 格中

2026 年 12 月 28 日。用[第 134 稿](134-relative-euler.md)的任意清单 $\mathcal C$。在该稿的逆矩阵固定块 $K=K_\mathcal C$ 上，不交错的两尾信息给出非负的全迷向整列，交错增长型由两个有向端的任意搭配给出同一配对。未假定 $K$ 对称。

## 1　记号及第一条恒等式

此处先用普通单模系统，记 $H$ 为第 134 稿式 (2) 的矩阵，$J_*$ 为最后 $c$ 个标准坐标的包含，$K=J_*^t H^{-1}J_*$。令
\[
 f_X=(h(C_i,X))_{C_i\in\mathcal C},\qquad
 a_X=\operatorname{ind}_{\mathcal C}X,\qquad
                        v_X=\binom{P_A k}{a_X}
\]
如第 134 稿，$k$ 是该稿的逼近补项。这里 $v_X$ 为实际坐标，不是第 128 稿的形式二阶差分。用 $\mathbf p(z)$ 表示上半为 $z$、下半为零的形式投射列，则
\[
           v_X+v_{\Omega X}-\mathbf p(t_X)=H^{-1}J_*f_X,\qquad
                        a_X+a_{\Omega X}=Kf_X .                       \tag{1}
\]
第一式两边乘 $H$。对投射行为零。对 $C_i$ 行是普通 Hom 施加到投射盖列的缺额，正好为 $h(C_i,X)$，因为全部经投射分解的箭都沿投射盖提升。取下面 $c$ 行即得第二式。

置 $T=\Omega^L,L=2l$ 如第 127 稿，$X$ 为任一标号。定义
\[
 A_j(X)=\sum_{i=0}^{L-1}(-1)^{i+1}f_{\Omega^iT^j X},\qquad
 B_j(X)=\big(k_{T^j X}(\Omega C_i)\big)_{i=1}^c .
\]
此处 $k_X(Y)$ 为[第 128 稿](128-positive-difference.md)的非负分解。$B_j$ 关于 $j$ 有限支撑，且
\[
 \boxed{\begin{aligned}
      a_{T^{j+1}X}-a_{T^j X}&=K A_j(X),\\
           A_j(X)-A_{j-1}(X)&=\eta_X+B_j(X),\qquad K\eta_X=0.
 \end{aligned}}                                                       \tag{2}
\]
首式由 (1) 交错相加。由第 128 稿，
\[
 \Delta_j h(C,\Omega^i T^j X)=
      k_{T^j X}(\Omega^{-i} C)+k_{T^j X}(\Omega^{1-i} C)
\]
其中 $\Delta_j$ 是中心二阶差分。故 $\Delta_j A_j=B_{j+1}-B_j$，给出常列 $\eta_X$。又 $H v_{T^j X}$ 每项都是组成数或普通 Hom，在两尾最终仿射。组成数用第 128 稿式 (3)，普通 Hom 用同稿的过投射秩式和稳定 Hom 式相加即可。故 $a_{T^j X}$ 两尾最终仿射，给 $K\eta_X=0$。

记
\[
             A_j(X)=j\eta_X+A_X^\pm\quad(j\to\pm\infty),\qquad
             D_X=A_X^+-A_X^-=\sum_{j\in\mathbb Z}B_j(X)\ge0.         \tag{3}
\]
这些列都有整数坐标。若 $\Omega\mathcal C$ 包含全体普通单模，则 $D_X=0$ 当且仅当 $X$ 周期，使用第 128 稿式 (8) 及第 127 稿的非周期增长二择。特别可以取 $\mathcal C=\Sigma\mathcal E$。

## 2　一个有符号的投射补项

以下在 $\nu$ 固定方向计算。取 $X,Y$ 各为标号的完整 $\nu$ 轨道和或这些和的整线性组合。全部式子在分裂群双线性延拓。记 $\gamma$ 为第 127 稿的平移差 Euler 均值。对任意 $C_i$，由
$h(C_i,\Omega^r T^j X)=h(\Omega^{r-1}T^j X,C_i)$（此处 $X$ 为 $\nu$ 固定）和正尾斜率可知
\[
                   (\eta_X)_i=-l^2\gamma(X,C_i).                    \tag{4}
\]
偶数 $r$ 的 $f$ 取得奇数合痕的增长系数，且符号为负，故为此符号。也可由 $A_j$ 在正尾除以 $j$ 逐项计算。

取整数列 $z_X(0)=0$，在整个整数轴上递推
\[
      z_X(j+1)-z_X(j)=\sum_{r=0}^{L-1}(-1)^r t_{\Omega^r T^j X}.
\]
于是
\[
    w_X(j)=v_{T^j X}+\mathbf p(z_X(j)),\qquad
    w_X(j+1)-w_X(j)=H^{-1}J_* A_j(X).                                 \tag{5}
\]
其普通组成列固定为 $d_A(X)$，即 $d_A(T^j X)+C_A z_X(j)=d_A(X)$。由 (2)，
\[
      w_X(j)=\binom j2 H^{-1}J_*\eta_X+j\,u_X^\pm+w_X^\pm,\qquad
          u_X^\pm=H^{-1}J_* A_X^\pm\quad(j\to\pm\infty).             \tag{6}
\]
二次项只有投射坐标，$u_X^\pm$ 的组成列为零。记
\[
         H^{-1}J_*\eta_X=\mathbf p(c_X),\qquad
                         (c_X)_a=-l^2\gamma(X,S_a).                  \tag{7}
\]
后一等式直接由 $z_X(j+1)-z_X(j)$ 在正尾除以 $j$ 得，各顶坐标分别为 $h(\Omega^r T^j X,S_a)$。负尾二次项相同已经由 (2) 保证。

## 3　两个方向任意搭配

对 $\epsilon,\delta\in\{+,-\}$ 任意，有
\[
 \boxed{\qquad (A_X^\epsilon)^t K^t A_Y^\delta
                              =l^2\gamma(X,Y).\qquad}                \tag{8}
\]
特别
\[
       D_X^t K A_Y^\delta=(A_Y^\delta)^t K D_X=D_X^t K D_Y=0 .         \tag{9}
\]
这里 $\nu$ 轨道允许混合，未将均值未经证明地提升到所有特征空间。

证明。先作独立于极限的计算。形式对 $(U,z)$ 的组成列取 $d_A(U)+C_A z$，按通常投射规则扩展 $p_A$。一次变换
\[
                 (U,z)\longmapsto(\Omega U,-t_U-z)
\]
使组成列变号且同时变换两端时保持 $p_A$。这是把第 132 稿 §1 的过投射秩差式展开，交叉项用 $C_A^t=C_A P_A$ 消去。它在约化代表和形式投射列上可逆。连续 $L$ 步即 (5) 采用的补项。因而任意 $a,b\in\mathbb Z$ 有
\[
\begin{aligned}
 w_X(a)^tH w_Y(b)
  &=p_A(X,T^{b-a}Y)+d_A(X)^t P_A^{-1} z_Y(b-a)\\
  &\quad +h(T^aX,T^bY)-e_\mathcal C(T^aX,T^bY).                       \tag{10}
\end{aligned}
\]
末两项的绝对值至多 $h(X,T^{b-a}Y)+h(\Omega X,T^{b-a}Y)$，由第 127 稿为 $O(1+|b-a|)$。第一项按第 128 稿也只有这个量级。带符号的组合先逐项作界。故 (10) 右侧等于
\[
                   \tfrac12 (b-a)^2 d_A(X)^t c_Y+O(1+|b-a|).
\]
在 $a,b$ 按任意给定方向各自趋向无穷的长方形内，(6) 给出左侧为二元多项式。两二次项相配得零，因为 $C_A c_X=C_A c_Y=0$。二次项与一次项配也为零，由一次项组成列为零。因此次数至多二，$ab$ 系数为 $(u_X^\epsilon)^t H u_Y^\delta$。把 $a,b$ 分别取任意给定符号的非零整数倍再共同放大，比较二次齐次部，得该系数等于 $-d_A(X)^t c_Y=l^2\gamma(Y,X)$。第 128 稿已证固定方向上 $\gamma$ 对称。最后
$(u_X^\epsilon)^t H u_Y^\delta=(A_X^\epsilon)^t K^t A_Y^\delta$，证毕。

## 4　可用的秩限制

在 $\mathcal C$ 为 $\nu$ 稳定清单时取固定空间。令 $R$ 是所有 $D_X$ 的实张成，$V$ 是所有 $A_X^\pm$ 的实张成，$X$ 取各系统的整轨道和。则
\[
 R\subseteq V,\qquad R^t K V=V^t K R=0,\qquad
 \operatorname{rk}(K|_{V\times V})=\operatorname{rk}\gamma .
\]
因为普通单模轨道和生成实固定 $K_0$，最后一式由 (8) 的两向拉回成立。特别若 $\gamma=0$，则 $V$ 整个全迷向，仍可有非零非负列 $D_X$。若 $d=\dim R$，$\rho=\operatorname{rk}\gamma$，$q=\dim\ker K$，$c_0$ 是清单轨道数，则
\[
                    2d+\rho\ \le\ c_0+\dim(R\cap\ker K)
                                             \ \le\ c_0+q .
\]
事实上 $V$ 至少 $d+\rho$ 维，而 $V$ 被 $KR$ 正交消去。右边只用固定块。这里限制的是这些**列的独立数**，同一列可能由不同标号给出。周期标号的 $D_X$ 恒为零，故不能把 $d$ 直接当作非周期标号数。


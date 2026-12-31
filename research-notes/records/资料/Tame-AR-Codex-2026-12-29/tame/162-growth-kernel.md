# 两端增长矩阵的列必须同时落在相对 Cartan 扩充阵的核中

2026 年 12 月 28 日。以下把第 159 稿的转置配对用于任意稳定单模型系统。普通端只用来计算一般值及在第 155 稿中证明增长极限，不要求另一套系统有普通实现。

## 1　记号和极限

取系统 $\mathcal Z$，第 24 稿的相对组成列、过投射秩、Cartan 阵、Nakayama 置换仍记 $d,p,C,P_0$。沿用第 159 稿的 $P$ 表示合痕在方向上的置换。设
\[
  N=(d(G_y))_y,\quad B=(b_y(Z_i))_{yi},\quad
  U=(p(G_z,G_y))_{zy},\quad M^\epsilon=(m^\epsilon(Z_i))_i .
\]
$U$ 取独立一般参数，包括对角元。对固定模 $Y$，记 $p(Y,G)$ 为各一般值的行。则
\[
 \begin{aligned}
  \lim_{n\to\infty} d(\tau^{\epsilon n}X)/n &=N m^\epsilon(X),\\
  \lim_{n\to\infty} p(Y,\tau^{\epsilon n}X)/n &=p(Y,G)m^\epsilon(X).
 \end{aligned}                                                     \tag{1}
\]
证明。在普通端，组成列为状态的线性式。第 138、147、155 稿给出以移动模为源、固定 $V$ 为靶的普通 Hom 极限，等于各一般值按 $m^\epsilon(X)$ 加权。确实一般值在方向锥上线性由独立的一般分拆给出，实际值误差有界，因为切分自扩张像受 $h(\Omega X,X)$ 控制。减去稳定 Hom 极限得 $p_A(\tau^{\epsilon n}X,V)$ 的极限。再用 $p_A(Y,L)=p_A(L,\nu Y)$ 换向。相对的两式都是普通端这些函数在有限个固定对象上的线性组合，见第 24 稿 §2，故成立。所需一般值都是有限个构造条件，先对独立参数取乘积的一般值，再对一个固定一般参数取另一边的一般值，可用稠密开集的非空切片。

## 2　列核恒等式

令
\[
     D^\epsilon=(M^{-\epsilon})^t P,\qquad
        \mathcal W_{\mathcal Z}=
         \begin{pmatrix} C&N\\ N^tP_0^{-1}&U\end{pmatrix}.
\]
这里 $-\epsilon$ 是反向尾。则
\[
 \boxed{\quad \mathcal W_{\mathcal Z}
             \binom{P_0D^\epsilon}{-L^\epsilon}=0.\quad}            \tag{2}
\]
还可把下半部扩为**每一个平移周期对象** $Y$ 的方程
\[
                     p(Y,G)L^\epsilon=d(Y)^t D^\epsilon .          \tag{3}
\]
对任意对象则有精确余项
\[
 (m^{-\epsilon}(Y))^t
   =\big(p(Y,G)+h(Y,G)\big)L^\epsilon -d(Y)^t D^\epsilon .             \tag{4}
\]
$h(Y,G)$ 也是各一般值的行。

证明。对任意 $r=r_f$，令 $k=(r_{\Omega f}(Z_i))_i$。第 24 稿 (2) 和长正合列给
\[
       d(\beta r)=C^t k,\qquad
      (p+h)(Y,\beta r)=d(Y)^t k+r(Y).
\]
将 $r$ 换成 $\tau^{\epsilon n}r$ 后除以 $n$。此时 $k/n$ 的极限为 $D^\epsilon\chi(r)$，因为 $\chi(\Omega f)=P\chi(f)$。用 (1)、第 159 稿 (3) 及 $\chi$ 满射，得到 $C^t D^\epsilon=N L^\epsilon$ 和 (4)。当 $Y$ 周期，$m^{-\epsilon}(Y)=0=h(Y,G)$，得 (3)。取 $Y$ 为某族的一个适当固定的一般成员，得到 $U L^\epsilon=N^t D^\epsilon$。只须对有限支代表各单位方向的箭选择一般条件，故不需要同时避开无穷多个例外集。结合 $C^t=CP_0$，即 (2)。

## 3　检验全体反号方向的普通矩阵

取 $J_-=\ker(1+P)$。第 159 稿 (4) 已知 $L^\epsilon$ 保持 $J_-$。更强地
\[
                 L^\epsilon J_-\ \subseteq\
                   J_-\cap\ker B^t.                                \tag{5}
\]
事实上 $b(\beta r)=(1+P)\chi(r)$。若 $\chi(r)\in J_-$，则 $b(\beta r)=0$，由第 157 稿两变量代入，$m^\epsilon(\beta r)$ 与每个 $b(Y)$ 正交，特别与系统列正交。反过来 $B^t$ 的反号核就是对全部 $b(Y)$ 的反号正交补，因为沿标号的相对组成三角，反号投影的 $b$ 可加。

下面两条检验分别给出仍受反号不确定性影响的最大维数。考虑下面的有理线性条件
\[
 \begin{gathered}
      w\in J_-,\quad B^t w=0,\quad P_0 u=u,\\
         C^t u=Nw,\qquad Uw=N^t u .                              \tag{6}
 \end{gathered}
\]
可以随意再加每个已证周期模的行 $p(Y,G) w=d(Y)^t u$。记解空间为 $J$，投影到 $w$ 的空间为 $J_w$。则
\[
 \operatorname{rk}(L^\epsilon|_{J_-})\le\dim J_w,\qquad
 \operatorname{rk}(\operatorname{pr}_{-} m^\epsilon:L\to J_-)
                                      \le\dim J .                    \tag{7}
\]
第一式把 $(u,w)=(D^\epsilon a,L^\epsilon a)$ 代入，$a\in J_-$。其中 $u$ 对 Nakayama 不变，由 $m^\epsilon(\nu X)=P^{-2}m^\epsilon(X)$，后式从 $\tau=\Omega^2\nu$ 及 $m^\epsilon(\tau X)=m^\epsilon(X)$ 得到。第二式用 (4) 对任意 $Y$ 及每个 $a\in J_-$ 作配对，$h(Y,G)w=0$，剩余行经过 $J$。特别 $J=0$ 时，所有实际复合秩增长列的反号分量都消失。这比从 $b$ 的张成直接断言 $L^\epsilon$ 满秩更合适，见第 161 稿。

## 4　只需包含方向族的投射秩，不能用对角自 Hom 代替

第 161 稿只取该两方向时，按 $X_\lambda,Y_\lambda$ 排列，$C=(r+s)$，$N=(r,s)$，独立一般值为
\[
                    U=\begin{pmatrix}r-1&1\\1&s-1\end{pmatrix}.
\]
对 $w=t(1,-1)^t$，第一式给 $u=(r-s)t/(r+s)$。消去 $u$ 后的二次型为
\[
             w^t(U-N^t C^{-1}N)w
                         =4\left(\frac{rs}{r+s}-1\right)t^2>0
                         \quad(t\ne0).
\]
所以即使对象值不能分开，这个反号方向也不能单独出现在 $L^\epsilon J_-$ 中。若还有其他方向，只有先证明支持确实在该两行时才可单独使用此块。第 161 稿已由串计算给出相应支持。一般情形没有证明 (6) 的核为零，尤其不能把 $U$ 的普通非负性当作其二次型的半正定性。

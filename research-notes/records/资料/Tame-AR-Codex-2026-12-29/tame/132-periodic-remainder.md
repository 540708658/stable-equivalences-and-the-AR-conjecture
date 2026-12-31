# 两向切分余量在非周期部分也严格周期

2026 年 12 月 28 日。承接[第 131 稿](131-cut-ideal.md)。这里的周期结论适用于任意 tame 自入射已知端的全部候选标号，不假定稳定范畴本身周期。记 $l$ 如[第 127 稿](127-two-tails.md)，$L=2l$，$T=\Omega^L$，在标号上也即 $\tau^l$。标号允许取自不同系统，亦允许任意移位。投射取约化代表。

## 1　同时平移后的两种极限

对任意两个标号 $U,V$，存在非负整数
\[
          i^\pm(U,V)=\lim_{a\to+\infty}i(T^{\pm a}U,T^{\pm a}V).
\]
两列各自最终恒定，未断言两者相同。相应定义
\[
          r^\pm(U,V)=h(U,V)-i^\pm(U,V)-i^\pm(V,\mathbb S U)\ge0.        \tag{1}
\]
这是逐项取维数极限，不需要在 Hom 空间上选取同时收敛的子空间。

证明。由第 127 稿，各 $x_{T^{a}\Omega^b U},x_{T^{a}\Omega^b V}$ 对固定 $b$ 在两尾分别最终仿射。$C_A,P_A$ 分别为投射组成阵、$\nu$ 在单模上的置换阵。由[第 24 稿 §2](24-nakayama-positivity.md)的公式或直接用投射盖列，
\[
  p_A(\Omega X,\Omega Y)-p_A(X,Y)
          = t_X^t C_A t_Y-t_X^t d_A(Y)-d_A(X)^t P_A^{-1}t_Y .
\]
稳定项相消是 $h(X,\Omega Y)=h(Y,\nu X)$。累加连续 $L$ 步，$p_A(T^a X,T^a Y)$ 在两尾各自最终是至多三次多项式。于是由第 131 稿式 (5)，$e(T^a X,T^a Y)$ 亦然。但该数介于 $0$ 和固定的 $h(\Omega X,Y)$ 之间，故只能各自最终常数。用 $X=\Sigma U,Y=V$ 即证。

两种极限均在同时 $T$ 平移、同时 $\nu$ 作用下不变。$\nu$ 保持全部普通单模及根基切分。对每个固定标号系统 $\mathcal X=(X_i)$，两张表
\[
              (i^\pm(\Omega X_i,X_j))_{ij}                           \tag{2}
\]
仍分别可同时置换为严格三角阵。因为有限多个条目在同一足够远的位置全部达到极限，此时就是第 131 稿 §3 的表。两张表不必共用一个排列。

## 2　二差分的精确分离

对变量 $V$ 记 $\Delta_V F=F(U,TV)+F(U,T^{-1}V)-2F(U,V)$，第一变量类似。用[第 128 稿](128-positive-difference.md)定义的整数 $k_V(U)$，则有
\[
 \boxed{\begin{aligned}
       \Delta_V i^\pm(U,V)&=\Delta_U i^\pm(U,V)=k_V(U),\\
       \Delta_V i^\pm(V,\mathbb S U)&=k_V(\Omega U),\\
       r^\pm(TU,V)&=r^\pm(U,TV)=r^\pm(U,V).
 \end{aligned}}                                                       \tag{3}
\]
第二行的差分作用在表达式中出现的 $V$ 上。

证明。取 $|a|$ 充分大且方向固定，使 $T^a v_V$ 在 $x$ 上为零，$v_V=TV+T^{-1}V-2V$ 是分裂群的形式差。第 131 稿式 (5) 双线性部分恰消失，所以
\[
 \Delta_V i^\pm(U,V)
       =\dim\operatorname{Hom}_A(T^a\Sigma U,T^a v_V)=k_V(U).
\]
最后一步是第 128 稿 §2 的普通 Hom 差公式。在负向等差位置同样成立，因为该处仍给非负分解，唯一性强制相同。第一变量差分也可把 $T$ 的方向移到第二变量。于是对后一项得
\[
          k_{\mathbb S U}(V)
                =k_V(\nu^{-1}\mathbb S U)=k_V(\Omega U).
\]
第 128 稿给 $\Delta_V h(U,V)=k_V(U)+k_V(\Omega U)$。故 $\Delta_V r^\pm=0$。在整个双向整数轴上非负的仿射函数必为常数，得到 (3)。这里平方零给出的非负性不可略去。

特别，任一同系统的 $X_i,X_j$、任意整数 $n$ 都有
\[
 h(X_i,T^n X_j)=
       i^\pm(X_i,T^n X_j)+i^\pm(T^n X_j,\mathbb S X_i)
                                   +\delta_{ij}\epsilon_i^\pm,\qquad
                             \epsilon_i^\pm\in\{0,1\}.               \tag{4}
\]
因为 $n=0$ 时第一项必为零。对角的 $\epsilon_i^\pm=1$ 恰当第 131 稿式 (3) 对 $T^{\pm a}X_i$ 的恒等箭在相应尾部成立。未证明所有非周期标号都有相同的 $\epsilon_i^\pm$。

## 3　共同移位的精确误差

先不取正交系统。Serre 对偶给
\[
 i^\pm(\mathbb S U,\mathbb S V)-i^\pm(U,V)
                   = r^\pm(U,V)-r^\pm(V,\mathbb S U).                 \tag{5}
\]
由于同时 $\nu$ 不变，左边也就是共同施加 $\Omega$ 的改变量。右边在任一变量单独施加 $T$ 时不变。故当 $U,V$ 同属一个正交系统时，在 $V$ 换成 $T^nV$ 的全部位置，共同施加 $\Omega$ **完全不改变** $i^\pm$。事实上 $n=0$ 时移位前后在正交砖上均零。于是对任意 $b,n\in\mathbb Z$，
\[
                  i^\pm(\Omega^b X_i,\Omega^b T^n X_j)
                                          =i^\pm(X_i,T^n X_j).
\]

再记 $b_{ij}^{\pm,\to}=i^\pm(X_i,T X_j)$，
$b_{ij}^{\pm,\leftarrow}=i^\pm(X_i,T^{-1}X_j)$。有
\[
             b_{ij}^{\pm,\to}+b_{ij}^{\pm,\leftarrow}=k_{X_j}(X_i),
                  \qquad b_{ij}^{\pm,\to},b_{ij}^{\pm,\leftarrow}\ge0.
\]
例如 $n\ge1$ 时，
\[
 i^\pm(X_i,T^n X_j)
     =n b_{ij}^{\pm,\to}+\sum_{u=1}^{n-1}(n-u)k_{T^u X_j}(X_i).
\]
反向亦同。因而至少在这批同余类上，原稳定配对、非负整分解以及有限个二分选择就决定了整条切分秩列。没有把有向分配当成由稳定 Hom 维数唯一决定，也没有从这些关系推出单模等数。


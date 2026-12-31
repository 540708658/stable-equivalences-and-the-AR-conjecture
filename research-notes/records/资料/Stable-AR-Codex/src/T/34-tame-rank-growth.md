# 一般 tame 自入射代数的稳定 Hom 和复合秩差分界

2026 年 12 月 27 日。本文给出直接的参数维数证明，处理无统一周期时的边界秩。代数闭域 $k$，$A$ 为有限维 tame 自入射代数，$\mathcal T=\underline{\operatorname{mod}} A$，$\Omega=\Sigma^{-1}$，$\mathbb S=\Omega\nu$，$\tau=\Omega^2\nu$。记 $h(X,Y)=\dim_k\mathcal T(X,Y)$，$e(X)=h(X,X)$。

**主结论。** 对任意稳定对象 $X,V$ 有
\[
 \boxed{\quad |h(X,V)-h(X,\tau V)|\le 2\sqrt{e(X)e(V)} .\quad}       \tag{1}
\]
若 $f:U\to V$ 是任意稳定箭，$W$ 为其锥，记 $r_f(X)=\operatorname{rank}\mathcal T(X,f)$，则
\[
 \boxed{\begin{split}
 -2\sqrt{e(X)\big(e(U)+h(U,W)\big)}
 &\le r_f(X)-r_f(\tau^{-1}X)\\
 &\le 2\sqrt{e(X)\big(e(V)+h(\Omega W,V)\big)} .
 \end{split}}                                                        \tag{2}
\]
固定箭时，差分在整个 $\Omega$、$\nu$ 轨道上有统一常数界。固定 $X$ 时，$e(X)$ 是稳定端环维数，绝非随投射分解长度变化的普通端环维数。下面先单独证明 (1)，再证明更强的 (2)。后一证明在 $f=1_V$ 时也给出 (1)。

## 1. 参数维数的基本估计

给定约化模 $X,L$，用 $\mathcal T(X,\Sigma L)$ 表示普通 $\operatorname{Ext}^1_A(X,L)$。每个类取一个实现
\[
 0\to L\xrightarrow a M\xrightarrow q X\to0,\qquad
 L\xrightarrow{\underline a}M\xrightarrow{\underline q}X
      \xrightarrow{\beta}\Sigma L .                                 \tag{3}
\]
取 $\beta$ 所在扩张空间的任一线性子空间 $E$。令 $d=\dim_k L+\dim_k X$。

**参数数目。** 维数 $d$ 的所有中项同构类可由有限多个至多 $d$ 维的代数族覆盖。按不可分解项的维数分拆 $d$，每项由 tame 定义只需有限多个一参数族和有限多个点，取直和即可。允许中项含投射项。这里计算的是同构类所需的参数，标定箭的参数另计。关于 tame 的一参数定义可参见 [Chen–Chen–Wen–Xia，§1](https://arxiv.org/pdf/2611.41684#page=2)。

对每个固定的中项 $M$，取所有可由 (3) 实现且 $\beta\in E$ 的二元组 $(\underline a,\beta)$。对于给定 $\underline a$，$\beta$ 的可能集合包含于 $\operatorname{Aut}_{\mathcal T}(X)$ 的一个轨道，因同一首箭的两个三角之间可取在前两项为恒等的三角同构。这个纤维的维数至多 $e(X)$，故二元组集合的维数至多
\[
                              h(L,M)+e(X).
\]

**可构造性细节。** 普通箭 $a,q$ 满足模同态方程、秩条件和 $qa=0$。固定 $L\hookrightarrow I(L)$，再加入延拓 $M\to I(L)$，令其模掉 $L$ 后的箭等于某支 $X\to\Sigma L$ 与 $q$ 的复合，即可记录连接类。对普通 Hom 空间模掉经投射分解的箭，所得投影可以用矩阵求出。随中项参数变化时，普通 Hom 是线性方程的核，经投射分解的子空间是经有限个固定投射的复合的张成。按有关秩和非零子式作有限个可构造分层，各层可用消元选取相应坐标。取像、取纤维及下文的维数估计因而都是有限型可构造集的计算。这也适用于可数的代数闭域。

若对给定 $L,X,E$，每一中项上固定 $\beta$ 后，$\underline a$ 的纤维维数至少为 $h(L,M)-c$，其中 $c$ 不依赖中项，则
\[
                           \dim E\le d+e(X)+c .                       \tag{4}
\]
只需对非空纤维估计。事实上固定中项的 $\beta$ 的集合维数至多 $e(X)+c$，再加同构类的参数维数 $d$ 即得。用中项代表替换同构模不改变连接类。即使 $h(L,M)-c$ 为负，这个上界也仍成立。

## 2. 直接证明稳定 Hom 界

先取 $L=\Omega V$，$E=\mathcal T(X,V)$。由长正合列
\[
                    h(L,M)\le e(L)+h(L,X).
\]
只计 $\underline a$ 的全部参数便已经给出
\[
         h(X,V)\le \dim_k X+\dim_k\Omega V+e(X)+e(V)+h(\Omega V,X).
\]
将 $X,V$ 分别换成 $X^{ap},V^{bp}$，其中 $a,b,p$ 是正整数，上标表示直和重数。除以 $p^2$，令 $p$ 趋于无穷得
\[
     ab\big(h(X,V)-h(\Omega V,X)\big)\le a^2 e(X)+b^2 e(V).
\]
对 $a/b$ 用有理稠密性取下确界，右端除以 $ab$ 后得到 $2\sqrt{e(X)e(V)}$。有稳定零项时由定义直接成立。

由 Serre 对偶 $h(\Omega V,X)=h(X,\tau V)$。再对 $(\Omega V,X)$ 用同一个单侧估计，第二项 $h(\Omega X,\Omega V)=h(X,V)$，故也得到反向，完成 (1)。

## 3. 固定复合的秩差

仍取 $L=\Omega V$。现在取 $E=\operatorname{im}\mathcal T(X,f)$，固定三角
\[
                     U\xrightarrow f V\xrightarrow g W\to\Sigma U .
\]
在 (3) 中有 $g\beta=0$，由长正合列存在稳定箭 $b:M\to\Omega W$ 满足
\[
                          b\,\underline a=\Omega g                    \tag{5}
\]
（旋转产生的符号可吸收到 $b$ 内）。下面在稳定范畴略去下划线。

固定 $\beta$ 时，$a$ 的纤维包含 $\operatorname{Aut}_{\mathcal T}(M)a$。每个稳定自同构可以提升到普通自同构，因为在约化部分经投射分解的理想落在端环根基，投射项上可补恒等。轨道的维数为
\[
             \dim O,\qquad O=\operatorname{End}_{\mathcal T}(M)a,
\]
因为单位群是端环仿射空间的非空开集，右乘 $a$ 为线性映射。估计 $O$ 在 $\mathcal T(L,M)$ 中的余维数。

先后施行
\[
 \mathcal T(L,M)\xrightarrow{q_*}\mathcal T(L,X)
     \xrightarrow{(\Omega f)^*}\mathcal T(\Omega U,X).
\]
第一箭的核维数至多 $e(V)$，第二箭的秩由 Serre 自然对偶等于 $r_f(\tau^{-1}X)$。具体地，对偶是
$\mathcal T(X,\tau U)\to\mathcal T(X,\tau V)$。

现在只看第二箭的核。若 $qy$ 在此核内，则 $qy=z\,\Omega g$，其中 $z:\Omega W\to X$。若 $\beta z=0$，可写 $z=qz'$，由 (5)
\[
                           qy=qz'ba\in q_*O .
\]
能沿 $q$ 提升的 $z$ 在所有 $z$ 中的余维数至多 $h(\Omega W,V)$，故第二箭的核在模掉 $q_*O$ 后的像维数至多此数。综上
\[
       h(L,M)-\dim O
              \le e(V)+r_f(\tau^{-1}X)+h(\Omega W,V).                \tag{6}
\]
这里无需 $O$ 含在两个箭的合成的核中。只是在目标商空间里分别估计第二箭核的像及一个补空间的像。

代入 (4)，得
\[
     r_f(X)-r_f(\tau^{-1}X)
         \le d+e(X)+e(V)+h(\Omega W,V).
\]
把 $X$ 换成 $ap$ 份，三角 $U\to V\to W\to$ 换成 $bp$ 份，照 §2 缩放并取下确界，得到 (2) 的右半。

取相反三角范畴。它由反代数实现，仍 tame，平移为 $\tau^{-1}$，悬移为 $\Omega$，$f^{\rm op}$ 的锥是 $\Omega W$。由 Serre 对偶
\[
          r_{f^{\rm op}}^{\rm op}(\mathbb S Z)=r_f(Z).
\]
用右半式于相反范畴，测试对象取 $\mathbb S\tau^{-1}X$。锥项变为 $h(U,W)$，这就是左半式。

## 4. 对稳定正交族和极小分解的推论

取两组分别稳定正交的对象 $X_i,V_j$，每个稳定端环维数一。置
\[
     \Delta_{ij}=h(X_i,V_j)-h(X_i,\tau V_j).
\]
对任意非负实列 $u,v$，
\[
               |u^{\mathsf T}\Delta v|\le 2\|u\|_2\|v\|_2 .           \tag{7}
\]
先取整数重数的直和，利用正交性，再用稠密性。每行、每列的正部和负部各自的平方和都至多四。因此正部至多是一项 $2$ 或至多四项 $1$，负部同理。带符号向量不能直接代入 (7)。

令 $S_a$ 为单模，$P$ 表示 $\nu$ 在它们上面的置换。设 $b_{j,a}=h(\Omega^j X,S_a)$，即第 $j$ 次 syzygy 的顶重数。在 (1) 取首项 $\Omega^{j+2} X$、次项 $S_a$ 给出 $|b_{j+2,a}-b_{j,Pa}|\le2\sqrt{e(X)}$，故按此处 $P$ 的约定，统一写作
\[
                 |b_{j+2,P^{-1}a}-b_{j,a}|\le 2\sqrt{e(X)} .         \tag{8}
\]
单模均为非投射标号。分奇偶对 $j$ 迭代，得到 $\dim_k\Omega^j X=O(1+|j|)$，因为投射盖维数至多为顶长度乘最大的不可分解投射维数。特别地所有有限维模的复杂度至多二。此结论不假设有限生成上同调、对称性或整体周期。

历史边界可参见 [Farnsteiner，Tameness and Complexity of Finite Group Schemes，§1](https://www.math.uni-kiel.de/algebra/de/farnsteiner/material/Complex-Grps.pdf#page=1)。其中说明了 Rickard 原论证中被指出的问题，并在有限群概形情形给出另一种处理。本文 §1–2 用每个稳定三角首箭的参数和第三对象的稳定自同构轨道控制扩张类，完全不使用从个别参数族推出 wild 的判据。未据此作首创性判断。

## 5. 界的精度与问题范围

在 $k[x,y]/(x^2,y^2)$ 上取单模 $S$，由[第 3 稿 §5](03-euler.md)，$h(\Omega^j S,S)=j+1$ 对 $j\ge0$ 成立。因代数对称，$j\ge2$ 时 $h(\Omega^j S,\tau S)=j-1$。两端稳定端环维数都为一，所以 (1) 的常数二达到，(2) 取恒等箭同样达到。

差分有界不推出原序列有界。该例的原边界秩仍可线性增长。(2) 控制的是平移一个 $\tau$ 步长的变化，不能直接拿来丢掉长正合列最远端的秩。下一步要使两端出现的位置相差固定步长。

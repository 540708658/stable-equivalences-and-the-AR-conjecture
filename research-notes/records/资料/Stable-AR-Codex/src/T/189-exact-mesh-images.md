# 每个单方向都精确看见被命中分支的全部网格缺额

2026 年 12 月 28 日。仍取代数闭域上 tame 自入射代数，$H$ 表示稳定 Hom。沿用第 180、181、187 稿的内在一般像 $D_I(X,Y)=H(X,Y)/K_I(X,Y)$，维数 $d_I$。本稿大写 $D_I$ 表示向量空间，不是第 181 稿的整数距离。说 $X$ 被 $I$ 命中，意为某个 $i\in I$ 上 $b_i(X)>0$。$I$ 允许是单点，完全不要求在合痕或 Nakayama 下封闭。

## 1　结论

令 $\tau V\xrightarrow a M\xrightarrow b V\to\mathbb S V$ 为稳定 AR 三角，$R=[\tau V]+[V]-[M]$。对任意不可分解 $X$，
\[
 \boxed{\qquad d_I(X,R)=[X=V][X\text{ 被 }I\text{ 命中}],\qquad
 d_I(R,X)=[X=\tau V][X\text{ 被 }I\text{ 命中}].\qquad}              \tag{1}
\]
等号按同构类理解。两项的一般像在中间均正合。特别地，每个 $b_i$ 的非零支撑是稳定 AR 分支的并。在一个被命中的分支上，连同到分支外的箭在内，
\[
         K_I(X,Y)\subseteq \operatorname{rad}^{\infty}(X,Y)
                \quad(X\text{ 被 }I\text{ 命中}).                   \tag{2}
\]
靶被命中时也成立。取全部方向，即得到所有非周期对象上的结论。

## 2　将 Serre 的第二个方向集向后移一步

置 $J=\sigma^{-1}I$，$\Theta_I=\prod_{i\in I}\Theta_i$。对无周期项的 $X$ 和任意 $Y$，定义
\[
     e_{I,J}(X,Y)=h(X,Y)-d_I(X,Y)-d_J(Y,\mathbb S X).
\]
则
\[
                e_{I,J}(\Theta_I X,Y)=e_{I,J}(X,Y).                 \tag{3}
\]
这是本稿的关键。若两个方向集都取 $I$，合痕不封闭时没有这种推导。

具体地，取 $i\in I$，$j=\sigma^{-1}i$。令 $U$ 为 $i$ 上的一般齐次口，$L=U^{b_i(X)}\to X\to\Theta_i X\to\Sigma L$ 取全评价三角。写 $t_U(X,Y)$ 为箭在该口同时求值的秩。长正合列给
\[
 h(\Theta_i X,Y)-h(X,Y)=b_i(X)b_j(Y)-t_U(X,Y)-t_{\Sigma U}(\Sigma X,Y).
\]
这里 $\Sigma U$ 是方向 $j$ 上的一般口。两次秩恰为到 $H(L,Y)$ 及 $H(\Sigma L,Y)$ 的限制秩。第 180 稿 (3) 的同时核版给
\[
 \begin{aligned}
 d_I(\Theta_i X,Y)-d_I(X,Y)&=-t_U(X,Y),\\
 d_J(Y,\mathbb S\Theta_i X)-d_J(Y,\mathbb S X)
                &=b_i(X)b_j(Y)-t_{\Sigma U}(\Sigma X,Y).
 \end{aligned}
\]
第二式用 $\mathbb S\Theta_i=\Theta_j\mathbb S$ 和 $\tau U=U$。若 $Y$ 有周期项，先将这些项分出，两个 $d$ 在其上为零，而一般口可避开所给周期项上的全部有关非零 Hom。三式相减，逐个 $i$ 得 (3)。

## 3　逐项消去缺额

未被命中时相应行列恒零。设 $X$ 被 $I$ 命中。对 $X_n=\Theta_I^nX$，充分大 $n$ 时
\[
       h(X_n,R)=0,\qquad d_I(X_n,R)=0,\qquad d_J(R,\mathbb S X_n)=0.
\]
第一式用 $h(Y,R)=[Y=V]+[Y=\Omega V]$，且 $X_n$ 无重复。第二式用第 187 稿 (4)。第三式将 $\Sigma X_n=\Theta_J^n\Sigma X$ 代入该稿的网格可加性，
\[
                d_J(R,\tau\Sigma X_n)=d_J(\Sigma X_n,R)=0 .
\]
由 (3) 得 $e_{I,J}(X,R)=0$。另一方面，一般口求值把 $a,b$ 分别送到单射、满射，前后复合在相应的商上保留所需单满性。右几乎分裂与左几乎分裂分别给
\[
          d_I(X,R)\le[X=V],\qquad
          d_J(R,\mathbb S X)\le[\mathbb S X=\tau V]=[X=\Omega V].
\]
例如第一式右端为一时，$H(X,M)\to H(X,V)$ 的余核一维，传到商后至多一维。中间可能的非正合只会减小左端。上述两式之和恰为等号，故各项均取等。再用第 187 稿 $d_I(R,\tau X)=d_I(X,R)$ 得 (1)。取等迫使两列均在中间正合。

## 4　无限根基

固定被 $I$ 命中的不可分解 $X$。对任何 $f\in K_I(X,V)$，$f$ 不是可逆箭，故写 $f=bg$。由中间正合性，存在 $u:X\to\tau V$ 使 $g-au$ 属于 $K_I(X,M)$。于是 $f=b(g-au)$。分出 $M$ 的各项反复进行，任意步后 $f$ 仍经该长度的根基链分解，得到 (2)。固定靶的反向证明一样。若被命中与未被命中两点相邻，连接它们的不可约箭是一支共同核中的箭，(2) 矛盾。因此支撑在每条分支整件出现或整件消失。

更具体地，$D_I$ 在被命中分支上含有全部有限路径层的信息，因为模 $K_I$ 后再模无限根基得到原来的有限路径商。这里并未证明 $K_I=\operatorname{rad}^\infty$，也未把该商当成某个已经实现的模范畴。$I$ 取空集时结论只给零等式。

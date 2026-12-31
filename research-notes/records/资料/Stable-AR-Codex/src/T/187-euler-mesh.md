# 单方向和联合 Euler 差对全部 AR 网格可加

2026 年 12 月 28 日。代数闭域上 tame 自入射代数。$I$ 为第 145 稿原端方向集的任意子集，允许不是完整合痕轨。写
\[
              \epsilon_I(X,Y)=d_I(X,Y)-d_I(Y,\tau X).
\]
这里 $d_I$ 是全部选定方向的同时一般像在 $k$ 上的维数。第 185 稿的额外方向若在原端检测周期对象，不自动适用本稿。

## 1　定理

对任意稳定 AR 三角
\[
                 \tau V\xrightarrow a M\xrightarrow b V
                               \xrightarrow{\delta}\mathbb S V
\]
及任意 $X$，有
\[
   \boxed{\quad
   \epsilon_I(X,\tau V)+\epsilon_I(X,V)=\epsilon_I(X,M),
   \quad
   \epsilon_I(\tau V,X)+\epsilon_I(V,X)=\epsilon_I(M,X).
   \quad}                                                           \tag{1}
\]
这是对全部分支的网格可加性，不只在周期管上。证明没有假设一般像本身给正合函子。

## 2　两向的半正合不等式

写 $R=[\tau V]+[V]-[M]$ 为虚组合。任一方向在一般位置的口与有关不可分解项及其相邻移位不同构，施行稳定 Hom 得三项短正合，故 $b_i(R)=0$。

若 $V$ 不是 $Y$ 的直和项，稳定层的 $H(Y,M)\to H(Y,V)$ 满，故在一般像的商空间上也满。而 $H(Y,\tau V)\to H(Y,M)$ 在一般像的商空间上为单射，因为 $a$ 在各方向一般求值下都是单射。两箭复合为零，得
\[
                            d_I(Y,R)\le0.                            \tag{2}
\]
同理若 $\tau V$ 不是 $Y$ 的直和项，有
\[
                            d_I(R,Y)\le0.                            \tag{3}
\]
中间的核未必由前一项给出，因此这里必须先用不等式。

## 3　把测试物分别推向两尾

去掉 $X$ 的周期项，因它们在 $\epsilon_I$ 内恒零。置 $T=\prod_{i\in I}\Theta_i$。用第 180 稿 (3) 的共同核版本，沿一个方向变换时
\[
        \epsilon_I(\Theta_i X,Z)
           =\epsilon_I(X,Z)-b_i(X)b_i(Z)\qquad(i\in I).
\]
因 $b_i(R)=0$，故 $\epsilon_I(T^n X,R)=\epsilon_I(X,R)$ 对所有整数成立。对每个固定 $Z$，
\[
     d_I(T^n X,Z)=0,\qquad
     d_I(Z,T^{-n}X)=0\qquad(n\gg0).                                \tag{4}
\]
事实上第一个式子只要当前联合一般像非零，选其中给非零的一项一般口变换便至少减一，其他方向的前复合不会增加。也可在一整批口上求同时核。第二式用 $d_I(TX,TY)=d_I(X,Y)$。还可把 $X$ 换成 $\tau X$。

若某项 $X'$ 在 $I$ 上被命中，$T^n X'$ 无重复同构类，由第 182 稿 (7)，亦可直接用 $\epsilon_I(X',T^nX')$ 的非零线性增长。未命中部分在全部式子中均可先移除。故在两端充分远时分别可以使用 (2)(3)。用正向 $T^n X$，第一变量向 $R$ 的 $d_I$ 为零，故
\[
               \epsilon_I(X,R)=-d_I(R,\tau T^nX)\ge0 .
\]
用负向 $T^{-n}X$，得
\[
               \epsilon_I(X,R)=d_I(T^{-n}X,R)\le0.
\]
于是等号成立。换向用 $\epsilon_I(Y,\tau Z)=-\epsilon_I(Z,Y)$ 即得 (1)。同时证明了在相应远端，(2)(3) 的中间正合性确实恢复。

## 4　推广的精确条件

同一证明适用于任意三角 $U\to M\to V\xrightarrow f\Sigma U$，只要满足下列两项。

* $f,\Omega f$ 在所用方向的一般像均为零，故一般求值给短正合。
* 对固定 $X$，充分大的 $n$ 有 $H(T^{-n}X,M)\to H(T^{-n}X,V)$ 满及 $H(M,\tau T^nX)\to H(U,\tau T^nX)$ 满。

后一条可放宽为作用到相应联合一般像的商空间后满。普通满性可在原箭上检验，两个条件分别为 $r_f(T^{-n}X)=0$ 和 $r_f(T^n X)=0$，第二个用 $\mathbb S^{-1}\Sigma=\tau^{-1}$ 及 Serre 对偶。这明确给出了将网格可加性继续推广所遇的边界。只知道这两个数有界并不够。

## 5　一个后果

任意两件非周期对象 $X,Y$ 若在稳定 AR 箭图中通过虚网格关系相等，则它们对全部单方向及联合 $\epsilon$ 的行和列一致。对每一条具有 $\mathbb Z A_\infty$ 形状的分支，可逐个取准长一的项及其平移的连续和，得到 $b_i,d_I-d_I^{t}\tau$ 的值。此处没有把网格关系认作全部三角关系。

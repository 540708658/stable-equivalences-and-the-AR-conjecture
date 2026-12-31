# 局部自入射代数添入任意长度的单列生成元

2026-12-16。接 [被二次根基消去的一次生成元](LOCAL-1a58f38ca5.md)。这次允许 $x^m$ 才到达单底。仍取代数闭域 $k$，特征不限，左模。

**定理。** 设 $D$ 为任意有限维基本非半单局部 Frobenius 代数，$L=\operatorname{rad}D$，$\operatorname{soc}D=k\sigma$。取 $m\ge2$，令
\[
           A=D\oplus kx\oplus\cdots\oplus kx^{m-1},
                 \qquad Lx=xL=0,\qquad x^m=\sigma .
\]
则 $A$ 上全部有限 weak SMS 恰为 $\{\Omega^q S\}$，其中 $S$ 是唯一普通单模，$q$ 取遍整数。特别地，普通稳定等价保持非投射单模数。这里不假设 $D$ 满足任何计数定理，也不限制其 Loewy 长度、分次、对称性或生成元数目。

$A$ 仍为基本局部 Frobenius 代数。取 $D$ 上在 $\sigma$ 处为一的 Frobenius 泛函，令其在新加的幂上为零，则新幂之间的配对为反对角单位阵。记 $J=\operatorname{rad}A$，$I=\operatorname{soc}A=k\sigma$。$x$ 是中心元。在 $A/I$ 中，$x$ 的正幂张成截断多项式的根基，与 $L/I$ 的两个方向的乘积都是零。

## 1. 非平凡 Jordan 块的数目

取任意有限 weak SMS 中的非单成员 $X$，$T=X/JX$，$R=\operatorname{soc}X$，$t=\dim T$，$s=\dim R$。有 $IX=0$，$R\subseteq JX$。记
\[
             a(X)=\dim xX/x^2X=\dim(xX\cap R).
\]
第二个等号来自 $Lx=0$，在 $xX$ 上取 $x$ 的核即得 $xX\cap R$。这个数是 $x$ 作用的大小至少二的 Jordan 块数。由于 $xJX=x^2X$，自然有 $a(X)\le\min(t,s)$。

事实上
\[
                            a(X)=\min(t,s).                           \tag{1}
\]
反设严格小于两数。可取非零顶向量，其提升 $v$ 满足 $xv=0$，因为若 $xv\in x^2X$，把 $v$ 减去 $xX$ 中一个向量即可。再取 $r\in R\setminus xX$ 和 $T$ 上在该顶向量处取一的线性泛函 $\varphi$。把 $x$ 的作用改为
\[
                      x_c(u)=xu+c\varphi(\bar u)r .
\]
保留 $D$ 的作用。因 $R\subseteq JX$，交叉项及新加项平方都为零，$x_c^j=x^j$ 对 $j\ge2$ 成立，且 $x_c$ 与 $L$ 的乘积仍为零。得到无投射项的一参数模族。对 $c\ne0$，新像含 $r$，也含原来的整个像，故秩严格变大。这与 [前篇 §2](LOCAL-1a58f38ca5.md) 的开集论证矛盾，得 (1)。

## 2. 末端的顶向量产生最长的单列

设 $t\le s$。由 (1)，$T\to xX/x^2X$ 是同构。将 $A/I$ 中的 $x$ 乘上非零标量 $c$ 而保持 $D/I$ 不动。这是去底商的自同构。再次用开集论证，取可逆线性算子 $h$，使 $hx=cxh$，$h$ 与 $D$ 的作用交换。可要求 $c^j\ne1$ 对 $1\le j\le m\dim X$ 都成立。

可取顶上出现的特征值 $\alpha$，使 $c\alpha,\ldots,c^{m-1}\alpha$ 在顶上全不出现。否则从每个顶特征值都能向前走 $1$ 到 $m-1$ 步到另一个顶特征值，沿有限集合走出圈，违反 $c$ 的选取。在各广义特征空间中提升顶基，选一个位于 $\alpha$ 空间的顶基提升 $v$。

$LX$ 由 $L$ 作用于这些顶生成元张成，因为 $Lx=0$ 且 $L$ 为理想。$L$ 保持广义特征空间，所以 $LX$ 没有上述任何一个被排除的特征值的分量。特别地
\[
                           xv\notin LX+x^2X.                          \tag{2}
\]
确实 $xv$ 位于 $c\alpha$ 空间，且不在 $x^2X$ 内，而 $x^2X$ 对 $h$ 不变。

中心元 $x$ 在 $X$ 上给出幂零的 $A$-自同态，由稳定砖条件，它经投射分解。故对若干个 $A$-同态 $f_j:X\to A$ 和向量 $u_j\in X$ 有
\[
                                xv=\sum_j f_j(v)u_j .
\]
所有 $f_j(v)$ 均在 $J$，否则分裂出投射直和项。由 (2)，至少有一个 $f_j(v)$ 的 $x$ 一次项系数非零。将其左乘 $x^{m-1}$，得到非零的 $\sigma$ 倍数。因此
\[
                      x^{m-1}v\ne0,\qquad x^{m-1}v\notin LX .         \tag{3}
\]
第二个断言再用 $c^{m-1}\alpha$ 不在顶上出现。

## 3. 下一次合痕的底不全在 $x$ 的像里

用所选顶基提升取投射盖 $p:A\otimes_k T\to X$，核为 $X'$。设对应于 $v$ 的顶基向量为 $\bar v$。有
\[
              \operatorname{soc}X'=k\sigma\otimes T,\qquad
                         \sigma\otimes\bar v\notin xX'.               \tag{4}
\]
第一条由 $IX=0$ 得到。若第二条不成立，取 $w\in X'$ 使 $xw=\sigma\otimes\bar v$。比较 $A$ 中各个 $x$ 幂的系数，必有
\[
                     w=x^{m-1}\otimes\bar v+w_L,\qquad
                                 w_L\in L\otimes T .
\]
由 $p(w)=0$ 得 $x^{m-1}v\in LX$，违反 (3)。

若 $X'$ 非单，则它是共同施 $\Omega$ 后的有限 weak SMS 的成员。由 (4) 和 (1)，
\[
          t(X)\le s(X)\quad\Longrightarrow\quad
                      t(X')<s(X')=t(X).
\]
如同前篇 §4，如果所有整数次合痕都非单，顶维数必在某个方向无限严格下降，矛盾。于是系统某次移位含普通单模，由局部性只剩这一项。反向和普通稳定等价的结论亦同前篇。证毕。

**边界。** 该结论允许 $D$ 极为一般，限制落在所添的一个生成元上。这里只要求存在这样一支，不要求整个根基为单列理想之和。若不同生成元之间存在非零的交叉长路，或 $x$ 并非中心元，则 §2 中的分解不再自动成立。若 $m=2$，前篇还允许只知有一对 $x,y$ 而 $x$ 未必中心。

## 4. 只假设去底商中存在这一支，或只检验一次乘法矩阵的秩

上述证明可以在非对称情形放宽。设 $A$ 直接给定，为基本非半单局部 Frobenius 代数。令 $I=\operatorname{soc}A$。以下任一个条件成立就有同样结论。

1. $J/I$ 是两个双边理想的直和，其中一个作为无幺代数同构于 $t k[t]/(t^m)$，$m\ge2$，另一个允许为零。
2. 存在 $x\in J$ 与 $m\ge2$ 使 $x^m\ne0,\ x^{m+1}=0$，且在正则模的底空间上
\[
                             \dim_k xA=m .                            \tag{5}
\]
这等价于左乘 $x$ 的 Jordan 型只有一个大小至少二的块，且此块大小为 $m+1\ge3$。也可用右乘。

先证条件 2。$xA$ 含有 $m$ 个线性无关的幂 $x,\ldots,x^m$，从而恰由它们张成。由 Frobenius 配对，$\dim_k Ax=\dim_k xA$。具体地，$\lambda((ax)b)=\lambda(a(xb))$ 使两个乘法算子互为对偶。因此 $Ax=xA$，两边均为上述幂的张成空间。根基作用给 $xJ=Jx=\langle x^2,\ldots,x^m\rangle$，且 $I=kx^m$。取
\[
              L=\{a\in A:xa=0\},\qquad
                 J=\langle x,\ldots,x^{m-1}\rangle\oplus L.
\]
$L$ 是双边理想，因为 $xA$ 由正次幂张成。再由 $Lx\subset Ax\cap L=I$，得
\[
                         xL=0,\qquad Lx\subseteq I .                 \tag{6}
\]
这也给出条件 1。

检查前三节。$D$ 可用子代数 $k1+L$ 代替。所有无投射项模都被 $I$ 杀掉，故 $x$ 在它们上面的作用仍为 $A$-线性，§2 使用的幂零自态射依旧经投射分解。根基作用的扰动及缩放只在去底商中进行，因而仍然允许。在普通投射盖内部用到的是 $xL=0$，由 (6) 正好成立。其余步骤不变。尤其不需要 $x$ 在 $A$ 中中心。

反向，从条件 1 提升 $t$ 为 $x$，把另一个理想的原像记为 $L_0$。$xL_0,L_0x\subseteq I$，$x^m\in I$。因 $x^{m-1}\notin I$，有 $x^{m-1}J\ne0$。若 $m\ge3$，则 $x^{m-1}L_0=0$，所以 $x^m$ 非零，且 $xA$ 恰为这 $m$ 个正次幂的张成空间。若 $m=2$，则 $x\notin J^2$ 且 $xJ\subseteq I$，直接用前篇即可。此时 $x^2$ 可能为零，故不把条件 1 和 2 对全部 $m$ 说成等价。

**例子。** 取 $m,l\ge3$，基为 $1,x,\ldots,x^{m-1},z,\ldots,z^{l-1},\sigma$。同字母按
\[
           x^m=z^l=\sigma,\qquad xz=0,\qquad zx=\sigma
\]
乘，$\sigma$ 被根基双侧消去，其他混合乘积为零。乘法结合，取 $\sigma$ 的系数为 Frobenius 泛函，在两组正次幂上配对矩阵为分块下三角，对角块为反对角单位阵。此代数不对称，因为 $\sigma=zx-xz$ 是交换子，任何对称化迹都只能在 $\sigma$ 处取零。它还满足 $\operatorname{ann}J^2\subseteq J^2$，可分别乘 $x^{m-1}$ 与 $z^{l-1}$ 检验一次系数。左乘 $x$ 满足 (5)，故全部有限 weak SMS 仍然只由单模的共同合痕给出。

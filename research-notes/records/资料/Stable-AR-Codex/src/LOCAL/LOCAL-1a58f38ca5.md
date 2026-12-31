# 具有一个被二次根基消去的一次生成元的局部自入射代数

2026-12-16。以下为独立推导，供复核。本文不使用任何等数归约、形变、分次提升或 SMS 的实现定理。与 [拆开短成员](LOCAL-97ec5f78b1.md) 共享的思想是只缩放去底商中一段被根基消去的作用。下面将证明压缩到一对元素，并从头给出。

**定理。** 设 $A$ 是代数闭域 $k$ 上有限维基本非半单局部自入射代数，$J=\operatorname{rad}A$，$S=A/J$。假设
\[
              \operatorname{ann}_A(J^2)\not\subseteq J^2 .             \tag{1}
\]
则稳定范畴中每个有限 weak SMS 都是
\[
                            \{\Omega^m S\}\qquad (m\in\mathbb Z).
\]
这些单项集也确实都是 SMS。特别地，任意与 $A$ 普通稳定等价的有限维代数恰有一个非投射单模。不要求等价来自张量，也不要求三角性或 $k$-线性。代数不必对称，特征不限。

这里有限 weak SMS 指有限稳定正交砖族，每个非零稳定对象到其中某一项有非零稳定映射。取左模，$\mathcal T=\underline{\operatorname{mod}}A$。所有成员均取无投射直和项的代表。$J^2=0$ 时 $A$ 是对偶数代数，非投射不可分解只有 $S$，以下设 $J^2\ne0$。

## 1. 一对元素

记 $I=\operatorname{soc} A=k\sigma$，$W=\operatorname{ann}_A(J^2)$。由于 $A$ 基本自入射，取在 $\sigma$ 上为一的 Frobenius 泛函 $\lambda$。左右消去子相同，因为 Nakayama 自同构保持每个 $J^r$，两侧关于 $\lambda(xy)$ 的正交空间相等。故
\[
                W\subseteq J,\qquad JW+WJ\subseteq I\subseteq J^2.
\]
条件 (1) 即存在 $x\in J\setminus J^2$，其在 $A/I$ 中的像被根基从两侧消去。等价地，$J/I$ 作为左模有单模直和项。后一说法用到了 $I\subseteq J^2$，故单底在顶投影下非零即分裂。

选这样的 $x\in W\setminus J^2$。$W$ 的右消去子为 $J^2$，由 Frobenius 非退化配对下的双正交即得。因此可取 $y\in W$ 使 $yx=\sigma$。特别 $y\notin J^2$。置
\[
                  L=\{a\in J:ya=0\},\qquad J=kx\oplus L .
\]
$L$ 包含 $J^2$，是双边理想。只要求 $yL=0$，不要求 $Ly=0$ 或 $x=y$。

## 2. 有限弱生成迫使从顶到底的映射有最大秩

先记录一个直接的开集论证。若 $X$ 是有限 weak SMS 的一项，且 $X_c$ 是固定底空间上的一参数多项式模族，在参数 $c_0$ 给出 $X$，附近均无投射项，则在 $c_0$ 的某个非空 Zariski 开邻域中 $X_c\cong X$。

确实，对任意固定 $V$，普通 $\operatorname{Hom}_A(X_c,V)$ 是矩阵的核，维数上半连续。经投射分解的子空间维数下半连续，因为它是复合
\[
              \operatorname{Hom}_A(X_c,A)\otimes_k
                \operatorname{Hom}_A(A,V)\longrightarrow
                             \operatorname{Hom}_k(X_c,V)
\]
的像。第一因子通过 $\lambda$ 同构于底空间的对偶，逆用对偶基表示，随 $c$ 正则变化。具体地，若 $\lambda(u^*u')=\delta_{u,u'}$，则把泛函 $\varphi$ 送到 $v\mapsto\sum_u u\varphi(u^*v)$。故稳定 Hom 维数上半连续。对系统其余有限多项，附近均无来自 $X_c$ 的非零稳定映射。弱生成性迫使到 $X$ 的稳定 Hom 非零，在缩小的邻域内恰为一维。于是普通 Hom 和投射因子两个维数均保持不变。在恒秩的核方程中用非零最大子式消元，恒等态射能正则延拓，其行列式在更小开集仍非零。断言得证。

当 $X$ 非单时写
\[
        T_X=X/JX,\quad R_X=\operatorname{soc}X,\quad
        t(X)=\dim_k T_X,\quad s(X)=\dim_k R_X .
\]
此时 $R_X\subseteq JX$，且 $IX=0$。对每个 $a\in W\setminus J^2$，左乘 $a$ 给出从 $T_X$ 到 $R_X$ 的映射，且
\[
                        \operatorname{rank} a_X=\min(t(X),s(X)).     \tag{2}
\]
事实上可将 $a$ 的作用任意加上 $X\twoheadrightarrow T_X\to R_X\hookrightarrow X$，固定 $J$ 中一个包含 $J^2$ 的向量空间补上的作用。新加的箭与原来任一根基作用相乘都为零，彼此相乘也为零。故所有根基元乘积的作用不变，仍为 $A/I$-模，且无投射项。沿一条把 $a$ 作用改到最大秩的直线，开集论证迫使原来的秩已是最大。这里的秩是作用在整个底空间上的秩，变化过程中不必假定顶和底不变。

## 3. 从一次合痕到下一次

**关键推论。** 设 $X$ 与 $X'=\Omega X$ 均非单，$X$ 属于某个有限 weak SMS。则
\[
                  t(X)\le s(X)\quad\Longrightarrow\quad
                       t(X')<s(X')=t(X).                             \tag{3}
\]

按 $J=kx\oplus L$，在 $A/I$ 中只把 $x$ 乘上 $c\in k^\times$，固定 $L/I$。这给出自同构，因为 $x$ 被根基两侧消去，根基平方在 $L/I$ 中。由 §2 可取 $X\to X_c$ 的同构 $h$，并要求 $c^j\ne1$ 对 $1\le j\le\dim X$ 成立。这里只要避开有限多个值，$k$ 可以是有限域的代数闭包。视 $h$ 为底空间上的可逆算子，则
\[
                       hx=cxh,\qquad ha=ah\quad(a\in L).
\]
用 $X_\alpha$ 表示 $h$ 的广义特征空间，此处下标指特征值。$L$ 保持各 $X_\alpha$，而 $xX_\alpha\subseteq X_{c\alpha}$。顶空间也有相应分解。选一个在顶上出现的 $\alpha$，使 $c\alpha$ 不在顶上出现。否则乘 $c$ 会置换顶上有限的非零特征值，违反 $c$ 的选取。

在各广义特征空间中分别提升一组顶基，以这些生成元取投射盖
\[
                     p:P=A\otimes_k T_X\longrightarrow X.
\]
记 $T_\alpha$ 为所选特征值在顶上的分量，$T_\alpha\ne0$。$X'=\ker p\subset JP$，且 $\operatorname{soc}X'=\operatorname{soc}P=k\sigma\otimes T_X$，因为 $IX=0$。任一 $w\in X'$ 唯一写成
\[
                         w=x\otimes v+w_L,\qquad
                                     w_L\in L\otimes T_X .
\]
在 $p(w)=0$ 中取 $c\alpha$ 分量。$p(w_L)$ 没有该分量，因为所用顶生成元没有此特征值，$L$ 保持特征值。因此
\[
                              x_X(v_\alpha)=0 .
\]
若 $t(X)\le s(X)$，由 (2) 这个 $x_X$ 是单射，故 $v_\alpha=0$。但
\[
                              yw=\sigma\otimes v
\]
因 $yL=0$。所以 $y X'$ 在 $\sigma\otimes T_\alpha$ 上的投影为零，不可能等于整个 $\operatorname{soc}X'$。

$\Omega$ 是稳定自等价，故 $X'$ 也属于一个有限 weak SMS。对 $X'$ 及 $y$ 再用 (2)，只能有 $t(X')<s(X')$。这证明了 (3)。

## 4. 双向的正整数列

若某个成员 $U$ 的所有整数次合痕都非单，记 $X_q=\Omega^q U$，$t_q=t(X_q)$。由上面的投射盖计算
\[
                           s(X_q)=t_{q-1} .
\]
若有 $t_q\le t_{q-1}$，(3) 迫使从此向前严格下降，违反所有 $t_q$ 为正整数。因此每个 $q\in\mathbb Z$ 都有 $t_q>t_{q-1}$，再向负方向看仍与正整数性矛盾。于是某个 $X_q$ 是 $S$。

将系统一起移到此次。它含 $S$，而每个非零无投射项模都有到 $S$ 的非零稳定顶商，故正交性排除其余成员。反向，$\{S\}$ 由普通组成列生成，任意共同移位仍是 SMS。

最后，一个普通稳定等价把源端的非投射单模组送到有限 weak SMS。事实上无投射项的非零模有到某个非投射单模的非零顶商，若该单模投射或该满射经投射分解，就会有投射直和项。一个加性等价保留正交性、除环条件及检测性，目标端的有限维除环为 $k$。因此得普通稳定等价的计数。证毕。

## 5. 适用范围与核查点

- 同一证明还说明，若一个不可分解非投射模及其所有整数次合痕的普通换基轨道在各自的模簇中都开，它就是单模的某次合痕。此时直接使用开轨道性质，不需要已给出 weak SMS。
- 例如 $D$ 为任意基本非半单局部 Frobenius 代数，底生成元 $\sigma$，添 $w$，令 $wJ(D)=J(D)w=0$，$w^2=\sigma$。所得代数仍为局部 Frobenius，取泛函在 $w$ 上为零即可。$w$ 满足 (1)，故不要求 $D$ 有齐次迹、有限阶 Nakayama 自同构或已知单模计数。取多个额外生成元、根基乘积由任意非退化双线性型乘 $\sigma$ 给出时也成立。
- 条件 (1) 不含一般局部代数。例如 $k[t]/(t^4)$ 中 $\operatorname{ann}J^2=J^2$。上述证明不能从添加一个 $w$ 后的代数自动回推到添加之前。
- 本文使用了局部性。对多点代数，所选特征值虽不出现在下一层顶上，单支箭往往只看顶的一个点，不能把 (3) 原样换成顶总维数的严格下降。本文不作首创性判断。

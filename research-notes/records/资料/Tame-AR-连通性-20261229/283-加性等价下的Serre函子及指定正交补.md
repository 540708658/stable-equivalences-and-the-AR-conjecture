# 加性等价下的 Serre 函子及指定正交补

设 \(\mathcal T,\mathcal T'\) 为代数闭域 \(k\) 上有限维自入射代数的有限维模稳定范畴。用 \(\mathbb S,\mathbb S'\) 表示 Serre 函子，固定两边的迹。这里允许稳定孤立块。给定加性等价 \(H:\mathcal T\to\mathcal T'\)，不要求 \(k\) 线性。
在 \(W\in\mathcal T\) 上给定含幺 \(k\) 子代数 \(B\subseteq\mathcal T(W,W)\)，设 \(H(B)=B'\) 也是含幺 \(k\) 子代数。记
\[
 B^\perp=\{u:W\to\mathbb S W:
                   \operatorname{tr}_W(ub)=0\ \text{对所有 }b\in B\}.
\]

**引理。** 有自然同构 \(\eta:H\mathbb S\longrightarrow\mathbb S'H\)，而且可取成使
\[
                 \eta_W H(B^\perp)=(B')^\perp.                 \tag{1}
\]
不指定 \(W,B\) 时只取自然同构。若 \(H\) 为 \(k\) 线性，可直接用 Serre 对偶的唯一性。一般情形中不把运过去的迹当作 \(k\) 线性泛函。

## 1. 标量及长度

Serre 函子固定中心的作用。事实上对恒等函子的自然变换 \(z\) 和 \(u:X\to\mathbb S X\) 有
\[
 \operatorname{tr}_X((\mathbb S z_X)u)
      =\operatorname{tr}_X(u z_X)
      =\operatorname{tr}_X(z_{\mathbb S X}u).
\]
由完美性及 \(\mathbb S\) 全忠实，\(\mathbb S z_X=z_{\mathbb S X}\)。
取小骨架，等价视为同构，记 \(S=H\mathbb S H^{-1}\)。将靶范畴的标量搬回源范畴，它们都是中心作用，故 \(S\) 保持靶的标量，即 \(S\) 为 \(k\) 线性。

加性等价保持 Hom 的 \(k\) 维数。对不可分解源，用其局部端环上右模的长度来算，因剩余除环为 \(k\)。一般情形用直和。两个有限维 \(k\) 子代数间的环同构也保持维数，可用正则模的组成列，并由半单商的矩阵块大小读出每个单模的维数。

## 2. 选择迹

对任一不可分解 \(X\) 有一条一维子空间
\[
 \ell_X=\{a:X\to S X:a\,\operatorname{rad}\operatorname{End}(X)=0\}.
\]
由源范畴的 Serre 对偶，此处从源范畴搬来的群同态 \(\widetilde t_X\) 在这条线的每个非零元上都不为零。维数为一也可由该子模在局部端环上的长度为一看出。

在靶范畴取向量空间
\[
 \bigoplus_X\mathcal T'(X,SX)
 \ \Big/\ \big\langle\, [gf]_X-[(Sf)g]_Y,\ [u]_{HW}\,\big\rangle ,
 \tag{2}
\]
其中 \(f:X\to Y,\ g:Y\to SX,\ u\in H(B^\perp)\)，方括号只标明直和中的位置。若未指定子代数就略去第二组。第一组关系的加法张成已是 \(k\) 子空间，可把标量乘到 \(g\) 上。第二组也是 \(k\) 子空间，因为 \(H(B^\perp)\) 对右合成 \(B'\) 封闭，且 \(B'\) 包含标量。因此所有 \(\widetilde t_X\) 之和作为群同态在 (2) 上有定义。特别地，每条 \(\ell_X\) 在商中仍为一维。

这些线在商中只有有限多条。先取源范畴内有非零 Hom 的不可分解对象 \(X,Y\)。在 \(\mathcal T(X,Y)\) 中取 \(f\) 在模去
\[
  \operatorname{rad}\operatorname{End}(Y)\,\mathcal T(X,Y)
       +\mathcal T(X,Y)\,\operatorname{rad}\operatorname{End}(X)
\]
后非零。这一商非零由两端根基幂零得到。取一个杀掉上式而在 \(f\) 上取值 \(1\) 的泛函，令 \(g:Y\to\mathbb S X\) 为对应的箭。则 \(gf\) 和 \((\mathbb S f)g\) 分别在两条线上非零，这是因为二者同各自端环的根基配对均为零。将等式搬到靶后，(2) 使相应两条线重合。又每个不可分解非投射模都有一个非零的稳定满射到某个单模。若满射经投射分解，则能提升到该单模的投射盖，提升为满射而分裂。因此只需考虑有限多条来自单模的线。

在 (2) 上取 \(k\) 线性泛函，在这有限多条线上都非零。可先在它们的和上选取，因为 \(k\) 无限。所得迹记为 \(t_X\)。它给出完美配对。事实上，对任意非零 \(f:X\to Y\)，\(X,Y\) 不可分解，存在 \(g:Y\to SX\) 使 \(gf\) 在 \(\ell_X\) 上非零。可在源范畴中证明后搬来。在 \(f\operatorname{End}(X)\) 上令泛函杀掉 \(f\operatorname{rad}\operatorname{End}(X)\)，在 \(f\) 上取值 \(1\)，再延拓，用 Serre 对偶即可。于是配对一侧非退化，由第 1 节两侧维数相等。直和情形由 (2) 中的包含及投影关系归结到各分量。

## 3. 相容性

由 (2) 的第一组关系及上述完美性，\(S\) 配上 \(t\) 是靶范畴的 Serre 函子。对每个 \(X\)，两组配对给出
\[
 \mathcal T'(-,SX)\cong\mathcal T'(X,-)^*
                    \cong\mathcal T'(-,\mathbb S'X).
\]
这给出 \(S\to\mathbb S'\) 的自然同构，再复合 \(H\) 即得 \(\eta\)。由第二组关系和 \(H(B^\perp) B'\subseteq H(B^\perp)\)，有 (1) 的包含。源中 \(B^\perp\) 的余维为 \(\dim B\)。要比较其像的余维，可将
\(\mathcal T(W,\mathbb S W)/B^\perp\) 视为右 \(B\) 模，等价将它搬为相应的右 \(B'\) 模。沿环同构传递组成列如第 1 节，维数相等，正好是 \(\dim B'\)。故包含为等号。

本引理不要求 \(H\) 保三角。它也没有把 \(H\Omega\) 和 \(\Omega'H\) 在任意自入射代数上作自然同构。若两端均对称，则可取 \(\mathbb S=\Omega,\mathbb S'=\Omega'\)，此时确有这一自然同构。

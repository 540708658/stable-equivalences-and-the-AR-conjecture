# 一般 tame 自入射代数中角外投射的限制是周期模

2026 年 12 月 28 日。这里把[第 83 稿](83-growth-dynkin.md)中的 Grassmann 簇论证改到角代数上。不要求有任何已知的正增长、分次或全局周期。下面给出独立证明，不作首创性断言。

## 1. 结论

设 $A$ 为代数闭域上有限维基本 tame 自入射代数，右模。取由 Nakayama 置换保持的顶点集，其幂等元和为 $e$。记
\[
 D=eAe,\quad H=A/AeA,\quad
      l=\min\{a\ge0:(\operatorname{rad}H)^a=0\}.
\]
$H=0$ 时约定 $l=0$。记 $W_j=e_j A e$，$j$ 为角外顶点。以下 $h_D,e_D$ 为 $D$ 上稳定 Hom 及自箭维数。

**定理。** 每个 $W_j$ 都没有投射直和项，且存在同一个正整数 $d$ 使
\[
                         \Omega_D^d W_j\simeq W_j.                   \tag{1}
\]
更精确地，对于任意 $D$ 模 $Y$ 有
\[
            \boxed{\quad
           \sum_{j\notin e} h_D(Y,W_j)^2\le4l^2 e_D(Y).\quad}        \tag{2}
\]
对 $h_D(W_j,Y)$ 同样成立。这些结论不要求 $A$ 自身的简单模周期。$e$ 在下标集合中兼指其顶点集。空角时均为零。

$D$ 自入射及 $\operatorname{soc}D=e(\operatorname{soc}A)e$ 见[第 37 稿 §1](37-corner-shift.md)。直接看，$e_iAe$ 的每个非零向量都可沿 $A$ 乘到 $P_i$ 的单底，而该底点仍在角内，故沿 $D$ 就能乘到。其单底两两不同，得自入射。$W_j$ 被 $\operatorname{soc}D$ 消掉，因 $e_jAe\subseteq\operatorname{rad}A$，故没有投射项。$D$ tame 或表示有限也可直接验证。将 $Y$ 诱导成 $Y\otimes_D eA$，限制回去恰为 $Y$，且诱导模由角内位置生成，所以保持不可分解性。维数有固定倍数上界。把这些有限维数的 tame 族限制回角，按幂等元作用的秩分层，局部消元取基，仍是有限个一参数族及有限个点。相应地也可只传递逐维非齐次有限性所需的表示型。

## 2. 诱导到余诱导的核

对 $Y\in\operatorname{mod}D$，写
\[
   F(Y)=Y\otimes_D eA,\quad
   I(Y)=\operatorname{Hom}_D(Ae,Y),\qquad
   \eta_Y:F(Y)\longrightarrow I(Y),\quad
   y\otimes b\longmapsto (w\mapsto ybw).
\]
记 $L(Y)=\ker\eta_Y$。这是 $F(Y)$ 中被 $e$ 消掉的最大子模。事实上 $\eta$ 在角上为恒等，任一角为零的子模与 $Ae$ 相乘为零。因此 $L(Y)$ 是 $H$ 模。函子 $L$ 直和可加并消去投射。对角内投射 $Y=e_iD$，$F(Y)=e_iA$，单底在角内，故 $L(Y)=0$。特别 $L$ 在箭上的作用通过稳定范畴。

记 $\pi$ 为 $\nu$ 在普通标号上的置换，$\nu P_j$ 为 $S_j$ 的内射包。对角外顶点有自然的向量空间同构
\[
           \boxed{\quad (L(Y)e_j)^\vee
                   \simeq\underline{\operatorname{Hom}}_D
                                 (Y,W_{\pi j}).\quad}               \tag{3}
\]
这里 $^\vee$ 表示 $k$ 对偶。令 $Q=eAe_j$，则 $Q^\vee=(\nu P_j)e=W_{\pi j}$。把
\[
              (Y\otimes_D Q)^\vee
                    =\operatorname{Hom}_D(Y,Q^\vee)
\]
作为对偶的源空间。$\eta_Y e_j$ 的对偶像由下列泛函张成，$w\in W_j,\ \mu\in Y^\vee$，
\[
                      y\otimes b\longmapsto\mu(ybw).
\]
每个泛函的对应箭分解为
\[
       Y\longrightarrow D^\vee\longrightarrow Q^\vee,\quad
       y\mapsto (d\mapsto\mu(yd)),\qquad
       \varphi\mapsto (b\mapsto\varphi(bw)).
\]
反之，$Y\to D^\vee$ 的所有箭都这样得到，而 $D^\vee\to Q^\vee$ 对偶于左 $D$ 模箭 $Q\to D$。后者确实全部由右乘 $w\in W_j$ 给出。为见之，$e_i A e$ 对 $i\in e$ 为右 $D$ 投射，$eA e_i$ 为左 $D$ 投射。在左 $A$ 模中，规定一个 $Q\to D$ 的左 $D$ 箭，等价于 $Ae\otimes_D Q\to Ae$ 的左 $A$ 箭。乘法 $Ae\otimes_D Q\to Ae_j$ 的核被左乘 $e$ 消掉，任何到 $Ae$ 的箭都杀此核，因为 $Ae$ 的左单底位于角内。故箭可沿乘法像分解，再由 $Ae$ 内射延拓到 $Ae_j$。延拓就是右乘某个 $w\in e_jAe$。由于 $D^\vee$ 是 $D$ 的投射生成元，对偶像恰为全部经投射分解的箭。得 (3)。

## 3. 任意半单子商的范数

若 $N\subseteq L(Y)$，记 $M_N=F(Y)/N$。它由角内生成，$M_N e=Y$。对 $M_N\to M_{N'}$ 的任何模箭，其限制 $\gamma:Y\to Y$ 完全决定原箭。更确切地，该箭存在当且仅当
\[
                            L(\gamma)N\subseteq N' .                \tag{4}
\]
因为在生成部分比较，必为 $F(\gamma)$ 诱导的箭。同构时取等号且 $\gamma$ 可逆。把 $Y$ 换成另一模也有相同结论。

给定任意半单子商 $L_2/L_1$，$L_1\subseteq L_2\subseteq L(Y)$，其组成列为 $w$。将 $Y,L_i$ 同时取 $r$ 份。在每个坐标取 $rw_j$ 维空间中的 $\lfloor rw_j/2\rfloor$ 维子空间，令 $N$ 为这些子空间直和在 $L_2^r$ 中的逆像。此选择空间维数为 $\sum_j\lfloor r^2 w_j^2/4\rfloor$。

固定 $M_N$ 的同构类，所有选择落在 $\operatorname{Aut}(Y^r)$ 对 $L(Y^r)$ 的同一个轨道中，由 (4) 得出。不要求轨道保持这对指定子模。因 $L$ 消去投射，作用只依赖稳定自箭，故轨道维数至多 $r^2 e_D(Y)$。另一方面 $M_N$ 的维数至多 $r\dim F(Y)$，tame 同构类所需参数数目至多线性。这里是线性代数族的商模，Grassmann 簇局部坐标中可直接选取商基，加入可逆换基矩阵后按可构造集纤维维数计数，见[第 34 稿 §1](34-tame-rank-growth.md)。除以 $r^2$ 取极限，得
\[
                          \|w\|_2^2\le4e_D(Y).                      \tag{5}
\]
对 $H$ 模 $L(Y)$ 的各根基层用 (5)，层数至多 $l$，由三角不等式及 (3) 得 (2)。反向可用稳定 Serre 对偶把第一变量移到第二变量，$\mathbb S_D^{-1}Y$ 的自箭维数不变。

**多列加强。** 若 $Y_a$ 是任意有限稳定正交砖族，在每个 $L(Y_a)$ 中各自选一件半单子商，以其重数列作行得矩阵 $W$。将 (5) 应用于这些 $Y_a$ 的任意直和重数，得 $\|W\|_2\le2$。因此交叉矩阵 $(h_D(Y_a,W_j))_{aj}$ 的算子范数至多 $2l$。这里每层可对所有测试对象同时使用。

## 4. 从数值界得到实际周期

在 (2) 对 $Y=\Omega_D^r S_i$ 使用所有角内非投射单模。等价地，它界住每个 $\Sigma_D^r W_j$ 的单底重数之平方和，$r$ 可为任意整数。投射单模不会出现在这些约化模的单底上。因此这些模的内射包维数有统一上界，所有合痕维数有界。

对 $W_j$ 的不可分解项 $T$，若 $\tau_D T\ne T$，所有 $\Omega_D^rT$ 均非齐次，有限维区间内只有有限个同构类，故 $T$ 为 $\Omega_D$ 周期。这里用 [Crawley–Boevey 的逐维齐次性，见 Chen 等 §1](https://arxiv.org/pdf/2611.41684#page=2)。表示有限时直接得到周期。若 $\tau_D T=T$，还要检验 $\nu_D$，不能把平移周期直接等同于合痕周期。自入射基本代数可取 Frobenius 泛函，使相应自同构按置换保持给定整套原始幂等元。具体可取仅在投射顶到底的角上非零且在每个单底上非零的泛函。其自同构保持 $e$，泛函限制到 $D$ 仍非退化，因此
\[
                        \nu_D(P_j e)\simeq(\nu_A P_j)e .
\]
所以 $\nu_D$ 置换有限族 $W_j$，并置换这些模的全部不可分解项。齐次的 $T$ 有限 $\nu_D$ 轨道，由 $\Omega_D^2 T=\nu_D^{-1}T$ 得到合痕周期。对有限个直和项取共同周期便是 (1)。

## 5. 与增长及切分的关系

对第 83 稿的正零分拆，令 $e$ 正好选出正值单模。$W_j$ 给角外顶点在 $D$ 中的限制，故本稿证明它们对 $D$ 上的任何第 81 稿型增长全部为零。不要求角外点在原来 $A$ 上本身已被证明周期。对于任意选的 $e$，本稿同样适用。

(2) 只对指定 $W_j$ 作断言，不能任意改成对 $A$ 上每个周期模限制后都成立。$(-)e$ 通常不把投射送到投射，不能直接当作两个稳定范畴之间的函子。若要在稳定层使用，须至少消去这些 $W_j$ 的贡献。本稿未据此断言角内外的单模数已能分别恢复。

# 删去正交单轨，把相应的完备点精确换成角内管口

接[第 287 稿](287-maximal-orthogonal-components.md)。在任一实际端 $\Lambda$ 作，$\mathcal U$ 极大，$\mathcal W\ne0$。取正交单模轨 $\mathcal O$，长度 $q$，所在分量 $\mathcal H=\operatorname{thick}(\mathcal O)$。记角为 $D=e\Lambda e$，$R,F,I,K,\mathcal U_0,\mathcal E,\mathcal U_D,\mathcal W_D$ 沿用该稿，其中
\[
              \mathcal U_D=\mathcal U_0\sqcup\mathcal E,\qquad
              \mathcal W=\mathcal H\oplus F\mathcal W_D .             \tag{1}
\]
以下分别用 $D_\Lambda,D_D$ 表示两端各自选管的稳定一般箭像。$\mathcal W_D$ 可以为零。用 $\mathcal A^+,\Phi,B$ 表原端的限制范畴、经有限可表理想及其商。只支撑在 $\mathcal H$ 的限制部分用下标 $\mathcal H$。以 $P$ 遍历该部分的不可分解非可表项。记
\[
  \mathcal L_{\mathcal O}=\{P:\Phi(P,M_{\mathcal O})=
                                  \Phi(M_{\mathcal O},P)=0\}.
\]

**定理。** $\mathcal L_{\mathcal O}$ 是有限张两两 $\Phi$ 正交的清单，逐件为秩一且没有互为搭档的两件。它与角内 $\mathcal E$ 的口一一对应。支撑在 $\mathcal H$ 的正规化点也恰与 $\mathcal E$ 的管一一对应。对任一角内可见 $V$，在此分量有
\[
             M_{KV}\big|_{\mathcal H}
                   \simeq\bigoplus_{C\in\mathcal E}
                    \bigoplus_{U\text{ 为 } C\text{ 口}}
                                 P_U^{\,h_D(U,V)}.                  \tag{2}
\]
实际系统的可见单模在本分量上出现的不同限制项正好是**整张** $\mathcal L_{\mathcal O}$，没有遗漏。特别地，
\[
                 |\mathcal L_{\mathcal O}|=\sum_{C\in\mathcal E} r_C
              =\begin{cases}
                  2q & W_j\text{ 为准长二},\\
                  q & W_j\text{ 为准长一}.
                \end{cases}                                        \tag{3}
\]
后一等式用第 228 稿的两行。前一结论在第 287 稿的输入下直接证明。

## 1　同一逐次评价代数

两边的方向有自然双射。对 $\mathcal U_0$ 的管，整层 $N$ 有 $FN=KN=IN$，与 $W_j$ 双向正交。普通伴随在任意普通 $\Lambda$ 箭 $f$ 上给
\[
                     \operatorname{rk} H_\Lambda(FN,f)
                                 =\operatorname{rk} H_D(N,Rf).       \tag{4}
\]
额外的经外点投射分解部分在右边经过 $W_j$，故为零。反向对 $f=K g$ 取 $RKg=g$。所有 $\mathcal E$ 的方向均在 $\mathcal U_0$ 出现，因为同方向有无穷多齐次管，只有有限条管在 $\mathcal E$。因此 (4) 可以逐箭取整层斜率给双射，包含悬移对应，且两边的 $b$ 在 $K$ 下相同。

取角内任意有限批可见对象的和 $G$。它的像 $K G$ 仍可见，因为按各不可分解项 $b$ 非零，且 $K$ 全忠实。各方向在 $\mathcal U_0$ 内选基准齐次管，以同一批口在两端作逐次评价。可以选到两端均适用第 234 稿的横截位置。具体地，角内第 267 稿的横截一参数开集避去 $\mathcal E$。经 $F$ 后稳定 Hom 在两独立一般口间消失且交叉一次扩张消失，普通 Hom 的对角跳跃仍为一，因普通 $F$ 全忠实。维数及顶根基状态在开集上固定，作用矩阵可由张量表示在秩分层上作出。按第 267 稿第 4 节，换基饱和占优于原端所给状态。因此可同时满足原端及角内开条件。

每步评价从角内经 $K$ 传到原端。核查第 184 稿 (6) 的理由，设
\[
                        0\to L\to Y\oplus Q\to Y'\to0
\]
代表评价，$L$ 为基准口之和，$Q$ 为投射。$F$ 右正合且 $FL$ 无非零外点子模，所以首箭仍单。$F(Y\oplus Q)$ 到 $FY'$ 在两者的最大外点子模上单且满，满性因外点子模拉回的扩张被 $\operatorname{Ext}^1_\Lambda(-,FL)$ 消去。于是模去这两个子模仍短正合，得到 $K$ 的评价三角。中间的 $KQ$ 是内点投射。由稳定全忠实、(4) 和评价箭的识别，有过滤代数同构
\[
                   A_*^D(G,G)\ \simeq\ A_*^\Lambda(KG,KG) .         \tag{5}
\]
乘法只需同时满足评价方块，模一般核的解唯一。故未把 $K$ 当作任意三角函子。

## 2　相同的完备化，删除共同因子

在 (5) 上取同一中心元，各分量多项式同次正极阶，次数与正特征互素。无穷远极阶由过滤读出。各中心值作完备化，按第 236 稿 (4) 分解。两边非基准 $\mathcal U_0$ 管的因子逐一匹配，因为其评价矩阵由稳定全忠实识别。另一批共同因子为 $B_D(M_G,M_G)$ 的相应完备分量，由 (1) 的 $F\mathcal W_D$ 限制识别。确实 $F$ 在 $\mathcal W_D$ 上等于 $K$，故 $M_{KG}|_{F\mathcal W_D}$ 就是 $M_G^D$，且逐次评价箭亦如此。此处若 $\mathcal W_D=0$，角内只用第 236 稿的无正交因子版本，证明是在该稿第 3、4 节直接去掉正交纤维，维数相等及核比较仍成立。

在同一完备代数中对共同限制映射取公共核，即将这些完整直积因子删去。对所有相关中心值合起来得到
\[
     B_{\mathcal H}(M_{KG},M_{KG})
          \simeq\prod_{C\in\mathcal E}
                      \operatorname{End}(H_D(-,G)|_C).               \tag{6}
\]
右端无口值的因子略去。这是同时尊重直和投影的同构，且对扩大有限批取角相容。每个右侧因子恰占正规化的一个点。取 $G$ 含角内所有可见单模则命中全部方向。于是 (6) 也给出被 $\mathcal H$ 占用的全部完备点。这里用到 $\mathcal W$ 的正交直积分解使其限制环为直积，每个分式点的全矩阵因子只能在一侧。没有从两个总维数相等推出两个完备环同构。

## 3　在此处商前已无有限可表误差

设 $V,Z$ 为角内可见对象。稳定 Hom 和 $D$ 在 $K$ 下相同。并且
\[
        d_\Lambda(KZ,\mathbb S_\Lambda KV)
                           =d_D(Z,\mathbb S_D V).                  \tag{7}
\]
因 $\Omega_\Lambda K V=I\Omega_D V$ 且 $\nu$ 与 $K,I$ 交换，左边的靶为 $I\mathbb S_D V$。普通右伴随把两边的箭对应，(4) 保持一般像的共同核。只需计算秩，毋需声称余诱导保持全部稳定 Hom。由第 276 稿，
\[
 \phi_\Lambda(M_{KV},M_{KZ})
    =h_\Lambda(KV,KZ)-d_\Lambda(KV,KZ)-d_\Lambda(KZ,\mathbb S_\Lambda KV)
    =\phi_D(M_V,M_Z).
\]
角内正交部分为零时右边取零，用第 271 稿的完全检出。原端 $F\mathcal W_D$ 一项已经恰贡献右边全数，所以 $\mathcal H$ 一项上的 $\Phi$ 全零。

现在用第 236 稿第 2 节，(6) 中每个因子是按管口重数作块上三角常数项的整格序。按原始幂等元分解，给每口一件秩一项，每个 $M_{KV}$ 的重数为 $h_D(U,V)$。同管不同口双向余维和一，非搭档。不同管占不同点。由第 287 稿 (2)，$\mathcal E$ 内无角内单模，因此每个口到角内某个单模的 Hom 非零且该单模必可见。亦可直接用第 170 稿 (4)，不含选管标号的该批管每口都未占用。故没有空缺。这证明 (2) 及实际标号的覆盖性。$K$ 把角内普通单模正好送到全部未删普通单模，两边可见性由 $b$ 识别。

## 4　没有未出现的双向正交项

各 $P_U$ 与 $\mathcal O$ 双向正交，因为 $KV$ 的普通顶底都在角内。反向给 $P\mid M_X$ 支撑在 $\mathcal H$ 且和 $\mathcal O$ 双向 $\Phi$ 正交，取可见 $X$。依次去掉 $X$ 的所有外点单顶，再去掉剩余模所有外点单底，即得 $K R X$。更明确地，先取 $Xe\Lambda$，再模去它的最大外点子模。中间商、核均由 $\mathcal O$ 组成，且 $K R X$ 正是自然箭 $F R X\to I R X$ 的像。

若 $Y\hookrightarrow Z$ 商为一外点单模，$P\to M_Z$ 的裂单经 $M_Y$ 提升，因为 $A^+(P,M_{\mathcal O})=0$。此处使用限制长正合列及逐点对偶内射性，具体为对偶后把到 $P^*$ 的箭沿像延拓。故 $P$ 仍裂入 $M_Y$。若 $Z\twoheadrightarrow Y$ 核为一外点单模，裂满 $M_Z\to P$ 沿 $M_Y$ 延拓，由 $P$ 内射及 $A^+(M_{\mathcal O},P)=0$ 得到。限制上的中间项允许有选管或正交项。如此 $P$ 是 $M_{KRX}$ 的项。将 $RX$ 分解，$\mathcal U_0$ 的项给零，$\mathcal E$ 的项经 $K$ 后在 $\mathcal H$ 内，给可表，$\mathcal W_D$ 的项在本分量给零，投射项也给零。因而只能来自角内可见部分。由 (2) 即为已列的 $P_U$。

至此 $\mathcal L_{\mathcal O}$ 的全称判据成立，没有使用某个抽象限制项可以单独由实际模实现的假设。第 228 稿两种情形的管口总数分别为 $2q$（准长二，原管及其不同的 Serre 邻管）与 $q$（准长一，管集已对 Serre 封闭）。得 (3)。

**边界。** 已经给出单轨标号与一个可从正交限制内读出的整批秩一位置之间的比例，但所选的 $\mathcal O$ 仍在正交条件中。另一套实际系统可能在这个分量不放标号。不能将 (3) 单独当作单模数不变。


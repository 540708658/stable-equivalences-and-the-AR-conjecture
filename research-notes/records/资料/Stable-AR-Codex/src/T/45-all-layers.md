# 任意稳定正交族的各层重数与相邻两层的约束

2026 年 12 月 28 日。沿用[第 41 稿](41-relative-three-layers.md)的 $A,\mathcal T,X,\mathcal S=\operatorname{add}X,E,Q,D^{(2)}$。仍只要求 $A$ tame 自入射和 $h(X_i,X_j)=\delta_{ij}$。不要求周期、等轨长、分次或另一个代数的实现。这里用相继的极小左逼近替代普通根基，任意深度可用。没有假设一般的分次模都能提升到非齐次代数。

## 1. 矩阵及定理

对任意 $Z$，取
\[
 \Omega U(Z)\xrightarrow{\lambda_Z} Z'\longrightarrow Z
                \xrightarrow{u_Z} U(Z),\qquad
 U(Z)=\bigoplus_j X_j^{h(Z,X_j)},
\]
使 $u_Z$ 由各组稳定 Hom 基给出。它是到 $\mathcal S$ 的极小左逼近，预合成给 $\mathcal T(U(Z),X_j)\simeq\mathcal T(Z,X_j)$。记 $Z'=\operatorname{rad}_X Z$，只先把它当作对象类。由长正合列有自然的单射
\[
 \mathcal T(Z',X_j)\lhook\joinrel\longrightarrow
          E(U(Z),X_j),\qquad v\mapsto v\lambda_Z .                   \tag{1}
\]
对每个 $i$ 从 $Z_1(i)=\Omega X_i$ 开始递推 $Z_{l+1}(i)=\operatorname{rad}_X Z_l(i)$。定义
\[
       (R_l)_{ij}=h(Z_l(i),X_j),\qquad
        R_0=I,\quad R_1=Q,\quad R_2=Q^2-D^{(2)} .                   \tag{2}
\]
最后一步因为 (1) 的像是再向 $\mathcal T(\Omega^2 X_i,X_j)$ 作乘积的核。若 $X$ 是普通单模族，$R_l$ 就数 $e_i J^l/e_i J^{l+1}$ 的各重数。若 $X$ 是另一端的单模原像，极小左逼近及锥的恢复给出对应的普通各层，仍先去掉稳定孤立部分。

对非负实列 $x$ 置 $v=R_l^t x,\ v'=R_{l+1}^t x$。正部逐项取。对每个 $l\ge1$，有
\[
 \boxed{\ 
  \|v\|^2+\big\|[\,v'-Q^t v/2\,]_+\big\|^2\le4\|x\|^2 .\ }           \tag{3}
\]
更一般地对每个 $0\le z\le v$，
\[
     4\sum_j z_j(v_j-z_j)
             +\big\|[\,v'-Q^t(v-z)\,]_+\big\|^2\le4\|x\|^2.          \tag{4}
\]
因此 $\|R_l\|_2\le2$ 对每个 $l$ 成立。特别
\[
  \|R_l^tx\|=2\|x\|\quad\Longrightarrow\quad
        2R_{l+1}^tx\le Q^t R_l^tx.                                  \tag{5}
\]
由于 $R_l$ 非负，对非负列的范数界已控制全部实列。若标号受正合自等价置换，可先在未折叠矩阵上使用这些结论。等轨长时逐轨取常值再除去轨长。混合轨长时保留各重数平方的轨长权，或在归一化轨道和基上使用算子范数。

## 2. 逐层可恢复的部分

固定整数列 $x$，取 $U_0=X^x$，$Z_1=\Omega U_0$，对以上选择逐项取直和。写 $Z_s,U_s=U(Z_s)$ 及 $\lambda_s=\lambda_{Z_s}$。令
\[
           V_s(j)=\mathcal T(Z_s,X_j),\qquad
 V_{s+1}(j)\subseteq\bigoplus_i V_s(i)\otimes E(X_i,X_j)               \tag{6}
\]
使用 (1) 和 $u_{Z_s}$ 给出的识别。$V_1(j)=\bigoplus_i (k^{x_i})^\vee\otimes E(X_i,X_j)$。故每一层都嵌在从第零层重数空间对偶出发的张量路径空间中。只对同一个 $i$ 的若干副本取相同选择即可，(6) 对 $U_0$ 的换基等变。

给定子空间
\[
    L_i\subseteq V_l(i),\qquad
    N_j\subseteq V_{l+1}(j)\cap\bigoplus_i L_i\otimes E(X_i,X_j).      \tag{7}
\]
**断言。** 可构造一个稳定对象 $M$，维数有关于 $|x|_1$ 的线性上界，常数可依赖 $A,X,l$。固定 $x,l$ 和 $M$ 的同构类后，可从中恢复所有 (7) 到 $\operatorname{Aut}U_0$ 的同时作用。允许 $M$ 在构造中有不同选择。

先解释恢复。若 $f:\Omega U_0\to Y_1$ 满足预合成在所有 $\mathcal T(-,X_j)$ 上单，补成三角
\[
          \Omega U_0\xrightarrow f Y_1\longrightarrow M\longrightarrow U_0.
\]
则末箭在 $\mathcal T(-,X_j)$ 上给出满射，所有这样的末箭因坐标是同样多个生成元而在 $\operatorname{Aut}U_0$ 下等价。固定 $M$ 可恢复 $Y_1,f$ 到相应同构。将 $Y_1$ 逐次取极小左逼近及相对根基。最初从 $f$ 得到 $\mathcal T(Y_1,X_i)$ 在 $V_1(i)$ 中的像。此后在每一步用 (1)，把新一层嵌入上层张量一次扩张的空间。这样得到的每一层子空间均由 $M$ 恢复到第零层换基。

为核查选择无关性，若两个三角的上一层由同构对应，因两组逼近均为基，靶上有唯一相容的换基。补三角得到根基的同构。其在下一层的 Hom 上的作用经 (1) 已由上一层换基决定，故补三角的同构不唯一也不改变所得子空间。归纳即可。这里不需把相对根基预设为函子。

## 3. 相邻两层可以同时任取

从最深层向上构造。令 $U_l'$ 是由 $L_i$ 指定的 $\mathcal S$ 直和项，即选取分裂满射 $p:U_l\to U_l'$，预合成的像为 $L_i$。再用 $N_j$ 的基组成 $b:Z_{l+1}\to V$，其中 $V=X^{(\dim N_j)_j}$。由 (7)，$b\lambda_l:\Omega U_l\to V$ 经 $\Omega p$ 分解为 $h\,\Omega p$。补三角并与原三角比较，
\[
 \begin{array}{ccccc}
 \Omega U_l&\xrightarrow{\lambda_l}& Z_{l+1}&\longrightarrow Z_l
      &\longrightarrow U_l\\
 \downarrow 1&&\downarrow b&\downarrow&\downarrow 1\\
 \Omega U_l&\xrightarrow{h\,\Omega p}&V&\longrightarrow W
      &\longrightarrow U_l .
 \end{array}
\]
$W$ 分解为 $\ker p$ 和 $h:\Omega U_l'\to V$ 的锥 $Y_l$，其中 $\ker p$ 是 $\mathcal S$ 中的分裂核。$W\to U_l$ 在 $\mathcal T(-,X_j)$ 上满，是因为预合成 $b\lambda_l$ 单，见 (1) 及 $b$ 的构造。它也在这些空间上单，因为上方的 $Z_l\to U_l$ 已给同构。所以 $Y_l\to U_l'$ 是极小左逼近，根基为 $V$。复合 $Z_l\to W\to Y_l$ 在顶的对偶上恰给 $L_i$ 的包含，在下一层恰给 $N_j$ 的包含。

若 $l>1$，取已构造的 $Z_s\to Y_s$，与 $\lambda_{s-1}:\Omega U_{s-1}\to Z_s$ 复合后补三角得 $Y_{s-1}$。同上，在 $\mathcal T(-,X_j)$ 上复合仍单，故 $Y_{s-1}\to U_{s-1}$ 给满射。与原三角比较，得到 $Z_{s-1}\to Y_{s-1}$，故上述满射还是单射。这样所有较浅层的顶都保持不变。递推至 $s=1$ 得 $f:Z_1=\Omega U_0\to Y_1$，满足 §2 的条件。由 (6) 的相容性，从其锥反推时正好恢复 (7)。

每步固定次数，锥可用普通箭和一个源的内射包作推出，故普通维数线性有界。各步骤的存在条件可构造。如[第 41 稿 §5](41-relative-three-layers.md)，引入普通模、基、推出矩阵及稳定等式所需的投射分解为辅助变量后消去。若需要指定稳定三角，把第三项与通常推出取到稳定同构即可。直和维数及使用的投射补项都能先以线性上界限制。

## 4. 两次 Grassmann 簇计数

设 $\dim L_i=z_i$。先选 $L_i$，维数为 $\sum_i z_i(v_i-z_i)$。给定这些子空间后，(7) 中第 $j$ 个交空间的维数至少为
\[
                  c_j=[\,v'_j-(Q^t(v-z))_j\,]_+ .
\]
这是从 (6) 右边到相应商的最大秩。让 $N_j$ 的维数为 $\lfloor c_j/2\rfloor$，则选择空间维数至少为 $\sum_j\lfloor c_j^2/4\rfloor$。可取交空间秩恒定的稠密开集，或逐秩分层后使用纤维维数定理。

另一方面，§§2–3 的 $M$ 仅需 $O(|x|_1)$ 个 tame 参数，每个参数点上 (7) 都在一个第零层换基轨道中，故两次选择的总维数至多为 $\sum_i x_i^2+O(|x|_1)$。同时放大 $x,z$ 消掉取整和低次项，先得有理式再取连续延拓，得到 (4)。取 $z=v/2$ 即得 (3)。

**更细的形式。** 可把 $c_j$ 改为 $L_i$ 一般时交空间的实际维数，再对所需规模同比计算。不能把一组特殊 $L_i$ 上的跳跃维数当成一般维数。若在某一闭子簇上有更大的交空间，同时扣去这个子簇的余维即可。

## 5. 在四周期问题中的直接使用

当 $R_2$ 每点二入二出，取 $x=\mathbf1$，(5) 给
\[
                R_3^t\mathbf1\ \le\ Q^t\mathbf1 .                    \tag{8}
\]
因而到任一一入点的相对三次层总数至多一。如果 $R_l$ 的分离图某一分量有谱半径二，则对它的非负 Perron 左向量补零也可用 (5)，所以该分量所能到达的下一层支撑和重数都受单独限制。各分量同时取常值只给较弱的和式。

这组界是对任意阶和任意深度的必要条件。它适用于非周期的标号，尚未说明各层达到上限的频率，也没有单独推出标号总数。

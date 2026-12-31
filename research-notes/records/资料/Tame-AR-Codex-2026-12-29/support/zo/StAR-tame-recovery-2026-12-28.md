# 一步逼近清单上的投射因子化矩阵、整投影和共用算子

项目 2，2026 年 12 月 28 日。有限生成右模。以下不假定周期、轨长相同、曲面或任何分次。计数的要点是选用两份清单 $\mathcal C,\Sigma\mathcal C$，不是在同一处两次检验。

## 1　假设与主公式

$B$ 基本有限维自入射，底域代数闭，无半单块，$n=s(B)$。记 $\mathcal T=\underline{\rm mod}\,B$，$h$ 为稳定 Hom 维数，$\Sigma=\Omega^{-1}$，$p$ 为经投射分解的普通箭的维数。$\mathcal C=(C_1,\ldots,C_r)$ 是有限、无重复的非投射不可分解模清单，满足

* 每个非零稳定对象都收到从清单来的非零箭。
* 任意 $Z$ 有三角 $A_1\to A_0\to Z\to\Sigma A_1$，两项在 $\operatorname{add}\mathcal C$，且 $A_0\to Z$ 是右 $\mathcal C$ 逼近。

这是 tame 第 30 稿的条件。实际加性稳定等价时可以在另一端取 $\operatorname{ind}\operatorname{Fac}J$，以等价送回，见 §6。只要存在上述清单，本稿的整算子结论本身不要求 tame。以下 $g(Z)=\langle A_0\rangle-\langle A_1\rangle$ 为右极小逼近差列，在 $\mathbb Z^r$ 中计算。若 $Z$ 为直和，逐项相加。令
\[
 \begin{array}{ll}
       L_{uv}=\dim\operatorname{Hom}_B(C_u,C_v),&
       K_{uv}=p(C_u,\Sigma C_v),\\
       G=(g(\Omega S_i))_{i=1}^n,&
       R=(d_B(\Sigma C_v))_{v=1}^r .
 \end{array}
\]
$S_i$ 为普通单模，$d_B$ 是普通组成列，所有稳定对象均先取无投射项代表。

**定理。** $L$ 为整幺模阵。$K$ 的非零 Smith 因子均为一，有整分裂
\[
      \ker K=\operatorname{im}G,\qquad RG=I_n,\qquad
                 \operatorname{rk}K=r-n .                           \tag{1}
\]
存在只依赖加性稳定范畴及清单的整矩阵 $J_\mathcal C$，使
\[
 \boxed{\quad
 J_\mathcal C \big(p(C_u,Z)\big)_u=G d_B Z-g(\Omega Z),\qquad
 J_\mathcal C K=-I_r+GR .\quad}                                      \tag{2}
\]
特别，$-J_\mathcal C K$ 是沿 $\operatorname{im}G$ 到 $\ker R$ 的整投影，且 $K J_\mathcal C K=-K$。若清单受 Nakayama 函子置换，所有映射自然等变。等变识别只在非孤立部分作跨端比较。

这比仅有 $G$ 各列整分裂多给出一个**满核**和一个作用在所有测试模上的公式。$K$ 用到真实投射项，尚未证明它的秩由加性稳定范畴独立确定。

## 2　普通逼近和 Cartan 矩阵

令 $M=B\oplus\bigoplus C_u$，称一个普通满射相对满，若 $\operatorname{Hom}_B(M,-)$ 送到满射。每个模都有普通相对正合列
\[
                      0\to A_1\to A_0\oplus P(a)\to Z\to0          \tag{3}
\]
（这里 $Z$ 约化）且 $A_0\to Z$ 为极小稳定逼近，$P(a)=\bigoplus P_i^{a_i}$。取稳定逼近的一支普通代表，补恰好所缺的顶方向使满。核不含投射项，因为核中的投射必分裂于中项，删去相应投射项得到更小补项，而补项数由普通顶上余维决定，稳定箭改变代表不影响顶映射。故该核即由三角所给的 $A_1$。

$\operatorname{End}_B M$ 的整体维数至多三。直接证明是对任意模的两项投射表示，写成 $\operatorname{Hom}(M,M_1)\to\operatorname{Hom}(M,M_0)$，其核为 $\operatorname{Hom}(M,\ker(M_1\to M_0))$，对普通核应用 (3) 即可。故按 Hom 维数、行源列靶的矩阵
\[
                 \mathcal M=\begin{pmatrix}C&D\\E&L\end{pmatrix}
\]
整幺模。这里 $P_i$ 为 $S_i$ 的投射盖，$C$ 是投射组成列矩阵，$D=(d_B C_v)_v$，$E_{ui}=\dim\operatorname{Hom}(C_u,P_i)$。不要求 $C$ 可逆。

对 $Z=\Omega S_i$ 用 (3)，令 $N_{ji}=a_j$ 为其所需投射补项。则
\[
       D G=C(I-N)-I,\qquad L G=E(I-N).                               \tag{4}
\]
第二式用 $\operatorname{Hom}(C_u,\operatorname{rad}P_i)=\operatorname{Hom}(C_u,P_i)$。于是
\[
 \mathcal M^{-1}
             =\begin{pmatrix}I-N&*\\-G&J_\mathcal C\end{pmatrix}.    \tag{5}
\]

## 3　左上块幺模与普通 Hom 块幺模

补项的第 $j$ 重数就是
\[
 N_{ji}=\dim\ker\big(\mathcal T(\Omega S_i,S_j)\to
                               \mathcal T(A_0,S_j)\big).
\]
因为到单模的稳定箭就是普通箭，等于在顶上取线性泛函。该核由对所有 $\mathcal C\to\Omega S_i$ 预合成为零的箭组成。移位后是 $\operatorname{Ext}^1_B(S_i,S_j)$ 中沿所有 $\Sigma\mathcal C\to S_i$ 拉回分裂的部分。箭数图无圈，理由是 $\Sigma\mathcal C$ 同样给相对投射维数至多一。沿相对满射 $Y\to S_j$，从任一 $S_i$ 到 $S_j$ 的相对扩张均可提升为到 $Y$ 的相对扩张。可用 $S_i$ 的相对投射分解，把沿核的箭提升再推出。若有任意长有向路，从末端单模向前反复提升，逐次得到相对满到头部单模的单列模。每次模掉旧核的根基仍非分裂，故新中项的根基正好为旧核，沿路给出无界 Loewy 长度，矛盾。这个论证与 tame 第 29 稿一致，此处注意要用**移位过的清单**。

所以 $I-N$ 在某一排序下为单位三角阵。由 (5) 的互补子式公式
\[
                       \det L=\det\mathcal M\det(I-N)=\pm1 .
\]
也可从 (4) 先以整列消元得到此式。

## 4　满核及整投影

取 $T_{iu}=h(C_u,\Omega S_i)$，即 $C_u$ 的底在 $P_i$ 的单底标号上的重数。这由 Serre 对偶，或直接对投射根基取经投射分解的商得到。内射包 $I(C_u)=P(T_{-u})$，所以
\[
                   K=ET-L,\qquad R=CT-D .
\]
前式来自 $0\to C_v\to I(C_v)\to\Sigma C_v\to0$，因为投射分解都可沿末箭提升。

对 $Z=\Omega S_i$ 的稳定逼近三角整体悬移，得到
\[
                        \Sigma A_1\to\Sigma A_0\to S_i\to\Sigma^2 A_1.
\]
由检测性，$\Sigma A_0\to S_i$ 稳定非零，故约化代表是满到单模，普通核无投射项就是 $\Sigma A_1$。得到 $RG=I$。以下用稳定 Hom 长正合列计算 $TG$，不需要从普通箭在底上非零推断它满射。

对任一 $C_u$ 和上面的满射 $\Sigma A_0\to S_i$，由投射分解的短列缺额，
\[
 p(C_u,\Sigma A_0)-p(C_u,\Sigma A_1)-p(C_u,S_i)
 =
 \dim\ker\big(\mathcal T(C_u,\Sigma A_1)\to\mathcal T(C_u,\Sigma A_0)\big)=0.
\]
最后等号来自 $A_0\to\Omega S_i$ 的逼近性。$p(C_u,S_i)=0$，故 $KG=0$。为直接读出 $TG$，对未悬移三角 $A_1\to A_0\to Z$ 应用 $\mathcal T(-,\Omega S_j)$。像的首段在 $Z=\Omega S_i$ 上维数为 $\delta_{ij}$，因非零的恒等在逼近上不消失。后一段的余核由 $\mathcal T(A_1,\Omega S_j)\to\mathcal T(\Omega Z,\Omega S_j)$ 的像给出。移位后它是对 $A_0\to Z$ 预合成为零的 $Z\to S_j$，维数为 $N_{ji}$。因此
\[
                       TG=I-N,\qquad
                  -L^{-1}K=I-G(I-N)^{-1}T .                        \tag{6}
\]
第二式由 (4) 及 $K=ET-L$。右侧是整投影，核为 $G$ 的整像，故有 (1)。

## 5　共用乘子

(5) 给出 $J_\mathcal C L=I+G D$ 及 $J_\mathcal C E=G C$。任取约化 $Z$，用 $Z$ 的投射盖 $P(b)$ 及核 $\Omega Z$，得到
\[
 p(\mathcal C,Z)=E b-\big(\dim\operatorname{Hom}(C_u,\Omega Z)\big)_u .
\]
用 $\Omega Z$ 的 (3)，写其投射补项为 $a$，则后一列为 $L g(\Omega Z)+Ea$，且 $Dg(\Omega Z)=C(b-a)-d_B Z$。代入即得 (2)。特别地
\[
       J_\mathcal C \big(h(C_u,Z)\big)_u=g(Z)+g(\Omega Z).
                                                                        \tag{7}
\]

还需说明 $J_\mathcal C$ 只用稳定资料。对每个 $C_v$ 取普通 AR 列，其不可分解非投射中项之和记 $E_v'$，初项为 $\tau C_v$。末箭取 Hom 后的余核在 $M$ 的各项上只有第 $v$ 个稳定坐标为一。利用 (3) 表达 $\tau C_v,E_v'$ 的普通 Hom 列，乘 (5) 的下行，得到
\[
             (J_\mathcal C)_{-v}=e_v-g(E_v')+g(\tau C_v).
                                                                        \tag{8}
\]
投射中项在该行的贡献为零。非孤立部分的 $E_v',\tau C_v$ 由加性稳定范畴确定，$g$ 由极小右逼近及所需的锥对象确定。不需要 $H=(h(C_u,C_v))$ 可逆。尤其不能只从 (7) 形式地右除 $H$。

## 6　实际范围和未决问题

在无稳定孤立部分的 tame 自入射端 $A$，$\mathcal C=\operatorname{ind}\operatorname{Fac}J_A$ 有限，由 [Chen–Chen–Wen–Xia 命题 5.2、5.5](https://arxiv.org/pdf/2611.41684#page=24)。对任一约化 $Z$，迹 $RZ$ 的包含是普通右逼近，余核 $LZ$ 半单，以投射盖提升即得 (3) 中核为 $\Omega LZ$ 的列，参看 tame 第 29 稿。实际加性稳定等价保持上面的两清单条件，因为极小弱核及其必要的直和项可以恢复，参看本项目[切分稿](StAR-tame-split-2026-12-27.md)。在一般无孤立部分的自入射情形，若已直接给出有限清单和上述条件，同样适用。

对实际比较，两边有**同一** $J_\mathcal C$。$-J_\mathcal C K$ 是秩 $r-s(B)$ 的投影，$K$ 在稳定范畴内不可直接读取。本稿没有从 $J_\mathcal C$ 相同推出两边投影秩相同。下一步应当利用 $K$ 的非负性和左右逼近的极小性。

## 7　两端边界项的确切公式

任取约化模 $Y,Z$。定义
\[
 \begin{split}
 k(Y,Z)&=p(Y,\Sigma Z),\\
 \bar h(Y,Z)&=\dim_k\big(\mathcal T(Y,Z)/[\operatorname{add}\mathcal C](Y,Z)\big),\\
 b(Y)_i&=\bar h(Y,\Omega S_i),\qquad c(Z)_i=\bar h(S_i,Z).
 \end{split}
\]
$k(Y,\mathcal C)$ 与 $k(\mathcal C,Z)$ 分别为行和列，$b,c$ 为列。这里 $k(Y,Z)$ 只是本节的双变量数值函数。则
\[
 \boxed{\ 
 k(Y,Z)+ k(Y,\mathcal C) J_\mathcal C k(\mathcal C,Z)
   =-\bar h(Y,Z)+d_B(Y)^{\mathsf T}c(Z)+b(Y)^{\mathsf T}d_B(\Sigma Z).
 \ }                                                               \tag{9}
\]
在已知端的根基清单中，$S_i,\Omega S_i$ 都在清单中，故 $b=c=0$。送到对端后，一般须保留 (9) 的两个边界项。$\bar h$ 自身由加性稳定范畴与清单决定，因为商去的是该范畴内的分解理想，维数可由不可分解源端环上的模长度恢复。

**证明。** 取极小右逼近三角 $A_1\to A_0\xrightarrow{f}Z\to\Sigma A_1$，对其悬移取普通代表
\[
             0\to\Sigma A_1\to\Sigma A_0\oplus P(a)
                         \to\Sigma Z\to0.
\]
第 $j$ 个顶补项是 $\mathcal T(\Sigma Z,S_j)\to\mathcal T(\Sigma A_0,S_j)$ 的核维数。以 $\pi$ 记 $\operatorname{soc} P_j=S_{\pi j}$ 的置换。将核中的映射移位为 $Z\to\Omega S_j$，由 Serre 对偶 $\mathbb S=\Omega\nu$，该核对偶于
\[
        \mathcal T(S_{\pi j},Z)\big/f\,\mathcal T(S_{\pi j},A_0),
\]
因为 $\mathbb S^{-1}\Omega S_j=S_{\pi j}$。右逼近性给 $a_j=c(Z)_{\pi j}$。因此 $\dim\operatorname{Hom}_B(Y,P(a))=d_B(Y)^{\mathsf T}c(Z)$。与 §4 同样的短列缺额计算，得到
\[
 k(Y,\mathcal C)g(Z)+d_B(Y)^{\mathsf T}c(Z)-k(Y,Z)=\bar h(Y,Z).
                                                                    \tag{10}
\]
具体地，缺额是 $\mathcal T(Y,\Sigma A_1)\to\mathcal T(Y,\Sigma A_0)$ 的核维数，由长正合列就是 $\mathcal T(Y,f)$ 的余核维数。取 $Z=\Omega S_i$ 时，§4 已说明 $a=0$，且 $k(Y,\Omega S_i)=0$，故
\[
                      k(Y,\mathcal C)G=b(Y)^{\mathsf T}.             \tag{11}
\]
将 (2) 用于 $\Sigma Z$，左乘 $k(Y,\mathcal C)$，再代入 (10)、(11) 得 (9)。

**左核。** 在 §1 条件下，任何 $Y$ 都有极小左逼近三角 $Y\to A^0\to A^1\to\Sigma Y$，两项均在 $\operatorname{add}\mathcal C$。理由如下。对相对正合结构，普通正合列 $0\to U\to V\to W\to0$ 相对正合，当且仅当 $\mathcal T(V,\tau C)\to\mathcal T(U,\tau C)$ 对清单中每项 $C$ 满。这由连接箭及 Serre 对偶得到。故 $\tau C$ 相对内射。以左 $\tau\mathcal C$ 逼近补普通内射项，得相对正合列 $0\to U\to I^0\to I^1\to0$，其中 $I^0$ 相对内射。由 §3 的相对扩张沿相对满射的提升性，$\operatorname{Ext}^1_{\rm rel}(Z,I^1)=0$ 对所有 $Z$ 成立。对 $I^1$ 再作同一构造时必分裂，故其约化项都在 $\operatorname{add}\tau\mathcal C$ 中。取 $U=\tau Y$ 并平移回来得到所求三角。

记 $g^*(Y)=\langle A^0\rangle-\langle A^1\rangle$，$G^*=(g^*(S_i))_i$。每个非零 $Y$ 也有到清单的非零箭，因为 $\mathcal T(Y,C)$ 对偶于 $\mathcal T(C,\mathbb S Y)$。故单模的左逼近已有普通单射代表，余核无投射项。相应短列给出
\[
       D G^*=I_n,\qquad (G^*)^{\mathsf T}k(\mathcal C,Z)=c(Z).
                                                                    \tag{12}
\]
第二式中缺额是 $\mathcal T(A^1,\Sigma Z)\to\mathcal T(A^0,\Sigma Z)$ 的核维数，即 $\mathcal T(A^0,Z)\to\mathcal T(S_i,Z)$ 的余核维数。由 (1) 可知 $\ker K^{\mathsf T}=\operatorname{im}G^*$ 在整数上成立。

(11)、(12) 说明边界项同时检测右、左整核。沿用已知端的 $b=c=0$ 到未知端会抹去这两组核的实际作用。


## 8　同一组网格中同时压缩两列族

保留 §1 条件，剔除稳定孤立部分。对每个 $U\in\mathcal C$ 记从它出发的稳定 AR 三角为
\[
                      U\to E_U^+\to\tau^{-1}U\to\Sigma U .
\]
定义
\[
  \mathcal I=\{U\in\mathcal C:E_U^+,\tau^{-1}U\in\operatorname{add}\mathcal C\},
 \qquad \partial\mathcal C=\mathcal C\setminus\mathcal I .
\]
这里要求**中项也在清单中**。令 $X_i$ 为实际加性等价下另一端的单模原像，标号数 $m$。对 $\ell\in\mathbb Z$ 写 $c_\ell$、$a_\ell$ 分别为 $\Omega^\ell X_i$ 在 $\mathcal C$、在 $\mathcal I$ 中的标号数。则
\[
          2m\le |\partial\mathcal C|+c_\ell+a_{\ell+1}.               \tag{13}
\]
若 $\nu$ 置换清单，还得到对应置换整模的分裂。特别当全部单模原像非 $\Omega$ 周期时 $2m\le |\partial\mathcal C|$。这里计数同时消去了 $|\mathcal I|$ 个坐标和同一批相邻移位中的交叠，未要求对端有任何模型。

**证明。** 当不可分解 $Z\notin\mathcal I$ 时，$g(Z)$ 在 $\mathcal I$ 上全零。对 $Z\in\mathcal C\setminus\mathcal I$ 直接取恒等逼近。对 $Z\notin\mathcal C$，若 $U\in\mathcal I$ 在极小右逼近的源中出现，该分量的箭一定经 $E_U^+$ 分解，再以逼近性提升。把源上的恒等箭在此分量换成该提升与 $U\to E_U^+$ 的复合，得到保持逼近的非可逆自箭，因为其在这一分量上属于根基。故 $U$ 不出现于源。又 $U\in\tau\mathcal C$，由 §7 为相对内射，若它在普通核 (3) 中出现就会分裂于中项，与极小性矛盾。这排除了负系数。

写 $Z_i=\Omega^\ell X_i$，$H=(h(C_u,Z_i))_{ui}$，$H'=(h(C_u,\mathbb S Z_i))_{ui}$，$B_0=(g(Z_i))_i$，$B_1=(g(\mathbb S Z_i))_i$。改变实际等价的整体移位，由 §3–4 同样的长正合列论证，$B_0^{\mathsf T} H$、$B_1^{\mathsf T}H'$ 均是经排序后的整单位三角阵。若 $Z_i\notin\mathcal C$，则 $g(Z_i)^{\mathsf T}H'=0$。事实上在把 $Z_i$ 恢复为单模的一端，逼近满到单模且非分裂，中项全部底落在核里，故从各单模到两项的 Hom 维数相同。由 Serre 对偶得到所称零行。

在 $B_0$ 中保留 $Z_i\notin\mathcal C$ 的列，在 $B_1$ 中保留 $\mathbb S Z_i\notin\mathcal I$ 的列。以 $H,H'$ 中相同下标的列配对，得到对角块幺模的分块三角阵，故有整分裂。两组列已都支撑于 $\partial\mathcal C$。$\mathbb S=\Omega\nu$，而 $\nu$ 置换 $Z_i$，故第二组列数为 $m-a_{\ell+1}$。得 (13)。若清单 $\nu$ 稳定，两次选取及配对均等变。整分裂相应给出各素数的置换模限制，不能把不同素数的边际数据直接合并。

**对根基清单。** 设 $\mathcal W=\{\Omega S_a\}$。若 $U,\tau^{-1}U\in\mathcal D$ 且 $\tau^{-1}U\notin\mathcal W$，则 $U\in\mathcal I$。取投射根基之和满到 $\tau^{-1}U$，此箭不分裂，沿 AR 末箭提升，再加上满到 $U$ 的箭，得到普通 AR 中项是投射根基之和的商。若 $\tau^{-1}U$ 是投射根基，此理由不再可用，须按 $\mathcal I$ 的定义检验。记 $\partial_\tau\mathcal D=\mathcal D\setminus\tau\mathcal D$，因而有
\[
             |\partial\mathcal D|\le |\partial_\tau\mathcal D|
                                       +|\tau\mathcal W\cap\mathcal D|.
\]
这把 tame 第 30 稿的两组同时分裂和第 32 稿的相对内射消元合在同一份支撑上。对于 $\mathcal D\cap\tau\mathcal D=\varnothing$ 的情形没有额外削减。


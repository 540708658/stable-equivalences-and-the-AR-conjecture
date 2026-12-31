# 逆 Serre 移位后两组模的项数与扭对

2026 年 12 月 15 日。独立研究记录，接续[短模篇](稳定AR猜想-任意自入射代数上Loewy长度至多二的有限weak-SMS.md)。本文考虑同一系统中各项可以有不同 Loewy 长度的情形。尤其允许一部分成员本身长，另一部分取逆 Serre 函子后仍然长。

设 \(A\) 为代数闭域 \(k\) 上的有限维基本自入射代数，去掉半单直因子，取有限维右模。写 \(J=J(A),\ n=\ell(A)\)，\(\Sigma=\Omega^{-1}\)。稳定范畴的 Serre 函子为 \(\mathbb S=\Omega\nu\)，其中 \(\nu\) 是 Nakayama 函子。以下均取无投射直和项的代表。有限 weak SMS 是有限正交稳定砖集，要求每个非零稳定对象到某一项有非零稳定态射。完整 SMS 还要求经扩张、有限直和及直和项生成稳定范畴。

## 1. 结论

将给定有限 weak SMS 的标号任意分成两组，记为
\[
                    \mathcal S=\mathcal U\ \sqcup\ \mathbb S\mathcal P .
\]
也就是说，第一组不动，第二组取 \(\mathbb S^{-1}=\nu^{-1}\Omega^{-1}\) 后才记为 \(\mathcal P\)。记 \(U,P\) 为这两组普通模的直和。两组可以有一组为空。不假设分组在 \(\nu\) 下不变。考虑两个条件。

1. \(\operatorname{Hom}_A(P,U)=0\)。
2. \(\mathcal P,\mathcal U\) 分别是普通 semibrick，即各组内部不同模间普通 Hom 为零、每项普通端环为 \(k\)。

不要求 \(\operatorname{Hom}_A(U,P)=0\)。稳定正交已保证条件 1 中的稳定 Hom 为零，及条件 2 的稳定版本。因而这两条只须检验相应位置有没有非零的投射分解映射。

**定理 1。** 若 \(\mathcal S\) 是完整 SMS，且有一个分组满足条件 1、2，则
\[
          |\mathcal S|=n,\qquad
          \big( [P_j]: P_j\in\mathcal P\ ;\ -[U_i]:U_i\in\mathcal U\big)
                         \text{ 是 }\mathbb Z^n\text{ 的一组基}.           \tag{1}
\]
括号中取普通组成向量。各项的 Loewy 长度任意。仅有条件 1 时仍能得到 §3 的统一滤过界和函子有限扭对。若只有一组为普通 semibrick，则这组的组成向量已能扩为整基。

**定理 2。** 若仅给定有限 weak SMS，仍满足条件 1、2，则可用以下任意一项代替定理 1 的完整性，结论 (1) 不变。

* \(UJ^2=PJ^2=0\)。注意原系统中的 \(\mathbb S\mathcal P\) 可以任意长。
* 有一个同时作用于 \(P,U\) 的商 \(H=A/L\)，\(\operatorname{soc}A\subseteq L\subseteq J\)，其所有固定维数向量的表示簇均不可约。只需检验 §4 中指定的向量。
* §4.1 的有限组整数不等式可解。这个条件在定理 1 的假设下自动成立。

第一项不要求 \(A/J^2\) 的表示簇不可约。它的证明把两组普通模按同一个顶点划分截到一张二分箭图上，用开集相交。第二项允许两组普通模都有三层或更长。定理 2 只先得计数，不预设有限 weak SMS 一定有完整生成性。

**一个公共零化理想的充分条件。** 若两组都被两边理想 \(L\) 消去且
\[
                      \{a\in A:aL=0\}\subseteq L,
                                                                    \tag{2}
\]
则条件 1、2 自动成立。事实上到 \(A\) 的映射落入左边的零化子，随后从 \(A\) 到任一组成员的映射都消去 \(L\)。所以两组之间和各组内部的所有投射分解映射均为零。条件 (2) 可用于非交换代数，并且不要求 \(A/L\) 遗传。也可只检查标记本身，避开对整个商的要求。

## 2. 为什么取逆 Serre 函子

令 \(H=A/L\)，其中 \(\operatorname{soc} A\subseteq L\subseteq J\) 且 \(PL=UL=0\)。总可用 \(H=A/\operatorname{soc} A\)。事实上基本自入射代数的每个不可分解投射模都有本质的简单 socle，故若一个模上 \(\operatorname{soc} A\) 的作用非零，就有投射模到它的单射，该单射分裂。又每个不可分解投射模上 \(\operatorname{soc} A\) 的作用均不为零。所以上述 \(H\) 的模作为 \(A\)-模都无投射项。商没有删去任何简单模。

对任意 \(A\)-模 \(X\) 有自然同构
\[
         \underline{\operatorname{Hom}}_A(X,\mathbb S P)
                         \cong D_k\underline{\operatorname{Hom}}_A(P,X).
\]
可对 \(P\) 的完全投射分辨率 \(Q_\bullet\) 逐项使用
\(D_k\operatorname{Hom}_A(Q_i,X)\cong\operatorname{Hom}_A(X,\nu Q_i)\)。
右边零次同调是到 \(\nu\Omega P\) 的映射模去经 \(\nu Q_1\) 分解的映射，即所述稳定 Hom。于是弱生成给出
\[
       \operatorname{Hom}_H(X,U)=0=\operatorname{Hom}_H(P,X)
                         \ \Longrightarrow\ X=0\qquad (X\in\operatorname{mod}H).
                                                                    \tag{3}
\]
这里只从普通 Hom 消失推出稳定 Hom 消失。无须假设 \(\operatorname{mod}H\) 整体在稳定范畴中全忠实。

以下先只假设条件 1。取
\[
     \mathcal T={}^{\perp_0}U,\qquad \mathcal F=P^{\perp_0}
                         \quad\text{于 }\operatorname{mod}H .
\]
由 (3) 对非零 \(X\in\mathcal T\) 可取非零 \(P_j\to X\)，除去像后仍在 \(\mathcal T\)，按维数归纳。对 \(\mathcal F\) 则取非零 \(X\to U_i\) 的核。反向包含用条件 1，得到
\[
         \mathcal T=\operatorname{Filt}(\operatorname{Fac}P),\qquad
         \mathcal F=\operatorname{Filt}(\operatorname{Sub}U).           \tag{4}
\]
其中 \(\operatorname{Fac}\) 和 \(\operatorname{Sub}\) 分别取有限直和的商和子模。可以让每一个因子只来自一个 \(P_j\) 或一个 \(U_i\)。于是 \(\mathcal T^{\perp_0}=\mathcal F\)，且 \(\mathcal T\) 对商、扩张封闭，故为扭对。这一步沿用[负一丛范畴记录 §1](稳定AR猜想-负一丛范畴的有限weak-SMS与可用分支.md)的普通 Hom 论证，尚未使用遗传性。

## 3. 完整生成性给出的统一滤过界

### 3.1 同时对商列和子模列使用 coghost

称稳定箭 \(f:X\to Y\) 为 coghost，若任意从 \(Y\) 到 \(\mathcal S\) 成员的稳定态射与 \(f\) 复合均为零。由 Serre 对偶的自然性，等价于
\[
        \underline{\operatorname{Hom}}_A(f,U)=0,\qquad
        \underline{\operatorname{Hom}}_A(P,f)=0 .                       \tag{5}
\]
若 \(\mathcal S\) 完整，存在 \(d\) 使任意 \(d\) 个这样的箭连续复合为零。事实上对任一对象 \(Y\) 考虑使所有以 \(Y\) 为终点的复合为零所需的箭数。对标记为一，对有限直和取最大值，对直和项不增加。对三角 \(Y'\to Y\to Y''\to\Sigma Y'\) 可取两端所需箭数之和，因为到 \(Y\) 的最后一段复合再到 \(Y''\) 为零，故可经 \(Y'\) 分解。对普通单模取有限生成步骤中的此数，再取最大值乘以 \(A\) 的 Loewy 长度，得到对一切有限对象都适用的 \(d\)。

对 \(X_0=X\in\mathcal T\)，递归取
\[
            X_{b+1}=X_b\big/\sum_{f:P\to X_b}\operatorname{im}f .
\]
每个 \(X_b\in\mathcal T\)。商映射满足 (5) 的第一式，因为靶到 \(U\) 的普通 Hom 为零，第二式由除去全部像得到。故 \(X_0\twoheadrightarrow X_d\) 经 \(A\)-投射分解。任何从无投射项的模出发、经投射分解的映射的像均落在靶的根基中，因为从该模到每个不可分解投射的像必须在根基中。所以这个满射迫使 \(X_d=0\)。

对 \(Y_0=Y\in\mathcal F\)，递归取
\[
                    Y_{b+1}=\bigcap_{g:Y_b\to U}\ker g .
\]
每个 \(Y_b\in\mathcal F\)，包含 \(Y_{b+1}\hookrightarrow Y_b\) 满足 (5)，故 \(Y_d\hookrightarrow Y_0\) 经投射分解。到无投射项模且经投射分解的映射杀掉源的 socle，因为从不可分解投射到该靶的映射必须杀掉投射的简单 socle，否则给出分裂单射。故 \(Y_d=0\)。由 Hom 有限维，每一步取有限基就够，得
\[
    \mathcal T=\operatorname{Filt}_{\le d}(\operatorname{Fac}P),\qquad
    \mathcal F=\operatorname{Filt}_{\le d}(\operatorname{Sub}U).          \tag{6}
\]
这里的每层允许单个生成元的有限直和的商或子模。两种序列使用同一个 coghost 理想，不需要把弱生成先换成双向生成。

### 3.2 从统一界到有限生成与严格权重

简述[本分支原记录 §39](SMS方向研究记录.md)所用的有限生成论证。对有限 \(W,Z\)，考虑子模属于 \(\operatorname{Fac}W\)、商属于 \(\operatorname{Fac}Z\) 的扩张。取 \(Q\twoheadrightarrow Z\) 为投射盖，\(g:\Omega_H Z\to W'\) 为左 \(\operatorname{Fac}W\)-逼近。构造 \(g\) 时取投射模 \(Q'\twoheadrightarrow\Omega_H Z\)，将 \(Q'\) 映到以 \(\operatorname{Hom}_H(Q',W)\) 的一组基为分量的 \(W^m\)，再除去前一满射的核的像。对商模的映射在 \(Q'\) 上可沿满射提升，故这就是所需逼近。沿 \(g\) 推出投射盖短正合列，得到 \(0\to W'\to E\to Z\to0\)。

任给上述扩张 \(0\to X'\to X\to X''\to0\)，取 \(Z^l\twoheadrightarrow X''\) 并提升 \(Q^l\to X\)。限制到 \((\Omega_H Z)^l\) 的映射到 \(X'\) 经 \(g^l\) 分解，因而有 \(E^l\to X\) 覆盖 \(X''\)。再添入若干份 \(W\) 覆盖 \(X'\)，就覆盖了 \(X\)。反向取 \(E\oplus W\) 的有限直和的商仍有上述滤过，故该类是 \(\operatorname{Fac}(E\oplus W)\)。逐层用 (6) 和对偶便得
\[
                        \mathcal T=\operatorname{Fac}M,\qquad
                        \mathcal F=\operatorname{Sub}N
\]
其中 \(M,N\) 有限。扭类有右逼近，取所有扭子模之和的包含即可，左逼近已在上面构造。对偶同理。因此两边都函子有限。

这里还可直接构造一个在非零 \(\mathcal T\) 上严格为正、在非零 \(\mathcal F\) 上严格为负的整权。取极小左 \(\mathcal T\)-逼近 \(H\to M_0\)，则 \(\operatorname{Fac}M_0=\mathcal T\)，且 \(M_0\) 在 \(\mathcal T\) 中相对投射。事实上给定 \(0\to X\to E'\to M_0\to0\)，\(X\in\mathcal T\)，从 \(H\) 提升到 \(E'\in\mathcal T\) 的箭经该逼近分解，所得 \(M_0\to E'\to M_0\) 由极小性可逆。

取极小投射呈示 \(Q_1\xrightarrow{b}Q_0\to M_0\)，定义
\[
             w_M(X)=\dim_k\operatorname{Hom}_H(Q_0,X)
                           -\dim_k\operatorname{Hom}_H(Q_1,X).
\]
对 \(X\in\mathcal T\)，每个 \(f:Q_1\to X\) 都经 \(b\) 分解。令 \(K=\ker b\subseteq\operatorname{rad} Q_1\)。模去 \(f(K)\) 后，所得 \(\Omega_H M_0\to X/f(K)\) 可由相对投射性延拓到 \(Q_0\)，因为 \(X/f(K)\in\mathcal T\)。再提升回 \(X\)，扣除所得复合，余下映射的像在 \(f(K)\subseteq f(Q_1)J(H)\)。每次重复至少再降一层，有限步即为零。因此 \(w_M(X)=\dim\operatorname{Hom}_H(M_0,X)>0\) 对非零 \(X\in\mathcal T\) 成立。对 \(Y\in\mathcal F\)，因 \(\operatorname{Hom}_H(M_0,Y)=0\) 有 \(w_M(Y)\le0\)。在对偶代数上对 \(D_k\mathcal F\) 同作此计算，得一个在 \(\mathcal F\) 上严格为正、在 \(\mathcal T\) 上非正的权。将后者从 \(w_M\) 减掉即得所需权。若一侧为空，直接取正或负的总维数。

这证明了条件 1 下的不依赖普通 semibrick 的部分。它给出双紧扭类为函子有限的一种充分条件，用的是来自环境完整系统的统一 coghost 指数。

## 4. 弱生成时的数值条件

### 4.1 有限个不等式与支撑缩小

记 \(\mathcal D_P\) 为各个 \(P_j\) 的非零商的维数向量组成的有限集，\(\mathcal D_U\) 为各个 \(U_i\) 的非零子模的维数向量组成的有限集。只需以下严格不等式有整解
\[
             w\cdot x>0\quad(x\in\mathcal D_P),\qquad
             w\cdot y<0\quad(y\in\mathcal D_U).                         \tag{7}
\]
由 (4)，它等价于 \(w\) 在全部非零 \(\mathcal T,\mathcal F\) 上严格异号。若无解，则 \(0\) 在有限集 \(\mathcal D_P\cup(-\mathcal D_U)\) 的凸包内，因数据有理可取有理凸组合，清分母便得
\[
              0\ne X\in\operatorname{Fac}P,\quad
              0\ne Y\in\operatorname{Sub}U,\quad
                        \dim X=\dim Y .                               \tag{8}
\]
这里及下文 \(\dim\) 表示组成向量，(8) 中甚至可取单个标记的各个商、子模的直和。反之这样的等式也阻止 (7)，因任意直和的商或子模可用其各项的商或子模滤过。分离开凸集时可用离原点最近的点取严格分离，再有理逼近。所以整数性不加强要求。与此相关的双紧扭类及数值分离见 [Asai, Theorem 4.3 与 Lemmas 4.5–4.6](https://arxiv.org/pdf/2604.04505)。这里不引用双紧推出函子有限的一般猜想。

**可以先缩小支撑。** 对顶点子集 \(C\) 记 \(K_C=A(1-e_C)A\)，取
\[
           P_C=P/PK_C,\qquad U^C=\{u\in U:u K_C=0\}.
\]
从全顶点出发反复将 \(C\) 换成 \(\operatorname{supp}P_C\cap\operatorname{supp}U^C\)，记终止集合为 \(C_*\)。若 (8) 成立，二者的共同支撑在每一步都包含于 \(C\)，且
\[
                     X\in\operatorname{Fac}P_C,\qquad
                     Y\in\operatorname{Sub}U^C .
\]
因为到以 \(C\) 为支撑的商模的映射必杀掉 \(PK_C\)，从这类子模到 \(U\) 的像必在 \(U^C\)。所以 \(C_*=\varnothing\) 时 (7) 自动成立。否则以下两个判据都只需检验 \(P_{C_*},U^{C_*}\)。尤其允许原来的 \(P,U\) 都长，并且不必先证明把原系统送到小商后仍是一组 weak SMS。

### 4.2 同一不可约表示簇

若有 \(H\) 如定理 2 第二项，设 (8) 中的向量为 \(d\)。在 \(\operatorname{Rep}_d(H)\) 上，\(\operatorname{Hom}_A(-,U)=0\) 与 \(\operatorname{Hom}_A(P,-)=0\) 为开条件，分别由 \(X,Y\) 见证非空，因为普通 Hom 是有限矩阵的核。若该簇不可约，则交非空，违反 (3)。更一般地，只要这两个开集遇到同一个不可约分支即矛盾。对 (7) 的有限数据，甚至只需选取包含原点的单形的各个极小有理依赖，清分母后检验所得有限组向量。也可在 \(C_*\) 上取任一同时作用于 \(P_{C_*},U^{C_*}\) 的商，只要该商仍由 \(A/\operatorname{soc}A\) 映下。此时两个 Hom 继续在 \(A\) 上计算。

### 4.3 在共同支撑内只剩两层的情形

假设 \(P_{C_*}J^2=U^{C_*}J^2=0\)，则 (8) 中 \(X,Y\) 都短。取
\[
            I=\operatorname{supp}\operatorname{top}P,\qquad
            K=\operatorname{supp}\operatorname{soc}U.
\]
条件 1 给出二者不交，因为遇到公共标号就有非零的顶到底复合。对普通简单模用 (3) 可知它们恰好划分全体顶点。于是 \(\operatorname{top}X\) 支撑于 \(I\)，\(\operatorname{soc}Y\) 支撑于 \(K\)。

令
\[
       X'=X/(XJ e_I),\qquad Y'=Y e_I\oplus(\operatorname{soc}Y)e_K .
\]
\(XJ e_I\) 被根基消去，确为子模。\(Y'\) 是子模，因为 \(YJ\subseteq\operatorname{soc}Y\) 且后者支撑于 \(K\)。在 \(X'\) 和 \(Y'\) 上仅 \(I\to K\) 的箭可能作用非零。给 \(X'\) 添回 \(XJ e_I\) 的半单直和项，给 \(Y'\) 添回 \(Y/Y'\) 的半单直和项，得到
\[
       \widetilde X=X'\oplus XJ e_I\in\mathcal T,\qquad
       \widetilde Y=Y'\oplus(Y/Y')\in\mathcal F.
\]
第一侧补的都是 \(I\) 上的单模，第二侧补的都是 \(K\) 上的单模，故上述归属成立。二者仍有同一维数向量 \(d\)。

现在在 \(A/\operatorname{soc}A\) 的普通箭图上只保留 \(I\to K\) 的箭，所有这些矩阵可以任意选取，因为没有两支保留箭可以相接，基本代数的可容许关系全在箭理想的平方内。所得表示空间是仿射空间，并同时包含 \(\widetilde X,\widetilde Y\)。再用 §4.2 的开集相交就与 (3) 矛盾。这里不用 \(H\) 的全部短模簇不可约，也没有把原来两个不同分支上的开集直接相交。

## 5. 从两组普通模到项数

取 (7) 的整解 \(w\)。在 \(D^b(\operatorname{mod}H)\) 中考虑 HRS 倾斜心
\[
       \mathcal B=\{Z:H^{-1}Z\in\mathcal F,\ H^0Z\in\mathcal T,\
                                 H^qZ=0\ (q\ne-1,0)\}.
\]
具体地，非正部取通常上同调在正次消失且零次在 \(\mathcal T\) 中的对象，非负部取通常上同调在低于负一次消失且负一次在 \(\mathcal F\) 中的对象。正交性由 \(\operatorname{Hom}(\mathcal T,\mathcal F)=0\) 得到，截断由通常的零次截断再在零次取扭子模得到。这是有界 \(t\)-结构。每个心中对象满足心中短正合列
\[
                  0\to H^{-1}(Z)[1]\to Z\to H^0(Z)\to0 .
\]
由 (7) 和 (4)，\(w\cdot(\dim H^0 Z-\dim H^{-1} Z)\) 在非零对象上为正整数，在短正合列上可加，故心是长度范畴。任一有界心到导出范畴的 \(K_0\) 映射都是同构，逆由相应上同调的交替和给出。因此心中所有单对象的类构成 \(\mathbb Z^n\) 的一组基。相关的两项心、扭类和 semibrick 的对应见 [Asai, Propositions 2.5、2.7 与 Theorem 2.3](https://arxiv.org/pdf/1610.05860)。下面直接核对哪些对象是单对象。

若 \(\mathcal P\) 为普通 semibrick，取心中非零子对象 \(Z\hookrightarrow P_j\)。因 \(\operatorname{Hom}(\mathcal F[1],\mathcal T)=0\)，有 \(Z\in\mathcal T\)。由 (3) 存在某个 \(P_l\to Z\) 非零，后接子对象映射仍非零，只能为同构。故 \(P_j\) 为心中单对象。反过来，任一落在 \(\mathcal T\) 中的心中单对象都收到这样的箭，必为某个 \(P_l\)。

若 \(\mathcal U\) 为普通 semibrick，对任一心中非零商 \(U_i[1]\twoheadrightarrow Z\) 同理有 \(Z\in\mathcal F[1]\)。由 (3) 可取非零 \(Z\to U_l[1]\)，复合为同构，故 \(U_i[1]\) 为心中单对象。所有落在 \(\mathcal F[1]\) 中的单对象也都由此得到。

每个单对象必在上述两侧之一。故条件 2 完全成立时得到 (1)，仅一侧成立时得到该侧的整基扩充结论。这里 \(K_0\) 中用到的移位为导出范畴中的 \([1]\)，稳定范畴里的变换是 \(\mathbb S^{-1}\)，两者不能直接互换。

## 6. 可先改变商，再作普通模检验

### 6.1 原系统不一定要满足条件 1、2

现在只假定 \(\mathcal S\) 为给定分组的有限 weak SMS。任取 \(\operatorname{soc} A\subseteq L\subseteq J\)，记 \(H=A/L\)。不要求 \(PL=UL=0\)。置
\[
                  P'_j=P_j/P_jL,\qquad U'_i=\{u\in U_i:uL=0\}.
\]
每个 \(P'_j,U'_i\) 均非零。它们分别保留原来的整个顶和整个 socle。对每个 \(X\in\operatorname{mod}H\) 有关于 \(X\) 自然的
\[
       \operatorname{Hom}_H(P'_j,X)=\operatorname{Hom}_A(P_j,X),\qquad
       \operatorname{Hom}_H(X,U'_i)=\operatorname{Hom}_A(X,U_i)
\]
其中等号按商和包含给出的同构理解。因此 (3) 对新两组成立，(5) 所需的普通 Hom 消失也能直接传回原来的稳定 Hom 消失。故 §§2–5 的证明原样给出以下加强。

**定理 3。** 只要 \(\operatorname{Hom}_H(P',U')=0\)，就得到 (4) 的扭对，完整时得到 (6) 和严格权重。弱生成时可另假设 (7) 或用 §4 的充分条件，特别可取 \(L\supseteq J^2\)。若两组新模各自为普通 semibrick，保留原来的全部标号且组内没有重复，则
\[
                      \big([P'_j],-[U'_i]\big)
                         \text{ 是 }\mathbb Z^n\text{ 的一组基}.
\]
因而原系统的项数为 \(n\)。仅一侧成立时该侧仍能扩为整基。这里改变的是测试模范畴，未要求压缩后的模给出新的稳定等价或新的 SMS。

对 \(L=J^2\)，上述检验只涉及逆 Serre 移位后的前两层和未移位的最后两层。它没有对系统各项本身规定统一 Loewy 长度上界。但 \(L\) 变大可能制造新的普通映射，尤其可能使两个原来不同的标号变成同一个模，不能略去组内的检验。

### 6.2 迹理想可以消去哪些箭

对右模 \(M\)，记 \(I_M=\operatorname{ann}_A M\)，\(\operatorname{tr}_A M\) 为全体 \(M\to A\) 的像之和。对理想 \(I\) 记 \(l(I)=\{a:aI=0\},\ r(I)=\{a:Ia=0\}\)。有
\[
                   \operatorname{tr}_A M=l(I_M),\qquad r(l(I))=I,\qquad l(r(I))=I .
\]
双零化子由 Frobenius 配对得到。若 \(a\) 右消去所有 \(M\to A\) 的像，则所有这些映射消去 \(Ma\)，由 \(A\) 为内射余生成元知 \(Ma=0\)，即 \(r(\operatorname{tr}_A M)=I_M\)，故得第一式。

对原来的两组，组内普通根基态射恰为经投射分解的态射，因为稳定商是正交砖集。正如项目「尝试证明AR猜想」对话所提示，所有从 \(P\) 到 \(P_j\) 的此类映射的像之和是 \(P_j\operatorname{tr}_A P\)。对偶地，从 \(U_i\) 到 \(U\) 的此类映射的共同核是 \(U_i[r(I_U)]\)，方括号表示零化子。事实上 \(u\) 在此共同核中等价于对所有 \(f:U_i\to A\) 有 \(f(u)\in I_U=l(r(I_U))\)，等价于 \(u r(I_U)=0\)。所以可优先尝试
\[
                   L=\operatorname{soc}A+l(I_P)+r(I_U).                 \tag{9}
\]
各项都包含于 \(J\)，因为 \(P,U\) 无投射项，且 \(I_U\) 含 \(\operatorname{soc} A\)。又条件 1 成立时 \(l(I_P)\subseteq I_U\)，即 \(r(I_U)\subseteq I_P\)，故此时 (9) 对两组的额外操作恰是上述两种。所有原有的组内根基态射都消失，原来的跨组零 Hom 由商与包含保持。

这里有一个可核查的剩余条件。若
\[
      \operatorname{Ext}^1_A(P_j,P_l L)=0,\qquad
      \operatorname{Ext}^1_A(U_i/U'_i,U_h)=0
                     \quad\text{对组内所有相应指标成立},                 \tag{10}
\]
则新组内所有映射都来自旧组。前式用于将 \(P_j\to P'_l\) 提升，后式用于将 \(U'_i\to U_h\) 延拓。因 (9) 已消去原来的根基部分，而恒等映射在非零新模上仍然非零，所以新两组自动满足条件 2。也可以只要求两列的相应连接映射为零，或直接算新模之间的普通 Hom。若原来的条件 1 不成立，仍可直接检验 \(\operatorname{Hom}_H(P',U')=0\)。

### 6.3 不同标号的合并与一项的分裂

保留 \(\operatorname{Hom}_H(P',U')=0\)，以及完整性或严格权重条件。即使新两组不是普通 semibrick，也有下列有限计算。对 \(P'\) 的列表进行操作，每步令生成的扭类不变。

* 遇到直和，拆成非零不可分解直和项，保留重数。
* 若不同位置有非零态射 \(V\to W\)，以其余核替代 \(W\)。若是满射，直接删除 \(W\)。因为像为 \(V\) 的商，\(W\) 是它与余核的扩张，故新旧列表生成同一个扭类。不同位置可以同构。
* 若某个不可分解项 \(V\) 有非零不可逆自同态 \(f\)，以 \(\operatorname{coker}f\) 替代 \(V\)。此时 \(f\) 幂零，按 \(f^j V\) 过滤，每个因子都是 \(V/fV\) 的商，所以仍生成同一个扭类。

对 \(U'\) 对偶地拆项、以核替代源、删除单射的源。每个非零映射操作严格降低总维数，在两次这种操作之间只有有限次拆项，必定终止。终止后的两组均为普通 semibrick。它们生成的扭类和扭自由类均未变，故 (3) 仍成立。事实上左边两个 Hom 同时消失恰表示对象属于 \(\mathcal T\cap\mathcal F\)。因此 §5 给出终止后总项数为 \(n\)，而且两侧分别是同一个心在两侧的全部单对象，最后的同构类集与操作次序无关。

设两侧合计有 \(d\) 次删除，拆为 \(b\) 个不可分解项时累计 \(b-1\)，总和为 \(c\)。压缩开始时每个原标号仍是一项，故
\[
                              |\mathcal S|-n=d-c .                     \tag{11}
\]
式 (11) 单独不能证明两数相同。它使得一些单向估计可以只检查一侧的行为。例如若 \(P'\) 已为普通 semibrick，且每个 \(U'_i\) 具有简单 socle，则对偶的所有非零核也有简单 socle，不会发生拆项，故 \(|\mathcal S|\ge n\)。只要求 \(U'_i\) 具有简单 socle，允许 \(P'_j\) 有任意顶。对偶地，若 \(U'\) 已是普通 semibrick 而各 \(P'_j\) 顶简单，也得到同一不等式。若能安排两边无删除，则得 \(|\mathcal S|\le n\)。这两个方向分别足以在普通稳定等价两端都满足相应条件时证明计数。

### 6.4 允许分组的一个必要条件

若 \(V_j=\mathbb S P_j\)，则 \(\operatorname{top}P_j\) 与 \(\operatorname{soc} V_j\) 同构。事实上 \(P_j=\nu^{-1}\Omega^{-1}V_j\)。取无投射项的 \(V_j\) 的内射包，其余核的顶与内射包的顶相同，因 \(V_j\) 嵌入根基。对内射包作用 \(\nu^{-1}\)，正好得到 \(\operatorname{soc}V_j\) 的投射盖。于是任何满足 \(\operatorname{Hom}_H(P',U')=0\) 的分组都要求两组在原系统中的 socle 支撑不相交。相反，这个条件保证 \(L=J\) 时的新跨组 Hom 为零，但压缩后只剩半单模，不能保证各项分开。

因此先在原标号与普通单模间按 socle 出现画二部图。只能按该图的连通分量分组。若图连通，只能整组放到一边。此时若新模成普通 semibrick，则由 (3) 和 §5 它们已经是该商的全部普通简单模。压缩保留整个顶或整个 socle，故这要求原系统每个 socle 都简单且标号互异。

**固定系统上的实际失败。** 取 \(C=kQ/J_Q^3\)，其中 \(Q\) 在每点有一环，另有 \(1\to2\to3\)。令 \(A=T(C)\)，\(\mathcal S=\{\Omega^{-1}S_i\}\)，这是由单模系共同移位得到的完整 SMS。平凡扩张的普通箭包括各原箭和每条长二路径的反向箭，因为 \(DC/(J(C)DC+DCJ(C))\) 对偶于被根基两侧消去的路径空间，后者由长二路径张成。此处 \(J(A)^3\ne0\)，例如环的平方乘其对偶元非零。因 \(A\) 对称，\(\operatorname{soc}(\Omega^{-1}S_i)\) 的组成由终点为 \(i\) 的入箭的起点给出，计重数。其支撑依次是 \(\{1,2,3\},\{1,2,3\},\{2,3\}\)。故图连通且无一项 socle 简单。由上段，任何共同商和任何分组都不能使压缩后的两组同时满足定理 3 的两个普通条件。该例只否定固定系统的这种压缩，作一次共同合冲后即回到单模组。

## 7. 保持 Nakayama 函子的分组给出反向判据

**定理 4。** 回到原来的两组 \(P,U\)，不先作 §6 的压缩。设它们各自由 \(\nu\) 置换，均无投射直和项，满足条件 1、2。则 \(\mathcal U\sqcup\mathbb S\mathcal P\) 是完整 SMS 当且仅当

* 对每个非零无投射项模 \(X\)，\(\operatorname{Hom}_A(P,X)\) 和 \(\operatorname{Hom}_A(X,U)\) 至少一个非零；
* (7) 对原来的 \(P,U\) 有解。

特别地，若起点为有限 weak SMS，则第一项自动成立，故 (7) 给出完整性的充要条件。满足 §4.2 或 §4.3 时就同时得到项数与生成性。对称代数上分组的 \(\nu\)-不变性自动成立。

必要性由 §§2–3。证明充分性时要回到整个 \(\operatorname{mod} A\)。

**补回投射模。** 设不可分解投射 \(Q\) 同时满足 \(\operatorname{Hom}_A(P,Q)=0=\operatorname{Hom}_A(Q,U)\)。因两组由 \(\nu\) 置换，\(\nu^{-1}Q\) 也同时满足。于是
\[
             \operatorname{rad}Q\in\mathcal F,\qquad
             (\nu^{-1}Q)/\operatorname{soc}(\nu^{-1}Q)\in\mathcal T
\]
其中先用 \(H=A/\operatorname{soc}A\) 的扭对。这两个模均无投射项。因 \(\operatorname{top}(\nu^{-1}Q)=\operatorname{soc}Q\)，且无简单投射，后一个模经顶到底有到前一个模的非零映射，违反扭对正交。因此检测在所有非零 \(A\)-模上成立，在 \(\operatorname{mod}A\) 中同样得到 (4)。普通商与子模的维数向量没有改变，故 (7) 仍适用。

**有界心在稳定范畴中的像。** 在 \(D^b(\operatorname{mod}A)\) 构造 §5 的心。该心是长度范畴，其所有单对象为 \(P_j,U_i[1]\)。由 [Koenig–Yang, Lemma 5.3 与 Theorem 6.1](https://arxiv.org/pdf/1203.5657)，有一个基本 silting 复形 \(D\in K^b(\operatorname{proj}A)\) 给出此 \(t\)-结构，心中对象正是满足
\[
                      \operatorname{Hom}(D,Y[q])=0\quad(q\ne0)
\]
的对象，而且非正部和非负部分别由 \(q>0\) 和 \(q<0\) 的消失刻画。因为两组及所给扭对由 \(\nu\) 保持，整个 \(t\)-结构也由 \(\nu\) 保持，故由对应的唯一性 \(\nu D\cong D\)。对完美复形逐项使用投射与内射的对偶，得
\[
          D_k\operatorname{Hom}(D,D[-q])\cong\operatorname{Hom}(D,\nu D[q])=0
                    \qquad(q>0).
\]
所以 \(D\) 也是 tilting，尤其它自己在心中。

任取普通 \(A\)-模 \(X\)。由通常的扭分解，\(X\) 是一个心中对象和另一个心中对象的 \([-1]\) 移位的扩张。因此 \(\operatorname{Hom}(D,X[q])\) 只在 \(q=0,1\) 可能非零。取 \(\operatorname{Hom}(D,X[1])\) 的一组基，移位得
\[
                     D^m[-1]\longrightarrow X\longrightarrow Y\longrightarrow D^m .
\]
在 \(q=1\) 处对 Hom 的作用满射，且 \(\operatorname{Hom}(D,D[q])=0\) 对所有 \(q\ne0\) 成立。长正合列给 \(Y\) 在心中。第一项为完美复形，故 \(Y\) 的稳定像恰为 \(X\)。

最后一句也可直接验证。对有界同调的上有界有限投射复形 \(R^\bullet\)，在远离同调的左端取
\[
                   \Sigma^l\operatorname{coker}(R^{-l-1}\to R^{-l})
                         \qquad(l\gg0)
\]
作为稳定像。相邻取值由投射短正合列给相同稳定对象，零伦映射在余核上经投射分解。映射锥的逐项分裂复形列在此处给余核的短正合列，因为两侧在相邻的足够负次数都正合。故三角在稳定范畴中给出三角，移位对应于 \(\Sigma\)，完美复形给零，普通模给自身。将 \(Y\) 在心中的有限组成列送过去，每个普通模都由 \(P_j,\Sigma U_i\) 的稳定像扩张生成。

这批像在稳定范畴中正交。组内及从 \(\Sigma U\) 到 \(P\) 的消失由普通 semibrick 和 Serre 对偶给出，因 \(\Sigma\mathbb S\mathcal P=\nu\mathcal P=\mathcal P\)。从 \(P\) 到 \(\Sigma U\) 的消失由心中不同单对象间 \(\operatorname{Hom}_{D^b(A)}(P,U[1])=0\) 给出。各项无投射项且为普通砖，稳定端环仍为 \(k\)。最后整体取 \(\Omega\)，得到原来的 \(\mathcal S\) 为完整 SMS。

**关于单侧匹配。** 若原系统完整，两组由 \(\nu\) 保持，只有条件 1，仍可在 \(\operatorname{mod} A\) 作出上述长度心。此时若仅 \(\mathcal U\) 是普通 semibrick，所有 \(U_i[1]\) 都是这个心中的单对象，另一侧不必先分类。若仅 \(\mathcal P\) 是普通 semibrick，则所有 \(P_j\) 是心中单对象。这给出一个在同一 tilting 心中同时匹配整组的充分条件。

## 8. 实际长短混合系统，不能由任何共同三角自等价变成全短系统

取整数 \(l\ge6\)，\(m=l+3\)。令 \(Q\) 在 \(1,\ldots,m\) 上有箭
\[
         a:1\to2,\qquad b:1\to3,\qquad c_1,c_2,c_3:1\to4,\qquad
                       4\to5\to\cdots\to m .
\]
令 \(C=kQ,\ A=T(C)=C\ltimes DC\)。这是连通基本对称代数，采用从起点向终点作用的右模约定。以下 \(C\)-模都沿 \(A\to C\) 膨胀。未列的顶点空间和箭作用均为零。

* \(P_2,P_3\) 分别为箭 \(a,b\) 上的一维到一维恒等表示，置 \(\mathcal P=\{P_2,P_3\}\)。
* \(V\) 在 \(1,2,3\) 各一维，两箭 \(a,b\) 均为恒等。\(W\) 在 \(1,4\) 分别为 \(k^3,k\)，三箭为三个坐标投影。置 \(\mathcal U=\{V,W,S_5,\ldots,S_m\}\)。

断言
\[
                     \mathcal S=\{\Omega P_2,\Omega P_3,V,W,S_5,\ldots,S_m\}
                                                                       \tag{12}
\]
为完整 SMS。两项 \(\Omega P_2,\Omega P_3\) 均恰有 \(l+1\) 层。没有任何三角自等价把 (12) 送成全短系统。

### 8.1 实际生成性

直接比较箭得 \(\mathcal P,\mathcal U\) 各自为普通 semibrick，且 \(\operatorname{Hom}(P,U)=0\)。例如 \(P_2\to V\) 的顶分量由 \(b\) 迫为零，\(P_2\to W\) 则由三个 \(c_i\) 迫为零。\(V,W\) 的端同态分别由一个标量决定，且二者之间的映射在顶上必为零。所有这些模都是无投射项的，因为 \(DC\) 消去它们且在每个不可分解投射上作用非零。

检验定理 4 的普通检测。若 \(X\ne0\) 无投射直和项且 \(\operatorname{Hom}(X,U)=0\)，因 \(\operatorname{soc}U\) 覆盖 \(2,\ldots,m\)，\(X\) 只能由点 1 生成。又
\[
                         e_1 A=e_1 C\oplus D(Ce_1)=e_1 C\oplus k s_1 ,
\]
其中 \(s_1\) 为 socle 生成元。所以 \(X\) 是若干份 \(e_1 C\) 的商，且 \(XDC=0\)。若 \(X_4\ne0\)，任意非零线性泛函 \(\phi_4:X_4\to k\) 连同 \(\phi_1=(\phi_4 X_{c_i})_{i=1}^3\) 给出非零 \(X\to W\)，矛盾。于是 \(X\) 只支撑于 \(1,2,3\)。若再有 \(\operatorname{Hom}(P,X)=0\)，则 \(X_a,X_b\) 都单，因为
\[
                 \operatorname{Hom}(P_2,X)=\ker X_b,\qquad
                 \operatorname{Hom}(P_3,X)=\ker X_a .
\]
此时取 \(X_1\) 上的非零线性泛函，沿两支单射分别延拓到 \(X_2,X_3\)，得到非零 \(X\to V\)，再次矛盾。

取 \(w=(3,-2,-2,-10,-1,\ldots,-1)\)。两个 \(P_i\) 的非零商的权只有 3 和 1，\(V\) 的非零子模若含顶则为全模，权为 \(-1\)，否则支撑于 \(2,3\)。\(W\) 的每个非零子模均含第 4 点的一维空间，权至多为 \(9-10=-1\)。其余单模的权均负。故 (7) 成立，由定理 4 得 (12)。

每个 \(\Omega P_i\) 是 \(e_1 A\to P_i\) 的核。核包含 \(c_1\) 及由它开始的长臂。取 \(c_1\) 开始直到 \(m\) 的极大路径 \(p\)，长为 \(l\)，则 \(p p^*=s_1\ne0\)。从 \(c_1\) 开始再乘 \(l\) 个根基元仍可非零。另一方面 \(J(A)^{l+2}=0\)，因为 \(J(A)=J(C)\oplus DC\)，两个 \(DC\) 因子已使乘积为零，只有一个时其余路径长度和至多为 \(l\)。核在 \(e_1 J(A)\) 中，所以其 Loewy 长度为 \(l+1\)。两核的 socle 都是 \(S_1\)，而 \(V,W\) 的顶都只含 \(S_1\)。故原系统分别只用顶或只用 socle 都不可能完美匹配。

### 8.2 全短系统在长臂上必须含有全部普通单模

记长臂顶点集为 \(D=\{4,\ldots,m\}\)，有 \(l\) 点。对所有 \(t\in D\)，有
\[
          \{z\in J(A)e_t:z J(A)^2=0\}\subseteq J(A)^2 e_t .             \tag{13}
\]
事实上平凡扩张的箭由原箭和每条极大路径的对偶给出，后者来自 \(DC/(J(C)DC+DCJ(C))\)。所有终点在 \(D\) 的箭均为原来的长臂箭，因为所有极大路径都从 1 出发。对任一这样的箭 \(\alpha\)，选一条含它的极大路径 \(p=u\alpha v\)，长为 \(l\)。取 \(v p^* u\in J(A)^l\)。将 \(z\) 乘此元并施以平凡扩张的对称化迹，所得恰为 \(\alpha\) 在线性部分的系数，因为对任意平行箭 \(\beta\) 有 \(p^*(u\beta v)=\delta_{\alpha\beta}\)，而 \(J(A)^2J(A)^l=0\)。这就证明了 (13)。

设 \(X,Y\) 是无投射项的短模。则每个经投射分解的 \(X\to Y\) 在所有 \(t\in D\) 的顶点空间上为零。只需经 \(A\) 分解，第一箭像在 \(J(A)\) 中且被 \(J(A)^2\) 消去，由 (13) 在 \(t\) 处落入 \(J(A)^2\)，再到 \(Y\) 为零。

在任一完整 SMS 中，每个 \(S_t\) 均出现在某项的顶及某项的 socle 中。否则一向的稳定 Hom 对所有项消失，沿三角和直和项延拓后会消去 \(S_t\) 的恒等映射。若该系统全短，取所述顶商和 socle 嵌入的复合。它在 \(t\) 处非零，故稳定非零。正交迫使两项相同，若该项非单，则这条经简单对象分解的稳定自映射不可逆，违反稳定砖性。因此全短完整 SMS 必含 \(S_4,\ldots,S_m\)。

### 8.3 用同一个稳定类的出现次数排除任意共同三角自等价

稳定 Grothendieck 群是 \(\mathbb Z^m\) 模去 \(A\) 的投射列，因为稳定三角来自短正合列且投射给零。这里 Cartan 矩阵是 \(C\) 的路径计数矩阵与其转置之和。长臂块是 \(I_l+\mathbf1\mathbf1^{\mathsf T}\)，各长臂点与点 1 的交叉系数均为 3，与 2、3 的均为零。任意两个长臂投射列之差即相应坐标向量之差。因此
\[
                             [S_4]=\cdots=[S_m].
\]
由 §8.2，全短完整 SMS 至少有 \(l\) 项具有同一个稳定类。

另一方面定义
\[
 \gamma:\mathbb Z^m\to\mathbb Z/(16l-2),\qquad
      \gamma=\big(2(l+1),-(l+1),-(l+1),-6,\ldots,-6\big).
\]
点 2、3 的投射列被它送到零，长臂列的值是 \(6(l+1)-6(l+1)=0\)，点 1 的列的值是 \(2(l+1)-18l=-(16l-2)\)。故 \(\gamma\) 降到稳定 Grothendieck 群。(12) 的值按给定顺序为
\[
                -(l+1),\quad -(l+1),\quad 0,\quad 6l,\quad
                          \underbrace{-6,\ldots,-6}_{l-1}.
\]
当 \(l\ge6\) 时四种值模 \(16l-2\) 互异，所以同一个稳定类至多出现 \(l-1\) 次。三角自等价诱导稳定 Grothendieck 群的自同构，保持等类的重数，且保持完整生成性。故没有任何三角自等价能使 (12) 全短。

本例因而也排除了先对整组做任意一次共同移位再用全短定理的办法。这里允许换元的范围是目标端的三角自等价，没有排除改换目标代数。

## 9. 仅有跨组消失时的端环界与暂停处

设 \(\mathcal S\) 完整，两组各由 \(\nu\) 置换，且 \(\operatorname{Hom}_A(P,U)=0\)。本节不要求组内为普通 semibrick，也不作商压缩。令
\[
 E=\operatorname{End}_A(P)\times\operatorname{End}_A(U),\qquad R=J(E).
\]
在各组内，将有任一方向非零普通 Hom 的不同标号连边，记所得两图的连通分量总数为 \(c\)，孤立标号各算一个。则
\[
             c\ \le\ n\ \le\ \dim_k\{a\in E:Ra=aR=0\}.                 \tag{13}
\]
特别地，若每组内不同标号间普通 Hom 全零，则 \(|\mathcal S|\le n\)。若还知道每项普通端环中被根基两侧消去的子空间均为一维，例如各项普通端环都是 Frobenius 局部代数，则 \(|\mathcal S|=n\)。此处没有推出 (1) 的整基结论。

**证明。** §3 给出 (7)，§7 补回投射模的论证只用跨组消失、检测与 \(\nu\) 不变性，故可在整个 \(\operatorname{mod}A\) 上取 §5 的长度心 \(\mathcal B\)。令 \(W=P\oplus U[1]\)。因 \(\nu\) 置换第二组，\(\Omega P\) 的各项即 \(\mathbb S\mathcal P\) 的各项，故稳定正交给出
\[
 \operatorname{Hom}_{\mathcal B}(P,U[1])
   =\operatorname{Ext}^1_A(P,U)
   \cong\underline{\operatorname{Hom}}_A(\Omega P,U)=0 .
\]
反向由负次数消失，故 \(\operatorname{End}_{\mathcal B}(W)=E\)。在稳定范畴中 \(P\) 与 \(\Sigma U\) 的各项合起来正好是 \(\Sigma\mathcal S\)。这个完整系统从两个方向检测非零对象，因为任一方向的 Hom 消失均沿扩张、有限直和与直和项保持。

断言心中每个单对象 \(C\) 都同时是某项的商和某项的子对象。依 §5 只须分两种情形。

* 若 \(C=X\in\mathcal T\)，则检测给出非零 \(P_j\to X\)，在心中为满射，取通常 \(H^0\) 也为满射。因此 \(X\) 非投射，否则该普通满射分裂。预合成心中满射给出 \(\operatorname{Hom}_{\mathcal B}(X,U[1])=0\)，即 \(\underline{\operatorname{Hom}}_A(X,\Sigma U)=0\)。于是存在非零稳定态射 \(X\to P_l\)，其普通代表在心中为单射。
* 若 \(C=Y[1]\)，\(Y\in\mathcal F\)，则检测给出心中单射 \(Y[1]\to U_i[1]\)，取通常 \(H^{-1}\) 也为单射。因 \(A\) 自入射，\(Y\) 非投射。后合成该单射给出 \(\operatorname{Hom}_{\mathcal B}(P,Y[1])=0\)，即 \(\underline{\operatorname{Hom}}_A(P,\Sigma Y)=0\)。于是有非零稳定态射 \(\Sigma U_h\to\Sigma Y\)，移回后的普通代表给出心中满射 \(U_h[1]\to Y[1]\)。

对任一 \(C\)，经 \(C\) 的上述满射和单射任取一对，复合总非零。故所有能以 \(C\) 为商或子对象的标号同属一个连通分量。每项在长度心中都有单商，故心的 \(n\) 个单对象的同构类满射到这些分量，得到左界。

再对每个 \(C\) 取非零 \(p_C:W\to C\) 与 \(i_C:C\to W\)，使 \(p_C R=0=R i_C\)。这是在两个非零 Hom 空间中各取一个被幂零理想 \(R\) 消去的非零向量。于是 \(i_Cp_C\ne0\) 且被 \(R\) 两侧消去。对两两不同构的 \(C\)，这些复合线性无关，因为各 \(i_C(C)\) 是两两不同构的简单子对象，在 \(W\) 中的和为直和。这就给出右界。若普通端环为 Frobenius 局部代数，其左、右 socle 均为一维，且各自为双边理想，由根基幂零性两者相同。故所述取等情形成立。

**尚待证明。** 普通根基态射可以连接不同标号，且一个标号可以给出多个不同的心中单商。(13) 未证明各连通分量内标号数与所分配的单对象数相等，也未证明 §6.3 中删除与拆项的总贡献相消。对有限 weak SMS，§4 的严格权重在一般情形下仍缺存在性证明。故本文没有解决任意完整 SMS 或有限 weak SMS 的一般计数问题。后续若恢复，可先检验同一分量内由简单商、简单子对象给出的复合能否控制该分量中的标号数。

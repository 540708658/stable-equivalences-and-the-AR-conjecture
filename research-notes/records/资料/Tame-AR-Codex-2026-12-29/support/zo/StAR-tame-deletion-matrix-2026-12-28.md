# 删任意周期点时保留方向的平移箭不丢失

项目 2，2026 年 12 月 28 日。新研究稿，待独立复核。用右模。$A$ 为代数闭域上的有限维基本 tame 自入射代数，已去表示有限的独立块。$O$ 为 Nakayama 稳定的周期普通单模子集，$D=eAe$ 为非空余角。沿用[角上测试复核](StAR-tame-corner-tests-audit-2026-12-28.md)的记号，$J\subseteq\mathscr H_D$ 对应原方向 $\mathscr H_A$。角的保留方向在每支普通箭上按 $R(-)=(-)e$ 计算。$F,I,K$ 分别为诱导、余诱导、中间延拓。$K$ 在以下公式表示该函子，求值核另用文字说明。$d_\Lambda^A$ 指在方向子集 $\Lambda$ 上取全部联合像的底域维数。

## 1　直接比较平移箭

取 $D$ 模 $X,Y$，先取无投射项代表，$\Lambda\subseteq\mathscr H_A$ 对应 $\Lambda'\subseteq J$。则
\[
 \boxed{\begin{aligned}
       d_\Lambda^A(KY,KX)&=d_{\Lambda'}^D(Y,X),\\
       d_\Lambda^A(KY,\tau_A KX)&=d_{\Lambda'}^D(Y,\tau_D X).
 \end{aligned}}                                                     \tag{1}
\]
因而原端 $K$ 像上的联合 Euler 差给出角端的相应联合 Euler 差。本节只用被删普通单模周期，不要求落在有界管，不要求 $R$ 保持投射或保持全部周期对象。第一式由 $K$ 全忠实及方向识别，亦可直接在普通 Hom 上用 $RK=1$。

为第二式，取普通短列
\[
                  0\to L_X\to FX\xrightarrow c KX\to0 .
\]
$L_X e=0$，故由外点单模滤过。于是 $L_X$ 的全部方向值均零，且其任意移位的方向值也为零。关键是
\[
                    H_A(L_X,KY)=0,
\]
因为 $KY$ 的底全在角内，普通 Hom 已零。用 Serre 对偶得 $H_A(KY,\Sigma_A\tau_A L_X)=0$。将三角整体平移后取 $H_A(KY,-)$，得到**满射**
\[
          H_A(KY,\tau_A FX)\longrightarrow H_A(KY,\tau_A KX).
\]
$\tau_A c$ 在各一般方向上均可逆，故这个满射在联合像上给同构。再用 $\tau_A F X\simeq I\tau_D X$，由 $\Omega_A F=K\Omega_D,\ \Omega_A K=I\Omega_D$ 及 Nakayama 相容得到。普通余诱导伴随
\[
    \operatorname{Hom}_A(KY,I\tau_D X)
                      \simeq \operatorname{Hom}_D(Y,\tau_D X)
\]
就是普通限制，故在上述方向求值的核商上给同构，得 (1)。没有声称整个普通伴随在除去投射后仍满忠实。若 $X$ 含角投射项，应先去掉它或检查 $K$ 所给代表；本文只用约化代表。此证明也独立核对了 tame [第 184 稿](../../tame/184-exact-compression.md) §3 的结论，且没有借用变换传送短列。

实际上用 $\mathbb S_A\Omega_A=\tau_A$ 和 Serre 对偶，$d^A_\Lambda(KY,\tau_A KX)$ 正好等于 $H_A(\Omega_A KX,KY)$ 中经相应一般管口分解的箭空间维数，这里使用的就是 $\Lambda$ 中的口，因为先评价 $KY\to\tau_A KX$ 的源。这把 (1) 同时解释为对实际一次扩张子空间的秩比较。此解释在 $KX,KY$ 无周期项时可直接用[管口评价稿](StAR-tame-tube-evaluation-2026-12-28.md) (1)；其他情形用一般处的 Serre 配对。

## 2　删点后的联合约束

以 $X_j$ 记 $A$ 的非周期普通单模。$Y_j=RX_j$ 仍为角内非周期普通单模，$K Y_j=X_j$。确实 $b^D(Y_j)|_J=b^A(X_j)$ 非零。以 $B$ 表示原端各方向在这些单模上的取值矩阵，$B'$ 表示角内新增方向在同批单模上的值。设
\[
       M_{jl}=d^A(X_l,\tau_A X_j),\qquad
       M^D_{jl}=d^D(Y_l,\tau_D Y_j),\qquad N=M^D-M .
\]
由 (1)，$N$ 逐项非负。它是旧方向联合核中被新增方向进一步检出的维数，不能用新增方向上未经限制的全部 $d$ 代替。由严格 Euler 差，$M^D$ 和 $M$ 均为定向有限型 Dynkin 森林，角内只能添边，不能反转旧边或添重边。

设 $\mu^A$ 是原平移率，$\mu^D_J$ 是角内保留方向的率，$\mu^D_{\rm new}$ 是新增方向的率，$D_v=\operatorname{diag}(v)$，$Q=2I-M-M^t$。对角内应用[双侧提升的矩阵界](StAR-tame-euler-slope-2026-12-28.md) (2) 得
\[
 \boxed{\quad
 Q-B^tD_{\mu^A}B\ \succeq\
      B^tD_{\mu_J^D-\mu^A}B
     +(B')^tD_{\mu^D_{\rm new}}B'+N+N^t .
 \quad}                                                            \tag{2}
\]
这里左减右半正定。右端两项斜率贡献半正定，由[删点比较](StAR-tame-signed-deletion-2026-12-28.md)及平移正性。$N+N^t$ 一般只在非负列上给非负值。特别若左端有一个严格正核向量，则必无新增边，每个保留方向平移率不变；若已删全部周期单模，角中各方向都在这批单模上非零，还强制无新增方向。

## 3　把实际被占用的管口计入

先删去 $O$ 中处在有界管的子集 $O_0$，再删余下项。前一步全部周期模限制仍周期，故第二步仍可用单调性。用[管位置稿](StAR-tame-tube-index-2026-12-28.md)及第 184 稿的单方向分离得
\[
      \mu^D_{J,i}-\mu^A_i\ \ge\
             \sum_{C:\ i(C)=i}\left(1/f_C^{O_0}-1/r_C\right),        \tag{3}
\]
只对有界管求和。$f_C^{O_0}$ 按两类区间去并集的剩余数计算。$O$ 为全部周期普通单模时，$f_C^{O_0}=r_C-z_C-z_{\mathbb S C}$。只删有界管标号则 (3) 为等号，且 $B'$ 与 $N$ 消失。

对任意非负列 $a$，(2)–(3) 给
\[
 \begin{aligned}
  a^t(Q-B^tD_{\mu^A}B)a
        &\ge \sum_C
       \frac{z_C+z_{\mathbb S C}}{r_C f_C}\,(Ba)_{i(C)}^2\\
        &\quad+\sum_{i\text{ 新}}\mu_i^D(B'a)_i^2+2a^tNa .
 \end{aligned}                                                     \tag{4}
\]
此处取全部周期单模，$f_C=f_C^{O_0}$。每条管仅计算一次，无需删点间无箭。可取 $a=\mathbf 1$，也可取每个旧树分量的一条正根。第一项系数逐项可相加，因而若有多条管同方向，其损失不能各用一份左端。它未对非有界管的每个标号给出统一的正代价，新增方向也未与这些标号一一对应。

以上为**普通一端内部**的结果，使用真实删点角。若两端普通加性稳定等价，可在实际两端分别执行并比较原端的检测函数；不能把两套删点角当成已知稳定等价，也没有为抽象 sms 构造角。全周期且整删时角为空，(2)–(4) 不给计数。


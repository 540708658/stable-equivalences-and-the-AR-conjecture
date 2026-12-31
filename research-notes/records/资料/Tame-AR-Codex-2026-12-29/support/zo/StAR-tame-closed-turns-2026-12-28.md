# 实际转弯全受约束时，从二正则角回到非二正则的平移平方

项目 2，2026 年 12 月 28 日。右模，代数闭域。接[实际转弯稿](StAR-tame-actual-turns-2026-12-28.md)和[轨道射线稿](StAR-tame-orbit-ray-2026-12-28.md)。目标在于判断去底赋度失败后，是否还会有任意多的外点留在原角外。下述结论是研究证明，待独立核验。

## 1　直接输入及结果

$D=eEe$ 是连通二入二出角，沿用[未活跃箭稿 §§1、6](StAR-tame-inactive-corner-2026-12-28.md)的直行基，$L_\gamma\ge3$，至少一个 $L_\gamma>3$。$\operatorname{soc}P_a=S_{\pi a}$，$g^{L_\gamma}\gamma=\sigma_0\gamma$，$g\gamma=\overline{f\gamma}$。直行满长字写为 $B_\gamma=b_\gamma Z_{s\gamma}$，$Z_a$ 为单底基，$A_\gamma$ 为少一步的直行字。活跃的转弯 $\gamma f\gamma=c_\gamma A_{\bar\gamma}$，$c_\gamma\ne0$，$f^3\gamma=\sigma_0\gamma$。活跃处先用无单底杂项的代表，末节说明如何使用。其余转弯称未活跃，积在单底里，假定均有 $f^2\gamma=\sigma_0\gamma$。活跃性沿 $f$ 恒定，因活跃处三步字非零。记
\[
 \theta_\gamma=\begin{cases} f^2\gamma & \gamma\text{ 活跃},\\ f\gamma&\gamma\text{ 未活跃}.\end{cases}
 \quad g\theta_\gamma=\sigma_0\bar\gamma,\qquad
 L_{\theta_\gamma}=L_{\bar\gamma}.
\]

$E$ 基本自入射，$e$ 为 $\pi$ 稳定顶点集，余点记 $O$。假定 $E/EeE=k^O$。对 $i\in O$，有一支未活跃的 $\gamma=\gamma_i$ 及
\[
 e_iEe=W_i\simeq w_iD,\qquad w_i=\gamma+\lambda_i A_{\bar\gamma},
 \qquad\gamma_{\pi i}=\sigma_0\gamma_i .
\]
要求全族 $h_D(W_i,W_j)=[i=j]$，其中 $h$ 为稳定 Hom 维数。以 $k_\gamma$ 记该箭的出现次数，活跃处为零。对未活跃箭要求
\[
 k_\gamma+k_{f\gamma}=2,\qquad
 \begin{cases}
  w_iw_j\ne0 & (k_\gamma,k_{f\gamma})=(1,1),\ \gamma_i=\gamma,\ \gamma_j=f\gamma,\\
  \lambda_i\ne\lambda_j & k_\gamma=2,\ \gamma_i=\gamma_j=\gamma,\ i\ne j .
 \end{cases}                                                       \tag{1}
\]
这些条件下，**$E$ 的所有单模均被 $\tau_E^2$ 固定**。这里 $E$ 可以有一入一出、三入或三出的点，$\pi$ 可以不固定顶点。证明不要求 $E$ tame，不推断所有对象同时有函子周期。特别，若 $E$ 无环箭、表示无限，则依轨道射线稿，$E$ 在任何 tame 自入射代数中都不能作为连通的真 Nakayama 稳定角。这一应用还可以允许环箭，见末节。

## 2　外点的四步、旧点的二次扩张

对 $i\in O$，$\gamma=\gamma_i$，$\theta=f\gamma$。置 $w'=\theta+\mu A_{g\gamma}$，取唯一的 $\mu$ 使 $w_iw'=0$。存在唯一性用 $\gamma A_{g\gamma}=B_\gamma\ne0$。模 $w_iD$ 长 $L_\gamma$，$w'D$ 长 $L_{\bar\gamma}$，合为 $\dim P_{t\gamma}^D$，因此 $\Omega_D W_i=w'D$。取只读单底的 Frobenius 泛函 $\ell$，自同构 $\sigma$。按实际转弯稿 §4 的直接配对，$\sigma(w_i)$ 模单底是下一标号 $w_{\pi i}$ 的非零倍。又 $\ell(w'\sigma(w_i))=0$，这个乘积在单底中，故 $w'w_{\pi i}=0$。同一长度核对得 $\Omega_D^2W_i=W_{\pi i}$。

由[取角恢复稿 §§5–6](StAR-tame-corner-extension-2026-12-28.md)，稳定正交给 $\operatorname{Ext}^2_E(S_i,S_j)=0$（$i,j\in O$）及
\[
 \Omega^2_E S_i=K(\Omega_D W_i),\qquad \Omega_E^4 S_i=S_{\pi^2 i},
 \qquad K(Y)=\operatorname{im}\{Y\otimes_D eE\to\operatorname{Hom}_D(Ee,Y)\}.
\]
$K(Y)$ 的底正好是 $Y$ 的底，标号在旧点。确实它没有外点子模，对旧点 $a$ 用到余诱导的伴随，像在 $K(Y)$ 中，因为该像由旧点生成。故
\[
 \dim\operatorname{Ext}^2_E(S_a,S_i)=h_E(S_a,\Omega_E^2 S_{\pi^{-2}i})
             =[a=\pi^{-1}t\gamma_i]\qquad (a\in e,\ i\in O).        \tag{2}
\]
第一步采用 $S_i$ 已证的四步公式。$K(\Omega_D W_{\pi^{-2}i})$ 无投射项，故其底可用稳定 Hom 读出。

取 $x_i:s\gamma\to i,\ y_i:i\to t\gamma$ 使 $x_i y_i=w_i$，$y_i$ 对应 $W_i$ 的生成元，左乘 $x_i$ 即嵌入。确有此选择，因为 $eEe_i=\operatorname{Hom}_D(W_i,D)$。又 $eEe_i=D x_i$，由内射性延拓即得。于是一次箭恰为所有 $x_i,y_i$，以及 $k_\gamma=0$ 的原箭 $\gamma$。旧点间的一次层由 $J_D/(J_D^2+eE(1-e)Ee)$ 读出，外点间无箭。


## 3　旧点复形的四个局部块

固定旧点 $a$，对每个出方向 $\gamma$，置 $\beta=\bar\gamma,\ \theta=\theta_\gamma$。用路径乘法次序写矩阵，投射右模箭即左乘矩阵。$X_\gamma$ 是 $k_\gamma=0$ 时的行 $(\gamma)$，否则为 $(x_i)_{\gamma_i=\gamma}$。$Y_\gamma$ 是 $k_\theta=0$ 时的列 $(\theta)^t$，否则为 $(y_j)^t_{\gamma_j=\theta}$。$Q_\gamma$ 取 $X_\gamma$ 各终点的投射，$R_\gamma$ 取 $Y_\gamma$ 各起点的投射。用 $Q,R$ 表示两方向的和。置
\[
                    V_\gamma=U_{g\gamma}(L_\gamma-2).
\]
以下给 $Q_\gamma$ 行、$R_\gamma$ 列的块 $U$，另给列 $l$ 和行 $r$，使 $X_\gamma l$ 为 $\gamma$ 加末前缀修正，$rY_\gamma$ 为 $\theta$ 加同型修正，且
\[
 X_\gamma U=(d/b_\beta) A_\beta r,\qquad
 U Y_\gamma=(d/b_\gamma) l A_{g\gamma},\qquad
 X_\gamma U Y_\gamma=d Z_a,\qquad d\ne0 .                          \tag{3}
\]
以下均取 $\ell(Z_a)=1$，$d=\ell(X_\gamma U Y_\gamma)$，$1$ 表示相应顶点。

* 活跃时 $U=f\gamma,\ l=r=1$。两次转弯公式及三步结合即给 (3)。
* $(1,1)$ 时 $U=y_i x_j,\ l=y_i,\ r=x_j$。$d=\ell(w_i w_j)\ne0$。第一式在右边接 $y_j$ 即可检验，因为 $y_j$ 生成 $W_j$，第二式在左边接单射 $x_i$。
* $(2,0)$ 时，令 $U=(y_1,-y_2)^t,\ r=1$，取
\[
       l=(p_1 y_1,p_2 y_2)^t,\qquad
       p_s=(-1)^{s+1}\ell(w_s\theta)/d .
\]
此处 $d=(\lambda_1-\lambda_2)b_\beta$，$p_1+p_2=1$。第一式为相减，第二式逐行左乘 $x_s$ 检验。
* $(0,2)$ 时，令 $U=(x_1,-x_2),\ l=1$，取
\[
       r=(p_1x_1,p_2x_2),\qquad
       p_s=(-1)^{s+1}\ell(\gamma w_s)/d .
\]
此处 $d=(\lambda_1-\lambda_2)b_\gamma$，$p_1+p_2=1$，因为 $\bar\theta=g\gamma$。逐列接 $y_s$ 后验证第一式，第二式为相减。

按下式取微分
\[
 P_{\pi a}\xrightarrow{D_3} R\xrightarrow{D_2} Q
           \xrightarrow{D_1} P_a,\qquad
 (D_1)_\gamma=X_\gamma,\quad (D_3)_\gamma=Y_\gamma,
\]
\[
   (D_2)_{\gamma\gamma}=U_\gamma/d_\gamma,\qquad
   (D_2)_{\beta\gamma}=-l_\beta V_\beta r_\gamma/b_\beta.             \tag{4}
\]
$X_\beta l_\beta V_\beta=A_\beta$，$V_\beta r_\gamma Y_\gamma=A_{g\beta}$，因为末前缀修正的唯一补箭与这里接入的直行箭不同。由 (3) 得两次复合为零。$D_1$ 的像是投射根基，$D_3$ 的核是投射单底，后者因两列已包括全部进入 $\pi a$ 的一次箭。各微分均为根基箭。


## 4　旧点限制上的秩，允许长度三

记 $M_\gamma=X_\gamma Q_\gamma e\subset P_a^D$。它含 $\gamma$ 支长度 $2$ 到 $L_\gamma$ 的直行字和一支 $\gamma$ 加末前缀的向量。仅在活跃或 $(2,0)$ 时，还多一支 $A_\beta$。这是全部，因为未活跃转弯至多给单底，活跃转弯给另一支末前缀。故 $M_\gamma\cap M_\beta$ 的基为 $Z_a$，按上述条件加入 $A_\beta$ 及对称的 $A_\gamma$。映射
\[
   \ker(D_1 e)\to M_\gamma\cap M_\beta,\qquad (u,v)\mapsto X_\gamma u
\]
满且核为两个逐支核的和。$D_2 e$ 在交上的像也是满的。由 (3) 可见活跃及 $(2,0)$ 列给出 $A_\beta$，且接 $\theta$ 给出 $Z_a$。其余类型在相应列接 $Y_\gamma$ 仍能给出 $Z_a$。

以下验证各 $\ker(X_\gamma|_{Q_\gamma e})$ 在单独一行上都由 $D_2 e$ 产生。为记录非零主项，省略整列非零系数。称 $\gamma$ 行以外的项为附项。

1. $(1,1)$ 的核为零。
2. $(0,2)$ 的核由 $\theta$ 支长度 $2$ 到 $L_\theta$ 和一支 $\theta+\mu A_{g\gamma}$ 构成，见 §2。取 $R_\gamma e=W_1\oplus W_2$，用 $x_s$ 嵌入作坐标。在第一件上输入任一长度至少二的 $\theta$ 支字，则 $U_\gamma$ 给该字，附项以 $l_\beta V_\beta$ 左乘该字，故仅长度二时可能有单底，且须 $l_\beta=1$。再输入 $(p_2 w_1,-p_1 w_2)$。主项首箭为 $\theta$，因 $p_1+p_2=1$，而 $r_\gamma$ 的像为 $A_{g\gamma}$ 的倍，被 $V_\beta$ 消去。故主项正是所需的补向量。
3. 活跃时记 $u=f\gamma$，核为 $u$ 支从长度二到 $L_u$ 的字。确实这些字全被 $\gamma$ 消去，且维数为 $L_u-1$，由 $\dim P_{t\gamma}^D=L_\gamma+L_u$ 计算。取 $R_\gamma e$ 中从 $gu$ 开始、长度 $j=1,\ldots,L_u-1$ 的直行字。主项即 $u$ 支长度 $j+1$。
4. $(2,0)$ 时以两件嵌入的坐标，核为两件 $\gamma$ 支长度二至 $L_\gamma$ 的反对角，维数 $L_\gamma-1$。此时记 $u=\gamma$。按第 3 项相同的 $gu$ 直行延长，主项正给这些向量。

对 3、4，$V_\beta$ 的正确后继为 $\theta_\gamma$，而 $gu$ 是另一支。所以附项仅在 $L_\beta=3,\ j=1$ 时可能非零。此时 $(g\beta)(gu)$ 为 $A_{f\beta}$ 的倍或单底的倍，因 $\overline{g\beta}=f\beta$。若 $l_\beta$ 由 $y_s$ 的倍组成，则 $\beta$ 未活跃，$w_s A_{f\beta}=0$，附项全零。否则 $\beta$ 是活跃或 $(0,2)$，正有第 3 或第 2 项的核可以使用。

逐行消去如下。所有需要的单底已由最长输入单独获得，因为满长至少三。第 2 项据此全部取得。第 3、4 项仅有指向活跃行的末前缀附项仍需处理。若由第 4 项指向活跃行，反向附项被 $l_\gamma$ 消去。若两行均活跃，产生的 $A_{f\beta}$ 用对方延长 $L_{f\beta}-2$ 步消掉，只有延长一步才有新干扰，同理反向看。唯一可能的互锁要求
\[
                 L_\gamma=L_\beta=L_{f\gamma}=L_{f\beta}=3 .
\]
这在混合情形也不可能。称满足这四个等式的点为短点。其邻点 $t\gamma$ 的两出箭 $g\gamma,f\gamma$ 已短。$f^2\gamma$ 在活跃时为 $\theta_\gamma$，否则为 $\sigma_0\gamma$，均短。又 $g^2\gamma=\theta_\beta$，故 $f(g\gamma)=\bar\theta_\beta$，活跃时为 $g(f\beta)$，否则为 $g\beta$，也短。对 $t\beta$ 同理。短点对出箭封闭，二入二出迫使对入箭也封闭，与连通及存在长箭矛盾。这个核对沿用 tame [第 100 稿 §4](../../tame/100-regular-no-depth.md)中的短支消元，加入了未活跃方向。

所以在 $Qe$ 处正合。还逐方向有
\[
            \dim Q_\gamma e-\dim R_\gamma e=L_\gamma-L_\beta.
\]
活跃时两端维数分别为 $L_\gamma+L_{f\gamma}$ 和 $L_\beta+L_{f\gamma}$。$(1,1)$ 时分别为 $L_\gamma,L_\beta$，$(2,0)$ 时为 $2L_\gamma,L_\gamma+L_\beta$，$(0,2)$ 时为 $L_\gamma+L_\beta,2L_\beta$。两方向相加为零。再用 $\dim P_a e=\dim P_{\pi a}e$ 及两端各一维的余核与核，即得在 $Re$ 也正合。


## 5　不能略去的外点同调

令 $N=\ker D_1$。已知 $Ne\subset\operatorname{im}D_2$。需在外点检查 $N$ 的顶，由 (2) 恰为 $Y$ 中外点的重数。每个这样的 $j$ 恰对应一列，设 $\gamma_j=\theta_\gamma$。在 $(0,2)$ 情形，该列在 $\gamma$ 行有一次箭 $x_j$ 的非零倍；$N\subset Q\operatorname{rad}E$，故不属 $N\operatorname{rad}E$。

在 $(1,1)$ 情形，一次箭检验不够，该列在 $\gamma$ 行为 $y_i x_j/d_\gamma\ne0$。因 $E/EeE$ 半单，$N(\operatorname{rad}E)e_j=NeEe_j$。任一 $z\in Ne$ 的这行坐标 $z_i$ 满足 $x_i z_i\in M_\gamma\cap M_\beta$，这里只能出现 $Z_a,A_\gamma$。两者均杀掉 $w_j$，因为 $A_\gamma$ 的补箭是 $\theta_\beta$，不同于 $\theta_\gamma$。于是 $x_i z_i x_j y_j=0$。由 $eEe_j=\operatorname{Hom}_D(W_j,D)$ 及 $y_j$ 的生成性可得 $x_i z_i x_j=0$。**此处左乘 $x_i$ 在外点位置可能有单底核。** 为判断 $z_i x_j$，应直接与该列比较。该列在左乘 $x_i$、右乘 $y_j$ 后为 $Z_a$，而整个 $NeEe_j$ 在该测试下为零，因 $Ee_j$ 的旧点部分由 $D x_j$ 生成，额外左因子可吸收到 $z$。所以该列仍给非零顶。每点只有这一列，(2) 保证无遗漏，得 $\operatorname{im}D_2=N$。

对另一端施加 $\operatorname{Hom}_E(-,E)$。因 $E$ 自入射且 $e$ 对 $\pi$ 封闭，反向复形在左旧点位置已正合，可用 Frobenius 配对将每个左旧点位置识别为原来相应右旧点位置的对偶。对偶复形的第一微分为进 $\pi a$ 的箭反向排列。其外点顶重数仍由 (2) 的左模版给出，或直接取 $\dim\operatorname{Ext}^2_E(S_i,S_{\pi a})=[s\gamma_i=a]$，由 $\Omega^2S_i=K(\Omega_DW_i)$ 的顶计算。实际列在原 $(2,0)$ 处为一次箭 $y_i$ 的非零倍，在 $(1,1)$ 处仍由 $x_i(-)y_j$ 检测到。后一检验的交空间按相反乘法计算，右边终止于 $\theta_\gamma$ 的直行支末前缀不能从左边接 $\gamma$，因 $\gamma\theta_\gamma$ 是转弯。所有条件均对称，特别 $D x_i$ 在右乘 $y_i$ 下识别为 $D w_i$，由生成性验证。故反向也在第一项正合，对偶回去即 $R$ 处正合。至此 (4) 给极小四步分解，$\Omega_E^4 S_a=S_{\pi^2 a}$，从而 $\tau_E^2 S_a=S_a$。

## 6　如何作为真角使用

取连通基本 tame 自入射 $A$，$D=eAe$ 为[实际转弯稿](StAR-tame-actual-turns-2026-12-28.md)的极大真角。活跃箭均在 $A$ 中保留，可依该稿 §4 在原代数中去其转弯的单底修正，保留同去底商及顶到底置换。以下对改后的代数论证。取 $\pi$ 稳定的实际外点子集 $O$ 满足 (1)，令 $E=(e+\sum_{i\in O}e_i)A(e+\sum_{i\in O}e_i)$。此时所需的正交与外点商半单自动成立。确实两个不同的参数不能给同构，稳定箭除同构外只可能由顶到底给出，且从 $W_j$ 到 $W_i$ 要求 $f\gamma_j=\sigma_0\gamma_i$，即 $\gamma_j=f\gamma_i$。此时 $w_i w_j\ne0$ 已经通过 $P_{t\gamma_i}^D$ 给出该箭，故它稳定为零，含 $i=j$ 的情形。由[有向外点稿](StAR-tame-directed-outside-2026-12-28.md)中外点商的稳定作用忠实，得所取外点商半单。

若未活跃的每一对 $\gamma,f\gamma$ 在 $E$ 中的两个旧端点 $s\gamma,t\gamma$ 至少有一个无环箭，则 **$E=A$**。先说明 $E$ 表示无限。$D$ 的分离图二正则，给无穷多两层模，诱导到 $E$ 后再限制为原模，故 $E$ 表示无限。由上文，每个所加点 $i$ 无环箭且与一无环箭旧点相邻，两点单模均由平移平方固定。依轨道射线稿 §§3–4，任何进一步的角外投射限制 $Z=e_j A(e+\sum_{i\in O}e_i)$ 的所有合痕与这些单模双向稳定正交。特别 $Z$ 的顶、底均无所加点，且无上述无环箭邻点。若 $Z\ne0$，顶在旧点，故 $Ze\ne0$，且 $Ze$ 的顶、底与 $Z$ 的顶、底相同。顶用 $Z=ZeE$，底对偶。可是 $Ze$ 必以某未活跃的 $\delta$ 为标号，顶为 $t\delta$，底为 $\pi s\delta$。由 (1) 有 $\delta$ 或 $f\delta$ 被选中，故相应的无环箭旧端点或其 $\pi$ 平移已经排除，矛盾。连通性给 $E=A$。这里没有假定所有外点均接触旧角。

**范围。** 得到的是平移平方对单模的限制以及进一步加点的不可能性。还未单由此推出任意 $E$ 的等数。没有选到 (1) 或两个旧端点都有环箭时，最后一步不能直接用。


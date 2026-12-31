# 高次去底核的直和项逐层嵌套，单个标号恰好读前层

接《StAR-partialsoc》。仍采用两个短箭点的高次输入和 $s\ge3,\ a=s+1$。用上标记录次数，写
\[
 Z_i^a=\Omega_B^a X_i,\quad W_v^a=\Omega_{A^{op}}^a Y_v^\vee,\qquad
 K^a_{i,J}=Z_i^a/\operatorname{soc}_J Z_i^a,\quad
 R^a_{v,I}=W_v^a/\operatorname{soc}_I W_v^a .
\]
$g$ 是 $B$ 上的短箭点，$h$ 是 $A$ 上的短箭点。$K^a_{*,J}$ 表全部源标号取和，第二处星号指全体底。$\operatorname{ind}$ 只取不重复的不可分解直和项同构类。假设删去 $g$ 的旧角 $B_0$ 与删去 $h$ 的旧角 $A_0$ 均无半单块，这在两点构造中成立。只在算式 (4) 中会用此条件。

## 1　从完整倾斜模得到包含

对所有非空 $I$，有
\[
       \operatorname{add}R^{a-1}_{*,I}
                 \subseteq\operatorname{add}R^a_{g,I}.                   \tag{1}
\]
交换到相反代数的逆向等价，得 $\operatorname{add}K^{a-1}_{*,J}\subseteq\operatorname{add}K^a_{h,J}$ 对任意非空 $J$ 成立。这里 $g$ 作为 $B$ 侧单模标号，$h$ 作为 $A$ 侧单模标号。

**证明。** 在《StAR-partialsoc》的完整倾斜模中取 $J=\{g\}$。每个 $K^a_{i,\{g\}}$ 都含全部 $T_v$ 为直和项。这是因为正次合痕嵌在 $P_{a-1}$ 的根基里。该覆盖的顶在 $g$ 有足够多分量，每个 $g$ 坐标到 $v$ 都有落在核内的纯新箭（按低秩顶基取覆盖）。这些箭在该核的顶中非零，左乘根基至多落在 $\operatorname{soc}_g P_{a-1}$。故只删 $g$ 的底就已产生这些单直和项。

于是对 $U=T_v$ 也可取
\[
             0\to U\to E(U)\to L(U)\to0,\qquad
             L(U)\in\operatorname{add}L_I,\quad L_i=\Sigma Z_i^a,
\]
以 $\operatorname{Ext}^1_{D_J}(L_i,U)$ 的全基作各分量。$h_U$ 是投射，$h_{E(U)}$ 可与前稿完整倾斜模合取仍为倾斜模。理由与《StAR-completion》§2 一样，$\operatorname{Ext}^1(h_L,h_{E(U)})=0$ 由连接满射给出，其余一次扩张用第一变量的正合列消去。故 $E(U)$ 的每个项均已在 $L_I$、保留的原投射与唯一的 $E_{\bar P_g}$ 内。这里用的是倾斜模的项数固定和 $h$ 全忠实。

每个 $Z_i^a\to T_v$ 杀掉底，所以前列也用了 $\operatorname{Ext}_B^1$ 的全基。特别 $E(U)$ 被整个 $\operatorname{soc} B$ 杀掉。施反变稳定等价
\[
                      \mathscr F_a=(-)^\vee\Sigma_A^a G ,
\]
它将 $Z_i^a$ 变为 $S_i^\vee$，$T_v$ 变为 $W_v^a$，$L_i$ 变为 $\Omega S_i^\vee$。取三角纤维得
\[
        \mathscr F_a E(T_v)=J_I W_v^a,\qquad
        \mathscr F_a E_{\bar P_g}=J_I W_g^{a+1}.                       \tag{2}
\]
对左侧及右侧的实际模都取无投射代表。右侧两种 $J_I$ 模取余合痕，按前稿 §1 分别为
\[
       \widehat{R^{a-1}_{v,I}}_I,\qquad
       \widehat{R^a_{g,I}}_I,\qquad
            \widehat M_I=P(M)/J_I\Omega M .
\]
这两种模无 $S_i^\vee$（$i\in I$）直和项，因为它们的 $I$ 部分底均在根基内。$\widehat{(-)}_I$ 在这些项的并集上保持不可分解且反映同构，故得到 (1)。

## 2　只删短箭点的独立计算

对每个非空 $I$ 有
\[
      \#K^a_{I,\{g\}}=m-1+\#K^{a-1}_{I,*}.                             \tag{3}
\]
从而前一节的包含是等号。这里给出直接分解，未假定另一端的项数。

$D_g=B/\operatorname{soc}_g B$，$e=1-g$，$B_0=eBe$。在 $D_g$ 上从 $Z_i^{a-1}$ 模去**整个底**。因整个底在根基内，投射覆盖源不变。底包含向 $D_g$ 覆盖有提升，它的每一坐标由上一轮核中的纯新箭乘配对箭得到。用于提升的配对箭从 $g$ 出发，故在 $D_g g$ 中已被根基杀掉。这给出实际同构
\[
             \Omega_{D_g} K^{a-1}_{i,*}
                    \simeq K^a_{i,\{g\}}\oplus\operatorname{soc}Z_i^{a-1}.
\]
$K^{a-1}_{i,*}$ 被全部新箭杀掉，其不可分解项只有 $T_g$ 和补零的 $B_0$ 模 $U$。这些 $U$ 均无 $B_0$ 投射项，因为被 $\operatorname{soc}B_0$ 杀掉。$T_g$ 的 $D_g$ 合痕为半单模。对旧项则
\[
          \Omega_{D_g} U=\Omega_B U
             =\operatorname{Hom}_{B_0}(eB,\Omega_{B_0}U).              \tag{4}
\]
第一式因旧投射未动，第二式沿旧极小覆盖取核即可。具体地，旧投射是旧角投射的余诱导，$U$ 在新点补零给中间扩张，余诱导左正合故取核得到 (4)。也可按坐标看，旧角是旧核，在 $g$ 处全部入 $g$ 的箭都在核内。余诱导全忠实，$\Omega_{B_0}$ 在非投射不可分解模之间双射。每个 (4) 都非单，因为新点和旧角均非零。故 (3) 左边的非单项恰是 (4) 的不同项数，等于旧全体去底项数减一。另有全部 $m$ 种单模，由第 1 节首段得出。这就证明 (3)。

## 3　两边的整组精确相等

在次数 $a$，由《StAR-partialsoc》(1) 和 (3)，
\[
       \#R^a_{g,I}=1+\#K^a_{I,\{g\}}-|I|
                        =m+\#K^{a-1}_{I,*}-|I| .
\]
当 $a\ge5$，在次数 $a-1$ 再用同一公式，最右边就是 $\#R^{a-1}_{*,I}$。与 (1) 合用，得
\[
 \boxed{\quad
       \operatorname{add}R^a_{g,I}=\operatorname{add}R^{a-1}_{*,I},
       \qquad
       \operatorname{add}K^a_{h,J}=\operatorname{add}K^{a-1}_{*,J}.
        \quad}                                                         \tag{5}
\]
第二个等号用了 $A^{op},B^{op}$ 上方向对换的等价。$I,J$ 可各自任选非空子集。注意 (5) 是加性闭包相等，不表示单项的重数相同。特别两层全体的共同项恰好是较早一层的全部项。

《StAR-completion》(10) 中的 $u_{A^{op}}(a+1)$ 因此等于 $c_{A^{op}}(a+1)$。两端逐阶新增的非单项种数也相同，这是单层差公式减去上一步所得。新增部分相同仍留下初值的 $2(n-m)$。取 $t$ 份直积后**再**做两点归约，次数 $a$ 每一侧全体模的单模种数已分别为 $tn+2,tm+2$（此处 $n,m$ 回指原输入）。(5) 表明单个标号下一次就含有上一层全部项，至少含另一端这一批单模种数对应的项，不能作为只付常数项的操作。

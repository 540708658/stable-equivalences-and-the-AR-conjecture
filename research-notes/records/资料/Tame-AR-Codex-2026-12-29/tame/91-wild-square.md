# 排除任意特征、任意置换及系数的平方零方向

2026 年 12 月 28 日。这里排除[第 89 稿 §4](89-normal-radical.md)中的全部第三类。用两次显式矩阵消元，不要求降到一个顶点，也不要求置换群阶可逆。证明对一个三次根基为零的商进行，不使用自入射性。局部情形可对照 [Ringel，The representation type of local algebras，(1.2)(c)](https://noah.nrw/ubbihs/download/pdf/5112016#page=2)。

## 1. 定理

设 $I$ 为非空有限集，$p,r$ 是其两个可交换置换，$k$ 为代数闭域。考虑箭图
\[
            X_i:i\to pi,\qquad Y_i:i\to pr i
\]
及关系
\[
       X_iY_{pi}=\lambda_i Y_i X_{pr i},\qquad
       Y_iY_{pr i}=0,\qquad\text{所有三步路径为零},                    \tag{1}
\]
其中 $\lambda_i\in k^\times$ 任意。路径按行走顺序写，用右模，向量空间中的矩阵按列向量左乘。

**定理。** 有此商的任何有限维代数都不 tame。具体地，令 $n=|I|$，对每个正整数 $a$，存在总维数 $36na$ 的一个矩阵族，至少有 $4na^2$ 个独立参数，每种模同构类在该族中的纤维维数至多 $2na^2$。因而不可能用有限多个至多 $36na$ 维的模族覆盖全部同构类。

特别，若 $A$ 满足第 89 稿前三层全满的假设，则该稿 §4 **只余第一、二类**。原因是其第三类的 $A/J^3$ 正好有 (1) 的呈示，前两层的基和二次乘法已确定，根基提升的三次修正全消失。

## 2. 三步链模与两次消元

置
\[
              s=p^{-1}r,\qquad t=p^{-1}r^2,\qquad
                        \mu_i=\lambda_{p^{-1}i}.
\]
在每个 $i$ 放一个相同向量空间 $V$ 作为从 $i$ 开始的链首 $V_i$，沿 $X$ 放连续两份副本。即第 $i$ 点的总空间是
\[
                    V_i\oplus V_{p^{-1}i}\oplus V_{p^{-2}i}.
\]
$X_i$ 把前两项恒等送到下一点的第二、三项，消去第三项。令
\[
        Y_i=\begin{pmatrix}0&0&0\\ N&0&0\\ Z_i&\mu_i N&0\end{pmatrix},
             \qquad V=W\oplus W,\qquad
                     N=\begin{pmatrix}0&0\\1&0\end{pmatrix}.
\]
这里 $Y_i$ 的靶为 $pr i$ 点的总空间，$Z_i$ 从 $V_i$ 映向 $V_{s i}$。由 $N^2=0$，关系 (1) 对任意 $Z_i$ 成立。

从一组 $Z$ 到另一组 $Z'$ 的同构必须与 $X$ 交换，逐点矩阵必为
\[
    \begin{pmatrix}
       g_i&0&0\\ f_i&g_{p^{-1}i}&0\\ h_i&f_{p^{-1}i}&g_{p^{-2}i}
    \end{pmatrix},\qquad g_i\text{ 可逆}.
\]
直接写出与 $Y$ 交换的条件，得
\[
       g_{ri}N=Ng_i,\qquad
          Z'_i g_i-g_{s i}Z_i=f_{ri}N-\mu_i N f_i .                 \tag{2}
\]
第一式解为
\[
               g_i=\begin{pmatrix}
                      A_i&0\\ B_i&A_{r^{-1}i}
                    \end{pmatrix},\qquad A_i\text{ 可逆}.
\]
现在只选下列子族
\[
             Z_i=\begin{pmatrix}0&M_i\\0&L_i\end{pmatrix}.
\]
在 (2) 第二式，右上块为零，而右下块加 $\mu_i$ 倍的下标 $r^{-1}i$ 左上块也为零。因此同构蕴涵
\[
 \begin{split}
        A_{s i} M_i&=M'_i A_{r^{-1}i},\\
        L'_i A_{r^{-1}i}
         &=A_{p^{-1}i} L_i+B_{s i}M_i-\mu_i M'_{r^{-1}i}B_{r^{-1}i}.
 \end{split}                                                         \tag{3}
\]
只用必要条件。把 $i=rj$，固定 $M_{rj}=D_j$，改记 $K_j=L_{rj}$，得
\[
 \begin{split}
                A_{tj}D_j&=D_j A_j,\\
                K'_j A_j&=A_{s j}K_j+B_{t j}D_j-\mu_{r j}D_{r^{-1}j}B_j .
 \end{split}                                                         \tag{4}
\]
要点在于首行的换基群已显著缩小，第二行还要除去全部 $B_j$ 的变化。下节逐一计算。

## 3. 第二行的对偶空间

把 $D_j:W_j\to W_{tj}$ 看作按 $t$ 行走的定向圈表示 $D$，所有 $W_j$ 都是 $W$。令 $E=\operatorname{End}(D)$。在 (4) 中 $A\in E^\times$。令
\[
 \mathcal V=\bigoplus_j\operatorname{Hom}_k(W_j,W_{s j})
            \Big/
      \left\{\left(B_{t j} D_j-\mu_{r j}D_{r^{-1}j}B_j\right)_j\right\}.
\]
这里 $B_j:W_j\to W_{r^{-1}j}$ 全部独立任意。因 $A$ 交换 $D$，右乘 $A_j^{-1}$ 使括号内的 $B_j$ 改成 $B_j A_j^{-1}$。故 (4) 表示 $K'$ 的商类在 $K$ 的 $E^\times$ 轨道内，群作用为
\[
                         K_j\longmapsto A_{s j}K_j A_j^{-1}.
\]

用 $\sum_j\operatorname{tr}(H_j K_j)$ 配对，其中 $H_j:W_{s j}\to W_j$。令每个 $B_j$ 的系数为零，得
\[
          D_{t^{-1}j}H_{t^{-1}j}=\mu_{r j}H_j D_{r^{-1}j}.
\]
令 $j=t l$，右边的 $D_{r^{-1}j}$ 即 $D_{s l}$。故
\[
           \mathcal V^\vee=\operatorname{Hom}(D^\sharp,D),\qquad
   (D^\sharp)_l=W_{s l},\qquad
                D^\sharp_l\text{ 的出箭为 }\mu_{r t l}D_{s l}.        \tag{5}
\]
对偶群作用是 $H_j\mapsto A_j H_j A_{s j}^{-1}$。这里 $\sharp$ 对表示先重标号再逐箭缩放，是范畴自等价，所有缩放数非零。

## 4. 选择两种长度

令 $U_{j,d}$ 是从 $j$ 出发的 $d$ 个基向量的链，按 $t$ 走，末端映零。取
\[
                     D=\bigoplus_{j\in I}
                           (U_{j,2}\oplus U_{j,4})^a .
\]
每点 $W_j$ 恰有维数 $6a$。$D^\sharp\simeq D$，因为链上的非零系数逐位置归一，且每个起点都有相同重数。选定同构后，(5) 识别为向量空间 $E$，作用为
\[
                       H\longmapsto A H \theta(A)^{-1}              \tag{6}
\]
其中 $\theta$ 为 $E$ 的代数自同构。记 $\mathfrak b=\operatorname{rad} E$。于是 $\mathfrak b,\mathfrak b^2$ 均受 (6) 保持，在 $\mathfrak b/\mathfrak b^2$ 上作用只经 $(E/\mathfrak b)^\times$。

为清楚起见直接计算
\[
           \dim E/\mathfrak b=2na^2,\qquad
                     \dim\mathfrak b/\mathfrak b^2\ge4na^2 .        \tag{7}
\]
一支链同态由首向量的像决定。若源长 $d$、靶长 $d'$，按靶位置 $b$ 从零起计，允许的位置满足 $b\ge\max(0,d'-d)$ 且该位置的点恰好是源起点。单位置同态沿余链同步走到零，复合时位置相加或复合为零。普通重复经过同一点时仍按位置逐一取基。

同长同起点的零位置同态，按重数取矩阵，给 $2n$ 个 $\operatorname{Mat}_a(k)$。其余同态形成幂零理想。确实其中零位置只可能从长四到长二，连续两次不能都零位置，足够长的复合必到位置四或以上而为零。故此理想恰为 $\mathfrak b$。对每个靶起点和每对副本，以下四种位置都不在根基平方内。

| 源长 | 靶长 | 靶位置 | 两支根基箭复合的最小可能位置 |
|---:|---:|---:|---:|
| 2 | 2 | 1 | 2 |
| 4 | 4 | 1 | 2 |
| 4 | 2 | 0 | 1 |
| 2 | 4 | 2 | 3 |

每一行的源起点由靶起点和位置唯一指定。下界由分别经长二、长四的链计算，复合为零也不影响。因此 (7) 成立。

## 5. 参数矛盾

在 $\mathcal V=E^\vee$ 的上述识别下，取消去 $\mathfrak b^2$ 的泛函。把它们限制到 $\mathfrak b/\mathfrak b^2$ 给满射。为此满射选择线性截面，再从 $\mathcal V$ 到全部 $K$ 矩阵选线性代表。这样得到一个维数至少 $4na^2$ 的仿射参数族，参数在 $\mathfrak b/\mathfrak b^2$ 上逐一不同。

若两个模同构，(2)–(6) 保证上述限制在同一对偶轨道内。由 (6)，其轨道维数至多 $2na^2$。即使剩余高层换基很大，也不会改变这个轨道界。总模维数为 $3n\cdot2\cdot6a=36na$。若代数 tame，所有同构类由有限多个维数至多 $36na$ 的参数族覆盖。像[第 34 稿 §1](34-tame-rank-growth.md)一样加入可逆交织矩阵并投影，固定一个同构类的参数纤维维数至多 $2na^2$，得到
\[
                         4na^2\le36na+2na^2 .
\]
取 $a>18$ 即矛盾。沿商映射膨胀不改变模同构，故同样排除任何有此商的 tame 代数。

本证明没有使用分次覆盖的表示型下降。它允许 $p$ 或 $r$ 有固定点、两箭同端点、底域特征整除置换群阶。起决定作用的是未分次的 $Z_i$ 项。若仅保留从一层到紧邻一层的箭，(4) 第二行中的参数并不存在。

## 6. 独立矩阵检验

[程序](../checks/outputs/check_wild_square.py)直接生成原始 $X,Y$ 矩阵及交织同构，独立组装 (4) 中 $B$ 的线性算子与 (5) 的迹对偶算子，并核查它们互为转置、余维等于链端环维数。测试包含特征二、三、五、七，循环平移、两个循环的积、固定点和重箭，也包括每种链重数二的一组。每个域通过 39 组输入、163 个顶点检验，共 156 组输入、652 个顶点检验。程序只查公式和特定有限域算例，不代替参数维数证明。



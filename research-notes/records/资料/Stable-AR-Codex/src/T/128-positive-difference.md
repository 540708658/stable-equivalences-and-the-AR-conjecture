# 平移二差分的非负整分解与相对 Cartan 恒等式

2026 年 12 月 28 日。接[第 126](126-uniform-convexity.md)、[127](127-two-tails.md)稿。这里保留逐个标号的有界边界量。它不能直接从交错增长读出，特别在交错增长全零时仍可非零。

## 1　定义和结论

在同一个基本 tame 自入射代数上，$X$ 取任一稳定单模型系统中的一项，$Y$ 任意。令 $l$ 为第 127 稿的统一整数或任一正倍数，$\tau^l X=\Omega^{2l}X$。在稳定对象的直和分裂群中记
\[
        v_X=[\tau^l X]+[\tau^{-l}X]-2[X],\qquad
                              D_X(Y)=h(Y,v_X).
\]
第二变量在分裂群上线性延拓。$D_X(Y)\ge0$，且 $j\mapsto D_X(\Omega^jY)$ 为有限支撑序列。

**定理。** 有唯一非负整数函数 $k_X(Y)$ 满足
\[
               \boxed{\quad D_X(Y)=k_X(Y)+k_X(\Omega Y).\quad}          \tag{1}
\]
它在 $Y$ 上直和可加，由普通加性稳定范畴的 Hom 维数及平移、合痕对象类决定。若任一变量平移周期，则 $k_X(Y)=0$。若 $Y$ 也是标号，允许来自另一套系统，则
\[
                             k_X(Y)=k_Y(\nu^{-1} X).                   \tag{2}
\]

任取系统 $\mathcal Z=(Z_i)$，$d_\mathcal Z,C_\mathcal Z,p_\mathcal Z$ 是[第 24 稿](24-nakayama-positivity.md)的相对组成列、投射 Cartan 阵及相对过投射秩函数。写 $k_X(\mathcal Z)=(k_X(Z_i))_i$。有
\[
 \boxed{\begin{aligned}
   d_\mathcal Z(v_X) &= C_\mathcal Z^t k_X(\mathcal Z),\\
   p_\mathcal Z(Y,v_X) &=d_\mathcal Z(Y)^t k_X(\mathcal Z)-k_X(Y).
 \end{aligned}}                                                       \tag{3}
\]
这比只说分裂关系在三角 $K_0$ 中消失更精确。右边是非负整列指定的实际内射组成和，不允许任取一个带符号的原像。第一式特别说明每一坐标 $d_\mathcal Z(\tau^{nl} X)_i$ 是双向凸整数序列。

## 2　在一次等差位置分解

按第 127 稿 §4，取 $a$ 足够大使 $x(\tau^a v_X)=0$。写 $v=\tau^a v_X$，其中各项为约化代表的形式差。此时 $d_A(v)=0$。更有
\[
               \dim\operatorname{Hom}_A(U,v)\ge0,\qquad
                                p_A(U,v)\le0                         \tag{4}
\]
对每个固定约化 $U$ 成立。事实上 $x$ 等差给出同一个投射盖与同一个根基上的两套表示箭。中间对象的两份直和给开轨道，另两项之和在其闭包内，见第 126 稿 §2。在满射开集取商基后，普通 Hom 维数上半连续，过投射秩下半连续，后者因为是从固定投射盖到内射包所诱导的矩阵秩。即得 (4)。只用了表示箭空间中的开轨道，未假定两份直和是普通模簇的开轨道。

令
\[
                              k_X(Y)=-p_A(\tau^aY,v).
\]
这非负。由向投射盖延拓的恒等式
\[
       p_A(\Omega U,v)=t_A(U)^t d_A(v)-p_A(U,v)-h(U,v)
\]
立即得 (1)。并有 $k_X(\Omega Y)=\dim\operatorname{Hom}_A(\tau^a Y,v)$，这里用普通 Hom 维数的形式差。由于 $D_X(\Omega^j Y)$ 在两个尾部均为零，任何非负解在相应位置只能为零，两解相减是交替常数列，必为零。这证明唯一性和所用 $a$ 无关，也可逐点从左端的零递推。直和可加性随之成立。

平移周期对象的 Hom 沿相应平移既凸又周期，故恒定，两项均零。若两个变量均为标号，Serre 对偶给
\[
 D_X(Y)=h(\tau^lY+\tau^{-l}Y-2Y,\mathbb S X)
               =D_Y(\mathbb S^{-1}X).
\]
记号 $h$ 中的加减仍指分裂群。$k$ 对两变量同时施行同一个 $\Omega$ 或 $\nu$ 不变，直接由唯一性可见。因此
\[
 k_Y(\nu^{-1}X)+k_{\Omega Y}(\nu^{-1}X)
    =k_Y(\nu^{-1}X)+k_Y(\mathbb S^{-1}X)=D_Y(\mathbb S^{-1}X).
\]
用 (1) 的唯一性得 (2)。

## 3　投射组成列的精确系数

令 $\mathcal Z'=\tau^a\mathcal Z$，保持指标顺序。相对组成列、顶底、相对 Cartan 均随此平移传递。相对过投射秩函数也传递，原因是它在标号上为零，在相对正合三角上的缺额由第 24 稿式 (2) 的稳定核决定，沿相对组成列即可唯一递推。对第 24 稿合并矩阵 $M$ 及 $\Phi$，有
\[
                    \Phi(v)=\binom0{-k_X(\mathcal Z)} .
\]
这里上半是 $d_A(v)=0$，下半由 §2 的定义。$M^{-1}$ 右下块为 $-C_{\mathcal Z'}^t$，所以 $M^{-1}\Phi(v)$ 的下半正是 (3) 第一式。又
\[
 p_{\mathcal Z'}(\tau^aY,v)
  =p_A(\tau^aY,v)-(M^{-1}\Phi(\tau^aY))^t\Phi(v)
  =-k_X(Y)+d_\mathcal Z(Y)^t k_X(\mathcal Z).
\]
得第二式。使用相对公式只在已知 tame 端上，未给任意系统附加普通代数实现。

## 4　向整条轨道求和

令
\[
       A(X,Y)=\sum_{j\in\mathbb Z}k_X(\Omega^jY).
\]
这是非负整数。若 $Y$ 也是标号，则 $A(X,Y)=A(Y,\nu^{-1}X)$。取 $H_j=h(\Omega^jY,X)$，$L=2l$。由 (1)
\[
          H_{j+L}+H_{j-L}-2H_j
                 =k_X(\Omega^jY)+k_X(\Omega^{j+1}Y).                 \tag{5}
\]
特别在任何固定的标号 $X$ 及任意 $Y$ 上，二差分的 Laurent 多项式被 $1+t$ 整除，商取适当的移位后逐项非负。只根据正负两尾有理化不能直接得此非负性。

以 $H_j$ 每个同余类的增长系数计算，有
\[
  2 A(X,Y)=\sum_{b=0}^{L-1}
  \left(\lim_{n\to\infty}\frac{H_{b+nL}}n+
        \lim_{n\to\infty}\frac{H_{b-nL}}n\right).                    \tag{6}
\]
这是对每个同余类沿相邻 $L$ 步相消，尾项不作忽略。取 $Y$ 或 $X$ 的 $\nu$ 轨道和后，若偶数、奇数两种 $H_{\pm(2n+i)}/n$ 的斜率分别记为 $\alpha_i^\pm$，则 (5) 交替相加给
\[
                        \alpha_0^++\alpha_0^-
                              =\alpha_1^++\alpha_1^- .               \tag{7}
\]
因此第 127 稿的两尾 Euler 均值在 $\nu$ 固定方向上相同。事实上正向是 $\alpha_1^+-\alpha_0^+$，负向是 $\alpha_0^--\alpha_1^-$。由 Serre 反向关系，$\gamma$ 在 $\nu$ 固定实空间上**已经对称**，无需第 78 稿另行对称化。这里没有推出正半定性。也没有把这一相同结论推广到未投影的所有特征空间。

## 5　两套系统同时使用的约束

对任意系统 $\mathcal Z$，记 $b^\pm_{\mathcal Z}(X)$ 为 $d_\mathcal Z(\tau^{\pm nl}X)/n$ 的极限。存在性由 (3) 的非负性、各 $k_X(\tau^{jl}Z_i)$ 有限支撑得出，因而两列是非负整列。有
\[
       b^+_{\mathcal Z}(X)+b^-_{\mathcal Z}(X)
                     = C_\mathcal Z^t
                         \sum_{j\in\mathbb Z} k_X(\tau^{jl}\mathcal Z). \tag{8}
\]
有限支撑也可直接由第 127 稿或 (1) 逐坐标检验。特别，对周期标号的行，右边的系数在**乘 Cartan 阵之前**逐项为零。对非周期 $X$，系数列不全为零，因为若两尾均恒定，则相对长度有界，对普通长度由有限扩张给出固定倍数上界，矛盾。故任意两套系统之间，每个非周期标号都能在另套某个非周期标号上检出正整数。将 (2) 用在这两个系统的全部平移上，可同时限制行列。这个结论还没有保证不同标号能选择不同的正位置。


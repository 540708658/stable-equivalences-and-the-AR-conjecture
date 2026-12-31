# 直接处理单底修正，得到原代数的扭转周期

2026 年 12 月 28 日。证明[第 94 稿](94-twisted-four.md)的结论在[第 93 稿](93-straight-turns.md)的原代数 $A$ 上成立。特征二也适用。与 [Weighted Surface Algebras，§9](https://arxiv.org/pdf/1703.02346#page=49) 中边界修正的处理不同，这里先把固定环的修正写成该环的多项式，使第三个双模微分无须另加项。

## 1. 消去不固定的转弯修正

假设所有 $c_\alpha\ne0$。沿用 $L_\alpha\ge4$，$f^3\alpha=g^{L_\alpha}\alpha=\sigma_0\alpha$，并写
\[
      \alpha\beta=c_\alpha A_{\bar\alpha}+z_\alpha Z_{s\alpha},
               \qquad \beta=f\alpha,\quad\gamma=f^2\alpha .
\]
若 $z_\alpha\ne0$，则 $t\beta=\pi(s\alpha)$，所以 $A_{g\alpha}$ 与 $\beta$ 端点相同，$\gamma$ 是环。又 $\alpha A_{g\alpha}=B_\alpha$。若 $\alpha$ 不是 $f$ 固定环，把 $\beta$ 改为
\[
                   \beta-(z_\alpha/b_\alpha) A_{g\alpha},
                        \qquad B_\alpha=b_\alpha Z_{s\alpha}.
\]
此修改使 $\alpha\beta$ 中相应修正消失。在下一转弯处 $A_{g\alpha}\gamma=0$，因为唯一可接箭为 $\sigma_0\alpha=f^3\alpha$，若等于 $f^2\alpha$ 则 $\alpha$ 为固定环。各修改可同时进行，两个末前缀相乘为零。任何至少三步的原字都不改变，因为末前缀被两侧一共至少两支根基箭消去。原来的一切真前缀及满长字中，长至少三的部分不变。基仍由相同位置的路径给出，因换箭不改一次层。

## 2. 固定环上的多项式

对 $f\alpha=\alpha$，有 $g\alpha=\bar\alpha$ 及 $g^{L_\alpha}\alpha=\alpha$，从而 $A_{\bar\alpha}\alpha=B_{\bar\alpha}$，$\alpha A_{\bar\alpha}=B_\alpha$。用 $\alpha^3$ 两侧结合，得 $B_\alpha=B_{\bar\alpha}$。令
\[
            t_\alpha=\frac{z_\alpha}{c_\alpha b_{\bar\alpha}},
        \qquad
            r_\alpha=\alpha^2-t_\alpha\alpha^3-c_\alpha A_{\bar\alpha}.
                                                                    \tag{1}
\]
因为 $\alpha^3=c_\alpha B_{\bar\alpha}$，新 $r_\alpha$ 在 $A$ 中为零。非固定箭仍用第 94 稿的 $r_\alpha$。不需要在特征二除以二。

取调整后各真前缀上为零、$Z_i$ 上为一的迹泛函 $\lambda$，此处只指 Frobenius 泛函，不预设对称。第 94 稿 (2) 对 $A$ 仍成立。唯一额外的非零测试可能是固定环 $\alpha$ 与自身的乘积，其两侧相同且 $b_\alpha/b_{g\alpha}=1$。所以 $\sigma(\alpha)=\alpha$ 在这些环上精确成立。全部三步字的计算不变。

## 3. 微分和秩检验

取第 94 稿 §2 的同样四项，按新 $r_\alpha$ 定义 $\partial_2$。$\partial_3$ 使用同一公式。固定环时，在自由路径代数中有
\[
            r_\alpha\alpha-\alpha r_\alpha
                       =c_\alpha B_\alpha-c_\alpha B_{\bar\alpha},
\]
因多项式部分与 $\alpha$ 交换。故三次微分复合为零的证明逐字成立。

在右单模张量后的 $\partial_2$，固定环列的第一分量现在是 $\alpha-t_\alpha\alpha^2$，第二分量仍是 $-c_\alpha U_{g\bar\alpha}(L_{\bar\alpha}-2)$。第一分量的首层没变。沿 $g\alpha$ 接非空直行后缀时，$\alpha^2 g\alpha=0$，因为 $\alpha^2$ 的非底部分为 $c_\alpha A_{\bar\alpha}$，唯一可接的是 $\alpha$。另接 $\alpha$ 时，第一分量变为 $\alpha^2-t_\alpha\alpha^3=c_\alpha A_{\bar\alpha}$。因此第 94 稿 §3 的全部独立向量仍然成立。最左微分没有改变，第四核的收缩计算仍用 (2) 的同一个比值。得到
\[
   \boxed{\quad \Omega^4_{A^e}A\simeq {}_1A_{\sigma^{-2}},
                  \quad \Omega^4\simeq\nu^{-2},
                  \quad \tau^2\simeq\operatorname{Id}.\quad}         \tag{2}
\]
这是原代数上的结论。因此无需把去底商同构提升为实际稳定等价。

## 4. 从两层乘法直接得到的一组等数结论

令 $A$ 为代数闭域上的基本连通 tame 自入射代数，二入二出且二次层满足[第 92 稿式 (1)](92-straight-lengths.md)。以下任一项足以使 $A$ 在普通加性稳定等价下保持非投射单模总数。

1. 第 93 稿消元后至少一个转弯在去底商为零。另包括该稿 §5 的总次数相等或可用正亏格赋度的情形。
2. 普通单模的 Nakayama 轨长相同，折叠箭数矩阵 $Q$ 满足 $\operatorname{rk}_{\mathbb F_2}(Q-Q^t)\ge10$。

第二项若未在第一项中解决，则所有转弯活跃，刚证的 (2) 使[第 69 稿](69-local-period.md)直接适用。二入二出时表示无限由第 87 稿的两层族也可见。没有对另一端假设等轨长、四周期、对称、二入二出或曲面型。特别地，第二项的**已知端也已无需预设周期**。这是以第 64–69 稿的正则化和覆盖计数为输入的研究推论，区别于 (2) 的独立代数证明。

## 5. 不需要预知哪一种二次乘法

**推论。** 若 $A$ 基本连通 tame 自入射，$n$ 个顶点，普通箭图二入二出，
\[
          \dim J^3/J^4=2n,\qquad
      \text{单模的 }\nu\text{ 轨长相同},\qquad
              \operatorname{rk}_{\mathbb F_2}(Q-Q^t)\ge10 ,
\]
则对任意加性稳定等价的自入射端有 $s(B)=s(A)$。这里 $Q$ 仍在标号轨道上折叠。只检验第三层总维数，无需已知箭基的乘法或四周期。

由[第 89 稿](89-normal-radical.md)和[第 91 稿](91-wild-square.md)，只可能有直行型和二阶矩阵块型。前者由 §4 解决。后者用[第 90 稿](90-matrix-blocks.md)。唯一可能保留高次参数时，每对点的组号 $a\in\mathbb Z/h$，顶到底置换把组号平移三，故顶点轨道数至多 $2\gcd(3,h)\le6$。这与折叠秩条件矛盾。因而该型也已等数。

未用等轨长和秩输入的情况更多。矩阵块型在 $h\nmid L-3$ 时直接等数。直行型只要一个转弯未活跃就已直接等数。两个断言在这些条件下均包含任意稳定单模型系统，且保留本代数内部的循环型。



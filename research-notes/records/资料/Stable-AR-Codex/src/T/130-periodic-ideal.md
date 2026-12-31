# 商掉周期对象理想以后仍有凸性，且两尾至少保留一半

2026 年 12 月 28 日。用[第 128 稿](128-positive-difference.md)的非负整分解检验[第 129 稿](129-corner-quotient.md)的扣除。两尾合计至少保留一半，只有其中一尾具有从真角返回原代数时的统一端环界，不能将两件事直接接成计数证明。

## 1　每个周期理想上的二阶差分

令 $D$ 为任意基本有限维 tame 自入射代数，$\mathcal T$ 为其稳定范畴。取对直和、直和项、$\Omega^{\pm1},\nu^{\pm1}$ 封闭的子范畴 $\mathcal G$，假设每个对象都有有限 $\tau$ 周期。允许 $\mathcal G$ 无限，不要求它在三角下封闭。记
\[
              \bar h(U,V)=\dim \mathcal T(U,V)/[\mathcal G](U,V).
\]
在真角的应用中可取 $\mathcal G=\operatorname{thick}(W)$，因为 $W$ 的合痕周期性和第 127 稿 §1 的厚闭包结论。

取任意标号 $X$、任意稳定对象 $Y$。用第 128 稿的 $l,v_X,k_X$，仍记 $\mathbb S=\Omega\nu$。有
\[
                 \boxed{\quad
     \bar h(Y,v_X)\ge k_X(\Omega Y),\qquad
     \bar h(v_X,Y)\ge k_X(\mathbb S^{-1}Y).\quad}                    \tag{1}
\]
形式差在直和分裂群上线性解释。特别，若 $Y$ 也周期，则两项恰为零。

证明。选第 128 稿 §2 的等差位置 $a$，令 $v=\tau^a v_X$，$Z=\tau^aY$。将 $\tau^{a+l}X\oplus \tau^{a-l}X$ 称作特殊位置，将两份 $\tau^a X$ 的直和称作开位置。二者的表示箭在同一不可约空间内，后者开轨道稠密。对任意 $G\in\mathcal G$，第 126 稿的凸性和 $G$ 周期给
\[
                     h(G,v)=h(v,G)=0 .
\]
普通 Hom 的两向维数在特殊位置只可能增加，过投射秩只可能减少，稳定维数相等迫使两者各自不变。对投射 $G$ 也成立，直接由 $d_D(v)=0$。

在特殊位置取从 $Z$ 到目标经 $\mathcal G$ 及投射分解的**普通**箭空间的一组基。只需要有限个中间对象，合成一个 $G_0$。由刚证的普通 Hom 维数相等，从 $G_0$ 到移动目标的普通箭空间在该位置附近为常秩，可用固定满秩子式延拓所需各箭。从 $Z$ 到 $G_0$ 的箭固定。复合在非空开集上线性独立，故开位置的分解箭空间维数至少与特殊位置相同。因此
\[
             \bar h(Z,v)\ge\dim\operatorname{Hom}_D(Z,v)
                                     =k_X(\Omega Y).
\]
反向同理，$\dim\operatorname{Hom}_D(v,Z)=k_X(\mathbb S^{-1}Y)$。最后一个等式也可由 $p_D(v,Z)=p_D(\nu^{-1}Z,v)$ 及 Serre 对偶代入第 128 稿式 (1) 直接计算。两边同时平移不改变理想商维数，证得 (1)。这里没有假定整个无限理想给出的秩函数在模簇上半连续。

## 2　两尾的精确不等式

令 $L=2l$，定义
\[
 H_j=h(Y,\Omega^jX),\quad B_j=\bar h(Y,\Omega^j X),\quad
 B'_j=\bar h(\Omega^jX,\mathbb S Y),\qquad K_j=k_X(\Omega^{-j}Y).
\]
写 $\Delta_L u_j=u_{j+L}+u_{j-L}-2u_j$。由 (1) 和第 128 稿，
\[
        \Delta_L H_j=K_j+K_{j-1},\qquad
             \Delta_L B_j\ge K_{j-1},\qquad \Delta_L B'_j\ge K_j .      \tag{2}
\]
三序列均在每一模 $L$ 同余类上凸，且 $0\le B_j,B'_j\le H_j=O(1+|j|)$，后一个普通上界由 Serre 对偶。凸整数序列在此界下两尾逐类最终仿射。定义
\[
          m^\pm(B)=\sum_{b=0}^{L-1}\lim_{n\to\infty}\frac{B_{b\pm nL}}n ,
          \qquad m(B)=m^+(B)+m^-(B).
\]
每个同余类分别相消，得
\[
 \boxed{\quad m(B)\ge\tfrac12 m(H),\qquad
               m(B')\ge\tfrac12 m(H),\qquad
                     \Delta_L(B+B'-H)\ge0 .\quad}                    \tag{3}
\]
无需假定理想商上有 Serre 对偶。事实上 $B$ 及 $B'$ 可能不同。若取普通单模和作 $X$，则 (3) 对各项相加后说明，任一非平移周期 $Y$ 必在某一尾留下线性增长。这是对固定 $Y$ 的结论，不假设 $Y$ 是开轨道模。单尾的步长系数在各同余类间未证明相同，故使用同余类和。

## 3　真角中的一侧斜率与端环界

取第 129 稿的 $\mathcal G$，$D=eAe$，$Y=Me$。对 $X$ 取角上普通单模和，$n_D$ 为角的非投射单模数。定义
\[
                  b_D(Y)=\frac{2}{L^2}m^+(B).
\]
这是非负、直和可加且合痕不变的量。合痕作用只是重排同余类及有限平移。若为正至少 $2/L^2$。第 129 稿式 (4) 及奇数步对偶应在这里按原方向使用，因为 $B_j=\bar h(\Sigma^j Y,X)$。在每个 $j=b+nL$ 上有
\[
         \lim_{n\to\infty} B_{b+nL}/n
                              \le L\sqrt{e_A(M)n_D}.
\]
从而
\[
                   \boxed{\quad b_D(Me)^2\le4 n_D e_A(M).\quad}        \tag{4}
\]
特别对任何普通加性等价的标号像或稳定正交砖族 $M_i$，
\[
      \sum_i b_D(M_i e)^2\le4n_D,\qquad
                  |\{i:b_D(M_i e)>0\}|\le n_D L^4.
\]
这部分上界不依赖标号在原代数上的普通维数。第 129 稿 §4 的 $B_t$ 使左侧单项恒零，而在未扣除的角增长中可达 $4t^2$。由 (3)，这些例子中剩余的另一尾仍正且可随 $t$ 无界，故不存在将 (4) 直接推广到两尾总和的统一端环界。

**消去周期端项。** 若 $L_0\to M_0\to N_0\to\Sigma L_0$ 中 $N_0$ 为平移周期对象，且 $N_0\in\mathcal G$，则 $b_D(L_0)=b_D(M_0)$，此处要求 $\mathcal G$ 厚。由第 129 稿 §2 的锥论证，商掉理想后从 $M_0$ 到 $L_0$ 的逆变 Hom 限制是单射。其余维至多 $h_D(\Omega N_0,\Omega^j X)$，因为原来的余核已有此界，投到商只会缩小。该数沿 $j$ 有界，因 $X$ 的 $\nu$ 轨道有限且 $N_0$ 平移周期。除以 $n$ 后得等式，旋转亦同。$b_D$ 在全部周期对象上为零，但一般还未证明其零集恰为 $\mathcal G$，也未证明任意三角上的次可加性。


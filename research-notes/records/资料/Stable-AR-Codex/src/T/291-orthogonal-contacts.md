# 一条正交单轨的全部一次接触与四步计数

接第 287、289、290 稿。仍以 $\mathcal O$ 为 $\Lambda$ 端在 $\mathcal H$ 中的普通单模轨，长度 $q$。记 $S_j$ 为该轨的普通单模，$W_j=e_j\Lambda e$，在包含它的角内管上记 $a_j,d_j$ 为其射线口和余射线口。若 $W_j$ 为口则二者都是 $W_j$。$\mathbb S_D$ 表角内 Serre 函子。$M_{S_j}$ 简记为 $S_j$。用第 282 稿
\[
                 A(P,T)=\phi(T,\Sigma P)=\phi(P,\tau T)
\]
记从 $T$ 到 $P$ 的一次箭数。$P_V$ 为第 289 稿与角内例外管口 $V$ 相配的秩一限制项。

**精确式。**
\[
       \boxed{\quad
       A(P_V,S_j)=[V=d_j],\qquad
       A(S_j,P_V)=[V=\mathbb S_D^{-1}a_{\nu j}].
       \quad}                                                       \tag{1}
\]
特别地，同一轨内的每个点向这张清单恰有一支出箭、恰有一支入箭。若 $W_j$ 为口，每件 $P_V$ 双向各有一支。若 $W_j$ 为准长二，清单按管分成两半，各件恰在一向有一支。

## 1　含重数的接触

令 $Y$ 为角内可见对象。由第 290 稿 (3) 取 $N=L$，及其对偶，
\[
\begin{split}
     \operatorname{Ext}^1_\Lambda(S_j,KY)&=(\operatorname{soc} U(Y))e_j,\\
     \operatorname{Ext}^1_\Lambda(KY,S_j)&=((\operatorname{top} L(Y))e_j)^* .
\end{split}
\]
后式亦可直接由 $0\to L(Y)\to FY\to KY\to0$ 得到，因为 $\operatorname{Hom}(FY,S_j)=\operatorname{Ext}^1(FY,S_j)=0$。由 (4) 的外点箭作用，右边分别是
\[
\begin{split}
    \ker\big(H_D(W_j,Y)\longrightarrow H_D(W_{gj},Y)\big),\\
    \ker\big(H_D(Y,W_{\nu j})\longrightarrow H_D(Y,W_{\nu g^{-1}j})\big).
\end{split}
\]
在 $W_j$ 为口时，根基箭几乎消失，两个线性映射为零。当准长为二，$W_{gj}\to W_j$ 分解为下降到 $a_j$ 再上升，另一边同理。口处 AR 三角在 $Y$ 的两向 Hom 下给短正合，因 $Y$ 没有 $\mathcal E$ 项且 $\mathcal E$ 对移位封闭。因此两核分别是
\[
               H_D(d_j,Y),\qquad
               H_D(Y,a_{\nu j})\simeq H_D(\mathbb S_D^{-1}a_{\nu j},Y)^* .
                                                                    \tag{2}
\]
特别第一处取余射线，第二处先取射线再施 Serre 逆。

## 2　在各个原始投影上分开

仅知 (2) 的总维数还不够。取第 289 稿同一批角内可见对象的和 $Y$ 命中全部所需口。$\operatorname{End}(M_{KY}|_{\mathcal H})$ 不用再除 $\Phi$，且由该稿 (6) 识别为各例外管限制的端环直积。两侧在 (2) 上作用相同。

具体地，先对逐次评价代数 $A_*^D(Y,Y)$ 验证。用代表 $f:Y\to T^mY$ 并用基准评价箭识别首尾。角内各 $\mathcal E$ 管对该评价箭取值可逆，$K$ 后各 $\mathcal H$ 测试也取值可逆。接触的两端分别是从 $\Omega S_j$ 出发和到 $\Sigma S_j$ 的稳定 Hom，都是 $\mathcal H$ 上的测试或其 Serre 对偶。以上外点核的识别对 $Kf$ 自然，故在 $A_*$ 上相同。再用第 236 稿有限阶分解取完备化。有限维测试连续，左边因它在一个可表上取值，右边因它只用口。故在全部完备端环上相同。取任一原始投影，角内口测试在相应的内射直和项恰一维，在别项为零，按第 289 稿的识别即得 (1)。没有从不同方向的秩向量独立性作推断。

## 3　四步中恰有 $4q$ 件

只在支撑于 $\mathcal H$ 的不可分解非可表项上记
\[
             c_i(P)=\sum_{S_j\in\mathcal O}\phi(\Sigma^iP,S_j).
\]
$\Sigma^{-2}=\tau\nu^{-1}$，$\tau^2$ 逐件固定 $S_j$，故 $c_{i+4}=c_i$。由 Serre 对偶，
\[
   (c_0,c_1,c_2,c_3)(P)
      =\big(\phi(P,\mathcal O),\phi(\mathcal O,P),
                           A(P,\mathcal O),A(\mathcal O,P)\big),
\]
此式的末项直接用 $\phi(\mathcal O,\Sigma^2 P)=\phi(\mathcal O,\tau P)$，在第一变量用 $\tau^2\mathcal O=\mathcal O$。这里 $\mathcal O$ 在加性函数中表示其直和。第 289 稿的 $\mathcal L_{\mathcal O}$ 正是前两项为零的集合。因此其中各件的四元组为
\[
 \begin{cases}
       (0,0,1,1),& W_j\text{ 为口},\\
       (0,0,1,0)\text{ 或 }(0,0,0,1),& W_j\text{ 为准长二}.
 \end{cases}
\]
令 $\mathcal P_{\mathcal O}=\bigcup_{i=0}^3\Sigma^i\mathcal L_{\mathcal O}$。这个有限集对 $\Sigma$ 稳定，且
\[
                       \boxed{|\mathcal P_{\mathcal O}|=4q.}          \tag{3}
\]
确实每连续四步中首两项为零的次数，分别为一和二。统计 $(P,i)$ 使 $\Sigma^iP\in\mathcal L_{\mathcal O}$，用第 289 稿 (3) 即得。这里不要求 $\Sigma^4$ 逐件恒等。

还有一项直接限制。由第 282 稿的匹配定理，$\mathcal L_{\mathcal O}$ 中两件间的 $A$ 箭，在 $W_j$ 为口时全零。在准长二时，任何这样的箭只能从已由 $\mathcal O$ 指入的半张清单指向已有箭到 $\mathcal O$ 的另一半。因为两侧各自只剩这一向没有被占用。尚未判定剩余箭是否全出现。

式 (3) 把 $2q$ 写成四步清单数的一半。它同时用了 $\mathcal O$ 的位置。对另一端未在此分量放标号的情形，还需比较其清单与这里的四步清单，不能直接把后者认作该分量内所有的秩一项。

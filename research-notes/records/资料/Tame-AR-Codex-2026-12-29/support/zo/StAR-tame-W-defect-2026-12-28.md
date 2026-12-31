# 用任一覆盖全部方向的清单计算同态缺额

项目 2，2026 年 12 月 28 日。独立研究证明，待复核。接[限制稿](StAR-tame-W-restriction-2026-12-28.md)、[完备稿](StAR-tame-W-completion-2026-12-28.md)与[重数稿](StAR-tame-W-split-2026-12-28.md)。在基本连通表示无限的 tame 自入射代数一端计算。取非空补全选管 $\mathcal U$，假定 $\mathcal W=\mathcal U^\perp\ne0$。无这两组直和项者称混合对象。$\mathcal P$ 为 $M_X=H(-,X)|_{\mathcal W}$ 在模掉经有限可表分解的商中取加性和幂等完备闭包。简写 $B(X,Y)=B(M_X,M_Y)$，也以 $X$ 表示它在 $\mathcal P$ 中的限制，$\tau$ 按原范畴的平移同时作用于测试和对象。所有有限维对偶记为 $D_k$。

## 1　结论

固定任意有限批混合对象的和 $G$，假设每个选管方向 $i$ 有 $b_i(G)>0$。例如任一实际系统去掉两类管项后即合适。置
\[
    R=B(G,G),\qquad L_X=B(G,X)\quad\text{为右 } R\text{ 模},\qquad
    C_G(X,Y)= B(X,Y)/[\operatorname{add}G](X,Y).
\]
这里过 $G$ 分解在 $\mathcal P$ 内计算。普通稳定 Hom 与函子限制的箭不混用。各 $C_G(X,Y)$ 有限维。对任意 $X,Y$ 有
\[
 \boxed{\quad
 0\longrightarrow B(X,Y)\longrightarrow\operatorname{Hom}_R(L_X,L_Y)
       \longrightarrow D_k C_G(\tau^{-1}Y,X)\longrightarrow0 .
 \quad}                                                             \tag{1}
\]
第一箭由后复合给出。下证末项的向量空间同构，计数只用维数，不另行要求改变清单后同构的自然性。**不需要清单在平移下封闭。**

若 $\operatorname{add}\tau G=\operatorname{add}G$ 在 $\mathcal P$ 成立，则模去经有限生成投射 $R$ 模分解后得到
\[
 \boxed{\quad
 \dim\underline{\operatorname{Hom}}_R(L_X,L_Y)
   =\dim C_G(X,Y)+\dim C_G(\tau^{-1}Y,X).
 \quad}                                                             \tag{2}
\]
因此 $L_X$ 是投射模当且仅当 $X\in\operatorname{add}G$ 于 $\mathcal P$。清单内未出现的每个不可分解限制项，在这个有限代数资料给出的模范畴中都必须留下非投射像。这里 $R$ 一般为完备的无穷维 $k$ 代数。

## 2　两种有限余维空间上的完美配对

对三角
\[
        P\xrightarrow i A\xrightarrow f X\longrightarrow\Sigma P,
                  \qquad P\in\mathcal W,\quad A,X\in\mathcal V ,
\]
写 $j:\Omega X\to P$ 为前一支箭。令
\[
  Q^+_f(Y)= B(A,Y)/ B(X,Y) f,\qquad
  Q^-_f(Y)= B(Y,X)/ f B(Y,A).
\]
在这些式子及下文的 $B$ 内用 $f$ 表示 $M_f$ 的类。由限制稿前后复合为单，余核有限维。还有配对
\[
                    Q^+_f(Y)\times Q^-_{\tau f}(Y)\to k.           \tag{3}
\]
取两支自然变换代表 $\beta:M_A\to M_Y,\ \gamma:M_Y\to M_{\tau X}$。按 Yoneda 和其 Serre 对偶，把
\[
             \beta M_i,\quad M_{\mathbb S j}\gamma
          \quad\text{看成}\quad u:P\to Y,\quad v:Y\to\mathbb S P .
\]
(3) 取 $\operatorname{tr}_P(vu)$。限制稿 (3) 的计算给第一空间
\[
 \{u:uj\in J(\Omega X,Y)\}/I(A,Y)i.
\]
对偶计算给第二空间
\[
 \{v:(\mathbb S i)v\in J(Y,\mathbb S A)\}/(\mathbb S j)I(Y,\tau X).
\]
也可直接验证第二式。$v$ 必杀掉 $M_{\mathbb S i}$ 后复合，反过来用左函子逐点对偶和内射延拓。具体地，$M_{\mathbb S P}$ 对偶成左可表 $H(P,-)|_{\mathcal W}$，$M_{\mathbb S j}$ 对偶的像为从此可表投出的子函子，所用核正是前一箭的像。有限可表分解的部分由 Yoneda 在双侧还原。由于 $(\mathbb S i)v$ 已经通过 $\mathcal W$，限制为零等价于它在 $J$。两式的分母各是对侧分子在 Serre 配对下的正交补，故 (3) 良定义且完美。

这个配对在 $Y$ 上对任意 $B$ 中的箭满足前后复合换位，并对原稳定范畴三角之间的交换方块满足
\[
 \langle\beta,(\tau r)\gamma\rangle_f
       =\langle\beta a,\gamma\rangle_z
 \quad\text{若}\quad
 \begin{matrix}
          A'&\xrightarrow{z}&X'\\
          \downarrow a&&\downarrow r\\
          A&\xrightarrow f&X
 \end{matrix}                                                       \tag{4}
\]
是实际交换方块且两纤维均在 $\mathcal W$。对于 (4)，补成三角间的箭，将纤维间的箭在 Serre 迹中换位即可。对于 $Y$ 上自然变换的换位，$P\to Y$ 的点值经 $M_Y\to M_{Y'}$ 作用，$Y'\to\mathbb S P$ 的对偶正是同一作用的转置，给出等式。后面不需要为任意函子箭硬造三角。

## 3　几项准备

**从两侧作比较。** 对任一混合 $X$，可补另一件混合 $X'$ 后找到一支上述 $f:A\to X\oplus X'$，使 $M_A\in\operatorname{add}M_G$ 且纤维在 $\mathcal W$。先取 $m$ 使 $b(X)\le m b(G)$，用[选管稿 §3](StAR-tame-orthogonal-tubes-2026-12-28.md)插值得 $X\to (G^m)_n$ 在一般方向全单，其锥去掉两部分直和项后给出 $b(X')=m b(G)-b(X)$。再取 $G^m\to (X\oplus X')_l$ 一般同构，纤维在 $\mathcal U\oplus\mathcal W$。可用对偶插值直接使靶为 $X\oplus X'$，源由 $G^m$ 经全基余评价得到。先走纤维在 $\mathcal U$ 内的一步，再走纤维在 $\mathcal W$ 内的一步，第一步在限制上同构。丢掉选管部分的说法见完备稿 §1 的八面体，此处相同。这样就得 $f$。反方向同理，可以要求 $X\oplus X'$ 为源，靶在 $\operatorname{add}G$ 或 $\operatorname{add}\tau G$ 中。$b(\tau G)=b(G)$。中途若有 $\mathcal W$ 项，它们在 $B$ 中为零。

前接 $f$ 单，说明 $B(X,Y)\to\operatorname{Hom}_R(L_X,L_Y)$ 单。另用源为 $X\oplus X'$、靶在 $\operatorname{add}G$ 的方向，$C_G(X,Y)$ 是一个有限维余核的直和项的商，因此有限维。每个 $L_X$ 有限生成，因为 $B(G\oplus X,G\oplus X)$ 右 Noether，右理想 $B(G,X)B(G\oplus X,G\oplus X)$ 有限生成，再右乘 $G$ 的幂等元即可。

**没有有限维子模。** 完备稿 §5 在 $R$ 内构造的 $w$ 在 $L_Y$ 上右乘仍是单，因它的各因子是具有 $\mathcal U\oplus\mathcal W$ 纤维的实际箭及限制同构的乘积。$L_Y w^l$ 逐点趋向零。若有限维子模非零，右乘单迫使在其上为满，与拓扑分离及有限维子空间离散矛盾。

**从源端逼近。** 对 $Z,X$ 混合，$B(Z,X)$ 中的元素可在任意规定的开子空间模意义下，由 $r' u^{-1}$ 实现。其中 $r':Z'\to X,\ u:Z'\to Z$ 为实际箭，$u$ 的纤维在 $\mathcal U$ 中。用完备稿 §3 的对偶即可。明确地，将自然变换逐点取对偶，得到左函子 $H(\mathbb S^{-1}X,-)|_{\mathcal W}\to H(\mathbb S^{-1}Z,-)|_{\mathcal W}$ 的箭。对相反范畴作全基评价并再作用 $\mathbb S$。相反稳定范畴来自对偶代数，所选管仍满足内部条件，因两向 Serre 配对换位，齐次管和射线经对偶相互对应。完备稿 §3 的稠密性只需重复口评价和消层，不用第 4 节的局部参数。

另外，对任意 $c:Z'\to P'$，$P'\in\mathcal W$，能取实际箭 $z:A'\to Z'$，纤维在 $\mathcal W$ 内，$M_{A'}\simeq M_{Z'}$，且 $cz=0$。先在源端作全基余评价 $q:A_0\to Z'$，再用[核平方稿 §§1、4](StAR-tame-invisible-factor-2026-12-28.md)的有界余维插值的对偶，取一般可逆的 $x:A_0\to Z'$ 使 $cx=0$，因 $h(A_0,P')=h(Z',P')$。把 $x$ 写为 $A_0\to A'\xrightarrow z Z'$，首支纤维在 $\mathcal U$，后支在 $\mathcal W$。因此 $cz=0$ 且 $M_{A'}\simeq M_{A_0}\simeq M_{Z'}$。此处 $M_{A'}$ 的同构来自 $A_0\to A'$ 和 $q$，并没有声称 $M_z$ 本身可逆。

## 4　靶在 $\operatorname{add}\tau G$ 时满

先取 $Z=G$ 或其直和，$Y=\tau Z$。对源补足 §3 的 $X'$ 后仍记为 $X$，于是有 $f:A\to X$，$A\in\operatorname{add}G$ 于 $\mathcal P$，纤维在 $\mathcal W$。任一 $\varphi\in\operatorname{Hom}_R(L_X,L_Y)$ 在 $\operatorname{add}G$ 上等价于自然变换 $B(-,X)\to B(-,Y)$，以投影和包含逐项检验即可。取
\[
                         \beta=\varphi_A(f)\in B(A,Y).
\]
为证 $\beta$ 经 $f$ 分解，按 (3) 只须对 $r:Z\to X$ 在 $B$ 中证明 $\langle\beta,\tau r\rangle_f=0$。$Q^-_{\tau f}(Y)$ 是有限维连续商，因为像闭且有限余维，$\tau$ 保持拓扑。故只需对 §3 的 $r=r'u^{-1}$ 检验。令 $\delta:X\to\Sigma P$ 为 $f$ 的余箭。取 §3 的 $z:A'\to Z'$ 使 $\delta r'z=0$。于是有一支**实际** $a:A'\to A$ 使 $f a=r' z$。$A',Z'$ 都在 $\operatorname{add}G$ 内计算，故
\[
        \beta a=\varphi_{A'}(f a)=\varphi_{Z'}(r') z
                         \quad\text{在 }B\text{ 中}.
\]
用 (4)，
\[
 \langle\beta,\tau r\rangle_f
    =\langle\beta a,(\tau u)^{-1}\rangle_z=0.
\]
因此 $\beta=h f$，$h\in B(X,Y)$。$\varphi-L_h$ 杀掉 $L_f$ 的像，余核有限维且 $L_Y$ 无非零有限维子模，故差零。对任意 $\operatorname{add}\tau G$ 的靶由取直和项得，源端去掉补项亦然。

## 5　任意靶的缺额

对 $Y$ 补件后取 $g:Y\to A'$，$M_{A'}\in\operatorname{add}\tau G$，纤维在 $\mathcal W$。由上节和 $L_g$ 单，所求缺额空间同构于
\[
    \ker\{ Q^-_g(X)\longrightarrow
                \operatorname{Hom}_R(L_X,Q^-_g(G))\}.
\]
确实一支 $X\to A'$ 的箭诱导的模同态经 $L_g$ 分解，当且仅当它与每支 $G\to X$ 复合后在 $Q^-_g(G)$ 中为零。用 (3) 对 $\tau^{-1}g$，以及变量 $X$ 上的换位，将这个核的对偶写成
\[
 Q^+_{\tau^{-1}g}(X)\big/
               B(G,X)Q^+_{\tau^{-1}g}(G)=C_G(\tau^{-1}Y,X).
\]
最后等号因为 $\tau^{-1}A'$ 已在 $\operatorname{add}G$。这先给出了对带补项的靶的结论。

下面单列去掉补项时的相容性，以免把和的维数等式直接用于直和项。若 $\varphi:L_X\to L_Y$，取其到 $L_{A'}$ 的复合在 §4 的唯一提升 $\beta$。对实际箭 $a:Y\to Y$ 取直和投影（也允许一般自箭）。缺额对 $a$ 的后作用，在右端对偶上正是前接 $\tau^{-1}a$。证明如下，直接用一次更大的比较三角，不要求 $g$ 的靶对 $a$ 有提升。

记 $b:Y\to A'$ 为 $ga$。由 §4，$\varphi$ 复合到 $L_{A'}$ 后沿 $b$ 计算的唯一提升记为 $\beta_b$。若对 $r:\tau^{-1}Y\to X$ 使用配对，则要验
\[
       \langle r,\beta_b\rangle_{\tau^{-1}g}
            =\langle r(\tau^{-1}a),\beta\rangle_{\tau^{-1}g}.       \tag{5}
\]
在此式中 $r$ 应按 $Q^+_{\tau^{-1}g}(X)$ 取类。写 $i:P\to Y$ 为 $g$ 的前一支箭。由 §3 最后一段的对偶，可取实际箭 $c:A'\to A''$，纤维在 $\mathcal W$ 内且 $M_{A''}\simeq M_{A'}$，使 $c g a i=0$。所以有实际箭 $b':A'\to A''$ 使 $b'g=cga$。$cg$ 的纤维也在 $\mathcal W$ 内，因 $\mathcal W$ 厚。由 §4 对靶 $A''$ 的唯一性，$b'\beta=c\beta_b$。分别用两张从 $g$ 到 $cg$ 的实际交换方块 $(a,b')$ 和 $(1,c)$ 的 $\tau^{-1}$ 平移，(4) 给
\[
 \langle r(\tau^{-1}a),\beta\rangle_{\tau^{-1}g}
  =\langle r,b'\beta\rangle_{\tau^{-1}(cg)}
  =\langle r,c\beta_b\rangle_{\tau^{-1}(cg)}
  =\langle r,\beta_b\rangle_{\tau^{-1}g}.
\]
用实际投影即得去掉补项后的 (1)。还可在两侧用同一次补件将若干 $Y$ 放在一起，验证同一批实际箭上的换位。结果仅依赖稳定范畴内的比较，不把 $R$ 模之间任意一支箭先验当成实际稳定箭。

## 6　投射模及计数

若 $\operatorname{add}\tau G=\operatorname{add}G$，则所有经有限生成投射 $R$ 模的因子化，都来自经 $\operatorname{add}G$ 的箭。首段到有限份 $R$ 的提升用 §4，末段由 Yoneda。反向显然。由 (1) 得 (2)。此外，若 $L_X$ 投射，(2) 对 $Y=X$ 给 $1_X$ 经 $G$ 分解。反向由定义。故
\[
           L_X\text{ 投射}\quad\Longleftrightarrow\quad
                          M_X\in\operatorname{add}M_G .
\]
若 $R$ 右遗传，所有 $L_X$ 均投射。事实上补件后取 $X\to A'$，$M_{A'}\in\operatorname{add}M_G$，由前述单性将 $L_X$ 嵌入有限生成投射。于是 $\mathcal P=\operatorname{add}M_G$。在这种情况下[重数稿 (3)](StAR-tame-W-split-2026-12-28.md)给出全局上界
\[
       2s(B)\ \le\ \operatorname{rk}K_U+
           \operatorname{rk}_{\mathbb Q}
               \langle (m_P(X))_{P\mid M_G}:X\in\mathcal T\rangle
       \ \le\ \operatorname{rk}K_U+\#\operatorname{ind}(\operatorname{add}M_G).
\]
第一步使用两套实际系统各自在同一个 $K_\epsilon$ 中的幺模嵌入。一般 $R$ 未知遗传，不能直接代入上界。对全部 (B) 管的选择，若使用 tame 第 182、185 稿的平移关系，则每件混合对象的限制的 $\tau$ 轨有限，因全基选管评价在限制上可逆。故可将任意覆盖方向的有限清单补成 $\tau$ 封闭的限制清单。没有把这一附加结论移到任意一批非 (B) 选管上。

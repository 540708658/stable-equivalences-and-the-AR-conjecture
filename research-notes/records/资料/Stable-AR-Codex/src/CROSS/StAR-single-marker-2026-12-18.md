# 保留单模数差的两次添点

2026 年 12 月 18 日。研究笔记，供复核。下文把项目 2 [StAR-hereditary §2](../P2/StAR-hereditary.md) 的极小分辨率判据、[StAR-silting §1](../P2/StAR-silting.md) 的预合成以及 [StAR-prescribe §§5、8](../P2/StAR-prescribe.md) 的匹配点构造合用。这里给出所需特例的证明。没有进行首创性判断。

## 1　可检验的范围

设 $k$ 为代数闭域，代数为有限维基本 $k$-代数，默认左模，$n(R)$ 为单模的同构类数，$D=\operatorname{Hom}_k(-,k)$。Morita 型稳定等价指两支张量函子，其双模各自在两侧投射，两个复合双模分别为正则双模加上投射双模。

**命题。** 设非零自入射代数 $A,B$ 均无半单直积因子，且有 Morita 型稳定等价。则有连通基本代数 $\Gamma_A,\Gamma_B$ 及其间的 Morita 型稳定等价，满足
$$
 n(\Gamma_A)=n(A)+2,\qquad n(\Gamma_B)=n(B)+2 .
$$
两端的每个单模都非投射。每端 $\Gamma$ 都有两个不同的本原顶点 $g,f$。可以选取实际等价的两支张量函子，使它们在普通模范畴中双向逐一匹配 $g,f$ 两个单模和 $f$ 的投射覆盖。另有如下性质。

1. 置 $e=1-f$。$e\Gamma e$ 连通自入射，$\Gamma/\Gamma e\Gamma=k$。除 $P_f=\Gamma f$ 外的所有不可分解投射都为内射。对右模亦然。
2. 记 $L_g$ 为顶点 $g$ 的左单模，$L_g^{\mathrm r}$ 为对应右单模。则
   $$
   f\Gamma f=k,\qquad \operatorname{rad}(\Gamma f)=L_g^{\oplus2},
   \qquad \operatorname{rad}(f\Gamma)=(L_g^{\mathrm r})^{\oplus2}.
   $$
   所以左右例外投射的 Loewy 长度均为二，根基中的单模与顶不同。
3. 有
   $$
   \operatorname{findim}\Gamma=\operatorname{Findim}\Gamma
    =\operatorname{findim}\Gamma^{op}=\operatorname{Findim}\Gamma^{op}=1 .
   $$
   大有限维数允许任意生成的模。事实上每一个左、右单模的投射维数都无限。

因此，若能对上述形状的两端证明 Morita 型稳定等价保持单模数，便解决无半单块自入射代数的 Morita 型计数问题。若再使用 12 月 16 日研究稿中从一般加性稳定等价到自入射 Morita 型的归约，才得到一般稳定 AR 的相应检验范围。以下证明不依赖后一归约。

## 2　先设两端已有一个匹配的单模

设 $C,D_0$ 为连通基本非半单自入射代数。设 $F:C\text{-mod}\to D_0\text{-mod}$、$G:D_0\text{-mod}\to C\text{-mod}$ 实现 Morita 型稳定等价，两个单模 $L,L'$ 满足
$$
 FL\simeq L',\qquad GL'\simeq L .
$$
这里要求普通模同构。另设两个单模对应的顶点均被各自的 Nakayama 置换固定。第 5 节给出从原输入获得这一情形的方法。

取 $(R,L_R)=(C,L)$ 或 $(D_0,L')$，记相应顶点为 $g$。构造小加性范畴 $\mathcal E_R$，对象为旧投射 $R$-模以及一个新对象 $W=L_R^{\oplus2}$ 的有限直和。指定直和分解为标号的一部分。旧投射参与的 Hom 是普通模同态，但规定
$$
                 \mathcal E_R(W,W)=k\,1_W .
$$
任何 $L_R\to P\to L_R$ 经过投射模 $P$ 的复合为零，否则 $L_R$ 是投射直和项。因此复合封闭。注意只给 $W$ 这整个对象一个标号。两个坐标投影都不是允许的自同态。

令
$$
       \Gamma(R)=\operatorname{End}_{\mathcal E_R}(R\oplus W)^{op}.
$$
记 $h_X=\mathcal E_R(-,X)$。左 $\Gamma(R)$-模可视为 $\mathcal E_R$ 上的逆变加性 $k$-线性函子。旧对象 $R$ 和新对象 $W$ 对应 $e,f$，$e\Gamma(R)e=R$，$e h_X=X$ 取底层旧模。每个旧不可分解投射的端环仍局部，$h_W$ 的端环为 $k$，取旧角排除新旧同构。故代数基本且恰添一点。新旧间有非零箭，故连通。

对旧投射 $P$，自然对偶
$$
 D\operatorname{Hom}_R(P,X)\simeq\operatorname{Hom}_R(X,\nu_R P),
 \qquad \nu_R P=D\operatorname{Hom}_R(P,R)
$$
在新对象上也适用。$\nu_R$ 置换旧投射，故所有旧可表函子都投射内射。$h_W$ 的根基在新点为零，在旧角为 $L_R^{\oplus2}$。右侧根基由 $\operatorname{Hom}_R(W,R)$ 给出，因 $g$ 被底置换固定，正是对应右单模的两份。于是两侧新投射均有非单的底，不能是不可分解内射。旧投射在旧角已有长度至少二，全部单模均非投射。

也可直接写乘法。在 $R$ 的 $g$ 点选单底基 $s_g\in gRg$。添 $a_i:g\to f$、$b_i:f\to g$，$i=1,2$，乘法先右后左。涉及新箭的根基乘积只有 $b_i a_j=\delta_{ij}s_g$ 可以非零，$a_i b_j=0$。这是包含旧角的乘法表，未声称旧箭在新代数的普通箭图中仍为箭。

## 3　为什么两侧的大小有限维数恰好为一

写 $\Gamma=\Gamma(R)$。取旧模的内射包 $W\hookrightarrow I_R(W)$。它给出单射 $h_W\hookrightarrow h_{I_R(W)}$，因为各分量是普通 Hom 的限制。此单射不分裂，否则取旧角后 $W$ 为旧投射。故余核投射维数恰一。

反设某个模的极小投射分辨率有限且长度至少二。将最后三项重编号为
$$
           0\longrightarrow P_2\xrightarrow{u}P_1\xrightarrow{v}P_0 .
$$
其中 $P_2\ne0$，在 $P_2,P_1$ 处正合。末项 $P_2$ 不能含旧可表项，否则单射在这个内射项上分裂，违反极小性。取一项的包含 $j:h_W\to P_2$ 和对应投影 $p:P_2\to h_W$。由于 $u$ 极小且 $\operatorname{End}(h_W)=k$，$uj$ 到 $P_1$ 的所有新可表项的分量都为零。

取 $t:W\to W$ 为两个坐标中第一个的投影再包含。$t$ 非标量。旧角箭 $(e u)(e j)t:W\to eP_1$ 只进入旧投射项，因此它是某支允许箭 $b:h_W\to P_1$ 的旧角。$e(vb)=0$，而取旧角在投射之间忠实，故 $vb=0$。由正合与 $h_W$ 投射得 $c:h_W\to P_2$ 使 $uc=b$。由于 $eu$ 单，必有 $ec=(ej)t$，于是 $e(pc)=t$。但 $pc$ 必为标量，矛盾。

上述论证包括任意生成的模。有限维代数上任意模有投射覆盖，投射模分解为有限生成不可分解投射的直和，从 $h_W$ 出发的箭只用有限项。右侧在对立代数上用 $D W$ 逐字应用，因 $D$ 将旧投射变成旧投射。故四个有限维数均为一。

若某个单模有有限投射维数，则其投射覆盖的非零根基必须是投射模。该根基不含旧投射项，因为旧项内射会导致分裂。新投射的底有两份单模，无法嵌入具有单底的任一旧投射。新投射自身的根基也不可能含整个新投射。因此每个单模投射维数无限，右侧亦同。

## 4　为什么得到真正的 Morita 型稳定等价

用 $FL=L'$、$GL'=L$ 的同构在两个坐标上作相同识别，并在旧投射上保留原函子。$F,G$ 于是限制为 $\mathcal E_C,\mathcal E_{D_0}$ 间的函子。设 $GF\simeq 1\oplus K_C$，$FG\simeq 1\oplus K_{D_0}$，其中 $K_R$ 是投射双模的张量函子。因 $GF L\simeq L$，$FG L'\simeq L'$，有 $K_R(L_R)=0$。原自然同构在 $W$ 上是同一个单模自同构的两份，故为标量。自然同构及其逆都仍是允许箭。

定义
$$
 \widehat F(H)=H\circ G,\qquad \widehat G(H')=H'\circ F ,
$$
其中 $H,H'$ 分别是两端的逆变函子。两函子逐点正合。以 $\Gamma=\Gamma(R)$ 表示任一端。两个复合分别在本端给出 $H\oplus(H\circ K_R)$。若 $K_R$ 中一项由双模 $Rp\otimes_k qR$ 给出，$p,q$ 是本原幂等元，则相应的余项在 $X$ 处为
$$
      H(Rp)\otimes_k D(qX)
       \simeq H(Rp)\otimes_k \operatorname{Hom}_R(X,D(qR)).
$$
$D(qR)$ 是旧投射，后一因子就是它的可表函子。第一因子是取旧顶点 $p$ 的值。故余项由形如 $h_{D(qR)}\otimes_k p\Gamma$ 的投射双模给出。

最后核对两支函子本身。任何一端的有限维投射模 $P$ 经复合后仍为投射。对以 $\widehat F P$ 为末项的任一短正合列，先施 $\widehat G$ 得分裂列，再施 $\widehat F$ 仍分裂。由复合含恒等自然直和项，原列为分裂列的直和项，因而分裂。故 $\widehat F$ 保投射，$\widehat G$ 同理。用正则模上的取值作双模，经自由展示即得张量表示。正合给出右投射，保投射给出左投射。第 4 节的自然分解在正则模上即为双模分解。两支函子也把集中在 $f$ 的单模互相送到对方，因为旧投射送到旧投射，整组 $W$ 送到对方的整组。

## 5　怎样先添一个真正匹配的点

这里复核项目 2 添点构造所需的最小情形。设原等价的一支为 $G_0=M\otimes_B-:B\text{-mod}\to A\text{-mod}$。左 $A$-模 $M$ 为投射生成元，因为 $G_0$ 与原逆向函子的复合在 $A$ 上含 $A$ 为直和项。置
$$
                    W_0=\operatorname{End}_A(M)^{op}.
$$
右 $B$ 作用给 $B\to W_0$。在 $\operatorname{Hom}_A(M,-)$ 的 Morita 等价下，$G_0$ 成为 $W_0\otimes_B-$，其右伴随成为限制。原右伴随 $\operatorname{Hom}_A(M,-)$ 取值在 $B$-模时正合且保投射，因为 $\operatorname{Hom}_A(M,A)\simeq DM$ 作左 $B$-模投射。这里用了基本自入射代数 $A$ 的左正则模同构于 $DA$。伴随因此下降到稳定范畴，单位和余单位在稳定范畴上为同构。

**双模分裂。** 有
$$
   {}_B W_0{}_B=B\oplus P,\qquad
   W_0\otimes_B W_0=W_0\oplus K_0
$$
分别以单位为第一项嵌入、以乘法为第一项投影。$P,K_0$ 分别为 $B^e,W_0^e$ 上的投射，其中 $R^e=R\otimes_k R^{op}$。

核对如下。对于右 $R$-投射的有限维 $R$-双模 $U$，若 $U\otimes_R T$ 对每个左单模 $T$ 均为投射，则 $U$ 为投射双模。取双模投射覆盖 $Q\to U$，核为 $N$。模去右根基后保持正合，且 $N/NJ_R$ 落在 $Q/QJ_R$ 的左根基里，因为 $J_{R^e}=J_R\otimes R^{op}+R\otimes J_R^{op}$。商模投射使核为直和项，只能为零，再由 Nakayama 引理得 $N=0$。此处 $J_R=\operatorname{rad}R$。应用到乘法的核，因乘法右分裂，在各单模上稳定可逆，故核为投射双模。

对于单位 $\eta:B\to W_0$，取双模单射 $i:B\hookrightarrow Q$，其中 $Q$ 为投射内射双模。$B^e$ 自入射，故这样的 $Q$ 存在。$(\eta,i)$ 的余核右投射，在各单模上张量后为投射，因为带投射补项的单射在稳定范畴可逆，其余核为零对象。由上一段余核是投射双模。于是存在双模箭 $a,b$ 使 $a\eta+bi=1_B$。$B$ 没有投射双模直和项，否则该非零块上每个单模都投射。故经 $Q$ 分解的 $bi$ 在双模端环根基中，$a\eta$ 可逆。得到 $\eta$ 的分裂性，再从 $W_0\oplus Q$ 的分解消去投射项，得 $P$ 投射。$W_0$ 两侧在 $B$ 上的投射性也可直接由 $W_0=\operatorname{Hom}_A(M,M)^{op}$ 作为向量空间及上述伴随、诱导保投射与正合得到。

**目标端添点。** 对 $B$ 各旧点 $i$，选 $\operatorname{soc}(Be_i)=ks_i$，$s_i$ 终点记为 $\sigma i$。添一个点 $g$、箭 $a_i:i\to g$、$b_i:g\to i$ 及 $s_g:g\to g$。保留旧角乘法，涉及新向量的根基乘积除
$$
            b_{\sigma i}a_i=s_i,\qquad a_i b_i=s_g
$$
外全为零。记所得代数 $S$，旧角幂等元记为 $d$，$dSd=B$。所有含新向量的根基三重积均为零，乘法结合。旧投射的单底仍为 $ks_i$，新投射的单底为 $ks_g$。因此正则模的底每种单模恰一次，嵌入它的内射包 $DS$ 后由维数相等得同构。故 $S$ 连通基本自入射，$g$ 被底置换固定。

**来源端添点。** 置
$$
                  S'=S\oplus(Sd\otimes_B P\otimes_B dS).
$$
$S$ 为子代数，两侧作用为外乘。记纯张量为 $[x,u,y]$。计算 $w=u(yx')v=w_B+w_P\in W_0=B\oplus P$，规定
$$
       [x,u,y][x',v,y']=x w_B y'+[x,w_P,y'] .
$$
张量平衡由 $B$-双模分解保证。两种三重积都计算 $W_0$ 中的 $u(yx')v(y'x'')z$ 后作同一分解，故结合。直接得到
$$
 dS'd=W_0,\quad S'd=Sd\otimes_B W_0,\quad dS'=W_0\otimes_B dS,
 \qquad S'/S'dS'=S/SdS=k .
$$

$S'd$ 和 $dS'$ 在外侧都是投射内射。确实 $Sd=\operatorname{Hom}_B(dS,B)$ 经乘法识别，可在旧角和 $g$ 角分别检验，后者用 $b_{\sigma i}a_i=s_i$。由 $W_0$ 左 $B$-投射，
$$
 \operatorname{Hom}_{W_0}(dS',W_0)
   =\operatorname{Hom}_B(dS,W_0)
   \simeq\operatorname{Hom}_B(dS,B)\otimes_B W_0=S'd .
$$
$W_0$ 自入射且取角正合，故左侧内射。右侧对称。这个同构还说明 $\operatorname{add} S'd=\operatorname{add}D(dS')$，因为 $W_0$ 的左正则模和 $DW_0$ 的加性闭包相同。

考察乘法 $\mu:S'\otimes_S S'\to S'$。有双模同构
$$
 \ker\mu\simeq S'd\otimes_{W_0}K_0\otimes_{W_0}dS'.
$$
从右向左的映射为 $x\otimes(\sum_i u_i\otimes v_i)\otimes y\mapsto\sum_i xu_i\otimes v_i y$。检验双射可将 $\ker\mu$ 按第二因子模 $S$ 识别为 $S'\otimes_S(S'/S)$，逆为 $x\otimes\bar y\mapsto x\otimes y-xy\otimes1$。同理 $K_0$ 经第二因子模 $B$ 识别为 $W_0\otimes_B P$，在此处取左 $W_0$ 右 $B$ 结构。用 $dS'=W_0\otimes_B dS$，两边均化为 $S'd\otimes_B P\otimes_B dS$，所写映射成为恒等。

因 $K_0$ 为投射双模，$\ker\mu$ 是有限份 $S'd\otimes_k dS'$ 的直和项，故为投射内射双模。于是乘法双模分裂。另 $S'/S$ 为投射 $S$-双模，$S'$ 在 $S$ 两侧都投射。限制与诱导遂给出 Morita 型稳定等价。

$S'$ 也是自入射的。写乘法双模截面在 $1$ 的值为 $\sum_i x_i\otimes y_i$。正则左模 $S'$ 以 $t\mapsto(x\mapsto xt)$ 嵌入 $\operatorname{Hom}_S(S',S')$，收缩为 $h\mapsto\sum_i x_i h(y_i)$。双模截面保证收缩左 $S'$-线性。后一个模为内射，因为限制正合，且 $S'$ 在 $S$ 上投射内射。

**计数、匹配与连通性。** $S'$ 的单模分成取 $d$ 非零的 $n(W_0)=n(A)$ 种，以及 $S'/S'dS'=k$ 给出的一种。前一对应可用 $S'd\otimes_{W_0}T\to\operatorname{Hom}_{W_0}(dS',T)$ 的像实现，$T$ 遍历 $W_0$ 的单模。后一单模记为 $L$。限制将它送到 $S$ 的新单模 $L'$，诱导将 $L'$ 送回 $L$，因为 $dL'=0$。旧投射与旧内射的加性闭包相同，故唯一新点被底置换固定。

若 $S'$ 有一个块不含 $L$，则该块上 $d$ 为满幂等元，取 $d$ 在该块上是 Morita 等价。于是 $dS'g$ 在相应 $W_0$ 块上为投射。另一方面，
$$
              dS'g=W_0\otimes_B dSg
                 \simeq W_0\otimes_B (B/J_B).
$$
这个模在 $W_0$ 每个块上均有非投射部分。否则诱导把每个 $B$-单模送到该块的投射模，再由正合性和组成列可知所有有限维模在该块上都只产生投射模，违反稳定稠密性。此处 $W_0$ 无半单块，因为它 Morita 等价于 $A$。故 $S'$ 连通。取 $C$ 为 $S'$ 的基本代数，$D_0=S$，普通 Morita 等价保留上述匹配。第 2–4 节遂适用，取 $\Gamma_A=\Gamma(C)$、$\Gamma_B=\Gamma(D_0)$，完成证明。

## 6　两个指定单模和例外投射均匹配

对第 5 节给出的实现，第二次添点后两个方向都把 $g$ 上的单模送到对方的 $g$ 单模。为说明这一点，先看第 4 节的 $\widehat F$。$g$ 单模在旧投射 $Y$ 上取值为 $\operatorname{Hom}_C(Y,L)$，在新对象上取值为零。预合成后在目标端的旧投射 $Y'$ 上取值为
$$
 \operatorname{Hom}_C(GY',L)\simeq \operatorname{Hom}_{D_0}(Y',FL)
      =\operatorname{Hom}_{D_0}(Y',L').
$$
这里 $G$ 为诱导，$F$ 为限制，已连同基本化的 Morita 等价一起记入。新点取值仍为零。

反方向用限制的右伴随。基本化之前，$\operatorname{Hom}_S(S',L')$ 是一维的，因为 $S'=S\oplus(Sd\otimes_B P\otimes_B dS)$ 的第二项到 $L'$ 无非零箭。它被 $d$ 杀掉，因为 $S'd=Sd\otimes_B W_0$ 到 $L'$ 的箭也全零，故该余诱导模正是 $L$。现在用同一取值计算即得 $\widehat G$ 的结论。

两支正合函子已将 $f,g$ 两个单模逐一匹配，因而 $P_f$ 的像有长度三，且满射到对方的 $f$ 单模。该像为投射，必含对方的 $P_f$ 为直和项。由长度相同即得同构。所以两边连同 $0\to L_g^{\oplus 2}\to P_f\to L_f\to 0$ 的各项都匹配。

## 7　结论的边界

以 $s$ 记非投射单模种数。构造给出的等式为
$$
        s(\Gamma_A)-s(\Gamma_B)=n(A)-n(B).
$$
第一次添点使两端有一个真正匹配的单模，第二次添点把两端同时放到左右大、小有限维数均为一的范围。它没有证明等号右边为零。原代数仍可由先取旧角再取旧角恢复到 Morita 等价。特别地，若原来 $A$ 为 local，则 $\Gamma_A$ 有三个单模，证明中并没有排除 $\Gamma_B$ 多于三个单模。

# 相对投射上的遗传商及两侧有限维数一

2026-12-18　拟遗传组。$R$ 自入射，$P$ 为全部单模之和，$M$ 为另一端单模的无投射像之和，来自三角稳定等价。两端均无半单块。写 $\mathcal T=\underline{R\text{-mod}}$，$\mathrm H$ 为稳定 Hom，$\mathbb S=\Omega\nu$。置四个整组对象
\[
       U_x=M,\quad U_z=\mathbb S^{-1}P,\quad
       U_w=P,\quad U_y=\mathbb S^{-1}M .
\]
均取无投射代表。各自的稳定自同态环为域的直积。假设在稳定范畴中
\[
         \operatorname{add} M\ne\operatorname{add} \Sigma P,\qquad
         \operatorname{add} P\ne\operatorname{add} \Sigma M .          \tag{1}
\]
允许有一部分公共项。若 (1) 任一不成立，则两组非同构不可分解项数已相等。

## 1　四个相对投射

令 $K$ 是两组平行箭 $x\to z,\ w\to y$ 的路径代数，箭空间分别为 $\mathrm H(U_z,U_x)$、$\mathrm H(U_y,U_w)$。由稳定 Serre 对偶这正是《StAR-twoflags》(7)。设 $E$ 是该稿 (3) 的范畴，即普通 $R$-模 $V$ 附带一个 $K$-子表示 $F\subseteq\Lambda(V)$，其中 $\Lambda(V)_j=\mathrm H(U_j,V)$，箭作用为预合成。以该稿 §5 的结构取短正合列。无须对 $V$ 作基本化。

令 $Q_j=(U_j,F_j)$，其中 $F_j$ 由本顶点的恒等箭生成。$F_j$ 正好是 $Kj$，因为后续平行箭线性无关且无更长的路。由 (6) 或定义
\[
              \operatorname{Hom}_E(Q_j,(V,F))/[R]
                       \simeq F(j).                                 \tag{2}
\]
$[R]$ 为经旧投射 $(R,0)$ 加性闭包分解的理想。特别地 $Q_j$ 不可分解，不同 $j$ 互不同构，因稳定端环为 $k$ 且没有旧投射项。

在五层的实现中 $E$ 有足够投射，全部投射为 $\operatorname{add}((R,0)\oplus\oplus Q_j)$。先对短正合列检查。$F_+\to F_+''$ 满由 $aW\to aW''$ 满给出。$F_-\to F_-''$ 满由右正合的 $dL$ 及中间位置正合给出。由 (2) 及经旧投射的箭都能提升得投射性。取 $F$ 的投射覆盖并由 (2) 选箭，再添旧投射使旧角满。$d$ 部分由旧角生成，$a$ 部分含 $a c$ 且在 $F_+$ 上满，故整个模满。其核不含 $a$ 底。为验证无 $d$ 顶，写该满射在旧角为 $V_0\twoheadrightarrow V$，核为 $V_1$。在 $dL(V_0)$ 中落入 $F_-(V,F)$ 的向量可先减去 $F_-(V_0,F_0)$ 中的提升，再由 $dL(V_1)$ 给出。故核的 $d$ 分量亦由其旧角生成。因而这是 $E$ 中的容许满射。

令
\[
                 \Gamma=\operatorname{End}_E((R,0)\oplus\oplus Q_j)^{op}.
\]
这也给出不经五层的直接定义。旧对象为 $R$ 的各不可分解投射，旧对象参与的箭取全部普通同态。新对象为四个带标号的 $U_j$，其间取普通同态中稳定像落在下列子空间者，
\[
              k\,1_j,\qquad
              \mathrm H(U_z,U_x),\quad \mathrm H(U_y,U_w),
\]
其余块稳定像为零。最后取该小加性范畴的端环对立。这里的同一个恒等作用在该整组的全部不可分解项。于是 $\Gamma/\Gamma e\Gamma=K$，其中 $e$ 标记旧投射。旧投射可表函子也是内射，因为对旧投射适用投射 Nakayama 对偶，故旧点给 $n(R)$ 个投射内射。

## 2　普通分解末端的一条检验

考虑更一般的有限标号 $U_j$，各自无投射直和项且非零，在其稳定 Hom 内同样指定含恒等的基本子范畴 $\mathcal K$。以稳定像落入 $\mathcal K$ 作为允许普通箭的条件，所得代数仍记 $\Gamma$。记 $\mathcal K(t,j)\subseteq\mathrm H(U_t,U_j)$，$\operatorname{rad}\mathcal K$ 是该标号范畴的根基。若对每个 $j$ 存在 $t$ 和
\[
    h\in\mathrm H(U_t,U_j)\setminus\mathcal K(t,j),\qquad
                 (\operatorname{rad}\mathcal K)(j,-)\,h=0,          \tag{3}
\]
则 $\operatorname{Findim}\Gamma\le1$，包括所有无限生成左模。

**证明。** 假如极小投射分解有最后三项
\[
                    0\longrightarrow P_2\xrightarrow{\partial}P_1
                         \xrightarrow{\partial'}P_0 ,
\]
在前两处正合，$P_2\ne0$。这里按末端重编号。有限维代数有任意模的投射覆盖，亦可先按顶选择基建立覆盖，因根基幂零，顶满即满。末项不含旧可表项，否则单射在此内射项上分裂，违反极小性。取其中一项 $Q_j$，用 (3) 的普通代表，得一支旧角箭
\[
                             U_t\to eP_2 .
\]
与 $e\partial$ 的复合在每个新位置经 $R$ 投射分解，因极小箭的稳定像必在 $\operatorname{rad}\mathcal K$ 中。旧位置自动允许。于是复合来自一支真正的 $\Gamma$-箭 $Q_t\to P_1$，这里可表函子也写作 $Q_j$。其像落在 $\ker\partial'$，因取角在投射之间忠实。由正合性得到 $Q_t\to P_2$ 的提升，而 $e\partial$ 单迫使这支提升在所选分量上给 $h$，违反 $h\notin\mathcal K(t,j)$。所有用到的列都是从有限生成对象出发，只有有限项非零。证毕。

右侧判据为箭向全反。可直接取对偶旧角及对偶标号。

## 3　四个标号的应用

在上述 $\Gamma$ 上有
\[
      \operatorname{findim}\Gamma=\operatorname{Findim}\Gamma
       =\operatorname{findim}\Gamma^{op}
       =\operatorname{Findim}\Gamma^{op}=1 .                         \tag{4}
\]
确实
\[
     \mathrm H(U_x,U_z)=\operatorname{Ext}^1_R(M,\nu^{-1}P)\ne0,
       \qquad
     \mathrm H(U_w,U_y)=\operatorname{Ext}^1_R(P,\nu^{-1}M)\ne0.
\]
对第一项，可以取 $M$ 的一个不可分解项 $M_j$ 不在 $\operatorname{add}\Sigma P$ 中。否则 $\Omega M$ 只含部分单模，稳定等价的弱生成性要求包含所有单模，因为遗漏的单模到它们全无稳定箭，违反 (1)。$M_j$ 非投射，故 $\operatorname{Ext}^1_R(M_j,\nu^{-1}P)\ne0$。取一支只用该源项的非零 $h:U_x\to U_z$。它在稳定范畴根基中，与任意 $U_z\to U_x$ 的两种稳定复合均为零，因落入相应半单稳定端环的根基。故 $j=z$ 时取此 $h$ 满足 (3)，右侧 $j=x$ 时也用此 $h$。$j=x$ 的左侧无出发的根基箭，取非零 $\mathrm H(P,M)$，这由单底给出，且不在允许块内。右侧 $j=z$ 没有进入的根基箭，取非零 $\mathrm H(U_z,U_y)=\mathrm H(P,M)$。

对第二项，选 $\nu^{-1}M$ 中一个项 $M_l$ 使 $\Sigma M_l$ 非单模。若不存在，则 $\Sigma M$ 为单模族，同样由弱生成性违反 (1)。$M_l$ 非内射，故 $\operatorname{Ext}^1_R(P,M_l)\ne0$。取只用这个靶项的箭，对 $j=y$ 的左侧和 $j=w$ 的右侧同理。其余两项用非零 $\mathrm H(M,P)$，得到全部上界。

为得下界，将任意新标号 $U_j$ 嵌入其旧角内射包，得到可表函子的单射，因普通 Hom 左正合。若分裂，取角后 $U_j$ 亦为投射，矛盾。余核投射维数一。反向用旧角投射覆盖完成同一论证。也可见四个新可表项均非内射。

## 4　计数问题中的覆盖与边界

若 (1) 失败，稳定等价或其逆的一次合痕已经将全部单模送到全部单模。因而所有可能具有非零计数差的输入都在 (4) 的范围内，且两端同时适用。特别地，对《StAR-five》的输出，部分新增像确为单模的余合痕，这不影响以上论证。只使用 §1 最后所给直接定义与 (4) 时不需满迹。

(4) 的判据只使用稳定子范畴内的若干非零箭，不给出 $n=m$。它排除的是试图在此辅助代数上用两步以上的有限投射分解制造更多相对标号。

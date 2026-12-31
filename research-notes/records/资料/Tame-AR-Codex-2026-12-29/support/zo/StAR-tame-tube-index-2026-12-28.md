# 删有界管标号时按管秩倒数精确计算权差

项目 2，2026 年 12 月 28 日。新研究证明，待独立复核。使用[平移关系稿](StAR-tame-translation-twists-2026-12-28.md)、[联合求值稿](StAR-tame-tube-evaluation-2026-12-28.md)、[周期删点稿](StAR-tame-signed-deletion-2026-12-28.md)的记号。$A$ 为代数闭域上基本连通表示无限的 tame 自入射代数。称满足 (B) 的管为有界管，即整层到每个固定平移周期模的稳定 Hom 维数有界。$N$ 下文作步数。无周期项的对象集合记 $\mathcal N$。一切下标涉及管时均在 $A$ 端。

## 1　结论

取任意 Nakayama 稳定的外点集 $O$，要求其中所有普通单模属于有界管。允许只删去这些单模的一部分，允许相邻删点间有箭和任意准长。令 $D=eAe$ 为非空余角，$R,F,I,K$ 为限制、诱导、余诱导、中间延拓。方向全保留。对有界管 $C$，秩 $r_C$，方向 $y(C)$。记
\[
 E_C(O)=\{U\text{ 在 }C\text{ 管口}:\exists V\in\mathcal N_D,\
                                    h_A(U,KV)>0\},\qquad
                          g_C=|E_C(O)|.
\]
则 $1\le g_C\le r_C$，且仅有限多管有 $g_C<r_C$。对每条合痕轨 $o$，
\[
 \boxed{\qquad
      \mu_o^D-\mu_o^A=
        \frac1{|o|}\sum_{C:\ y(C)\in o}
                       \left(\frac1{g_C}-\frac1{r_C}\right).
       \qquad}                                                       \tag{1}
\]
若 $O$ 为所有有界管上的普通单模，则
\[
       g_C=r_C-z_C-z_{\mathbb S C}=r_{C^\circ},\qquad
       \sum_C (r_C-g_C)=2|O| .                                       \tag{2}
\]
$z_C$ 为原端该管所含普通单模数，$C^\circ$ 是 tame [第 169 稿](../../tame/169-compress-tubes.md)中的压缩管。最后一个管秩识别才需要该稿的压缩定理。这样同一批位置一方面按每个标号占两个位置计数，另一方面按每个位置 $1/(g_C r_C)$ 计入有号平移率。不能先把各管的权视为相同。

**方向保留的核查。** 若 $P$ 属有界管，$RP$ 周期用 tame 第 165 稿 §4。若 $P$ 属其余周期管，整个合痕、平移轨道与 $O$ 双向正交。因此每项为 $K$ 的像，$\Omega_A K=I\Omega_D$ 使 $R$ 在此轨上逐步与合痕交换。于是 $RP$ 周期。原投射限制也周期。故角上测试幺半群同构，$b_A(X)=b_D(RX)$。$F,I,K$ 将无周期项对象送到无周期项对象，因为它们在普通模上保持不可分解且 $R$ 是左逆。这个论证是第 169 稿 §7 的保留部分，不需要删除全部有界管标号。

## 2　对一个一般的锥同时计算两个整数

对 $V,Z\in\mathcal N_A$ 写
\[
         \epsilon(Z,V)=d(Z,V)-d(V,\tau Z)
\]
其中 $d$ 是所有方向联合一般求值的像的 $k$ 维数。下列公式推广 tame [第 180 稿](../../tame/180-mouth-rotations.md)的管口计算。给三角
\[
       L\xrightarrow{\alpha} X\xrightarrow f Y\longrightarrow\Sigma L ,
                    \qquad X,Y\in\mathcal N_A,
\]
假设 $L$ 的每项都在有界管。写 $v_i(X)=h(U_i,X)$，每条管按 $\tau U_i=U_{i-1}$ 编号。对管中不可分解项 $T$，$[a(T),d(T)]$ 表示从其上升起口至下降末口沿正向排列、长度为准长的区间，允许重复。$w_i(L)$ 计 $L$ 的各项中位置 $i$ 的总重数。则
\[
 \boxed{\begin{aligned}
     \epsilon(Z,Y)-\epsilon(Z,X)&=h(L,\tau Z),\\
     v_i(Y)-v_i(X)&=w_{i-1}(L)-w_i(L).
 \end{aligned}}                                                       \tag{3}
\]

第一式。$f$ 在全部一般方向可逆。$d(X,\tau Z)-d(Y,\tau Z)$ 等于 $H(X,\tau Z)\to H(L,\tau Z)$ 的秩，因为在所有一般方向为零的箭由联合求值稿 (1) 杀掉全部 $L$ 来的箭。另一方面 $d(Z,Y)-d(Z,X)$ 等于 $H(Z,Y)\to H(Z,\Sigma L)$ 的秩。一般求值全零的 $g:Z\to Y$ 后接到 $\Sigma L$ 必零，可以同 $\mathbb S^{-1}\Sigma L=\tau^{-1}L$ 来的箭配对检验。两数相加正好给 $h(Z,\Sigma L)=h(L,\tau Z)$，因为下一箭 $H(Z,\Sigma L)\to H(Z,\Sigma X)$ 与前述 $H(X,\tau Z)\to H(L,\tau Z)$ 对偶。

第二式。先在每管的全部口求和。由第 165 稿 (1)，
\[
       \sum_i (v_i(X)-r_f(U_i))=\#\{L\text{ 中在本管的项}\},
\]
因为 $\Omega\operatorname{Cone}f=L$，而 $X,Y$ 无周期项。逐项看，$U_i\to T\to X$ 中的第一箭若属无限根基则复合为零，因第二箭必属无限根基，用第 169 稿引理一的正交补论证。模无限根基后 $U_i\to T$ 只有 $i=a(T)$ 时有一维。因此上述各项至多为以 $i$ 起始的项数，求和取等迫使逐点取等。

对另一侧，$U_i\to Y\to\Sigma T$ 的复合全在无限根基内。由有界管的有限路径和 Serre 对偶计数，其维数至多为模无限根基的 $\Sigma T\to\mathbb S U_i$ 维数，即 $d(T)=i-1$ 时一维。因 $b(X)=b(Y)$，求和仍取等。这样右侧每个区间贡献在起点减一、在末点之后加一，正是第二式。这里保留了重复绕圈的情形，不能由第二式单独恢复完整区间长度。

## 3　沿角内平移连续经过诱导和余诱导

固定 $V\in\mathcal N_D$，置 $V_l=\tau_D^l V$。对 $1\le l\le N$ 取自然箭的两段
\[
       F V_l\longrightarrow K V_l\longrightarrow I V_l
                         \simeq \tau_A F V_{l-1}.
\]
末项等式用 $\tau_A F=I\tau_D$，由 $\Omega_A F=K\Omega_D,\ \Omega_A K=I\Omega_D$ 得到。首箭的核记 $L_l$，第二箭的余核记 $Q_l$。两者由 $O$ 中的单模滤过。由于有界管及其合痕封闭的并在周期部分中是厚的，(3) 可依次使用 $L_l$ 和 $\Omega_A Q_l$。涉及的管来自 $O$ 所在管及其移位。即使暂不要求这些管只有有限种，以下在 §4 也会给出固定的有限支撑。

在一条管内写
\[
 \begin{array}{ll}
  F_i=\sum_{l=1}^N v_i(F V_l), & K_i=\sum_{l=1}^N v_i(K V_l),\\
  A_i=\sum_{l=1}^N w_i(L_l), & B_i=\sum_{l=1}^N w_i(\Omega Q_l).
 \end{array}
\]
由 (3) 及 $\tau_A$ 使口的位置减一，得到
\[
 \begin{aligned}
       K_i&=F_i+A_{i-1}-A_i,\\
       F_{i+1}+O(1)&=K_i+B_{i-1}-B_i .
 \end{aligned}                                                       \tag{4}
\]
两端少算多算的各一件值均有界，因为 $b_A(F V_l)=b_D(V)$。因此 $F_{i+1}+A_i+B_i$ 在整管上相差有界，记共同值为 $H$，允许 $O(1)$。代回得
\[
                      K_i=H-A_i-B_{i-1}+O(1).                        \tag{5}
\]
若 $i\in E_C(O)$，必有 $A_i=B_{i-1}=0$。确实任何由 $O$ 滤过的模 $L$ 与任意 $K V'$ 均双向正交，因一个没有角外组成以外的项，另一个的顶和底均在角内。故 $h(L,KV')=h(\mathbb S^{-1}L,KV')=0$。这些值对管区间为口值非负和。$L_l$ 中的区间必避开 $E_C(O)$，而 $\Omega Q_l=\tau\mathbb S^{-1}Q_l$ 中的区间避开 $E_C(O)-1$。这正是两项所需的不同下标。对 $i\notin E_C(O)$，定义即给 $K_i=0$。

令 $b=b^D_{y(C)}(V)$。因为 $\sum_i K_i=\sum_i F_i=Nb$，选择命中该方向的 $V$ 即见 $g_C\ge1$。对任意 $V$ 有 $g_C H=Nb+O(1)$，遂得
\[
           \boxed{\quad
            \sum_i(A_i+B_i)=N(r_C/g_C-1)b+O(1).
                     \quad}                                         \tag{6}
\]
因使用了非负区间重数在允许位置上的消失，本式没有遗留可以任选的整圈常数。

## 4　有限支撑及允许位置

若 $S_j$ 是任一非周期普通单模，则它在角内，且角内对应的单模仍非周期，因为 $R$ 保周期且角上非周期传回的判据成立。它就是该角单模的中间延拓。因此每个被原端非周期普通单模检出的管口都属于 $E_C(O)$。由 tame 第 168 稿 §§2–4，只有有限个其余位置，恰为全部有界管标号及其 $\mathbb S^{-1}$ 移位各贡献一次的位置。也可直接用非零稳定顶，缺失位置上的箭必到周期单模，只能来自这两种有限路径。因此 $g_C=r_C$ 仅有有限多例外。对 $g_C=r_C$，(5) 上方的两组消失实际说明 $L_l,\Omega Q_l$ 没有任何该管项。

若删去全部有界管标号，反向包含也成立。任何被这些单模的区间或 $\mathbb S^{-1}$ 移位区间覆盖的口都不在 $E_C(O)$，仍用 (5) 后的两向正交。故 $g_C=r_C-z_C-z_{\mathbb S C}$，求和即 (2)。这里的 $E_C(O)$ 只用无周期项 $V'$，以确保区间可加。一般只删一部分时不必把未删除的普通周期单模拿来当非周期测试。

## 5　用联合求值差消去所有中间项

取任意 $Z\in\mathcal N_A$，先将它在 §4 那批有限管的管秩公倍数范围内取连续平移直和，使每条所需管内的 $v_i(Z)$ 均为 $b_{y(C)}(Z)/r_C$。对第 $l$ 步两支箭应用 (3)，测试对象取 $\tau_A^l Z$。用 $\epsilon$ 的同时平移不变性，求和得
\[
 \begin{aligned}
   \epsilon(Z,FV)-\epsilon(\tau_A^N Z,F\tau_D^N V)
       &=\sum_{l=1}^N h_A(L_l\oplus\Omega Q_l,\tau_A^{l+1}Z)\\
       &= N\sum_C(1/g_C-1/r_C)
                      b_{y(C)}^A(Z)b_{y(C)}^D(V)+O(1).
 \end{aligned}                                                       \tag{7}
\]

核对左侧的斜率。对任一轨 $o$，评价稿 (5) 给出
\[
  \epsilon(\Theta_o Z,Y)=\epsilon(Z,Y)-B_{+,o}(Z,Y)
\]
对所有 $Y\in\mathcal N_A$ 成立，因为两次被扣的秩是 $t_1(Z,Y)$ 和 $t_1(\tau Z,\tau Y)$，恰好相等。取 $N$ 沿平移关系稿 (1) 在 $Z$ 上的周期倍数。于是对移动的 $Y_N=F\tau_D^N V$ 仍**精确**有
\[
   \epsilon(\tau_A^N Z,Y_N)=\epsilon(Z,Y_N)
                  +N\sum_o\mu_o^A B_{+,o}(RZ,V).
\]
这里 $b_A(Y_N)=b_D(V)$。另一方面对固定 $Z$ 可将它换成 $FRZ$，也可将固定的 $\tau_A Z$ 换成 $FR\tau_A Z$，对上述两张 $d$ 的损失均有界。理由是余单位的核余核为固定的周期模 $P$，而 $h_A(Y_N,P)\le h_D(\tau_D^N V,RP)$ 有界，反向用 Serre 换向将固定周期项移位后同样适用。换完后 $F$ 全忠实并识别全部方向，且 $b_D(R\tau_A Z)=b_D(RZ)$。用平移关系稿 (8) 可得
\[
             \epsilon(Z,Y_N)=-N\sum_o\mu_o^D B_{+,o}(RZ,V)+O(1).
\]
因此 (7) 两端除以 $N$ 有
\[
 \sum_o(\mu_o^D-\mu_o^A)B_{+,o}(RZ,V)=
             \sum_C(1/g_C-1/r_C)b_{y(C)}^A(Z)b_{y(C)}^D(V).          \tag{8}
\]
对指定轨用第 174 稿选只命中该轨的实际对象，再取一次整轨的合痕和使口值方向列在轨内恒正。$V$ 在角内选，$Z$ 可先用 $FV$ 再作上述平移平均。代入 (8) 消去正公因子即得 (1)。

这是有界管部分的精确修正，未把没有 (B) 的周期标号按同样规则计入。一般周期模之间可能有非零的无限根基配对，(3) 的两项证明均不能直接通用。也没有把两套系统各自删点后的角当作同一稳定范畴。


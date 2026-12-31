# 正定两点伙伴中等长本原角的识别与中心提升复核

2026-12-16。供复核。此篇独立重算《稳定AR猜想-中心元与合冲轨道的检测》§§8、10、11、《稳定AR猜想-交换局部端的对端中心与两点情形》§§1、3 和《稳定AR猜想-负一次关系类与对端中心的代数提升-Hochschild》§§3–6 中本次所需的部分。特别是最后的双模迹论证来自已有记录。这里只需要第一行的中心误差为零，直接对差商多项式取迹。后续用途是 [角间模的开轨道与等长情形的排除](LOCAL-e0b38fbc29.md)。

## 1. 定理和依赖

设 $k$ 为特征零代数闭域，$A$ 为非半单交换局部有限维自入射代数，$\mathfrak m=\operatorname{rad} A$，$S=A/\mathfrak m$，$L=\dim_k A$。设 $B$ 为基本连通两点有限维对称代数，幂等元为 $e_1=e,e_2=f$，与 $A$ 有 Morita 型稳定等价。采用右模。假设 $B$ 的 Cartan 矩阵为
\[
       C=(\dim e_iBe_j)_{ij}=
                 \begin{pmatrix} L&Lq\\ Lq&Lq^2+1\end{pmatrix},
                      \qquad q\in\mathbb Z_{\ge1}.                    \tag{1}
\]
则两点均无环箭，并有
\[
                        E=eBe=e Z(B)\cong A.                         \tag{2}
\]
在两个角的中心像上，以全代数中心的同一元素取代表。两侧根基映到 $\operatorname{rad}B/[B,B]$ 后，在相应一次层上，第二侧是第一侧的 $q$ 倍。

只用实际等价双模及其对偶、单模像形成有限 weak SMS、稳定砖上的中心元零伦。未使用一般 SMS 的实现命题，也没有从普通稳定等价推出 Morita 型稳定等价。实际计算的整数权重也适用于特征零下其他对称 Cartan 矩阵，下面标明用到 (1) 的地方。

## 2. 双模与迹

取无投射双模直和项的等价双模 $\,{}_B N_A$。删去投射双模只在张量后消去投射项。反向可取 $M=D_k N$，因两端对称。说明所用的分解。对偶张量是双伴随，诱导的稳定函子是逆等价。对 $B$ 的任一右单模，单位到复合张量是稳定同构。它是普通单射且余核投射，因为目标无投射项部分就是原单模，那个分量可逆。两端无半单直因子，按组成列归纳该结论对所有模成立。特别
\[
               B\longrightarrow N\otimes_A M
\]
的余核 $Q$ 是右投射的，也左投射，因为任一右模张量后单位仍单，而中项左投射。每个 $S_i\otimes_B Q$ 亦右投射。取 $e_iQ\to S_i\otimes_B Q$ 的右模截面，诱导 $\bigoplus_i Be_i\otimes_k(S_i\otimes_B Q)\to Q$，在左顶上可逆，故满、左分裂且核的左顶为零。因此 $Q$ 是包络代数投射模，亦内射，单位分裂。另一端使用另一个伴随的单位得到
\[
          N\otimes_A M\cong B\oplus Q,\qquad
          M\otimes_B N\cong A\oplus P                               \tag{3}
\]
且 $P$ 是投射双模。这里两个单位就是通过相应一侧 End 表示的作用嵌入。

写 $J=\operatorname{rad}B$，$V=J/[B,B]$。$B$ 基本，故交换子空间包含于 $J$。取按 $e_iN$ 分块的右 $A$-基，$\rho:B\to\operatorname{End}_A N$ 为左乘，定义 $t_N([u])=\operatorname{Tr}_A\rho(u)$。反向用 $M_B$ 上的 Hattori–Stallings 迹，记为 $t_M$。取投射补项将自同态零延拓到自由模，再取对角和模交换子，就是这里的迹。矩形矩阵的循环换序给出其与分裂选择无关。张量一个双模时，逐块取迹给出两次转移的复合。

两转移在根基类上互逆，即 $t_N:V\to\mathfrak m$ 为同构。确实，投到某个单模的角色即在与该单模张量后取普通迹，根基元的作用幂零，故转移保持根基类。投射双模给出的转移在根基类上为零，因为分解到外积投射项后，第一因子的普通迹为零。由 (3) 得结论。还要用 $t_M(a)$ 等于在左投射 $B$-模 $N$ 上取右乘 $a$ 的迹。把 $N$ 写成 $Be_i$ 的直和即可核对，$D_k(Be_i)\cong e_iB$，对偶把右乘的矩阵换成另一侧对应的转置，对角和不变。

在分别于两侧投射的双模间取稳定 Hom，左、右张量 $N$ 均给等价到相应双模范畴，理由是 (3) 中的投射误差仍给出投射双模。因而每个 $a\in\mathfrak m$ 有中心提升 $z(a)\in J\cap Z(B)$，使得右乘 $a$ 减去左乘 $z(a)$ 经投射 $B$-$A$ 双模分解。这里用 $B$ 正则双模的端环是中心。因 $a$ 幂零，中心类幂零，$Z(B)$ 局部且稳定单位非零，故提升在根基中。可按 $k$ 线性取提升。置
\[
                       \Phi_i(a)=t_N([e_i z(a)]) .
\]
若 $u\in J$，则
\[
                          t_N([u z(a)])=a t_N([u]).                  \tag{4}
\]
将经投射双模分解的部分循环移到外积投射双模上，矩阵对角块的迹只保留 $Be_i$ 上左乘 $u$ 再右乘某元素的普通迹，乘上一个 $A$ 系数。左右乘交换，左乘幂零，故迹为零。这证明了 (4)。特别 $a\Phi_i(b)=b\Phi_i(a)$。

$\lambda_A t_N$ 是 $B$ 的对称化迹，其中 $\lambda_A$ 为 $A$ 上任一 Frobenius 泛函。事实上 $B$ 的每个单底生成元 $s_i\in e_iBe_i$ 在 $V$ 中非零，因任一原有对称化迹在其上非零。(4) 给出 $t_N([s_i])$ 在 $A$ 的底中，且非零。故新迹在每个单底上非零，足以判定非退化。由此也得模底后的代数同构
\[
                        A/\operatorname{soc} A\cong Z(B)/\operatorname{soc}B .
\]
具体地，两边分别在 $\mathfrak m,V$ 上忠实作用。若中心元乘 $J$ 后落入交换子空间，则 $\lambda_A t_N$ 消去这些积，故该中心元在底中。由 (4)，在 $t_N$ 下一个作用代数包含另一个，且 $\dim Z(B)=\dim B/[B,B]=L+1$，故等维。两侧给出的商同构与上述 $z$ 一致。

## 3. 一次层的整数权重

用 $S_i$ 记 $B$ 的普通单模，$U_i=S_i\otimes_B N$。这些模无投射直和项。若有，取自由生成元在 $e_i N$ 中的提升 $n$，取 $A$ 的底生成元 $s$，则 $n s$ 在 $N/JN$ 中非零。左投射性给出 $s_i n s\ne0$，于是 $Be_i\otimes_k A\to N$ 送 $e_i\otimes1$ 到 $n$ 的映射在单底上单，劈出投射双模，矛盾。同理 $N/N\mathfrak m$ 无左投射直和项。

$\{U_i\}$ 是有限 weak SMS，因为所有无投射项非零模到其某个顶单模有非零稳定映射。各共同移位也一样，故没有任何一项在 $S$ 的合痕轨道上，否则移到含 $S$ 后不可能有第二项。写
\[
                  d_i=\dim U_i,\qquad v_i=\operatorname{rank}_A e_iN .
\]
按左 $B$-模分解 $N\cong\bigoplus (Be_i)^{d_i}$，得 $Lv=Cd$。

以下只用 [固定次数无圈性](LOCAL-4650b8479c.md) §1 的单个环箭情形。对每个 $U_i$ 的极小完全分辨率，按同调下标，微分降低下标一。对 $a\in\mathfrak m$ 取乘法的任一零伦 $h$，写 $H$ 为它在顶上的次数加一算子。则
\[
                       H^2=0,\qquad D_\xi H+H D_\xi=\xi(a)1,          \tag{5}
\]
其中 $D_\xi$ 是微分一次部分沿 $\xi\in(\mathfrak m/\mathfrak m^2)^*$ 的值。第一式因为 $h^2$ 与微分交换，诱导每次合痕到其又两次合痕的稳定态射，顶上为零。第二式由零伦方程取一次项。只对同一个零伦取平方，绝不能把任意两个零伦的乘积也当作链映射。

取极小双模投射盖及分解
\[
       P^0=\bigoplus_i Be_i\otimes_k A^{\beta_i}
                   \xrightarrow{\gamma}N,\quad H_a:N\to P^0,
       \quad\gamma H_a=R_a-L_{z(a)},\qquad K=H_a\gamma .
\]
$H_a$ 可线性选取。故 $K^2=(R_a-L_{z(a)})K$。经 $S_i\otimes_B(-)$，$\gamma$ 成为 $U_i$ 的极小盖，$H_a$ 的像在自由模根基中，故 $K$ 模去两端根基后为零。将 $H_a$ 的此分量沿 $U_i$ 的极小内射包延拓，就给出一条乘 $a$ 的零伦在此处的分量。零伦方程向一端用投射性、向另一端用内射性逐项补齐。因此 $S_i\otimes_B K$ 的一次矩阵在方向 $\xi$ 上的值是 $H D_\xi$ 在第零项上的分量。

当 $\xi(a)=1$ 时，由 (5)，$H D_\xi$ 为幂等，像为 $H$ 的像。秩为整数 $p_i$，与满足该条件的 $(a,\xi)$ 无关。确实，固定的线性选择给出多项式矩阵，参数空间不可约，它在非零一次向量上局部是仿射空间丛。幂等矩阵的秩局部常数，因为它和补幂等的秩均下半连续。故对全部参数有
\[
                    \operatorname{Tr}(H D_\xi)_0=p_i\xi(a)
\]
（左边指零次分量的迹），由缩放和稠密性可知。置
\[
                 \delta=d-Lp,\qquad w=v-Cp,\qquad C\delta=Lw .
\]
在 $e_iN$ 上用 $\gamma H_a$ 的矩形迹换序到 $e_iP^0$ 上取 $K$ 的迹，得
\[
                       \Phi_i(a)\equiv w_i a\pmod{\mathfrak m^2}.    \tag{6}
\]
因为在第 $j$ 类双模投射块上，$e_iBe_j$ 中右乘 $e_jBe_j$ 的根基元的普通迹为零，单位的贡献为 $C_{ij}$，故只须取 $S_j\otimes_B K$ 的迹。

还要计算反方向，不能只得同余式。按左 $B$-模取迹，同理有
\[
             t_M(a)=\sum_i d_i[e_i z(a)]+L\,\operatorname{tr}_B K_0,
                        \qquad K_0=K\bmod\mathfrak m .
\]
固定 $\xi(a)=1$，只把 $A$ 沿 $\xi$ 换成双数，在 $P^0/P^0\mathfrak m$ 上得到 $K_0+\epsilon K_1$，从 $K^2=(R_a-L_z)K$ 得
\[
                       K_0K_1+K_1K_0-K_0=-z(a)K_1 .
\]
$K_1$ 的顶上分量是上述各秩 $p_i$ 的幂等。故 $K_1^2-K_1$ 幂零，按广义特征值 $1,0$ 分解为两块，其中第一块为 $\bigoplus_i(Be_i)^{p_i}$。在任一块上记 $K_1$ 的限制为 $T$。相应的 $K_0$ 对角块满足 $DT+TD-D=-z(a)T$，唯一解为 $-z(a)T(2T-1)^{-1}$，因左端算子为正负恒等加幂零算子。第一块上 $T(2T-1)^{-1}$ 模端环根基为一，第二块为零。故
\[
               t_M(a)\equiv\sum_i\delta_i[e_i z(a)]\pmod{z(a)V}.
\]
两边施 $t_N$，由 (4)、(6) 得 $\delta^{\mathsf T}w=1$ 于 $k$。特征零，故这是整数等式。

现在用 (1)。由 $L=\delta^{\mathsf T} C\delta$ 得
\[
           L=L(\delta_1+q\delta_2)^2+\delta_2^2,\qquad
           w_1=\delta_1+q\delta_2,\qquad
           w_2=q w_1+\delta_2/L .
\]
故 $L$ 整除 $\delta_2$ 而 $\delta_2^2\le L$。由 $L>1$，得 $\delta_2=0,\ \delta_1=\pm1,\ w=\delta_1(1,q)^{\mathsf T}$。

两个 $w_i$ 均非零。对每个 $i$，$t_N([e_i(J\cap Z(B))])$ 是 $\mathfrak m$ 中的理想，因 (4) 给出乘根基元封闭。由 (6) 它模 $\mathfrak m^2$ 后满，故为 $\mathfrak m$。于是 $e_i Z(B)$ 至少 $L$ 维，又投影消去另一点的单底，故恰 $L$ 维。特别 $E=e Z(B)$。$V$ 的全部类均可在任一角的根基中表示，而交换子在任一点的环箭空间上投影为零。用另一点的角代表即知每点均无环箭。

## 4. 由双模上的负一次圈消去第一角的关系误差

这一节决定 (2) 中的代数同构。模底同构本身不足以保留所有乘法。以下换用上同调下标，双模完全分辨率的微分 $d$ 次数一，$N=\operatorname{im}d^0$，$d^0$ 经过前面的 $\gamma:P^0\to N$。令 $\partial=[d,-]$ 取分次交换子。选 $x_j$ 提升 $\mathfrak m/\mathfrak m^2$ 的一组基，记 $z_j=z(x_j)$。取双模零伦
\[
                            \partial h_j=x_j-z_j .                   \tag{7}
\]
右边是右乘和左乘之差。存在性由经投射双模分解得到。给任一多项式关系 $g(x)=0$，其常数和一次项必零。写
\[
       g(X)-g(Y)=\sum_l (X_l-Y_l)G_l(X,Y),\qquad G_l(0,0)=0,
       \qquad b_g=\sum_l G_l(x,z)h_l .
\]
于是 $\partial b_g=-g(z)$，且 $g(z)\in\operatorname{soc}B$，因为 §2 的模底同构。对 $b_g^1$ 限制到 $N\subseteq P^1$ 得到 $H_g:N\to P^0$，有 $\gamma H_g=-L_{g(z)}$。在 $e_iN$ 上取迹，按 (6) 之前的同一矩形换序，**这次保留全部阶数**，得到
\[
   -t_N([e_i g(z)])=\sum_l C_{il}\operatorname{Tr}_{A}
                        \big(S_l\otimes_B (b_g^1 d^0)\big).
                                                                        \tag{8}
\]
令 $\mu_l$ 为右边相应的 $A$-值迹再施 $\lambda_A$。只要
\[
                              \sum_l w_l\mu_l=0                      \tag{9}
\]
就由 (1) 和 $w=\pm(1,q)^{\mathsf T}$ 得 $\lambda_A t_N([e g(z)])=0$。$e g(z)$ 在单底中，故它本身为零。

以下复核 (9)。取 $\xi\in(\mathfrak m/\mathfrak m^2)^*$，将 $\rho(u)$ 沿该方向映到双数，写为 $\rho_0(u)+\epsilon\rho_1(u)$。令 $R=B/\operatorname{soc}B$。$\rho_0$ 杀掉 $\operatorname{soc}B$，由 §2 的无投射项性质。定义
\[
       \Delta:B\longrightarrow D_k R,\qquad
              \Delta(u)(\bar v)=\operatorname{Tr}_k(\rho_1(u)\rho_0(v)).
\]
两侧作用取 $(a\zeta b)(\bar v)=\zeta(\overline{bva})$。这是导子，由矩阵的乘法和迹的循环性即得。按所选分块基，$\Delta(e_i)=0$。注意没有先把导子的源换成 $R$。

对任一 $z=z(a)$ 有
\[
 \begin{aligned}
     z\Delta(u)&=u\zeta_z-\zeta_z u\quad\text{对某个 }\zeta_z\in D_kR,\\
     \Delta(z)(\bar J)&=0,\qquad
                      \Delta(z)(\bar e_i)=w_i \xi(a).                 \tag{10}
 \end{aligned}
\]
证明第一式时，把 $\gamma,H_a$ 沿 $\xi$ 分成常数项及一次项，在 $P^0$ 上取常数的左 $B$ 作用矩阵 $\pi(u)$。有
\[
 \rho_0(z)=-\gamma_0 H_{a,0},\qquad
 \rho_1(u)\gamma_0=\gamma_1\pi(u)-\rho_0(u)\gamma_1,\qquad
                    \pi(u)H_{a,0}=H_{a,0}\rho_0(u).
\]
因此 $\rho_1(u)\rho_0(z)=[\rho_0(u),\gamma_1 H_{a,0}]$。取 $\zeta_z(\bar v)=\operatorname{Tr}_k(\gamma_1 H_{a,0}\rho_0(v))$ 即可，且 $\zeta_z$ 与各幂等元交换。在单位上取值得 $\Delta(u)(\bar z)=0$。对 $u\in J$，由 (4) 取一次项得到 $\Delta(z)(\bar u)+\Delta(u)(\bar z)=0$，故得第二式。最后一式即 (6)。由中心性，$\Delta(z)$ 亦为中心双模元。

将完全分辨率的各项写成 $Be_i\otimes_k A$ 的直和，微分和双模映射是带幂等元分块的 $B^{\mathrm{op}}\otimes_k A$ 矩阵。对原矩阵逐项施 $\Delta$，对 $A$ 线性，记所得矩阵为带点的矩阵。反环时取反向双模。其余矩阵在以下运算中均将 $B$ 系数约化到 $R$。原来的 $d^2=0$ 和 (7) 求导后给出
\[
                \partial\dot d=0,\qquad
                \partial\dot h_j+[h_j,\dot d]=-\dot z_j.
\]
在取值于 $D_k(R^{\mathrm{op}})\otimes_k A$ 的矩阵复形内，$z_l\dot d$ 是边界，由 (10) 的内导子式逐块写成与 $d$ 的交换子即可。$x_l\dot d$ 也是边界，因为 $\partial(h_l\dot d)=(x_l-z_l)\dot d$。于是
\[
        [h_j,b_g]\dot d
             =\sum_l [h_j,h_l]G_l(x,z)\dot d
                       \quad\text{是边界}.                           \tag{11}
\]
此处 $[h_j,h_l]=h_jh_l+h_lh_j$ 是圈，且 $G_l$ 无常数项。模去底后 $b_g$ 本身也是圈。这正是要使用 $D_k R$ 的地方。

对次数 $-1$ 的上述对偶系数矩阵 $T$，令
\[
              \mathcal L(T)=(\operatorname{ev}_{1_R}\otimes\lambda_A)
                       \operatorname{Tr}_{P^0}((T d)|_{P^0}) .
\]
在 $1_R$ 处取值使矩形迹可以循环换序。$\mathcal L$ 消去边界，由 $d^2=0$ 可见。对次数零的对偶系数圈 $K$，$\mathcal L([h_j,K])=0$，因为 $Kd=dK$，在 $P^0$ 上换序 $h_j d K$ 即得 $K h_j d$。不取无穷交错迹。将 $K=b_g\dot d$ 代入，得
\[
 \begin{aligned}
   0&=\mathcal L([h_j,b_g]\dot d)-\mathcal L(b_g[h_j,\dot d])\\
    &=\mathcal L(b_g\dot z_j)=\xi(x_j)\sum_l w_l\mu_l .
 \end{aligned}
\]
第二行用 (11) 和 $b_g\partial\dot h_j$ 为边界，最后一步用 (10)，只剩各标号的常数矩阵。取 $\xi(x_j)=1$ 即证 (9)。

因而 $x_j\mapsto e z_j$ 给出保持单位的代数同态 $A\to E$。它模底后为同构，因 $E=eZ(B)$ 且该投影在中心上仅消去第二角的单底。$\mathfrak m^2\ne0$，否则无投射项的不可分解 $A$-模只有一个简单模。$E$ 的底也在根基平方中，因为它是长度 $L>2$ 的局部自入射代数。故上述同态在一次商上满，由幂零性得满，再由等维知为同构。这完成 (2) 的证明。

**依赖核对。** 先由两端张量求根基迹，再由零伦平方和 §3 的两向迹得到整数权重。权重与已给定的 (1) 决定第一行。最后 (9) 消去第一角的中心误差。此处没有先假定第一角同构来选择权重，也没有用到角间模的开轨道。

# 任意长度下的两组例外对象及其共同欧拉阵

项目 2，2026 年 12 月 28 日。接[子空间稿 §§1–3、5](StAR-tame-subspace-2026-12-28.md)及[两层计数稿](StAR-hereditary-count-2026-12-26.md)。本稿把两层证明的两个例外序列推广到任意长度。两个序列仍有严格的单向正交，环境范畴通常变大，**不据此断言它们是满的**。研究证明，待独立复核。

## 1　去掉投射根基后的清单

取代数闭域上基本自入射代数 $A$，无半单块，右模。用 $\mathcal T$ 表示稳定范畴，$\Sigma=\Omega^{-1}$。令 $\Lambda=A/\operatorname{soc} A$。单模记 $S_v$，$W_v=\Omega S_v$，$\mathcal W=\operatorname{add}(W_v)_v$。记
\[
 \mathcal D=\operatorname{ind}\operatorname{Fac}J_A,\qquad
 \mathcal D_0=\mathcal D\setminus\{W_v\}_v,\qquad
 \mathcal E=\operatorname{add}\mathcal D_0/[\mathcal W],
 \qquad F(V)_v=\mathcal T(W_v,V).
\]
$\mathcal E$ 既可在普通范畴中取商也可在稳定范畴中取商，因为约化模到投射的像落在其根基。$F$ 在此商上有定义，因为 $W_v$ 稳定正交且 $\mathcal D_0$ 没有这些直和项。$\mathcal E$ 的不可分解标号仍为 $\mathcal D_0$，商理想在根基内。tame 保证清单有限，见 [Chen 等，命题 5.2 及注 5.3](https://arxiv.org/pdf/2611.41684#page=24)。下面的局部计算只需所用的清单有限。

若 $V\in\operatorname{add}\mathcal D_0$，取 $P=I_A(V)$。定义
\[
 M_V=P/V=\Sigma V,\qquad
 H_V=M_V/\operatorname{soc}M_V,\qquad
 D_0 V=D_k H_V .
\]
容易核对 $P$ 是 $H_V$ 的投射盖，且 $\Omega H_V$ 等于 $\operatorname{soc}M_V$ 在 $P$ 中的原像，$\operatorname{rad}\Omega H_V=V$。确实 $M_V$ 无单直和项，否则 $V$ 有 $W_v$ 项。另外每个 $V$ 是某个无投射项模 $Z$ 的根基。由投射根基之和满到 $V$，每项均杀底，否则产生分裂的 $W_v$ 直和项。用投射之和模此满射的核即可得 $Z$，去掉可能的单项后 $Z\subset P$ 且 $ZJ_A=V$。于是 $Z\subset\Omega H_V$，给出反向包含。故有
\[
                    F(V)_v=\operatorname{Hom}(S_v,M_V)
                         =(\operatorname{top}\Omega H_V)_v .
\]
首个等号用到了从单模出发的箭无非零投射分解。记反代数上的相应符号带上撇号。

## 2　逐项双射实际给出反等价

有自然反等价及自然同构
\[
        D_0:\mathcal E\longrightarrow\mathcal E',\qquad
                 F'(D_0 V)\ \simeq\ D_k F(V).                       \tag{1}
\]
第二项按顶点取对偶，反代数顶点仍按 $D_k S_v$ 编号。这一步把 tame [第 28 稿 §2](../../tame/28-trace-bijection.md) 的逐项对应延伸到**所有**箭。

**证明。** 在稳定范畴中同时施行 $\Sigma$ 后，$\mathcal E(V,V')$ 变成从 $M_V$ 到 $M_{V'}$ 的普通 Hom，模去经单模或投射分解的箭。取去底商后，得到从 $H_V$ 到 $H_{V'}$ 的普通 Hom，模去经 $\operatorname{add}\Lambda$ 分解的箭。此操作良定义，因为投射模在去底后给出 $\Lambda$ 投射，而经单模的箭诱导为零。

任取 $H_V\to H_{V'}$，沿投射盖提升。所得 $P\to P'$ 送 $\Omega H_V$ 到 $\Omega H_{V'}$，故送 $V=\operatorname{rad}\Omega H_V$ 到 $V'$。因此给出所需的 $M_V\to M_{V'}$。若在去底商上经 $Q/\operatorname{soc}Q$ 分解，$Q$ 为投射，将前一支沿 $P\to H_V$ 提升到 $P\to Q$，它送 $\Omega H_V$ 到 $\operatorname{soc}Q$，所以消去 $V$。后一支复合 $Q\to Q/\operatorname{soc}Q$ 后可提升到 $Q\to M_{V'}$。减掉经 $Q$ 的复合，剩余箭像落在底内。故商上满且忠实。再取对偶，$\operatorname{add}\Lambda$ 对应于反代数上的投射根基，因为 $D_k\Lambda$ 是相应去底商的内射余生成元。对象上互逆用 $\operatorname{rad}\Omega H_V=V$ 及其对偶。具体地 $D_0'D_0 V=\operatorname{rad}\Omega H_V$。最后
\[
 F'(D_0 V)_v
  =\mathcal T(H_V,\Sigma S_v)
  =\operatorname{Ext}^1_A(H_V,S_v)
  =\operatorname{Hom}(\operatorname{top}\Omega H_V,S_v),
\]
投射盖的提升正给出这些顶向量之间的映射，(1) 得证。

## 3　两项复形和反射

置加性范畴 $\mathcal B$，有两类生成对象，一类是 $\mathcal E$ 的对象，另一类记作 $w(T)$，$T$ 为按顶点分解的向量空间，类内取通常分块线性箭。两类间只有
\[
     \mathcal B(w(T),V)=\operatorname{Hom}_0(T,F V),\qquad
     \mathcal B(V,w(T))=0 .
\]
下标零表示保持顶点。箭的复合由 $F$ 给出。$w(T)$ 仅为此范畴中的形式对象，不能把反向箭在原稳定范畴中也当成零。

取 $K^b(\mathcal B)$ 中两项复形 $L=(w(T)\xrightarrow a V)$，项在 $-1,0$ 次。对另一件 $L'=(w(T')\xrightarrow {a'} V')$，只有第零、一次 Hom 可能非零，分别为下列线性箭的核和余核
\[
 \mathcal E(V,V')\oplus\operatorname{Hom}_0(T,T')
   \longrightarrow \operatorname{Hom}_0(T,FV'),\qquad
           (f,g)\longmapsto (Ff)a-a'g .                              \tag{2}
\]
若 $a'$ 单，消去 $g$ 可换成从 $\mathcal E(V,V')$ 到 $\operatorname{Hom}_0(T,FV'/T')$ 的箭。故在 $(\langle V\rangle,t)$ 坐标中，$t=[T]$，欧拉阵为
\[
             \mathfrak E=
           \begin{pmatrix}E&0\\-F_0&I_n\end{pmatrix},
 \qquad E_{uv}=\dim\mathcal E(V_u,V_v),\quad (F_0)_{vu}=\dim F(V_u)_v . \tag{3}
\]
这里把 $-1$ 次形式基的负数当成正的 $t$ 坐标。

若 $a$ 单，定义 $L^\vee$ 为
\[
     w'(D_k(FV/T))\longrightarrow D_0 V
\]
对应于自然包含 $D_k(FV/T)\to D_k F V$。由 (1) 及 (2)，对两件首箭单的复形有
\[
              \dim\operatorname{Hom}(L,L'[j])
                =\dim\operatorname{Hom}((L')^\vee,L^\vee[j])
                        \qquad(j\in\mathbb Z).                      \tag{4}
\]
事实上同一个限制再投影线性箭在对偶重写后交换了两个输入，故核、余核都对应。这里不需要扩张该操作到整个导出范畴。


## 4　来自一套标号的两个序列

设 $\mathcal X$ 是任意 sms。先只取其中全部非单项 $X_i$，下标集大小 $h$。$\nu$ 置换这组标号。令 $RZ$ 表示从 $\mathcal W$ 来的全部箭的像之和，$LZ=Z/RZ$，它是半单模。用向量空间表示半单模。置
\[
 U_i=\operatorname{rad}X_i,\quad K_i=R\Omega X_i,\quad
 T_i=\operatorname{top} X_i,\quad B_i=\operatorname{soc}X_i,\quad
 \lambda_i=L\Omega X_i .
\]
在 $\mathcal B$ 中取
\[
       P_i=(w(T_i)\longrightarrow U_i),\qquad
       Q_i=(w(\lambda_i)\longrightarrow K_i),                        \tag{5}
\]
由三角 $\Omega T_i\to U_i\to X_i$ 和 $\Omega\lambda_i\to K_i\to\Omega X_i$ 决定。这些箭对应单射 $T_i\subset F U_i$，$\lambda_i\subset F K_i$，且 $F K_i/\lambda_i=B_i$，见[子空间稿 §1](StAR-tame-subspace-2026-12-28.md)。写 $P',Q'$ 对应反代数上的 $D_k X_i$。

**双向识别。** 有 $P_i^\vee=Q'_i$ 及 $Q_i^\vee=P'_i$，允许首箭的源换基。具体地令 $I=I_A(X_i)$，$U=U_i$，$M_U=I/U$，$F U=\operatorname{soc}M_U$，则 $T_i=X_i/U\subset F U$。又
\[
     0\longrightarrow FU/T_i\longrightarrow I/X_i
                                 \longrightarrow H_U\longrightarrow0 .
\]
$D_k(I/X_i)=\Omega' D_k X_i$，其迹是
$\operatorname{rad}\Omega'(D_k U)=D_k H_U$，等式用去底与根基的对偶及 §1 的迹恒等式，亦见[两次取迹稿 §2](StAR-tame-two-traces-2026-12-27.md)。因此 $\lambda'_i=D_k(FU/T_i)$。上列就是 $0\to F U\to M_U\to H_U\to0$ 沿 $F U\to F U/T_i$ 的推出，在 (1) 的 Ext 坐标中恰给所说的包含。反向同理。

**命题。** 记 $N_{ij}$ 为 $\operatorname{Ext}^1_A(\Omega X_i,\Omega X_j)$ 中沿 $K_i\to\Omega X_i$ 拉回为零部分的维数，$N'$ 为反代数版本。则
\[
\begin{array}{c|cc}
 &\dim\operatorname{Hom}(-,-)&\dim\operatorname{Hom}(-,-[1])\\ \hline
 (P_i,Q_j) &0&0\\
 (Q_i,Q_j)&\delta_{ij}&N_{ij}\\
 (P_i,P_j)&\delta_{ij}&N'_{ji}.
\end{array}                                                         \tag{6}
\]
第一行依[子空间稿 (3)–(5)](StAR-tame-subspace-2026-12-28.md)，(2) 消去 $g$ 后就是该稿证明的同构 $\mathcal E(U_i,K_j)\to\operatorname{Hom}_0(T_i,B_j)$。第二行核用该稿 (6)，余核用 §5，沿 $K_i\to\Omega X_i$ 的长正合列计算。第三行用 (4)。这里严禁将反向的 $(Q_i,P_j)$ 也置零。

对实际普通加性等价的全套单模原像，$N,N'$ 是两张无圈遗传商箭图的主子阵，见[迹商稿 §2](StAR-tame-trace-quotient-2026-12-27.md)。反代数情形经对偶运输。对一般 sms，只需其能给出补投射项的普通模滤过及合痕、对偶后的同一性质。此时用[两次取迹稿 (1)](StAR-tame-two-traces-2026-12-27.md)的真切分高度仍得无圈，不使用遗传商的实现。所需滤过直接由最短三角逐步拼成短列并把末项的投射直和项分裂提回。于是各组适当重排后，先 $Q$ 后 $P$ 给出一个长为 $2h$ 的例外序列。这里例外只表示每项只在次数零有一维自箭，后项到前项所有次数均为零。

## 5　同时压缩两组的一个秩界

设 $d$ 为没有被匹配的普通单模数，故总数差 $|\mathcal X|-s(A)=h-d$。令 $\mathcal V$ 为 $U_i,K_i$ 的全部不可分解项的并。$U,K$ 为它们在此集合上的分裂重数阵，$M=[U,K]$。$E_{\mathcal V}$ 取 (3) 对应主子阵。则对任一系数域 $\mathbb F$ 有
\[
   \boxed{\qquad 2h\le d+\operatorname{rk}_{\mathbb F}
                 (M^{\mathsf T} E_{\mathcal V} M)
              \le d+\operatorname{rk}_{\mathbb F} E_{\mathcal V}.\qquad} \tag{7}
\]
第一项还可把 $d$ 换成未匹配行上的 $[T,\lambda]$ 的秩，或未匹配行上的 $[F_0 U-T,B]$ 的秩，取其较小者。

**证明。** 取 (6) 的欧拉阵，把未知的反向块任意保留。两大对角块都是可重排为单位三角的整阵。另一侧非对角块全零。因而任何系数域上仍满秩。按 $P,Q$ 排列，用 (3) 即为
\[
 M^{\mathsf T} E_{\mathcal V} M-
                   [T,\lambda]^{\mathsf T}\,[F_0 U-T,B].
\]
在任一已匹配顶点，$T,B$ 两行均零，由单模与非单标号稳定正交可知。所以删掉两矩阵中的相应行只改变反向 $(Q,P)$ 块。重排后的行列式仍为一。用秩的次可加性即得 (7)。与[共同切分稿](StAR-tame-joint-cuts-2026-12-27.md)相比，$M$ 出现两次，中间必须保留 $\mathcal E$ 的真实态射阵，故它的左右退化及约化后秩损失均可扣掉。

## 6　清单上欧拉阵的核可直接由去底商余合痕计算

记 $s_{vU}=[\operatorname{soc} U:\operatorname{soc}W_v]$，$\rho U=I_\Lambda(U)/U=\operatorname{rad}\Sigma_A U$，用同一符号表示 $\mathcal D_0$ 上的分裂重数阵。$\rho$ 不要求是置换。则
\[
 \boxed{\quad
    \ker_{\mathbb F} E^{\mathsf T}
              =\ker_{\mathbb F}(I+\rho)\cap\ker_{\mathbb F} s .\quad} \tag{8}
\]
证明如下。$I_\Lambda(U)=\bigoplus_v W_v^{s_{vU}}$，每支经 $\mathcal W$ 分解的箭可沿内射包延拓。故
\[
 E(U,V)=\dim\operatorname{Hom}(U,V)
             +\dim\operatorname{Hom}(\rho U,V)
             -\dim\operatorname{Hom}(I_\Lambda(U),V).
\]
右边对 $\mathcal W$ 上的靶恒零。普通 Hom 阵在整个 $\mathcal D$ 上幺模，见 [tame 第 28 稿 §3](../../tame/28-trace-bijection.md)。在原分裂群中按 $\mathcal D_0,\mathcal W$ 两块记坐标，上式表示取行组合 $((I+\rho)x,-s x)$。两块必须同时为零。由此得 (8)。对 $\mathcal V$ 的受限计算，可以把此核里支撑在 $\mathcal V$ 的部分先扣掉。

若 $E_{\mathcal V}$ 在某个系数域中秩不超过 $d$，则 (7) 给 $h\le d$。没有证明这个秩条件对任意 tame 输入都成立。旧两层问题中，环境范畴可压到一份半单的下层清单和一份形式顶清单。这里 $\mathcal E$ 本身可能有长的非零复合，且 (8) 不保证足够多的负一特征向量。下一步的目标是控制两组例外对象的正交补。


## 7　不同切分之间能直接扣除的秩

这里给出不必确定整个正交补的检验。取 $Y=X_i$，$Z=\Omega X_j$。每个 $i$ 可以同时取任意有限多行条件 $U$，每个 $j$ 也可同时取任意有限多列条件 $V$，条件分别为
\[
 \operatorname{rad}Y\subseteq U\subsetneq Y,\quad
 U\in\operatorname{add}\mathcal D_0,\qquad
 \operatorname{rad}Z\subseteq V\subseteq RZ,\quad
 \operatorname{soc} Z\subseteq V,\quad V\in\operatorname{add}\mathcal D_0 .
\]
孤立于此计算的单模 $Z$ 只能取 $V=Z$。不能把所有含根基的子模都自动列入 $\operatorname{add}\mathcal D_0$。令 $T=Y/U,\ T'=Z/V$，取割出的相应两项复形 $L_{Y,U},L_{Z,V}$，分别由 $\Omega T\to U$ 和 $\Omega T'\to V$ 决定。因为两条切分均含底，首箭在 $F$ 上单。定义非负整矩阵 $D_{\rm cut}$，条目为普通模映射给出的秩
\[
 \begin{split}
 D_{\rm cut}((i,U),(j,V))
   =\dim\operatorname{im}\Big(&\{f:U\to RZ\mid f(\operatorname{rad}Y)
                                     \subseteq V\}\\[-2pt]
             &\longrightarrow\operatorname{Hom}_0
                       (U/\operatorname{rad}Y,\ RZ/V)\Big).
 \end{split}                                                        \tag{9}
\]
这里各次只求允许实际提升的箭。两半单层有相同坐标不能直接判为条目非零。

**交叉公式。**
\[
 \operatorname{Hom}(L_{Y,U},L_{Z,V})=0,\qquad
 \dim\operatorname{Hom}(L_{Y,U},L_{Z,V}[1])=D_{\rm cut}((i,U),(j,V)).
                                                                        \tag{10}
\]
**证明。** 记 $a:\Omega T\to U,\ b:Z\to T'$。预合成 $a$ 给同构
\[
                       \mathcal T(U,Z)\simeq\mathcal T(\Omega T,Z).
\]
满性来自余核是 $\mathcal T(T,X_j)\to\mathcal T(Y,X_j)$ 的像，经单模分解的稳定箭在非单标号间为零。单性来自所有 $\mathcal T(Y,Z)$ 的箭都经 $Y\to T$ 分解。确实这个空间由 Serre 对偶至多一维，非零时 $Z\simeq\mathbb S Y$，对偶的 $\mathcal T(Y,Y)\to\mathcal T(Y,T)$ 单，因 $U$ 真且到半单模的满射稳定非零。

在 (2) 中用此同构。右侧 $FV/T'$ 成分等于 $\mathcal T(\mathcal W,Z)$ 中接 $b$ 为零的部分，精确地
\[
 \operatorname{Hom}_0(T,F V/T')
   \simeq \ker\{\mathcal T(\Omega T,Z)\to\mathcal T(\Omega T,T')\}.
\]
左侧 $\mathcal E(U,V)$ 在 $\mathcal T(U,Z)$ 中嵌入为后接 $b$ 为零的子空间。核包含于经 $\Omega T'$ 分解的部分，反包含因经 $\mathcal W$ 的箭在预合成 $a$ 后为零。故 (2) 消去 $g$ 后确为包含映射。余核是那些 $f:U\to Z$ 使 $b f$ 能沿 $U\subset Y$ 延拓的箭所诱导的 $bf$ 空间。$b f$ 的靶半单，稳定延拓与普通延拓相同，等价于 $f(\operatorname{rad}Y)\subseteq V$。全部 $U\to Z$ 的像落在 $RZ$，所以正是 (9)。

**计数推论。** 设 $\mathcal V^+$ 收集 $\mathcal V$ 与所有选入的 $U,V$ 的不可分解项。令 $M^+$ 收集上述全部分裂列，含原来的 $U_i,K_i$。则
\[
  \boxed{\quad
   2h+\operatorname{rk}_{\mathbb F}D_{\rm cut}
      \ \le\ d+\operatorname{rk}_{\mathbb F}
          ((M^+)^{\mathsf T}E_{\mathcal V^+}M^+) .\quad}             \tag{11}
\]
证明只须用行 $(P,L_{Y,U},Q)$、列 $(P,L_{Z,V},Q)$ 组成欧拉子阵。右上两块和中上方相应块为零，因为 $P_i$ 的切分取根基、$Q_j$ 的切分取全迹，(9) 在这两种情形为零。于是得到下块三角阵，对角块为 $I-(N')^{\mathsf T},-D_{\rm cut},I-N$。矩形中块也给出所述秩。按 (3) 计算上界时，删去已匹配顶点的外积项仍不动这三个对角块及其上方。除 §5 已核对的部分，新增的行有 $T$ 支撑于未匹配点，新增列有 $F V/T'\subseteq \mathcal T(\mathcal W,\Omega X_j)=B_j$。故这些位置不变。由此得 (11)。

这里真正新增的是 (9)–(10) 把两组切分的秩**同时**放入第三块，不需给不同切分分配互不接触的标号。若新增切分也增加右侧秩，须按 (11) 扣除该代价。没有证明在所有输入上左侧的增加都足够支付多出的清单坐标。


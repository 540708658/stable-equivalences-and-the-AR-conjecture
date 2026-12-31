# 遗传导出覆盖下，稳定标号的纤维重数可比较

项目 2，2026 年 12 月 28 日。独立研究证明，待复核。以下不用[选管稿](StAR-tame-orthogonal-tubes-2026-12-28.md)的满性或原始性。所用排圈论证是该稿 §6 的导出版本。覆盖仅在已知端，不要求对端覆盖或给定加性等价可提升。也不要求覆盖来自循环群，甚至不使用覆盖对箭复合的相容性。

## 1　定理及假设

代数闭域 $k$。$A$ 连通基本、非半单、自入射、有限维，无稳定孤立对象。$\mathcal T=\underline{\operatorname{mod}}A$，$\Sigma=\Omega^{-1}$，$\mathbb S$ 是稳定 Serre，$\nu=\mathbb S\Sigma$。记 $h$ 为稳定 Hom 维数。

取 $k$ 线性遗传阿贝尔范畴 $\mathcal H$，Hom 和一次扩张有限维，$K_0(\mathcal H)$ 有限秩。假设 $\mathcal D=D^b(\mathcal H)$ 有 Serre 函子 $\tau[1]$，其中 $\tau$ 是 $\mathcal H$ 的正合自等价。设存在不可分解同构类的满射 $\pi:\operatorname{ind}\mathcal D\to\operatorname{ind}\mathcal T$，将 $[1]$ 对应于 $\Sigma$，将 $\tau[1]$ 对应于 $\mathbb S$，且对任意不可分解 $X,Y$ 满足
\[
 h(\pi X,\pi Y)
 =\sum_{\pi X'=\pi X}\dim\operatorname{Hom}_{\mathcal D}(X',Y)
 =\sum_{\pi Y'=\pi Y}\dim\operatorname{Hom}_{\mathcal D}(X,Y').
 \tag{1}
\]
每个纤维内按同构类计，公式要求相应的和有限。实际上知道其中一边，由 Serre 对偶及置换相容得另一边。

**定理。** 在此假设下，任一有限维自入射 $B$ 与 $A$ 有普通加性稳定等价即满足 $s(B)=s(A)$。不需 $B$ 有相同模型，亦无 tame、周期、单底分次或 $k$ 线性等价假设。

以下 $\mathcal Z$ 取普通单模系，或由对端非投射单模取原像。则正交、$\nu$ 稳定，$h(\mathcal Z,Y)=\sum_{Z\in\mathcal Z}h(Z,Y)$ 检出非零对象，且其有界时 $h(Y,Y)$ 有界。最后一项在对应端由底长控制内射包、进而控制普通维数而得。加性等价保持 $h$ 用源端环上的模长度。$\mathbb S$ 的对象值由协变可表的简单底恢复，$\Omega$ 由简单函子的极小投射分解恢复，后者需要无稳定孤立对象，见 [tame 第 3 稿 §1](../../tame/03-euler.md)。下面也适用于满足这些条件的抽象族。

## 2　先把全部提升按另一种移位取轨道

令 $G=\tau[2]$。$\pi G=\nu\pi$，故 $\widetilde{\mathcal Z}=\pi^{-1}\mathcal Z$ 在 $G^{\pm1}$ 下稳定。不预设纤维有限或 $G$ 是原覆盖的变换。每个 $G$ 轨道恰有一个代表在
\[
          \mathcal C=\mathcal H\oplus\mathcal H[1].
\]
这里 $\mathcal C$ 作为阿贝尔范畴是两份不相交的 $\mathcal H$。以 $D$ 记它的 Hom，$d=\dim D$。用 $R$ 表示 $[1]$ 再取代表，故 $R(X,0)=(X,1)$，$R(X,1)=(\tau^{-1}X,0)$。这是正合自等价，$R^2=\tau^{-1}$。以 $\mathcal L$ 记上述提升的轨道代表集。

对代表 $U,V$ 记
\[
 h_G(U,V)=\sum_{j\in\mathbb Z}\dim\operatorname{Hom}_{\mathcal D}(G^jU,V)
              =d(U,V)+d(V,R^{-1}U).
 \tag{2}
\]
同层只贡献普通 Hom，跨层只贡献一次扩张。第二项用遗传 Serre 对偶及 $\tau R=R^{-1}$。这纯粹是维数等式，不需给轨道范畴装三角结构。

在 $\widetilde{\mathcal Z}$ 内不同提升之间 Hom 为零，且各自端环一维。确实不同原像标号用 (1) 直接得，不同提升对应同一标号时 (1) 的一维已由恒等占去。因此 $h_G(L_i,L_j)=\delta_{ij}$。又由 (1) 的源纤维公式，对任一不可分解代表 $Y$ 有
\[
       \sum_{L\in\mathcal L}h_G(L,Y)=h(\mathcal Z,\pi Y).
 \tag{3}
\]
两层之间 $D(RL_i,L_j)=0$ 及 $\operatorname{Ext}^1_{\mathcal C}(RL_i,L_j)=0$，因由 (2) 对 $(L_j,L_i)$ 得 $d(L_i,R^{-1}L_j)=0$，而 $\tau R=R^{-1}$。所以只差排除同层一次扩张圈。

## 3　用重复商映射排除扩张圈

若有圈，反向重复标号 $A_1,A_2,\dots$，周期 $r$，其中 $\operatorname{Ext}^1(A_{n+1},A_n)\ne0$。都在 $\mathcal C$ 的同一分量。构造塔
\[
         M_0=0,\quad M_1=A_1,\qquad
         0\to M_{n-1}\to M_n\to A_n\to0 ,
\]
使其在 $A_{n-1}$ 上推出非分裂。可同时指定满射 $p_n:M_n\twoheadrightarrow M_{n-r}$（$n>r$），限制到前层为 $p_{n-1}$，诱导顶层恒等。具体地，前 $r+1$ 步利用遗传性从非零相邻扩张提升，$p_{r+1}$ 就是顶层投影，令 $p_r=0$。此后将第 $n-r$ 步的扩张经 $p_{n-1}$ 逆向提升到 $\operatorname{Ext}^1(A_n,M_{n-1})$，仍由二次扩张消失可行。推出比较给满射 $p_n$，在相邻层推出仍非分裂。

逐步有 $\sum_i d(L_i,M_n)=1$，因为新顶的恒等被边界检出，旧项单射。又 $D(RL_i,M_n)=\operatorname{Ext}^1(RL_i,M_n)=0$，由前节和长正合列。故由 (2)
\[
                  \sum_i h_G(L_i,M_n)=1.
\]
这里第二项求和用 $d(M_n,R^{-1}L_i)=\dim\operatorname{Ext}^1(RL_i,M_n)$。由 (3) 的检出，$M_n$ 不可分解，且 $h(\mathcal Z,\pi M_n)=1$。于是 $h(\pi M_n,\pi M_n)$ 有界。

但 $p_n$ 后接塔中的包含得到自箭 $u_n$。由相容性，$u_n^j$ 的像为 $M_{n-jr}$，负下标按零，即幂零指数为 $\lceil n/r\rceil$。所以
\[
 h(\pi M_n,\pi M_n)\ge \dim\operatorname{End}_{\mathcal C}(M_n)
                       \ge\lceil n/r\rceil ,
\]
矛盾。这一排圈不需假设 $\mathcal H$ 有正的秩函数，也不需预先控制纤维数。

## 4　提升标号数的精确值

任意有限个 $L_i$ 可按无圈次序排列，Euler 配对在它们及其次层 $RL_i$ 上是单位上三角。故由 $\operatorname{rank}K_0(\mathcal C)=2\operatorname{rank}K_0(\mathcal H)<\infty$，$\mathcal L$ 必有限。两层在 $D^b(\mathcal C)$ 中为例外序列。其右正交为零，因为对任何上同调项 $Y$，$D(L_i,Y)=\operatorname{Ext}^1(RL_i,Y)=0$，由 (2)(3) 得 $Y=0$。这里用遗传性分裂有界复形。逆序评价取锥即得生成。故
\[
             |\widetilde{\mathcal Z}/G|
                      =|\mathcal L|=\operatorname{rank}K_0(\mathcal H).
 \tag{4}
\]
这是两套系统共同的总数，尚须扣回轨道重数。不能仅由 (4) 将覆盖下的标号逐个认作原标号。

## 5　用两端 Hom 和单模间的扩张消去纤维权重

取同一个正整数 $a$ 使 $\nu^a$ 在两套系统上均逐个固定。对 $\nu^a U=U$，记
\[
                  w(U)=|\pi^{-1}(U)/G^a|.
\]
两族的各项权重均为正且有限，由 (4) 和 $G$ 在不可分解对象上自由作用。每一族均有
\[
        \sum_{U\in\mathcal Z}w(U)=a\operatorname{rank}K_0(\mathcal H).
 \tag{5}
\]
同样 $w(\Omega U)=w(U)$，因为 $[-1]$ 与 $G$ 交换且对应 $\Omega$。

若 $U,V$ 固定且权重有限，取各自的 $G^a$ 代表集 $P_U,P_V$，有
\[
 \begin{aligned}
 w(U)h(U,V)
  &=\sum_{X\in P_U,\,Y\in P_V}\sum_{j\in\mathbb Z}
        \dim\operatorname{Hom}_{\mathcal D}(X,G^{aj}Y)\\
  &=w(V)h(U,V).
 \end{aligned}
\]
第一式用 (1) 的靶纤维式，第二式把 $G^{aj}$ 反移到源并用源纤维式。故每条非零 Hom 连起的两项权重相等。普通箭图的相邻单模满足某个 $h(\Omega S_i,S_j)>0$，故所有普通单模权重相同，利用连通性。每个对端标号都有来自某个普通单模的非零稳定箭，因为无投射项代表的底嵌入在稳定商中非零。故两族全部权重是同一正整数。将 (5) 除以它，得 $s(A)=s(B)$。

该证明只在 $\mathcal T$ 内比较两套系统。抽象族若也满足 §1 的有界性和 $\nu$ 稳定性，同样得到等数。对于多个块，按各连通表示无限块分别处理。稳定孤立对象不参与上述置换比较。


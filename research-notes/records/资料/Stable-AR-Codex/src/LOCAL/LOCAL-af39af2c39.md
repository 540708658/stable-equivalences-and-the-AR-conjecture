# 项目 2 的连续合痕、递推和删点

2026-12-16 暂停稿。依据 P2-0087、StAR-2.zip 内 outputs/QH-AR-tails.tex 第 261–280、517–580 行和 work/results-log.md 第 124–128 行。以下把条件和推导分开，尤其保留最后一个尚未解决的秩问题。

## 1. 高次合痕所给出的列

工作在稿中双向添点后的自入射代数上，$F:A\text{-mod}\to B\text{-mod}$ 取未平移的 Morita 型稳定等价的正合实现。令 $n=n(A),m=n(B)$，$L$ 取 $FS_i$ 或 $B$ 的单模 $T_b$，混取时须去同构重复。令 $X_u=\Omega_B^u L$，$D=B/\operatorname{soc}B$。在稿中所用的星形点 $g$ 和箭数 $r\ge5$ 等条件下，关键输入为

- 对 $u\ge1$，$W_u=\operatorname{soc}X_u=\operatorname{soc}P_{u-1}$，其中 $P_{u-1}$ 是 $X_{u-1}$ 的 $B$-投射覆盖源。$W_u\subseteq JX_u$，且 $W_u\to X_u$ 经 $\operatorname{add}(Dg)$ 分解。
- 对连续两层 $s,s+1$，$s\ge3$，需要所有所选项之间的 $\operatorname{Ext}^1_D$ 消失，由一次 $D$-合痕到所选项的箭经 $D$-投射分解，且各项互不同构。原定理 9 的表述只取像族。混取还要用前文对两类初始项的交叉消失和跨层不重合，不能只引用该定理的数字。

将所选两层之和记为 $U$，$Z=\operatorname{basic}(D\oplus\Omega_D U)$。则对 $X\mid U$，$Y_X=\operatorname{Hom}_D(Z,X)$ 有长度至多一的投射分解，由 $X$ 的覆盖列施 $\operatorname{Hom}_D(Z,-)$ 得到。上述消失性给 $\operatorname{Ext}^1(Y_U,Y_U)=0$。这里 $D$ 是生成元，故可表模能区分标号。稿中通向 $g$ 的箭模底后杀掉根基，在每个投射顶上仍作用非零，故核中没有投射直和项。

因此列 $([P_X^D],-[\Omega_D X])$ 在不可分解直和项的自由群上有理线性无关。若有整关系，按正负分组，两侧分解在两次数的项各自同构。消失性说明各自微分在同一仿射 Hom 空间中的基变换轨道是开的，两个非空开集相交，余核同构，矛盾。这里用到的是实际直和项重数。改用组成重数会丢掉信息。

## 2. 末条递推可以推出，且不要求矩阵可逆

记 $T$ 为取顶重数，$\iota$ 为把重数送到半单模类，$\Pi$ 为从投射顶到投射底的置换，$\omega$ 为 $\Omega_D$ 在按直和取关系的群上的算子。写
\[
 p_u=[\operatorname{top}X_u],\quad k_{u+1}=[X_{u+1}/W_{u+1}],\qquad g_u=(p_u,k_{u+1}).
\]
把全部核坐标统一改成正号不影响独立性。先有 $\Omega_D X_u=X_{u+1}/W_{u+1}$。对 $l\ge1$，由 $W_l\subseteq JX_l$ 得到同一覆盖源，再由 $W_l\to X_l$ 可沿覆盖提升得到分裂列
\[
 0\longrightarrow\Omega_D X_l\longrightarrow\Omega_D(X_l/W_l)\longrightarrow W_l\longrightarrow 0 .
\]
故 $k_1=\omega[L]$，$p_{u+1}=Tk_{u+1}$，$k_{u+2}=\omega k_{u+1}-\iota\Pi p_u$。特别
\[
 g_{u+1}=\begin{pmatrix}0&T\\-\iota\Pi&\omega\end{pmatrix}g_u .
\]
若 $g_0,g_1$ 全体有关系，施同一个算子的 $s$ 次幂即得 $g_s,g_{s+1}$ 的关系。由此能把已证的满列秩拉回零层。一般自入射代数上没有上述分裂保证。

## 3. 只删去一个星形点

取 $e=1-g$，$C=eBe$，$D_0=C/\operatorname{soc}C$。此处需要 $g$ 为 Nakayama 置换不动点，$D$ 由 $D_0$ 加上与 $g$ 相接且双向被根基杀掉的新箭及环，初始项或在 $g$ 处为零或为 $T_g$。令 $\Delta$ 按列记录新箭，$\omega_0$ 为 $\Omega_{D_0}$ 并在 $T_g$ 取零。对旧模补零和 $T_g$，比较投射覆盖即有 $\omega=\omega_0+\iota\Delta T$。只需在这些模及其直和上使用。

以 $k-\iota\Delta p$ 替换第二分量。对旧 $L$ 令 $p=T[L], W=\omega_0[L]$。按旧顶、$g$ 顶、旧核、$g$ 单核排列，两列为
\[
 (p,0,W,0)^{\mathsf t},\qquad
 (TW,\Delta_{g,e}p,\omega_0W-\iota\Pi p,0)^{\mathsf t}.
\]
$T_g$ 的两列为 $(0,1,0,0)^{\mathsf t}$ 和 $(\Delta_{e,g},\Delta_{g,g},0,-1)^{\mathsf t}$。用最后一行和第二行消元，余下矩阵为
\[
 \begin{pmatrix} p&TW\\ W&\omega_0 W-\iota\Pi p\end{pmatrix}_{L}.
\]
因此在混取的高次列独立性成立时，此矩阵仍满列秩。若两族重合 $c$ 项，原有 $n+m-c$ 个标号，删去 $T_g$ 后顶和单核最多给 $2(m-1)$ 行，故非单核部分必须贡献至少 $2(n-c)$ 的秩。这里的 $C$ 还保留另一次添点的影响。对单独像族也不能未经检查就借用 $T_g$ 两列消元。

## 4. 一个排除直接再删点的例子

本次检验取原代数 $A=B=k[x]/(x^3)$，稳定等价取 $\Omega_B$，它可由正则双模的合痕张量实现，逆取余合痕。确实双模覆盖列在两侧分别分裂，张量后给出稳定合痕，包络代数自入射，张逆向双模并用 Schanuel 引理即可消去投射双模项。

唯一单模为 $T$，其像为 $X=B/(x^2)$，二者不同构。若未经添点就要求第 3 节的混合矩阵满秩，则 $D_0=k[x]/(x^2)$，$\Pi=1$，$\omega_0[T]=[T]$，$\omega_0[X]=0$。非零行只有顶和 $T$，四列按 $T_0,T_1,X_0,X_1$ 排列为
\[
 \begin{pmatrix}1&1&1&0\\1&0&0&-1\end{pmatrix}.
\]
秩为二。故一般原始输入不满足这种混合满秩。该例两端单模数相等，单取像族的两列也仍独立。它既不否定添点后的定理，也不否定单取像族的可能加强。

**续研入口。** 先单取像族。按原稿 (21) 将列写作顶 $P$、单核 $U$、非单核 $V$。要得到 $n\le m$，需控制 $\dim V(\ker P\cap\ker U)$ 不超过 $2m-\operatorname{rank}\binom P U$。用维数或组成因子代替 $V$ 不足以给出此上界。再加第三层会遇到层差二的一次 Ext，任意长区间的另一构造又加入了原像标号，不能把这两种估计合用。

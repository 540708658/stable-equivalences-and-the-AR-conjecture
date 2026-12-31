# 有界周期管的整斜率恰是一支原始检测

项目 2，2026 年 12 月 28 日。研究证明，待独立复核。代数闭域 $k$，有限维基本 tame 自入射代数 $D$ 的表示无限连通块，右模。$H$ 表示稳定 Hom，$h=\dim_k H$，$r_f(X)=\mathrm{rk}\,H(X,f)$。不用曲面、等轨长、代数周期或管标准性。

## 1　结论

取一条稳定管 $\mathcal C$，秩 $r$，$N_n$ 为第 $n$ 层的整轨和。假设

\[
       \text{(B)}\qquad h(N_n,P)\text{ 对每个固定的平移周期对象 }P\text{ 有界}.
\]

记 $\chi_\mathcal C(f)=\lim_{n\to\infty} r_f(N_n)/n$。则存在一列 $y$ 属于 tame [第 142 稿 §1](../../tame/142-saturated-families.md) 的清单 $\mathscr H_D$，使

\[
                    \boxed{\ \chi_\mathcal C(f)=\chi_y(f)
                                  \quad\text{对每支稳定箭 }f.\ }       \tag{1}
\]

更精确地，可在每个有限测试组上同时用一个约化不可分解模实现该斜率，其顶与根基固定的满射空间中轨道余维为一，且可避开任意有限多个同构类。结合第 142、145 稿的独立性与内在性，$y$ 唯一，管到方向的映射与合痕、Nakayama 函子相容。没有断言不同管对应不同方向。

这把 tame [第 165 稿 (4)](../../tame/165-tube-ranks.md) 的非负整分拆压到一项一次。证明不用那里的分拆存在性或平方根逼近。关键是把长管做成一个形式参数族，估计其一般纤维上能经固定对象分解的稳定箭。对合痕保持的管，单用全体稳定箭的维数会多出一倍。

## 2　所需网格事实

按下降箭编号 $U_{i,n}$，$i\in\mathbb Z/r$，$n\ge1$。下降 $b_n$ 保持编号，上升 $a_n$ 使编号加一，$\tau$ 使编号减一。各箭可取到

\[
   U_{i,n}\xrightarrow{(b_n,a_n)^t} U_{i,n-1}\oplus U_{i+1,n+1}
        \xrightarrow{(a_{n-1},-b_{n+1})}U_{i+1,n}
\]
为几乎分裂三角前两箭，$U_{i,0}=0$。见[周期管稿 §2](StAR-tame-all-periodic-corners-2026-12-28.md)。那里选箭也可逐个编号做。在已有较低诸层时，先指定单支 $b_n$，用不可约箭首项补成极小左几乎分裂箭。任何 $U_{i,n-1}\to U_{i+1,n}$ 均经已选的 $a_{n-1}$，由较低网格归纳。故中项低处到末项的那支箭是 $a_{n-1}$ 后接末项自同构，可以调整到指定值。

以下取 $V_l=U_{0,rl}$。有

\[
   r_f(V_l)=l\chi_\mathcal C(f)+O_f(1),\qquad
   h(\Omega V_l,V_l)=l(1+[\Omega\mathcal C=\mathcal C]).             \tag{2}
\]

第一式由第 165 稿 §1 的逐点双缺额公式。当 $u=r_f$ 时 $u(\beta\delta_V)=\delta_V(\tau^{-1}\beta u)$，$\beta u$ 只含有限项。写 $u_{i,n}=u(U_{i,n})$，则高层有 $u_{i+1,n+1}-u_{i+1,n}=u_{i,n}-u_{i,n-1}$。每过 $r$ 层各点增长相同，等于整层的一次斜率。第二式用 $h(\Omega V_l,V_l)=h(V_l,\tau V_l)$。固定 $Y=\tau V_l$，上述递推对 $u=h(-,Y)$ 在 $1\le n<rl$ 无缺额，因为 $Y,\Omega Y$ 都处在第 $rl$ 层。故第 $rl$ 层各点值相同，等于整层的 $1/r$。条件 (B) 与[周期管稿 (11)](StAR-tame-all-periodic-corners-2026-12-28.md) 给整层值 $rl(1+[\Omega\mathcal C=\mathcal C])$。

对任一固定 $D$ 模 $T$，记 $[T]_H$ 为稳定范畴中经 $\operatorname{add}T$ 分解的空间。我们需要

\[
              \dim_k[T]_H(\Omega V_l,V_l)\le l+O_T(1).              \tag{3}
\]

若合痕送到另一管，用 (2) 即得。若保持本管，模无限根基 $\mathfrak a$ 以后，$\Omega V_l\to V_l$ 的空间恰有 $l$ 维。由[管上长链稿 §2](StAR-tame-tube-flags-2026-12-28.md) 的路径基，从指定起点先降后升，上升次数在 $0,\ldots,rl-1$ 之中只取一个同余类。因此无限根基本身维数为 $l$。模去它以后经 $T$ 的像有界，因为从高层到固定 $T$ 及反方向的商空间维数都有界，取其乘积即可。证毕。

## 3　用投射补项实现相容的普通短列

置 $R=k[[t]],\ K=k((t)),\ R_l=R/(t^l)$，$D_R=D\otimes_k R$，其余下标同理。存在有限自由的 $R$ 模 $L$，带相容的右 $D$ 作用，使
\[
                      L/t^lL\simeq V_l\oplus P_l
                       \quad\text{作为 }D\text{ 模},                 \tag{4}
\]
其中 $P_l$ 投射。此处允许 $P_l$ 增长。

先将各 $U_{i,n}$ 加投射项成为 $\widetilde U_{i,n}$，把 §2 的网格提升成普通短正合列，保持每支已选稳定箭，且所有 $a$ 单、所有 $b$ 满。第零层为零，第一层不加项。已选到第 $n$ 层时，写 $X,Z$ 为当前网格首末项的加项版本，$Y$ 为已知较低项的加项版本。已经有 $b:X\twoheadrightarrow Y$ 和 $a:Y\hookrightarrow Z$。取普通几乎分裂短列，首末两侧以分裂列补投射项，得
\[
                 0\longrightarrow X\xrightarrow{\alpha} E
                               \xrightarrow{\beta} Z\longrightarrow0 .
\]
使它在稳定范畴中按 §2 的选箭识别。这可行，因为几乎分裂三角唯一到同构，稳定首末项的自同构在不可分解非投射项上能提升成普通自同构。

按稳定分解取低项投影、包含的普通代表 $\rho:E\to Y,\ \iota:Y\to E$。先使 $\rho\alpha=b,\ \beta\iota=a$ 在普通模上成立。两处差都经投射，第一处沿 $\alpha$ 用内射性延拓，第二处沿 $\beta$ 用投射性提升，不改稳定类。此时 $1-\rho\iota$ 仍经过投射内射，故沿单射 $a$ 延拓得 $q:Z\to Y$，可取 $q$ 经投射，$qa=1-\rho\iota$。用 $\rho+q\beta$ 替换 $\rho$，便同时有 $\rho\iota=1$。这一步保障前一个网格的两支箭都不必改动。

取 $\ker\rho$ 为新高项，以稳定类识别其非投射项，得到所需网格。新上行箭为单射，因为其核经 $b$ 映入 $\ker a=0$，再由 $\alpha$ 单得零。新下行箭是满射，因为 $\beta$ 满且已知 $b$ 满，可用 $\alpha$ 消去原像的低项分量。逐层独立完成。

在整层直和上置 $T_n=a_{n-1} b_n=b_{n+1}a_n$，各箭与 $T$ 相容，$T_n^j$ 等于先降 $j$ 层再升 $j$ 层。各加项后的普通维数 $d_{i,n}$ 满足
\[
                d_{i,n}=\sum_{j=0}^{n-1}d_{i-j,1}.
\]
这是短列给出的一阶差递推。记 $d=\sum_i d_{i,1}$。在 $\widetilde U_{0,rl}$ 上 $t=T_{rl}^r$ 保持编号，$t^l=0$，且 $t^j$ 秩恰为 $(l-j)d$，因为下降满、上升单。故这是自由秩 $d$ 的 $R_l$ 模。下降 $r$ 次的满射与 $t$ 交换，并由维数给出模 $t^{l-1}$ 的商。逐次提升一组基并取逆极限即得 (4)。

## 4　从一般纤维到长管的秩比较

对 $R$ 自由、有限秩的两个 $D_R$ 模 $E,G$，用下标 $l$ 表示模 $t^l$，用下标 $K$ 表示一般纤维。稳定 Hom 一律指模去经相应代数的有限生成投射模分解的箭。两条比较为

* 对固定 $D$ 箭 $f$，有 $r_f(E_l)=l\operatorname{rk}_K H_{D_K}(E_K,f_K)+O_f(1)$，左边用忘掉 $t$ 的 $D$ 模。
* 对有限批 $D_R$ 箭 $g_j:E\to G$，若其一般纤维在稳定 Hom 中的张成维数为 $s$，则在 $H_{D_{R_l}}(E_l,G_l)$ 中它们的 $R_l$ 张成空间的 $k$ 维数为 $ls+O(1)$。

第二条直接用离散赋值环上的矩阵。取固定有限自由 $D_R$ 模到 $G$ 的满射，其模 $t^l$ 仍满。所有过投射箭由到这个自由模的模同态后接满射给出。模同态是有限个矩阵元的线性方程组的核。任意固定矩阵 $A,B$ 在模 $t^l$ 后有
\[
       \dim_k A_l(\ker B_l)=
               \operatorname{rk}_k\binom{B_l}{A_l}-\operatorname{rk}_k B_l .
\]
右边按 Smith 形为一般纤维上对应维数的 $l$ 倍加有界项。将过投射像加上 $\sum_j R_l g_j$ 后的维数减去原维数即得。这里不要求核与约化交换。

第一条先用 $R_l$ 的配对 $\lambda_l(xy)=[t^{l-1}]xy$。对任意固定 $Z$ 有
\[
       \operatorname{Hom}_{D_{R_l}}(E_l,Z\otimes R_l)
              \xrightarrow[\sim]{1\otimes\lambda_l}
                    \operatorname{Hom}_D(E_l,Z).
\]
对 $Z$ 的固定投射盖也用同一式，故它识别两种过投射像，且自然于 $f$。再以同一矩阵秩论证，取 $f$ 后复合像加上靶端过投射空间的维数差即可。由 (2)(4) 得
\[
                \operatorname{rk}_K H_{D_K}(L_K,f_K)
                                      =\chi_\mathcal C(f).           \tag{5}
\]

## 5　只计经固定对象的箭

取自由 $D_R$ 模到 $L$ 的有限满射，核 $N$ 仍为有限自由 $R$ 模，模 $t^l$ 后仍正合。因此 $N_l$ 忘掉参数以后稳定同构于 $\Omega V_l$。对任一固定 $D$ 模 $T$ 证明
\[
                     \dim_K[T_K]_H(N_K,L_K)\le 1.                   \tag{6}
\]
在左边选 $s$ 个稳定线性独立的复合 $v_j u_j$，$u_j:N_K\to T_K$，$v_j:T_K\to L_K$，可清分母使两支箭均整。多个直和项的复合可拆成经单份 $T_K$ 的复合之和后取基。

用下式从 $D$ 同态得到 $D_{R_l}$ 同态
\[
                \mathcal A_l(g)=\sum_{i=0}^{l-1} t^i g t^{l-1-i}.
\]
两侧乘 $t$ 得到相同结果。若 $g$ 在 $D$ 上经投射 $P$ 分解为 $wv$，上式在 $D_{R_l}$ 上经 $P\otimes R_l$ 分解，第一支为 $x\mapsto\sum_i v(t^{l-1-i}x)\otimes t^i$，第二支为 $p\otimes t^i\mapsto t^i w(p)$。故它下降到稳定空间。

对 $0\le a<l$ 取下面这支经固定 $T$ 的普通 $D$ 箭
\[
       N_l\xrightarrow{\bar u_j}T\otimes R_l
          \xrightarrow{1\otimes\lambda_l}T
          \xrightarrow{x\mapsto x\otimes1} T\otimes R_l
          \xrightarrow{t^a\bar v_j} L_l .
\]
其 $\mathcal A_l$ 像恰为 $t^a\bar v_j\bar u_j$。这是系数逐个重建，没有乘上 $l$，特征任意。用 §4 第二条和 (3) 得
\[
            ls+O(1)\le\dim_k [T]_H(N_l,L_l)\le l+O_T(1).
\]
让 $l$ 趋于无穷即得 (6)。不能把一般纤维的箭直接约化后宣称在忘掉参数的稳定空间中仍独立。此处只用上述有明写原像的线性映射。

## 6　一次原始性

设 $J=\operatorname{rad}D$，$S$ 为普通单模各一份之和。记
\[
 e(M,M)=\dim\operatorname{im}
 \big(\operatorname{Ext}^1(\operatorname{top}M,MJ)
                            \longrightarrow\operatorname{Ext}^1(M,M)\big).
\]
这个量对投射项为零，并在直和时包含各对角贡献。它由经 $\operatorname{add}\Omega S$ 分解的 $\Omega M\to M$ 给出，还要求第二支箭能落入根基。因此取 $T=\Omega S$，(6) 给 $e(L_K,L_K)\le1$。

回到 $k$。对任意有限批固定箭，都存在 $k$ 上的约化模 $M$ 满足该批 $r_f(M)=\chi_\mathcal C(f)$、$e(M,M)\le1$，且 $\dim_k M\le d$。确实可先在维数 $d$ 的普通模簇上保持这些条件。秩条件均可构造，稳定秩用 §4 所列的线性方程，$e$ 可按顶及根基维数分层用投射盖或扩张复合的线性方程。条件在 $K$ 上有点，故在代数闭域 $k$ 上有点。再去掉投射项即可。$\chi_\mathcal C$ 非零，因为若所有单模恒等测试斜率为零，(2) 使 $V_l$ 的顶有界，维数便有界，与 (2) 的第二式矛盾。取一支非零测试固定加入。还可避开任意指定的有限批非投射不可分解项，因为检测其直和重数的 AR 连接箭在 $V_l$ 上最终秩为零。

说明为何这一步强迫一次一般分拆。按 tame [第 13 稿所用的有限性](../../tame/13-cross-audit.md)，$\operatorname{ind}\operatorname{Fac}J$ 有限，故维数不超过 $d$ 的模的状态
$y=(\operatorname{top} M,\langle MJ\rangle_\oplus)$ 只有有限多个。对每一状态，取投射盖 $Q$ 和指定根基 $R'$，以满射 $QJ\to R'$ 的开集 $F_y$ 参数化模。$\operatorname{Aut}(Q)\times\operatorname{Aut}(R')$ 轨道恰为同构类，轨道余维为 $e(M,M)$。具体地，轨道映射的微分为 $(a,b)\mapsto b f-f(a|_{QJ})$，稳定子群是相应线性核的开集，故轨道维数为微分秩。余核公式见 tame [第 131 稿 (4)](../../tame/131-cut-ideal.md)，也可将 $QJ\to R'$ 限制到 $\Omega M$ 并接入 $M$，零扩张像恰能先扣掉从 $Q$ 提升的项再经 $f$ 分解。

每个状态至多一个开轨道，故可一次排掉维数界内所有 $e=0$ 的不可分解项。余下的 $M$ 非零且 $e\le1$，只能不可分解且 $e=1$。在有限多个状态中存在同一个 $y$，可应对任意有限测试组并避开任意有限同构类，否则合并各自的反证测试组即矛盾。对固定测试组，这批见证在 $F_y$ 内既可构造又含无穷多个余维一的轨道，因而稠密。确实真闭子集只有有限多个余维一不可约分支，每个至多容纳一个稠密轨道。故一般模不可分解且轨道余维一，各支箭的一般值为 (5)。由 (B) 对每个固定周期模有一般正交性，反向用 Serre 对偶。于是 $y\in\mathscr H_D$，(1) 得证。

**依赖和边界。** §2 使用了逐点双缺额公式与模无限根基路径基，§6 需要已知端的清单有限性。上述证明不把任意周期管视为满足 (B)，不将参数族通过加性等价逐点传送，不要求泛点的端环为域。还没有由 (1) 推出单模总数。

## 7　删点的直接数界

令 $A$ tame 自入射，$D=eAe$ 为非空 Nakayama 稳定角，$O$ 为外点，$W_j=e_jAe$，$\pi$ 为投射顶到底置换。先不要求 $S_j,\ j\in O$ 周期。只在 $D$ 的表示无限块上取 $W_j$ 所在的管。以 $\sigma$ 记 $\Omega$ 对 $\mathscr H_D$ 的作用。令 $E$ 为这些管的 (1) 所给方向在 $\sigma$ 下的闭包。则

\[
 \begin{aligned}
       \operatorname{supp}m_D^\pm(Pe)&\subseteq E
                         &&(P\text{ 在 }A\text{ 上平移周期}),\\
       \#(E/\sigma)&\le 2\,\#(O/\pi),\qquad
                  |E|\le4|O| .                                     \tag{7}
 \end{aligned}
\]
每删一条轨道的第二个上界也可单独按轨长计入。这里 $\Omega^2$ 在方向上为 $\nu^{-1}$，$W_j$ 经 $\nu$ 重排到同一外点轨道，故每个外点代表只需计入它实际接触的至多两条管，及其一次合痕，见[管上长链稿 (1)](StAR-tame-tube-flags-2026-12-28.md)。若外点全周期且删点间无箭，包括无环，按[投射心稿](StAR-tame-periodic-heart-2026-12-28.md)每点至多一条，上述常数改为一和二。

第一式使用[周期传递稿 §§3–4](StAR-tame-periodic-transfer-2026-12-28.md) 和第 165 稿 §5 的增长存在性。更具体地在正向取 $\nu^n P$ 作初项，比较 $\tau_D^n(Pe)$ 与 $(\tau_A^n P)e$。三角中后者有界，故将首项换成比较锥的相应移位，在每支固定箭上的秩只改有界量。锥的项数有界，准长可线性增长。每条管的单项按 (2) 及逐点网格，贡献为准长除以管秩再乘该管对应的单一 $\chi_y$ 加有界量。负向同理。若有若干管给同一方向，先相加再取极限。对每个方向 $y$，这些归一化准长之和除以 $n$ 的极限恰为 $m_{D,y}^\pm(Pe)$，无需选择子列，因为清单各函数线性独立，可取有限批箭作左逆。特别，一条动管不能以重数在不同方向间拆开。

若外点全周期，置 $J$ 为[幺半群复核稿 (1)](StAR-tame-corner-tests-audit-2026-12-28.md) 的保留方向。由 tame 第 154 稿 (2)，增长支撑还在 $\mathscr H_D\setminus J$ 中，因 $J$ 对 $\sigma$ 稳定且其测试都在 $Pe$ 上为零。故
\[
  \dim_{\mathbb Q}\langle m_D^\pm(Pe):P\ \text{平移周期}\rangle
                    \ \le\ |E\setminus J|.
\]
若 $E\subseteq J$，全部周期限制都周期，由第 142 稿检测即得幺半群满射。**尚不能反推每个失去的方向都在 $E$ 内。** 某个一般族在 $Pe$ 上的恒等测试为正，与该族作为平移增长项出现，逻辑方向不同。(7) 也不将方向数当作单模数。

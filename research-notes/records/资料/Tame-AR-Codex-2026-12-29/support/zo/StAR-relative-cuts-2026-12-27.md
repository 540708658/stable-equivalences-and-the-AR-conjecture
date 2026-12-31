# 同时抽层、真切分与实际补项

项目 2，2026 年 12 月 27 日。使用[相对缺额稿](StAR-relative-defect-2026-12-27.md)与[补项稿](StAR-relative-corrections-2026-12-27.md)的记号。假设 1、2，在讨论非自入射反例时另加 3。下面所有零项、核与余核都在普通模中取。

## 1　同时用一族相对箭

设 $Z$ 约化。对每个 $i$ 在 $H(Z,X_i)$ 取 $a_i$ 支线性无关的箭，合并任意普通代表为 $g:Z\to X^a$。则 $P'=P(\operatorname{coker}g)\in\mathcal P$。确实，当 $X_i=S_v$ 且 $v\notin T$ 时，没有其他标号以 $S_v$ 为顶。该重数块的独立性保证顶映射满。取覆盖沿 $X^a\to\operatorname{coker}g$ 的提升，合并为普通满射，得短列
\[
                     0\to Z'\to Z\oplus P'\to X^a\to0.
\]
$\operatorname{top}P'$ 到 $\operatorname{top}X^a$ 的映射模掉 $\operatorname{im}(\operatorname{top}g)$ 是同构，故核在 $P'$ 上的投影落在根基内。若核有非零投射内射项，它嵌入中项必分裂，然而在 $P'$ 上的分量落在根基内，在 $Z$ 上的分量也不能分裂单，与局部端环矛盾。故 $Z'$ 约化。

相对正交和各组独立性给出 $l=0$，所以 $k=0$。两条缺额公式同时给出
\[
                 d(Z')=d(Z)-a,\qquad
                 \beta(Z')=\beta(Z)-[P']_\oplus.                   \tag{1}
\]
$P'$ 的各重数是 $\operatorname{top}g$ 逐点的余核维数。经投射内射的两约化模间的箭在顶和底上都为零，因而这批重数不依赖代表。

对偶地，同时取各 $H(X_i,Z)$ 中独立的箭，合并成 $f:X^b\to Z$。则 $I'=I(\ker f)\in\mathcal P$。补此项得单射 $X^b\to Z\oplus I'$，余核 $Z''$ 约化，并有
\[
                d(Z'')=d(Z)-b,\qquad
                \beta(Z'')=\beta(Z)-[I']_\oplus.                   \tag{2}
\]
$I'$ 的重数由 $\operatorname{soc} f$ 逐点的核维数给出。

对全部基使用 (1)(2)。对 $v\in T$、$w=\pi v$，定义
\[
\begin{split}
 A_v(Z)&=\ker\left[\bigoplus_i H(Z,X_i)\otimes H(X_i,S_v)
                                      \longrightarrow H(Z,S_v)\right],\\
 D_w(Z)&=\ker\left[\bigoplus_i H(S_w,X_i)\otimes H(X_i,Z)
                                      \longrightarrow H(S_w,Z)\right].
\end{split}
\]
箭都是普通复合模掉 $[\mathcal P]$。则
\[
 \beta_v(Z)=\dim A_v(Z)+\beta_v(Z')
           =\dim D_w(Z)+\beta_v(Z'').                              \tag{3}
\]
这由 (1) 的顶取对偶及 (2) 的底直接得到。两端的迭代都严格降低非零模的最短长度。因而 $\beta_v(Z)$ 也是沿任一个方向反复抽整层时各次复合核的总维数。不能把两个方向的首项直接相加。对未匹配 $S_u$，右边两种复合均为零，故
\[
 (R_*)_{vu}\ge
 \max\left\{\sum_i s_{ui}t_{vi},\ \sum_i t_{ui}s_{\pi v,i}\right\},
 \qquad t_{vi}=[\operatorname{top} X_i:S_v],\ s_{vi}=[\operatorname{soc}X_i:S_v].
\]

## 2　真子模的两次比较

给任意 $0\ne U\subsetneq X_i$，令 $W=X_i/U$。因 $P(X_i),I(X_i)\in\mathcal P$，也有 $P(W),I(U)\in\mathcal P$。非零包含 $U\to X_i$ 在底上非零，投影 $X_i\to W$ 在顶上非零。因此分别可用 (1)(2)，所得普通核是 $\Omega W$，余核是 $\Sigma U=I(U)/U$。此处 $\Omega,\Sigma$ 只是具体模的记号。于是
\[
\begin{array}{ll}
d(U)-d(\Omega W)=\mathbf e_i,&
       \beta(U)-\beta(\Omega W)=[P(W)]_\oplus,\\
d(W)-d(\Sigma U)=\mathbf e_i,&
       \beta(W)-\beta(\Sigma U)=[I(U)]_\oplus .                      \tag{4}
\end{array}
\]
还有自然同构 $H(X_j,\Omega W)\simeq H(X_j,U)$，由 $k=0$ 得单性，满性用 $H(X_j,U)\to H(X_j,X_i)$ 为零。确实，非零复合会使真包含有普通右逆。若某支箭复合到 $X_i$ 后经 $\mathcal P$，将分解沿 $U\oplus P(W)\to X_i$ 提升再扣掉，即落在核内。对偶有 $H(\Sigma U,X_j)\simeq H(W,X_j)$。

(4) 的 $d$ 部分在自入射、有实际稳定等价时见[先前的真切分稿](StAR-propercut.md)。这里新增的是直接的相对证明、两次补项的实际同构类以及它们对任意独立箭族的版本。

## 3　两端同时抽层时的交叠项

进一步设 $Z$ 约化且无 $X_i$ 直和项。取全部基，令
\[
 a_i=\dim H(Z,X_i),\qquad b_i=\dim H(X_i,Z).
\]
对 $v\in T$，选定 $S_{\pi v}\simeq\operatorname{soc}P_v$ 和 $P_v/JP_v\simeq S_v$。有一张双线性配对
\[
                   A_v(Z)\times D_{\pi v}(Z)\longrightarrow k       \tag{5}
\]
以及一个约化模 $Z_0$。以 $\lambda_v(Z)$ 记 (5) 的秩，则
\[
\boxed{\begin{aligned}
 d(Z)&=a+b+d(Z_0),\\
 \beta_v(Z)&=\dim A_v(Z)+\dim D_{\pi v}(Z)
                           -\lambda_v(Z)+\beta_v(Z_0).
\end{aligned}}                                                       \tag{6}
\]
先抽相对顶再抽相对底，或相反顺序，得到同构的 $Z_0$。这里的顶、底只指 §1 的全部基操作。交叠项不要求非退化配对。

**构造。** 先用 (1) 得 $(g,v_0):Z\oplus Q\to X^a$，核 $Z'$，其中 $Q=P(\operatorname{coker}g)$。任意 $X_j\to Z\to X_i$ 的相对复合为零，否则 $Z$ 含 $X_i$ 直和项。按 §2 的提升论证，投影诱导
\[
                         H(X_j,Z')\simeq H(X_j,Z).
\]
故可在 $Z'$ 上取全部对应基的代表 $F:X^b\to Z'$。把它看进 $Z\oplus Q$，写为 $(f,h)$。

经选定的基，$c\in A_v(Z)$ 是满足 $cg=0$ 的普通箭 $c:X^a\to S_v$。这等价于相对为零，因为从约化模到普通单模没有非零的投射内射因子化。映射 $c\mapsto cv_0$ 将 $A_v(Z)$ 同构到 $\operatorname{Hom}(Q,S_v)$，可在顶上直接计算。同样 $u\in D_w(Z)$ 是满足 $fu=0$ 的箭 $u:S_w\to X^b$，其中 $w=\pi v$。于是 $Fu=(0,hu)$。

在 $\operatorname{Hom}(Q,S_v)$ 与 $\operatorname{Hom}(S_w,Q)$ 间，按 $Q$ 的 $P_v$ 重数空间取行列配对。即用一个 $Q$ 的不可分解分解，分别读出顶和底的系数，再将同一份对应的系数相乘求和。该配对与分解无关，因为投射内射模之间的根基箭在顶和底上均为零，同型标量块在两处作用相同。注意这不是 $S_w\to Q\to S_v$ 的普通复合。用 $cv_0$ 和 $hu$ 作配对即定义 (5)。

**独立性。** 固定 $(g,v_0)$ 时，改变 $F$ 的代表不改变它在底上的作用。若换成另一组代表和补项 $(\tilde g,\tilde v_0):Z\oplus\widetilde Q\to X^a$，保持相对基不变，则有同构 $t:Z\oplus Q\to Z\oplus\widetilde Q$，使
\[
       (\tilde g,\tilde v_0)t=(g,v_0),\qquad
                       \underline t=\underline {1_Z}.
\]
在 $Z$ 上沿第二个满射提升 $g-\tilde g$ 的投射内射分解并加回 $Z$ 的包含，在 $Q$ 上直接提升 $v_0$。所得 $t$ 的 $Z,Z$ 块在顶上为恒等，$Z$ 到 $\widetilde Q$ 在顶上为零，$Q$ 到 $\widetilde Q$ 的块在顶上由两个覆盖到 $\operatorname{coker}(\operatorname{top} g)$ 的识别给出同构，故 $t$ 可逆。它识别两个核。$Q$ 到 $Z$ 在底上为零，故 $hu$ 依照该同构的投射内射块换基，$cv_0$ 逆向换基。改变基时，$X^a,X^b$ 分别按对应标量块换基，得到原来两个无基坐标核上的同一配对。改变 $P_v$ 的顶底标定只乘非零标量。

**秩与余项。** 将 (2) 用到 $F:X^b\to Z'$ 上，所得余核为 $Z_0$。$D_w(Z')$ 就是 $D_w(Z)$ 在 $u\mapsto hu$ 下的核，故其余维恰为 $\lambda_v(Z)$。连续两次应用 (1)(2)，即得 (6)。$Z'$ 的选择无关性已证，(2) 的对偶换基论证给出 $Z_0$ 的选择无关性。

为比较顺序，取 $I=I(\ker f)$ 并延拓包含为 $i:X^b\to I$。有复形
\[
 X^b\xrightarrow{(f,h,i)} Z\oplus Q\oplus I
                  \xrightarrow{(g,v_0,0)} X^a .
\]
首箭单，末箭满。先取末箭的核再取商，是在 $Z'$ 上给 $F$ 补 $I$。因 $\ker F\subseteq\ker f$，比 $I(\ker F)$ 多出的直和项可用内射延拓和剪切分离。故中间同调的约化部分为 $Z_0$，投射内射重数正是 $\lambda_v(Z)$，由两个核的底之差给出。

反过来，存在 $d_1:I\to Q$ 和 $d_2:Z\to Q$ 使 $h=d_1i+d_2f$，因为 $Q$ 内射，先在 $\ker f$ 上延拓，再经 $\operatorname{im}f$ 延拓。剪切后先取首箭余核得到 $Z''\oplus Q$，其中 $Z''=\operatorname{coker}(f,i)$。末箭在 $Z''$ 上由全部相对基给出，理由是 $H(Z'',X_j)\to H(Z,X_j)$ 同构，证明与前面 $Z'$ 的情形对偶，且 $Z$ 上只改了经 $Q$ 的箭。投射覆盖的多余项同样分裂下来。因此中间同调的约化部分也等于反序所得余项，证明两种顺序相容。

每一步先分出所有 $X_i$ 直和项，余者用 (6)，则最短长度严格下降，最终为零。这给出 $\beta$ 在全部中间层上的求和，计算中使用真实复合与顶底配对，不能只由两端重数取代。

## 4　非自入射时恰好 $m=r+1$ 的任意大例族

取任意 $d\ge2$，令 $n=d+1$。取有向圈 $1\to2\to\cdots\to n\to1$，路径按先右后左复合。模掉从各 $i\le d$ 出发的长 $n+1$ 的路及从 $n$ 出发的长 $n$ 的路。于是 $P_i$ 的组成列从顶起依次沿圈向前，$i\le d$ 时长 $n+1$，$i=n$ 时长 $n$。确实较短路径不会包含给定的零路。对 $1\le i\le d$，以 $i$ 结束的最长非零路径长 $n$，故 $P_i=I_i$。$P_n=JP_d$，它不是内射。以 $n$ 结束的最长非零路径长 $n-1$，$I_n$ 不投射。因此 $T=R=\{1,\ldots,d\}$，$\pi$ 恒等，$r=d$。

在 $1,\ldots,d$ 上用 $u^+,u^-$ 表示删掉 $n$ 后的循环后继与前驱。定义 $X_i$ 为从顶 $i$ 沿原圈到 $i^-$ 为止的最短单列模，$i\le d$。即 $X_1$ 长 $d$，其余长 $n$。再取 $X_n=S_n$。每个非单 $X_i$ 的顶为 $S_i$、底为 $S_{i^-}$，每个单模的重数至多一。故普通端环为 $k$，$S_n$ 与各非单项双向 Hom 为零。

若 $i,j\le d$ 不同，则从 $X_i$ 到 $X_j$ 的箭由顶生成元的像决定，维数至多一。$P_j$ 中从 $i$ 开始到单底 $j$ 的末段长度至多 $\ell(X_i)$，因为从 $i$ 向前在回到 $i$ 前最后遇到的旧点是 $i^-$。把 $X_i$ 映满这一末段再接 $P_j\to X_j$ 得非零箭。故所有异标号箭均经 $\mathcal P$ 分解，条件 1 成立。

固定 $u\le d$。沿 $1,\ldots,d$ 的循环次序写 $u=u_0,u_1,\ldots,u_{d-1}=u^-$。设 $Z_j$ 为从原圈的 $u$ 到 $u_j$ 的最短单列模，故 $Z_0=S_u,\ Z_{d-1}=X_u$。对每个 $1\le j<d$，$Z_{j-1}$ 是 $X_{u_j}$ 的非零真末段，且
\[
          \ker(P_{u_j}\longrightarrow X_{u_j}/Z_{j-1})=Z_j.
\]
于是有普通短列
\[
 0\to Z_j\to Z_{j-1}\oplus P_{u_j}\longrightarrow X_{u_j}\to0.
\]
依次拼合得到 $S_u\oplus\bigoplus_{1\le v\le d,\ v\ne u}P_v$ 的普通 $X$ 滤过，$X_1,\ldots,X_d$ 各一次。对 $S_n$ 取自身即可。条件 2 成立，且由 (4) 每一步都最短。

记 $J_d^{\rm all}$ 是全一矩阵。只看前 $d$ 个点和标号，则
\[
 L=K=B=J_d^{\rm all},\qquad
 Q=R_*=J_d^{\rm all}-I_d .
\]
其中 $B$ 用补项稿的转置公式，$Q$ 用异标号箭的计算。于是 $L,K,B$ 在这些点上只剩秩一，$Q,R_*$ 在有理数上满秩。还可直接核对 $A_v(S_u)$ 只在 $v=u^+$ 时一维，$D_v(S_u)$ 只在 $v=u^-$ 时一维。$d=2$ 时这两项相遇，由 (6) 和 $d(S_u)$ 的总长二可得配对秩一。$d\ge3$ 时全部配对为零，(6) 中余项实际需要的补项是除 $u,u^+,u^-$ 之外的所有 $P_v$，各一份。

这里 $m=n=r+1$。它达到非自入射目标下界，**不满足条件 3**，所以不是完整命题的反例。它同时排除了无条件要求 $K$ 或 $B$ 接近满秩、把双向补项直接相加，以及只保留首轮配对便读出全部补项。$S_n$ 的左右 $\mathcal P$ 逼近均可取零。

## 5　任意旗中各投射内射项出现的区间

对 $v\in T$ 固定非零 $\omega_v\in e_{\pi v}\operatorname{soc}(Ae_v)$。对每个普通左模 $Y$，乘 $\omega_v$ 的秩为 $P_v$ 在 $Y$ 中的重数 $\mu_v(Y)$。事实上，若一个 $x\in e_vY$ 满足 $\omega_v x\ne0$，则 $Ae_v\to Y$ 在本质单底上非零，必分裂单。分解为不可分解模就得到断言，其中在 $P_v$ 本身上作用的秩为一。该作用只从顶到达底。源端结论也可看成 $P_v$ 到任意投射根基箭杀掉单底。

给 $Y$ 的任意普通 $X$ 旗
\[
     0=Y_0\subset Y_1\subset\cdots\subset Y_l=Y,\quad
     Y_j/Y_{j-1}=X_{i_j}.
\]
写 $b_{ab}^v=\mu_v(Y_b/Y_{a-1})$，$a>b$ 时取零。则存在唯一的一组非负整数 $c_{pq}^v$，使
\[
                     b_{ab}^v=\sum_{a\le p<q\le b}c_{pq}^v .       \tag{7}
\]
具体地，$c_{pq}^v=b_{pq}^v-b_{p+1,q}^v-b_{p,q-1}^v+b_{p+1,q-1}^v$。令 $E_q=\omega_vY_q$。有
\[
 b_{ab}^v=\dim E_b-\dim(E_b\cap Y_{a-1}),\qquad
 c_{pq}^v=\dim\frac{E_q\cap Y_p}
                       {(E_{q-1}\cap Y_p)+(E_q\cap Y_{p-1})}.
\]
这里最后一式用两个子空间的交为 $E_{q-1}\cap Y_{p-1}$。因各 $X_i$ 约化，$E_q\subset Y_{q-1}$，所以只可能 $p<q$。这个论证不要求分裂子模的选择与整条旗逐层相容。

若该旗是约化 $Z$ 的最短补项旗，则每个子区间也是它的约化部分的最短补项旗。确实将区间前、区间和区间后分开，全部 $k$ 非负且合计为零，故每个内部缺额均为零。由此 $b_{ab}$ 正是相应约化部分的 $\beta$。首尾次序给出
\[
 \sum_q c_{pq}^v\le s_{\pi v,i_p},\qquad
 \sum_p c_{pq}^v\le t_{v,i_q},\qquad
 \beta_v(Z)\le\min_{1\le j\le l}
        \left(\sum_{p<j}s_{\pi v,i_p}+\sum_{q>j}t_{v,i_q}\right).    \tag{8}
\]
第一项计算 $\omega_vY$ 的诱导旗，每一层落在该层商的底。第二项计算 $E_q/E_{q-1}$，它是第 $q$ 个层商顶的 $v$ 分量的商。第三项利用每对 $p<q$ 必满足 $p<j$ 或 $q>j$。

对于补项稿中重数 $C_i$ 的纯投射内射旗 $P(B_i)$，所有非空真区间也有这个最短性。沿任意内部位置切开，上下两段与切分短列的 $k$ 总和为 $\mathbf e_i$。若切分短列的 $k$ 为零，下段 $U$ 满足 $H(X_j,U)=0$ 对所有 $j$，故 $U\in\mathcal P$，上段也在 $\mathcal P$。这样两个非空段各自至少贡献一次非零缺额，矛盾。故上下段均最短，再取其内部区间即可。(8) 最右侧对这种旗也成立，左侧改为 $B_{vi}$。

(7) 控制的是同一支 $\omega_v$ 对嵌套区间的秩。一般不能把任意两个变量中的 $p(-,-)$ 当成这样的秩。限制源和投影靶同时进行时，同时为零的核可能严格大于两个单独核的和。

# 实际四边形的四步分解及平移平方

项目 2，2026 年 12 月 28 日。右模。接[边界四圈稿](StAR-tame-boundary-square-2026-12-28.md)、[闭合转弯稿](StAR-tame-closed-turns-2026-12-28.md)与[双模提升稿](StAR-tame-closed-period-2026-12-28.md)。以下为研究证明，待独立复核。

## 1　输入和结论

在闭合转弯稿 §1 的 $D$ 中允许再有第三种方向
\[
         f\alpha=\sigma_0\alpha,\qquad\alpha f\alpha=0,\qquad
                     \theta_\alpha=\alpha .                         \tag{1}
\]
因而 $a=s\alpha,\ t\alpha=\pi a$，$b=\bar\alpha$，$g\alpha=\sigma_0 b$，$L_\alpha=L_b$。$D$ 直行基中的 $\ell(Z_v)=1$，只读单底，满长字为 $b_\gamma Z_{s\gamma}$。允许任意多个这类方向。保留所有活跃及两步未活跃方向的原条件，包含 $L\ge3$ 且存在长箭。所用 $E$ 是原 tame 自入射代数中由旧角和实际选择点构成的 $\pi$ 稳定角，闭合转弯稿的单、双份外点与以下外点并存。

对每支 (1) 选取边界四圈稿 §4 的两源 $i_s$、两靶 $j_t$，$s,t=1,2$，$\pi$ 平移时可交换行列各自的次序。$H=E/EeE$ 除这些四圈的四个源到靶的一次箭和各幂等元之外为零。四点的 $W_v=e_vEe$ 都为同一 $\alpha D$，稳定端环为双数，$h_D$ 与不同首箭的外点双向为零。外点间作用及 Frobenius 消去子按[有向外点稿](StAR-tame-directed-outside-2026-12-28.md)，尤其 $K=\operatorname{ann}EeE$ 满足 $K\subseteq EeE$ 且 $K_{uv}$ 与 $H_{v,\pi u}$ 完美配对。外点实际箭为
\[
         x_s:a\to i_s,\quad h_{st}:i_s\to j_t,\quad y_t:j_t\to\pi a,
 \qquad x_s h_{st} y_t=\alpha+c_{st} Z_a .
\]
取 $\epsilon_{st}=(-1)^{s+t}$，
\[
                 d=\sum_{s,t}\epsilon_{st} c_{st}\ne0,\qquad
                 p_{st}=\epsilon_{st} c_{st}/d.                   \tag{2}
\]
这里 $h_{st}$ 在 $W$ 上精确作用为 $1+c_{st}\eta$，$\eta$ 将 $\alpha$ 送到 $Z_a$。$x_s$ 的作用为嵌入，$y_t$ 为生成元。所有点还可用非一次的 $x_v,y_v$ 表示各自的嵌入与生成元，$x_v y_v=\alpha$。

**结论。** 在此实现的 $E$ 上，$\tau^2$ 逐个固定全部稳定对象。此结论仅传到原代数中相应的 sms 标号，若要在原代数上使用还须确认没有漏掉外点。此稿不要求同轨长、特征不为二或原有共同分次。

## 2　旋转系数和关系

写 $z=b_\alpha/b_{g\alpha}$，加撇表示按 $\pi,\sigma_0$ 平移，行列按本次平移对应。令
\[
             C=A_b,\qquad N=A_{g\alpha}=A_{\bar{\alpha'}},
             \qquad u=N/b_\alpha .
\]
$C\alpha=b_b Z_a,\ \alpha N=b_\alpha Z_a$。取带帽字时按双模提升稿 §2 的规则，新增
\[
              \widehat\alpha=\sum_{s,t}p_{st} x_s h_{st} y_t.
\]
其值与 $\alpha$ 只差单底。$C,N,u$ 等用作自由路径时都取带帽字。其长度至少二，所以在旧角内的值不变。这里 $\sigma(\alpha)=z\alpha'$，$\sigma(C)=(b_b/b_\alpha)N$，$\sigma(N)=(b_{g\alpha}/b_{\alpha'})N'$，由直行补字给出。$\alpha f\alpha=0$ 消去可能的转弯配对。

在外点逐一用单位调整 Frobenius 泛函，使
\[
 \sigma(x_s)=z(1+\lambda_s u)x'_s,\quad
 \sigma(y_t)=y'_t(1+\mu_t u'),\qquad \sigma(h_{st})=h'_{st}.          \tag{3}
\]
这里 $1$ 是相应顶点。解释如下。$W_v\to W_{\pi v}$ 的半线性同构在 $\alpha D$ 坐标中可先使首项为一，再通过外点单位去掉模投射的误差，故生成元送到下一生成元加底。这个调整只用 $k+\mathcal P_D(W_{\pi v},W_{\pi v})$ 中的单位可提升，不需要稳定端环一维。$x_s$ 的像由对应生成元像和 $x_{i_s}y_{i_s}=\alpha$ 唯一确定，具有 (3) 形式。对 $h_{st}$ 共轭后仍为恒等加顶到底，且位于规定的稳定直线上，所以必为所选作用。作用核在这个位置为零。

$y_t x'_s$ 在 $W$ 上的作用为零，因 $\alpha\alpha'=0$。它位于一维 $K_{j_t,\pi i_s}$，由 $y_t u x'_s$ 张成，后者与 $h_{st}$ 的配对非零。记
\[
             y_t x'_s=m_{st} y_t u x'_s .
\]
把 $x_s h_{st} y_t$ 及 $x_s h_{st} y_t u$ 作 Frobenius 旋转，得到
\[
  c_{st}=m_{st}+\lambda_s,\qquad
  m_{st}=z(c'_{st}+\mu_t),\qquad d=z d'.                            \tag{4}
\]
确实 $\ell(h_{st}y_t u x'_s)=1/z$，而 (3) 对整条路径取值给 $c_{st}=z c'_{st}+\lambda_s+z\mu_t$。这些公式在对齐索引后使用，交换行或列时相应的 $d,\epsilon$ 同时变号。

保留双模提升稿其余各箭的关系，给新增实际箭定义
\[
 \begin{split}
 R_{x_s}&=\sum_t {\epsilon_{st}\over d}\ h_{st}y_t(1-c_{st}u),\\
 R_{h_{st}}&={\epsilon_{st} z\over d}\ y_t(1-m_{st}u)x'_s,\\
 R_{y_t}&=\sum_s {\epsilon_{st}\over d'}\
                          (1-c'_{st} N/b_{g\alpha}) x'_s h'_{st}.
 \end{split}                                                       \tag{5}
\]
每支 $R_\xi:t\xi\to\pi s\xi$ 在 $E$ 中为零。第一式可左乘 $x_s$，第三式右乘 $y'_t$，第二式由 $m$ 定义。


## 3　外点的单模复形，逐点检查核

以下 $P_v=e_vE$。先记
\[
          R_0=\sum_{v\ {\rm 外点}}p_D(W_v,\alpha D),\qquad
          l=L_\alpha+R_0+4 ,
\]
$p_D$ 是投射分解空间维数。$P_{i_s},P_{j_t}$ 维数全为 $l$。确实在外点间，除了 $p_D$ 各项，还要加 $H$ 与 $K$，在每一行分别为 $3+1$ 或 $1+3$。此外
\[
                         \dim P_{\pi a}=2l .                         \tag{6}
\]
其旧点部分维数 $2L_\alpha$。对 $0\to\alpha'D\to P^D_{\pi a}\to\alpha D\to0$ 用 $\operatorname{Hom}_D(W_v,-)$，余量为 $p_D(W_v,\alpha D)$，因为中项投射盖。对所有外点求和，$\alpha'D$ 项贡献 $R_0+8$，来自相邻四点各有两个稳定维数。得到 (6)。

**从靶 $j_t$ 出发。** 复形为
\[
 P_{\pi j_t}\xrightarrow{(h'_{st})_s}
   \bigoplus_s P_{\pi i_s}\xrightarrow{
       (\epsilon_{st} z (1-m_{st}u)x'_s/d)_s}
       P_{\pi a}\xrightarrow{y_t}P_{j_t}.                            \tag{7}
\]
左边两次复合为零由 (4)(5) 及 $u^2=0$，右边为零由 $m$ 的定义。左端的核为单底，因为用了全部入箭。记 $N_t=\ker y_t$。在旧点限制上它就是 $\alpha'D$，已在第二箭的像内。对任一外点 $v$，$N_t e_v$ 位于 $\operatorname{Hom}_D(W_v,\alpha'D)$ 中，由限制至 $W_v$ 所确定。这里所有经 $D$ 投射分解的箭已由旧点部分产生。余下只需检查同一首箭 $\alpha'$ 的四件，每件暂有两个稳定坐标，用
\[
                   (a+b u)x'_s,\qquad (a+b u)x'_{j_r}
\]
表示相应两种标号的坐标。把普通代表左乘 $y_t$ 落在 $K_{j_t,v}$ 中，故在 $v=\pi i_s$ 时恰有一个非零条件，解由 $(1-m_{st}u)x'_s$ 给出。在 $v=\pi j_r$ 时，$r=t$ 给一个非零条件，由与恒等配对验证；$r\ne t$ 无条件。两列接 $h'_{sr}$ 后得到的稳定坐标首项为一，另一个坐标为
\[
                        z c'_{sr}-m_{st}.
\]
因为 $N\alpha'=b_{g\alpha} Z_{\pi a}$。当 $r=t$ 两个系数相同，当 $r\ne t$ 两系数不同，由 (2)(4) 即知。所以恰张满所需的线或平面。由此在 $P_{\pi a}$ 处正合，再用 (6) 和两端投射同维，在另一处也正合。

**从源 $i_s$ 出发。** 复形为
\[
 P_{\pi i_s}\xrightarrow{\sigma(x_s)}
 P_{\pi a}\xrightarrow{
       (\epsilon_{st}y_t(1-c_{st}u)/d)_t}
       \bigoplus_t P_{j_t}\xrightarrow{(h_{st})_t}P_{i_s}.          \tag{8}
\]
复合为零及两端核、余核如前。这次先证在 $P_{\pi a}$ 处正合。中间箭的核限制到旧点为 $\alpha'D$，外点位置仍用上面的两个坐标。对 $v=\pi i_r$，对每个 $t$ 的一个条件为
\[
                  b+a(m_{rt}-c_{st})=0 .
\]
$r=s$ 时同给 $b=a\lambda_s$，否则两条件独立，只留零。对 $v=\pi j_r$ 只有 $t=r$ 处有一个非零条件。前一箭 $\sigma(x_s)$ 在 $\pi i_s$ 提供正确的线，再接 $h'_{sr}$ 在每个 $\pi j_r$ 提供首项非零的向量。故核已张满，(6) 给另一处正合。

(7)(8) 都是极小四步分解的开端。所以所有新四点单模满足 $\Omega^4 S_v=S_{\pi^2 v}$。由 (7)(8) 中第二箭的像取底，或以反方向的二次项作检验，对旧点 $a_0$ 有
\[
 \dim\operatorname{Ext}^2_E(S_{a_0},S_{j_t})=[a_0=a],\qquad
 \dim\operatorname{Ext}^2_E(S_{a_0},S_{i_s})=0 .                    \tag{9}
\]
详细地，$\Omega^2 S_{j_t}$ 的底为 $S_{\pi^2 a}$，$\Omega^2 S_{i_s}$ 嵌入两个靶点投射，底只可能在外点。以 $\Omega^2 S_{\pi^{-2}v}$ 代替 $\Sigma^2 S_v$ 即得。

其他单、双份外点仍用闭合转弯稿 §2。理由是这些点在 $H$ 中孤立，$L(W_i)$ 仍只有 $\pi i$ 一处单底，$I(W_i)/K(W_i)$ 仍只有 $i$ 一处顶。只需对这些点逐个用诱导与余诱导的公式，未对整个 $H$ 假定半单。


## 4　旧点的单模复形

沿用闭合转弯稿 §§3–5 的 $X,U,Y,l,r,V$ 及两列微分 (4)，对四点方向添一个块
\[
 X=(x_1,x_2),\quad U=(\epsilon_{st} h_{st})_{st},\quad
 Y=(y_1,y_2)^t,\quad
 l_s=\sum_t p_{st}h_{st} y_t,\quad r_t=\sum_s p_{st} x_s h_{st}.
\]
这里 $l_s$ 为列的分量，$r_t$ 为行的分量。于是 $Xl=rY=\widehat\alpha$，精确地有
\[
       XU=(d/b_b) A_b r,\qquad UY=(d/b_\alpha)lN,\qquad
                          XUY=d Z_a.
\]
前两式分别右接生成元、左接嵌入验证。这使删首箭的 (5) 正好给旧点复形相应的列。顺序平移时按 (4) 旋转权重，列可差非零倍。

在旧点限制上，$X$ 的像 $M_\alpha=\alpha D$ 只含本支，$X$ 的核为两件 $W$ 的反对角。维数差 $\dim Q_\alpha e-\dim R_\alpha e=0=L_\alpha-L_b$。两支交空间的检验沿用闭合转弯稿 §4，该列只需提供 $Z_a$。令 $a_t=\sum_s p_{st}$，$a_1+a_2=1$。把 $(a_2 y_1,-a_1 y_2)^t$ 输入此块。$r$ 的像至多为单底，故交叉项为零。主项在两行上的首项为非零反对角，因此生成整个逐支核。另一方向进入本行的附项若落在单底或 $A_{f\alpha}$，必被 $l_s$ 消去，因为 $\alpha f\alpha=0$。四短点排除仍成立，对 (1) 有 $f^2\alpha=\sigma_0^2\alpha$，$\bar\theta_\alpha=\bar\alpha$，所以短点仍向所有后继传播。故旧点限制两处正合。

未限制时，(9) 正好是应当补入的外点顶重数。每一相应列已含一次箭 $h_{st}$，不能落在第一核乘根基中。其他方向的单、双份列用闭合转弯稿 §5，那里需要外点无入箭之处都属于 $H$ 的孤立点。对偶的外点顶由 (7)(8) 的第二投射给出，恰好按入 $i_s$ 的旧箭补一份，仍由 $h_{st}$ 的一次坐标检测。因而两处全正合。此处只对旧点复形用对偶，外点已经直接证明。所有单模均得四步公式。

## 5　双模微分

沿用双模提升稿 §§3–5 的构造。新块的虚拟箭代入 $\widehat\alpha$。在旧点收集对应关系时，$\sum_{s,t}\epsilon_{st} x_s h_{st} y_t/d$ 抵消，正好留下两支满长字的差
$\widehat B_\alpha/b_\alpha-\widehat B_b/b_b$，因 $l,r$ 用的是同一个 $p_{st}$。所有旧点的余量仍由该稿 (3) 给出。关系生成性用 §3、§4 的删首核检验。

对新点先写出第三双模微分的候选，方括号意义同双模提升稿
\[
 \begin{split}
  D_{i_s}&=[R_{x_s}]\sigma(x_s)-\sum_t h_{st}[R_{h_{st}}],\\
  D_{j_t}&=\sum_s [R_{h_{st}}]h'_{st}
               -y_t(1-\mu_t N/b_{g\alpha})[R_{y_t}].
 \end{split}                                                       \tag{10}
\]
$N$ 取带帽字。把方括号换成关系，在自由路径代数用 (4) 后，第一式余量为
\[
         -\sum_t {\epsilon_{st}z\over d}\,c_{st}\lambda_s
                       h_{st} y_t u^2 x'_s ,
\]
第二式余量为
\[
         -\sum_s {\epsilon_{st}\over d'}\,\mu_t c'_{st}
                     y_t (N/b_{g\alpha})^2 x'_s h'_{st}.
\]
这里两次出现的是同一个 $N$，不是平移后的 $N'$。$N^2=0$，因为其最后一支直行后继是 $\alpha'$，而首箭是 $g\alpha=\overline{\alpha'}$。将 $N^2$ 用关系展开，路径求导后据此修正 (10)，使其进入第二双模微分的核。

给旧点间箭权六，普通单、双份拆箭的两段各权三，四点形状的 $x_s,h_{st},y_t$ 各权二。每个虚拟字母权六。上述两侧 $h_{st} y_t,x'_s$ 或 $y_t,x'_s h'_{st}$ 的边权和为六，恰与旧箭相同，故**还要在 $N^2$ 内再保留边**。若 $L_\alpha\ge4$，用跨界长三混合零字，至少另余三支。若 $L_\alpha=3$，$N$ 是两支，末箭 $\delta=g^2\alpha=\theta_b$。两支跨界转弯积若活跃，换为 $A_{\bar\delta}$ 的倍。此时 $b$ 活跃，$\bar\delta=g(fb)$，$L_{fb}>3$，否则为四短点。若是单底，换为 $B_{\bar\delta}$ 的倍。和双模提升稿 §4 一样，差项两侧各有一支，替入后首三支为混合零字，右边至少两支。故总能把所有修正写成 $p[R_\xi]q$，其边权和至少十二。

双模提升稿 §4 的原有 $C_hN_h$ 修正也仍有边权至少十二。四短点排除已补，遇到新增 (1) 方向时，若 $\delta f\delta$ 活跃，仍用 $\bar\delta=f\bar h$ 的长支，否则转弯值至多为单底。左张量单模后只可能多出高次项，进入对应点的全部一次箭仍出现，故第三箭的核、正合性及极小性与该稿相同。

令第四核为 $\,{}_\psi E_1$，按双模提升稿 §5 收缩。在 (10) 第一行 $\sigma(x_s)$ 就是所需的右边，第二行使用
\[
          \sigma\left(y_t(1-\mu_t N/b_{g\alpha})\right)=y'_t .
\]
权滤过被固定旧外点类型的自同构保持。每类箭的端点间，正长路的最小可能权就是该类箭的权，按 $\pi$ 平移仍如此。因此全部修正落在 $F^{12}E$，得 $\varphi=\psi\sigma^{-2}$ 固定顶点且在 $D$ 的一次层恒等。这里收缩对 $h_{st}$ 的两项分别为 $h'_{st}$ 和 $\psi(\sigma^{-1}h_{st})$，没有舍去平移后的行列交换。


## 6　有向外点商不再半单时的自同构

还须把一次层结论用于原有的四圈作用。这里直接在 $E$ 上构造连通路径，无需断言任意去底自同构都能提升。

按双模提升稿 §1，先在 $D$ 上用内共轭规范 $\varphi$，则 $\varphi_T(\gamma)=\gamma+T(\varphi(\gamma)-\gamma)$ 给出 $D$ 的代数自同构。同时 $\varphi_T(w_v)=w_v+T(\varphi(w_v)-w_v)$，因为末前缀的变化至多为线性单底项。四点方向按 $w_v=\alpha$ 使用，仍有 $\varphi_T(w_v)D=w_vD$，且 $\varphi_T(Z_a)=Z_a$。

在每个 $W_v$ 的坐标中先比较 $\varphi$ 和由 $D$ 上限制直接给出的半线性同构。它们的比是普通 $D$ 模单位。具体地，仅用外点单位消去与上述直接半线性同构之比的标量及经投射分解部分。此时在 $W_v=w_vD$ 坐标中实际有
\[
 \varphi(y_v)=\varphi(w_v)+r_v Z_a,\qquad
             \varphi(x_v)\big(\varphi(y_v)\big)=\varphi(w_v),        \tag{11}
\]
前式右边按 $x_v$ 嵌入读取，$r_v$ 只在四点方向允许非零。故在通常单、双份点上，$\varphi(x_v)=x_v$。在四点方向，$\varphi(x_v)=x_v-r_v C x_v/b_b$，因为 $C\alpha=b_b Z_a$。$h_{st}$ 的作用经上述半线性同构共轭后仍是恒等加顶到底。它必须在原来同一稳定直线中，且没有另外的经投射分解项，因为 (11) 在各点共同保留了 $\varphi(w_v)$ 的全部深项。因此 $r_{i_s}=r_{j_t}$，并且 $\varphi(h_{st})=h_{st}$。

现在同时用 $\varphi_T$ 和 $T r_v$ 代替 (11) 中的 $\varphi|_D,r_v$，保持 $h_{st}$ 不变，得到各箭的候选像。其在每个虚拟字上的结果为 $\varphi_T$，外点坐标仍为同构。关系 $R_\xi$ 中两端在旧点者直接在 $D$ 内成立。仅一端在旧点者，可先接相应生成元或嵌入再检验，所以也成立。最后仅余 $R_{h_{st}}$，需检查
\[
                  y_t(T)(1-m_{st}\varphi_T(u))x'_s(T)=0 .          \tag{12}
\]
$\varphi_T(u)-u$ 至多为旧点单底。$y_t(T),x'_s(T)$ 都对 $T$ 线性，交叉二次项为零，因为 $x'_s(T)-x'_s$ 是 $N x'_s$ 的倍，而 $y_t(T)-y_t$ 在 $W_{j_t} J_D$，被末前缀 $N$ 消去。后一断言在本支上可直接看出，乘 $N$ 的值由 $W_{j_t}$ 顶决定。故 (12) 关于 $T$ 线性，两端 $T=0,1$ 均成立，因而恒成立。由 §4 的关系生成性，给出了 $E$ 上的自同构，所有一次项仍可逆。

所以 $\varphi$ 在 $E$ 上属于恒等连通分支。它逐个固定每个开轨道模类，亦逐个固定每个非齐次不可分解模类，后者用 tame 下逐维非齐次有限。$\tau^2$ 与按其逆扭转在稳定层同构，齐次对象又本来由 $\tau$ 固定。结论得证。


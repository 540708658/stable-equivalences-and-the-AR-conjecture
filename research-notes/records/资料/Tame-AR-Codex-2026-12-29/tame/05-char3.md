# 特征三的自扩张平方与边界环

研究附录。以下证明独立于 tame 分类。特征三的结论仅消去一类模型上的边界项，在任意自入射端仍给出一个可检验的局部限制。下文不作首创性断言。

设 $k$ 为代数闭域，取有限维右模，箭图路径按从左到右顺序书写。对有限维自入射代数 $D$，写 $\mathcal T_D=\underline{\mathrm{mod}}\,D$，$\Sigma_D=\Omega_D^{-1}$，$h_D(U,V)=\dim_k\mathcal T_D(U,V)$。对任何有限维代数 $D$ 定义性质
\[
 (\ast)_D\qquad
 \dim_k\operatorname{Ext}^1_D(X,X)=1
 \quad\Longrightarrow\quad
 e^2=0\text{ in }\operatorname{Ext}^2_D(X,X)
 \quad\text{对每个有限维 }X\text{ 和每个 }e\in\operatorname{Ext}^1_D(X,X).
\]
乘法取 Yoneda 拼接。性质 $(\ast)_D$ 与 Morita 等价相容。

**主要结论。** 若 $\operatorname{char}k=3$，则普通势的每个有限维完备 Jacobian 代数满足 $(\ast)$。在无孤立点的自入射稳定范畴之间，$(\ast)$ 由普通加性等价保持。故满足上述条件的 Jacobian 端不能加性稳定等价于有 $f$ 固定环的非例外加权曲面代数。最后一条允许另一端有虚箭、边界变形，或仅导出等价于这样的模型。

## 1　从加性稳定范畴识别自扩张平方

设 $D$ 自入射，$X$ 为 $D$ 模，$h_D(X,\Sigma_D X)=1$。简写 $\Sigma=\Sigma_D$、$h=h_D$。取 $0\ne e:X\to\Sigma X$，完成为三角
\[
 X\xrightarrow{i} E\xrightarrow{p} X\xrightarrow{e}\Sigma X.
\]
在 $\mathcal T_D(X,-)$ 的长正合列中，$e_*:\mathcal T_D(X,X)\to\mathcal T_D(X,\Sigma X)$ 把 $1_X$ 送到 $e$，故满射。随后的 $(\Sigma i)_*$ 为零，$(\Sigma p)_*$ 识别
\[
 \mathcal T_D(X,\Sigma E)
 \ \cong\
 \ker\bigl((\Sigma e)_*:\mathcal T_D(X,\Sigma X)\longrightarrow
                   \mathcal T_D(X,\Sigma^2 X)\bigr).
\]
源的一维基向量 $e$ 被送到 $(\Sigma e)e$，即 Yoneda 平方（不同旋转约定只影响符号）。因此
\[
 e^2=0 \ \Longleftrightarrow\ h(X,\Sigma E)=1,\qquad
 e^2\ne0 \ \Longleftrightarrow\ h(X,\Sigma E)=0.
\]
而 $\Sigma E\simeq \operatorname{Cone}(e)$。在无孤立点的情形，普通加性等价保持 $h$、悬移的对象同构类以及锥对象的同构类。简述所需理由如下。

* 不可分解源的稳定 Hom 维数是其端环模的长度，其余情形用直和。对不可分解 $U$，$\mathcal T_D(U,-)$ 的简单底支撑在 $\mathbb S_D U$，其中 $\mathbb S_D$ 是 Serre 函子。终止于 $U$ 的 AR 三角给出对应逆变简单函子的极小投射分解前三项，第三项由 $\tau_D U$ 表示。无孤立点保证中项非零，故移位后的连接箭属于根基。于是 $\Sigma_D=\mathbb S_D\tau_D^{-1}$ 在对象上确定。
* 对 $u:X'\oplus X_0\to Y$ 写 $u=(u',0)$ 且 $u'$ 右极小。Krull–Schmidt 性和 Fitting 分解保证存在这种写法。取三角 $X'\xrightarrow{u'}Y\xrightarrow{v}Z'\xrightarrow{w}\Sigma X'$。逆变 Hom 正合列说明 $v$ 为弱余核。若分裂满射 $q:Z'\to L$ 满足 $qv=0$，可写 $q=hw$。于是对截面 $j:L\to Z'$ 有 $hwj=1_L$，而 $(\Sigma u')wj=0$。右极小性迫使 $L=0$，故 $v$ 左极小。两个左极小弱余核相互因子分解，所得两种复合均可逆，故靶唯一到同构。由三角直和，$\operatorname{Cone}(u)\simeq Z'\oplus\Sigma X_0$。

给定加性等价 $F:\mathcal T_D\to\mathcal T_{D'}$，任取同构 $a:F\Sigma_D X\to\Sigma_{D'}FX$。箭 $aF(e)$ 非零，其锥对象同构于 $F(\operatorname{Cone}(e))$。故上述两种维数判断在两端相同。对拟逆作相同推理得到 $(\ast)_D\Longleftrightarrow(\ast)_{D'}$。不曾要求 $F(\Sigma e)=\Sigma F(e)$ 或选取自然的 $a$。

## 2　普通势给出二阶提升

令 $Q$ 为有限箭图，$\widehat{kQ}$ 为按箭理想完备化的路径代数，$W$ 为循环路径的形式级数，按循环等价取类。记
\[
 D=\widehat{kQ}\big/\overline{(\partial_aW:a\in Q_1)}
\]
且假定 $\dim_k D<\infty$。循环导数 $\partial_a$ 对每个箭 $a$ 的出现位置删去该箭，其余路径从删去位置的下一支箭开始读，再对所有出现位置求和。以下证明无需 $D$ 自入射。

**矩阵空间及对偶。** 对 $D$ 模 $X$，令 $V_i=Xe_i$，并以 $x_a:V_{s(a)}\to V_{t(a)}$ 表示右乘箭 $a$。记
\[
 U=\bigoplus_{a\in Q_1}\operatorname{Hom}_k(V_{s(a)},V_{t(a)}),
 \qquad
 U^\vee=\bigoplus_{a\in Q_1}\operatorname{Hom}_k(V_{t(a)},V_{s(a)}).
\]
配对 $\langle z,v\rangle=\sum_a\operatorname{tr}(z_a v_a)$ 非退化，矩阵乘法取函数复合顺序。记 $w(y)=\operatorname{tr}W(y)$ 为各循环的迹按系数相加，$F(y)=((\partial_aW)(y))_a$，其中 $y$ 为 $x$ 的形式邻域中的箭矩阵组。逐一对循环路径求导，矩阵迹的循环不变性给出
\[
 dw_y(v)=\langle F(y),v\rangle .
\]
这些表达式逐阶有限。完备路径代数的箭理想落在 Jacobson 根基，其在有限维商 $D$ 中的像幂零。选 $N$ 使每条长 $N$ 的路径在 $x$ 处取零。次数至多 $r$ 的系数将一条路径切成至多 $r+1$ 段原矩阵和至多 $r$ 个扰动矩阵。路径长至少 $(r+1)N$ 时，至少有一段原矩阵长达 $N$。因此只需截断有限多项，且满足循环导数关系的有限阶扰动自动满足闭理想中的全部关系。

由 $F(x)=0$，令 $H=dF_x:U\to U^\vee$。混合偏导可交换，故 $H$ 是对称 Hessian。线性代数给出
\[
 \operatorname{im}H=(\ker H)^\perp\subseteq U^\vee .
\]
对顶点矩阵族 $h=(h_i)_i\in\bigoplus_i\operatorname{End}_k(V_i)$ 定义
\[
 [h,y]_a=h_{t(a)} y_a-y_a h_{s(a)},\qquad T_x=\{[h,x]\mid h=(h_i)_i\}\subseteq U .
\]
在每个顶点取向量空间分裂，扩张 $0\to X\to E\to X\to0$ 的箭矩阵可写成
\[
 \begin{pmatrix} x_a & v_a\\0&x_a\end{pmatrix}.
\]
关系的右上角恰为 $H(v)$，改变分裂改变 $v$ 一个 $T_x$ 中的元素。反过来每个 $v\in\ker H$ 都给出扩张。扩张的 Baer 和对应右上角相加，故
\[
 \operatorname{Ext}^1_D(X,X)\simeq \ker H/T_x.
\]

**特征三的消去。** 设 $\dim_k\operatorname{Ext}^1_D(X,X)=1$，取代表非零类 $e$ 的 $v\in\ker H$，则 $\ker H=T_x+kv$。令 $z=[t^2]F(x+tv)\in U^\vee$。因常数项和一次项为零，有 $F(x+tv)=t^2z+O(t^3)$。顶点换基保持每个循环的迹，对无穷小换基求导得到 $\langle F(y),[h,y]\rangle=0$。令 $y=x+tv$ 后取 $t^2$ 系数可得
\[
 \langle z,[h,x]\rangle=0 \quad\text{对所有 }h.
\]
再沿 $v$ 方向求导得
\[
 \langle z,v\rangle=[t^2]\frac{d}{dt}w(x+tv)=3[t^3]w(x+tv)=0
 \quad(\operatorname{char}k=3).
\]
故 $z\in(\ker H)^\perp=\operatorname{im}H$。选 $u\in U$ 使 $H(u)=-z$，则
\[
 F(x+tv+t^2u)\equiv0\pmod{t^3}.
\]

**转为 Yoneda 平方。** 上式给出 $D$ 模 $Y$，其箭矩阵是
\[
 \begin{pmatrix}
 x_a&v_a&u_a\\
 0&x_a&v_a\\
 0&0&x_a
 \end{pmatrix}.
\]
前两层给出子模 $E$，模掉第一层得到同一扩张的中项 $E$。因而 $0\to E\to Y\to X\to0$ 沿 $p:E\to X$ 推出后正好代表 $e$。在 $\operatorname{Hom}_D(X,-)$ 作用于 $0\to X\to E\xrightarrow{p} X\to0$ 的长正合列中，连接同态把 $e$ 送到 $e^2$。由上面的推出，$e$ 属于 $p_*:\operatorname{Ext}^1_D(X,E)\to\operatorname{Ext}^1_D(X,X)$ 的像，故 $e^2=0$。零类平方当然为零。这证明了 $(\ast)_D$。

## 3　任意自入射另一端的必要条件

设 $B$ 基本，$i$ 为顶点，$S_i$ 为对应单模，且 Gabriel 箭图在 $i$ 恰有一支环。令
\[
 D_i=B/B(1-e_i)B .
\]
所有组成因子均为 $S_i$ 的模恰为沿商映射膨胀的 $D_i$ 模。该满子范畴扩张封闭，故其中的 Hom 与 $\operatorname{Ext}^1$ 和在 $B$ 中计算相同。于是 $D_i$ 的根基模根基平方为一维。取一个代表 $z$，按根基幂逐层生成可得 $D_i\simeq k[z]/(z^{m_i})$，其中 $m_i\ge2$。

令 $e\ne0$ 代表 $0\to S_i\to E\to S_i\to0$，可取 $E=k[z]/(z^2)$。若 $m_i=2$，则 $E$ 在 $D_i$ 上为内射，故 $\operatorname{Ext}^1_B(S_i,E)=0$，正合性给出 $e^2\ne0$。若 $m_i\ge3$，长度三模 $k[z]/(z^3)$ 提供上一节末的三层扩张，故 $e^2=0$。结论为
\[
 (\ast)_B\quad\Longrightarrow\quad
 \dim_k B/B(1-e_i)B\ \ge3
 \quad\text{对每个仅有一支自环的顶点 }i .
\]
这里没有使用 $B$ 的对称性、箭图分类或曲面结构。设 $B$ 与第 2 节的自入射 $D$ 在特征三有普通加性稳定等价，且稳定范畴无孤立点，则第 1 节确保上述限制成立。

## 4　加权曲面上的边界环及单模数

设 $\Lambda$ 为连通加权曲面代数，底层三角剖分箭图 $(Q,f)$ 有至少两个顶点。使用 [Erdmann–Skowroński 的勘误，Definition 2.2](https://arxiv.org/pdf/2005.05731#page=2) 及含边界变形的 [一般关系 (1)–(3)](https://arxiv.org/pdf/2603.15086#page=5)。$\bar\alpha$ 为与 $\alpha$ 同源的另一支箭，$g=\bar{\phantom a}\circ f$。$n_\alpha$ 是 $g$ 轨道长度，$m_\alpha$ 是相应重数。$A_\alpha,B_\alpha$ 从 $\alpha$ 开始沿 $g$，长度分别为 $m_\alpha n_\alpha-1$ 与 $m_\alpha n_\alpha$。

若 $f(\alpha)=\alpha$，则 $\alpha$ 是顶点 $i$ 的环。若 $\bar\alpha$ 也为环，两支环已用尽 $i$ 的入度和出度，连通性迫使 $|Q_0|=1$，矛盾。因此 $\bar\alpha$ 离开 $i$。又 $g(\alpha)=\bar\alpha$，且 $g(\bar\alpha)$ 从另一个顶点出发，故 $n_\alpha\ge3$，$\alpha$ 不是虚箭。关系为
\[
 \alpha^2=c_{\bar\alpha}A_{\bar\alpha}+\beta_i B_\alpha,
\]
其中 $\beta_i\in k$ 为边界变形参数，取零包括未变形的情形。右端每条路径均经过别的顶点。杀掉其他顶点后，右端为零，仅余 $\alpha^2=0$。其他关系不能杀去 $\alpha$，因为 $\alpha$ 非虚且形如 $A_\alpha$ 的路径长度至少为二。故 $\Lambda/\Lambda(1-e_i)\Lambda\simeq k[\alpha]/(\alpha^2)$，与 $(\ast)_\Lambda$ 矛盾。该证明只用 $|Q_0|\ge2$，没有将三循环内的一般自环算作边界环。

**计数推论。** 设 $\operatorname{char} k=3$。设 $A$ 自入射、对称、逐对象四周期、无孤立点，且为普通势的有限维完备 Jacobian 代数，或 Morita 等价于这样的代数。另假定 $A$ 的箭图有连通三角剖分描述且 $b_A=0$，可删除环及整对反向箭。设 $\mathcal T_A\simeq\mathcal T_B$ 加性等价，$B$ 连通非半单自入射且导出等价于一个上述非例外加权曲面代数 $\Lambda$。则 $s(A)=s(B)$。

确实，导出等价给出 $\mathcal T_B\simeq\mathcal T_\Lambda$ 及 $s(B)=s(\Lambda)$。第 1–3 节和本节的环计算给出 $b_\Lambda=0$。四周期 Euler 公式由 $s(A)+b_A=s(\Lambda)+b_\Lambda$ 给出结论。若仅知 $B$ 有抽象的箭图三角剖分，仍须另证固定环处的单顶点商为双数代数。箭图本身不能替代该关系条件。

**可核对的输入。** [Ladkani，Proposition 5.17(b)](https://arxiv.org/pdf/1608.00321#page=33) 给出普通势的充分条件。[同文 Theorem 7.1 及 Proposition 7.4](https://arxiv.org/pdf/1608.00321#page=39) 将相应完备代数与带零关系的有限维表示对上。对交接稿族 $A_{r,j}$，所有 $m_\alpha=1$，没有 $f$ 固定环，所有 $n_\alpha\ge3$，至少 18 个顶点排除了穿孔单边形及四面体例外。每个 $f$ 或 $g$ 轨道 $O$ 取其箭按轨道顺序组成的循环路径 $C_O$。普通势可取
\[
 W=\sum_{O\in Q_1/f}C_O-\sum_{O\in Q_1/g} C_O .
\]
每轨道只取一次，无须除以轨道长度。更一般地，在 Ladkani 的适用条件下，若仍无 $f$ 固定环、所有 $m_O$ 与 3 互素，则第二个和改为 $\sum_{O\in Q_1/g}(c_O/m_O)C_O^{m_O}$。因此上述计数推论覆盖整个 $A_{r,j}$ 族的特征三情形，包含 Cartan 矩阵有单位 Smith 因子的 $j>0$。仍有另一端模型条件。

**边界检验。** 不能把第 2 节无条件推广到其他特征。若 $\operatorname{char} k\ne3$，取一个环 $z$ 和势 $W=z^3/3$，完备 Jacobian 代数为 $k[z]/(z^2)$，其单模恰有一维自扩张且非零类平方非零。此例仅反驳一般 Jacobian 平方断言。特征三时也不能以超势代替普通势，例如单环上的关系族 $\rho_z=z^2$ 满足 $[z,\rho_z]=0$，给出同一反例。前述证明的另一限制是 $\dim\operatorname{Ext}^1=1$，因为 $\langle z,v\rangle=0$ 只控制 $v$ 所在方向。

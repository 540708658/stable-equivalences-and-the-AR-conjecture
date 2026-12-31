# 正交部分非零时射线商仍遗传，且能算出其 Grothendieck 群的秩

接[第 276 稿](276-nodal-audit.md)的假设及记号。$\mathcal U\ne0,\ \mathcal W\ne0$。把英文稿第 1014 行的射线商写成
\[
 \mathcal F=\operatorname{mod}\mathcal T,\qquad
 \Psi_U(F)=\varinjlim_l\operatorname{Hom}(F,H(-,U_l)),\qquad
 \mathcal R=\mathcal F/\bigcap_U\ker\Psi_U,\qquad PX=\overline{H(-,X)} .
\]
这里 $U_l$ 从口 $U$ 上升，$\mathcal L=\ker(\mathcal R\to\mathcal Q)$ 为一般秩全零部分。$i$ 遍历一般方向，$r_C$ 为选管 $C$ 的秩。

**定理。** $\mathcal R$ 遗传且有足够多投射对象。$X\in\mathcal V$ 时 $PX$ 投射。函子 $\mathcal T/I\to\mathcal R$ 忠实而不满。并且
\[
 \boxed{\qquad \operatorname{rk}K_0(\mathcal R)
       =\#\{i\}+\sum_{C\in\mathcal U}(r_C-1) .\qquad}               \tag{1}
\]
因此原射线商遗传性并非恢复原有向 Euler 配对的充分条件。证明的末段用第 234 至 237、272 稿的局部乘积分解，不用第 275 稿的矩阵分类。

## 1　投射与分式表示

沿用第 276 稿已核查的 $\ker P=I$ 和 $\mathcal R/\mathcal L=\mathcal Q$ 半单。每个物件是某个 $Pf$ 的像。每个 $PX$ 的子对象也可以取为某个 $Pf$ 的像，靶恰为 $X$。这是因为 Serre 商中的子对象可由商前子对象给出，再用可表盖住。若 $X\in\mathcal V$，一般秩全零的入箭在 $D$ 为零，故 $PX$ 无非零 $\mathcal L$ 子对象。于是 $\mathcal L$ 中每个对象嵌入某个 $PU'$，$U'\in\mathcal U$。射线上的路径计数给 $\sum_U\dim\Psi_U(PU')$ 为准长和，各口的像两两不同且简单。网格三角在 $P$ 下给短正合，因边界在 $I$，故准长归纳给出 $\mathcal L$ 为以这些口为简单对象的长度范畴。

设 $X\in\mathcal V$，$Pa:PL\to PX$ 满。取三角 $K\to L\xrightarrow a X\xrightarrow\delta\Sigma K$。算得 $\delta\in I$。它到选管项为零，余下由第 276 稿 (1) 前的分解经 $W\in\mathcal W$，写 $\delta=dw$。补成
\[
                   X'\xrightarrow c X\xrightarrow w W\to\Sigma X'.
\]
$Pc$ 同构，且 $c=ab$，故 $Pb(Pc)^{-1}$ 为所需截面。任意到 $PX$ 的满射可以先从某个 $PL$ 满到其源再合成，但这个合成未必直接是 $Pa$。准确做法是先把合成写成从 $H(-,L)$ 的子对象到 $H(-,X)$ 的商对象之箭，用可表盖住子对象并提升到 $H(-,X)$。这样得到某个 $Pa$ 仍满且经原满射分解，于是原满射分裂。$PX$ 投射。

同理给任意 $PX\to PY$ 先取 $Pa:PL\to PX$ 满，使复合为 $Pg$。以上构造给
\[
              PX\xrightarrow{(Pc)^{-1}}PX'\xrightarrow{P(gb)}PY,
                  \qquad \operatorname{cone}(c)\in\mathcal W .     \tag{2}
\]
$X'$ 没有选管项，因为该项会裂入 $X$。特别当 $Y\in\mathcal U$ 时，前接 $c$ 在 $H(-,Y)$ 上同构，故
\[
                 \operatorname{Hom}_{\mathcal R}(PX,PY)=H(X,Y)
                        \quad(X\in\mathcal V,\ Y\in\mathcal U).     \tag{3}
\]

**不满的见证。** 选不可分解可见 $X$。其限制非零，故存在非零 $i:W\to X$，$W\in\mathcal W$。取三角 $W\xrightarrow i X\xrightarrow gY\to\Sigma W$。$Pg$ 同构。若逆为 $Pa$，则 $ag-1_X\in I(X,X)$。该理想真且端环局部，故 $ag$ 可逆，和 $gi=0$ 矛盾。这里无须让 $Y$ 不含正交项。

## 2　投射维数和口的局部配对

对每个选管口 $U$，可取 $X$ 可见且 $0\ne f:U\to X$。确实该方向有正秩对象，口值和等于一般秩，平移后可命中任意指定口。令 $U\xrightarrow f X\to Y\to\Sigma U$ 为三角。因为 $f,\Sigma f\in I$，有
\[
             0\longrightarrow PX\longrightarrow PY
                    \longrightarrow P\Sigma U\longrightarrow0.      \tag{4}
\]
$Y$ 无选管项。若有这样的不可分解项 $L$，$PL$ 到简单对象 $P\Sigma U$ 的核是 $PX$ 的长度子对象，故为零。因此 $PL\to P\Sigma U$ 同构，按长度与口的区别有 $L\simeq\Sigma U$，且三角的这支分量可逆，迫使 $f=0$。于是 (4) 是一阶投射分解。所有长度对象的投射维数至多一，它们也有投射满射。结合每个对象均由某个 $PL$ 满到，得到足够多投射对象。

若 $M\subset PX$，$X\in\mathcal V$，在半单商中取补并提升为 $N\subset PX$。$M\cap N$ 是长度子对象故为零，$PX/(M\oplus N)$ 为长度对象。由投射维数界 $M\oplus N$ 投射，故 $M$ 投射。上述投射满射可全由 $\mathcal V$ 给出，故 $\mathcal R$ 遗传。

对任意口 $V$，(3) 和长度滤过使以 $PV$ 为靶的 Hom 与一阶扩张均有限维，因任意对象都有由上述投射及其直和项组成的一阶分解。记其 Euler 特征为 $\lambda_V$。由 (4)
\[
 \lambda_V(P\Sigma U)=h(Y,V)-h(X,V)
             =[V=\Sigma U]-[V=\tau\Sigma U].                         \tag{5}
\]
确实 $H(\Sigma U,V)$ 有恒等与几乎消失两部分，后者恰为 $H(\Sigma X,V)$ 沿 $\Sigma f$ 的像，非零由 Serre 配对。$H(X,V)\to H(U,V)$ 的秩同理为 $[V=\mathbb S U]$。于是 (5) 对齐次管也成立，差值为零。

## 3　每条选管恰少掉整圈一个秩

$\mathcal Q$ 每方向一个简单对象。$K_0(\mathcal L)\to K_0(\mathcal R)\to K_0(\mathcal Q)\to0$ 正合，由商的子对象提升或 Serre 局部化即得。各 $\lambda_V$ 在一条管的口上组成循环差分矩阵，故在长度部分唯一可能的有理关系属于各管整圈和的张成空间。秩大于一的管仅有限多。取一件每个方向都命中的可见对象并加一次平移，各非齐次管都在第 237 稿 (1) 的对角式中消耗正的有限余维。

现固定管 $C$，方向 $i$。改选各方向的齐次基准口使其避开 $C$，取实际可见 $X$ 命中每方向。由第 236 稿 (4) 和第 237 稿第 2 节，方向 $i$ 的仿射正规化线上，$C$ 对应某个点 $a$，且有属于正交部分的另一点 $b$。在第 234 稿的分式矩阵表示中取两组标量多项式 $p^0,p^1$。每支 $p^0_j$ 是该支各正交点的高次零因子的积。第二组仅在方向 $i$ 改为
\[
                     p_i^1=p_i^0(x_i)\frac{x_i-a}{x_i-b}.
\]
两组都在 $A_\infty(X,X)$。理由是各正交完备因子包含充分深的全部矩阵格，选管因子包含局部标量整环，故两组在每个中心值的完备化中属于原序。原序在正规化矩阵格中有限余维，商由这些完备化检测。这一步也允许不同方向的正交点有共同的常数条件。

同取足够大 $n$，以实际箭 $g_j:X\to T^nX$ 表示。两箭及移位一般可逆，纤维各是正交项与选管项 $L_j$ 的和。于是
\[
        0\to PX\to PT^nX\to P\Sigma L_j\to0.
\]
在每条非基准管 $C'$，纤维的管内部分由局部内射模型中该标量箭的核给出。具体地，纤维到 $X$ 在口上命中其整个底，按第 165 稿的秩式，故在单列模型中单，长正合列给像为核。这是第 236 稿第 2 节同一论证，只在当前管上用，不要求其他管的核为零。基准管上先把 $q_X^n$ 计为整圈参数的 $n$ 次乘单位，局部阶由多项式的次数决定。两箭在各支次数相同，故基准管的核相同。所有其他选管的核也相同，唯 $C$ 增加整圈参数一次。标量的局部参数确为一阶，因为第 236 稿 (4) 给局部分式域的同构，整闭赋值环对应。单列内射的整圈参数核是一个完整循环，故
\[
             0=[P\Sigma L_1]-[P\Sigma L_0]
                =b_i(X)\sum_{U\in C\text{ 的口}}[P\Sigma U].
\]
遍历 $C$ 并用悬移闭性，所有整圈和在有理化后为零。配合 (5) 即得 (1)。本证明不主张整圈和在整群中无挠。

## 4　计数的边界

若 $\mathcal W=0$，上证的分母点 $b$ 不存在，投射性也不能照移，英文稿第 4 部分给 $2s=\operatorname{rk}K_0(\mathcal R)$。若 $\mathcal W\ne0$，(1) 只数一般方向和选管的口差。尤其 $X,Y\in\mathcal V$ 时 $\operatorname{Ext}^1_{\mathcal R}(PX,PY)=0$，原式中 $D(Y,\tau X)^*$ 却可以非零，例如 $Y=\tau X$、$X$ 可见。这解释了为什么须在阿贝尔商之外保留带平移的有向信息。

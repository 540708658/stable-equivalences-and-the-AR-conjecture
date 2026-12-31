# 四倍 Cartan 界取等与角内的迹理想

2026 年 12 月 28 日。以下使用实际普通单模。可以在实际等价的任一端使用，不能据此给抽象稳定单模型系统擅自补一个自入射代数。用第 151、153 稿的正权方向集、正标号集合及记号 $D,E,T_y,S_y,N_y,K,v$。右模，代数已基本化并去掉半单直因子。

## 1　角内迹理想

记 $e$ 为 $E$ 对应的幂等元和，$\Lambda=eAe$。这是 Nakayama 稳定角。对 $y\in D$，取一般对象 $G_y$，在固定顶及根基的参数空间的一个稠密开集上取全部参数。置
\[
                I=\sum_{y,G_y,u:G_y\to A}\operatorname{im}u,
       \qquad R=eIe,\qquad H=\Lambda/R .
\]
可以先把参数开集缩小，使 $\Omega^{\pm1}G_y$ 的顶、底也在正顶点上，并取一般值。按第 142 稿 §2，合痕在有限个这样的族之间传一般点。以下迹理想均不依赖稠密开集的缩小。确实在固定组成列的模族上，到 $A$ 的 Hom 维数固定，由内射性得出。因此在有限个满秩子式片上可取随参数正则变化的基。所有取值都落在某个给定子空间是闭条件。对合痕族先分片选极小分解，或直接用其轨道饱和像稠密，结论相同。

有
\[
 I=A R A\subset J_A,\qquad
 R=\sum_{y,G_y,u:G_ye\to\Lambda}\operatorname{im}u,\qquad
                    \operatorname{soc}\Lambda\subset R .
\]
事实上 $I$ 是双边理想。$G_y$ 可由 $\operatorname{add}eA$ 中的投射满到，并嵌入同一类的内射。先取这两支箭的复合，则各矩阵元都属于 $R$。任何到 $A$ 的箭由内射性延拓，故全迹由这些矩阵元生成。限制到 $e$ 上，满射、单射仍在，得到第二式。所有正顶点都出现于某些 $G_y$ 的顶，因此其投射盖的单底落在合痕里，给第三式。并且
\[
                    \Omega_\Lambda(G_y e)=(\Omega_A G_y)e
\]
在一般位置成立，因为投射盖限制后仍极小，顶支撑在 $E$，根基矩阵限制后仍在角内根基。对逆合痕对偶成立。

约化模 $M$ 取等，即 $a(M)=v^t d(M)$，当且仅当 $MI=0$。这是第 150 稿 (4) 的一般位置版本。各正权方向上的缺额都是两个非负过投射秩之和，$p_A(G_y,M)$ 在上述参数开集上下半连续，因为它是经 $A$ 的复合双线性映射的像维数，两因子的维数都固定。所以一般值零即在整个开集零。对合痕用一般位置的置换即可。注意 $I$ 未必消去所有角外投射的单底，因而这里先限于约化模。

## 2　最大对象的普通实现

第 151 稿的 $\widehat P_i=e_i A/e_i I$，因为该商的顶是一份 $S_i$，单底已经被商去，且任何取等的同顶模都由它满到。对偶用 $\widehat I_j$。限制到 $e$ 给出
\[
                  \mathcal B\simeq\operatorname{mod}H .
\]
确实 $M$ 的顶、底都支撑在 $E$ 时，它是第 86 稿的中间延拓 $K_A(Me)$。且 $MI=0$ 等价于 $(Me)R=0$，因为 $M=(Me)A$ 及 $I=ARA$。反之任一 $H$ 模都这样给出约化模，约化性用 $R$ 包含角内单底。全忠实性可用普通中间延拓的伴随及第 151 稿 (5)，或直接用第 86 稿 (3)。特别 $K$ 是 $H$ 的 Cartan 阵，$H$ 表示有限。

写 $Y_y=G_y e$。有下列一般位置等式，$\bar P,\bar I$ 是 $H$ 上的投射、内射。
\[
             Y_y/Y_yR=\bar P(T_y),\qquad
                    \operatorname{ann}_{Y_y}R=\bar I(S_y).        \tag{1}
\]
第一式因投射盖之核为另一个一般族的模，故包含于盖乘 $R$。第二式由 $Y_y\subset I_\Lambda(S_y)$ 的余核也为一般族得出。具体地，将该余核再嵌入角内投射，复合矩阵系数全在 $R$，故内射包中被 $R$ 消去的部分落在 $Y_y$ 内。这个部分正是 $\bar I(S_y)$。

## 3　取等恰好是一般族上的两层条件

有以下等价
\[
\begin{split}
 v^t C_{EE}v=4v^t K v
 &\quad\Longleftrightarrow\quad
            Y_y R=\operatorname{ann}_{Y_y} R \quad(y\in D\text{ 一般})\\
 &\quad\Longleftrightarrow\quad
          R^3=0,\qquad R^2=\{x\in\Lambda:xR=0\}.
\end{split}                                                       \tag{2}
\]
第一项推出第二项。第 153 稿的满射可直接取 $G_y\to G_y/G_yI$，其右端是最大投射和，因为合痕落在盖乘 $I$。其核取等，因而被 $I$ 消去。限制后核为 $Y_yR$，其中用 $G_y=(G_ye)A$。该核组成列由第 153 稿 (7) 等于 $K^tS_y$，再用 (1) 得出第二项。反向直接按 (1) 计算组成列并按权求和。

第二项推出第三项。所有一般 $Y_y$ 被 $R^2$ 消去，迹表示给 $R^3=0$。置 $Q=P_\Lambda(T_y)$、$L=\Omega_\Lambda Y_y$。盖后接内射包的矩阵元在 $R$。因 $R$ 是双边理想，若 $xR=0$，则 $Rx=0$ 也成立。这里用的是 $R$ 在 Nakayama 自同构下稳定及 Frobenius 配对，证明见下段。因此
\[
       \operatorname{ann}_{Q}R\ \subset L,\qquad
       \operatorname{ann}_{Q}R=\operatorname{ann}_{L}R
                         =LR\ \subset QR^2 .
\]
所有顶点都为某个 $Q$ 覆盖，故为所求等式。第三项推出第二项可直接在合痕嵌入中做同一计算。$Y_y$ 是某支投射间矩阵的像，故 $Y_y\subset I_\Lambda(S_y)R$，从而 $Y_yR\subset\operatorname{ann}_{Y_y}R$。反向包含另需核上的满性，见 §4。

左右零化子的核对如下。取 $\Lambda$ 的 Frobenius 泛函 $\lambda$，$\lambda(ab)=\lambda(b\alpha(a))$。$\alpha$ 保持 $R$，因为 $\nu$ 置换方向且迹对扭转等变，角内自同构的内共轭不影响双边理想。因而 $\lambda(xR)=0$ 与 $\lambda(Rx)=0$ 等价。前者等价于 $xR=0$，后者等价于 $Rx=0$，由非退化性及理想性即可。

## 4　反向只需三次幂零

事实上 $R^3=0$ 一项已充分。从 $Y_y R\subset\operatorname{ann}_{Y_y}R$ 和 (1) 得
\[
                (N_y)_E\le KT_y+K^t S_y .
\]
乘正权再左乘 $v^t$，即 $v^t C_{EE}v\le4v^tK v$，第 153 稿 (5) 给反方向。因此逐列都取等，得到所需满性。亦可用第 153 稿 (4) 在每个方向上直接计算。没有将一般复形在分层后仍正合作为无条件前提。

于是对实际代数可将 (2) 写得更简洁
\[
  \boxed{\quad v^t C_{EE}v=4v^t K v
           \quad\Longleftrightarrow\quad R^3=0.\quad}              \tag{3}
\]
取等时 $R^2$ 自动等于两侧零化子，作为向量空间其维数为 $\dim_k H$。若 $H$ 半单，则 $R=J_\Lambda$，角内根基三次幂为零。$H$ 一般只知道表示有限。这里没有推出 $\Lambda/R^2$ 的代数截面，亦未构造 $R$ 过滤的分次分裂。

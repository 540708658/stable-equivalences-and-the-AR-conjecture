# tame 自入射代数的 Cartan 零方向与齐次 Euler 检验

2026 年 12 月 27 日。设 $D$ 为代数闭域 $k$ 上有限维基本 tame 自入射代数，删去半单块。使用有限维右模。设 $s=s(D)$，$\mathcal T=\underline{\mathrm{mod}}\,D$，$K=K_0(\mathcal T)$。以 $P_i$ 表示单模 $S_i$ 的不可分解投射盖，$d(M)$ 为普通组成向量，$C$ 的第 $i$ 列为 $d(P_i)$。令 $\nu$ 为 Nakayama 函子，$P$ 为其在投射基及单模基上共同的置换矩阵。因为 $\nu P_i$ 是 $S_i$ 的内射包，且 $\nu$ 是正合自等价，
\[
 C^{\mathsf T}=CP=PC,\qquad
 \ker C=\ker C^{\mathsf T},\qquad K=\mathbb Z^s/C\mathbb Z^s.
\]
$C$ 不假设对称。记 $V_{\mathbb Z}=\{a\in\mathbb Z^s:Pa=a\}$。以下命题不要求四周期或对称。

## 1. 正性及范数一的排除

**命题。** 对 $a\in V_{\mathbb Z}$，若 $Ca\ne0$，则 $a^{\mathsf T}Ca\ge2$。若 $Ca=0$，则存在无投射项模 $M$ 满足
\[
 \tau M\simeq M,\qquad g(M):=t(M)-t(\Omega M)=a,
 \qquad t(M)=a^+,\quad t(\Omega M)=a^- .
\]
这里 $t(M)$ 是顶重数列，$a_i^+=\max(a_i,0)$，$a_i^-=\max(-a_i,0)$。可使 $M$ 是两两 Hom 正交的普通砖的直和。$a=0$ 取零模。因而 $C$ 在 $P$ 固定实子空间上半正定，其限制的零空间就是该子空间中的 $\ker C$。

### 证明

使用 [Plamondon–Yurikusa，Theorems 2.3、3.8](https://arxiv.org/pdf/2007.04215#page=5) 的泛分解定理及其 tame 情形。对任意整数向量 $a$，令 $P^\pm=\bigoplus_i P_i^{a_i^\pm}$。在 $\mathcal P=K^b(\operatorname{proj}D)$ 中考虑一般两项复形 $P^-\to P^+$，次数 $-1,0$。按泛分解，它的类可写成
\[
 a=u+\sum_j h_j.
\]
其中 $u=[U]$ 来自若干两项 presilting 直和项，其和 $U$ 仍为 presilting。每个 $h_j$ 来自泛不可分解的非刚性项 $V_j$，其余核 $M_j$ 为满足 $\tau M_j\simeq M_j$ 的一参数族中的普通砖。不同项间的一次正移位 Hom 对一般选择同时为零，重复出现的非刚性向量也允许各自独立选取一般表示。这里用到有限个非空开条件在不可约参数空间中的交仍非空。具体地，最小值 $e(g,h)$ 可在无公共投射项的标准表示空间上取得。任意较大的两项表示空间都含稠密开集，在这个开集上冗余的共同投射项按同构对分裂消去，Hom 维数的最小值亦在开集上取得。

$V_j$ 是 $M_j$ 的极小投射表示，因为 $P^-,P^+$ 没有共同项，微分属于根基，源端冗余零直和项会使 $V_j$ 分解。故
\[
 C h_j=d(M_j)-d(\Omega^2 M_j)
        =(1-P^{-1})d(M_j).
\]
若需核对砖之间的 Hom 正交，设 $V_i=(L_i\to R_i)$，$V_j=(L_j\to R_j)$。则 $\mathcal P(V_i,V_j[1])$ 是 $\operatorname{Hom}_D(L_i,M_j)$ 模去从 $R_i$ 限制的子空间。取 $k$ 对偶并用投射的 Nakayama 对偶，得到
\[
 D_k\mathcal P(V_i,V_j[1])
    \cong\operatorname{Hom}_D(M_j,\ker(\nu L_i\to\nu R_i))
    =\operatorname{Hom}_D(M_j,\tau M_i).
\]
所以不同非刚性项的余核彼此普通 Hom 正交。

当 $Pa=a$，$\nu$ 把上述表示空间经同构送回自身，置换泛分解的不可分解向量且保持两种类型。特别地 $Pu=u$，$P\sum_j h_j=\sum_j h_j$。$U$ 可选为满足 $\nu U\simeq U$ 的复形。事实上两项 presilting 复形的微分在固定两项的表示空间中有开轨道，因为左右换基的切空间余核就是 $\mathcal P(U,U[1])=0$。$U$ 及 $\nu U$ 具有同一对无共同直和项的投射源靶，两个开轨道只能是同一轨道。由
\[
 C\sum_jh_j\in \operatorname{im}(1-P^{-1})\cap\ker(1-P)=0
\]
得到 $Ca=Cu$。上式的交在有理数域中求，有限阶置换的平均投影给出等号。又因 $\ker C=\ker C^{\mathsf T}$，得
\[
 a^{\mathsf T}Ca=u^{\mathsf T}Cu
 =\sum_{n\in\mathbb Z}(-1)^n\dim_k\mathcal P(U,U[n])
 =\dim_k\operatorname{End}_{\mathcal P}U .
\]
最后一步使用 $\mathcal P$ 中的 Serre 函子 $\nu$ 及 $\nu U\simeq U$，正次数由 presilting 消失，负次数由对偶消失。

若此维数为一，则 $U$ 不可分解。对任意不可分解 $V$ 和非零 $f:V\to U$，Serre 对偶和 $\nu U\simeq U$ 给出 $b:U\to V$ 使 $fb\ne0$，因而 $fb$ 为可逆标量。于是 $V\simeq U$。非零有界投射复形在同伦范畴中若无任何非零上同调，则分裂可缩。故可取某个移位投射 $V=P_i[n]$ 非零地映到 $U$。这迫使 $\nu P_i\simeq P_i$ 且 $\dim_k\operatorname{End}P_i=1$。但 $P_i$ 的顶与底均为 $S_i$，因已删去半单块，投影至顶再嵌入底得到非零不可逆端态射，矛盾。

因此 $Ca\ne0$ 时维数至少二。$Ca=0$ 时 $U=0$，取 $M=\bigoplus_j M_j$。极小表示的源靶正是 $P^-,P^+$，给出所述顶重数。半正定性由有理点的稠密性推出。限制到固定实子空间后 $C$ 为对称且值仍在该子空间，故其零空间等于其中的 $\ker C$。证毕。

## 2. 齐次对象实现所有固定整数权

对 $\tau M\simeq M$ 定义
\[
 E_b(M,Y)=\lim_{N\to\infty}\frac1N
       \sum_{n=0}^{N-1}(-1)^n\dim_k\mathcal T(\Omega^nM,Y).
\]
由[有界 Euler 配对 §4](03-euler.md)，极限存在且对第二变量三角可加。若 $e$ 是 $P$ 的阶，则
\[
 2E_b(M,Y)=
 \left(\frac1e\sum_{i=0}^{e-1}P^i g(M)\right)^{\mathsf T}d(Y).
\]
确实，对 $S_j$ 的偶数项用 $\Omega^{2i}M\simeq\nu^{-i}M$，奇数项用 $t(\Omega^{2i+1}M)=P^{-i}t(\Omega M)$，再沿 $Y$ 的组成列相加。无须 $\nu^e M\simeq M$。由第 1 节得到
\[
 \operatorname{Hom}_{\mathbb Z}(K,\mathbb Z)^{\nu}
 \ \subseteq\ \{\,2E_b(M,-):\tau M\simeq M\,\}
 \ \subseteq\ \tfrac1e \operatorname{Hom}_{\mathbb Z}(K,\mathbb Z)^\nu .
\]
特别地，$D$ 弱对称时两个包含均为等号。第一个包含有额外内容。任意固定整权 $a$ 可由一个齐次对象的直和同时满足
\[
 h(M,S_i)=\max(a_i,0),\qquad
 h(\Omega M,S_i)=\max(-a_i,0)
 \qquad(1\le i\le s).
\]
若 $\nu$ 逐对象固定则 $h(\Omega M,S_i)=h(S_i,M)$。一般由 $\Omega^2\nu M\simeq M$ 及 Serre 对偶也有 $h(\Omega M,S_i)=h(S_i,M)$。这组等式同样是任意实际另一端单模像族必须通过的**同时**检验。仅在每个单模上分别找到不同的测试对象不足以证明该检验。

## 3. 对单模数的意义

本节作跨代数比较时，先删去稳定孤立部分，符号 $K,s$ 指余下部分。孤立点按[第 1 稿 §1](01-audit.md)等数加回，不能在其上跨代数识别 $\nu$。

当 $P=1$，取格 $\mathbb Z^s/\ker_{\mathbb Z} C$，以 $C$ 定义内积，其判别配对为[挠配对稿 §2](08-torsion-pairing.md) 的 $\lambda_\mathcal T$。第 1 节说明该正定整格的最小非零平方长度至少为二。故只要已知端 tame 且 $\nu$ 逐对象固定，任意普通加性稳定等价的另一端 $B$ 满足
\[
 s(B)\ge\operatorname{rk}K+
 \min\{\,\operatorname{rk}L:\ L\text{ 为正定整格，最小非零范数至少二，}
       \ (L^*/L,\lambda_L)\simeq(K_{\rm tor},\lambda_\mathcal T)\,\}.
\]
这里范数指内积平方长度，零格的最小非零范数按正无穷处理。若 $K_{\rm tor}=0$ 且稳定范畴非零，必须把零格排除，因为 $C$ 的对角项非零。

**一个额外的小秩排除。** 若判别群平凡，非零正定幺模整格且最小范数至少二的秩至少为八。可引用低维幺模格的分类，也可用 Blichfeldt 界。为避免依赖分类，下面给出所需估计。对于欧氏空间 $\mathbb R^r$ 的格 $L$，假设最小平方长度至少为二。令 $f(x)=\max(1-\|x\|^2,0)$。在任一点 $z$，若有 $v_1,\ldots,v_m\in L$ 满足 $\|z-v_i\|<1$，在 $m\ge1$ 时有
\[
 m\sum_i\|z-v_i\|^2
 \ \ge\ \sum_{i<j}\|v_i-v_j\|^2\ \ge\ m(m-1).
\]
故 $\sum_{v\in L}f(z-v)\le1$。在基本域积分，得到
\[
 \sqrt{\det L}\ge \int_{\mathbb R^r} f(x)\,dx
 = \frac{2}{r+2}\frac{\pi^{r/2}}{\Gamma(1+r/2)} .
\]
右端在 $1\le r\le6$ 时大于一，$r=7$ 时也大于一，具体为 $32\pi^3/945$。因此行列式一强制 $r\ge8$。特别地，在上述非零且挠部为零的情形得到 $s(B)\ge\operatorname{rk}K+8$。该条件下可能还有更强的结构限制，此处未断言每种格均可由代数实现。

**12 点例的进一步排除。** 对判别配对为 $D_d$ 型、秩 $r\le7$ 的正定格 $L$，按[挠配对稿 §5](08-torsion-pairing.md) 取指数二的幺模扩格 $U$。上面的积分界及逐次分裂范数一向量说明 $U\simeq\mathbb Z^r$。于是 $L\simeq D_j\oplus\mathbb Z^{r-j}$，而范数一排除强制 $j=r$。所以 $r\equiv d\bmod4$。对于 12 点例，$K$ 自由秩八、$d=4$。这说明任意自入射另一端均满足
\[
 s(B)=12\quad\text{或}\quad s(B)\ge16.
\]
本结论未使用另一端的曲面模型，尚未排除第二个区间。

**一般 Nakayama 置换的边界。** 当 $P\ne1$ 时，本稿的范数条件只用于固定子格。该子格由各个置换轨道的基向量之和生成，其在 $\mathbb Z^s/\ker C$ 中的像未必饱和。不能把整个非对称 Cartan 矩阵当成正定 Gram 矩阵。

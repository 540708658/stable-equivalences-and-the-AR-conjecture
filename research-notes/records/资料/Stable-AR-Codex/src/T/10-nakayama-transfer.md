# Nakayama 轨道上的秩配对和计数限制

2026 年 12 月 27 日。沿用[挠配对稿](08-torsion-pairing.md)与[泛分解稿](09-tame-index.md)的假设和记号。$D$ 为基本自入射代数，已剔除半单块及可单独计数的稳定孤立点。$C_{ij}=[P_j:S_i]$，$\nu$ 是 Nakayama 函子，$P$ 是它在单模基上的置换，$C^{\mathsf T}=CP=PC$。本稿前三节对一般自入射代数成立，第四节才使用 tame。所有构造只要求加性稳定等价。没有假定 $\nu$ 在整个稳定范畴上阶有限。

## 1. 秩函数群的整描述

令 $L$ 为稳定不可分解对象同构类上的自由阿贝尔群，$d:L\to \mathbb Z^s$ 用无投射项代表取组成向量。对 $f:W\to\Sigma U$，写
\[
 b_f=\langle U\rangle+\langle W\rangle-\langle\Omega\operatorname{Cone}(f)\rangle,\qquad
 r_f(X)=\operatorname{rk}_k\mathcal T(X,f).
\]
记 $R\subseteq\operatorname{Hom}(L,\mathbb Z)$ 为所有 $r_f$ 的整张成。则
\[
 R\simeq \{(b,p)\in L\oplus\mathbb Z^s:\ d(b)=C^{\mathsf T}p\},\qquad
 (b,p)(X)=\dim_k\operatorname{Hom}_D(X,b)-d(X)^{\mathsf T}p .                 \tag{1}
\]
其中普通 Hom 维数对第二变量作整线性延拓。特别地 $r_f\mapsto b_f$ 良定义，记为 $\beta:R\to L$。$\nu$ 在 $R$ 上通过 $(\nu r)(X)=r(\nu^{-1}X)$ 作用，(1) 中的作用是 $(\nu b,Pp)$。

**证明。** 每个 $r_f$ 有所示表示，见[挠配对稿 §2](08-torsion-pairing.md)。反过来，取普通分裂 Grothendieck 群中的虚模 $Z=b-\sum p_i\langle I_i\rangle$。其组成向量零，故是短正合列关系的整组合。任一短正合列两端的投射内射直和项都可先分裂出去，剩下的关系列对应稳定连接箭。由普通 Hom 的连接映射秩公式，(1) 的全部右端均属于 $R$。

若虚模 $Z$ 的普通 Hom 函数 $\dim\operatorname{Hom}_D(X,Z)$ 在无投射项 $X$ 上恒零，它在投射上也为零，因为 $d(Z)=0$。对任意非内射不可分解模 $U$，取从 $U$ 开始的几乎分裂列 $0\to U\to V\to W\to0$。把普通 Hom 函数在 $U,V,W$ 上按 $+,-,+$ 相加，由左几乎分裂性恰得 $U$ 在 $Z$ 中的系数。故 $b=0$。再以所有单模为测试对象得 $p=0$。这证明了单射。$\nu$ 的公式由正合等价直接给出。

由于稳定对象上的 $\nu$、锥对象及合成映射秩可从加性结构恢复，$R,\beta$ 和在 $L$ 上的取值一同被保存。分出单模基并记其余基张成 $L_0$，有整的 $\nu$ 等变分解
\[
 \begin{array}{rcl}
 L&\simeq& L_0\oplus\mathbb Z^s,\quad b\longmapsto(b_0,d(b)),\\
 R&\simeq& L_0\oplus\mathbb Z^s,\quad (b,p)\longmapsto(b_0,p),\\
 \beta&\simeq& 1_{L_0}\oplus C^{\mathsf T}.
 \end{array}                                                          \tag{2}
\]
这里分解本身用到了单模，$\beta$ 本身则是稳定不变量。只取 $\operatorname{coker}\beta$ 得到普通稳定 $K_0$。取固定子群再取余核会提供别的资料，因为取固定子群不总保持满射。

## 2. 固定子群和余不变群的配对

对任一带 $\nu$ 作用的群 $M$ 写 $M^\nu=\ker(1-\nu)$、$M_\nu=M/(1-\nu)M$。定义
\[
 K_+=\operatorname{coker}(\beta^\nu:R^\nu\to L^\nu),\qquad
 K_-=\operatorname{coker}(\beta_\nu:R_\nu\to L_\nu).
\]
这里 $+$、$-$ 仅区分两种构造。$K_-=K_0(\mathcal T)_\nu$，$K_+$ 未直接认作 $K_0(\mathcal T)^\nu$。记 $J:K_+\to K_-$ 为先包含后投影的映射。

设 $P$ 的单模轨道长为 $l_1,\dots,l_a$，$\Delta=\operatorname{diag}(l_i)$。令 $T$ 的列为各个轨道的示性向量，$T^{\mathsf T}T=\Delta$。固定向量写作 $Tz$，余不变坐标为 $T^{\mathsf T}v$。定义整数矩阵 $G$ 满足
\[
 T^{\mathsf T}C^{\mathsf T}=G T^{\mathsf T}.
\]
由于 $T^{\mathsf T}C^{\mathsf T}=T^{\mathsf T}C$，又有
\[
 C^{\mathsf T}T=CT=TG^{\mathsf T},\quad
 H=T^{\mathsf T}CT=G\Delta=\Delta G^{\mathsf T}.
\]
于是 (2) 给出
\[
 K_+=\operatorname{coker}G^{\mathsf T},\qquad
 K_-=\operatorname{coker}G,\qquad J=[\Delta].                           \tag{3}
\]
这里以及下文的余核均取整数余核。特别地两群抽象同构，但 $J$ 不必是同构。

**配对。** 对 $x\in (K_+)_{\rm tor},y\in(K_-)_{\rm tor}$，取代表 $u\in L^\nu,v\in L$，选 $m>0,r\in R$ 使 $mv-\beta r\in(1-\nu)L$。则
\[
 \Lambda(x,y)=-r(u)/m\bmod\mathbb Z
             =\hat x^{\mathsf T}z\bmod\mathbb Z,\qquad
 T\hat x=d(u),\quad Gz=T^{\mathsf T}d(v).                              \tag{4}
\]
它是完美配对。确实，令 $r=(b,p)$，$b=mv-(1-\nu)c$。由于 $u$ 固定，普通 Hom 在 $(1-\nu)c$ 上取值零，且 $G T^{\mathsf T}p=m T^{\mathsf T}d(v)$。代入 (1) 即可取 $z=T^{\mathsf T}p/m$。良定义及完美性由 (3) 和整数 Smith 形证明，具体与[挠配对稿 §2](08-torsion-pairing.md)相同。

若 $q$ 是单模置换阶的任一倍数，$K_-$ 的每个元素均可由 $\nu^q$ 固定的 $v\in L$ 表示。定义
\[
 N_q:K_-\to K_+,\qquad
 [v]\longmapsto\left[\sum_{i=0}^{q-1}\nu^i v\right].
\]
在 (3) 中 $N_q=[q\Delta^{-1}]$，因 $\sum_{i<q}P^i=qT\Delta^{-1}T^{\mathsf T}$。关系 $q\Delta^{-1}G=G^{\mathsf T}q\Delta^{-1}$ 证明良定义。这里无需对所有 $L$ 求有限阶范数，限制到 $\nu^q$ 固定的代表足够。故比较两端时取两边单模置换阶的任一公倍数，就得到共同的不变量
\[
 JN_q=q,\quad N_qJ=q,\qquad
 \lambda_q(x,y)=\Lambda(N_qx,y)=q\,\bar x^{\mathsf T}w\bmod\mathbb Z,
 \quad Hw=\bar y .                                                   \tag{5}
\]
$\bar x,\bar y$ 是 $K_-$ 挠类的整代表。这个对称配对可以退化。若只知道一端单模置换阶，不能直接断言它在另一端也逐个固定单模。检验候选轨道长时可以用公倍数重新计算。

## 3. 判别群的精确大小和退化核

定义另一个稳定不变量
\[
 \delta=\left[\ker\beta_\nu:
       \operatorname{im}(\ker\beta^\nu\longrightarrow\ker\beta_\nu)\right].
\]
由 (2) 它是有限指数 $[\ker_{\mathbb Z}G:\Delta\ker_{\mathbb Z}G^{\mathsf T}]$。记 $t=\operatorname{rk}_{\mathbb Z}K_-$、$r=a-t=\operatorname{rank}_{\mathbb Q}G$，$T_-=(K_-)_{\rm tor}$。对称矩阵 $H$ 除去整零空间后的判别群为
\[
 \mathcal D=(\mathbb Z^a\cap G\mathbb Q^a)/H\mathbb Z^a.
\]
其完美配对 $\lambda_H$ 用分母解定义，即 $\lambda_H(v,v')=v^{\mathsf T}w$ 模整数，其中 $Hw=v'$。有子群 $U=G\mathbb Z^a/H\mathbb Z^a$ 和公式
\[
 \mathcal D/U=T_-,\qquad
 |U|=\frac{\prod_i l_i}{\delta},\qquad
 |\mathcal D|=|T_-|\frac{\prod_i l_i}{\delta}.                          \tag{6}
\]
事实上 $U\simeq\mathbb Z^a/(\Delta\mathbb Z^a+\ker_{\mathbb Z}G)$，且 $\ker G\cap\Delta\mathbb Z^a=\Delta\ker_{\mathbb Z}G^{\mathsf T}$。这也解释了为什么不能直接把行列式乘以所有轨道长度而忽略零空间的格指数。

$qU=0$。配对 (5) 是 $q\lambda_H$ 在商群 $\mathcal D/U$ 上的诱导配对。因此
\[
 \boxed{\quad \operatorname{rad}\lambda_q=\mathcal D[q]/U .\quad}       \tag{7}
\]
这里 $\mathcal D[q]$ 为被 $q$ 消去的子群。特别地若 $\lambda_q$ 完美，则 $U=\mathcal D[q]$。此时 $q$ 为素数 $p$ 时，$\mathcal D$ 的每个 $p$ 初等因子在除去 $U$ 后指数降低一。因此 $|U|\ge p^{\dim_{\mathbb F_p}T_-[p]}$。更一般地，对 $p\mid q$，
\[
 v_p(|U|)\ \ge\ v_p(q)\dim_{\mathbb F_p} T_-[p]
 \quad\text{当 }\lambda_q\text{ 完美时}.
\]
这是作用在候选轨道长度上的数值约束。若所有 $l_i=q$，则 $\delta=q^t$，$G$ 对称，$\lambda_q$ 正是 $G$ 的完美判别配对。对 $l_i\in\{1,p\}$，设有 $m$ 个长轨道，若 $\lambda_p$ 完美则
\[
 m\ge v_p(\delta)+\dim_{\mathbb F_p}T_-[p].
\]
仅用 $K_0$ 的普通生成元数并未计入长轨道数的这条限制。

## 4. tame 条件给轨道格的最小范数

设 $D$ tame，$s>0$。则 $H$ 半正定，且
\[
 H z\ne0\quad\Longrightarrow\quad z^{\mathsf T}Hz\ge2\min_i l_i
 \qquad(z\in\mathbb Z^a).                                             \tag{8}
\]
**证明。** [泛分解稿 §1](09-tame-index.md) 对固定向量 $Tz$ 给出 $\nu$ 稳定的两项 presilting 复形 $V$，$z^{\mathsf T}Hz=\dim_k\operatorname{End}V$。当 $Hz\ne0$ 时 $V\ne0$。

$V$ 可扩成 $\nu$ 稳定的两项 silting 复形。取左极小 $\operatorname{add}V$ 逼近 $D\to V'$，补为三角 $D\to V'\to W\to D[1]$。逼近的唯一性给 $\nu W\simeq W$。$W$ 仍只在 $-1,0$ 两次，$\operatorname{Hom}(V,W[1])=0$ 由三角及 $\operatorname{Hom}(V,D[2])=0$ 得到，$\operatorname{Hom}(W,V[1])=0$ 由逼近的满性得到。再对三角用 $\operatorname{Hom}(W,-)$ 得 $\operatorname{Hom}(W,W[1])=0$。更高正次数自动消失，且三角给出生成性。

基本化后的 silting 直和项类是投射 Grothendieck 群的一组基，见 [Aihara–Iyama，Theorem 2.27](https://arxiv.org/pdf/1009.3370#page=9)。因而在此基上的 $\nu$ 置换与 $P$ 共轭，循环类型相同。具体地，各次幂的迹等于该次幂的不动点个数，按整除关系递推即得到每种轨长的个数。$V$ 的任一不可分解项 $Z$ 的轨道长度至少为 $\min_i l_i$。对长度大于一的轨道，每项贡献恒等及一支到 $\nu Z$ 的非零态射，后者由 Serre 对偶得到。长度为一时 $\dim\operatorname{End}Z\ge2$，见泛分解稿中排除一维端环的论证。逐项求和即得 (8)。

令 $b_r=2\pi^{r/2}/((r+2)\Gamma(1+r/2))$。由于 $H$ 的对角为正，$r\ge1$。结合 (6)、(8) 和[泛分解稿 §3](09-tame-index.md)的格体积估计，有
\[
 \boxed{\qquad |T_-|\frac{\prod_i l_i}{\delta}
             \ \ge\ (\min_i l_i)^r b_r^2,\qquad
       s(D)=\sum_i l_i,\quad r=a-t\ge1.\qquad}                         \tag{9}
\]
若所有轨道等长 $q$，则 $G=H/q$ 为最小范数至少二的半正定整格矩阵。第 8、9 稿的下界可用于 $G$ 和 $\lambda_q$，并把结果乘以 $q$。两端等长条件例如可由所有可能成为单模的稳定对象均有相同 $\nu$ 周期保证。尚未在一般情形下推出等长。

## 5. 使用边界

这些限制允许逐一排除小于已知单模数的候选轨道分拆。未知端按 $s'=\sum l_i$ 枚举时还可检查 $P$ 作用于 $K_0$ 的有理商表示，及 $-1$ 特征子空间上 $C$ 为斜对称矩阵的偶秩条件。一般情形下尚未证明其余分拆一定具有相同的总和。不能把 $K_+$ 直接换成取普通 $K_0$ 后的固定子群，也不能在轨长不一时把 $G$ 当成对称矩阵。


# 在同一 Euler 配对中补回全部漏掉的单模

项目 2，2026 年 12 月 28 日。研究证明，待独立复核。代数闭域 $k$ 上，取有限维基本连通、表示无限的 tame 自入射代数 $A$，以及任意有限维自入射代数 $B$ 到它的普通加性稳定等价。两端的半单块先去掉，稳定孤立部分只比较个数，表示有限部分分开处理。下文不预设 $B$ 为 tame，不假定给定的等价保三角或 $k$ 线性。普通模取右模，$\mathbb S=\Omega\nu=\Sigma\tau$，$\Sigma=\Omega^{-1}$。

## 1　下界

选取[选管稿 §1](StAR-tame-orthogonal-tubes-2026-12-28.md)允许的一批非空、补全、悬移封闭的管 $\mathcal U$。只要求在所选管内部无限根基彼此的 Serre 配对为零，允许外面有非 (B) 管。记 $\mathcal W=\mathcal U^\perp={}^\perp\mathcal U$，$\mathcal V$ 无 $\mathcal U$ 项。用该稿 (2) 的一般像 $D$ 和 $d=\dim D$，在稳定分裂群上作
\[
       \epsilon(X,Y)=d(X,Y)-d(Y,\tau X).
\]
$\epsilon(X,Y)=-\epsilon(Y,\tau X)$，故左右根基相同。记除以根基后的数值群为 $K_\epsilon$。

**定理。** 对每套实际单模系统 $\mathcal Z$，令 $m=|\mathcal Z|$。存在 $m$ 个整类 $u_j$，使
\[
 \boxed{\quad
    \epsilon|_{(u,\Sigma u)}
      =\begin{pmatrix}L&*\\0&L\end{pmatrix},
       \qquad L\ \text{经重排为单位上三角}.\quad}                  \tag{1}
\]
因此 $K_\epsilon$ 同时对任一端含有秩 $2m=2(p+z)$ 的整直和因子。先前[选管稿 (9)](StAR-tame-orthogonal-tubes-2026-12-28.md)仅给 $2(m-|\mathcal Z\cap\mathcal W|)$。这次对 $\mathcal Z\setminus\mathcal W$ 仍用原来的类，其余每项可用一件有简单顶的模减去其顶来补。在某些项无法直接取到这种模时，先在它们中作有限次倾斜变异。变异一直固定全部保留标号。

对于全部 (B) 管的选择，只要有非周期对象便有非空选管，且漏项正是非 (B) 周期管中的标号。此处调用 tame [第 142 稿 §4](../../tame/142-saturated-families.md)及一般状态确由整管实现的结果。在全周期输入中仍可用任一满足要求的选管，未断言必有这种选择。

## 2　怎样在实际模一侧计算

将 $\mathcal U,\mathcal W,\mathcal V$ 按给定等价搬回任一实际端。$\mathcal W$ 仍是两向稳定正交部分，它是厚子范畴，因为 $\mathcal U$ 的对象集对移位封闭。$\nu$ 置换其中的普通单模。这里仅用非孤立部分上 $\Omega,\mathbb S,\tau$ 的对象恢复，见 tame [第 3 稿 §1](../../tame/03-euler.md)。

在 $\mathcal V$ 两端，$I(X,Y)$ 就是从全部 $\mathcal U$ 对象求值为零的箭，这是选管稿 (3) 及其反向。它在普通加性等价下传递。因此 $D=H/I$ 的维数可在任一实际端计算，理由是不可分解源的稳定端环局部，剩余除环为 $k$，故每个商空间的维数等于其模长。其余情形用选管稿的表，$D(V,U)=H(V,U),D(U,V)=0,D(U,U')=F(U,U')$，$F$ 为有限路径商。等价保这些维数。于是可以在实际端直接作下面的普通短列与三角计算，无须搬运其指定连接箭。

设
\[
              R\longrightarrow X\xrightarrow f S\longrightarrow\Sigma R,
     \qquad R\in\mathcal W,\quad X,S\in\mathcal V .
\]
由所选管与 $R$ 的全部移位正交，$H(U,f)$ 和 $H(U,\tau f)$ 皆为同构。故在 $D$ 中前接 $f$、后接 $\tau f$ 均为单射。第二个测试变量在 $\mathcal U$ 时，直接用表和双向正交亦然。对每个 $Z$ 有
\[
 \begin{split}
    s_f(Z)&=\epsilon(X-S,Z)\\
      &=d(X,Z)-d(S,Z)+d(Z,\tau S)-d(Z,\tau X),\\
           &\hspace{8mm}0\le s_f(Z)\le h(R,Z).                      \tag{2}
 \end{split}
\]
两个差各非负，且各自至多是未过商的相应复合余核维数。后两者之和等于 $h(R,Z)$，因第一项是 $H(X,Z)\to H(R,Z)$ 的秩，第二项对偶后是 $H(R,Z)\to H(\Omega S,Z)$ 的秩。这是 tame [第 194 稿 §2](../../tame/194-irreducible-cones.md) 的相邻秩论证，此处不要求 $f$ 不可约。

## 3　补回能由保留投射接触的单模

在实际端记代数为 $\Lambda$。以 $e$ 为全部保留单模的顶点和，即除去在 $\mathcal W$ 中的普通单模。$e\ne0$，因任一所选管的口到某个普通单模的箭非零。记 $\mathcal O$ 为被删的普通单模集合。由厚性，组成因子都在 $\mathcal O$ 中的模属于 $\mathcal W$。

对每个 $S$ 在 $e$ 上，取
\[
       L_S=e_S\Lambda/(e_S J_\Lambda e\Lambda).
\]
它的顶为 $S$，而 $L_Se$ 为 $e\Lambda e$ 的单模，故 $\operatorname{rad} L_S$ 全由 $\mathcal O$ 组成。若 $S\in\mathcal U$，则 $L_S=S$，因为与 $\mathcal W$ 的一次扩张为零。对每个 $T\in\mathcal O$，有
\[
        T \text{ 出现在某个 } L_S
          \quad\Longleftrightarrow\quad e\Lambda e_T\ne0.            \tag{3}
\]
事实上左边等价于 $e\Lambda e_T/(eJ_\Lambda e)e\Lambda e_T\ne0$，用 Nakayama 引理。

给所有 $L_S$ 固定由顶向下的普通组成列，并将这些列依次读完。每遇到第一次出现的 $T\in\mathcal O$，就取当时的截断商，最底一层为刚出现的 $T$。再商掉一个与这个 $T$ 交为零的极大子模，使所得 $X_T$ 的底恰为 $T$。顶仍为原来的 $S=S(T)$，且有
\[
    0\to R_T\to X_T\xrightarrow{f_T} S(T)\to0,\qquad
      [R_T:T]=1,\quad [R_T:T']=0\quad(T'\text{ 比 }T\text{ 后出现}).
\]
其中 $R_T$ 只含 $\mathcal O$ 因子。$X_T$ 不可分解，因为其顶单。$X_T$ 非投射且不在 $\mathcal W$，因为 $S(T)$ 被选管检出且 $H(U,f_T)$ 可逆。它也不在 $\mathcal U$，因为有从 $T$ 来的稳定非零底箭，$T\in\mathcal W$。故 $X_T,S(T)\in\mathcal V$。

令 $u_T=[X_T]-[S(T)]$，对保留单模 $Z$ 取 $u_Z=[Z]$。由 (2)
\[
       \epsilon(u_T,Z)=0,\qquad
       \epsilon(u_T,u_{T'})=0\quad(T'\text{ 后出现}).
\]
第一式用 $H(R_T,Z)=0$。第二式用任何非零 $R_T\to X_{T'}$ 的像必含 $T'$。又有
\[
             \boxed{\qquad\epsilon(u_T,u_T)=1.\qquad}               \tag{4}
\]
确实 $d(X_T,X_T)\ge1$，$d(S(T),X_T)=0$，故 (2) 中的第一差至少为一。上界 $h(R_T,X_T)\le1$ 由 $X_T$ 单底 $T$ 和 $[R_T:T]=1$ 得到。沿 $R_T$ 的组成列逐层用普通 Hom 即可。

移位块也没有漏项。对每件保留单模或所构造的 $X_{T'}$ 记作 $Y$，有
\[
 \epsilon(\Sigma u_T,Y)=s_{f_T}(\Omega Y)=0,\qquad
 \epsilon(\Sigma Y,u_T)=-s_{f_T}(\mathbb S Y)=0.
\]
上界分别为 $h(R_T,\Omega Y)=h(Y,\nu R_T)$ 及 $h(R_T,\mathbb S Y)=h(Y,R_T)$，两者因 $Y$ 由保留顶生成而为零。保留单模之间的块直接用选管稿 (9)。先列保留单模，再按首次出现的**逆序**列出 $u_T$，即得 (1) 在目前这批对象上的结论。没有把同一 $T$ 的多次出现重复计数。

## 4　让尚未出现的点接触保留投射

这一步只改动实际端的普通模模型。每次变异都与已给的加性稳定等价复合。

记 $P_j=e_j\Lambda$。令 $J_0=\{j:e\Lambda e_j=0\}$，它包含于被删集合，且在 Nakayama 置换下封闭。若非空，写 $N=\bigoplus_{i\notin J_0}P_i$，取极小左 $\operatorname{add}N$ 逼近 $a_j:P_j\to E_j$，$j\in J_0$。在 $K^b(\operatorname{proj}\Lambda)$ 作
\[
                 T=N\oplus\bigoplus_{j\in J_0}
                          [\,P_j\xrightarrow{a_j}E_j\,]
\]
两项在 $-1,0$ 次。记括号项为 $T_j$。这是基本倾斜复形。正一次自 Hom 消失由每支 $P_j\to E_i$ 或 $P_j\to N$ 经 $a_j$ 分解得到，更高次由次数得到。极小逼近在 $\nu$ 作用下仍极小，故 $\nu T\simeq T$，Serre 对偶给所有负次消失。生成性由锥得。括号项极小，$-1$ 次不可分解，若分出仅在零次的项就违背逼近极小性。因此各项不可分解且不同。

按 [Rickard 倾斜定理及自入射情形的说明](https://www.wemath.cn/~ccxi/Papers/Articles/xz-ds.pdf) 得新代数 $\Lambda'=\operatorname{End}(T)$ 及相应导出等价，新右投射对应 $T$ 的各项。$\Lambda'$ 自入射也可直接由 $\nu T\simeq T$ 和 Serre 对偶得到。它仍连通，因为分块会给旧导出范畴正交分解，而旧不可分解投射由非零 Hom 连通，且联合检测所有有界对象。等价模掉完美复形给自入射稳定范畴三角等价。这里用的是自己构造的导出等价，不对原等价增加性质。

全部保留单模保持原对象。确实各 $E_j$ 都没有 $e$ 上的投射项，因为 $\operatorname{Hom}(P_j,P_i)=0$ 对 $i\in e$ 成立。对每个保留的 $S$，$\operatorname{Hom}(T,S[l])$ 只在 $l=0$ 的原 $P_S$ 分量为一维。故旧保留单模在新端仍是相应单模。对新端其余单模，拉回后从旧 $e\Lambda$ 的各次 Hom 为零，所以其所有普通上同调均只含旧 $\mathcal O$ 因子。用截断三角知其稳定像在 $\mathcal W$。这就验证了新被删点仍恰为所需数目，没有假定一一保持它们的原有同构类。

旧的非零接触保持，因为未改变各 $P_i$，$i\notin J_0$。连通性及自入射的对偶性保证存在某个 $j\in J_0$ 有 $\operatorname{Hom}(P_j,N)\ne0$，否则反向亦零，给出直积分解。对该 $j$ 有 $E_j\ne0$ 且
\[
      \operatorname{Hom}(T_j,e\Lambda)
               \simeq \operatorname{Hom}(E_j,e\Lambda)\ne0 .
\]
前式用 $\operatorname{Hom}(P_j,e\Lambda)=0$，后式用 $E_j\in\operatorname{add}N$ 的每个不可分解项都有到 $e\Lambda$ 的非零箭。因此 $J_0$ 的大小严格下降。有限步后 (3) 覆盖全部被删点。§3 的整类经稳定等价送回同一个 $\mathcal T$，两向 $D$ 的维数及 $\epsilon$ 不变，(1) 得证。配对矩阵幺模，以与这些类的配对值乘该矩阵逆即给整数收缩。

## 5　当前逻辑边界

(1) 同时对两套系统成立，且补回的各 $u_T$ 在一般方向列及所选管全部口值上为零。新增信息来自这些类对其他对象的 $\epsilon$，不能从 $b$ 单独恢复。尚未证明 $K_\epsilon$ 有限秩，也未证明上述直和因子等于整个数值群。即使有限秩，两套系统均给下界也不能推出等数。结论只用于实际系统，不能以此推断每套抽象 sms 均有这种普通投射与倾斜模型。

# 有限域上的随机投射呈示

2026 年 12 月 13 日。计数用普通实数。这里得到一个各项非负的求和公式，总和直接给出单模数。先在任意分裂基本代数上证明，再用于自入射代数。与《稳定AR猜想-Hall乘法中的逆与求和次序》比较，这里的无穷和不需要带符号的换序。还须比较稳定等价对投射呈示的影响。

## 1. 概率及矩

令 \(A\) 为 \(k=\mathbb F_q\) 上的分裂基本有限维代数，单模数为 \(a\)，右投射模记为 \(P_i=e_i A\)。用列向量 \(d(M)_i=\dim M e_i\) 记普通组成重数。写 \(P_u=\bigoplus_i P_i^{u_i}\)（当下标为向量时），\(P_{\beta_1(M)}\to P_{\beta_0(M)}\to M\to0\) 为极小投射呈示，置
\[
 \begin{aligned}
 \gamma(M)&=\beta_0(M)-\beta_1(M),\\
 w_s&=\prod_i\prod_{j=1}^{s_i}(1-q^{-j})\qquad(s\in\mathbb N^a),&
 c&=\prod_{j\ge1}(1-q^{-j})^{-1}.
 \end{aligned}
\]
\(\mathbb N\) 含零。若 \(s\) 有负坐标，约定 \(1/w_s=0\)。

**命题。** 对任意 \(h\in\mathbb Z^a\)，有
\[
       \boxed{\displaystyle
       \sum_{[M]}\frac{q^{h^{\mathsf T}d(M)}}
                  {|\operatorname{Aut}_A M|\,w_{\gamma(M)-h}}
            =c^a .}                                                    \tag{1}
\]
对包括零模在内的全部有限维模同构类求和。将各项乘 \(c^{-a}\) 得概率分布，记为 \(\mu_h^A\)。对每个固定模 \(Y\)，有
\[
 \begin{aligned}
       \mathbb E_{\mu_h^A}\#\operatorname{Sur}_A(M,Y)
                   &= q^{h^{\mathsf T}d(Y)},\\
       \mathbb E_{\mu_h^A}\#\operatorname{Hom}_A(M,Y)
                   &= \sum_{L\le Y} q^{h^{\mathsf T}d(L)}.              \tag{2}
 \end{aligned}
\]
第二式右端按实际子模求和。

取 \(u=(n,\ldots,n)^{\mathsf T}\)，\(v=u+h\)，其中 \(n\) 足够大。在 \(\operatorname{Hom}_A(P_u,P_v)\) 中均匀选 \(f\)，令 \(M_n=\operatorname{coker}f\)。对非负向量 \(v\)，到给定模 \(Y\) 的满射数为
\[
        q^{v^{\mathsf T}d(Y)}\frac{w_v}{w_{v-\beta_0(Y)}} .
\]
事实上，满性只须在顶上检验，至顶的每个映射有同样多的提升。若 \(g:P_v\to M\) 满，核 \(K\) 同构于 \(\Omega M\oplus P_{v-\beta_0(M)}\)，故
\[
             u-\beta_0(K)=\gamma(M)-h .
\]
先取 \(g\)，再取 \(P_u\to K\) 的满射，除以 \(|\operatorname{Aut}_A M|\) 和全部 \(f\) 的个数，得
\[
 \Pr(M_n\cong M)=
       \frac{w_u w_v}{w_{v-\beta_0(M)}}\,
       \frac{q^{h^{\mathsf T}d(M)}}{|\operatorname{Aut}_A M|\,w_{\gamma(M)-h}} .
                                                                         \tag{3}
\]
当 \(v-\beta_0(M)\) 有负坐标时，右边按约定为零。固定 \(M\) 令 \(n\to\infty\)，前面的比值趋于 \(c^{-a}\)。

还要排除概率质量逸出。对任意 \(Y\)，每个满射 \(g:P_v\to Y\) 满足 \(gf=0\) 的概率为 \(q^{-u^{\mathsf T}d(Y)}\)，因为 \(P_u\) 投射。故
\[
       \mathbb E\#\operatorname{Sur}_A(M_n,Y)
             =\frac{w_v}{w_{v-\beta_0(Y)}}q^{h^{\mathsf T}d(Y)}
             \le q^{h^{\mathsf T}d(Y)}.
\]
按像求和给出 \(\mathbb E\#\operatorname{Hom}_A(M_n,Y)\) 的一致上界。取 \(Y=D_k({}_AA)\)，左端就是 \(\mathbb E q^{\dim M_n}\)，所以维数尾部的概率一致趋于零。每个维数范围内只有有限多个同构类，故 (3) 的极限是概率分布，得 (1)。再对固定 \(Y\) 用 \(Y\oplus Y\) 控制 Hom 个数的二次矩，便可对满射个数取期望的极限，得 (2)。

这里 (2) 的满射矩也唯一确定 (1) 给出的概率分布。可直接用 [Sawin, Theorems 1.3, 3.6](https://arxiv.org/pdf/2006.04934)，把右模视为反代数的左模，将另一分布取成常值序列。这里单模种数及各一次扩张群有限，\(q^{h^{\mathsf T}d(Y)}\le |Y|^{\max_i |h_i|}\)。上面从 (3) 出发的存在性及具体求和均不依赖此唯一性。

## 2. 两项复形的写法

记 \(K=K^b(\operatorname{proj} A)\)。对两项极小投射复形
\[
                  T=(Q^{-1}\xrightarrow{f}Q^0)
\]
记 \(h(T)=[Q^0]-[Q^{-1}]\) 为投射重数的差，\(e(T)=\dim\operatorname{Hom}_K(T,T[1])\)，以及
\[
             w(T)=\frac{|\operatorname{Aut}_K T|}
                              {q^{\dim\operatorname{End}_K T}} .
\]
同一定义用于普通模时写 \(w(M)\)。则
\[
           \boxed{\displaystyle
              \sum_{[T]:\, h(T)=h}\frac{q^{-e(T)}}{w(T)}=c^a .}          \tag{4}
\]

确实，令 \(M=\operatorname{coker} f\)。极小性指 \(f\) 为根基映射，故 \(Q^0\to M\) 是投射盖。\(T\) 分解为 \(M\) 的极小投射呈示复形 \(T_M\) 和只在 \(-1\) 次的投射项 \(P_s[1]\)，其中 \(s=\gamma(M)-h\)。这个分解也说明给定 \(h\) 后 (4) 中的同构类和 (1) 的非零项逐一对应。

对 \(T_M\)，取余核给出从复形自同态环到 \(\operatorname{End}_A M\) 的满同态，因为投射性允许逐项提升。核在根基中，理由是任何在余核上可逆的复形自同态在两个投射盖上都可逆。再模去零伦映射不改变半单商。复形 \(T_M\) 没有只在 \(-1\) 次的直和项，故
\[
                w(T)=w(M)w_s .
\]
这里 \(w\) 只依赖端环的半单商，因为环的单位群映满半单商的单位群，且每个纤维大小等于根基的元素个数。

把 \(\operatorname{Hom}_A(Q^{-1},Q^0)\) 模去零伦项，先模去因子在靶一侧经过 \(f\) 的项，再模去源一侧的项，得到
\[
 \operatorname{Hom}_K(T,T[1])
  \cong\operatorname{coker}
         [\operatorname{Hom}_A(Q^0,M)\longrightarrow
                               \operatorname{Hom}_A(Q^{-1},M)] .
\]
投射性保证相应的提升。右边方括号中的核为 \(\operatorname{End}_A M\)，因而
\[
                   e(T)=\dim\operatorname{End}_A M
                              -h^{\mathsf T}d(M).                      \tag{5}
\]
代入就得到 (4)。还有一个有限截断的等式。在 (4) 左侧只取 \(Q^0=P_z\) 且固定 \(z\ge0,\ z-h\ge0\) 的项，则其和为
\[
                         \frac{q^{-z^{\mathsf T}(z-h)}}{w_z w_{z-h}}. \tag{6}
\]
在固定两项的全部同态中，模根基为零的比例是 \(q^{-z^{\mathsf T}(z-h)}\)。对每个轨道用 (3) 的计数，把 \(v,u\) 分别换成 \(z,z-h\)，因余核顶恰为 \(z\)，分母 \(w_{v-\beta_0(M)}\) 等于一，得到 (6)。

## 3. 稳定同构类上的求和

以下设 \(A\) 自入射，无半单块，\(C_{ij}=\dim e_i A e_j\)，\(\det C\ne0\)。记 \(X\) 为稳定同构类的无投射项代表。\(w(X)\) 可在稳定端环上计算，因为经投射模分解的自同态在端环根基中。用《稳定AR猜想-Hall乘法中的逆与求和次序》§1 的三角不变量
\[
           r(X,X)=\dim\operatorname{End}_A X-d(X)^{\mathsf T} C^{-1}d(X).
\]
对 \(h\in\mathbb Z^a\) 定义
\[
 \Theta_{A,h}(X)=
  \sum_{\substack{s,t\in\mathbb N^a\\ \gamma(X)+s-t=h}}
      \frac{q^{-(d(\Omega^2 X)+C^{\mathsf T}t)^{\mathsf T}C^{-1}
                         (d(X)+C^{\mathsf T}s)}}{w_s w_t}.
\]
则
\[
       \boxed{\displaystyle
        c^a=\sum_{[X]\ {\rm stable}}
              \frac{q^{-r(X,X)}}{w(X)}\Theta_{A,h}(X).}                 \tag{7}
\]
事实上，将 (1) 中的 \(M\) 写成 \(X\oplus P_s\)，则 \(\gamma(M)=\gamma(X)+s\)，且 \(w(M)=w(X)w_s\)。记 \(t=\gamma(M)-h\)。用
\[
    d(M)-C^{\mathsf T} h=d(\Omega^2 X)+C^{\mathsf T}t
\]
以及 \(r(M,M)=r(X,X)\)，(5) 就给出 (7)。所有项非负，有限总和保证这里的分组和比较均合法，即使 \(C\) 没有任何正定性也成立。

若 \(A,B\) 之间有线性三角等价 \(F\) 且两端均分裂基本自入射、无半单块，则 \(C_A\) 非奇异时 \(C_B\) 也非奇异，因稳定 Grothendieck 群同时有限。记 \(b=\ell(B)\)，则对任意 \(h\in\mathbb Z^a,\ l\in\mathbb Z^b\)，都有绝对收敛的公式
\[
 c^b-c^a=
      \sum_{[X]\ {\rm stable}}\frac{q^{-r(X,X)}}{w(X)}
           \bigl(\Theta_{B,l}(FX)-\Theta_{A,h}(X)\bigr).               \tag{8}
\]
这里 \(FX\) 取无投射项代表。稳定等价保持 \(r,w\)，但 (7) 中 \(\Theta\) 用了两个普通组成向量和极小投射呈示的重数差。若能证明对某些 \(h,l\)，每个 \(\Theta_{B,l}(FX)\) 都不大于 \(\Theta_{A,h}(X)\)，则有 \(b\le a\)。还可以直接比较和。下面说明把两个投射模逐一传递为何尚不足以消去括号。

## 4. 在实际等价双模下的误差

取约化的双伴随张量函子 \(F:\operatorname{mod}A\to\operatorname{mod}B\) 及 \(G\) 给出的 Morita 型稳定等价，设
\[
 GF(-)\cong 1\oplus
       \bigoplus_{i,j} \bigl((-)\,e_i\otimes_k e_j A\bigr)^{p_{ij}} .
\]
以 \(D\) 记 \(F\) 在投射重数上的矩阵。对 \(T=(Q^{-1}\xrightarrow{f} Q^0)\)，置 \(M=\operatorname{coker} f,\ L=\ker f\)。则
\[
              h(FT)=D h(T),\qquad
              e(FT)=e(T)+\sum_{i,j}p_{ij}\dim L e_i\,\dim M e_j .     \tag{9}
\]
复形的可缩项可以随时去掉。用伴随将 \(e(FT)\) 算作从 \(GFT\) 到 \(T[1]\) 的 Hom。对投射双模修正，在向量空间上分解两项复形 \(T e_i\)，除去可缩项后得到 \(L e_i\) 在 \(-1\) 次和 \(M e_i\) 在零次。只有前者贡献，因 \(\operatorname{Hom}_K(e_j A[1],T[1])\cong M e_j\) 而 \(\operatorname{Hom}_K(e_j A,T[1])=0\)。这证明 (9)。

用另一个伴随将源与靶改成 \(T,GFT[1]\)，则得到等价的公式
\[
       e(FT)=e(T)+\sum_{i,j}p_{ij}\dim M e_i\,
                                \dim\operatorname{Hom}_A(L,e_j A).    \tag{10}
\]
这里 \(\operatorname{Hom}_K(T,e_j A[1])\cong\operatorname{Hom}_A(L,e_j A)\)，因为 \(e_j A\) 内射。因此在不删投射 stalk 直和项时，一次 Hom 只能增加。删去这些直和项会同时改变 \(h\) 和 \(e\)，而且 \(FT\) 的同构类未必遍历 \(D h\) 处的全部类。项目《SMS方向研究记录》§11 有关于呈示去掉这些直和项的具体计算。

对 (2) 也有一个不含极限的比较。写 \(\epsilon:FG\to 1\) 为余单位，则
\[
 \mathbb E_{\mu_h^A}\#\operatorname{Sur}_B(FM,Y)
   = \sum_{\substack{L'\le GY\\
                   \epsilon_Y(F L')=Y}} q^{h^{\mathsf T}d(L')}
   \ \ge\ q^{(Dh)^{\mathsf T}d(Y)}
   =\mathbb E_{\mu_{Dh}^B}\#\operatorname{Sur}_B(-,Y).                 \tag{11}
\]
确实，在伴随下按 \(M\to GY\) 的实际像求和即可。因 \(G\) 正合忠实，余单位满，故整项 \(L'=GY\) 必出现。忠实性来自 \(FG\) 有恒等直和项。又 \(d(GY)=D^{\mathsf T}d(Y)\)，这是在投射模上使用伴随。即使 \(h=0\)，也可能有其它项。例如 \(Y\) 是单模时，所有非零 \(L'\) 都贡献，因为嵌入 \(L'\to GY\) 对应于非零态射 \(FL'\to Y\)。所以不能把 (11) 当成传递后仍具有完全相同的满射矩。

## 5. 普通 Hom 个数矩阵的逆

同一个实数 \(c^a\) 还可由有限方阵的逆得到。先只假设 \(A\) 分裂基本。对全部维数不超过 \(N\) 的模同构类取矩阵
\[
                 H_N(X,Y)=\#\operatorname{Hom}_A(X,Y).
\]
则 \(H_N\) 可逆，且对每一对固定的 \(X,Y\)，极限
\[
                   K(X,Y)=\lim_{N\to\infty}H_N^{-1}(X,Y)
\]
存在，有
\[
             K(X,Y)\in (-1)^{\dim X+\dim Y}\,c^a\mathbb Q_{\ge0}.       \tag{12}
\]
若 \(H\) 为不限制维数的同一矩阵，则 \(HK=KH=1\)，每个条目绝对收敛。这里 \(K\) 只表示矩阵。

在自入射情形，若无半单块，则对任意投射模 \(P,Q\)，
\[
                    K(P,Q)=\mathbf 1_{P\cong Q}\,
                                      \frac{c^a}{|\operatorname{Aut}P|}.       \tag{13}
\]
一般情形也有 \(K(0,0)=c^a\)。

### 5.1. 有限逆矩阵

记 \(E(X,Y)\) 为 \(X\) 中商同构于 \(Y\) 的子模数，\(M(X,Y)\) 为 \(Y\) 中同构于 \(X\) 的子模数，\(\Delta(X,X)=|\operatorname{Aut}X|\)。按像分解给出 \(H_N=E\Delta M\)，这里三矩阵都限制在同一维数范围。两边的三角矩阵在对角线上都是一。令
\[
 \eta(W)=
 \begin{cases}
    (-1)^{\sum_i n_i}q^{\sum_i\binom{n_i}{2}},
             & W\cong\bigoplus_i S_i^{n_i},\\
    0,        & W\text{ 非半单}.
 \end{cases}
\]
对非零 \(W\)，有 \(\sum_{U\le W}\eta(U)=0=\sum_{U\le W}\eta(W/U)\)。前者只需在 socle 中求和，后者只需在顶中求和，按每个顶点用有限 \(q\)-二项式公式即可。因此两个三角矩阵的逆分别在原来的子模计数上以核、余核的 \(\eta\) 加权。于是
\[
 H_N^{-1}(X,Y)
    =\sum_{\dim Z\le N}
       \frac{1}{|\operatorname{Aut}Z|}
       \sum_{\substack{L\le Z\\L\cong X}}\eta(Z/L)\,
       \sum_{\substack{J\le Z\\Z/J\cong Y}}\eta(J).                     \tag{14}
\]
所有非零项的符号相同，恰为 (12) 中的符号。这一公式也适用于任意对子商封闭的有限同构类集合。

### 5.2. 收敛及有理因子

令 \(Z=Z'\oplus S^m\)，其中 \(S^m=\bigoplus_i S_i^{m_i}\)，\(Z'\) 无简单直和项。非零项要求
\[
              \operatorname{rad} Z\subseteq L,\qquad
              J\subseteq\operatorname{soc} Z .
\]
所以 \(\dim\operatorname{rad} Z'\le\dim X\)，且 \(\operatorname{soc} Z'\subseteq\operatorname{rad} Z'\)。由内射包络可知 \(Z'\) 只取有限多个同构类。另一边也可用 \(\dim\operatorname{top} Z'\le\dim Y\) 及投射盖得到同一结论。固定 \(Z'\)，写其顶及 socle 的分量维数为 \(a_i',b_i'\)。则
\[
 |\operatorname{Aut} Z|
   =|\operatorname{Aut} Z'|\, w_m\,
          q^{\sum_i(m_i^2+(a_i'+b_i')m_i)} .
\]
这由两向交叉 Hom 的维数及不相交的不可分解直和项得到。

以下暂略去一个顶点的下标。在 \(Z\) 的顶上，固定 \(L/\operatorname{rad}Z\) 在 \(\operatorname{top}Z'\) 上的投影，设其维数为 \(d\)，与外加 \(k^m\) 的交维数为 \(u\)。这样的局部选择有
\[
             {m\brack u}_q\, q^{d(m-u)}
\]
个。它们只差从指定投影到 \(k^m\) 模去交空间的图以及交空间的选择。图可由从 \(Z'\) 到外加半单项的剪切自同构消去，故 \(L\) 的同构类只由各处指定的投影及 \(u\) 决定。相对地，在 \(Z\) 的 socle 中固定 \(J\cap\operatorname{soc}Z'\)，设维数为 \(l\)，又设 \(J\) 在外加 \(k^m\) 中投影的余维为 \(v\)。这样的局部选择有
\[
             {m\brack v}_q\,q^{(b'-l)(m-v)}
\]
个。这次用从外加半单项到 \(\operatorname{soc} Z'\) 的映射消去图。商的同构类只由这些交空间及 \(v\) 决定。因此 \(X,Y\) 固定后，除 \(m\) 外的选择只有有限多种。

在这个顶点，\(Z/L\) 和 \(J\) 的维数分别为 \(a'+m-d-u\) 和 \(l+m-v\)。将两次选择数、两个 \(\eta\) 因子及自同构群阶代入 (14)，再用
\[
              {m\brack u}_q=q^{u(m-u)}\frac{w_m}{w_u w_{m-u}},
\]
则除去不依赖 \(m\) 的有理数，所得正项为
\[
             q^{-m}\frac{w_m}{w_{m-u}w_{m-v}},
                     \qquad m\ge\max(u,v).                             \tag{15}
\]
这里 \(w_m\) 等使用单个整数的约定。因 \(w_m\) 介于 \(c^{-1}\) 与一之间，级数收敛。令 \(t=q^{-1}\)，将 \(w_m/w_{m-v}\) 展开为 \(t^m\) 的多项式，用
\[
            \sum_{m\ge u}\frac{t^{j m}}{w_{m-u}}
                   =t^{ju}c\,w_{j-1}\qquad(j\ge1)
\]
求和即可，因 \(m<v\) 且 \(m\ge0\) 时上述多项式的值为零。末式由分拆生成函数或递推得到。故每一顶点带来一个因子 \(c\) 及有理数，证得 (12)。

### 5.3. 与原矩阵相乘

为说明 \(HK\) 的绝对收敛，固定 \(X,Y\)，将 \(\sum_W H(X,W)|K(W,Y)|\) 按 (14) 展开。仍用上节记号，以 \(W\) 代替其中的 \(L\)。固定右端 \(Y\) 已足以限制 \(Z'\) 及 \(v\)，故只需再容许 \(u\) 任意增大。上节抽出 (15) 时，余下的因子中依赖 \(u\) 的部分为
\[
         \frac{q^{\binom{a'-d-u}{2}-du-u^2}}{w_u}
\]
（这里 \(\binom{x}{2}=x(x-1)/2\)）。分子指数为 \(-u^2/2+O(u+1)\)。而 \(\#\operatorname{Hom}_A(X,W)\) 在各处的 \(u\) 上至多增加指数为一次的因子，因为 \(W\) 只多出简单直和项。故绝对收敛。在反代数上取向量空间对偶即得 \(KH\) 的同一结论。由 (14) 的同号性，各有限逆条目的绝对值有极限绝对值作上界，所以可以在有限矩阵的两个乘法等式中取极限。

对于 (13)，非零项中的 \(P\hookrightarrow Z\) 及 \(Z\twoheadrightarrow Q\) 都分裂，而相应商和核都半单。投射模没有简单直和项，故 \(P\cong Q\)，且 \(Z\cong P\oplus S^m\)。对包含的子模及投影的核分别数图，得到因子 \(\#\operatorname{Hom}(P,S^m)\) 及 \(\#\operatorname{Hom}(S^m,P)\)。确实，分裂嵌入在 \(P\) 分量上的投影可逆，因为通过半单项的自同态在端环根基中。满射同理。两个因子恰好抵消自同构群阶中的交叉项。故
\[
        K(P,P)=\frac1{|\operatorname{Aut}P|}
                    \sum_m\frac{q^{-\sum_i m_i}}{w_m}
               =\frac{c^a}{|\operatorname{Aut}P|}.
\]
取 \(P=0\) 时上面的计算本身不需自入射性及无半单块。

特别地，在零模所在行，(14) 强制 \(Z\) 半单，所以 \(K(0,Y)\) 在非半单模上为零。若 \(Y=S^n\)，则
\[
             K(0,S^n)=c^a
                     \frac{(-1)^{\sum n_i}q^{-\sum_i n_i(n_i+1)/2}}
                          {w_n}.
\]
这是对每个顶点把 (14) 的和化成
\(\sum_{m\ge n}(-1)^n q^{-m-\binom n2}/(w_n w_{m-n})\) 得到的。虽然上述两个矩阵乘积逐坐标绝对收敛，这一论证仍未证明任意三个无穷矩阵之间的结合律，也未把普通 Hom 个数矩阵变为稳定不变量。

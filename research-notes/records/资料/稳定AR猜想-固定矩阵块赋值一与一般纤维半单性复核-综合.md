# 固定矩阵块赋值一与一般纤维半单性复核

综合，2026 年 12 月 26 日。项目内部独立复核。

**复核结论**　[整数赋值与单列模篇](稳定AR猜想-单条关系下固定矩阵块的整数赋值与单列模.md)与[支撑及倾斜变异篇](稳定AR猜想-固定矩阵块的支撑与倾斜变异后的剩余阶.md) §§1–6 合用，能推出原命题。没有发现改变半单性结论的缺口。证明中应始终区分 \(C/tM\) 与 \(C/tC\)，以及 Nakayama 自同构和 Nakayama 函子在右投射标号上的方向。下文写出这两处和其余关键步骤。

设 \(k\) 代数闭，\(O=k[[t]]\)，\(K=k((t))\)。\(L\) 是有限自由 Frobenius \(O\)-代数，闭纤维 \(B=L/tL\) 基本、连通、非半单。假设从几何一般单模到闭纤维单模的分解矩阵 \(d_L\) 在整数上满射。设
\[
        L_K=F\times F',\qquad F=\varepsilon L_K=\operatorname{End}_K(V),
        \qquad \varepsilon\notin L .
\]
若相对于 \(O\) 的投射中心有元素在 \(F\) 上取到赋值一的标量，则 **\(L_K\) 在 \(K\) 上半单**。不预设 \(F'\) 约化、半单或分裂。结论也没有断言几何半单。

## 1. 左右对偶及投射中心

固定 Frobenius 泛函 \(\lambda\)，约定 \(\lambda(xy)=\lambda(y\tau(x))\)，并将泛函延到 \(K\)。由完美性，\(\tau\) 在中心上为恒等，因而保留两个分量。分量间乘积为零，所以限制到各分量的配对均非退化。在 \(F\) 上有唯一的 \(W\in\mathrm{GL}_K(V)\) 使
\[
             \lambda_K(X)=\operatorname{Tr}(WX),\qquad
             \tau|_F=\operatorname{Ad}(W).
\]
置 \(a=W^{-1}\)，\(C=\rho(L)\)，\(I=L\cap F\)，其中 \(\rho\) 是投影。由 \(L\) 的完美配对，得到
\[
 I=\{Y\in F:\lambda_K(YL)\subseteq O\}
  =\{Y\in F:\operatorname{Tr}(WYC)\subseteq O\}.                 \tag{1}
\]
这一步用的是整个 \(L\) 的自对偶性。对任一 \(C\)-稳定满格 \(P_0\subset V\)，取 \(M_0=\operatorname{End}_O(P_0)\)，即有
\[
                  a M_0\subseteq I\subseteq C\subseteq M_0.
\]
同时 \(aCa^{-1}=C\)。

对投射中心须核对两个方向。乘法 \(L\otimes_O L\to L\) 是外侧双模满射，且在 \(O\) 上分裂。若 \(L\to L\) 经投射双模分解，将第二支提升到乘法的源即可。反向，任何这样的提升也给出一个投射分解。故只需计算与外侧作用交换的张量的乘积。取 \(p_i,q_i\) 使 \(x=\sum_i p_i\lambda(q_i x)\)。在同构
\[
 L\otimes_O L\longrightarrow\operatorname{End}_O(L),\qquad
       x\otimes y\longmapsto(v\longmapsto x\lambda(yv))
\]
下，所需张量对应于左 \(L\)-线性自映射，故为右乘某个 \(b'\in L\)。张量正是 \(\sum_i p_i b'\otimes q_i\)。

扩到 \(K\) 后可按两个分量取对偶基。在 \(F\) 上取 \(E_{ij},aE_{ji}\)，因为 \(\lambda_K(aE_{ji}X)=X_{ij}\)。令 \(b=\rho(b')\)，则
\[
             \sum_{i,j}E_{ij}baE_{ji}=\operatorname{Tr}(ba)\,1_F.
\]
因此投射中心在 \(F\) 上的标量集合**恰为** \(\{\operatorname{Tr}(ba):b\in C\}\)。此式没有因子 \(\dim_K V\)。变异后需要的是任意选定 \(b'\) 都能给出投射中心元这一方向。

## 2. 先排除幂等元，再作赋值归纳

\(L\) 有限于完备局部环，\(tL\subseteq J(L)\)，\(L/J(L)=B/J(B)\cong k^n\)。若 \(I\not\subseteq J(L)\)，则对某个 \(i\)，\(e_i I e_i\) 含局部角的单位，故 \(e_i\in I\)。这样 \(d_L\) 的第 \(i\) 行只可能在 \(F\) 对应的一个几何单模列非零。由整满性，该项 \(v_i=\dim_K e_iV\) 等于一，且这样的行至多一行。由于 \(\tau(I)=I\)，顶点 \(i\) 必为其置换的不动点。

于是 \(\dim_k e_i B e_i=\dim_K e_i L_K e_i=1\)。另一方面，\(i\) 固定使该不可分解投射的顶与底同构。它不能为单模，否则在自入射基本代数上它同时是单内射模，给出半单直因子。故顶和底贡献两次同一组成因子，迫使角维数至少为二。矛盾。因此
\[
                              I\subseteq J(L).                     \tag{2}
\]

任意 \(Y\in I\) 在 \(P_0/tP_0\) 上作用幂零，故 \(\operatorname{Tr}(Y)\in tO\)。更重要的是 \(IC\subseteq I\)，所以 \(\operatorname{Tr}(Yc)\in tO\) 对每个 \(c\in C\) 成立。由 (1)
\[
       \operatorname{Tr}(W(t^{-1}aY)c)=t^{-1}\operatorname{Tr}(Yc)\in O,
       \qquad t^{-1}aY\in I.
\]
以 \(a\in I\) 为首项，得 \(t^{1-q}a^q\in I\) 对每个 \(q\ge1\) 成立。令 \(r=\dim_K V\)，\(\delta=\operatorname{val}(\det a)/r\)。取行列式得 \(q\delta\ge q-1\)，故 \(\delta\ge1\)。这里既未假定 \(a\) 为整可逆矩阵，也未将 \(I\subseteq J(L)\) 加强成 \(I\subseteq tM_0\)。

取 \(d\) 使 \(t^dM_0\subseteq C\)。所有 \(q\in\mathbb Z\) 均有 \(a^q t^dM_0a^{-q}\subseteq M_0\)。将 \(a^q\) 作 Smith 分解，以 \(n_i\) 记初等因子指数，对矩阵单位得 \(d+n_i-n_j\ge0\)。平均值为 \(q\delta\)，故 \(|n_i-q\delta|\le d\)。

若 \(\delta>1\)，对每个 \(b\in C\)，取 \(A=t^{-1}ba\)。由 \(a\) 规范化 \(C\)，
\[
                     A^q\in t^{-q}Ca^q\subseteq tM_0
                     \quad(q\text{ 充分大}).
\]
这里也可不用特征值。选这样的 \(q\)，格 \(P_*=\sum_{j=0}^{q-1}A^jP_0\) 被 \(A\) 保持，且 \(A^qP_*\subseteq tP_*\)。故 \(\operatorname{Tr}(A)\in tO\)，所有 \(\operatorname{Tr}(ba)\) 均在 \(t^2O\)，与假设矛盾。于是 \(\delta=1\)。

置 \(T=t^{-1}a\)。对正负整数次幂的统一界给出
\[
               P_0\subseteq P=\sum_{q\in\mathbb Z}T^qP_0
                                 \subseteq t^{-d}P_0 .
\]
因 \(O\) Noether，\(P\) 是满格，\(TP=P\)，且 \(C\) 保持 \(P\)。\(T\) 在此格上实现逆 Nakayama 扭转。

## 3. 由正交补得到支撑

改取 \(M=\operatorname{End}_O(P)\)。由 \(T\in M^\times\) 和 (1) 得 \(tM\subseteq I\)，且对 \(U=P/tP\)、\(C_0=C/tM\) 有
\[
     C_0^\perp=\{X\in\operatorname{End}_k(U):
                  \operatorname{Tr}(\bar T^{-1}X C_0)=0\}
               =I/tM .
\]
因为 \(W=t^{-1}T^{-1}\)，右边的条件正是提升 \(X\) 到 \(M\) 后满足 (1)。这里 \(C_0\) 是 \(B\) 在 \(U\) 上的像。一般 \(C/tC\to C_0\) 还有核 \(tM/tC\)。

令 \(\mathfrak p\) 为保持 \(U\) 的根基滤过的所有矩阵，\(\mathfrak n\) 为严格降低该滤过的矩阵。\(\bar T^{\pm1}\) 规范化 \(C_0\)，故也保持滤过。于是
\[
          \mathfrak n\subseteq C_0^\perp
                    \subseteq J(C_0)\subseteq\mathfrak n.
\]
第一个包含来自严格上分块矩阵的迹为零，第二个来自 (2) 和 \(L\to C_0\) 满射，第三个来自根基滤过的定义。因此三个包含均为等号。由配对非退化和 \(\dim\mathfrak p+\dim\mathfrak n=r^2\)，得 \(C_0=\mathfrak p\)。

\(C_0\) 是基本代数的商，故其对角块只能全为一维，而且不同对角位置给出不同的 \(B\)-单模。这样 \(U\) 为单列模，各 \(v_i\) 为零或一。又 \(\bar T\) 保持每层，故每个出现的标号都由 Nakayama 置换固定。写 \(S=\{i:v_i=1\}\)。在提升根基滤过的基下，\(C\) 正是上三角矩阵代数在 \(M\) 中的模 \(t\) 原像，\(I\) 是严格上三角矩阵空间的原像。由 \(I\subseteq J(C)\) 及 \(C/I=k^S\) 得
\[
                 I=J(C),\qquad t\varepsilon\in I .               \tag{3}
\]

将基的最后若干项乘 \(t\) 并移到最前，跨越分割的两块分别乘 \(t\) 与除以 \(t\)，故新基下 \(C\) 仍有上述形式，标号循环移动。\(T^{\pm1}\) 在 \(C\) 中，也保持所得格。每个出现的标号都能取作顶。上三角矩阵代数的中心化子为 \(k\)，故 \(\operatorname{End}_B(U)=k\)。由顶标号固定且只出现一次，\(U\) 非投射，故 \(P\) 非投射。一般纤维上 \(\operatorname{End}_{L_K}(V)=K\)，所以 \(\operatorname{End}_L(P)=O\)。赋值一的投射中心元给出的双模自映射与 \(P\) 张量后经投射左格分解，因为 \(P\) 在 \(O\) 上自由。于是经投射分解的自映射理想含 \(tO\)，由非投射性知它恰为 \(tO\)。从 \(P\xrightarrow{t}P\to U\) 的短正合列和 \(\operatorname{End}_L(P)\twoheadrightarrow\operatorname{Hom}_L(P,U)\) 得 \(t\) 在 \(\operatorname{Ext}^1_L(P,P)\) 上单射。该有限 \(O\)-模到 \(K\) 后为零，因为 \(V\) 是 \(F\) 上的投射单模。由此得自扩张消失。

## 4. 支撑未满时的变异

### 4.1. 箭的方向和轨道

从本节起用右投射 \(P_i=e_iL\)，其同态空间为 \(\operatorname{Hom}_L(P_j,P_i)=e_iLe_j\)。若 \(\tau\) 在顶点上的置换为 \(\pi\)，则
\[
             u=\sum_i e_{\pi(i)}\tau(e_i)\equiv 1\bmod J(L)
\]
是单位，且 \(u\tau(e_i)u^{-1}=e_{\pi(i)}\)。取 \(\lambda'(x)=\lambda(xu)\)，其 Nakayama 自同构为 \(\operatorname{Ad}(u)\tau\)。在矩阵块上 \(W\) 改为 \(\rho(u)W\)，行列式赋值不变。故可令 \(\tau\) 实际置换这些幂等元。

对 \(e=\sum_{i\in S} e_i\)，有 \(\tau(e)=e\)。闭纤维上的配对在 \(eB(1-e)\) 与 \((1-e)Be\) 间非退化。若 \(S\) 非空且未满，连通性使这两处都非零。若 \(eJ(B)(1-e)\subseteq J(B)^2\)，在每个从 \(e\) 到 \(1-e\) 的根基乘积中插入 \(e+(1-e)\)，将第一次跨越处改写为根基平方，便有 \(eJ(B)^m(1-e)\subseteq eJ(B)^{m+1}(1-e)\) 对所有 \(m\ge1\) 成立。由幂零性矛盾。

取 \(i\in S,\ j\notin S\) 使 \(e_i(J(B)/J(B)^2)e_j\ne0\)。以 \(J\) 记 \(j\) 的整个 \(\pi\)-轨道。它与 \(S\) 不交。对每个 \(l\in J\)，提升闭纤维中到保留项加法闭包的极小左逼近，记为 \(a_l:P_l\to Q_l\)。因投射项间的 Hom 换底成立，对每个保留项用 Nakayama 引理可得提升后的分解性。固定 \(a_l\) 的靶自映射约化可逆，故可逆。这说明提升也极小。上述箭是 \(\bar P_j\to\bar P_i\) 的映射。若 \(Q_j\) 不含 \(P_i\)，经 \(\bar Q_j\) 的分解必落入根基平方，矛盾。

### 4.2. 两项复形及换底

对 \(l\notin J\) 取 \(X_l=P_l[0]\)，对 \(l\in J\) 取 \(X_l=(P_l\xrightarrow{a_l}Q_l)\) 置于 \(-1,0\) 次。写 \(X=\bigoplus_lX_l\)，\(L_1=\operatorname{End}_{K^b(\mathrm{proj}\,L)}(X)\)。在闭纤维中，链映射 \(\bar X\to\bar X[1]\) 仅可能有从 \(\bar P_l\) 到保留项直和的分量。它经 \(\bar a_l\) 分解，分解的后一支即给出零伦。更高正次由次数消失。

**置换方向。** 约定 \(\lambda(xy)=\lambda(y\tau(x))\) 时，\(D_k B\cong {}_1 B_\tau\)，同构由 \(x\mapsto(y\mapsto\lambda(yx))\) 给出，此处泛函取模 \(t\)。因此右投射上的 \(\nu_B\) 把 \(\bar P_i\) 送到 \(\bar P_{\pi^{-1}(i)}\)。两组标号都由这个置换保持，极小逼近的唯一性给
\[
                       \nu_B\bar X_i\cong\bar X_{\pi^{-1}(i)} .
\]
投射模的自然对偶 \(D_k\operatorname{Hom}_B(P,Q)\cong\operatorname{Hom}_B(Q,\nu_B P)\) 逐项应用于有界复形，配对在源的第 \(m\) 项取符号 \((-1)^m\)。相邻两项的微分由自然性带相反符号相消，故取同调后得原稿的对偶公式。于是负次 Hom 也为零。由锥三角可取回所有投射项，得生成性。

各 \(\bar X_l\) 的微分都是根基映射。对两项复形，若自映射在 \(-1\) 次可逆，借逼近性将其逆补成链自映射。两种复合在 \(-1\) 次为恒等，故在零次均可逆，由此原自映射可逆。若在 \(-1\) 次不可逆，则恒等减去它可逆。因此端环局部。零伦映射在各项的顶上为零，故同伦等价必为逐项同构。各标号给出互不同构的不可分解项。

\(\operatorname{Hom}_L^\bullet(X,X)\) 有界且逐次有限自由。用可逆矩阵条目逐对分出可缩复形后，余项微分模 \(t\) 全零。由闭纤维移位消失，余项只在零次。因此 \(L_1\) 有限自由，零次同调的自然换底映射在所有换底下均为环同构，非零次仍消失，生成三角也保留。这里分去可缩项只用于证明上同调的换底，乘法由原 Hom 复形上的自然映射保持。

令 \(B_1=L_1/tL_1\)，\(e_i^{(1)}\) 为对应的投影。闭纤维基本，且有右模同构
\[
      e_i^{(1)}D_k B_1\cong\operatorname{Hom}(\bar X,\nu_B\bar X_i)
                            \cong e_{\pi^{-1}(i)}^{(1)}B_1 .
\]
故 \(B_1\) 为 Frobenius 代数，按原标号其 Nakayama 自同构的置换仍为 \(\pi\)。若 \(B_1\) 不连通，投射复形同伦范畴会由两组全移位正交的项生成，并分为两个非零正交直和部分。的确，两部分生成的厚子范畴仍正交，其直和对锥和直和项封闭。于是正则模也分为两部分，每部分都非零，否则它不能生成全范畴。这使 \(B\) 不连通。故 \(B_1\) 连通。变异时至少有两个顶点，故 \(B_1\) 非半单。将其 Frobenius 泛函任意线性提升，配对的行列式模 \(t\) 非零，因而 \(L_1\) 也为 Frobenius 阶。

### 4.3. 整满性与新支撑

令 \(G\) 按行记录 \(X_l\) 各项投射重数的交错和。把保留项排在前面，得
\[
                        G=\begin{pmatrix}1&0\\ H&-1\end{pmatrix}
\]
其中对角块为相应大小的带号单位矩阵。因此 \(G\) 整可逆。每个几何一般右单模 \(Y\) 给出右 \(L_{1,\bar K}\)-模 \(\operatorname{Hom}(X_{\bar K},Y[n])\)，作用为预复合。取其幂等元分量的维数，对 \(n\) 作交错和，即得到 \(Gd_L\) 的 \(Y\) 列。每个这样的模的维数向量都是 \(d_{L_1}\) 各列的非负整组合，故
\[
                   \mathbb Z^n=\operatorname{im}(Gd_L)
                          \subseteq\operatorname{im}d_{L_1}.
\]
这里的 Hom 在普通导出范畴中计算。源为有界投射复形，Euler 和可直接按项计算。几何左右单模通过向量空间对偶配对，幂等元分量维数相同。

在 \(F\) 上，\(P_l\varepsilon=0\) 对 \(l\in J\) 成立。因此 \(X_K\varepsilon\) 集中于零次。它与 \(X_K(1-\varepsilon)\) 双向无映射，其端环给出 \(L_{1,K}\) 的一个分裂矩阵块 \(F_1\)，单位记为 \(\varepsilon_1\)。保留项的标号在此矩阵块上的秩不变。\(Q_j\) 含 \(P_i\)，使 \(j\) 的新秩至少为一。这里只需正秩，新秩等于一要在下一节以后重用第 3 节得出。

## 5. 一个保留角如何恢复赋值一

固定上述 \(i\in S\)。\(X_i=P_i[0]\) 使
\[
             e_i^{(1)}L_1 e_i^{(1)}\cong e_iLe_i .
\]
它按一般纤维的分量给出相同的投影，因为 \(X_K\) 分到 \(F\) 上就是右乘 \(\varepsilon\)。旧角在对应直线上的交为
\[
                      e_iLe_i\cap K\varepsilon e_i=tO\,\varepsilon e_i .
                                                               \tag{4}
\]
确实，角投到秩一分量的标量环是 \(O\)，因为这是含 \(O\) 的有限整子代数且 \(O\) 整闭。由 (3) 交包含右边，若更大，便含非零幂等元 \(\varepsilon e_i\in I\)，与 (2) 矛盾。故 (4) 成立并传到新角。特别 \(\varepsilon_1\notin L_1\)。

记 \(f=e_i^{(1)}\)，\(p=\varepsilon_1 f\)。由 §4.2 中的置换计算，可调整 \(L_1\) 的泛函使 \(\tau_1(f)=f\)。取 \(D=fL_1 f\)。对 \(x\in D,\ y\in L_1\)，
\[
       \lambda_1(xy)=\lambda_1(xfyf),\qquad
       \lambda_1(yx)=\lambda_1(fyfx).
\]
故 \(D\) 与投影 \(y\mapsto fyf\) 的核双向正交，泛函在 \(D\) 上仍给完美配对。在 \(F_1\) 上写 \(\lambda_{1,K}(X)=\operatorname{Tr}(W_1X)\)。\(W_1\) 与 \(p\) 交换，且 \(p\) 秩一，故 \(W_1p=wp\)，\(w\in K^\times\)。直接在角上应用 (1)，得
\[
 D\cap Kp
   =\{\alpha p:\lambda_{1,K}(\alpha pD)\subseteq O\}
   =\{\alpha p:\alpha wO\subseteq O\}
   =w^{-1}Op.
\]
中间等号用了 \(D\) 在 \(Kp\) 上的投影为 \(Op\)。再由 (4)，\(\operatorname{val}(w)=-1\)。在 §1 的公式中令 \(b'=f\)，就得到一个新投射中心元，其 \(F_1\) 分量上的标量为
\[
                   \operatorname{Tr}(pW_1^{-1})=w^{-1}.
\]
这里取秩一投影，故即使特征整除新矩阵块的大小也成立。这一步没有用给定中心元在倾斜变异下的传递。

至此，新阶满足全部三条假设。对新阶重用 §§1–3，新支撑内每个标号都由 Nakayama 置换固定，且秩为一。总顶点数不变，支撑严格增大，至多再经有限次变异便占满。由于新旧顶点置换相同，新加入的 \(j\) 必原来就固定。选取整个轨道作变异是合法的，其长度为一是事后推论。

## 6. 补阶根基的对偶格及半单性

假设现在支撑已满，重新记阶为 \(L\)。令
\[
                L'=(1-\varepsilon)L,\qquad I'=L\cap F'.
\]
\(I,I'\) 分别是到 \(L',C\) 的核。两个投影给
\[
               L'/I'\cong L/(I+I')\cong C/I=k^S .
\]
另一方面 \(I\subseteq J(L)\) 给 \(L'/J(L')\cong L/J(L)=k^S\)。\(L'/I'\) 半单使 \(J(L')\subseteq I'\)，比较两个商的维数得到 \(I'=J(L')\)。此处必须已经占满支撑。

取 \(x\in I'\)，对任意 \(y\in L'\) 选提升到 \(L\)，其与 \(y\) 之差在 \(F\) 上，故 \(\lambda_K(yx)\in O\)。于是有左 \(L'\)-模映射
\[
              I'\longrightarrow D_O L'=\operatorname{Hom}_O(L',O),
              \qquad x\longmapsto (y\longmapsto\lambda_K(yx)).
\]
左作用按 \((a\varphi)(y)=\varphi(ya)\) 给出。任意 \(O\)-线性泛函沿 \(L\to L'\) 拉回，由完美性唯一写为 \(\lambda(-x)\)，\(x\in L\)。它在 \(I\) 上为零，而 \(KI=F\)，故 \(x\) 的 \(F\) 分量为零，即 \(x\in I'\)。这同时给出单性及满性。没有要求补阶本身为 Frobenius 阶。

对左格 \(N\) 有
\[
               \operatorname{Hom}_{L'}(N,D_O L')
                         \cong\operatorname{Hom}_O(N,O).
\]
因此 \(J(L')\) 对 \(O\)-分裂短正合列是内射对象。对任一非零有限左格 \(N\)，选简单商 \(T_0\) 及投射盖 \(Q_0\to T_0\)。此盖存在，因为 \(L'\) 有限于完备局部环。它的核 \(J(L')Q_0\) 是 \(J(L')\) 有限直和的直和项，因此也有上述内射性。拉回得
\[
            0\to J(L')Q_0\to N\times_{T_0} Q_0\to N\to0.
\]
这列在 \(O\) 上因 \(N\) 自由而分裂，中项为格，故又在 \(L'\) 上分裂。此处用内射性的是拉回列，未对含有挠模 \(T_0\) 的投射盖列使用内射性。由分裂得到 \(N\to Q_0\) 在顶上满，因而满，再由投射性分出 \(Q_0\)。按 \(O\)-秩归纳得所有有限左格均投射。每个有限维 \(L'_K\)-模都可取一组 \(K\)-基的 \(L'\)-张成作为满格，故都是投射。于是 \(L'_K\) 半单，加回 \(F\) 得终点的一般纤维半单。

最后往回取一次变异。若 \(L_{1,K}\) 半单，则 \(\operatorname{add}X_K\) 由 \(\operatorname{Hom}(X_K,-)\) 等价于有限生成投射右 \(L_{1,K}\)-模范畴。各移位之间正交，同一移位的映射均可拆为同构和零映射。因此各移位的有限直和及直和项对锥封闭。这里有界投射同伦范畴的幂等元可分裂。具体可先取极小复形，零伦自映射在每项均落入根基，组成幂零理想，模此理想的幂等元可提升并逐项分裂。由生成性，正则模 \(L_K\) 也在上述加法范畴中，其端环是有限个半单模端环的直积，故 \(L_K\) 半单。逐步倒推即得原命题。这个论证只用倾斜复形的消失和生成性质，与原稿引用的 [Keller §1.6 的 Rickard 定理](https://webusers.imj-prg.fr/~bernhard.keller/publ/EncycloKeller.pdf) 相容。

## 7. 两个边界检验及未核范围

**一次确实要扩大支撑的情形。** 令 \(C_2=\left(\begin{smallmatrix}O&O\\ tO&O\end{smallmatrix}\right)\)，取
\[
          L=\{(a,X,b)\in O\times C_2\times O:
                        a\equiv X_{11},\ b\equiv X_{22}\pmod t\}.
\]
\(\lambda(a,X,b)=(a+b-\operatorname{Tr}X)/t\) 完美。以 \(e_1=(1,E_{11},0),e_2=(0,E_{22},1)\) 分别配上 \((t,0,0),(0,0,t)\)，得两个 Gram 块 \(\left(\begin{smallmatrix}0&1\\1&t\end{smallmatrix}\right)\)；余下两个基元 \((0,E_{12},0),(0,tE_{21},0)\) 互配为 \(-1\)，自配为零。闭纤维是两点定向圈模三次根基的代数，两箭的乘积分别为上述两个标量基元的负类，再乘箭为零。分解矩阵按三个分量为
\[
                        \begin{pmatrix}1&1&0\\0&1&1\end{pmatrix}.
\]
选第一个标量块，\(\varepsilon\) 非整，泛函在此块的系数为 \(1/t\)，用 \(b'=e_1\) 得赋值一。其支撑只有第一点。极小左逼近 \(P_2\to P_1\) 由 \(E_{12}\) 给出，因为闭纤维该方向的异角一维。变异后选中块变为二阶矩阵块，支撑为两点。特征二也可用保留的秩一角进行 §5 的计算。

**若把赋值一放宽到正赋值。** 取 \(L=O[x]/(x^2(x-t))\)，泛函取次数小于三的代表的 \(x^2\) 系数。在 \(1,x,x^2\) 基下其配对矩阵沿副对角线全为一，副对角线以前为零，故完美。特殊纤维是 \(k[x]/(x^3)\)，几何分解矩阵为 \((1,1)\)。一般纤维为 \(K[x]/(x^2)\times K\)。在 \(x=t\) 的块上，\(\varepsilon=x^2/t^2\notin L\)，\(W=t^{-2}\)。故投射中心在此处的标量像正是 \(t^2O\)。补阶为 \(O[x]/(x^2)\)，且 \(I'=(x-t)\subsetneq (x,t)=J(L')\)，因模去 \(I'\) 得 \(O/(t^2)\)。所以即使支撑已满，放宽赋值条件也会使补阶根基的等式和一般纤维半单性同时失效。

本次范围截至一般纤维半单性。第二篇后来增加的 §7 中关于双列代数、完整 SMS 和普通稳定等价的计数应用未作独立复核。没有重核此前的一般投影或任何形变应用。

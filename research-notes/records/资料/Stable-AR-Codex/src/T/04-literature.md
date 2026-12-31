# 文献核查与适用边界

核查对象为两份交接稿对周期、分类、勘误、稳定管和中心的引用。本文的定理号均按链接版本。域 $k$ 代数闭，代数有限维，采用右模，做箭图计算前先取基本代数。$s$ 为非投射单模同构类数。下文论及的加权曲面模型均连通。$f$ 为三角剖分的箭置换，$\bar\alpha$ 是同源另一支箭，$g(\alpha)=\overline{f(\alpha)}$，$n_\alpha$ 为 $g$ 轨道长度，$m_\alpha$ 为轨道重数，$c_\alpha$ 为非零轨道参数，$b$ 只数 $f$ 的不动点。交接稿构造段把轨道长度写为 $m_\alpha$，在本文的文献记号下应读作 $n_\alpha$，该族实际重数均为 $1$。

## 一　无虚箭的两个样例及整个参数族

**通过。** [Erdmann–Skowroński，Weighted Surface Algebras，Theorem 4.11](https://arxiv.org/pdf/1703.02346#page=18) 要求连通三角剖分箭图至少有三个顶点，保证可实现为有向三角剖分曲面。交接稿的循环三元组只要每个字母恰出现两次、箭按位置区分、底图连通，就给出两入两出的三角剖分箭图。无须假设曲面定向，也无须先证明该箭图是标记曲面的无二圈邻接箭图。

[同文 §5 及 Definition 5.1](https://arxiv.org/pdf/1703.02346#page=21) 限 $m_\alpha n_\alpha\ge3$。$A_\alpha$ 是沿 $g$ 的长 $m_\alpha n_\alpha-1$ 前缀，$B_\alpha$ 是长 $m_\alpha n_\alpha$ 的完整循环。生成关系为 $\alpha f(\alpha)=c_{\bar\alpha}A_{\bar\alpha}$ 及 $\alpha f(\alpha)g(f(\alpha))=0$。对 $A_{r,j}$，所有 $m_\alpha=c_\alpha=1$ 且 $n_\alpha\ge3$，关系一致，原箭图即 Gabriel 箭图。投射 $e_iA$ 的前缀基见 [Corollary 5.6 的证明](https://arxiv.org/pdf/1703.02346#page=23)，推论正文给的是维数。

[同文 Theorems 1.1–1.2](https://arxiv.org/pdf/1703.02346#page=4) 在该定义下给出表示无限、tame、对称。多项式增长当且仅当是非奇异四面体，双模周期恰四当且仅当不是奇异四面体。需分别排除两个结论的例外。$s=6+12r+6j\ge18$，故所有六顶点四面体均已排除。双模周期四推出稳定对象逐个以四为周期，单模在该文定理下的最小周期也是四。不同论断之间不可随意逆推。

**独立交叉。** [Ladkani，From groups to clusters，Theorem 7.1 及 Proposition 7.4](https://arxiv.org/pdf/1608.00321#page=39) 要求 $m_\alpha n_\alpha\ge3$ 及相应例外参数限制，穿孔单边形和四面体都不会出现在这里。故完整路径代数关系与本族有限路径代数表示相符。[Propositions 7.7、7.9(a)](https://arxiv.org/pdf/1608.00321#page=41) 给出前缀基及 Cartan 公式 $C=N^{\mathsf T}\operatorname{diag}(m_O)N$，其中 $N_{Ov}$ 是轨道 $O$ 中源为 $v$ 的箭数。该文将 Cartan 计算留给读者，交接稿按前缀终点数给出的证明正好补足。$m_O=1$ 时即为 $C=N^{\mathsf T}N$。

**普通势和超势须区分。** [同文 Proposition 5.17](https://arxiv.org/pdf/1608.00321#page=32) 的 (a) 给超势，(b) 在特征不整除 $\mu_f\mu_g$ 时给普通势。$\mu_g$ 为所有 $m_O$ 的最小公倍数。无 $f$ 固定环时 $\mu_f=1$，有固定环而边界变形全零时 $\mu_f=3$，有非零变形时该文取 $\mu_f=6$。交接稿族 $\mu_f=\mu_g=1$，所以即使在特征三也有普通势。该普通势对每个 $f$ 三循环取一次循环路径，对每个 $g$ 轨道减去一次循环路径。循环导数按箭的出现位置求和，未作按路径长度的除法。

## 二　虚箭、勘误与例外

**需补引。** 一般定义应把 [Weighted surface algebras: general version，Theorems 1.1–1.3](https://arxiv.org/pdf/1902.04063#page=2) 与 [Corrigendum，Definitions 2.1–2.2 及其间的 Assumption](https://arxiv.org/pdf/2005.05731#page=2) 合用。勘误已[发表于 Journal of Algebra 569 (2021)](https://doi.org/10.1016/j.jalgebra.2020.10.021)。

* 勘误规定每支箭满足 $m_\alpha n_\alpha\ge2$。若 $\bar\alpha$ 是非环虚箭，则 $m_\alpha n_\alpha\ge3$。若 $\bar\alpha$ 是虚环，则 $m_\alpha n_\alpha\ge4$。等式 $m_\alpha n_\alpha=2$ 定义虚箭，且同一 $g$ 轨道整体虚。长度一轨道是环，长度二轨道的两箭首尾互接，故消去整轨不改 $Q+Q^{\mathsf T}\pmod2$。这里 $Q$ 指箭数矩阵。线性项来自 $\bar\alpha f(\bar\alpha)-c_\alpha\alpha$，虚箭在代数里等于长二路径的非零倍数，在根基模根基平方中消失，不能误说该箭必在代数中等于零。
* 勘误修正了两组长度三零关系，尤其当长三的 $g$ 轨道与长二的虚轨道在同一点相遇时。对 $\alpha f(\alpha)g(f(\alpha))$，若 $f^2(\alpha)$ 虚，或 $f(\bar\alpha)$ 虚且 $(m_{\bar\alpha},n_{\bar\alpha})=(1,3)$，不能直接施加零关系。对 $\alpha g(\alpha)f(g(\alpha))$，若 $f(\alpha)$ 虚，或 $f^2(\alpha)$ 虚且 $(m_{f(\alpha)},n_{f(\alpha)})=(1,3)$，同样须略去。两顶点情形按原文 Example 3.1 单独处理。整族 $A_{r,j}$ 无虚箭，第二组零关系也由第一版关系推出，因为 $\alpha g(\alpha) f(g(\alpha))=c_{f(\alpha)}\alpha A_{f(\alpha)}$ 的开头为 $\alpha f(\alpha)g(f(\alpha))$。
* 一般版 Theorem 1.3 排除奇异圆盘、三角形、四面体、球面四类，分别见 [Examples 3.1、3.2、3.3、3.4、3.6](https://arxiv.org/pdf/1902.04063#page=8)。在文中的参数规范下为 $D(1),T(1),\Lambda(1),S(1)$，另一种三角形表示还要注意 $\Sigma(1),\Sigma(-1)$。奇异三角形及奇异球面甚至不自入射。Theorem 1.2 的非多项式增长结论要求排除圆盘、三角形、四面体、球面四种**整个族**，其排除条件比周期结论强。非奇异四面体本身就是四周期且多项式增长的例子。
* [Erdmann–Hajduk–Skowyrski，§3 的关系和 Remarks](https://arxiv.org/pdf/2603.15086#page=5) 同时处理边界变形，给出虚箭在 Gabriel 箭图中删去的说明。$f(\alpha)=\alpha$ 时 $g(\alpha)=\bar\alpha$，只要模型连通且至少两点，$\bar\alpha$ 离开本点，故 $n_\alpha\ge3$。这类环不会被删去。一个 $g$ 不动环反而满足 $f(\alpha)=\bar\alpha$，不是 $f$ 不动环。

## 三　分类和导出覆盖的精确范围

下文 GQT 指基本连通、表示无限、tame、**对称**且每个单模最小周期为四的代数。TSP4 指 tame 对称双模周期四代数。单模、全体模、双模三种周期条件须分开。

| 文献 | 可以用的结论及边界 |
|---|---|
| [Erdmann–Skowroński，Algebras of generalized quaternion type，Main Theorem 与 Triangulation Theorem](https://arxiv.org/pdf/1710.09640#page=3) | Gabriel 箭图 **2-正则**且至少三点时，GQT、TSP4 和特定曲面或非奇异高阶四面体描述等价。曲面项原文为 socle equivalent，特征不为二时可加强。用于箭图时，Triangulation Theorem 直接给三角剖分。 |
| [Erdmann–Hajduk–Skowyrski，biregular case，Main Theorem](https://arxiv.org/pdf/2603.15086#page=2) | 至少三点，且每个点入度和出度相等并均为 1 或均为 2。给出含边界变形的非例外加权曲面、高阶球面或高阶四面体。§3 说明高阶两族的 Gabriel 箭图对应原球面删去两对虚箭及原四面体，均可在无 $f$ 固定环的图上计数。仅知入出度各至多二不保证入出度相等。 |
| [Tame Symmetric Algebras of Period Four with Small Gabriel Quivers，刊本 Main Theorem 1](https://www.mdpi.com/2073-8994/18/8/1407) 及 [预印本 Main Theorem](https://arxiv.org/pdf/2603.25581#page=4) | 顶点数为 3、4、5，假设真 TSP4，正式定理给**单底等价**于广义加权曲面代数。不能直接将摘要的概括读成同构或导出等价。 |
| [Virtual mutations of weighted surface algebras，Main Theorem](https://arxiv.org/pdf/2006.13075#page=5) 和 [§4 开头](https://arxiv.org/pdf/2006.13075#page=13) | 进入定义须 $|Q_0|>4$，排除奇异球面，选一族相异长度二且重数一的 $g$ 轨道，每轨道选一支箭。相应虚变异导出等价于原模型。不能直接把虚变异后的所有 Gabriel 箭图说成从三角剖分删去环及反向箭即可得到。 |
| [Skowroński–Skowyrski，Generalized weighted surface algebras，Theorems 1–2](https://arxiv.org/pdf/2106.15218#page=4) 及 [Theorem 6.2](https://arxiv.org/pdf/2106.15218#page=23) | 对文中给定定义并排除四类奇异例外的广义加权三角剖分代数 $\Lambda$，存在特定 $\Lambda^\Delta$ 与其导出等价，后者为通常含边界参数的加权三角剖分模型。文中谈到的更大覆盖范围是猜测。 |

**如何转移。** 导出等价保持有界导出范畴的 Grothendieck 群，其秩等于单模总数。对连通非半单自入射代数，单模总数即 $s$。导出等价又在奇点范畴上给出等价，自入射情形即稳定等价，参见 [Virtual mutations，§2](https://arxiv.org/pdf/2006.13075#page=7) 对 Rickard 的引用。把原加性等价夹在两个给定的导出模型所诱导的稳定等价之间，即可在模型上计算。这里没有要求原等价保持任何模型。

**需警惕旧分类。** [Zhou–Zimmermann，§3.5、Theorem 3.9](https://arxiv.org/pdf/1005.1150#page=11) 使用了 tame 对称全周期只落入三种旧类的断言，且涉及 Morita 型等价。[Jacobian algebras with periodic module category and exponential growth，主定理后说明](https://arxiv.org/pdf/1309.2708#page=2) 明确指出旧分类遗漏例子。[Ladkani，Remark 7.10](https://arxiv.org/pdf/1608.00321#page=41) 还指出了奇异 Cartan 的旧断言存在反例。交接稿的 $A_{r,j}$ 本身即表示无限、非多项式增长、Cartan 奇异，因而落在旧三类之外。由此否定使用旧三分法的证明，不能据此宣布其想证的稳定计数命题为假。

## 四　稳定管和齐次性

**通过。** [Weighted Surface Algebras，Proposition 2.3](https://arxiv.org/pdf/1703.02346#page=7) 对不可分解、表示无限、对称代数给出全体非投射不可分解模周期与稳定 AR 箭图全为管的等价。由 $\tau=\Omega^2$、$\Omega^4\simeq 1$（对象层面足够），管秩只能为一或二。管的基数不来自这条命题。

[Chan–Liu–Zhang，Lemma 3.1 及 Remark 3.2](https://arxiv.org/pdf/1909.04440#page=7) 适用于稳定部分是管的分支，允许原模范畴分支含投射。在同射线上准长 $r>s$ 时，向上截面路及由准长 $r$ 降至 $\tau^{s-r}$ 平移后的准长 $s$ 对象的截面路均有非零稳定复合。管秩整除 $r-s$ 时即得双向非零稳定 Hom。因此每个二阶管至多容纳交接稿四个不同的 $P_a$，每个齐次管至多容纳一个 $R_\lambda$。此外同文 Corollary 2.5 直接给出该分支的单模准长小于管秩，故若只有一、二阶管，则所有非投射单模都在二阶管口。

[Crawley–Boevey，On Tame Algebras and Bocses，Proc. LMS 56 (1988), 451–483](https://doi.org/10.1112/plms/s3-56.3.451) 的 Theorem D 在 [Chen–Chen–Wen–Xia，§1](https://arxiv.org/pdf/2611.41684#page=2) 明确重述。这里核对了原文出版记录和后文的明确引述，未取得原刊完整正文。结论是每个固定维数至多有限多个非 $\tau$ 齐次不可分解同构类，不能去掉固定维数。结合前段，每个二阶管中所有对象非齐次，非齐次对象总数至多可数。固定维数二的互相正交 $R_\lambda$ 中除有限多个外均齐次，故所得齐次管数至少为 $|k|$。有限维表示矩阵组总数至多 $|k|$，此处也允许 $k$ 可数。

## 五　另一端的 tame 性、弱对称性与缺口

**可加强。** [Chen–Chen–Wen–Xia，Theorem 1.1](https://arxiv.org/pdf/2611.41684#page=2) 给出 tame 与逐维 $\tau$ 齐次性等价。[Proposition 5.2、Remark 5.3](https://arxiv.org/pdf/2611.41684#page=24) 在逐维 $\tau$ 齐次性下给出所有根基模落在一个有限模的加性闭包中，原文采用左模。右模用反代数，或先由对偶转为左模。原文摘要中的 Auslander–Reiten 猜想是同调消失问题。

交接稿 §7 的两端 tame 假设可以由一端 tame 推出。给定 $F:\mathcal T_B\to\mathcal T_A$，在两端取基本代数。设 $S_i$ 代表 $A$ 的全部非投射单模，$P_i$ 是其投射盖，$T_i$ 是 $F^{-1}S_i$ 的无投射项代表。设 $X$ 为 $B$ 的非投射不可分解模，$Y$ 为 $FX$ 的无投射项代表。向单模的经投射映射为零，故从 $Y$ 的投射盖得到
\[
 \dim_k Y\le\sum_i(\dim_k P_i)\,h_A(Y,S_i)
 =\sum_i(\dim_k P_i)\,h_B(X,T_i)
 \le \Bigl(\sum_i\dim_k P_i\dim_k T_i\Bigr)\dim_k X ,
\]
其中 $h$ 指稳定 Hom 维数，由不可分解源的端环模长度恢复。非孤立点处 $\tau$ 在对象上保持。孤立点只有有限个，因为若不可分解 $U$ 在稳定箭图中孤立，则稳定范畴的右几乎分裂映射到 $U$ 和左几乎分裂映射从 $U$ 的中项都为零，故所有从 $U$ 到非同构不可分解对象的态射均为零。向单顶的非零稳定映射迫使 $U$ 本身为单模。由维数上界和 $A$ 的逐维齐次性，$B$ 每一固定维数也仅有有限多个非齐次不可分解模。于是 $B$ tame。对混合幂零性论证，直接使用逐维齐次性即可。

**仍存缺口。** 若 $A$ 对称且稳定 AR 箭图只有一、二阶管，普通加性等价在对象上恢复 $\mathbb S,\tau,\Omega$。于是 $\nu_B=\Omega_B^{-1}\mathbb S_B$ 在稳定对象同构类上为恒等，特别是单模固定，故 $B$ 弱对称。由 [Chan–Liu–Zhang，Corollary 2.5](https://arxiv.org/pdf/1909.04440#page=6)，$B$ 每个非投射单模 $S$ 满足 $\tau_B S\not\simeq S$，而 $\tau_B S\simeq\Omega_B^2 S$，故 $\Omega_B^4S\simeq S$ 的最小周期恰四。最小 syzygy 无投射项，因此这里的稳定同构给普通同构。这些结论没有证明 $B$ 真对称，没有得到 $B$ 的双模四周期，也不能将 $B$ 代入第三节的分类。

## 六　双模稳定中心

[Liu–Zhou–Zimmermann，Higman ideal, stable Hochschild homology and Auslander–Reiten conjecture，§2](https://www.lamfa.u-picardie.fr/alex/LiuZhouZimmermannRevised2.pdf#page=3) 区分 Frobenius 情形的两种对偶基求和次序。可检索的[另一版本 Proposition 2.4](https://www.lamfa.u-picardie.fr/alex/LiuZhouZimmermann100420.pdf#page=4) 给投射中心等于 Higman 理想。网页检索能读到有关段落，直接打开作者站全文未成功。为免版本编号影响，下面直接核对对称情形。

设 $D$ 为基本对称代数，$\varphi:D\to k$ 为对称 Frobenius 迹，$(u_i),(u_i^*)$ 对偶。取 $D\otimes_kD$ 的外侧双模结构。双模映射 $D\to D\otimes_kD$ 由 $1\mapsto T=\sum_j x_j\otimes y_j$ 确定，条件为 $aT=Ta$ 对所有 $a\in D$。在线性同构 $D\otimes_kD\to\operatorname{End}_k(D)$，$T\mapsto(z\mapsto\sum_j x_j\varphi(y_jz))$ 下，上述条件等价于该算子左 $D$ 线性，即等于右乘某个 $u\in D$。故 $T=\sum_i u_i u\otimes u_i^*$。任意双模映射 $D\otimes_kD\to D$ 有形式 $x\otimes y\mapsto xcy$，$c\in D$。于是经自由双模分解的像恰为
\[
 \operatorname{im}H,\qquad H(a)=\sum_i u_i a u_i^*.
\]
投射双模为自由双模直和项，因此该像等于投射中心。以基 $u_i$ 和坐标泛函 $z\mapsto\varphi(u_i^*z)$ 计算矩阵迹得到 $\varphi(H(a)b)=\operatorname{Tr}_k(z\mapsto bza)$。若 $a$ 或 $b$ 属于根基，则该算子幂零。从而 $H$ 杀根基，且其像被根基两侧消去。对本原幂等元 $a=e_v,b=e_w$，右端为 $\dim_k e_wDe_v$ 在域中的像，故 $\dim_k\operatorname{im}H=\operatorname{rank}_k C_D$。双模稳定中心为 $Z(D)/\operatorname{im}H$。这一步没有把双模稳定中心当成普通加性稳定等价的不变量。

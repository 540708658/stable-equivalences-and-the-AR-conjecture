# T322 独立复核 20　原始文献补证及早段反查

此稿补 [01 的 A1–C4](322-review-01-base.md) 与 [02 的 D1–D8](322-review-02-detection.md)。所补证明是本次复核的独立论证，不归入 T322 原文。

## C2 的原始文献替代，适用性通过

T266:68、T267、T273 中实际调用的断言是，代数闭域上有限维 tame 代数，对每一有限维数上界，仅有限多个不可分解同构类不满足 $\tau M\simeq M$。不能把它加至同一无限维数范围内所有模，也不意味着全部稳定管都是齐次管。

* [Crawley–Boevey 1988](https://doi.org/10.1112/plms/s3-56.3.451) Theorem D 的出版记录、后人陈述见 01。另核 [Zhang–Xu v2，Theorem 1.3.1](https://arxiv.org/pdf/math/0505630v2#page=7)。1988 原文未取得，仍标未直接核验。
* 有可直接核验的原始定理。[Bautista–Drozd–Zeng–Zhang，On Hom-spaces of tame algebras](https://doi.org/10.2478/s11533-007-0002-8)，Central European Journal of Mathematics 5 (2007)，215–263。核到[作者所存全文，PDF 第 2–3 页 Definition 1.1(iii) 与 Theorem 1.2(i)](https://imath.kyiv.ua/~drozd/Tame-Zhang.pdf#page=2)，[第 42–45 页 Theorem 9.5(i) 与 Lemmas 10.1、10.2 的证明](https://imath.kyiv.ua/~drozd/Tame-Zhang.pdf#page=42)。未检得涉及该断言的更正。该文左模。对本文右模置 $\Lambda=A^{op}$，取整数 $D>\max(\dim_k\Lambda,d)$。特例不在一参数族时，可添常值自由族。反代数 tame 由转置得到。
* 除有限表 $L_j$，每个维数至多 $d$ 的不可分解模都是 $T_i\otimes_{R_i}R_i/(p^m)$，$R_i$ 为 $k[x]$ 的有限生成局部化，$p$ 为素元。好实现把 $R_i/(p^m)$ 开头和结尾、中项指数为 $m-1,m+1$ 的短列送到几乎分裂列。这直接给出所需的 $\tau$ 固定。无须使用其 Hom 维数公式或一般模的端环分类。

### 核对这项推论的证明，分离两处文字风险

[PDF 第 33–34 页 Theorem 8.5](https://imath.kyiv.ua/~drozd/Tame-Zhang.pdf#page=33) 用有限向下封闭的维数向量集及严格下降的复杂度，把给定界内的对象由极小分层 bocs 的全忠实函子覆盖。[第 38–40 页 Lemma 9.1、Theorem 9.2(i)](https://imath.kyiv.ua/~drozd/Tame-Zhang.pdf#page=38) 用两端大小的常数比较把界从 $r$ 扩到 $(1+l)r$，这样几乎分裂列的中项也在像中。取回去的列仍有左右几乎分裂性。极小 bocs 的未标记项只有有限种，标记项的几乎分裂列两端同构。经 Drozd bocs 与根基投射表示范畴的等价 $\Xi$，得到 [第 41–43 页 Definition 9.4(iii)、Theorem 9.5(i)](https://imath.kyiv.ua/~drozd/Tame-Zhang.pdf#page=41) 中本次所需部分。若 $\dim M\le d$，其极小投射表示的两顶维数之和至多 $(1+\dim\Lambda)d$。维数界进入定理所需范围。这里以该论文的原始定理为外部输入，未声称从头校勘 bocs 约化文献。

1. Lemma 9.1 证明先写 $\dim M\le l_0\dim D\mathrm{Tr}M$ 继而用了反向界。两向都成立。写 $L=\dim\Lambda$，极小投射表示中第一项的顶维数至多 $L\dim M$，其 Nakayama 像维数至多 $L^2\dim M$。核给 $D\mathrm{Tr}M$。对逆平移用对偶即得另一向。只需控制以非投射、非内射的一般项为末项的列，例外有限。
2. [第 10 页 Proposition 3.13](https://imath.kyiv.ua/~drozd/Tame-Zhang.pdf#page=10) 的第一部分用 $\mathsf p$，Lemma 10.1 的列先在 $\mathsf p_1$。无须直接把后者当作前者。Proposition 3.10 已写出 $\mathsf p_1$ 平移的余核为 $\ker(\nu f)=D\mathrm{Tr} M$，其中 $f:P\to Q$ 是 $M$ 的极小投射表示。因此首末项同构即可。这也可独立算出如下。

在 $\mathsf p_1$ 取逐项分裂的正合结构。给 $X=(P\xrightarrow f Q)$，$Y=(P'\xrightarrow g Q')$，写 $M=\operatorname{cok} f,N=\operatorname{cok}g$。扩张由右上角 $P\to JQ'$ 给出，模去 $bf-ga$。对偶配对 $\operatorname{Hom}(P,Q')$ 与 $\operatorname{Hom}(Q',\nu P)$，消去 $bf,ga$ 即令对偶箭 $c$ 满足 $(\nu f)c=cg=0$。再模去 $P\to JQ'$ 的正交补，即像在 $\operatorname{soc}\nu P$ 的箭，得
\[
 D\operatorname{Ext}^1_{\mathsf p_1}(X,Y)=
 \operatorname{Hom}_\Lambda(N,\ker\nu f)/(\text{经半单模分解}).
\]
这里 $\nu f$ 为根基箭，在 $\nu P$ 的底上为零。若 $X$ 为非投射不可分解 $M$ 的极小表示，有以 $X$ 开始及结束的几乎分裂列，取右式检测其非零类的 $c:M\to\tau M$。把它提升到 $X$ 到 $\tau M$ 极小表示的箭。若不是截面，推出扩张为零，与配对自然性矛盾。故 $M$ 是不可分解 $\tau M$ 的非零直和项。这独立核实了 C2 所需结论。

**C3 额外定位。** T305:7 指向的 [Chen–Chen–Wen–Xia v1，Proposition 5.5 及首句证明，PDF 第 27 页](https://arxiv.org/pdf/2611.41684v1#page=27) 用 5.2 和 5.3，正是 01 核过的一向。没有用 5.5 后半段的表示维数推论。


## D4–D8、R1–R5 的前后顺序，复查通过

1. T273:45 的无限轨道图须对每一轨另外取 $N$，据此对所有顶点排除额外重边、度三和自边。若双向无限，对同一 $N$ 的两条射线都不降，与起点严格性矛盾。这一步只涉及普通平移箭图。
2. T267:29 网格同时选箭只需前一层的关系。设稳定网格低点为 $Y$，原上升为 $a$。低点到末项的新箭写成 $u a$，因为先下降的项用低层归纳和已知网格交换。若 $u$ 非单位，则新箭属根基平方，矛盾。改末项的同构不改变首项已指定的下降分量。普通提升添加分裂列后，得到 $\rho\iota=1$ 所用的更正经投射，未破坏首末所需的两式。因而 T271:38 的路径基可以在 T267 的一般族出现之前使用。T267:54 排除一般全投射所用的下界来自这一路径基，没有反过来假定管内的整个 Hom 已标准。
3. T171 的假设只有一般不可分解、一般余维一、tame 逐维齐次性及表示空间的轨道公式。$M_2$ 被 $\tau$ 固定是在 $M_1$ 的短列成为几乎分裂列**之后**推出。若初始准长为 $d>1$，两邻项 $U_{d\pm1}$ 的维数不超过 $2\dim M_1$，预排除其余维零轨道有效。第二列的一维非零类只能作用在一个重数一的邻项上，另一项分裂给两份，减去 $M_1$ 后仍保留这两份。故 T171:71 的 $c\ge4$ 真与 $3$ 矛盾。T267:60–64 的一般口构造并非此处输入。这切断了 T267 §5 与 T171 的表面循环。
4. T266:68–78 先得到一方向检出给定 $X$，每件周期靶的一般值都为零。由 T171:77–79 对同一条既定横截线、每一支固定箭分别取分式域值，故所得是整条真实 (B) 管。不需选可同时避开所有周期对象的闭点。T267:68–76 则从全体 (B) 管得有限方向。由此 T271:48 可用，且取全部 (B) 时补全不改变 $\mathcal W$。
5. T271:88 的消去取一批固定横截口。若一支 $D(Y,Z)$ 箭在所有前接像里，任取实际代表。两个代表的差在 $\mathcal V$ 内属于 $I$，故在每个被选口**所有阶**的截断上均为零。前接 $n$ 次评价使该代表在不超过 $n$ 阶截断上为零，遍历各阶即一般零。T271:90 再换一批不交口插值，前接单性在 $\mathcal Q$ 中检验，未用 $\mathcal Q$ 半单。T271:96–112 半单及 $I=J+[\mathcal W]$ 的论证都在此之后。
6. T271:127 用到的只是箭的像函子。它在射线检验下的值是经该箭前接的像，由可表内射保证。任何有限表示反变函子都是这样的像，所以共同核也在各 $\chi_i$ 的核中。T271:134 的 $D(Y,\mathbb S K)\to D(Y,\mathbb S L)$ 单性由 $P(\mathbb S i)$ 在射线商中的单性和 $D$ 的忠实性推出，不先用 $P$ 满。任一 Serre 商子对象可提升，理由是代表箭为子对象到商对象的实际箭，取其像在原靶的逆像。T271:140 选补无需向上提升直和分解本身。
7. T271:148 中 $D(Y,\tau X)^*$ 对第二变量满射为满，因 $\mathcal R_{\rm ray}$ 的 Hom 即 $D$。任一二次 Yoneda 列的右半段为一短列，沿左半段中项满射提升它便给零。这一步没有要求射线商有足够投射。T271:163–173 的同层无圈故可用于两套标号，例外序列的第二层是原悬移对象的可表像。它与第一层的导出移位有区别。两层共同右正交为零时，先对末项取所有次数评价锥，向前迭代不再产生后面项的 Hom，故生成的结论不依赖幂等完备化后 $K_0$ 满射等额外假定。


## C1 的第二份原始文献

已另核 [Krause 1997 期刊全文](https://ems.press/content/serial-article-files/42757?nt=1#page=4)，Comment. Math. Helv. 72，266–284。p.269 明定右模及一般加性商。pp.270–273 的 Propositions 2.2(3)–(5)、3.2 用纯内射商和有限表示端有限对象的加性闭包，[p.274 Corollary 3.4](https://ems.press/content/serial-article-files/42757?nt=1#page=9) 对 dualizing rings 给一般模双射及剩余除环同构，因而保持泛 wild。对本题取 $X=\Lambda_\Lambda,\ Y=\Gamma_\Gamma$，有限维保证所需对偶条件及有限表示性，商为模去投射。该文 p.274 及 p.266 在代数闭域上使用通常 wild 与泛 wild 一致及二分定理，得到 tame 的传送。未在这里调用其后关于齐次族闭包的更强说法。加性等价足以诱导二者的加性函子范畴及平坦函子范畴等价。此处以 01 C1 所列 2000 论文和本篇的已发表定理为外部依据，未增设线性函子。


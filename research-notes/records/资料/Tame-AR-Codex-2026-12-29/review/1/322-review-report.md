# tame 第 322 稿完整复核报告

**判定为经局部补明后通过。** 在代数闭域上，$A$ 基本、连通、表示无限、tame、自入射、有非 $\tau$ 周期对象，$B$ 为任意有限维自入射代数，只给定普通加性稳定等价，所核证明链可以推出 $s(A)=s(B)$。这里 $s$ 数非投射普通单模同构类。未发现依赖等数的循环或要加上域线性、三角性、Morita 型、多项式增长的实质缺口。文献原件取得情况单列。

## 核查顺序和使用入口

1. [T322 本件](../../tame/322-nonperiodic-count.md) 为 2026-12-29 02:08:36 UTC，SHA-256 为 f07acfc9f7733443d9f5c12e8962a50f22533f6089dc760d003805253111e522。按 [tame](322-review-versions.tsv)、[zo](322-review-zo-versions.tsv) 及 [跨项目补件](322-review-28-errata.md) 定位原稿。对照当前目录，T1–326 与原快照逐件字节一致。T332 后改，另轮重新取版。
2. [独立结论与证明梗概](322-review-29-independent.md)、[101 项依赖表](322-review-27-dependencies.md)、[勘误和边界](322-review-28-errata.md) 连同 01–26 的逐段复核，先于阅读 T323 记入 [独立阶段校验表](322-review-independent-sha256.tsv)，时间为 04:29:55 UTC。101 个行定位与对前序项的引用已核，无重复、缺项或回边。基础事实、外部定理与本次替代证明在各条内区分。
3. 之后读 [T323](../../tame/323-count-audit.md) 及 T324–326。T324–326 不用来补 T322。以下记录对照结果及保留的不同解释，独立记录不回填。

## 三个分支

|实际前提|计数与状态|核心核查|
|---|---|---|
|取全部 (B) 管，$\mathcal W=0$|$2s=\operatorname{rk}K_0(\mathcal R_{\rm ray})$，通过|[01](322-review-01-base.md)、[02](322-review-02-detection.md)、[03](322-review-03-ray.md)、[20](322-review-20-evidence.md)。射线商的满性只在完全检出时使用|
|$\mathcal W\ne0$ 且无实际总秩一对象|$2s=\sum_i r_i$，通过|[08b](322-review-08b-positivity.md)、[09](322-review-09-transfer.md)、[23](322-review-23-growth-check.md)。主管口占用和普通箭图连通性分别在实际端计算|
|$\mathcal W\ne0$ 且有实际总秩一对象|$2s=\sum_i r_i+(3f+b)/2$，经局部补明通过|[21](322-review-21-lattice.md)、[22](322-review-22-translation.md)、[24](322-review-24-transport.md)、[25](322-review-25-cuts-count.md)、[26](322-review-26-finite-check.md)。$f,b$ 为有限检测表中表内配对位置数的最大值及达到该值且表外正交秩一有限全配时表外位置数的最小值|

$r_i$ 数第 $i$ 个一般方向的主管秩，没有非齐次管时取一。极值只由能实际传送的数据定义。先在一端实现候选和上、下界，再在另一端重做。没有要求跨端函子识别普通单模、预倾斜复形或给定的三角。

## T323 对照，区分原稿与后加说明

* **第 7、9 行。** 取消极大条件与 [12 U1](322-review-12-threshold.md) 相符。T323 建议把已配对明写进表定义，或用向实际表的换表公式排除未配项。本次用 T279:3–5、[06 P5](322-review-06-translate.md) 先在每个实际端排除。有限表封闭给 $\nu$ 稳定，见证来自全体 (B) 外的管。故 T322 原定义已够，不必改写。未配项的抽象悬移没有被预设已传送。
* **第 11–17 行。** 换表指数的核和余长、二圈两向 $e$ 及无限表外秩二项与 [18 V2–3](322-review-18-change.md)、[19 V5–7](322-review-19-extrema.md) 相符。表外秩一已有满置换。秩二只逐个比较，无须全域有限性或对普通单模的无圈性。
* **第 21–31 行。** $H=D$ 的范围、一般对偶项、消 $J$ 才能得普通单射、真实重数和按步号数四步，与 [13](322-review-13-multiplicities.md)、[14](322-review-14-saturation.md) 相符。第 25 行沿用 T321:45–49 的简写。若两弧都绕一整圈，两个不同端点的公式不宜直接套。由 T321 (2) 单个端点两向 $q^+$ 分别为二和零，另一弧移过来的相异搭档不可能均为零。直接结束该情形。此补明与作者回查无关。
* **第 35–37 行。** 对应 [05](322-review-05-orders.md)、[21](322-review-21-lattice.md)、[22](322-review-22-translation.md) 的局部矩阵和重叠表。作者列作继续承接的长输入，本次逐段查至证明及原始文献，详见依赖表。严格正向平移率不延伸到全周期端。

## 边界和未核文献

按原稿号首处引证量词需补明的是 T234:36，逐点输入用 T265。另须注意 T264:56、T272:64、T282:29、T315:7、T317:5、T320:7、77 和 T321:45–49，详见 [勘误 §2](322-review-28-errata.md)。上述均可由 T322 前已有材料和本次给出的局部论证解决。**未发现必须依赖 T323 或更晚结果才能成立的步骤。**

逐维齐次性未取得 Crawley–Boevey 1988 Theorem D 全文，另核 [Bautista–Drozd–Zeng–Zhang 2007](https://imath.kyiv.ua/~drozd/Tame-Zhang.pdf#page=2) 直接可用定理及其证明，见 [20](322-review-20-evidence.md)。指定导出实现及自入射稳定商未取得 Rickard 1989 两篇全文，另核 [Keller 作者稿 §9.2](https://webusers.imj-prg.fr/~bernhard.keller/publ/ddc.pdf#page=29) 与 [Chen v1 Theorem 3.8](https://arxiv.org/pdf/0709.1762v1#page=11)，并在 [10 X5](322-review-10-extension.md) 重证所需特例。其他专项引文见 [01 C1–4](322-review-01-base.md)、[04 C7](322-review-04-completion.md)、[20](322-review-20-evidence.md)、[24](322-review-24-transport.md)。这些是独立复核意见，覆盖本命题实际需要的链，不为其他研究稿的全部旁支作保证。


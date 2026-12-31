# Tame 型代数的稳定 Auslander–Reiten 猜想

**稳定 AR 猜想研究档案（选录）**　2026-12-29T12:55:34+08:00　·　T1–T373　·　UTF-8

**先从这里开始。** 主张、依据和置信范围分开记录。这里研究的是稳定等价下非投射普通单模同构类数是否相等。全文采用代数闭域，约定有限维代数与有限生成右模。用稳定 Hom 时商去经投射分解的态射，另用余稳定范畴时商去经内射分解的态射。

## 复核范围

自入射情形的证明及复核见 01_PROOF.md、T360 和 02_REVIEW.md。从自入射端到一般 tame 端的归约见 03_EXTENSION.md，线性版本与普通加性版本分别讨论。

## 结论所处的阶段

| 项 | 证据 | 仍需做什么 |
|---|---|---|
| SI | [T360 合并稿](tame/360-tame-selfinjective-synthesis.md) 已给出覆盖各分支的候选证明。两端自入射，只有一端预设 tame，等价仅要求普通加性 | 用 [证明导航](01_PROOF.md) 和 [审查清单](02_REVIEW.md) 复算完整依赖链。所有稿件均为内部研究材料 |
| 非周期 | [T322](tame/322-nonperiodic-count.md) 及项目 1 的 [正式报告](review/1/322-review-report.md)、[101 项依赖](review/1/322-review-27-dependencies.md)、[勘误](review/1/322-review-28-errata.md) | 内部复核经局部补明通过。指定旧文并非全部取得，替证与原证分列。此结论只覆盖有非周期对象的适用块 |
| 全周期且两端各有普通刚性轨 | [T350](tame/350-mixed-cycles.md) 及 review/1 中的 350-review 系列 | 仍需完整复核。优先查相容管、实际轨与抽象轨的区别、删角、无边时计数、混合符号情形 |
| 至少一端无普通刚性轨 | [T351](tame/351-all-internal.md) 至 [T359](tame/359-path-mutation.md)，项目 2 [末段判定](review/2/StAR-audit-354-359-2026-12-29.md) | 在所列前件下复算通过，含下方必要的系数订正。仍须独立核实上游分流、单端覆盖、实际 Cartan 恢复及替代证明 |
| 一般 tame | [推广模块](03_EXTENSION.md) 与 [普通加性归约 W6](extension/StAR-wild-06-additive-reduction-2026-12-29.md) | 在 SI 下先做 k 线性推论。普通加性另查 W6，不给原等价添加保标量、保三角或 Morita 型假设 |

## 优先读的修正和新证

1. **链投影的系数。** [T122 §4](tame/122-matrix-hearts.md) 和 [T368 §3](tame/368-audit-matrix-heart.md) 在约定 $z_k-sD^{n-1}w_k\in K_1$ 时，需要 $\chi_j|_{K_1}=-s\lambda_j$，其中 $s\ne0$ 是该处的标量。若读到旧写法 $-\lambda_j/s$，它会给 $\delta_{jk}/s^2$。符号依局部稿而定。先读[项目 2 的复算 §3](review/2/StAR-audit-354-period-2026-12-29.md)及 02_REVIEW.md §1，再跟踪该系数如何进入覆盖。包中原公式留作对照。
2. **相同稿号有不同版本。** T332 用 [tame 目录中的版本](tame/332-spanning-component.md)，[早期副本](review/variants/review322/332-spanning-component.md)只核对差异。逐层商和原商足以作检测，勿假定任意同顶商在 Nakayama 下都有有限轨。T359 的“环至多一个”指**每点**，两叶可各有一环。
3. **比较两条覆盖证明。** [T365](tame/365-full-cyclic-cover.md)、[T366](tame/366-cyclic-lifting.md)、[T369](tame/369-cover-period-audit.md)、[T370](tame/370-signed-euler-audit.md) 与项目 2 的 [提升及组成求和](review/2/StAR-audit-354-base-2026-12-29.md) 互查。尤其区分在一个代数上提升标号和提升给定稳定等价。检查轨长比、特征整除覆盖阶、反向的层差、$H=1$。
4. **II 型有两条可分开检验的证明。** [T357](tame/357-mixed-removed.md) 用角内普通 Hom。[T371](tame/371-two-tilts-mixed.md) 从同一代表分别换下短轨和长轨，尝试避开短轨角分类。请分别核乘法单射、反向不等式、投射换基与两个因子均至少二。检验 $r=s=2$ 的循环余不变群矛盾，不可依靠此时模一的同余。原证与替证任一失效，单列另一条可保留的范围。
5. **易混淆的范围。** 多项式增长稿和早期分类只作工具。不能把多项式增长、非周期、已给两条实际刚性轨等条件悄悄带入全部 tame 情形。早稿声称“通过”“已解决”或“未解决”均须按命题和版本判断。

## 检索方式

只需解压。无需安装依赖即可读 Markdown、TeX 和 JSON。用 [顺序目录](index/tame.tsv) 按稿号查标题与位置，用 [复核工作表](index/audit_plan.jsonl) 查建议顺序、必要输入和文件列表。此表为工作分工，不能替代逐条证明。机器入口为 [START_HERE.json](START_HERE.json)。

```text
python query.py verify
python query.py tasks
python query.py show T356 1 50
python query.py refs T350
python query.py find "正交部分" 20
```

- `tame/` 收录连续编号的研究稿。T01 与 T1 同义。[最新增量](04_SNAPSHOT.md) 列出本次所有后稿和两个项目复核文件。
- `review/1/` 为项目 1 的独立记录与冻结版编号，`review/2/` 为项目 2 的专项记录。二者分开保存。[核验报告格式](index/report_template.json) 可复制后逐项填写。
- `polynomial/` 收录多项式增长的中英文长稿、英文短稿及对应 PDF。中文长稿第 16 章和英文长稿的 Frobenius part 段落提供去自入射的先例。这些 PDF 的定理范围限于各自标题。全部 tame 证明以 Markdown 分稿交付。
- `support/zo/` 包括项目 2 早期分步证明、相对方法与正交部分工具。`support/joint/`、`support/ca/`、`support/ars/`、`support/earlier/` 是关联的旧研究稿及旁引，其中 ARS-conjectures.tex 只摘取有关节。与主命题无关的探索不作前件。
- `checks/` 是数学例子和计算记录，包括两套独立的小规模计算。仅在审阅后按需运行，本次仅复跑了项目 2 的系数检验，见[本次输出](checks/F4-run.txt)。少数工作脚本假设以 checks 为当前目录，依赖名见 index/check_imports.json。程序输出只核有限实例。
- `index/documents.jsonl` 记载源文件和归档文件的哈希，`review_versions.jsonl` 对照冻结版本。对节选稿，源文件哈希限于所保留的内容，未删节版本的归档哈希见外层清单。重定位可按 `link_changes.jsonl` 还原。其每个三元组为源文本字符位置、原目标、新目标，按给定顺序从归档文本复原。索引中的标题和引用均为检索辅助。自动召回的稿号可能有歧义，核证请读原段。外部文献见原稿链接及 `index/urls.jsonl`，不附第三方论文全文。

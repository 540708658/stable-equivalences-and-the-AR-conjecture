# 交付截点与增量

2026-12-29T12:55:34+08:00。快照以压缩包内文件和哈希为准。项目后续改动不会自动写入本包。

## 新旧证明如何并读

T360 是合并入口。01_PROOF 讲解分支与主要输入，02_REVIEW 以 T370 为初始核对范围。更晚的稿件按下列索引另读。旧文中“下一步”“尚未解决”等词只反映各自的写作时点。原文、作者回查和独立复核是三种证据，不互相替代。

**已复现的局部错误。** 项目 2 另给了[实际心模商的例子](review/2/StAR-audit-122-correction-2026-12-29.md)。我运行了[精确计算脚本](checks/other/StAR-cover-122-check.py)，见[本次输出](checks/F4-run.txt)。在 $\mathbb F_4$ 上，旧系数不保持 $K_1$，修正后投影幂等、与链算子交换且保持两个核。复算命令为 `python -I -B checks/other/StAR-cover-122-check.py`，需 Python 3.10 或更高。这个实例检测系数，不能代替一般证明。

**T371 与 T372 的区别。** T371 以两次独立倾斜避开 T357 的角分类。T372 §§1–4 回查 T357 的普通 Hom 路线，第 5 节才用 T371 交叉比较。检查原证时不能提前引用第 5 节。项目 2 的 354–359 报告限于给定前提下的计数步骤，不能据此勾选所有上游依赖。

**T373 是 I 型的新替证。** 与 II 型的 T371 分别审查。T373 用三轨端的实际乘法单射和倾斜换基处理三角形及两叶有环路径，尝试省去 T362 的长度分析。先单独核第 2 节式 (3) 的适用图形，按三角形、双叶有环、单叶有环、无环、中点有环的次序检查。对照 T358–359 及项目 2 只针对原证的复核，不能用原证通过替代新证的核验。

## T360 及之后的合并与作者回查

- [360-tame-selfinjective-synthesis.md](tame/360-tame-selfinjective-synthesis.md)　全部 tame 自入射端的稳定单模数　合并及审查入口
- [361-local-count-audit.md](tame/361-local-count-audit.md)　第 351–359 稿的回查一　消除多余周期和符号输入
- [362-direct-path-lengths.md](tame/362-direct-path-lengths.md)　两叶有环路径的 Cartan 阵可由二次乘法直接恢复
- [363-two-orbits-direct.md](tame/363-two-orbits-direct.md)　两轨都有内部箭时，从四种三次迹直接分流
- [364-short-loop-cleanup.md](tame/364-short-loop-cleanup.md)　两轨中一支短环时的三处消元
- [365-full-cyclic-cover.md](tame/365-full-cyclic-cover.md)　一次取满 $b-3$ 层，再降次，直接恢复覆盖上的两个置换
- [366-cyclic-lifting.md](tame/366-cyclic-lifting.md)　只作循环覆盖时，标号提升可用一次移位矩阵
- [367-audit-orbit-exhaustion.md](tame/367-audit-orbit-exhaustion.md)　反向审稿一　无刚性轨的分流和轨长穷尽性
- [368-audit-matrix-heart.md](tame/368-audit-matrix-heart.md)　反向审稿二　矩阵型根基商的轨长与赋度
- [369-cover-period-audit.md](tame/369-cover-period-audit.md)　反向审稿三　第 354 稿的单端提升与两个置换
- [370-signed-euler-audit.md](tame/370-signed-euler-audit.md)　反向审稿四　第 354–356 稿的三次配对比较
- [371-two-tilts-mixed.md](tame/371-two-tilts-mixed.md)　两次独立的实际倾斜代替第 357 稿的角分类
- [372-ordinary-hom-audit.md](tame/372-ordinary-hom-audit.md)　反向审稿五　第 357 稿的角内普通 Hom
- [373-three-orbits-by-tilts.md](tame/373-three-orbits-by-tilts.md)　三轨端的乘法单射和真实换基

## 项目 1 全周期部分的复核材料

- [350-review-01-periodic-input.md](review/1/350-review-01-periodic-input.md)　T327–350 独立复核 01　全周期输入与两个选法的区别
- [350-review-02-simples.md](review/1/350-review-02-simples.md)　T327–350 独立复核 02　哪些实际对象被平移平方固定
- [350-review-03-twist.md](review/1/350-review-03-twist.md)　T327–350 独立复核 03　有限轨的评价锥、抽象图及匹配
- [350-review-04-deletion.md](review/1/350-review-04-deletion.md)　T327–350 独立复核 04　两种删轨论证与 T322 的入口
- [350-review-05-contact.md](review/1/350-review-05-contact.md)　T327–350 独立复核 05　同一实际端内的接触下降和奇偶
- [350-review-06-spanning.md](review/1/350-review-06-spanning.md)　T327–350 独立复核 06　两次出现的消元和含边分量的检测
- [350-review-07-ordinary.md](review/1/350-review-07-ordinary.md)　T327–350 独立复核 07　普通一次矩阵、实际口数与分层
- [350-review-08-nofree.md](review/1/350-review-08-nofree.md)　T327–350 独立复核 08　无自由秩一项时的跨端比较

## 项目 2 独立核查

- [StAR-audit-122-correction-2026-12-29.md](review/2/StAR-audit-122-correction-2026-12-29.md)　T122 §4、T368 §3 的投影系数　一个实际心模商检验
- [StAR-audit-351-353-2026-12-29.md](review/2/StAR-audit-351-353-2026-12-29.md)　项目 2 独立复核之三　T351–353 的输入与删减
- [StAR-audit-354-359-2026-12-29.md](review/2/StAR-audit-354-359-2026-12-29.md)　项目 2 独立复核之四　T354–359 原证的计数末段
- [StAR-audit-354-base-2026-12-29.md](review/2/StAR-audit-354-base-2026-12-29.md)　项目 2 独立复核之一　只在已知端覆盖时怎样恢复实际 Cartan 阵
- [StAR-audit-354-period-2026-12-29.md](review/2/StAR-audit-354-period-2026-12-29.md)　项目 2 独立复核之二　T354 的根基赋度与周期
- [StAR-audit-361-365-2026-12-29.md](review/2/StAR-audit-361-365-2026-12-29.md)　项目 2 独立复核之五　T361–365 补正与后续替证

## 归档边界

T1–T373 连续。原稿在 tame 目录。原稿编号在不同归档版本间不一定唯一，请以 index/review_versions.jsonl 的 version 和 current 两列核对。项目 1 的版本表保留原始记录。程序核查包内文件是否一致。外部文献、所有历史算例和证明内容不属于文件完整性验证的范围。

实际收录的脚本来自原项目的数学检查，省略打包脚本和只校验本机旧目录的脚本。只复跑了上面列出的系数检验。

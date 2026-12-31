# 拟遗传方向的两条归约

原档案 StAR-2.md 的数学陈述节选，保留原文。具体假设和证明以两份原稿为准。

### 1. 只需要考虑一端左强拟遗传的代数

记 \(s(A)\) 为非投射单模同构类数。

对于任意 Morita 型稳定等价 \(A\sim_{\mathrm M}B\)，可以构造新的 Morita 型稳定等价

\[
\Lambda\sim_{\mathrm M}\Gamma
\]

满足

\[
\begin{aligned}
&\Lambda\text{ 左强拟遗传},\\
&\operatorname{gl.dim}\Lambda
=\operatorname{gl.dim}\Gamma<\infty,\\
&\operatorname{dom.dim}\Lambda,
\operatorname{dom.dim}\Gamma\geq 2,
\end{aligned}
\]

并且

\[
\boxed{s(\Lambda)-s(\Gamma)=s(A)-s(B).}
\]

因此，只需要在上述范围内证明 Morita 型稳定 AR 猜想。

这个归约**不依赖 CKL 的 simple-image problem**，也不需要假定另一端拟遗传。

### 2. 甚至可以让单模像的忠实商本身左强拟遗传

这是后面得到的更有意思的归约。

设 \(A,B\) 是无半单直积因子的基本自入射代数，具有 Morita 型稳定等价 \(F\)。记

\[
n=n(A),\qquad m=n(B),
\]

令 \(N_i\) 为 \(FS_i\) 的无投射项代表，并置

\[
N=\bigoplus_iN_i,\qquad
H=B/\operatorname{Ann}_B N.
\]

对任意 \(d\geq\operatorname{LL}(H)\)，可以构造新的自入射代数及 Morita 型稳定等价

\[
A_d\sim_{\mathrm M}B_d
\]

使得

\[
\begin{aligned}
n(A_d)&=n+(d-1)m,\\
n(B_d)&=dm.
\end{aligned}
\]

而且：

- 新增的 \((d-1)m\) 对单模全部匹配。
- 新的单模像忠实商是左强拟遗传代数。
- 所有未匹配的单模像都有余标准滤过。
- 原来的计数差 \(n-m\) 完全保持。

**这个归约对任意给定的 sms 也成立**，不需要先假设 sms 可以实现为稳定等价下的单模像。

# 去掉固定矩阵块命题中分解映射的满射假设

2026 年 12 月 26 日。接[单列模篇](稳定AR猜想-单条关系下固定矩阵块的整数赋值与单列模.md)与[倾斜变异篇](稳定AR猜想-固定矩阵块的支撑与倾斜变异后的剩余阶.md)。本篇只需要前篇的半单性结论。删去整满性后，不断言全部支撑顶点的重数为一，也不直接套用倾斜变异篇 §7 的双列性。

## 1. 命题

设 \(k\) 代数闭，\(O=k[[t]]\)，\(K=k((t))\)。设 \(L\) 为有限自由 Frobenius \(O\)-代数，\(B=L/tL\) 基本连通非半单。若 \(L_K\) 有分裂矩阵块 \(F=\varepsilon L_K\cong M_r(K)\)，\(\varepsilon\notin L\)，且存在 \(z\in Z^{\rm pr}(L)\) 在 \(F\) 上的标量赋值为一，则 \(L_K\) 半单。

记投影到 \(F\) 的像为 \(C\)，到 \(F'=(1-\varepsilon)L_K\) 的像为 \(L'\)。记
\[
       I=L\cap F,\qquad I'=L\cap F',\qquad
                S=\{i:e_i\varepsilon\ne0\},\quad P=\{i:e_i\in I\}.
\]
\(P\subseteq S\)，且 \(S\setminus P\ne\varnothing\)。否则 \(\sum_{i\in S}e_i=\varepsilon\in L\)。将 Nakayama 自同构调整为实际置换选定的本原幂等元，记为 \(\tau\)。因其固定块的中央幂等元，\(P,S\) 都由它保持。置
\[
                      e=1-\sum_{i\in P}e_i,\qquad \widetilde L=eLe .
\]

## 2. 先取角再估计赋值

选对应的 Frobenius 泛函 \(\lambda\)，一般纤维在 \(F\) 上写成 \(\operatorname{Tr}(W\,{-})\)。令 \(a=W^{-1},\ \delta=\operatorname{val}(\det a)/r\)。由单列模篇 §2 的初等因子上界及投射中心公式，有 \(\delta\le1\)。这一步不使用分解矩阵。

因 \(\tau(e)=e\)，泛函限制到 \(\widetilde L\) 后仍完美。在 \(eF e\) 上，逆矩阵为 \(a\) 在 \(eK^r\) 上的限制，维数正。相应的行列式赋值除以维数仍为 \(\delta\)。确实，\(a\) 与 \(e\) 交换，取一个 \(C\)-稳定格，按 \(e,1-e\) 分解。对所有正整数 \(q\)，\(a^q\) 的初等因子指数均为 \(q\delta+O(1)\)，故限制到该直和项的行列式赋值除以 \(q\) 及该项维数，令 \(q\to\infty\) 即得。

在角上有
\[
                     \widetilde L\cap eFe=e I e\subseteq J(\widetilde L).
\]
若有某一顶点分量非零，取该原始幂等元的两侧角并求逆就得到一个 \(i\notin P\) 却有 \(e_i\in I\)。故可在角上用单列模篇 §2 的归纳。以 \(a_e\) 记限制，得到
\[
                     t^{1-q}a_e^q\in e I e\qquad(q\ge1).
\]
于是 \(\delta\ge1\)，故 \(\delta=1\)。这里不需要断言 \(z\) 取到角后仍为投射中心元。

按单列模篇 §§2–3 用 \(\delta=1\) 和 \(e I e\subseteq J(\widetilde L)\)，得
\[
        e I e=J(eCe),\qquad (eCe)/(e I e)=k^{S\setminus P}.          \tag{1}
\]
每个 \(i\in S\setminus P\) 的 \(e_i\varepsilon\) 在矩阵块上秩一，\(i\) 被 \(\tau\) 固定，且
\[
        (e_i L e_i)\cap K e_i\varepsilon=tO\, e_i\varepsilon.          \tag{2}
\]
又 \(C/I=eCe/e I e\)，因为 \(1-e\) 的投影已在 \(I\) 中，故 \(C/I\cong k^{S\setminus P}\)。

## 3. 扩大支撑

若 \(S\) 未占满，按倾斜变异篇 §3 选穿出 \(S\) 的箭，在外端的整条 \(\tau\) 轨道上变异。该篇 §4 的倾斜性、Frobenius 性、连通性及一般纤维半单性的反推均不要求分解映射的满射。\(F\) 上被替换的投射项全为零，故新支撑严格变大。此处只用 \(S\) 上的原重数为正，不要求全为一。

为在新阶中验证 §1 的条件，任选一个 \(i\in S\setminus P\)。它未被替换，仍由新的 Nakayama 置换固定，且 (2) 在它的角内仍成立。用倾斜变异篇 §5 的角配对得新的中央幂等元仍非整，并有投射中心元在对应矩阵块的取值赋值为一。于是可重复上面的操作，每次都重新定义 \(P\)。不需要从旧的 \(P\) 推算新 \(P\)。

## 4. 支撑占满以后

此时 \(I\) 在 \(L/J(L)\) 上的像恰为 \(P\) 对应的直和项，故 \(L'/J(L')=k^{S\setminus P}\)。另一方面，由 (1) 得
\[
               L'/I'\cong L/(I\oplus I')\cong C/I=k^{S\setminus P}.
\]
故 \(I'=J(L')\)。用倾斜变异篇 §2 的对偶格论证，\(L'_K\) 半单。加回 \(F\) 并沿变异反推就得结论。

注意在 \(P\ne\varnothing\) 时，证明只在 \(\widetilde L\) 上得到上三角矩阵的直接描述。它已足够证明 (1)，尚不能把 \(I/tI\) 的每个本原投射分量都视为单列模。

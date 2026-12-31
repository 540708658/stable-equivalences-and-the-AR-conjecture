# 负二次乘积的幂零性与周期标号不能整轨漏掉

项目 2，2026 年 12 月 28 日。研究证明，待独立复核。这里结论覆盖非 (B) 管。所用一般管口和秩分解为前置研究稿，具体依赖列在 §2。沿用[平移边界稿](StAR-tame-cut-boundary-2026-12-28.md) 的符号，$A$ 为代数闭域上连通表示无限 tame 自入射代数，$\Lambda$ 为与之普通加性稳定等价的任一实际自入射端。在一套实际单模 $S_i$ 上写 $S=\bigoplus S_i$。跨代数先除去稳定孤立部分，等价只需保 $\tau$ 的对象及箭的复合。

## 1　结论

存在 $b\ge1$，任一串稳定箭
\[
          S_{i_0}\longrightarrow \tau S_{i_1}
               \longrightarrow\cdots\longrightarrow\tau^b S_{i_b}
\]
复合为零，允许各步箭分别任取。这也就是任意 $b$ 个负二次 Tate 箭的乘积为零，因为 $\tau=\Omega^2\nu$ 且 $\nu$ 置换标号。没有断言任意阶负次 Tate 箭都为零。

对实际端的两份清单
\[
   \mathcal E=\operatorname{ind}\operatorname{Sub}(\Lambda/\operatorname{soc}\Lambda),
        \qquad \mathcal D=\operatorname{ind}\operatorname{Fac}\operatorname{rad}\Lambda
\]
有以下统一结果。对任意非零不可分解稳定对象 $P$，**任何连续 $b$ 个平移位置都不可能全部属于 $\mathcal E$，也不可能全部属于 $\mathcal D$**。特别每个周期轨道都至少有一处不在清单，适用于完全没有 (B) 管的情形。此处不要求另一实际端已知 tame，也不要求其清单有限。

## 2　为什么长乘积只能经过一组固定的周期对象

先在 $A$ 的稳定范畴中作。等价送来的实际标号仍记为 $S_i$。对非周期对象使用全部 (B) 管的联合箭秩，记其核为 $I$，以 $d(U,V)$ 记像的维数。只用以下三个输入。

1. 每个非周期不可分解对象有非零一般值。若存在非周期对象，所选各管的共同双向正交部分 $\mathcal W$ 全由平移周期项组成。这用 tame [第 142 稿 §4](../../tame/142-saturated-families.md) 的**一般值**检出及[一般口稿](StAR-tame-generic-mouths-2026-12-28.md)中由实际整管实现一般值的步骤。不能只用一个固定口有非零 Hom 反推一般值。
2. 在非周期标号之间，按 $d(S_i,\tau S_j)>0$ 画 $i\to j$ 无圈，见[选管稿 §6](StAR-tame-orthogonal-tubes-2026-12-28.md) 的排圈证明（箭图或取反向）。若在实际端计算，此处在已知的 $A$ 侧对送来的整套系统使用。第 3 节所需无同构圈另有初等理由。
3. $I^2=[\mathcal W]$，见[核平方稿 §2](StAR-tame-invisible-factor-2026-12-28.md)。特别两次处于一般核的箭的复合，能在稳定范畴内真正经周期模分解。仅知一般秩为零并不足够。

设 $m$ 为标号数，取块长 $2m$。任一这样的块包含周期标号时，其复合已通过该周期项分解。不含周期标号时，块的前后两半各至少有一箭属于 $I$，由输入 2 和 $\tau$ 保持一般核可知。两半复合经 $\mathcal W$ 分解。若全体标号周期，直接选第一种情形，无需输入 1–3。

更关键的是存在**同一有限份**平移周期不可分解对象的集合 $\mathcal P$，使任一这样的块复合都经 $\operatorname{add}\mathcal P$ 分解。将起点移回零次，首末标号仅有限多种。对每一对在有限维 Hom 中取全体可能块复合的线性张成的一组基，基可选为块复合本身。对每支基箭固定一次分解，取这有限批中项的全部不可分解项和全部平移。这是有限集，因为只有周期项。移回任意起点即可。由此消除了对无限多个非 (B) 管使用统一长度界的需要。

## 3　排除连续同构与有限端环

实际系统不可能有一整条平移轨全是单模。否则这条轨中的单模 $T$ 到任意单模 $T'$ 的一次扩张数为 $h(T',\tau T)=[T'=\tau T]$。入箭同理，来自轨外的箭为零。该轨是一个自成块的单有向圈，商为 Nakayama 代数，表示有限，与表示无限块不符。若分块，直接在表示无限部分应用此论证。故任意连续 $m$ 步至少一支箭在范畴根基中。

现在把给定长串分成连续的 $2m$ 步块，奇数号块各按 §2 经 $\mathcal P$ 分解。相邻两个所选中项间包含一个完整的偶数号块，因此复合必在根基中。$\operatorname{End}_{\mathcal T}(\bigoplus_{P\in\mathcal P}P)$ 是有限维代数，其根基幂零。即使实际使用的中项带任意重数，矩阵逐项相乘也在同一步数后为零。取足够多个块即证 §1。$\mathcal P=\varnothing$ 时一个块已经为零。

更一般地，若另用 tame [第 182 稿](../../tame/182-signed-motion.md)、[第 185 稿](../../tame/185-periodic-euler-positivity.md) 的 $d(U,\tau^nV)=0$（$n\gg0$，固定非周期 $U,V$），同法可处理任意**有限批**不可分解对象间，步长在固定正整数范围内的正向平移根基箭。每半块只要总步长越过统一的消失阈值，便在 $I$ 中。有限块分解时总位移也只有有限多种。此推广不用于 §1。

## 4　转回普通模的两个方向

以下在实际端 $\Lambda$ 内证明。若约化 $P$ 属于 $\operatorname{add}\mathcal E$，则每支 $P\to\Omega S$ 都经 $\operatorname{add}\Sigma S$ 分解。事实上沿 $P\hookrightarrow(\Lambda/\operatorname{soc}\Lambda)^t$ 把箭延拓到对应投射内射中，延拓像仍在投射根基，因为源约化。这给普通分解。若 $P,\tau P,\dots,\tau^{b-1}P$ 都在其中，对 $P\to\Omega S$ 反复作该分解。由 $\operatorname{add}\Sigma S=\operatorname{add}\tau^{-1}\Omega S$，得到尾部
\[
       \tau^{-b}\Omega S^{a_b}\to \tau^{1-b}\Omega S^{a_{b-1}}
                       \to\cdots\to\Omega S .
\]
§1 经共同移位及矩阵展开使此复合为零。然而 $H(P,\Omega S)\ne0$，由 Serre 对偶即普通底检测，矛盾。

对 $\mathcal D$，若 $P\in\operatorname{add}\mathcal D$，则每支 $\Sigma S\to P$ 都经 $\operatorname{add}\Omega S$ 分解。因 $\Sigma S$ 在去底商上投射，沿投射根基和到 $P$ 的普通满射可提升。若 $P,\tau^{-1}P,\dots,\tau^{1-b}P$ 全在其中，逐次提升就得到 $b$ 步零乘积，但 $H(\Sigma S,P)\ne0$。最后这个非零性是对 $H(S,\Omega P)$ 用底检测。反向连续段重排即得同样结论。

## 5　对平移边界上界的作用

取有限 $\mathcal C=\mathcal E$ 或 $\mathcal D$，按[平移边界稿 (3)](StAR-tame-cut-boundary-2026-12-28.md)在同一侧计算。对周期标号 $Z_i$ 记 $r_i$ 为平移周期，$c_i$ 是其 $\tau$ 轨内清单项数，$c_i'$ 对 $\Sigma Z_i$ 同样定义。按各周期的公倍数作**同一个平移**的平均，有
\[
 \boxed{\quad 2p+\sum_{i\ {\rm 周期}}
             \left(2-\frac{c_i+c_i'}{r_i}\right)
                \le |\mathcal C\setminus\tau\mathcal C| .\quad}
\]
每个周期项的系数至少 $2\lceil r_i/b\rceil/r_i>0$。若 $r_i=2$，至少贡献一，若该对轨都避开清单则贡献二。实际取共同移位的最佳值可优于平均值。还不能把所有正系数直接当二，亦没有将边界大小估成 $2s(A)$。该结论排除了整轨都看不到的情况，保留了不同周期标号可能在不同步数才被看见的问题。


**已有结果对照。** tame [第 32 稿 §2](../../tame/32-translation-boundary.md) 在根基清单有限时已用 AR 前驱证明了其中没有完整平移轨，故只说“至少漏一项”与该稿重合。在有限清单上甚至可直接取最长连续段加一。本稿独立新增的是负二次箭实际乘积的统一消失、§3 的正步长推广，以及从乘积到清单的推论本身不需预设该实际端的清单有限。有限清单的计数只应用无整轨时可以直接采用第 32 稿，因而不依赖一般方向的长证明链。


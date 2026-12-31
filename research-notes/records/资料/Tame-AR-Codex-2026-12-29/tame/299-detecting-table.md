# 把有箭的标号两端全部改成中项，仍检测正交部分

2026 年 12 月 28 日。承接[第 296 稿](296-attachment-forest.md)和[第 297 稿](297-return-step.md)，实际端选管非空极大，$\mathcal W\ne0$。在正交部分按第 287 稿分出含实际正交单模的分量，以下只取**其余分量之和** $\mathcal W_0$。在另一端应用时仍须独立取该端的 $\mathcal W_0$。本稿不预设这两个部分相同。

## 1　构造

取实际可见单模在 $\mathcal W_0$ 上限制的不可分解项为 $\mathcal G$，每种一份，保留 $\nu$ 作用。按正交分量投影不会改变所留非可表项，因不同分量间自然变换全零。$\Phi(\mathcal G,\mathcal G)=0$。从第 296 稿的 $\mathcal F_0$ 开始，另加每一件在 $\mathcal G$ 内没有任何出入箭的秩一项的全轨，合称为 $\mathcal F$。这包括本已在 $\mathcal F_0$ 的项。则
\[
                   \Phi(\mathcal F,\mathcal F)=0.
\]
表有限，对 $\Sigma,\tau$ 封闭。并且 $\mathcal F$ 同 $\mathcal G$ 的全体移动双向 $\Phi$ 零。新增部分用第 296 稿第 2 节计算任意相对移位。

记 $\mathcal E$ 为有出箭或入箭的秩一项之全部移动。$\mathcal E$ 与 $\mathcal F$ 不交，因为前者每条全轨都同 $\mathcal G$ 的某个移动有非零 $\Phi$。两个有限集只放不同项，不计它们在单模限制中的重数。

对每个 $P\in\mathcal E$ 有一段长正合列
\[
      \cdots\to\Omega T_P\xrightarrow{\eta_P} P\to C_P
                                \to T_P\to\Sigma P\to\cdots          \tag{1}
\]
满足 $C_P\in\operatorname{add}\mathcal F$，$T_P\in\mathcal E$，$\eta_P\in\Phi$，且 $P\mapsto T_P$ 是置换。对于内箭轨，取 $T_P=\nu^aP$，第 295 稿的 $a$。对于两条相连的全轨，固定 $T\to P$，在 $P$ 轨上令 $T_{gP}=gT$，在 $T$ 轨上令 $T_{gT}=g\mathbb S P$，$g\in\langle\Sigma,\tau\rangle$。第 297 稿第 3 节证明第二支也有中项且同轨。此处置换无歧义，因为每条有向全轨的稳定子一样。具体地位置轨长 $2q$，$\Sigma^{2q}$ 在有向项上为 $\tau^q$，故仅由 $q$ 决定。表内实际有三条 $\nu$ 轨时也只用一对起始代表。

特别 $\mathcal F$ 覆盖原表的每个完备点。非可表项均有正秩，且 (1) 中 $C_P$ 的逐支秩是 $P,T_P$ 的和。

## 2　检测及幂零指数

任意 $\mathcal W_0$ 中的实际对象 $R$ 若所有 $L\in\mathcal F$ 均有 $L(R)=0$，则 $R=0$。因为 (1) 给点值同构
\[
                         (\Omega T_P)(R)\xrightarrow{\sim}P(R).
\]
所有这些同构均由有限表 $\mathcal E$ 上的 $\Phi$ 箭给出，足够长的乘积为零，故各 $P(R)=0$。原表所有值为零。实际普通单模中选管的及正交的在 $R$ 上均为零，故普通顶为零，推出 $R=0$。

更强地，令 $J_{\mathcal F}$ 为 $\mathcal W_0$ 内全部使 $\mathcal F$ 取值为零的箭，取 $n$ 使 $\Phi^n$ 在 $\mathcal E$ 上为零，则
\[
              J_{\mathcal F}^n\subseteq J_{\mathcal G},
              \qquad J_{\mathcal F}^{n\ell\ell(\Lambda)}=0 .         \tag{2}
\]
第一式在 $\mathcal E$ 为空时取 $n=1$。确实若 $a:R\to R'$ 在 $J_{\mathcal F}$，则 $P(a)$ 的像落在 $\eta_P(R)$ 的像中。对一串箭，在第一次前合后提升到 $\Omega T_P$ 的点值，再前合，依次用自然性把每次的 $\eta$ 留在左端。最终有 $n$ 个 $\Phi$ 箭连续复合，故为零。对 $\mathcal F$ 中的原表项第一步已经为零。第二式用 $J_{\mathcal G}$ 恰为此处普通顶零的稳定箭，复合 $\ell\ell(\Lambda)$ 次根基上升即零。不需给每个点值指定自然截面。

## 3　反向的用途

由此在限制范畴中取
\[
 \mathcal Z=\{X:\Phi(\mathcal F,X)=\Phi(X,\mathcal F)=0\}
\]
时，可表项全部消失。对 $R\in\mathcal W_0$，Yoneda 给 $\Phi(M_R,L)=L(R)$。只要求一向消失也足够，因 $\mathcal F$ 对 Serre 封闭。这让从格上作右逼近再取纤维时不必偷偷忽略额外的可表项。

边界在于 $\mathcal W_0$ 的定义。若一条正交标号轨存在，第 289、291 稿的接触关系使其分量上的有向表不再符合上述“无箭就加全轨”的同时正交条件。即使有别的检测表，也须重新检验，不能把本稿的检测直接用于那一分量。

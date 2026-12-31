# 一般代数的 Morita 型稳定等价由最小角补回

取代数闭域上的有限维基本代数 \(A,B\)，均无半单直和块。用右模。取给出 Morita 型稳定等价的一对双模 \({}_A M_B,{}_B N_A\)，已去掉一切投射双模直和项，记
\[
 M\otimes_B N=A\oplus P,\qquad N\otimes_A M=B\oplus Q,\qquad
 F=-\otimes_A M,\quad G=-\otimes_B N .
\]
此处 \(P,Q\) 是投射双模。称双模为极小的，指它没有非零投射双模直和项。

记 \(e\) 为 \(A\) 中满足 \(F S_i\) 不是单模的所有顶点之和，\(f\) 同理用 \(G\) 定义。这里先用普通张量，包括投射单模。令 \(D=eAe,\ D'=fBf\)。

**定理。**

1. \(eA,fB\) 分别由若干完整的投射内射圈给出。角外单模按普通张量双射，投射性保持。角内单模均非投射，其像为非投射的不可分解非单模。故 \(e,f\) 也可只用给定稳定等价及其逆在非投射单模上的作用读出。
2. 若 \(e=0\)，已是普通 Morita 等价。否则 \(D,D'\) 自入射，无半单块。\(H=eMf\) 与 \(fNe\) 给出两角间的 Morita 型稳定等价，二者仍极小。这个角等价不匹配任何单模。
3. 取 \(R=\operatorname{End}_{D'} H\)，用第 271 篇 (1) 在 \(e\) 上作扩张 \(A\subseteq U\)。则按原来的左作用有
\[
                            U\ \cong\ \operatorname{End}_B M       \tag{1}
\]
的 \(A\) 代数同构。沿此包含诱导再作普通 Morita 等价就给出 \(F\)，在普通模上成立。反过来，从 \(A\) 的任意一组完整投射内射圈及其角上的极小 Morita 型稳定等价出发作这个构造，若角等价不匹配任何单模，得到的极小整双模恰在这些圈上不匹配单模，限制双模为原来的角双模。

第一项及第二项中的限制等价参见 [Hu–Xi, Lemmas 3.1, 3.4](https://www.wemath.cn/huwei/paper/Hu-Xi-6.pdf)，原文用左模。下文从双模分解开始给出证明，以说明如何同时保留极小性、最小顶点集以及 (1) 中的原始包含。一般整代数的正向扩张用第 274 篇第 1 节。无 tame 假设。

## 1. 伴随和两侧的顶点

先说明可把分解中给定的包含 \(\eta:A\to M\otimes_B N\) 取作 \(F\dashv G\) 的单位。初取 \(\varepsilon:N\otimes_A M\to B\) 为投影。则
\[
         M\xrightarrow{\eta\otimes M}M\otimes_B N\otimes_A M
                         \xrightarrow{M\otimes\varepsilon}M
\]
为双模自同构。两支箭各自分裂，补项均为投射双模，由两侧投射性即得。复合模去投射后可逆，因 \(M\) 极小，已经可逆，记为 \(u\)。对 \(N\) 的另一三角也如此。将 \(\varepsilon\) 换为 \(\varepsilon\circ (N\otimes u^{-1})\)，第一三角即为恒等，第二三角仍可逆且为幂等，故也为恒等。幂等性可在两次复合中先插入两个单位，再依次用两个余单位，将中间的第一三角消去。故得伴随。互换两端还有另一个方向的伴随。

于是双模 \(A\oplus P\) 给出的复合函子自伴随，消去正则双模得
\[
             P\cong\operatorname{Hom}_{\mathrm{mod}\,A}(P,A)
\]
为双模同构。事实上在右正则模上取自然同构即可。写 \(P\) 为 \(Ae_i\otimes_k e_jA\) 的直和，右对偶将这一项送到
\(Ae_j\otimes_k D_k(Ae_i)\)。比较两侧投射的支撑可见，左、右下标的集合相同，记其和为 \(e_0\)，且
\[
 \operatorname{add}\nu_A(e_0A)=\operatorname{add}e_0A,\qquad
 P\in\operatorname{add}(Ae_0\otimes_k e_0A).
\]
这里 \(D_k(Ae_i)=\nu_A(e_iA)\)。对 \(Q\) 用 \(f_0\)。尤其 \(Ae_0,e_0A\) 在各自一侧均为内射，\(B\) 端同样。没有圈上的投射是单模，否则给出半单块。

在 \(M\otimes_B N\otimes_A M\) 的两种分解中消去 \(M\)，得
\[
                   P\otimes_A M\cong M\otimes_B Q .
\]
比较投射直和项得 \(e_0 M\in\operatorname{add}f_0B,\ M f_0\in\operatorname{add}Ae_0\)，对 \(N\) 也一样。

## 2. 读出不匹配的全部单模

若 \(S e_0=0\)，则 \(G F S\cong S\)。两函子均正合且忠实，因两个复合均以恒等为直和项。因此 \(F S\) 单，且 \(F S f_0=0\)。后一句用 \(M f_0\in\operatorname{add}Ae_0\)。反向同理。双向保投射。

设 \(e_i\le e_0\)。若 \(F S_i\) 有不可分解投射直和项 \(T\)，则 \(T\in\operatorname{add} f_0 B\)，因为 \(F S_i\) 是 \(e_i M\) 的商。将嵌入提升到 \(e_i M\)，得到
\[
                      Ae_i\otimes_k T\longrightarrow M.
\]
模去左根基后单，两侧均为投射左模，故该箭单。源为内射双模，因为 \(Ae_i\) 和 \(T\) 分别内射。于是得到投射双模直和项，矛盾。因此 \(F S_i\) 约化，且由稳定等价知它不可分解。对 \(G\) 同理。若 \(F S_i\) 为单模，则 \(G F S_i\) 不可分解，但它等于 \(S_i\oplus(S_i\otimes_A P)\)，后项非零，矛盾。故 \(e=e_0,\ f=f_0\)。若 \(P=0\)，由 \(M\otimes_B Q=0\) 及忠实性得 \(Q=0\)，反向同理。

## 3. 限制及极小性

两角自入射且无半单块，见第 274 篇。由第 1 节的投射支撑和乘法同构，
\[
 \begin{aligned}
  (eMf)\otimes_{D'}(fNe)&\cong e(M\otimes_B N)e=D\oplus ePe,\\
  (fNe)\otimes_D(eMf)&\cong f(N\otimes_A M)f=D'\oplus fQf .
 \end{aligned}
\]
两限制双模在两侧均投射，且 \(ePe,fQf\) 为各自角的投射双模。若 \(eMf\) 中有投射双模直和项 \(D e_i\otimes_k f_jD'\)，由该嵌入及乘法得到
\[
                  Ae_i\otimes_k f_jB\longrightarrow M .
\]
取 \(e(-)f\) 即为原嵌入。源的单底在 \(e,f\) 上，因两边是完整的投射内射圈，故箭本身单。再用内射性分裂，矛盾。对 \(fNe\) 同理。

对任一 \(A\) 模 \(X\)，乘法给普通同构
\[
                  (X e)\otimes_D eMf\cong (F X)f .
\]
而 \(F S_i\) 对 \(e_i\le e\) 的顶和底均在 \(f\) 上。用两个伴随和角外普通单模的对应分别计算即可。故 \(F S_i=K_f((F S_i)f)\) 至同构。若对应的角单模张量后为单模，则 \(F S_i\) 单，矛盾。角等价极小且两角自入射，故稳定意义下也不匹配单模。

## 4. 补回及反向

按第 1 节保留给定单位，则
\[
        \operatorname{End}_B M \cong M\otimes_B N=A\oplus P
\]
为 \(A\) 双模同构，左作用对应指定包含。因为 \(eM\in\operatorname{add} fB\)，取 \(e\) 角得到 \(\operatorname{End}_{D'}(eMf)=R\)，保持 \(D\) 的作用。两个包含给出 \(U\to\operatorname{End}_B M\)。它在 \(A\) 上为给定包含，在另一项上为
\[
                Ae\otimes_D ePe\otimes_D eA\longrightarrow P
\]
的乘法同构，因为 \(P\in\operatorname{add}(Ae\otimes_k eA)\)。这证明 (1)。又 \(M_B\) 是投射生成元，由 \(N\otimes_A M\) 含 \(B\) 直接得到。

反过来取极小角双模 \({}_D H_{D'}\)，用第 274 篇构造 \(U\)。在 \(eUe=R\) 中选满幂等元 \(t\)，对应于 \(H_{D'}\) 中取一份右正则模，因而 \(tRt\cong D'\)，且 \(Rt\cong H\) 为 \(D,D'\) 双模。在 \((1-e)U\) 中再取每个角外投射同构类各一份，与 \(tU\) 合在一起，得到满幂等元 \(b\)，满足 \(be=eb=t\)。置 \(B=bUb,\ f=t,\ M=Ub\)。则
\[
                  eMf=eUt=Rt\cong H .
\]
对 \(A\) 的角外单模，\(M\) 的张量就是第 274 篇的普通商对应。对角内单模，由该篇 (2) 得 \(F S_i\cong K_f(S_i^D\otimes_D H)\)。

此 \(M\) 已极小。若有投射双模直和项，先将它和逆双模中的投射直和项消去，剩下的双模仍给出 Morita 型稳定等价，因为正则双模没有投射双模直和项。剩下的张量仍忠实，故原来的角外单模像为单模已排除角外左因子。又 \(eM\in\operatorname{add}fB\)，无角外右因子。因此任何投射双模项取角后给出 \(H\) 的非零投射双模项，矛盾。若 \(H\) 不匹配任何单模，上式恰说明 \(e\) 是第 2 节所求的全部不匹配顶点。逆端的角内亦无匹配，因为一个匹配在逆向也成立，且角外单模已经双向一一对应。证毕。

这里的最小性是指，若用一组完整投射内射圈作第 274 篇的扩张来实现所给函子，该组必须包含 \(e\)，而用 \(e\) 本身即可。允许 \(e=1\)，此时 \(A\) 自入射，整代数上确实没有被匹配的单模。

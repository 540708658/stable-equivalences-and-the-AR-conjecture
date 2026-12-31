# 秩一限制项对正交标号的出入度与插入位置

接[第 282 稿](282-orthogonal-cones.md)。在 $\mathcal A^+$ 写 $A^+(L,N)=\operatorname{Nat}(L,N)$，$B=A^+/\Phi$，$\phi=\dim\Phi$。$P$ 是一件已配对秩一项，$\phi(P,P)=0$，$\bar P=\tau P$。$U_j$ 是一批两两正交的可表砖，且与 $P$ 双向正交。即
\[
 A^+(U_i,U_j)=k[i=j],\quad A^+(P,U_j)=A^+(U_j,P)=0 .
\]
可表均指 $\mathcal W$ 上的有限可表。正交标号的限制是这类砖。脚标 $j$ 不要求对应实际代数。用 $\ell_P=m_P-m_{\bar P}$，位置按第 275 稿。本文的 $P\to U_j$ 指 $A^+(P,\Sigma U_j)$ 的元素。下文的结论不要求任何 $U_j$ 有预定周期。

**定理。** 有
\[
               \sum_j\phi(P,\Sigma U_j)\le2,\qquad
               \sum_j\phi(U_j,\Sigma P)\le2.                         \tag{1}
\]
每项至多一。若第一项非零，任取非零 $f:P\to\Sigma U_j$，可以形成
\[
       \cdots\to \Omega P\longrightarrow U_j\longrightarrow C_f
                     \xrightarrow{q_f}P\xrightarrow f\Sigma U_j\to\cdots
\]
如第 282 稿第 1 节。$C_f$ 仍是同点秩一项，$\phi(C_f,C_f)=\phi(C_f,P)=\phi(P,C_f)=0$，且 $\Delta(C_f,P)=1$。若有两件不同目标，$C_f,C_g$ 互为搭档。入箭有对偶表述。

## 1　单次插入

沿第 282 稿第 1 节把箭补零，在实际范畴取三角后分去补项。此处 $U_j$ 本身可表，秩零。该稿的 $\Phi$ 中间正合及其对偶给 $\phi(C_f,P)=\phi(P,C_f)=0$。对 $A^+(-,U_i)$ 的长正合列给
\[
                         A^+(C_f,U_i)=0\quad(\text{全部 }i),
\]
因为 $i=j$ 时恒等前接非零。再用中间正合得到 $\phi(C_f,C_f)=0$，故没有可表直和项。分式秩使 $C_f$ 是同点单个秩一项。还可读出 $A^+(U_i,C_f)=k[i=j]$，因为 $\Omega P\to U_j$ 若裂满会使 $\Omega P$ 有可表直和项。

写 $O=k[[t]]$。由第 275 稿，$C_f$ 与 $P$ 两端环均为 $O$，在同一分式点是全部整标量。长正合列给
\[
            B(C_f,P)=Oq_f,\quad
        q_f B(P,C_f)=\ker(O\xrightarrow{f\,\cdot} A^+(P,\Sigma U_j)).
\]
因 $Oq_f=q_f O$ 在分式矩阵中成立，且相关 $\Phi$ 为零，故在实际自然变换中 $fO q_f=0$。每支 $fb$ 都经 $f$ 及 $\Sigma U_j$ 自箭分解，故 $fO=kf$。上式右核正是 $tO$。两向余维和即一。

## 2　两个不同的目标或两条不同的线

令 $f:P\to\Sigma U_i,\ g:P\to\Sigma U_j$。若 $i=j$ 则取线性无关的两箭。因 $A^+(C_f,U_j)=0$，$\Phi(C_f,P)=0$，得 $\Phi(C_f,C_g)=0$。且
\[
        q_g B(C_f,C_g)=
                  \ker(Oq_f\xrightarrow{g\,\cdot} A^+(C_f,\Sigma U_j)).
\]
右箭像恰一维。确实 $gO=kg$，且 $gq_f\ne0$，否则 $g$ 经 $f$ 及 $\Sigma U_i\to\Sigma U_j$ 分解，矛盾。于是右核为 $tOq_f$。反向同理，在同一分式空间相消 $q_f,q_g$ 得
\[
                            \Delta(C_f,C_g)=2 .
\]
所以二者必互为搭档。不可能有第三条线，因为搭档唯一。域无限，任一维数至少二的箭空间都会给三条不同线。得第一式，逐点对偶和 Serre 对偶给第二式。具体而言反范畴中以协变限制及其直和项作同一证明，取逐点对偶再以 Serre 识别可表与限制项。协变的悬移为原来的合痕，故给出的正是原范畴的入箭结论。

## 3　对同一批其余项的精确限制

若 $L$ 与 $P,U_j$ 双向 $\Phi$ 正交，则 $L$ 也与 $C_f$ 双向 $\Phi$ 正交。第 282 稿第 3 节的指数相减在此给
\[
       \boxed{\quad
           \dim f B(L,P)=(\lambda(P)-\lambda(C_f),\lambda(L)).
                 \quad}                                             \tag{2}
\]
也可直接用 $B(P,L)q_f=B(C_f,L)$ 及 $q_f B(L,C_f)=\ker(f\,\cdot)$ 求出。若 $C_f$ 已配对，右侧即 $\ell_P(L)-\ell_{C_f}(L)$。未配对时将 $\ell_{C_f}$ 改为普通重数。可表 $L$ 的两侧均零。

从而 $\bar P$ 和 $C_f$ 均不能是同一批双向 $\Phi$ 正交项。若 $C_f$ 有搭档，这件搭档可以通过 (2) 检测一个非零复合。两支不同出箭时，由于它们的 $C_f$ 互为搭档，这对的两个位置全都不在原正交表内。若另有秩一项接受来自 $P$ 的非零 $\Phi$ 扩张，第 282 稿已迫使所有可表出箭为零。故对实际单模的一套限制而言，一个出现的成对秩一项向其他已配对项或正交单模的这部分扩张，出端只有以下可能：空、单箭或到两件不同正交单模的各一箭。入端对偶。

这里的二不是对实际箭图全部一次箭的界。一般箭及 $J$ 中的扩张仍须分开计算。本文只用可表目标上的真实复合，未用单端普通模格，故可在两套清单上各自检验。


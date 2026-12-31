# 能逐项读出的正交重数必有非零有限可表误差

2026 年 12 月 28 日。取连通表示无限 tame 自入射端，有非周期对象，$\mathcal U$ 取全部 (B) 管，$\mathcal W\ne0$ 为正交的非 (B) 周期部分。用第 239、240 稿记号。在这个情形，可见对象正是无周期直和项的对象。

## 1　定理

若 $\mathcal P$ 的不可分解项 $P$ 的单函子能由一支实际箭实现，即有三角
\[
    R\to X\xrightarrow g Y\to\Sigma R,\qquad R\in\mathcal W,
       \quad X,Y\ \text{可见},\quad B(M_X,-)/B(M_Y,-)M_g=S_P ,
\]
则
\[
   \boxed{\quad
       \sum_{j\bmod d_P}
       \left(\dim F(P,\tau^jP)+\dim F(P,\Omega\tau^jP)\right)\ge1 .
    \quad}                                                           \tag{1}
\]
其中 $d_P$ 是 $P$ 的平移周期。它有限，因为 $P$ 为某件 $M_X$ 的直和项，第 182 稿的逐对象平移关系与各 $\Theta_i$ 在限制上给同构，使 $M_X$ 有限轨。

特别若 $\mathcal P$ 只有有限多种不可分解项，则 (1) 对**每个**不可分解项成立。若发现某件可见 $X\ne0$ 有
\[
              e(X,\tau^jX)=e(X,\Omega\tau^j X)=0
                       \qquad(j\in\mathbb Z),                        \tag{2}
\]
则 $\mathcal P$ 必有无穷多种不可分解项，且 $M_X$ 的每个不可分解项都不能用单支这样的箭同时读出全局重数。在有限清单上逐一读出的结果依然成立。断言 (2) 为充分判据，没有假定任一实际系统必存在这类 $X$。

## 2　实现能在含该项的任意源重做

按第 240 稿 (3) 把 $u=M_g$ 消去恒等块。则 $N=\ker u$ 同构于 $P$ 的一个有限生成子函子，因为它是 $P_R$ 的像且落在剩下的源块。对任意可见 $V$ 满足 $P\mid M_V$，用这样的包含取 $N\subset M_V$。由第 233 稿 §1，可取实际箭 $T\to V$，$T\in\mathcal W$，在限制上像为此 $N$。取锥后投掉靶的 $\mathcal W$ 项，得
\[
                         R'\to V\xrightarrow{g'}V'\to\Sigma R' .
\]
这里 $V'$ 可见，$R'\in\mathcal W$，因为初次取锥不可能增加 $\mathcal U$ 项，投掉的部分在 $\mathcal W$，再用八面体。前接所得商函子不因投掉这一步改变，原来就自然等于 $B(N,-)=S_P$。不要求投掉后自然变换的实际核仍为 $N$。因此
\[
             M_{V'}\simeq (M_V\text{ 去掉一份 }P)\oplus\tau^{-1}P .
                                                                        \tag{3}
\]
这只使用第 240 稿的余核对偶及消元。

## 3　只要求一条管内部口配对无余项的插值

假定 (1) 不成立。由第 240 稿 (7)(8)，$R$ 在一条稳定管 $C\subset\mathcal W$，且对该管的所有口
\[
                  h(U,V)=[U=V]+[\mathbb S U=V].                      \tag{4}
\]
这里全部口由平移原三角得到。对 $P$ 的每次实现其纤维均同构于 $R$，对 $\tau^jP$ 的各次实现其纤维同构于 $\tau^jR$。不需要所有合痕移位管之间都满足 (4)。

下面给第 206 稿 §2–3 所需的单管版本。令 $\mathcal V_C$ 为不含 $C,\Sigma C$ 项的对象，$b_C,\chi_C$ 用第 165 稿 (1)(2)，$d_C$ 为箭空间模掉 $\chi_C$ 零秩箭的维数，$\epsilon_C(X,Y)=d_C(X,Y)-d_C(Y,\tau X)$。由 (4) 与 Serre 对偶，$b_C$ 在 $C,\Sigma C$ 的全部口为零，进而在全部高层为零。后一句也可直接由口逐层扩张及非负的秩极限得到。对 $\mathcal V_C$ 内的箭，$\chi_C=0$ 等价于 $H(C,-)$ 在全部层上为零，这是第 165 稿箭秩公式的非正修正项。

对 $L\in\mathcal V_C$，取全部 $C$ 口向 $L$ 的全基评价并取锥 $T L$。记 $v_U(L)=h(U,L)$。前一段及第 180 稿的口计算给
\[
     b_C(TL)=b_C(L),\quad v_U(TL)=v_{\tau U}(L),\qquad TL\in\mathcal V_C .
\]
明确地，$H(U,V)$ 由 (4) 给出，$H(U,\Sigma V)$ 用 Serre 配对化到同管的 $H(V,\tau U)$。几乎消失部分复合到没有相应直和项的对象后全零。故对口的长正合列给位置转动。口值之和已经等于 $b_C(TL)$，由第 165 稿 (2) 同时排除 $C$ 和 $\Sigma C$ 的全部直和项。未对其他管作假设。

前接、后接评价箭在一般像上单，且
\[
      \epsilon_C(TL,Z)=\epsilon_C(L,Z)-\sum_{U\in C} v_U(L)v_U(Z).
                                                                         \tag{5}
\]
这是第 180 稿 (3) 的同一证明。前接余维是共同口评价秩，后接平移后的箭之余维是其余数，用 $\Sigma V=\mathbb S\tau^{-1}V$ 消去 $\chi_C$ 核。取 $n$ 大，$d_C(T^nZ,L)=0$，因为 $Z\to T^nZ$ 消去前 $n$ 层到 $Z$ 的箭，有限维 $H(Z,L)$ 中的共同核最终稳定。于是对给定 $L,Z$ 同时让 $d_C(T^n Z,\tau L)$ 及 $d_C(T^n Z,\tau TL)$ 为零，(5) 说明
\[
              H(L,T^n Z)\longrightarrow\bigoplus_{U\in C}
                      \operatorname{Hom}_k(H(U,L),H(U,T^nZ))
\]
满。由非 (B)，有周期 $Z_0$ 满足 $b_C(Z_0)>0$。可取 $Z_0\in\mathcal W\cap\mathcal V_C$，因为 $\mathcal U$ 正交，且 $b_C$ 在 $C,\Sigma C$ 为零。让 $Z$ 为 $Z_0$ 平移整轨的充分多份，使每口有充分大维数。由满性得到对任意固定 $L\in\mathcal V_C$ 的一支箭
\[
             L\longrightarrow P_L,\qquad P_L=T^n Z\in\mathcal W,
                \qquad \chi_C(L\to P_L)=b_C(L).                    \tag{6}
\]
这里 $\mathcal W$ 厚，口上全单即可由第 165 稿推出一般单。故
\[
                          d_C(V,L)\le h(V,P_L)                      \tag{7}
\]
对所有 $V\in\mathcal V_C$ 成立。还可反向用对偶，或用下面的单调性避免反向界。

## 4　循环重做的矛盾

从 $V_0=X$ 开始，依次在 $\tau^{-n}P$ 上重做 §2。得到
\[
            \tau^{-n}R\longrightarrow V_n\xrightarrow{g_n}V_{n+1}
                                    \longrightarrow\Sigma\tau^{-n}R .
\]
每件 $V_n$ 可见。$M_{V_n}$ 只有有限种同构类，由 (3) 逐次替换同一份即可。由于各步纤维及其悬移在 $C,\Sigma C$，$g_n$ 在 $\chi_C$ 上一般可逆。对固定 $L\in\mathcal V_C$ 有
\[
           \epsilon_C(V_n,L)-\epsilon_C(V_{n+1},L)=h(\tau^{-n}R,L). \tag{8}
\]
前接 $g_n$ 在 $D_C$ 内的余核是 $H(V_n,L)\to H(\tau^{-n}R,L)$ 的像，后接 $\tau g_n$ 的余核对偶是到 $H(\Omega V_{n+1},L)$ 的下一箭的像，理由是一般核在该口上为零及 Serre 对偶，见第 206 稿 (8)。两秩之和为 (8)。取 $L=X$，沿管秩的倍数右端严格正。因此左边望远镜求和使 $\epsilon_C(V_n,X)$ 趋向负无穷。

要排除此结论，须控制 $d_C(X,\tau V_n)$ 的上界，仅有 (7) 对固定靶的界还不够。这里可取 (6) 的**对偶形式**，也可如下直接作。对固定的 $P_X\in\mathcal W$ 以外，取 $Z$ 如 §3，先取充分多份，作足够多次**逆向**口评价得到 $P'\in\mathcal W\cap\mathcal V_C$，使 $P'\to X$ 一般满。为避免依赖逆评价，下一段给同一结论的独立证明。

在 $\mathcal V_C$ 上，第 180 稿的全余评价取对 $\operatorname{add}\Sigma N_1(C)$ 的全基，令 $T^{-}Z$ 为其纤维。对偶的口计算仍只需要 (4)。具体地，对相反范畴用管 $\Sigma C$，其悬移为原来的 $C$。相反范畴在 $\Sigma C$ 的整层箭秩是原范畴 $H(f,\Sigma N_l(C))$ 的秩，恰等于 $H(N_l(C),f)$ 的秩，由 $\Sigma N_l(C)=\mathbb S N_l(C)$ 及 Serre 对偶。故相反范畴的 $b,\chi$ 和 $\mathcal V_C$ 正是原来的值和范围。$\mathcal W$ 仍厚，有相同见证 $Z_0$。以 (6) 在相反范畴使用，便得 $P'\to X$ 所需一般满。因此
\[
                   d_C(X,\tau V_n)\le h(P',\tau V_n)
                                =\dim M_{V_n}(\tau^{-1}P') .
\]
右侧有界，因为 $M_{V_n}$ 在 $\mathcal A$ 中只有有限种同构类。与 (8) 矛盾。证明了 (1)。

## 5　计数上的用途

若 $\mathcal P$ 有限，取任意可见 $G$，$n_P=m_P(G)$。令 $d$ 为所有出现的限制项平移周期的公倍数。按 (1) 和直和角分解，
\[
    \sum_{j=0}^{d-1}\big(e(G,\tau^jG)+e(G,\Omega\tau^j G)\big)
                      \ \ge\ \sum_P (d/d_P)\, n_P^2 .                \tag{9}
\]
故只用 $B$ 的完备格且忽略有限可表理想，会在每个能全局读出的类型上丢失严格正的量。(9) 的右端还不是单模数，左端也未被一套系统的单模数统一控制。无非周期对象时不存在本稿所选方向，不将 (9) 用到那种输入。


# 不分方向的一次扩张匹配定理

2026 年 12 月 28 日。改进[第 281 稿](281-balanced-edges.md)，不再要求同一完备点，也不需要有向圈或参数扰动。假设沿用[第 278 稿](278-shifted-duality.md)。不必要求正交部分全周期，不调用第 182 稿的平移率。关键是两条格正合列中的行列式改变量相反。

记 $\mathcal A^+$ 为限制 $M_X$ 及其直和项组成的范畴，允许 $\mathcal W$ 的有限可表，$B=\mathcal A^+/\Phi$，$\phi=\dim\Phi$。$\mathcal A$ 是无可表项的部分。给已配对的秩一项 $P$ 记 $\bar P=\tau P$，$l_P=m_P-m_{\bar P}$。定义
\[
              A(P,T)=\phi(P,\tau T)=\phi(T,\Sigma P)
                       =\phi(\Omega T,P).                          \tag{1}
\]
第二等号用 Serre 对偶并同时移位。符号 $A(P,T)$ 表从 $T$ 到 $P$ 的扩张贡献，本文一律先写子项。

**定理。** 取任意两个已配对秩一项 $P,T$，允许同构，假设
\[
                 \Phi(P\oplus T,P\oplus T)=0,\quad A(P,T)>0.
\]
则 $T\ne\bar P$，且对每个 $L\in\mathcal A^+$ 满足 $\Phi(P\oplus T,L)=\Phi(L,P\oplus T)=0$，
\[
            \boxed{\qquad A(L,T)+A(P,L)=l_P(L)+l_T(L).\qquad}       \tag{2}
\]
特别 $A(P,T)=1$，从 $T$ 到这些项只有这一支出箭，到 $P$ 也只有这一支入箭。严格说，对不同于 $P,T$ 的任一这样的不可分解项 $L$，$A(L,T)=A(P,L)=0$，且 $L$ 不会是 $\bar P,\bar T$。当 $P\ne T$，$A(P,P)=A(T,T)=0$。还没有排除 $P$ 作为另一支箭的源或 $T$ 作为另一支箭的靶。该结论包括与两者双向正交的有限可表 $L$。

## 1　抽象项之间的扩张

取 $0\ne\eta\in\Phi(\Omega T,P)$。取实际可见 $X,Y$，$M_X=P\oplus P_0$，$M_Y=T\oplus T_0$。把 $\eta$ 补零，由第 276 稿 (1) 提升成 $f:\Omega Y\to X$ 属于 $I$。取三角
\[
           \Omega Y\overset f\longrightarrow X\to Z\to Y
                      \longrightarrow\Sigma X .
\]
因 $f$ 及移位在 $I$，每个选管口和一般秩可加，故 $Z\in\mathcal V$。在限制长列中 $P_0$ 单入 $M_Z$ 且有左逆，由内射性。到 $T_0$ 的投影满且有右逆，由逐点对偶的内射性与点值有限维。因为两箭复合为零，可以相继分出两块。具体地，先把 $P_0$ 上的投影延拓，$M_X$ 上原投影消去 $f$ 的像，因此延拓可要求在 $P$ 上为零。再在其核中取 $T_0$ 的截面。于是
\[
   M_Z\simeq P_0\oplus C\oplus T_0,\qquad
   \cdots\to\Omega T\xrightarrow\eta P\xrightarrow i C
               \xrightarrow q T\xrightarrow{\eta'}\Sigma P\to\cdots,  \tag{3}
\]
其中 $\eta'=\pm\Sigma\eta$。箭 $i,q$ 在限制上定义，不要求它们本身是实际箭。$C$ 在每个完备点的秩为 $P,T$ 两秩之和，因为实际三角在各一般方向短正合，取对应完备分式矩阵后亦然。具体地 $M_{X\to Z}$、$M_{Z\to Y}$ 在每支的秩分别为源和靶的全秩，由第 246 稿第 1 节，清去上述两块即得。故 $B$ 分式化后 (3) 中三项短正合。

## 2　有限可表理想的中间正合

对任意 $L\in\mathcal A^+$ 有
\[
     \Phi(T,L)\longrightarrow\Phi(C,L)\longrightarrow\Phi(P,L)
                                                                  \tag{4}
\]
中间正合。这是项目 2 [连接箭稿](../support/zo/StAR-tame-W-extension-2026-12-28.md)第 2 节的论证，重述以确定适用端点。先在实际三角、实际 $L=M_V$ 上作。经有限可表分解的中间箭可提升为 $a:Z\to V$ 在 $I$ 内。若它在 $X$ 处的限制复合为零，则该复合在 $J$。因 $X\to Z$ 在一般像上单，$J(Z,V)\to J(X,V)$ 满，按反向 $D$ 单性及 Serre 对偶。减去 $J$ 箭后，可令 $a$ 在 $X$ 上实际为零。遂经 $Y$ 分解，而 $Z\to Y$ 在一般像上满，故第二因子属 $I$。取直和项并删去第 1 节的分裂块，得 (4)。对偶列也中间正合，用 $\Phi$ 的完美配对换向即可。

因此 $L$ 若同 $P,T$ 双向 $\Phi$ 正交，也同 $C$ 双向 $\Phi$ 正交。先用 $L=P,T$，再用 $L=C$，即得
\[
                      \Phi(C,C)=0 .
\]
故 $C$ 没有非零可表项。这也说明在下文可以不先猜测实际中项 $Z$ 是否有正交直和项。

## 3　两向格指数

对定理中的 $L$ 置
\[
  t_L=\dim(B(P,L)\eta),\qquad s_L=\dim(\eta' B(L,T)).
\]
这些箭复合在 $\mathcal A^+$ 中计算。因为相应的 $\Phi$ 为零，$B$ 在这里就是全自然变换，故没有提升歧义。用内射性和对偶内射性测试 (3) 得
\[
\begin{array}{c}
 0\to B(T,L)\to B(C,L)\to B(P,L)\to k^{t_L}\to0,\\
 0\to B(L,P)\to B(L,C)\to B(L,T)\to k^{s_L}\to0 .
\end{array}                                                         \tag{5}
\]
左端单性因前一箭或后一箭经有限可表分解，其像在零 $\Phi$ 中。右端 $k^{t_L},k^{s_L}$ 只表示相应向量空间。

对每个完备点的分式短正合列 $0\to P_t\to C_t\to T_t\to0$ 选分裂，用 $P_t,T_t$ 的格直和作 $C_t$ 临时格。$L_t$ 用同一件格。完整矩阵的两行在这组基中均短正合。与 (5) 相减得
\[
\begin{split}
  \delta(C,L)-\delta(P,L)-\delta(T,L)&=t_L,\\
  \delta(L,C)-\delta(L,P)-\delta(L,T)&=s_L .
\end{split}
\]
格若不含相应箭格，就取相对指数，定义为完整格与公共小格之商维数减去箭格与公共小格之商维数。这一标准指标在短正合列可加，直接取足够小的整幂格即可。上述等式允许 $L$ 复用 $C,P,T$ 的同构类，此时每个变量中的格独立选择。换回旧格时左右改变的行列式指数相反，因此
\[
              \Delta(C,L)-\Delta(P,L)-\Delta(T,L)=t_L+s_L.           \tag{6}
\]
引入欧氏坐标 $\lambda(L)$，每个未配秩一项记一重数，每个二元对记一个差值，秩二项及可表项贡献零。由第 275 稿 (2) 及分式秩可加，
\[
       (\lambda(P)+\lambda(T)-\lambda(C),\lambda(L))=t_L+s_L .       \tag{7}
\]

## 4　平方和迫使中项平移固定

记 $u=\lambda(P)+\lambda(T)$，$v=\lambda(C)$。$P$ 处恒等给 $t_P\ge1$，$T$ 处恒等给 $s_T\ge1$，两项同构时两个估计同时成立。代入 $L=P,T,C$ 得
\[
       \|v\|^2=\|u\|^2-(t_P+s_P+t_T+s_T)-(t_C+s_C).                \tag{8}
\]
若 $P,T$ 为搭档，$\|u\|^2=0$，不可能。若互异不是搭档，$\|u\|^2=2$，中间括号至少二。若同构则依次为四和至少四。因此总有 $v=0$。第 278 稿给
\[
                            \tau C\simeq C.                          \tag{9}
\]
这里用到 $C$ 总秩二且没有可表项。它或为一件秩二项，或为一对搭档之和。未配项根本没有出现。

对任意指定的 $L$，$\Phi(\Omega C,L)=\Phi(L,\tau C)^*=0$ 及 $\Phi(L,\Sigma C)=\Phi(C,\tau L)^*=0$。故 (3) 的更长两段使
\[
           B(P,L)\eta=\Phi(\Omega T,L),\qquad
           \eta'B(L,T)=\Phi(L,\Sigma P) .
\]
具体地右侧前者接到 $\mathcal A^+(\Omega C,L)$ 后像在零理想，故由长正合列从左侧提升。后者同理。于是 $t_L=A(L,T),\ s_L=A(P,L)$，(7) 给出 (2)。

## 5　实际计数上的直接限制

对任何有限双向 $\Phi$ 零的清单，其中已配对秩一项构成的 $A$ 箭图每行和每列至多一，故为定向路或圈的并。若同一清单中出现了两件搭档，则它们与清单内任意项的两向 $A$ 都为零。后者因 $\tau$ 互换和双向 $\Phi$ 零直接成立。对一个有限可表测试 $L$，若它同整张清单双向 $\Phi$ 正交，那么其中每条 $T\to P$ 都迫使 $A(L,T)=A(P,L)=0$。也就是说只有路径两端的空位可接正交标号。秩二固定项同样不接这些标号。

取两套实际单模的可见限制分别使用本结论，正交标号对应的可表正是这样的测试。没有把两套同时并为一张 $\Phi$ 零表。与第 280 稿 (5) 对照，非周期端在每条有向圈上无需给正交单模预留首末位置。下一步尚需比较不同清单间的路径端点与正交标号。定理本身不使用迹商的普通模实现。

# 任意检测表下的有向指数，含交叉重数的换表公式

2026 年 12 月 29 日。用[第 300 稿](300-relative-translation.md)的检测表，可在全体正交分量上取直和。用[第 299](299-detecting-table.md)与[306](306-occupied-detection.md)稿，任一实际端均能给出这种表。此处先对限制项作一般计算，不假设其中每件都可单独实现。

对限制项 $L$ 取到 $\operatorname{add}\mathcal F$ 的左 $\Phi$ 逼近 $a_L:L\to C_L$，即只取经有限可表的箭，生成到表内各件的所有这类箭。写成逐点正合长列
\[
           L\xrightarrow{a_L}C_L\xrightarrow{f_L}X_L
                      \xrightarrow{p_L}Q_L=\Sigma L
                                \xrightarrow{\Sigma a_L}\Sigma C_L. \tag{1}
\]
按第 303 稿的对偶或第 282 稿补项消元取得，$X_L\in\mathcal Z$。具体而言，所有移位同时逼近，故 $\mathcal A^+(X_L,F)\to B(C_L,F)$ 在核上只可能有从 $Q_L$ 来的箭。若核中的箭还属 $\Phi$，由 $p_L$ 分式满知其提升也属 $\Phi$，故经 $\Sigma a_L$ 分解，原箭为零。用 Serre 对偶得另一向。此处可表源、靶亦可用 Yoneda 及其对偶。逐支分式短正合 $0\to C_L\to X_L\to Q_L\to0$。设
\[
 \begin{split}
         v(L)&=\lambda(C_L)-\lambda(X_L),\\
         e_{\mathcal F}(L,N)&=\dim_k
            \{p_N g a_L:g\in\mathcal A^+(C_L,X_N)\}.
 \end{split}
\]
第二式为 $\Phi(L,\Sigma N)$ 内的子空间。对于分解为若干项的 $L,N$，可逐项取 (1) 再直和，$v$ 及两个方向的 $e_{\mathcal F}$ 均可按实际重数相加。

**定理。** 对下列两种有序对成立式 (2)。一是 $\Phi(L,N)=0$，二是 $L=N=M_R$，$R$ 为稳定砖且其余箭全零，即 $H(R,R)=k$。
在每支先为 $C_L,Q_L$ 选分式格，用短正合列的分裂给 $X_L$ 选格，第二个变量亦然。$\delta$ 用相对指数，零秩的可表项取零。则
\[
 \boxed{\quad
    \delta(X_L-C_L,X_N-C_N)-\delta(Q_L,Q_N)
                   =e_{\mathcal F}(L,N)-\phi(L,N).\quad}            \tag{2}
\]
左边按双加性展开。若两种次序都满足条件，则
\[
 \boxed{\quad
  (v(L),v(N))=(\lambda(L),\lambda(N))+
      \phi(L,N)+\phi(N,L)-e_{\mathcal F}(L,N)-e_{\mathcal F}(N,L).
  \quad}                                                           \tag{3}
\]
$(\, ,\, )$ 为所有分支的配对重数差及未配项的欧氏积。以下核查没有删去交叉项或把 $\mathcal Z$ 内部当成 $\Phi$ 零。

## 1　第一变量的三项指数

暂略下标 $L$，以 $C',X',Q',a',f',p'$ 表示 $N$ 的数据。对任何 $M\in\mathcal Z$，
\[
   \delta(X,M)-\delta(C,M)-\delta(Q,M)
                     =\dim\{\alpha a:\alpha\in B(C,M)\}.           \tag{4}
\]
确实有正合列
\[
    0\to B(Q,M)\xrightarrow{p^*}B(X,M)
                      \xrightarrow{f^*} B(C,M)\to B(C,M)a\to0 .
\]
前接 $p$ 在分式上单，且 $\Phi(C,M)=0$，所以若在 $C$ 的复合模 $\Phi$ 为零，已经实际为零，可沿 $p$ 提升。最右项用 $\mathcal A^+$ 中的实际复合，因为 $B(C,M)$ 不损失任何箭。用分裂格比较余长即得。特别对 $M=C'$，右侧为 $\phi(L,C')$，对 $M=X'$ 记为 $t$。

## 2　第二变量的三项指数

将 $\mathcal A^+(Q,-)$ 用于第二列。记
\[
        s=\dim(\Sigma a')\mathcal A^+(Q,Q'),\qquad
        r=\dim p'_*\Phi(Q,X').
\]
则
\[
       \delta(Q,X')-\delta(Q,C')-\delta(Q,Q')
                             =s-\phi(Q,Q')+r.                      \tag{5}
\]
这是因为在取商前，$f'_*$ 的核为 $\Phi(Q,C')$ 中维数 $k_0$ 的子空间，$p'_*$ 的余核维数为 $s$。该核在 $\Phi$ 内由 $f'$ 分式单得出。取商前箭空间相对完整格的指数为 $\delta-\phi$，其中有限维核 $\Phi$ 计负号。故左边为
\[
            k_0+s+\phi(Q,X')-\phi(Q,C')-\phi(Q,Q').
\]
又 $f'_*\Phi(Q,C')=\ker\{p'_*:\Phi(Q,X')\to\Phi(Q,Q')\}$，因为 $f'$ 分式单，给出 (5)。这是有限格计算，可以在三项中同时取相容的小格短正合列后作有限维 Euler 和。若 $Q$ 可表，所有分式空间为零，式子仍是有限长正合列的维数公式。

若 $\phi(L,N)=0$，显然 $r=0$。若 $L=N=M_R$ 如定理第二种情况，$p'_*$ 的像是经 $X'$ 分解的可表自箭。$X'$ 没有可表直和项，所以不可能含非零标量，仍有 $r=0$。

## 3　扣去真正的复合空间

由长列 $s=\dim a'\mathcal A^+(L,N)$，所以
\[
          \phi(L,C')-s=\dim f'_*\Phi(L,C').
\]
这里 $f'_*$ 的核恰为 $a'\mathcal A^+(L,N)$，其自动在 $\Phi$ 内。左逼近性质给 $\Phi(L,C')=B(C,C')a$，因此 $f'_*\Phi(L,C')$ 全包含于第 1 节的 $B(C,X')a$。它恰是这个空间中被 $p'$ 杀掉的部分，因为任一经 $f'$ 提升的 $\Phi$ 箭，其提升仍在 $\Phi$ 内。故
\[
                    e_{\mathcal F}(L,N)=t-\phi(L,C')+s .
\]
将 (4) 对 $X',C'$ 相减再加 (5) 即证 (2)。两向相加，逐支的秩项消去，因 $\lambda(\Sigma L)$ 随所有配对置换并可能换号，内积不变，得 (3)。

## 4　正交性的传递及选择问题

在 $\Phi(L,N)=0$ 时还有 $\Phi(X_L,X_N)=0$。因 $\Phi(C_L,X_N)=0$，任一这样的箭经 $p_L$ 分解，提升仍在 $\Phi$ 内。其复合到 $Q_N$ 属于零空间 $\Phi(Q_L,Q_N)$，故该提升经 $f_N$ 分解，最终因 $\Phi(X_L,C_N)=0$ 而消失。对可表砖自身，所需的 $\Phi(X_L,X_L)=0$ 可直接由第 309 稿 (4) 核查。

可固定极小左逼近。若 $a_L$ 固定，在 (1) 中 $C_L/\operatorname{im}a_L$ 嵌入 $X_L$ 的内射包给一个直和项，其余直和项裂入 $Q_L$。当 $L$ 不可分解且 $a_L\ne0$ 时，非零补项会使 $p_L$ 裂满，矛盾。$a_L=0$ 时取 $C_L=0,\ X_L=\Sigma L$。故 $X_L$ 同构类由极小逼近决定。各移动的选择可通过整体搬运取得，$v$ 保持相应的有向作用。式 (2) 也表明对固定相容的分式格，复合维数由指标确定。

# 正交部分的函子箭空间是逐次评价后的一般像的完备化

2026 年 12 月 28 日。第 232 稿的选管 $\mathcal U$、$\mathcal W\ne0$ 及 $\mathcal V$。$X,Y$ 在 $\mathcal V$ 中，允许带 $\mathcal W$ 直和项。$D=H/I$，$d=\dim D$，$\epsilon(X,Y)=d(X,Y)-d(Y,\tau X)$。本稿先复核项目 2 的[限制稿](../support/zo/StAR-tame-W-restriction-2026-12-28.md)，再给出任意重数的完备化。

## 1　限制到有限生成子函子的两个维数

在反变 $\mathcal W$ 模中记 $P_R=H(-,R)|_{\mathcal W}$，$M_X=H(-,X)|_{\mathcal W}$，
\[
              B(L,M)=\operatorname{Nat}(L,M)/[P](L,M),
\]
其中只商去经有限份可表分解的箭。限制稿的内射性证明通过，见第 232 稿 §4。取任一有限生成 $N\subseteq M_X$，由 Yoneda 写成
\[
                   R\xrightarrow i X\xrightarrow f Z\to\Sigma R,
                   \qquad R\in\mathcal W,\qquad N=\operatorname{im} M_i .
\]
$Z\in\mathcal V$，否则它的 $\mathcal U$ 项到 $\Sigma R$ 为零，会裂入 $X$。$f$ 在全部一般方向可逆。则
\[
 \boxed{\begin{aligned}
  \dim B(N,M_Y)&=\epsilon(X-Z,Y),\\
  \dim\operatorname{im}\big[D(X,Y)\to B(N,M_Y)\big]
                &=d(X,Y)-d(Z,Y).
 \end{aligned}}                                                      \tag{1}
\]

第二式的核恰为 $D(Z,Y)f$。事实上若 $M_g|_N$ 经 $P_T$ 分解，首箭沿 $N\subseteq M_X$ 延拓，再由 Yoneda 及其对偶，所得复合来自一支 $g'$ 经 $T\in\mathcal W$ 分解的实际箭。于是 $M_{(g-g')i}=0$，$R\in\mathcal W$ 给 $(g-g')i=0$。故 $g-g'$ 经 $f$ 分解。反向清楚，且前接 $f$ 在 $D$ 上单。

第一式可直接数缺失部分。记 $j:\Omega Z\to R$。一支 $u:R\to Y$ 从 $P_R$ 降至 $N$ 的条件是 $M_{u j}=0$，即 $u j\in J(\Omega Z,Y)$，由第 232 稿。若 $u j=0$，恰是从实际 $X\to Y$ 来的部分。若 $N\to M_Y$ 经有限可表分解，则其 $u j=0$，理由与第二式相同。故超出第二式的维数为
\[
        \dim\ker\big[J(\Omega Z,Y)\to J(\Omega X,Y)\big]
                             =d(Y,\tau Z)-d(Y,\tau X).
\]
这里右边是对偶的余核维数，用到 $\tau f$ 一般可逆。得 (1)。此处即使不用第 232 稿的加强，因 $u j$ 已经经 $R$ 分解，限制稿原引理也足够。

限制 $B(M_X,M_Y)\to B(N,M_Y)$ 满，由内射性。其核为 $B(M_Z,M_Y)M_f$，因减去经可表分解的延拓后，可以先降至 $\operatorname{im}M_f$ 再延拓。前接 $M_f$ 在 $B$ 上单，验证如下。若 $v M_f$ 经可表分解，则等于 $M_g$，$g$ 经 $\mathcal W$ 分解。由 $gi=0$，有 $g=cf$。$c\in I$ 由一般可逆，故 $M_c$ 也经有限可表分解。$v-M_c$ 杀掉 $M_f$，故经 $\operatorname{im}(M_Z\to P_{\Sigma R})$ 分解，用 $M_Y$ 内射延拓。于是 $v$ 在 $B$ 上零。后接的对偶式使用逐点线性对偶和 Serre 对偶。

## 2　过滤范畴

各方向各选一条固定齐次管口。$T$ 是第 232 稿 §2 的同时评价，$q_Y^n:Y\to T^nY$ 是连续 $n$ 次评价箭的复合。令
\[
          A_n(X,Y)=D(X,T^nY),\qquad
          A_\infty(X,Y)=\varinjlim_{n\ge0}A_n(X,Y)
\]
过渡映射用后接下一步评价箭。因 $M_{q_Y^n}$ 可逆，第 232 稿给逐层单射
\[
               A_n(X,Y)\hookrightarrow B(M_X,M_Y),
          \qquad g\mapsto (M_{q_Y^n})^{-1} M_g .
\]
这些子空间递增。$A_n(X,Y)$ 后接 $A_m(Y,Z)$ 落在 $A_{n+m}(X,Z)$，由在第二支箭上完成 $n$ 次评价三角间的箭。于是 $A_\infty$ 构成一个过滤范畴。这里的下标 $\infty$ 只表示递增并。

由第 232 稿 §2 的消层证明，$d(T^n Y,\tau X)$ 最终为零。由第 180 稿的两变量差式，
\[
       \boxed{\quad \dim A_n(X,Y)
                =n\sum_i b_i(X)b_i(Y)+\epsilon(X,Y)\qquad(n\gg0).\quad}   \tag{2}
\]
若有一端在 $\mathcal W$，两边均零。这里在同一条齐次管重复评价，不依赖锥在一般参数下同构类恒定。

## 3　任意有限条件最终全满

**定理。** $A_\infty(X,Y)$ 在 $B(M_X,M_Y)$ 的逐点拓扑中稠密，且目标正是其分离完备化。具体地
\[
 \boxed{\qquad B(M_X,M_Y)\ \simeq\
      \varprojlim_{N\subset M_X,\ N\ \text{有限生成}} B(N,M_Y).\qquad} \tag{3}
\]
对每个固定 $N$，存在一个 $n$，使 $A_n(X,Y)$ 已满到对应的整份商。若 $N$ 由上文 $f:X\to Z$ 给出，核恰为 $A_n(Z,Y)f$，只须取
\[
                         d(T^nY,\tau X)=d(T^nY,\tau Z)=0 .
\]

证明。用 $M_{q_Y^n}$ 识别目标。按 (1) 第二式，实际箭所得像的维数为
\[
 d(X,T^nY)-d(Z,T^nY)=\epsilon(X-Z,T^nY)=\epsilon(X-Z,Y)
\]
只要两个反向量已经为零。最后一步因 $b(X)=b(Z)$。右边由 (1) 正好是目标维数。故逐批全满，并且每个更高层都满。

逐点拓扑是各有限维向量空间取离散拓扑的乘积拓扑所诱导的，先在自然变换上取，再作商。自然变换由闭线性方程确定，因而线性紧。这里可直接使用以下线性事实。任意一批只含有限多未知量的线性方程，若每个有限子系统可解，则全系统可解，因右端在行向量所张成空间上定义线性泛函，再延拓至自由空间即可。有限可表理想在本箭空间有限维，由 Yoneda 及其对偶知它是有限维 $H(X,Y)$ 一个子空间的像，故闭。商仍分离且线性紧。

每个 $\ker[B(M_X,M_Y)\to B(N,M_Y)]$ 正是在有限批生成箭上可与一支经有限可表分解的箭相合的类。由 §1 的延拓论证，这些核构成逐点商拓扑的零邻域基。其交为零。相容的有限商值给出闭仿射条件，任意有限批被同一有限生成子函子支配，故线性紧给全体的公共原像。这就证明 (3)。

## 4　对计数的意义

选定一个方向后，逐次评价所得常数项 $\epsilon(X,Y)$ 与全部有限限制商由同一过滤空间联系。具体地每个 $\mathcal W$ 中的纤维箭给出有限余维 $\epsilon(X-Z,Y)$，可由同一条固定管的足够高层同时实现。这不要求先挑出任何普通标号，也不要求周期项彼此有界。仅有完备化并不推出 $\epsilon$ 的总秩有限。下一步应判定有哪些互不重复的局部成分，以及实际标号在这些成分上占用多少长度。

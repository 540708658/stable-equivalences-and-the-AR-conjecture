# 标号之间负一次的同构和逐层 Euler 配对

2026 年 12 月 30 日。沿用第 174、175 篇。设 \(X,Y\) 取遍全部提升 \(\mathcal X\)，仍排除 \(U=0\) 及 \(E\) 的平移。\(V_X=D_k\operatorname{RHom}(X,E)\)。以下在指定范畴内的 \(\operatorname{Hom}\) 均为零次，记 \(\operatorname{hom}\) 为维数。

## 1. 两个同构

有自然的向量空间同构
\[
 \begin{split}
   \operatorname{Hom}(U_X,U_Y[-1])
         &\xrightarrow{\sim} \operatorname{Hom}(F_X,G_Y),\\
   \operatorname{Hom}(F_X,F_Y[-1])
         &\xrightarrow{\sim} \operatorname{Hom}(V_X,U_Y).             \tag{1}
 \end{split}
\]
它们均为连接箭。第一个满性由 174 (5) 及 175 (1) 的证明。为证单性，考虑 \(X\to Y[-1]\)。若 \(Y\not\simeq TX\)，由 Serre 对偶和 174 (2) 该箭为零。若 \(Y=TX\)，则 \(Y[-1]=\nu X\)。从任意 \(E[j]\) 到 \(X\) 的箭接上 \(X\to \nu X\) 后均为零，因与任意反向测试箭的 Serre 配对经过 \(X\to E[j]\to X\)，而该复合不可能非零。故 \(\operatorname{Hom}(X,Y[-1])\to\operatorname{Hom}(U_X,U_Y[-1])\) 为零。

第二式用
\[
 \operatorname{RHom}(V_X,U_Y)\to\operatorname{RHom}(X,Y)
    \to\operatorname{RHom}(F_X,F_Y)\to\operatorname{RHom}(V_X,U_Y)[1] . \tag{2}
\]
这是 174 (3) 用于靶 \(Y\)。经 \(E\) 的各移位直和分解的 \(X\to Y\) 全零，因为非零就会给出同构。另一方面，上述 \(X\to\nu X\) 再接任一 \(\nu X\to iB\) 均为零。用与 \(iB\to\nu X\) 的 Serre 配对，若非零则 \(\nu X\) 是 \(iB\) 的直和项，矛盾。这里 \(U_{\nu X}\ne0\)，因为 \(TX\in\mathcal X\)。取 \(iB=iF_Y[-1]\) 即得第二式。

## 2. 维数和支撑

写
\[
    v_{X,n}=\dim H^n(V_X)=a_{TX,n-2},\quad
    d_{X,n}=\deg B^F_{X,n},\qquad P_{X,n}=(p_{X,n,i})_{i=1}^b ,
\]
零丛的次数取零。由 175 (4)，在
\(\operatorname{Hom}(F_X,F_Y[-1])\) 中，从第 \(n\) 层到第 \(n-1\) 层的普通 Hom 的丛部分等于 Euler 数，从第 \(n\) 层到第 \(n-2\) 层的一次 Ext 的丛对丛部分为零。因此第二个同构给出
\[
 \begin{split}
  \sum_n v_{X,n}a_{Y,n-1}
  =\sum_n\big(&r_{X,n}(r_{Y,n-1}+d_{Y,n-1}+p_{Y,n-1})
                    -d_{X,n}r_{Y,n-1}\\
            &+p_{X,n}r_{Y,n-2}
                    +P_{X,n}^{\mathsf t}(P_{Y,n-1}+P_{Y,n-2})\big).
 \end{split}                                                         \tag{3}
\]
每个对象均只涉及有限多层，不取无穷交错和。

第一个同构还给出逐层限制。以 \(L_{X,n,i}\) 表示 \(F_X^n\) 在 \(D\otimes U_X^{n+1}\) 的第 \(i\) 个坐标内的像，维数 \(p_{X,n,i}+m_{X,n,i}\)。则对任意 \(X,Y,n\)，自然限制和投影的复合
\[
 \operatorname{Hom}_k(U_X^{n+1},U_Y^n)
       \longrightarrow
      \bigoplus_i\operatorname{Hom}_k(L_{X,n,i},U_Y^n/L_{Y,n-1,i})
                                                                    \tag{4}
\]
满射。事实上 174 (5) 的连接箭将 \(U_X\to U_Y[-1]\) 送到
\[
          F_X\to D\otimes U_X[1]\to D\otimes U_Y\to G_Y
\]
（允许整体符号）。这可从两个投影三角的自然性直接得到。也可用 \(iG_Y\to Y\to\nu E\otimes U_Y\) 的末箭。对 \(E\to\nu E\) 取对应于 \(1_E\) 的箭，其到 \(i\mathcal B\) 的核三角为 \(iD\to E\to\nu E\)，因为 \(i^!E=D\) 且 \(i^!\nu E=0\)。末箭因而经 \(iD[1]\)，所接 \(iD\otimes U_Y\to iG_Y\) 正是由 \(E\otimes U_Y\to Y\) 给出。取第 \(n\) 层的普通 Hom 分量即为 (4) 的限制。任意所指定的各点映射可从 \(F_X^n\) 经这些像映到 \(\operatorname{tor}G_Y^n\)，由遗传性给出 \(F_X\to G_Y\)，故所需满性成立。特别
\[
       \sum_i (p_{X,n,i}+m_{X,n,i})\,g_{Y,n,i}
                         \le a_{X,n}a_{Y,n-1}.                       \tag{5}
\]

## 3. 非空秩层强迫至少一个满点集

若 \(r_{X,n}>0\)，则 \(S_{n+3}, S_{n-2}\) 中至少有一个是全部 \(b\) 个点。否则在第一个集外取一点，由 175 (2) 得 \(p_{X,n}\ge a_{X,n}-r_{X,n}\)。在第二个集外取一点，对 \(TX,n-2\) 用同一式，得 \(p_{X,n+1}\ge a_{TX,n-2}-r_{X,n}\)。与 175 (5) 合并得 \(b r_{X,n}\le2r_{X,n}\)，矛盾。只要某一奇偶有一层秩非零，同一奇偶所有层均有某个提升给出非零秩。这里两点集分别对应反向、正向整周，不能都放在同一侧。

## 4. 截断配对

以 \(B_+(X,Y)=\sum_{j\ge0}(-1)^j\operatorname{hom}(X,Y[j])\)。由于 (1)，(2) 的长列在零次开始的部分给
\[
      B_+(X,Y)= B_+(F_X,F_Y)+B_+(V_X,U_Y)
                                  -\operatorname{hom}(V_X,U_Y).
\]
同理
\[
      B_+(X,Y)= B_+(F_X,G_Y)+B_+(U_X,U_Y)
                                  -\operatorname{hom}(F_X,G_Y).
\]
第一式可展开为
\[
 \begin{split}
 B_+(X,Y)={}&
    \sum_{n\le m}(-1)^{m-n}\chi(F_X^n,F_Y^m)
       +\sum_{n<m}(-1)^{m-n}v_{X,n}a_{Y,m-1}\\
 &+\sum_n\big(p_{X,n}r_{Y,n-1}
                          +P_{X,n}^{\mathsf t}P_{Y,n-1}\big).
 \end{split}
\]
末项是 \(m=n-1\) 处只计入一次 Ext，丛对丛的项由 175 (4) 消去。此处 \(\chi\) 是普通射影直线上的形式。两个截断配对之间的等式没有自行给出标号数。

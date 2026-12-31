# 变异时零伦秩与二周期模的变化

2026 年 12 月 13 日。设 \(A\) 是代数闭域上非半单交换局部有限维自入射代数，\(L=\dim A\)，\(\mathfrak m=J(A)\)。取完整 SMS \(\{U_1,\ldots,U_b\}\)，并假设 \(b>1\)。普通代表都去掉投射项。记 \(T_{n,i}\) 为 \(U_i\) 的极小完全投射分辨率第 \(n\) 项的顶，\(\Omega^n U_i\) 为第 \(n\) 个微分的像。对 \(x\in\mathfrak m\setminus\mathfrak m^2\) 取乘 \(x\) 的一个零伦，记顶上的算子为 \(H\)，其 \(T_{n-1,i}\to T_{n,i}\) 的秩为 \(p_{n,i}\)。令
\[
                \delta_i=\dim U_i-Lp_{0,i}.
\]
按[中心元与合冲轨道的检测 §11](稳定AR猜想-中心元与合冲轨道的检测.md) 及[一次零因子对与共同合冲的选择 §4](稳定AR猜想-一次零因子对与共同合冲的选择.md)，这些秩对非零一次方向及零伦的选择独立，并且 \(H^2=0\)，一次微分沿任一 \(\lambda\) 满足 \(\lambda(\bar x)=1\) 的系数 \(\partial\) 给出 \(\partial H+H\partial=1\)。这些结论本身不需要 \(\mathfrak m^4=0\)。这里使用本项目从完整 SMS 得到某个 Morita 型实现的归约。若一开始即有实际等价，也可以对其对端做相应的导出变异。

## 1. 一个扩张的整数等式

取 \(M,N\) 为原系统中不相交的两组成员的有限直和，允许各自有重数。对它们将 \(p_n,\delta\) 按直和相加。给定三角
\[
                 N\longrightarrow E\longrightarrow M
                     \xrightarrow{\eta} N[1]
\]
并假设 \(E\) 是另一组多项完整 SMS 的成员或这样的成员的直和。则
\[
                    \boxed{\quad \delta(E)=\delta(M)+\delta(N).\quad} \tag{1}
\]
虽然扩张的无投射项代表的维数可能发生整倍的 \(L\) 的修正，(1) 是整数等式。

**证明。** 记极小完全投射分辨率为 \(P_N,P_M\)。在直和分辨率上用
\[
       d_Q=\begin{pmatrix}d_N&f\\0&d_M\end{pmatrix}
\]
表示此扩张，\(f_n:P_{n,M}\to P_{n-1,N}\) 是 \(\eta\) 的链代表，符号取 \(d_N f+f d_M=0\)。取 \(M,N\) 的乘 \(x\) 的零伦 \(h_M,h_N\)。有一个上三角零伦
\[
        h_Q=\begin{pmatrix}h_N&z\\0&h_M\end{pmatrix}
           \qquad (d_Q h_Q+h_Q d_Q=x1_Q).
\]
事实上 \(f h_M+h_N f\) 是次数零的链映射，对应的稳定类在 \(\underline{\operatorname{Hom}}_A(M,N)=0\) 中。因此它是零伦的，取该零伦的负值为 \(z\)。

令 \(F_n:T_{n,M}\to T_{n-1,N}\) 为 \(f_n\) 模根基后的映射，\(q_n=\operatorname{rank}F_n\)。在 \(Q\) 中去掉可缩项时，第 \(n\) 个微分劈掉 \(q_n\) 个秩一恒等映射。因而
\[
    \dim\Omega^n E=\dim\Omega^n M+\dim\Omega^n N-L q_n .               \tag{2}
\]
这里右边去掉投射项前的可加性来自 \(P_N\to Q\to P_M\) 的逐项分裂正合列及三个复形的正合性。也可在每个微分上分别按自由直和项的数目计算 (2)。

在顶上，\(F\) 同时与 \(H,\partial\) 反对易。前者由上三角零伦取模根基，后者由 \(d_N f+f d_M=0\) 取一次项得到。因而 \(F\) 的核、像和余核在 \(H\) 下都是正合复形，\(\partial\) 给出收缩。将 \(Q\) 模根基后取同调，其第 \(n\) 项就是 \(E\) 的极小完全分辨率的顶，并有短正合列
\[
  0\longrightarrow T_{n,N}/\operatorname{im} F_{n+1}
   \longrightarrow T_{n,E}
   \longrightarrow \ker F_n\longrightarrow0 .
\]
\(h_Q\) 在此同调上的作用就是去掉可缩项后的零伦在顶上的作用，因为可以先嵌入极小直和项、施 \(h_Q\)、再投影。于是这些列与 \(H\) 相容。对正合复形的短正合列，各次微分的秩可加，因为核的相应序列正合。故
\[
 \begin{aligned}
      p_n(E)&=p_n(M)+p_n(N)
         -\operatorname{rank}(H_N|_{\operatorname{im}F_n})
         -\operatorname{rank}(H_N|_{\operatorname{im}F_{n-1}})\\
             &=p_n(M)+p_n(N)-q_n.                                    \tag{3}
 \end{aligned}
\]
最后用的是 \(\operatorname{im}F_n\) 位于 \(T_{n-1,N}\)，前一项为 \(\operatorname{im}F_{n-1}\)，这个像复形对 \(H_N\) 正合。(2)、(3) 在 \(n=0\) 相减即得 (1)。

## 2. 在一个无自扩张的成员处变异

设 \(\underline{\operatorname{Hom}}(U_v,U_v[1])=0\)。取
\[
   m_i=\dim\underline{\operatorname{Hom}}(U_i,U_v[1])\quad(i\ne v).
\]
考虑下列新组
\[
    U'_v=U_v[1],\qquad
    U_v^{m_i}\to U'_i\to U_i\xrightarrow{\eta_i} U_v^{m_i}[1]
                           \quad (i\ne v),
\]
其中 \(\eta_i\) 的坐标取一组基。由于 \(U_v\) 没有一次自扩张，其扩张闭包为 \(\operatorname{add}U_v\)，所取的映射在移位后是极小左逼近。此处用 [Dugas, Definition 4.1 后的 Remark 及 Theorem 4.2](https://arxiv.org/pdf/1207.7338)，将文中的左变异整体再悬移一次。条件 \(\nu(U_v[1])=U_v\) 在这里由对称性满足，文中 \(\nu\) 指 Serre 函子。故新组仍为完整 SMS。这个变异约定也与 [Koenig–Yang, Definition 7.5](https://arxiv.org/pdf/1203.5657) 对简单对象的左变异相符。

由 (1) 和合冲改变 \(\delta\) 的符号，有
\[
              \delta'_v=-\delta_v,\qquad
              \delta'_i=\delta_i+m_i\delta_v\quad (i\ne v).           \tag{4}
\]
若选的是没有箭指向 \(v\) 的标号，则其 \(\delta\) 不变。

## 3. 一次零因子对给出的同时限制

再设 \(A\) 满足[一次零因子对记录](稳定AR猜想-一次零因子对与共同合冲的选择.md) §§1–4 的假设，尤其 Hilbert 函数为 \((1,r,r,1)\)，(1) 所指的零因子对有无限多个。对前后两个系统同时避开有限个例外点，取该文的 \(X,X'\)。写
\[
   h_i=\dim\underline{\operatorname{Hom}}(X,U_i),\qquad
   h'_i=\dim\underline{\operatorname{Hom}}(X,U'_i).
\]
对于 \(i\ne v\)，令 \(r_i(X)\) 为
\[
   \underline{\operatorname{Hom}}(X,U_i)
      \xrightarrow{(\eta_i)_*}
   \underline{\operatorname{Hom}}(X,U_v[1])^{m_i}
\]
的秩，\(r_i(X')\) 同理。由于 \(X,X'\) 互为合冲且给出相同的稳定 Hom 维数，将 \(\underline{\operatorname{Hom}}(X,-)\) 作用于三角给出
\[
          h'_v=h_v,\qquad
          h'_i=h_i+m_i h_v-r_i(X)-r_i(X') .                           \tag{5}
\]
结合两次的 \(h_j\ge|\delta_j|\) 及 \(h_j\equiv\delta_j\bmod2\)，得到
\[
   \boxed{\quad 0\le r_i(X)+r_i(X')
        \le h_i+m_i h_v-|\delta_i+m_i\delta_v|,\qquad
        r_i(X)+r_i(X')\equiv0\pmod2 .\quad}                            \tag{6}
\]
例如当 \(\delta_i,\delta_v\) 同号且都达到相应绝对值上界时，每个 \(U_i\to U_v[1]\) 在两个二周期模的稳定 Hom 上都作用为零。若 \(h_v=0\)，这件事本来就由靶为零得出。

在一次零因子对记录 §8 的临界情形，取 \(u_{n+1,i}>0,\ v_{n,j}>0\)，且 \(U_j\) 无一次自扩张。以 \(j\) 为变异点，(18) 中的全部矩阵同时出现在 \(\eta_i\) 的坐标张成空间里。由于 \(v_{n,j}>0\)，这些矩阵在 \(U\) 上的共同核为零，所以 \(r_i(X),r_i(X')\) 都至少为 \(u_{n+1,i}\)。这里 (18) 中统一移位可能交换 \(X,X'\)，不改变这两个下界。因此
\[
            2u_{n+1,i}\le h_i+m_i h_j-|\delta_i+m_i\delta_j| .
\]
这排除了两个同号且同时达到上界的标号构成上述临界情形。还没有证明一定有这样的标号，或者沿有限次变异总能进入取等的情形。

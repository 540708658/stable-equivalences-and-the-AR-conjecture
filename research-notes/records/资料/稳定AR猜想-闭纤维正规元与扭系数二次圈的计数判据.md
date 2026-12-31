# 闭纤维正规元与扭系数二次圈的计数判据

2026 年 12 月 27 日。将[扭斜群代数篇](稳定AR猜想-扭斜群代数的对偶作用与正规元的正则列.md)所用的整正规关系降到闭纤维及一次乘法。依赖有限阶自同构的循环型（稳定AR猜想-一次中心乘法判据与有限阶自同构的循环型.md，包外引用）。本篇先给自入射结论。底域 \(k\) 代数闭。

## 1. 假设

有限阿贝尔群 \(H\) 的阶在 \(k\) 中可逆，\(H\) 作用于有限维 \(k\)-代数 \(A\)。取规范化二次余圈 \(\alpha:H\times H\to k^\times\)，记
\[
                 \beta(g,h)=\alpha(g,h)/\alpha(h,g).
\]
固定 \(s\in H\)。假设有正规化双线性映射 \(\mu:A\otimes_k A\to A\) 满足
\[
 \begin{split}
   a\mu(b,c)-\mu(ab,c)+\mu(a,bc)-\mu(a,b)s(c)&=0,\\
          \mu(h(a),h(b))&=\beta(h,s)h(\mu(a,b))\qquad(h\in H).
 \end{split}                                                           \tag{1}
\]
即系数是右侧按 \(s\) 扭转的正则双模。又设有有限多对 \(x_i,y_i\in J(A)\)，以及 \(g_i,h_i\in H\)，满足 \(g_i h_i=s\) 和
\[
 \begin{array}{ll}
       x_i a=g_i(a)x_i,\qquad &y_i a=h_i(a)y_i,\\
       h(x_i)=\beta(h,g_i)x_i,\qquad &h(y_i)=\beta(h,h_i)y_i
                        \quad(a\in A,\ h\in H),\\
       \sum_i x_i y_i=0,\qquad &\sum_i\mu(x_i,y_i)\in A^\times .
 \end{array}                                                           \tag{2}
\]
增加以下条件，称为本篇的权重条件。对所有 \(i,l\)，
\[
           g_l g_i^{-1}\text{ 在 } H/\langle g_i^2s^{-1}\rangle
                         \text{ 中的阶是奇数}.                           \tag{3}
\]
若 \(H\) 的阶为奇数，或第一列的 \(g_i\) 全相同，或只有一项，则 (3) 自动成立。特征二已经包含在第一种情形中。

## 2. 计数及群作用

设 \(A\) 自入射，\(\mathcal S\) 为 \(H\) 保持的完整 SMS。则 \(A\) 没有半单块，且
\[
                 |\mathcal S/H|=|\operatorname{Irr}(A)/H|.
\]
若 \(H\) 循环，还得到两者作为 \(H\)-集同构，特别有 \(|\mathcal S|=\ell(A)\)。[扭斜群代数篇 §1](稳定AR猜想-扭斜群代数的对偶作用与正规元的正则列.md)的另外两条充分条件也适用。若 \(H\) 逐个固定两组对象，仅轨道数已足够。

证明如下。写 \(\widehat A=A\oplus A\epsilon\)，乘法由
\[
        (a+b\epsilon)(c+e\epsilon)
         = ac+\big(\mu(a,c)+ae+b s(c)\big)\epsilon
\]
给出。式 (1) 保证结合律和 \(h(\epsilon)=\beta(h,s)\epsilon\) 给出的作用。取
\[
              \mathcal L=\widehat A\rtimes_\alpha H,\qquad
                     t=\epsilon u_s^{-1}.
\]
这里 \(u_g a=g(a)u_g,\ u_g u_h=\alpha(g,h)u_{gh}\)。由 \(\epsilon a=s(a)\epsilon,\ \epsilon^2=0\) 及 \(\beta\) 的公式，\(t\) 居中且平方为零。\(t\mathcal L\) 正是由 \(\epsilon\) 生成的理想，乘 \(t\) 从 \(\mathcal L/t\mathcal L\) 到这个理想为线性同构。故 \(\mathcal L\) 是 \(\Lambda=A\rtimes_\alpha H\) 的有限自由一阶形变。

在闭纤维中令
\[
           z_i=x_i u_{g_i}^{-1},\qquad
           w_i=\alpha(g_i,h_i)y_i u_{h_i}^{-1}.
\]
两者由 (2) 居中，在根基内。确实 \(J(\Lambda)=J(A)\Lambda\)，由幂零性及商上的平均分裂可知。用同一表达式在 \(\mathcal L\) 中提升。由于
\[
      g_i^{-1}(y_i)=\beta(g_i,h_i)^{-1}y_i,\qquad
      u_{g_i}^{-1}u_{h_i}^{-1}=\alpha(h_i,g_i)^{-1}u_s^{-1},
\]
有
\[
          \sum_i\tilde z_i\tilde w_i
                    =\left(\sum_i\mu(x_i,y_i)\right)t .                \tag{4}
\]
此处 \(x_i,y_i\) 不必在形变后仍满足正规性。

对每个 \(\chi\in\widehat H\)，令 \(u_h\mapsto\chi(h)u_h\)，固定 \(\widehat A\)。则 \(t,z_i,w_i\) 的权重分别为
\(\chi(s)^{-1},\chi(g_i)^{-1},\chi(h_i)^{-1}\)。若前篇 (3) 出现，取 \(\rho=\chi^j\)，便有
\(\rho(g_i^2s^{-1})=1,\ \rho(g_lg_i^{-1})=-1\)，在特征异于二时与 (3) 矛盾。因此有限阶自同构篇给出 \(\widehat H\) 的每个元素在 \(\Lambda\) 的单模及其所保持的任一完整 SMS 上相同的循环型。由 (4) 也知 \(\Lambda\) 无半单块，故 \(A\) 无半单块。取从 \(\mathcal S\) 诱导来的系统，逐条应用扭斜群代数篇 §§2–4 即得结论。这里用到的是每个元素的实际整数不动点数。

## 3. 一个循环群形式

设 \(\sigma\) 为阶在 \(k\) 中可逆的自同构，\(H=\langle\sigma\rangle\)，\(\alpha=1\)。取 \(\sigma\) 固定的 \(x,y\in J(A)\)，满足
\[
       x a=\sigma^i(a)x,\qquad y a=\sigma^j(a)y,\qquad xy=0 .
\]
若有 \(\sigma\)-等变的扭系数二次圈 \(\mu\)，右扭转为 \(\sigma^{i+j}\)，且 \(\mu(x,y)\) 可逆，则每个 \(\sigma\) 保持的完整 SMS 与单模是同构的循环群集合。例如可取 \(y=x^{n-1},\ x^n=0\)，其中 \(x\) 按 \(\sigma\) 正规。这时右扭转为 \(\sigma^n\)。

若 \(\sigma\) 在自同构群模单位连通分支的商中属于 Nakayama 自同构生成的子群，则每个完整 SMS 均被保持。理由是完整 SMS 在 Nakayama 函子下封闭，单位连通分支逐个固定其同构类，见半线性作用篇 §4（稳定AR猜想-矩阵阶闭纤维上的半线性作用与位置置换.md，包外引用）。于是普通 \(k\)-线性稳定等价也保持非投射单模数，由中心完全交篇 §5（稳定AR猜想-中心完全交扩张与一般纤维的固定单模.md，包外引用）的完整 SMS 归约即可。一般自同构只假设保持给定的系统时，不把结论推广到它未保持的系统。

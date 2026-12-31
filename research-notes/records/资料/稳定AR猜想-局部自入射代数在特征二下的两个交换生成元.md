# 特征二下在扩张代数中取两个交换的生成元

2026 年 12 月 15 日。项目内推导，待独立复核。取特征二的代数闭域 \(k\)，采用有限维右模。此处给出[伴随函子与连续扩张](稳定AR猜想-局部自入射代数到交换代数的伴随函子与连续扩张.md)的一个应用。以下 \(d\in k\) 任意，允许 \(d=0\)。

**定理。** 令 \(A\) 由
\[
      x^4=0,\qquad y^2=x^3,\qquad yx-xy=x^3+d x^2 y,\qquad
                            \sigma=x^3y
                                                                    \tag{1}
\]
以及任意有限个 \(w_i\) 给出，规定
\[
            w_i x=x w_i=w_i y=yw_i=0,\qquad w_iw_j=\delta_{ij}\sigma.
\]
则每个完整 SMS 都是 \(\{\Omega^j k_A\}\)。特别地，若局部自入射代数的 socle 商与此处相同，则普通稳定等价保持其非投射单模数。

原来八维的 (1) 是[截断多项式环上的 Ore 扩张 §6](稳定AR猜想-局部自入射代数在截断多项式环上的Ore扩张.md) 中 \(a=C=1,b=0,D=d\) 的情形。故 \(1,x,y,x^2,xy,x^3,x^2y,\sigma\) 给出一组基，加入 \(w_i\) 后仍由取 \(\sigma\) 系数得到 Frobenius 泛函。此处主要处理有额外生成元时的情形。

## 1. 同时含有两个代数的扩张

在 \(A\) 中写
\[
        L=x^2,\quad E=x^2 y,\quad s=x+d y,\quad K=Ls,\quad
                        \Delta=dL+d^4 E .
\]
\(L,x^3,E,K\) 都在中心，\(Kx=d\sigma,\ Ky=\sigma,\ Ks=0\)。定义
\[
 \begin{array}{lll}
 f(x)=x+d\Delta,&f(y)=y+\Delta,&f(w_i)=w_i,\\
 D(x)=L,&D(y)=0,&D(w_i)=0.
 \end{array}
\]
按 \(D(ab)=f(a)D(b)+D(a)b\) 延拓。\(f\) 保持 \(L,x^3,E,s,K,\sigma\)，且 \(f^2=1\)。\(D\) 消去 \(L,x^3,E,K,\sigma\)，并保持 (1) 的关系。例如 \(D(x^2)=d\Delta L=0,\ D(yx-xy)=\Delta L=0\)。涉及 \(w_i\) 的关系也保持。在生成元上 \(Df+fD=D^2=0\)，逐个用乘积公式即得在全代数上成立。故可取
\[
             H=A[t;f,D]/(t^2),\qquad t a=f(a)t+D(a).
\]
\(t^2\) 在 Ore 扩张中中心，\(H\) 在 \(A\) 的两侧均以 \(1,t\) 为基。

置
\[
                           X=x+d s t,\qquad Y=y+s t .
\]
有 \(s=X+dY,\ ts=st+L\)，故 \([s,Y]=K+sL=0\)，即 \(XY=YX\)。进一步
\[
 \begin{aligned}
   Y^2&=x^3+(dK+d^4\sigma)t,\\
   X^2&=L+dK+(d^3K+d^6\sigma)t,\\
   X^3&=x^3+d^2\sigma+(dK+d^4\sigma)t,\\
   X^4&=0,\qquad X^3Y=\sigma,\qquad X^2s=K,\\
   X^2Y&=E+d\sigma+(K+d^3\sigma)t.
 \end{aligned}                                                       \tag{2}
\]
首式中第一条混合项给 \([y,s]t+s\Delta t\)，平方项给 \(sLt\)，其中 \([y,s]=sL\)，二者抵消。第二式由 \(X=s+dY\) 得到。再右乘 \(x+d s t\) 或 \(y+s t\)，用 \(Kx=d\sigma,Ky=\sigma,Ks=0\) 即得余式。尤其 \(\Delta\) 中的 \(d^4E\) 项使 \(Y^2\) 和 \(X^3\) 的 \(t\) 系数相等。

令 \(R\) 为 \(X,Y,w_i\) 生成的交换子代数。由 (2)
\[
                  X^4=0,\qquad Y^2=X^3+d^2 X^3Y,\qquad
                  w_i w_j=\delta_{ij} X^3Y ,
\]
且 \(w_i\) 消去 \(X,Y\)。所以 \(\dim R\le \dim A\)。此外
\[
 \begin{aligned}
    ts&=(s+d^3K+d^6\sigma)t+X^2+dK,\\
    tY&=\big(Y+(d+1)(X^2+dK)+d^4(X^2Y+d\sigma)\big)t,\qquad
    t w_i=w_i t .
 \end{aligned}                                                       \tag{3}
\]
这由 \(ts=st+L,\ tY=Yt+(\Delta+L)t\) 和 (2) 得到。因 \(x=X+d s t,\ y=Y+s t\)，有 \(H=R+Rt\)。比较维数可知 \(\dim R=\dim A,\ H=R\oplus Rt\)，上述关系已完备。写 \(tr=g(r)t+\partial(r)\)，则 \(g\) 是自同态，模根基平方为恒等，故是自同构。因 \(t^2=0\)，还有 \(g\partial+\partial g=\partial^2=0\)。特别 \(1,t\) 在右侧也给出基。

在 \(R\) 中将 \(X\) 改为 \(X(1+d^2Y)\)，三次幂变为 \(Y^2\)，与 \(Y\) 的三次一次混合积仍为 \(\sigma\)。故未添 \(w_i\) 的部分为 \(k[U,Y]/(U^4,Y^2-U^3)\)，其 socle 商中 \(U^3,U^2Y\) 给出两个线性无关的 socle 元。由[伴随函子与连续扩张 §5](稳定AR猜想-局部自入射代数到交换代数的伴随函子与连续扩张.md)，添入任意多个 \(w_i\) 后的 \(R\) 均满足其中的交换端假设。

## 2. 伴随和第一次分裂

取
\[
 F=\operatorname{Res}_A\operatorname{Ind}_R,\qquad
 G=\operatorname{Res}_R\operatorname{Coind}_A ,
\]
诱导和余诱导均到 \(H\)，限制均从 \(H\) 出发。这里 \(F\) 左伴随于 \(G\)。余诱导的扭曲可直接计算。置 \(q(a+bt)=f^{-1}(b)\)，则 \(q\) 右 \(A\)-线性且 \(q(au)=f^{-1}(a)q(u)\)。故
\[
       M_{f^{-1}}\otimes_A H\longrightarrow\operatorname{Hom}_A(H_A,M),
       \qquad m\otimes h\longmapsto (u\mapsto m q(hu))
\]
为右 \(H\)-同构。按 \(u=1,t\) 取值即可看出它是双射。这里下标表示右作用的扭曲。故两个函子都正合、保投射，在稳定范畴中仍伴随。

在 \(H\) 中有
\[
              J(A)H=H J(A)=J(R)H=H J(R)
\]
及其各次幂的等式。确实两种换序公式分别保持相应的根基，生成元的两个方向的表达式给出中间等号。因此 \(Fk_R\cong k_A^2,\ Gk_A\cong k_R^2\)。

令 \(M\) 是 \(A\) 中一个 SMS 成员，取无投射项代表。在 \(C=A/(\sigma)\) 中，固定 \(w_i\)，对 \(x,y\) 各加任意二次根基中的元，均给出自同构。因为这些元中心，平方为零，三次字不变。该族连通，故由开轨道保持 \(M\) 的同构类，特别 \(M_f\cong M\)。于是
\[
                   GM\cong\operatorname{Res}_R I,\qquad
                              I=M\otimes_A H .
\]
限制 \(I\) 到 \(A\) 得到 \(0\to M\to I\to M_f\to0\)。按 \(1,t\) 写出后，非对角块是由 \(D(a)\) 给出的作用，它将根基滤过至少推进一层。以任一 \(M_f\cong M\) 比较两层，非对角块仍有此性质，故一阶表示迹为零。由[模 p 分次与一阶表示迹 §1](稳定AR猜想-局部自入射代数的模p分次与一阶表示迹.md) 的单性，扩张分裂，\(I|_A\cong M^2\)。

## 3. 再限制一次

令 \(\tau:H\to H\) 在 \(R\) 上为 \(g\)，且 \(\tau(t)=t\)。由 (3) 的换序关系及 \(g\partial=\partial g\) 可知这是自同构。对任意右 \(H\)-模 \(I\) 有正合列
\[
 0\longrightarrow I_\tau
   \xrightarrow{\,j\,} I|_R\otimes_R H
   \xrightarrow{\ \epsilon\ } I\longrightarrow0,\qquad
 j(v)=v\otimes t-vt\otimes1,\quad \epsilon(v\otimes h)=vh.           \tag{4}
\]
对 \(r\in R\) 有 \(j(v)r=j(vg(r))\)，且 \(j(v)t=j(vt)\)，由两份基向量即得正合性。

需要核对左端作为 \(A\)-模的同构类。\(I\) 被 \(\sigma H\) 消去。在 \(H/\sigma H\) 中，
\[
 \tau(s)=s+d^3K,\qquad
 \tau(y)=y+(d+1)L+d^4 E,\qquad \tau(x)=\tau(s)+d\tau(y).             \tag{5}
\]
事实上 \(y=Y+s t\)，用 (3) 计算 \(g(Y)+g(s)t\)。由 (2) 得 \(X^2+dK=L+d^3Kt,\ X^2Y=E+Kt\) 模 \(\sigma H\)。所以 \(Kt\) 的系数为 \((d+1)d^3+d^4+d^3=0\)。这就证明了 (5)，且 \(\tau\) 固定 \(w_i\)。因而 \(\tau\) 在商上将 \(C\) 保持在自身，并在 §2 所述连通族内。由第一次分裂知 \(I_\tau|_A\cong M^2\)。

最后把 (4) 限制到 \(A\)。取向量空间截面 \(v\mapsto v\otimes1\)，对 \(a\in A\) 写 \(a=r_0+r_1 t,\ r_0,r_1\in R\)。相对于 \(j\)，非对角块为 \(v\mapsto v r_1\)。由 \(x=X+d s t,\ y=Y+s t\) 可知对根基元总有 \(r_1\in J(R)\)，对单位则为零。故该块从 \(I\) 到 \(I_\tau\) 将根基滤过至少推进一层，这里用到了 (5) 和 §2 的根基等式。把两端分别分解为 \(M^2\)，每个矩阵块的一阶表示迹均为零。再用单性得 (4) 限制后分裂，故
\[
                                FGM\cong M^4 .
\]
由[伴随函子与连续扩张 §1](稳定AR猜想-局部自入射代数到交换代数的伴随函子与连续扩张.md) 得 \(M\cong\Omega^j k_A\)。最后一句仅就项数使用[相同 socle 商的传递](稳定AR猜想-有限weak-SMS与socle变形.md)。

**核算。** [特征二符号脚本](ar_local_two_generators_char2.py) 在 \(\mathbb F_2[d]\) 上以 \(d\) 为不定元，核算未添 \(w_i\) 时 \(H\) 的 \(16^3\) 个基元三元组及 (2)、(3)、(5) 中的换元等式。脚本只核对乘法，不验证 SMS 及伴随论证。

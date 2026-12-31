# 几乎 Golod 的 Gorenstein 代数与有限弱 SMS

2026 年 12 月 15 日。以下采用 [Briggs–Cameron–Letz–Pollitz, Definition 3.14](https://arxiv.org/abs/2310.08400) 的 Artin 情形定义。几乎 Golod 指 \(A/\operatorname{soc}A\) 是 Golod 环。文中所引版本为 arXiv:2310.08400v2，2025 年 2 月 26 日，另核过 [Forum of Mathematics, Sigma 13 (2025), e63](https://doi.org/10.1017/fms.2025.21) 的 Theorem 3.16。

**命题。** 设 \(k\) 是代数闭域，\(A\) 是有限维交换局部非半单自入射 \(k\)-代数。若 \(A/\operatorname{soc}A\) 是 Golod 环，则有限 weak SMS 与按包含极大的有限稳定正交砖族恰为 \(\{\Omega^n k\}\)。任何含轨道外标记的有限稳定正交砖族均可再添一个标记。没有非投射刚性稳定砖。因此普通稳定等价保持本端的非投射单模数一。自入射代数之间以 \(A\) 为一端的 Morita 型稳定等价去掉半单块并基本化后，经合冲移位由普通 Morita 等价诱导。

本篇用[标量扩张篇](稳定AR猜想-用Koszul复形的标量扩张消去收缩.md) §§2–6 的论证。先把那篇的充分条件改成对同一字的各项求和后的条件。这个改动也由项目“综合”独立提出。然后在 socle 商的 Koszul 复形上用 Golod 定理验证。最后给出同一计算的一个代数推论，不用它作上述命题的前提。

## 1. 自由代数上的一个有限计算

嵌入维数一的情形直接用单列模。以下取 \(r\ge2\)，沿用标量扩张篇的 \(K,E,V,\sigma,j,p,h\)，满足该篇 (1)。在 \(K\) 中把外幂次数 \(d\) 记成上同调次数 \(-d\)。给 \(V\) 取齐次基。对基元 \(a\) 记 \(d_a\) 为其外幂次数，引入次数 \(d_a+1\) 的不交换自由变量 \(t_a\)，在这些变量的自由结合代数与 \(K\) 之间用分次张量积。置
\[
          \beta=\sum_a a\otimes t_a,\qquad
          v=j\beta-h(v^2),\qquad R=v^2 .                              \tag{1}
\]
\(v\) 的常数项为零。式 (1) 按字长递归。对字 \(w=a_1\cdots a_l\) 令
\[
               d_w=\sum_{i=1}^l(d_{a_i}+1)-1 .
\]
则 \(v_w\) 的外幂次数为 \(d_w\)，\(R_w\) 为 \(d_w-1\)。所以只需算到 \(2l-2\le r\)。所需的条件是
\[
                \boxed{\quad p R_w\in k\sigma\quad\text{对所有字 }w.\quad} \tag{2}
\]
若另外给 \(\sigma\) 一个变量，\(v\) 只需添入 \(j\sigma\) 乘该变量。它的正外幂次数已经最高，与其余项的乘积都为零。

在 (2) 下有
\[
    \partial v+v^2=jp(v^2),\qquad p(v^2)=\beta^2,\qquad v\in\mathfrak m K\otimes k\langle t_a\rangle .  \tag{3}
\]
证明如下。令 \(\Gamma=\partial v+v^2\)，由 (1) 和同伦恒等式得
\[
          \Gamma=jp(v^2)+h(\Gamma v-v\Gamma).
\]
按字长归纳，\(jp(v^2)\) 只在最高外幂上，乘任何正外幂均为零，所以得到第一式。第二式的二次部分直接成立。更长的字中，分开后的两个因子至少一个来自 \(\operatorname{im}h\)，另一个来自 \(jE\) 或 \(\operatorname{im}h\)。由正交性，乘积在最高类上的投影为零，再用 (2) 即得第二式。最后一次字的系数本来就在根基中。若低次字已如此，\(\partial v_w\) 的系数在 \(\mathfrak m^2\) 中，因为 \(s\in\mathfrak m^2\)，这里 \(s\) 为 socle 生成元且 \(r\ge2\)。正外幂次数的元素如有非零常数部分，微分必有非零一次项，故 \(v_w\) 也在根基中。

## 2. 用块矩阵代换得到稳定砖的结论

令 \(T\) 为任意逐次有限维的双向分次空间。把每个 \(t_a\) 换成将 \(T\) 的下标降低 \(d_a+1\) 的任意矩阵，并允许 \(j\sigma\) 的项。得到 \(\alpha\) 及 \(v_\alpha\) 满足
\[
 v_\alpha=j\alpha-h(v_\alpha^2),\qquad
       p(v_\alpha^2)=\alpha^2\in k\sigma\otimes\operatorname{End}^\bullet T,
                \qquad v_\alpha\in\mathfrak m .                        \tag{4}
\]
这里 \(\alpha\) 表示包括可能的最高项在内的外乘矩阵。虽然 \(T\) 可以无界，所有代换只有有限字长。标量扩张篇 (4) 的矩阵正是这样的 \(v_\alpha\)，故不必再对递归中的每棵乘积树单独假设消失。尚须说明那篇 (7) 及 §6 的两次运用。

**映射复形。** 对已正规化的两个微分，记矩阵为 \(v_{\alpha'},v_\alpha\)。先设 \(y\) 是系数在 \(V\oplus k\sigma\) 的总次数一次矩阵。把
\[
                  \begin{pmatrix}\alpha'&y\\0&\alpha\end{pmatrix}
\]
代入 (4)。右上角 \(b\) 满足 \(b=jy-h(v_{\alpha'}b+bv_\alpha)\)，恰为标量扩张篇 (6) 中的 \(\widetilde j y\)。故 \(b\in\mathfrak m\)，且
\[
                  p(v_{\alpha'}b+bv_\alpha)=\alpha'y+y\alpha .
\]
一般次数 \(s\) 时移动源的次数即可。具体地，用次数 \(1-s\) 的常系数 \(K\)-线性同构 \(H\) 从移位后的源到原源，取 \(yH\) 及 \((-1)^{1-s}H^{-1}v_\alpha H\)。右乘 \(H\) 与系数上的 \(h\) 交换，左乘 \(H^{-1}\) 则引入 \((-1)^{1-s}\)，故源的递归式仍成立。代回便是 \(p(v_{\alpha'}b-(-1)^s b v_\alpha)=\alpha' y-(-1)^s y\alpha\)。可把源取为仅有零微分的秩一自由 \(K\)-模，得到单个复形上同样的结论。首项 \(X\) 的提升不变只用 \(h v_\alpha=h v_{\alpha'}=0\)。

因此标量扩张篇 §3 的所有结论仍成立。其中顶上为零的闭映射可同伦到 \(b=\widetilde j y\)，允许 \(y\) 有最高类分量。其系数仍在根基。该篇 §§4–5 的递推和滤过只用到这些结论以及 (4)，故也成立。

**两个映射的复合。** 只需证明标量扩张篇 §6 的引理在 \(b,c\) 都为次数一时成立，因为该篇 (16) 只用这个次数。照原证明换到 \(B_0=\widetilde j y,\ C_0=\widetilde j z\)，它们的复合 \(w=B_0 C_0\) 是圈。改在 (4) 中代入
\[
                        \begin{pmatrix}
                            \alpha_1&y&0\\
                            0&\alpha_2&z\\
                            0&0&\alpha_3
                        \end{pmatrix},
\]
其中依次用原文的 \(Z,T_Q,T_P\)。设 \(R_{13}(u)=v_{\alpha_1}u-(-1)^{|u|}uv_{\alpha_3}\)。第 \(13\) 块 \(l\) 满足
\[
        l=-h(w+R_{13}l)=-\widetilde h w,\qquad
                              p(w+R_{13}l)=yz\in k\sigma\otimes\operatorname{Hom}^\bullet(T_P,Z).
\]
且 \(l\) 的所有系数在根基中。这里 \(|l|=1\)，所以 \(R_{13}l\) 确实为两个乘积之和。原文 (15) 的附加项消去 \(l\)，故 \(p(w-D\widetilde h w)\) 只在最高项。原文末箭的满性再补一个顶上为零的原像，即得所需引理。取三角块矩阵只要求给定的三个对角微分平方为零，整张矩阵无需给出微分。

这就说明 (2) 已足以推出标量扩张篇第 1 节的全部结论。

## 3. 用 Golod 商验证 (2)

记 \(\bar A=A/(s)\)，\(\bar K=K/(s)K\)，约化用波浪号表示。由于 \(s\in\mathfrak m^2\)，\(\bar K\) 仍是对极小生成组的 Koszul 复形。自然映射
\[
                   H_i(K)\longrightarrow H_i(\bar K)
\]
在 \(i<r\) 时单射。在短正合列的同调正合列中，核由 \(sK_i\) 给出。而 \(sK_i\) 与 \(jH_{r-i}(K)\) 全正交，因为正次圈在根基中。因此这些圈在 \(K\) 中的类为零。

用 [Gupta, *Ascent and descent of the Golod property along algebra retracts*, Definition 2.12、Lemma 2.13](https://arxiv.org/pdf/1511.09292) 的 Golod 判据，核过 arXiv:1511.09292v2，2017 年 8 月 6 日。这里用到的形式是，若 \(\bar A\) Golod，则在 \(\bar K\) 上对任意正次齐次同调类的有序列，任一已满足所有真子段等式的 Massey 定义系统，都可以补上全段。对长度二这即正次乘积为零。记号上，若 \(b_w\) 的外幂次数为 \(d_w\)，真子段等式为
\[
                \partial b_w=\sum_{w=uv}(-1)^{d_u+1}b_u b_v,         \tag{5}
\]
求和总在两边非空的连续分段上进行。

对 (1) 中所有长度 \(l\ge2\) 的字逐次证明 (2)。假设更短的字已经成立。由 \(\Gamma=jp(v^2)+h(\Gamma v-v\Gamma)\)，低阶曲率只在最高类上。故 \(R_w\) 为圈，因为 \(\partial(v^2)=\Gamma v-v\Gamma\)，右边在本字仅涉及更短的曲率及正外幂。对每个长度小于 \(l\) 的非空子段 \(u\) 有
\[
           \partial\widetilde v_u=-\widetilde R_u .
\]
这一步用了 \(jpR_u\) 在 socle 上，约化后为零，并没有要求原复形的 \(R_u\) 为边界。

张量积给出 \(R_w=\sum_{w=uv}(-1)^{(d_u+1)d_v}v_u v_v\)。令
\[
     \varepsilon(w)=l-1+\sum_{i<j}(d_{a_i}+1)(d_{a_j}+1),\qquad
                      b_w=(-1)^{\varepsilon(w)}\widetilde v_w .
\]
由
\[
         \varepsilon(w)-\varepsilon(u)-\varepsilon(v)
                             =1+(d_u+1)(d_v+1)
\]
可知真子段的 \(b_u\) 正好满足 (5)。一次字对应正次同调类。由 Golod 判据，全段右边为边界，即 \(\widetilde R_w\) 为边界。若 \(d_w-1<r\)，由前述单性，\(R_w\) 在 \(K\) 中已为边界。若 \(d_w-1=r\)，其类只能在 \(k\sigma\)。大于 \(r\) 时自动为零。归纳完成。由第 2 节得到命题。

## 4. 一个独立推论，Koszul 复形的形式性

这里的结论是结合 dg \(k\)-代数的形式性。只要 (2) 成立，就能构造拟同构
\[
                            K\ \longleftarrow\ \mathcal D\
                                      \longrightarrow\ E               \tag{6}
\]
且 \(V^2\subseteq k\sigma\)。就 (6) 而言，第 1、3 节只需 \(A\) 为域 \(k\) 上的有限维交换局部 Gorenstein 代数，剩余域为 \(k\)，\(r\ge2\)。不必假设 \(k\) 代数闭。文献 [Briggs–Cameron–Letz–Pollitz, Theorem 3.16](https://doi.org/10.1017/fms.2025.21) 对几乎 Golod Gorenstein 推出相应形式性时要求含特征零域且 codepth 为奇数。下面在上述有限维代数的范围内直接构造 (6)。未把它扩大到一般局部环，也没有据此声称存在严格循环的极小自由分辨率。

恢复同调下标。取 \(\mathcal D\) 为自由结合含幺分次代数，其生成元是正次同调基元的非空字 \([a_1|\cdots|a_l]\)，这里允许 \(\sigma\)，按每个位置线性延拓，次数为 \(d_w\)。写 \(s_i=\sum_{j\le i}(d_{a_j}+1)\)。以下式定义微分，再按带号导子延拓
\[
 \begin{split}
 \partial_{\mathcal D}[a_1|\cdots|a_l]
   ={}&\sum_{i=1}^{l-1}(-1)^{s_i}
       [a_1|\cdots|a_i]\,[a_{i+1}|\cdots|a_l]\\
      &+\sum_{i=1}^{l-1}(-1)^{s_i-1}
       [a_1|\cdots|a_i a_{i+1}|\cdots|a_l].
 \end{split}                                                         \tag{7}
\]
第二行把两项在 \(E\) 中相乘后当作一个位置。两次切开、两次合并、先切开再合并和反过来的各对项分别相消。具体地，对 \(i<j\)，两次切开的指数为 \(s_i+s_j\) 和 \(s_i+s_j-1\)，两次合并为 \(s_i+s_j-3\) 和 \(s_i+s_j-2\)。相邻合并用结合律。若在 \(i\) 合并、\(j\) 切开，先合并及先切开的指数在 \(i<j\) 时分别是 \(s_i+s_j-2,s_i+s_j-1\)，在 \(i>j\) 时分别是 \(s_i+s_j-1,s_i+s_j-2\)。同一间隙不可能既切开又合并。因此平方为零。

到 \(E\) 的映射送长度一的字到原基元，其他生成元到零。它是链映射，因为两项在长度二时相消。到 \(K\) 的映射送字到 \((-1)^{\varepsilon(w)} v_w\)，这里 \(v_\sigma=j\sigma\)，长度至少二且含 \(\sigma\) 的字送到零。由 (3) 及上节的符号计算，(7) 的第一行正给出 \(-R_w\) 乘 \((-1)^{\varepsilon(w)}\)。长度二时第二行的符号为 \((-1)^{d_{a_1}}\)，恰是 \(jpR_w\) 经同一换号所得。其余长度中合并后不是零就是得到含 \(\sigma\) 的长字，第二行在 \(K\) 中的像为零。故这也是链映射。

为验证拟同构，按全部生成元中的字母总数递增滤过 \(\mathcal D\)。相邻商只留切开微分。对固定的 \(l\) 个字母，基由 \(l-1\) 个间隙中已切开的子集给出。微分将每个未切开的间隙添入，系数为正负一。当 \(l\ge2\) 时，在第一个间隙已切开的基元上按相反映射撤去这次切开，并取切开时的同一个符号，在其余基元上取零，给出收缩同伦。交叉项由两次切开的反对易性抵消。故同调只剩单位及单字母。每个元素为有限和，也可直接逐层取并。两支箭在这些类上都给出原来的同调基，(6) 成立。

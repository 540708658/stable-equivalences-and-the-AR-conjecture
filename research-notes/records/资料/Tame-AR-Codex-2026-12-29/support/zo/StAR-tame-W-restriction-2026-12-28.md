# 在遗漏部分上精确计算每支连接箭的贡献

项目 2，2026 年 12 月 28 日。独立研究证明，待复核。沿用[选管稿](StAR-tame-orthogonal-tubes-2026-12-28.md)及[核平方稿](StAR-tame-invisible-factor-2026-12-28.md)。在代数闭域上基本连通表示无限的 tame 自入射代数的稳定范畴 $\mathcal T$ 内工作，$H$ 为稳定 Hom，$h=\dim_k H$，$\mathbb S=\Sigma\tau$。用一批满足选管稿 §1 的非空补全选管 $\mathcal U$，$\mathcal V$ 为无选管项的对象，$\mathcal W=\mathcal U^\perp={}^\perp\mathcal U$。若有非周期对象，取全部 (B) 管时 $\mathcal W$ 恰由全部非 (B) 管组成，这个辨别用 tame 第 142、171 稿，下面的计算本身不需要这个辨别。

## 1　限制函子与商

在 $\mathcal V$ 中 $I$ 是全部所选一般求值的共同核，$D=H/I$，$J(X,Y)=I(Y,\mathbb S X)^\perp$。只调用前两稿已证的
\[
 J=[\mathcal U],\qquad I=J+[\mathcal W],\qquad
   J=\{a\in I:H(\mathcal W,a)=0\}.                                \tag{1}
\]
最后一式也由 $[\mathcal W]^\perp$ 是 $\mathcal W$ 的求值核以及 $J^\perp=I$ 得到。记 $d=\dim D$，$\epsilon(X,Y)=d(X,Y)-d(Y,\tau X)$。有选管项时按选管稿 (2) 扩充。

在所有右 $\mathcal W$ 模即加性反变函子上工作。写
\[
 M_X=H(-,X)|_{\mathcal W}, \qquad P_R=M_R\quad(R\in\mathcal W),
 \qquad
 B(N,M)=\operatorname{Nat}(N,M)/[P](N,M).
\]
$[P]$ 只模去经过**有限**个可表函子的复合之和。没有预设 $M_X$ 有限生成。$M_X$ 是内射函子。确实 $M_X$ 为左函子 $H(\mathbb S^{-1}X,-)|_{\mathcal W}$ 的逐点对偶，后者是平坦的。直接看左函子为可表的滤过余极限，指标是箭 $\mathbb S^{-1}X\to R$。两支箭由直和支配，对平行比较箭取差的弱核即可等化，因为 $\mathcal W$ 厚。该表示由逐点 Yoneda 得出。平坦函子的对偶内射由张量配对得出。尤其
\[
 \operatorname{Nat}(M_X,P_R)=H(X,R),\qquad
 \operatorname{Nat}(P_R,M_Z)=H(R,Z)
\]
分别用 Serre 对偶和 Yoneda。因此 $[P](M_X,M_Z)$ 正是 $[\mathcal W](X,Z)$ 的限制像，维数为 $\dim I(X,Z)/J(X,Z)$，最后一句对 $X,Z\in\mathcal V$ 使用 (1)。

## 2　精确公式

给定三角
\[
       R\xrightarrow i X\xrightarrow f Y\to\Sigma R,\qquad
       R\in\mathcal W,\quad X,Y\in\mathcal V ,
       \qquad N=\operatorname{im} M_i=\ker M_f\subset M_X .
\]
对每个 $Z$ 有短正合列和维数公式
\[
 \begin{split}
 0\to B(M_Y,M_Z)\xrightarrow{\circ M_f}
      B(M_X,M_Z)\longrightarrow B(N,M_Z)\to0,\\
 \boxed{\quad \epsilon(X-Y,Z)=\dim B(N,M_Z).\quad}                   \tag{2}
 \end{split}
\]
右端有限维，前两项允许无穷维。特别，数值行只看 $N$ 在这个函子范畴的同构类，允许改变 $R,i,X$。不要求 $\mathcal W$ 的管之间正交。

**短正合列。** 右端满射由 $M_Z$ 内射。若 $u:M_X\to M_Z$ 限制到 $N$ 后经 $P_T$ 分解，用 $P_T$ 内射将首因子延到 $M_X$，减掉后得到经 $\operatorname{im}M_f$ 的箭，延到 $M_Y$ 即得中间正合。再设 $v:M_Y\to M_Z$ 满足 $v M_f$ 经 $P_T$ 分解。可设 $Z\in\mathcal V$，因选管项的限制为零。由 §1，此复合是某支过 $\mathcal W$ 的 $a:X\to Z$ 的限制。$M_{ai}=0$，$R\in\mathcal W$ 给出 $ai=0$，故 $a=cf$。$f$ 在所有一般方向上可逆，因而 $c\in I$。由 (1)，$M_c$ 经有限可表分解。$v-M_c$ 杀掉 $M_f$，故经 $\operatorname{im}(M_Y\to P_{\Sigma R})$ 分解，再用 $M_Z$ 内射，即得 $v\in[P]$。

**维数。** 先设 $Z\in\mathcal V$。记 $j:\Omega Y\to R$ 为三角的前一支箭，置 $L=H(R,Z)$。由 Yoneda，
\[
 \operatorname{Nat}(N,M_Z)
   =\{u\in L:M_{uj}=0\}
   =\{u\in L:uj\in J(\Omega Y,Z)\}.
\]
第二步用 $uj$ 经过 $\mathcal W$ 及 (1)。经有限可表的子空间恰为 $I(X,Z)i$，因为 $N\to P_T$ 可延到 $M_X$，再用 §1 和 $Ji=0$。于是
\[
 \dim B(N,M_Z)
  =\dim\big(H(X,Z)i/I(X,Z)i\big)
     +\dim\big(J(\Omega Y,Z)\cap L j\big).                           \tag{3}
\]
第一项是 $d(X,Z)-d(Y,Z)$，因 $H(X,Z)\to L$ 的核是 $H(Y,Z)f$ 且前接 $f$ 在 $D$ 中单。第二项是 $J(\Omega Y,Z)\to J(\Omega X,Z)$ 的核维数，对偶为 $D(Z,\tau X)\to D(Z,\tau Y)$ 的余核维数，即 $d(Z,\tau Y)-d(Z,\tau X)$。这里用 $\mathbb S\Omega=\tau$ 和 $\tau f$ 一般可逆。相加得 (2)。若 $Z\in\mathcal U$，由双向正交，$M_Z=0$ 且 $H(Y,Z)\to H(X,Z)$ 同构，左边也为零。

## 3　直接后果

1. 每个有限生成子函子 $N\subset M_X$ 都能用上述构造处理。取有限可表满射 $P_R\to N$，复合到 $M_X$ 后由 Yoneda 得 $i$。若 $X\in\mathcal V$，其锥 $Y$ 无选管项，因为 $Y\to\Sigma R$ 在任何此种项上为零，这样的项将分裂到 $X$ 中。记数值行 $s_N(Z)=\dim B(N,M_Z)$。若 $N\subset N'\subset M_X$ 都有限生成，则 $N'/N\subset M_Y$ 有限生成，且
\[
                      s_{N'}=s_N+s_{N'/N}.                         \tag{4}
\]
为证，第二次对 $N'/N$ 作三角 $Y\to Y'$，复合 $X\to Y'$ 的纤维仍在 $\mathcal W$，限制核就是 $N'$，对 (2) 作差。无须假设所有有限生成子函子对交封闭。

2. 若 $X$ 无 $\mathcal W$ 项，非零 $N\subset M_X$ 必有 $s_N(X)>0$。否则 (3) 的首项为零，存在 $c:Y\to X$ 使 $1_X-cf\in I(X,X)$。$I$ 在此端环中属于根基，故 $f$ 分裂单，与 $i\ne0$ 矛盾。此处先去掉 $X$ 的选管部分。因而限制上的非零有限生成子函子不能把其包含映射经有限可表分解。特别这类 $N$ 不会有限表示，因 $M_X$ 平坦，任何有限表示源到它的箭都经有限可表分解。

3. 两个可见对象间 $f$ 的纤维在 $\mathcal W$ 时，$M_f$ 在商 $B$ 内前接和后接均单，余维分别为 $\epsilon(X-Y,Z)$ 和 $\epsilon(Z,Y-X)$。后接结果用对偶三角和 Serre，或取 $\mathbb S^{-1}$ 后对偶左模。因而对固定 $X$ 的任意有限生成 $N\subset M_X$，$s_N(Z)$ 只计算限制类别中**两端无限维箭空间之间的有限余维**，不把所有 $\mathcal W$ 项各计一次。

4. [补标号稿](StAR-tame-fill-2026-12-28.md)的 $0\to R_T\to X_T\to S(T)\to0$ 给 $N_T\subset M_{X_T}$，所以 $s_{N_T}(X_T)=1$，$s_{N_T}(Z)=0$ 对全部保留标号，且 $s_{N_T}(X_{T'})=0$ 对首次后出现的 $T'$。这证明 (2) 的空间实际记录了漏项的独立贡献。它也提醒，单用保留标号作靶会令整批非零行同时取零。

此计算在同一个已知端进行。实际普通加性稳定等价可用来搬运对象和 (2) 左端的整数值。若需直接在另一端应用 (1)，则 $\mathcal V$ 内的 $I$ 是所有选管对象的求值核，$J$ 是经选管分解的箭，故 (1) 也是加性结论。整个论证未给商 $B$ 的独立计数上界，未推出两套系统的总数相等。

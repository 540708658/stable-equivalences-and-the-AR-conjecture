# 二点商的三次扩张公式及直接计算

2026-12-16。沿用 [两点间箭数的缩减](LOCAL-92db05efaf.md) 及 [角的低次正合列](LOCAL-42b8c81332.md)。以下是从小例子的直接计算得到并重新推导的公式。

设 $C,T,V=\mathbb S^{-1}T$ 如前，$\nu T\cong T$。取 $H'=H_C(V,V)^{\mathrm{op}}$ 中含幺、在指定的 Nakayama 作用下稳定的代数生成子空间 $U$，$r=\dim U$。取缩小后的自入射代数 $S=S_U$，原角 $eSe=C$，两点商
\[
 D_U=S/SeS=\begin{pmatrix} k&0\\ U&k\end{pmatrix}.
\]
对于 $C$-模 $Z$，写 $Q_Z=j_*Z/cZ$，即两个点取 $H_C(V,Z)$、中间箭用预合成的表示。

**公式。** 对 $X$ 任意、$Y\in\operatorname{add}T$，有
\[
\begin{aligned}
 \operatorname{Ext}^3_S(cX,cY)
       &\cong\operatorname{Ext}^1_{D_U}(Q_{\Omega_C X},Q_Y),\\
 \dim\operatorname{Ext}^3_S(cX,cY)
       &=\dim\operatorname{Ext}^1_C(X,Y)\\
       &\quad +(r-2)\dim\operatorname{Ext}^1_C(X,T)\,\dim H_C(Y,T).
\end{aligned}                                                   \tag{1}
\]
特别地 $r=2$ 时原来的一次扩张维数恰好重新出现在三次，$r>2$ 时比原数多出一个外积。当 $r=1$ 时 $H'=k$，右侧为零。

## 1. 新点支撑的扩张

写 $j_!Z=Se\otimes_C Z$。先证若 $M$ 是由首点 $g_1$ 生成的 $D_U$-模，$Z=\Sigma_C Y$，则
\[
              \operatorname{Ext}^1_S(M,j_! Z)
                  \cong\operatorname{Ext}^1_{D_U}(M,Q_Y).        \tag{2}
\]
有正合列 $0\to Q_Y\to j_! Z\to cZ\to0$。为避免在两个新点上分别选择不相容的向量空间同构，可将 $0\to Y\to I_Y\to Z\to0$ 诱导。$j_!I_Y=cI_Y$，上一步的像为 $cY$，故 $j_!Z=cI_Y/cY$。而 $j_*Y$ 是 $cI_Y\to cZ$ 的核，故所需核为 $j_*Y/cY$。

因为 $\operatorname{Hom}_S(M,cZ)=0$，且两个被 $e$ 杀掉的模之间的一次扩张仍被 $e$ 杀掉，(2) 右边自然嵌入左边。只需说明到 $\operatorname{Ext}^1_S(M,cZ)$ 的映射为零。

取投射覆盖 $P=(Sg_1)^a\to M$，核为 $K$。给定 $b:K\to j_!Z$。限制到原角得 $b_0:V^a\to Z$，因为 $eK=eP$。下证 $b_0$ 经 $C$-投射模分解。

考察由 $eK$ 生成的子模。图
\[
\begin{array}{ccc}
 Se\otimes_C V^a &\longrightarrow & K\\
 \big\downarrow{1\otimes b_0} &&\big\downarrow b\\
 Se\otimes_C Z & = &j_!Z
\end{array}
\]
交换。在第二个新增点，首行是在 $V^\vee\otimes_C V^a$ 上作乘法，核为 $H_C(\Sigma V,V^a)$。这里用到构造的方向。$g_2 Sg_1$ 是原来普通自同态空间中稳定类落在 $U$ 的原像，经过 $e$ 的部分恰是投射因子化的箭，作用在 $V$ 上忠实。取正交商只缩小反向块，未改变这一核。

故 $H_C(\Sigma V,b_0)$ 是零映射。由 Serre 对偶，预合成
\[
                 H_C(Z,\nu V)\longrightarrow H_C(V^a,\nu V)
\]
为零。因 $Y\in\operatorname{add}T$，有 $Z=\Sigma Y\in\operatorname{add}\nu V$，所以 $b_0$ 稳定为零。

最后，若 $b_0$ 经旧投射 $P_0$ 分解，则 $K\to cZ$ 经 $cP_0$ 分解。第一支用 $cP_0=j_*P_0$ 的伴随，第二支用 $c$，复合到 $j_* Z$ 后由限制的唯一性知是原箭。因 $cP_0$ 内射，可沿 $K\to P$ 延拓。故所给扩张在 $\operatorname{Ext}^1_S(M,cZ)$ 中为零，(2) 得证。

## 2. 维数移位与表示的 Euler 型

由 $0\to c\Omega_C X\to\Omega_S cX\to Q_{\Omega_C X}\to0$ 和以 $cY$ 为第二变量的前两阶消失，有
\[
 \operatorname{Ext}^3_S(cX,cY)
   \cong \operatorname{Ext}^2_S(Q_{\Omega_C X},cY)
   \cong \operatorname{Ext}^1_S(Q_{\Omega_C X},j_!\Sigma_C Y).
\]
单位箭的作用为恒等，所以 $Q_{\Omega_C X}$ 由首点生成，适用 (2)。这给出 (1) 第一式。两个表示的维数向量分别为 $(a,a),(b,b)$，其中
\[
 a=\dim H_C(V,\Omega_C X)=\dim\operatorname{Ext}^1_C(X,T),
 \qquad b=\dim H_C(V,Y)=\dim H_C(Y,T).
\]
$r$ 支平行箭的路径代数上，Hom 与一次 Ext 的维数差为 $(2-r)ab$，这由按两点和箭写出的标准投射展示直接得到。前一份笔记已证明两表示之间的 Hom 恰为 $\operatorname{Ext}^1_C(X,Y)$。代入即得第二式。取 $U=H'$ 时还原前文递推的 $d=2$ 情形。

若 $T$ 就是全部不同单模之和，且所选 Nakayama 作用在它们上面逐点固定，则 $H'=k^n$。当 $n\ge2$ 时可取 $U$ 由单位及互异坐标的对角元张成。此时 $Q_{L_i}$ 对应于二箭 Kronecker 代数上不同参数的 $(1,1)$ 表示，(1) 给出
\[
    \dim\operatorname{Ext}^3_S(cX,cL_i)
                  =\dim\operatorname{Ext}^1_C(X,L_i)
\]
对所有 $X$ 成立。在 [反取角公式](LOCAL-2163e72147.md) 中，这也给出两点自入射角上的
$\dim\operatorname{Ext}^1_R(W_i,W_j)=\dim\operatorname{Ext}^1_C(L_i,L_j)$。这里只在 Nakayama 置换为恒等时略去底的置换。

## 3. 直接验算

[StAR-new-corner-check.py](../VL/StAR-new-corner-check.py.txt) 为不依赖第三方包的 Python 脚本。命令为 `python -B StAR-new-corner-check.py`。在 $\mathbb F_{101}$ 上取 $C$ 为若干个 $k[x]/(x^{l_i})$ 的直积，全部单模各一份。从多项式矩阵乘法直接取投影得到加点代数的乘法表。下三角新点间的分量是各份的次数 $0,\ldots,l_i-2$，上三角为 $1,\ldots,l_i-1$。每个新点的对角上合并单位和底。二箭情形把严格下三角的常数层限制为 $1$ 与 $(0,1,\ldots,n-1)$ 张成的空间，严格上三角的最高层按与这两个向量的配对取商。

程序逐项检验结合律、单位、对称非退化乘法配对。在全代数上从旧单模的根基算极小投射分解。在新角上独立从 $W_i$ 的矩阵作用再算极小分解及到 $W_j$ 的 Hom 复形。稳定 Hom 另算到正则模的全部箭与投射因子化的秩。程序检验了 11 个输入，包括 $d=2,3,4$，长度从 2 到 5。下列矩阵是两条分解分别得到的相同结果。

| 旧块长度 | $d$ | 相邻箭数 | 旧单模的第 $d+1$ 阶、反取角后 $W_i$ 的第 $d-1$ 阶 |
|---|---:|---:|---|
| $2,3$ | 3 | 2 | 二阶交换矩阵 |
| $3,4$ | 4 | 2 | 二阶单位矩阵 |
| $2,3,4$ | 3 | 3 | 对角元 2，非对角元 3 |
| $2,3,4$ | 2 | 3 | 对角元 2，非对角元 1 |
| $2,3,4$ | 2 | 2 | 三阶单位矩阵 |
| $2,3,4,5$ | 2 | 2 | 四阶单位矩阵 |

脚本核验了这些分裂例子，没有用有限算例替代一般证明，尤其没有以此检查一般非对称情形的 Nakayama 作用。

# 全部转弯活跃时的扭转四步分解

2026 年 12 月 28 日。保留一般单底置换和每支箭的不同系数。可对照 [Erdmann–Skowroński，Weighted Surface Algebras，§7](https://arxiv.org/pdf/1703.02346#page=40) 的对称情形。以下直接证明，不要求给出底端曲面。

## 1. 结论

用[第 93 稿](93-straight-turns.md)全部转弯活跃的实现 $D=A^\circ$。有
\[
       r_\alpha=\alpha f\alpha-c_\alpha A_{\bar\alpha}=0,\quad
           c_\alpha\ne0,\quad f^3\alpha=g^{L_\alpha}\alpha=\sigma_0\alpha .
\]
$\sigma_0$ 为箭置换，在顶点上诱导从顶到底的 $\pi$。$A_\alpha=U_\alpha(L_\alpha-1)$，$B_\alpha=U_\alpha(L_\alpha)$ 是非零单底。因转弯在二次层为零，$L_\alpha\ge4$。投射的基为顶、两支直行真前缀和一支公共单底基，混合字为零。令 $\lambda$ 在所选单底基取一、在其余基上为零，$\sigma$ 由 $\lambda(xy)=\lambda(y\sigma(x))$ 给出。

**定理。** 对右模，有双模同构及稳定函子同构
\[
        \boxed{\quad \Omega^4_{D^e} D\simeq {}_1D_{\sigma^{-2}},
                      \quad\Omega^4\simeq\nu^{-2},
                      \quad\tau^2\simeq\operatorname{Id}.\quad}       \tag{1}
\]
若原 $A$ 有单底修正，这里只对 $D$ 声明 (1)。由[第 60 稿](60-socle-systems.md)，原 $A$ 内任何稳定单模型系统的每个标号均满足 $\tau^2 X_i\simeq X_i$，因其移位和标号置换保持。没有从去底同构直接推出 $A$ 在整个稳定范畴上周期。

置 $b_\alpha=\lambda(B_\alpha)$，$d_\alpha=\lambda(\alpha f\alpha f^2\alpha)$。按三步字两侧结合及 $\overline{f\alpha}=g\alpha$，
\[
          d_\alpha=c_\alpha b_{\bar\alpha}=c_{f\alpha}b_\alpha\ne0,
     \qquad \sigma(\alpha)=\frac{b_\alpha}{b_{g\alpha}}\sigma_0\alpha
                          =\frac{d_\alpha}{d_{f\alpha}}\sigma_0\alpha . \tag{2}
\]
验证中式只需对每个基元素 $y$ 比较 $\lambda(\alpha y)$ 和 $\lambda(y\sigma_0\alpha)$。两者仅在 $y=A_{g\alpha}$ 时非零，比例即所示，无未定深层项。

## 2. 双模微分

方括号表示一份投射双模 $D e_i\otimes_k e_j D$ 的生成元，$i,j$ 是相应起终点。取
\[
 \begin{array}{ll}
    P_0\ \ [i]\ (i\to i),&
    P_1\ \ [\alpha]\ (s\alpha\to t\alpha),\\
    P_2\ \ [r_\alpha]\ (s\alpha\to t(f\alpha)),&
    P_3\ \ [i]' \ (i\to\pi i).
 \end{array}
\]
$P_0\to D$ 为乘法，$\partial_1[\alpha]=\alpha[t\alpha]-[s\alpha]\alpha$。对路径 $w$ 定义 $\nabla(w)$ 为在每个箭位置放方括号的和，左右段取在 $D$ 中的像。置
\[
 \partial_2[r_\alpha]=\nabla(r_\alpha),\qquad
 \partial_3[i]'=\sum_{s\alpha=i}\frac1{d_\alpha}
                 \big([r_\alpha] f^2\alpha-\alpha[r_{f\alpha}]\big).  \tag{3}
\]
前两次复合为零由望远镜相消。自由路径代数中
\[
       r_\alpha f^2\alpha-\alpha r_{f\alpha}
                        =c_{f\alpha}B_\alpha-c_\alpha B_{\bar\alpha}.
\]
除以 $d_\alpha$ 后两条同源箭的式子之和严格为零。取 $\nabla$ 时含关系本身的左右因子已为零，故 $\partial_2\partial_3=0$。

## 3. 逐个单模核查正合性

以右单模 $S_i$ 在左侧张量。记 $P(j)=e_jD$，$l_i=\dim P(i)=L_\alpha+L_{\bar\alpha}$，其中 $s\alpha=i$。得到
\[
   P(\pi i)\longrightarrow
   \bigoplus_{s\alpha=i} P(t(f\alpha))\longrightarrow
   \bigoplus_{s\alpha=i} P(t\alpha)\longrightarrow P(i)\to S_i .
\]
中间两项维数相等，都是 $l_i+\sum_{s\alpha=i}L_{f\alpha}$。因为 $L_{g\alpha}=L_\alpha$，并且 $g f^2\alpha=\sigma_0\bar\alpha$ 使 $L_{f^2\alpha}=L_{\bar\alpha}$。

最左箭的两分量为 $d_\alpha^{-1}f^2\alpha$。正好是进入 $\pi i$ 的两支箭带非零系数，故共同右核是 $e_{\pi i}D$ 中被左根基消去的子空间。自入射基本代数的左右单底理想相同，该核是一维，即该投射单底。最右投射间的箭像维数为 $l_i-1$。因为 $l_{\pi i}=l_i$，只需中间箭秩至少
\[
                         1+\sum_{s\alpha=i} L_{f\alpha}.
\]

张量后的 $\partial_2$ 第 $\alpha$ 列在 $\alpha,\bar\alpha$ 两个位置为
\[
                 f\alpha,\quad -c_\alpha U_{g\bar\alpha}(L_{\bar\alpha}-2).
\]
把此列沿第一分量直行接到满长，除空接以外的所有结果第二分量都是零。确实第二分量所需的直行后继为 $f^2\alpha$，实际接入的是 $g f\alpha$，原前段长度至少二，混合字为零。由此每列给出 $L_{f\alpha}$ 个独立向量，包括未接的列。两列合在一起仍独立，因未接时各有独特的一次坐标，接后支撑分开。再把第 $\alpha$ 列右乘 $f^2\alpha$，它的第一分量为 $c_{f\alpha} A_{g\alpha}$，属于另一支真前缀，未被已有向量张成。得所需秩。

所以逐单模张量后在 $P_0,P_1,P_2$ 位置全正合，最左核在根基内。回到双模，从 $P_0\to D$ 开始按左模分裂，核仍为左投射。归纳地，下一项满到上一步核可在左顶上检验，由上述张量正合性及 Nakayama 引理得到。每一步因此在左模上分裂。各微分均在双模根基内，最左核也如此，因为其左顶在逐单模张量后落在右根基内。故这是极小双模投射分解的起段。不需事先断定 $r_\alpha$ 生成普通路径代数的全部关系理想。

## 4. 第四核的扭转方向

设 $w=\sum_i\sum u\otimes v\in P_3$，第 $i$ 项中 $u\in D e_i,\ v\in e_{\pi i}D$。用线性算子
\[
                          H_w(y)=\sum \lambda(yu)v
\]
记录它。非退化性给出 $P_3$ 与满足 $H(e_j D)\subset e_{\pi^2 j}D$ 的线性算子的一一对应，因为 $D e_i$ 配到的是 $e_{\pi^{-1}i}D$。

令 $\beta=f^{-1}\alpha$。收集 (3) 中 $[r_\alpha]$ 的分量，用相同的泛函在第一因子收缩，并用 $\lambda(yu\beta)=\lambda(\sigma^{-1}(\beta)yu)$，得到
\[
 \partial_3 w=0\quad\Longleftrightarrow\quad
      H_w(\sigma^{-1}(\beta)y)
               =\frac{d_\beta}{d_{f\beta}} f^3\beta\,H_w(y)
               =\sigma(\beta)H_w(y)
\]
对所有箭 $\beta$ 和 $y$ 成立。顶点条件已保证幂等元的对应式。因此等价于
\[
        H_w(xy)=\sigma^2(x)H_w(y),\qquad
                    H_w(y)=\sigma^2(y)c,\quad c=H_w(1)\in D .
\]
在 $w$ 左乘 $a$、右乘 $b$，则 $H_{awb}(y)=H_w(ya)b$，即 $c$ 变为 $\sigma^2(a)c b$。故第四核为 $\,{}_{\sigma^2}D_1\simeq{}_1D_{\sigma^{-2}}$。

再按右模核对符号。以 $c\mapsto (y\mapsto\lambda(yc))$ 识别 $D_kD$，左作用通常，右作用为 $\sigma$，所以 $\nu=-\otimes_D{}_1 D_\sigma$。将极小双模分解与任意模张量仍正合，投射双模张量后给投射右模，稳定层面的第四核即由 $\sigma^{-2}$ 扭转。得 (1)。

## 5. 轨长

连通时 $\sigma_0=f^3$ 与 $f,g$ 都交换。任何幂若固定一支箭，就固定全部，因为 $f,g$ 在箭上生成传递作用。因此箭轨长均为同一个 $q$，顶点轨长只能为 $q$ 或 $q/2$。普通图折叠后，若不存在短轨，每个顶点保留两次箭位置，$f$ 圈变为三圈或固定环。标号的周期传递已足够用于[第 68 稿](68-two-euler-matrices.md)的两种 Euler 矩阵。



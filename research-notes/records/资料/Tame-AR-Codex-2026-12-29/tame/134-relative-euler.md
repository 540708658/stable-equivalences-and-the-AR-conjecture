# 一步相对分解的 Euler 矩阵，可对任意标号系统换底

2026 年 12 月 28 日。本文不要求另一端实现。普通加性稳定等价的情形直接以另一端单模的约化原像作系统。使用[第 24 稿 §§1–2](24-nakayama-positivity.md)的相对 Cartan、组成列及投射秩函数。

## 1　假设和 Euler 公式

设 $\mathcal C$ 是稳定范畴中的有限不可分解对象清单，$c=|\mathcal C|$。要求每个 $M$ 有三角
\[
             K\to Q\to M\to\Sigma K,\qquad
      K,Q\in\operatorname{add}\mathcal C,\quad
         \mathcal T(\mathcal C,Q)\twoheadrightarrow\mathcal T(\mathcal C,M).
                                                                        \tag{1}
\]
取右极小逼近即可，非极小的只多出相同的两份直和项。记 $a_M=\langle Q\rangle-\langle K\rangle$。令 $e_{\mathcal C}(M,N)$ 是 $\mathcal T(M,\Sigma N)$ 中前接任何 $\mathcal C\to M$ 都为零的子空间维数。由 (1) 它等于 $\mathcal T(K,N)\to\mathcal T(\Omega M,N)$ 的秩。

对[第 133 稿](133-zero-remainder.md)的 $\mathcal E$，本身满足 (1)。普通右 $\operatorname{add}\mathcal E$ 逼近满射，因为 $A/\operatorname{soc} A$ 在这份清单的加性闭包里，而约化模被单底理想消去。其核为 $\operatorname{add}\mathcal E$ 的子模，也在这个闭包里。故 $\Sigma\mathcal E$ 也满足 (1)，且 $e_{\Sigma\mathcal E}(M,N)=i(\Omega M,N)$，正是第 131 稿的扩张像。另一个选择是[第 29 稿](29-relative-hereditary.md)的 $\mathcal D$。

任取一套系统 $\mathcal Z=(Z_i)_{i=1}^m$。记 $p,d,C,P$ 各为相对投射秩、组成列、Cartan 阵、标号上 $\nu$ 置换。添 $m$ 个形式投射 $P_i^\mathcal Z$，由
\[
 p(P_i^\mathcal Z,N)=d_i(N),\quad
 p(N,P_i^\mathcal Z)=d(N)^t P^{-1}e_i,\quad
 p(P_i^\mathcal Z,P_j^\mathcal Z)=C_{ij}
\]
定义取值，$h,e_\mathcal C$ 遇到形式投射时取零。置
\[
  H_\mathcal Z(U,V)=p(U,V)+h(U,V)-e_\mathcal C(U,V),\qquad
  H=(H_\mathcal Z(U,V))_{U,V\in(P^\mathcal Z,\mathcal C)}.           \tag{2}
\]
在矩阵 $H$ 内 $e_\mathcal C$ 自动为零。对 (1) 取
\[
 k_Y=\operatorname{rk}\big[\mathcal T(Y,\Omega M)\to\mathcal T(Y,K)\big],
 \quad k=(k_{Z_i})_i,\quad
                 v_M=\binom{P k}{a_M}.
\]
对形式投射取对应的标准列。则
\[
           \boxed{\quad H_\mathcal Z(M,N)=v_M^t H v_N .\quad}        \tag{3}
\]

证明。第 24 稿式 (2) 给
$p(Y,K)+p(Y,M)-p(Y,Q)=d(Y)^t k-k_Y$。当 $Y\in\mathcal C$ 时，$h(Y,K)+h(Y,M)-h(Y,Q)=k_Y$，由 (1) 的末箭条件得。故 (3) 在首项为清单项时成立，首项形式投射时用 $d(K)+d(M)-d(Q)=C^t k$。对任意 $N$，
\[
 \begin{aligned}
 p(K,N)+p(M,N)-p(Q,N)&=d(\nu^{-1}N)^t k-k_{\nu^{-1}N},\\
 h(K,N)+h(M,N)-h(Q,N)&=e_\mathcal C(M,N)+k_{\nu^{-1}N}.
 \end{aligned}
\]
第一式用 $p(X,N)=p(\nu^{-1}N,X)$。第二式的另一端秩是 $\mathcal T(\Sigma K,N)\to\mathcal T(M,N)$ 的秩，施加 $\mathbb S=\Omega\nu$ 对偶并移位即 $k_{\nu^{-1}N}$。相加得任意行均由 $v_M^t$ 线性重建，从而 (3) 成立。$v_M$ 的上半列在真正普通代数情形是补投射的顶重数，本证明对抽象系统没有使用这种实现。

## 2　逆矩阵有一个与系统无关的块

对每个 $U\in\mathcal C$ 记 $b_U=[\tau U]+[U]-[E_U]$，$E_U$ 是稳定 AR 三角中项。按分裂群延拓 $v,a$。有
\[
 \boxed{\quad H\in{\rm GL}_{m+c}(\mathbb Z),\qquad
      (H^{-1})_{\mathcal C,\mathcal C}
                       =K_\mathcal C=(a_{b_U})_{U\in\mathcal C}.\quad}   \tag{4}
\]
右端按列。事实上对该 AR 三角用第 24 稿式 (2)，令 $k_i=[Z_i\simeq\Omega U]$，则 $d(b_U)=C^t k$，
\[
              p(Y,b_U)=d(Y)^t k-[Y\simeq\Omega U]
\]
对不可分解 $Y$ 成立。又 $h(Y,b_U)=[Y\simeq U]+[Y\simeq\Omega U]$。于是
\[
               H\left(v_{b_U}-\binom{P k}{0}\right)=\binom0{e_U}.
\]
从 $H v_{Z_i}$ 的上半标准列再扣下半列便得到其余标准列。这证明幺模性及 (4)。特别当 $U$ 与 $\Omega U$ 相同时，两个 Kronecker 项都应保留，仍然正确。

若 $D$ 是任意 $c$ 阶矩阵，在任意交换系数环上
\[
        \frac{\det(H+\operatorname{diag}(0,D))}{\det H}
                           =\det(I_c+K_\mathcal C D).                 \tag{5}
\]
所得变形行列式与系统无关。比如 $D$ 可取固定稳定 Hom 表的任意标量倍。因而此类归一化行列式本身不能把未知项数从 (4) 读出。

## 3　同一矩阵的两套约束

设 $\mathcal C$ 在 $\nu$ 下封闭。按普通单模系统记 $H_A$，按标号系统记 $H_\mathcal Z$。在 $\nu$ 不变实空间上取标准内积和对称部分，令 $n_0,m_0$ 是两系统的轨道数。则
\[
 \begin{aligned}
 n_-(\operatorname{sym} H_A)&=n_-(\operatorname{sym} H_\mathcal Z),\\
 n_0(\operatorname{sym} H_A)&=n_0(\operatorname{sym} H_\mathcal Z),\\
 n_+(\operatorname{sym} H_A)-n_+(\operatorname{sym} H_\mathcal Z)&=n_0-m_0 .
 \end{aligned}                                                        \tag{6}
\]
式中带矩阵实参的 $n_0(\cdot)$ 表示零惯性指数。

证明。下文所有矩阵取在相应的固定实空间上。

由 (4)，$H^{-1}$ 的对称部分在清单上的限制就是固定的 $\operatorname{sym} K_\mathcal C$。更准确地，令 $J$ 为后 $c$ 个坐标的包含，则 $H^{-1}J$ 的像恰是 $d$ 的核，其中 $d$ 由 $H$ 的前 $m$ 行给出。由于 $P$ 在固定空间为恒等，$H$ 的前 $m$ 行与前 $m$ 列互为转置。故 $d$ 的核是形式投射子空间对 $\operatorname{sym} H$ 的正交补，且其限制矩阵是 $\operatorname{sym} K_\mathcal C$。投射子空间本身的限制是半正定 $C$，根基维数 $r$ 由 $K_\mathcal C$ 的零度给出，此处取**未对称化**的 $K_\mathcal C$。事实上 $K_\mathcal C w=0$ 当且仅当 $H^{-1}Jw$ 是形式投射且 $d$ 为零，给出和 $\ker C$ 的双射。

删去投射上的正定部分，对余下的 $r$ 维各向同性部分，$d$ 满射保证可配出 $r$ 个双曲平面。正交补限制矩阵中这 $r$ 维只贡献零，故
\[
       n_-(\operatorname{sym} H)=r+n_-(\operatorname{sym}K_\mathcal C),
 \qquad n_0(\operatorname{sym} H)=n_0(\operatorname{sym}K_\mathcal C)-r.
\]
即得 (6)。同一论证允许给 $H^{-1}$ 的右下块作固定测试时单独计算其零度，但不能任意扰动后仍假定投射限制的正性和根基维数不变。

## 4　计数还差什么

这给出一个精确的困难。未知的轨道数完全进入了对称部分的正惯性指数。负惯性指数及零度在每个系统上相同，单独控制这二者不能得到等数。若 $\mathcal C$ 很大，以其大小为上界仍然宽松。上述恒等式并未给出丢掉清单外信息后的无条件正指数上界。


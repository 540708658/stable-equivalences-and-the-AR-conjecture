# 双向整分裂，及缩小 Auslander 生成元后的单模数上界

2026 年 12 月 27 日。这里有一条一般的不等式。对稳定范畴中合适的有限集合 $\mathcal C$，记 $c_\ell$ 为 $\Omega^\ell X_i$ 落在其中的标号数。则
\[
     \boxed{\quad 2s(B)\le |\mathcal C|+\min_{\ell\in\mathbb Z}c_\ell .\quad}   \tag{1}
\]
可以将右端的 $|\mathcal C|$ 进一步换为两组具体列张成的秩，见 §3。它对每个同一素数下的 Nakayama 轨道计数也有版本。证明是在两个方向上各用一次[第 29 稿](29-relative-hereditary.md)，再把其中一个方向的全部主元和另一方向的部分主元同时分裂出来。

## 1. 可以替换清单的条件

令 $A,B$ 基本自入射，$F:\mathcal T_A\to\mathcal T_B$ 为普通加性等价，去掉半单块和稳定孤立块。$X_i=F^{-1}T_i$，$T_i$ 为 $B$ 的单模。取 $\mathcal T_A$ 中有限个互不同构的不可分解对象 $\mathcal C$，写 $\mathcal C^\oplus$ 表示其加性闭包。假定

* 每个非零稳定对象 $Z$ 都有非零的从某个 $U\in\mathcal C$ 到 $Z$ 的箭。
* 对每个 $Z$，有三角 $C_1\to C_0\to Z\to\Sigma C_1$，其中两项 $C_j$ 均在 $\mathcal C^\oplus$，且 $C_0\to Z$ 是右 $\mathcal C^\oplus$ 逼近。

第二条可等价地用极小右逼近，删去冗余项在第一项中也只删去直和项。可直接使用 $\mathcal D_A=\operatorname{ind}\operatorname{Fac}J_A$，见[第 29 稿 (1)](29-relative-hereditary.md)。tame 情形其有限性及右逼近的背景见 [Chen–Chen–Wen–Xia，§5](https://arxiv.org/pdf/2611.41684#page=24)。也可用其他这样的集合，例如已知 $\operatorname{add}(A\oplus\bigoplus_{C\in\mathcal C} C)$ 右逼近的核仍在其中的检测族。第二条不要求第一项和第二项之间的箭为普通单射。

## 2. 两个方向

固定 $\ell$，把 $\Omega^\ell X_i$ 简记为 $Z_i$。对这组对象可把等价换成 $F\Sigma^\ell$。令 $m=s(B)$，
\[
  G_i=\langle C_0(Z_i)\rangle-\langle C_1(Z_i)\rangle,\quad
  H_{Ui}=h(U,Z_i),\qquad H^-_{Ui}=h(Z_i,U),\quad U\in\mathcal C .
\]
令 $P$ 为 $Z_i\in\mathcal C$ 的对角指示矩阵。则
\[
                 G^{\mathsf T}H=I-N,\qquad G^{\mathsf T}H^-=P,      \tag{2}
\]
其中 $N_{ij}$ 数 $Z_i\to\Sigma Z_j$ 中预合成所有从 $\mathcal C$ 来的箭后为零的稳定箭的维数。$N$ 的有向图无环。

第一式及无环性沿用第 29 稿 §§3–4。具体地，第二条假设保证在 $B$ 中有长度至多一的相对投射分解，第一条保证恒等箭不在消零理想内。得到相对正合列时，只给中项添极小的投射部分，核由锥对象恢复。无环性由相对扩张沿满射提升、再构造单列模得出。此处的第一式不使用 $\mathcal D_A$ 的商封闭性。

对第二式，若 $Z_i\in\mathcal C$，用恒等逼近即可。否则在 $B$ 中右逼近 $C_0(Z_i)\to Z_i$ 的像具有非零普通代表，因靶为单模，它已满，无须添投射。核不含投射，故同构于 $C_1(Z_i)$ 的像。这个短列不分裂，否则 $Z_i\in\mathcal C$。故中项的底全部在核内，这正给出第二式的零行。

再用第一式于 $\Omega\nu Z_i$。$\nu Z_i$ 只是 $Z_i$ 的一次置换，且 $h(Z_i,U)=h(U,\Omega\nu Z_i)$。故 $H^-$ 和 $H$ 都有整数左逆。

令 $J$ 是 $Z_i\notin\mathcal C$ 的标号，$H^-_J$ 为这些列。令 $L=(I-N)^{-1}G^{\mathsf T}$，$L'$ 为 $H^-_J$ 的上述整数左逆，则
\[
       \begin{pmatrix}L\\L'(I-HL)\end{pmatrix}
                [H,\ H^-_J]=I_{2m-c_\ell}.                           \tag{3}
\]
这里 $LH^-_J=0$ 是两次分裂能同时使用的关键。这样证明了 (1)。给每个移位分别取界，不能把不同移位的维数相加。

若 $\mathcal C$ 受 $\nu$ 置换，所有极小逼近的重数及 $L,L'$ 都与该置换相容。故 $\mathcal C$ 上的置换整模含有全标号置换模与 $J$ 上置换模之直和作为直和项。具体地，按[第 12 稿 (5)](12-radical-bound.md)对同一素数 $p$、同一 $p$ 进赋值和同一与 $p$ 互素的除数统计循环，左边两份计数可直接相加。这里不把不同素数的计数拼为一份未经证明的共同分拆。

## 3. 进一步的压缩

把 $L'$ 取为使用 $\Omega\nu Z_i$ 的明确左逆的相应行。令 $G'$ 为 $\Omega\nu Z_i$ 的逼近差矩阵。则由 (3)，在每个系数域中均有
\[
          2m-c_\ell\ \le\ \operatorname{rk}[G,G']\ \le |\mathcal C| .       \tag{4}
\]
因为 (3) 的每行在 $G^{\mathsf T}$ 与 $(G')^{\mathsf T}$ 的共同行空间中。

使用根基清单时，写 $R$ 为迹算子，$W_a=\Omega S_a$。对 $\mathcal D_A\setminus\{W_a\}$ 上的分裂坐标投影记为 $\pi$。第一项 $C_1$ 总是 $W_a$ 的直和，故 (4) 给出实际对象上的检验
\[
    2m-c_\ell\ \le\ n+
       \operatorname{rk}\big[(\pi\langle RZ_i\rangle)_i,\
                              (\pi\langle R\Omega Z_i\rangle)_i\big] ,
        \qquad n=s(A).
\]
按[第 28 稿 (1)、(2)](28-trace-bijection.md)，后一秩正是两组 $\Sigma Z_i$ 与 $Z_i$ 模去底后，在**同一份**对偶清单上的联合分裂秩。单模项的迹在对应的 $\Omega$ 后成为 $W_a$，投影已删除。这里不必知道整个清单的大小。

## 4. 有限清单的删除判据

设 $\mathcal C$ 满足 §1，两项三角中的 $C_1$ 全部可取在一个子集 $\mathcal W\subseteq\mathcal C$ 的加性闭包中。设 $Y\in\mathcal C\setminus\mathcal W$，其稳定 AR 三角为 $\tau Y\to E\to Y\to\Sigma\tau Y$。若 $E\ne0$，$E,\tau Y$ 均只用 $\mathcal C'=\mathcal C\setminus\{Y\}$，并且 $\mathcal C'$ 检出 $\Sigma\tau Y$，则 $\mathcal C'$ 仍满足 §1，新的第一项只需用 $\mathcal W\cup\{\tau Y\}$。

确实，把原三角的 $C_0$ 中每一份 $Y$ 换成 $E\to Y$，合成仍是新的右逼近。八面体给出新第一项 $K$ 的三角
\[
                 (\tau Y)^a\longrightarrow K\longrightarrow C_1
                                      \longrightarrow \Sigma(\tau Y)^a .
\]
末箭为 $C_1$ 映进原 $C_0$ 后接相应的 AR 连接箭。$C_1$ 没有 $Y$ 项，故末箭为零，$K$ 分裂为前后两项之和。若 $Z$ 只能由 $Y$ 检出，则对所有从 $Y$ 发出的非零 $f:Y\to Z$，复合 $E\to Y\to Z$ 为零，故 $f$ 经过 $Y\to\Sigma\tau Y$ 分解。该连接箭是 $Y$ 的 Serre 底箭，故 $\Sigma\tau Y$ 是 $Z$ 的直和项。这与最后的检测条件矛盾。按 Serre 对偶，该条件等价于 $h(Y,\mathcal C')\ne0$。也可直接保留全部 $S_a$。单有 $E\ne0$ 检测的是 $Y$，不足以代替这个条件。

在根基清单第一步，若 $Y$ 非单、不在 $\{W_a\}$ 且 $\tau Y\in\mathcal D_A$，则 AR 中项的所有非投射项都在 $\mathcal D_A$。因为 $Y$ 是若干 $W_a$ 的商，这个满射非分裂，能从 AR 中项提升。再加到核 $\tau Y$ 的满射，就得到从投射根基之和到普通 AR 中项的满射。故只需另查 $\tau Y\ne Y$ 和稳定中项不含 $Y$。后续删除要按更新后的清单和第一项范围检查。

## 5. 范围

若存在上述检测族且 $|\mathcal C|\le 2s(A)$，而对端单模原像全部非 $\Omega$ 周期，则某个移位避开这份有限清单，(1) 给出 $s(B)\le s(A)$。这里不能以整体移位避开周期标号，也没有证明所有 tame 代数都有这样小的检测族。更一般地，令 $r$ 遍历落入 $\mathcal C$ 的最小周期为 $r$ 的有限 $\Omega$ 轨道，按一整圈加权平均交叠数即可替代 $\min c_\ell$ 给上界，非周期部分避开有限多个移位即可。

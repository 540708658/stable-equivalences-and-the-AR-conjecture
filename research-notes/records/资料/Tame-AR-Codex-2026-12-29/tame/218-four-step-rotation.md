# 同时变异全部待删标号，四种正交条件禁止跨过另一件保留标号

2026 年 12 月 28 日。取一套实际单模系统，在一表示无限连通块工作。$\Lambda$ 为该实际基本代数，$A$ 仍为已知 tame 端，两者以普通加性稳定等价识别对象。$\mathcal O$ 为全部非 (B) 周期单模，$e$ 为保留顶点之和，$D=e\Lambda e$。假设
\[
                 \tau^2\mathcal O=\mathcal O,\qquad e\ne0 .
\]
第 216 稿的情形满足此条件，这里只需集合保持。记 $K$ 为角上的中间延拓。$H,h$ 为稳定 Hom 及其维数，$\Sigma=\Omega^{-1}$。保留项不限于非周期项。

## 1　一次变异逐件计算

如第 216 稿 §4 作两项倾斜复形，这次对 $\mathcal O$ 的**全部**顶点作极小左逼近 $P_j\to E_j$，所用投射为 $e\Lambda$ 的直和项。$\nu$ 保持两组顶点，该稿的倾斜证明原样成立。新单模从导出等价拉回后为
\[
       \Sigma P\quad(P\in\mathcal O),\qquad
       L_S=e_S\Lambda/e_S(\operatorname{rad}\Lambda)e\Lambda
                       \quad(S\text{ 保留}).                         \tag{1}
\]
这里 $P$ 表示单模，$P_j$ 表示投射。第一项由逼近复形到 $P[1]$ 的 Hom 得到。对第二项，记 $V=S e$。有 $L_S=V\otimes_D e\Lambda$。逼近诱导左 $D$ 模的极小投射盖
\[
             \operatorname{Hom}(E_j,e\Lambda)\twoheadrightarrow
                           \operatorname{Hom}(P_j,e\Lambda).
\]
左边为有限投射，满性由逼近，极小性因在 $\operatorname{add}e\Lambda$ 上的对偶等价反射同构。与右单模 $V$ 张量得到同构，即
$\operatorname{Hom}(E_j,L_S)\to\operatorname{Hom}(P_j,L_S)$ 同构。故全部变异复形到 $L_S$ 的各次 Hom 为零，未动投射中只有对应 $S$ 的一件在零次给一维，得 (1)。

若 $S$ 保留，$L_S\to S$ 的核由 $\mathcal O$ 滤过。因此在全部 (B) 口上求值均同构，$b$ 列不变。对 (B) 周期单模 $L_S=S$，由对全部 $\mathcal O$ 的一次扩张消失。故新单模恰有同样多的非 (B) 周期项，正是 $\Sigma\mathcal O$，可继续实行 (1)。用 $S_n$ 记第 $n$ 次后来自 $S$ 的保留标号，搬回原稳定范畴，$S_0=S$。所有负次数也可在反方向用右逼近，以下只需要 $n\ge0$。

对象公式为
\[
           \boxed{\quad S_n=\Sigma_\Lambda^n K(\Omega_D^n(S e)).
                         \quad}                                      \tag{2}
\]
核对角的识别。未动投射的自箭环仍为 $D$。对任一约化角模 $V$，$F(V)=V\otimes_D e\Lambda$ 在新端对应中间延拓经悬移前的对象要小心区分。准确地，新端中间延拓 $K'$ 的稳定像由与 $\Sigma\mathcal O$ 零次双向正交确定，故与 $\Sigma_\Lambda K$ 的像相同。二者对角变量的区别可直接算出。$F(V)$ 在新端的导出像只有零次上同调和可能来自 $P_j$ 的一次上同调，后者由逼近给的投射盖张量后满而消失。零次模在 $e$ 上为 $V$，但尚须验证无外顶底。

无外底等价于 $H(\Sigma P,F(V))=0$。这等于 $H(P,\Omega F(V))=0$，由 $\Omega F(V)=K\Omega_D V$。无外顶等价于 $H(F(V),\Sigma P)=0$，由 $F(V)$ 的投射盖核 $K\Omega_D V$ 无外顶。这个判据对实际约化代表成立。事实上导出像不含投射，因为 $F(V)$ 保不可分解及反射角上投射，可逐件用稳定非零性。故 $K'V$ 拉回就是 $F(V)=\Sigma_\Lambda K\Omega_D V$。反复应用得 (2)。这段使用的三角等价是自己构造的倾斜等价。

## 2　一次变异的非负行

以下固定 $i$，假设 $r_C\kappa_i=1$，使用第 213 稿的 $\mathcal L_i$、主管位置 $w$、对象变换 $T=T_C,F_0=T_C\tau$ 和成对符号。让 $b(S)=e_i$。则全部 $S_n$ 在 $\mathcal L_i$ 中，使用同一主管位置。由第 215 稿，
\[
       c_i(S_{n+1},S_n)=0,\qquad
       s_n(Z)=\epsilon(S_{n+1}-S_n,Z)\ge0 .                          \tag{3}
\]
若 $H(\Sigma^n\mathcal O,Z)=0$，则 $s_n(Z)=0$。这里 $Z$ 无周期项，写一批对象为参数指逐件成立。用第 214 稿 (1) 的上界，核由第 $n$ 次的外点滤过即可。同样的结论对同一次商格中的任意两件可比商成立，有 $\mathcal O$ 组成核时仍以 $\Sigma^n\mathcal O$ 测试。

在第 213 稿的循环次序中，若 $S_n,S_{n+1}$ 分属不同对，则 (3) 的取一位置为从 $S_{n+1}$ 的对到 $S_n$ 的对之间的一段。在两个端点取相应的一号，在严格内部的每一对两号都取一。具体地在 $S_{n+1}$ 取一，在 $F_0 S_n$ 取一，在 $F_0 S_{n+1},S_n$ 上取零。用 $T,\Theta_i$ 对测试件分别改变主位置和次数不改变差行，因两端主位置相同。若是同一对而 $S_n\ne S_{n+1}$，则 $S_{n+1}=\Theta_i^{-1}F_0 S_n$，对其余每一对的两号都取一。以上直接由第 213 稿 (2)(4) 及循环次序计算。

## 3　全部次数在同一个次序内互相限制

令 $Z$ 是**任一次** $m$ 的保留标号，还允许 $Z$ 是任意与 $\Sigma^m\mathcal O$ 零次双向正交的无周期项对象。因 $\nu$ 保持 $\mathcal O$ 和 $\tau^2\mathcal O=\mathcal O$，有
\[
 \begin{aligned}
   &\Sigma^4\mathcal O=\mathcal O,\qquad
            \Sigma^2\mathcal O=\tau\mathcal O,\\
   &H(\Sigma^n\mathcal O,Z)=0 &&(n-m\equiv0,1\bmod4),\\
   &H(\Sigma^n\mathcal O,\tau Z)=0 &&(n-m\equiv2,3\bmod4).
 \end{aligned}                                                       \tag{4}
\]
第一行在对象集上成立，第二行余一用 $h(P,\Omega Z)=h(Z,\nu P)$，第三行用第一行和第二行。故
\[
   \boxed{\quad
       s_n(Z)=0 \ (n-m\equiv0,1),\qquad
       s_n(\tau Z)=0\ (n-m\equiv2,3)\quad\bmod4 .\quad}                \tag{5}
\]
尤其在 $\mathcal L_i$ 中，$Z$ 和 $\tau Z$ 取同一对的两号。所以一次非平凡移动的严格内部，**不能出现任何次数、任何保留标号的对**。更强地，不能出现四批正交子范畴中任何单重对象的对。若移动到同对反号，则四批正交子范畴在此方向的单重对象全部只用这一对。

对第 215 稿的中间商 $Y$，若它既不为 $S_n$ 也不为 $S_{n+1}$，则其对落在这次移动的严格内部，因起点、终点的对都至多出现一次，除非两者正是同一对的两号。因而这个中间对不在上述四批正交子范畴中。一次倾斜的区间内部即使有许多长度层，也不可把其中的单位方向对象当作另一轮保留顶重复计入。

(5) 不自动比较另一套无关系统，因为其外点集未必是 $\Sigma^m\mathcal O$。也不能从四批正交子范畴的并集已经出现的对，断言它们覆盖全体 $\mathcal L_i$。

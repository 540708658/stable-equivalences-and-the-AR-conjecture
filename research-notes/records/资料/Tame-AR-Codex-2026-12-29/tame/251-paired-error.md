# 二元限制轨的有限可表误差至多一，非零时隔绝正交标号

2026 年 12 月 28 日。接第 240、245–247、250 稿。$\mathcal U$ 取全体 (B) 管，$\mathcal W$ 是全部非 (B) 周期管及其加性闭包。假设有非周期和非 (B) 周期对象。$M_X=H(-,X)|_{\mathcal W}$，$\mathcal A$ 是非周期项限制的直和与幂等闭包，$F$ 是经有限可表分解的理想，$B=\mathcal A/F$。本稿在原 tame 端内证明，标号可取另一端单模的原像。

## 1　结论

取一件非周期对象 $X$，其限制本身为第 250 稿的秩一不可分解 $P$，支撑点为 $i$，且 $F(P,P)=0$。记 $P'=\tau P$，$P'\ne P$，$\tau P'\simeq P$。令
\[
                 d_P=\dim F(P,P')=\dim F(P',P).
\]
此处 $d_P$ 专指误差维数。则
\[
                           \boxed{\ d_P\le1.\ }                     \tag{1}
\]
若 $d_P=1$，对任意 $L$ 满足
\[
 F(P,L)=F(L,P)=0,\qquad P,P'\text{ 都不是 }L\text{ 的直和项},
\]
有
\[
                 \boxed{\ F(P',L)=F(L,P')=0.\ }                     \tag{2}
\]
这里 $L$ 允许为一件 $\mathcal W$ 可表，此时涉及该项的 $F$ 就是全部自然变换。对同一系统的普通非周期单模 $S$，若 $M_S=P$ 且 $d_P=1$，则 $S$ 与任一 $\mathcal W$ 单模之间双向一次扩张均为零。因此有正交单模相邻的单位混合单模，其二元限制轨在**取商前**已是完整的两点矩阵序。

## 2　含误差参数的实际纤维

取第 250 稿的平衡格，$O=k[[t]]$。在 $\mathcal A$ 内两端环就是 $O$，两个非对角块模 $F$ 都是 $tO$。两端之间取同一分式参数，在对角环内分别记 $t,t'$。选 $u:P\to P'$ 模 $F$ 为 $t$。若 $d_P>0$，可取非零 $f\in F(P,P')$ 使 $t'f=ft=0$，因为左右参数在有限维误差上交换且幂零。对充分大的固定 $m$，置
\[
     u_m=(t')^{m-1}u,\qquad v_\lambda=u_m+\lambda f,\qquad \lambda\in k .
\]
因 $t'u-ut\in F(P,P')$，有 $t'v_\lambda=v_\lambda t$，从而任一幂级数也可换位。这里幂级数可按每个有限维点值计算，两侧参数逐点幂零。

这些自然变换能在固定实际两端实现到源靶自然同构。确实第 233、236 稿给 $D(X,T^n\tau X)$ 在箭格中的稠密并。在固定精度 $t^{m+1}$ 取实际箭 $g_0:X\to T^n\tau X$，使模 $F$ 的值有赋值 $m$。$T$ 为各方向选一条齐次基准管的评价。用 $M_{q_{\tau X}^n}$ 识别靶后再复合一个端环单位，使首支的模 $F$ 值恰为 $t^m$。余下的差在 $F$ 中，可由实际经 $\mathcal W$ 分解的箭提升，逐项补回，得固定两端的 $g_\lambda$。靶没有 $\mathcal W$ 项，因为其限制同构于 $P'$，不含非零可表直和项。源靶都没有 $\mathcal U$ 项。每支箭在分式点全秩，纤维只有 $\mathcal U,\mathcal W$ 项。记其中 $\mathcal W$ 的部分为 $R_\lambda$，其到源的分量对应 $a_\lambda\in P(R_\lambda)$。实际约化普通维数有统一界，因三角两端固定。

对所取 $L$ 使用第 240 稿余核加核式，$\mathcal U$ 部分在限制上零，所以同式适用。特别
\[
 \begin{split}
 \dim L(R_\lambda)={}&q_v(L)
 +\dim\operatorname{coker}\big(F(P',L)\xrightarrow{v^*}F(P,L)\big)\\
 &+\dim\ker\big(F(\Omega P',L)\xrightarrow{(\Omega v)^*}F(\Omega P,L)\big),\\
 q_v(L)={}&\dim B(P,L)/B(P',L)\bar v .
 \end{split}                                                        \tag{3}
\]
对可表 $L$ 令 $q_v(L)=0$，此时是普通长正合列的维数公式。第 240 稿 (5) 的换位完美配对对可表项亦成立，由 Yoneda 及稳定 Serre 对偶直接得到。故最后一项是
\[
        \dim\operatorname{coker}\big(F(L,P')\to F(L,P)\big)
\]
的维数，箭为后接 $\tau v$，用 $\mathbb S\Omega=\tau$。这给出误差的对称处理。

## 3　不可分解及参数不合并

取 $L=P$，两项误差均零。长正合列按后接 $O$ 自然，因而
\[
       P(R_\lambda)=O a_\lambda\simeq O/(t^{m+1}),
       \qquad P'(R_\lambda)\text{ 的维数为 }m-1+2d_P .               \tag{4}
\]
第一式中模掉的是 $B(P',P)t^m=t^{m+1}O$，第二式中 $B(P,P')/B(P',P')t^m=tO/t^mO$，两项误差都等于 $d_P$。

$P(R_\lambda)$ 为不可分解的 $O$ 模。若 $R_\lambda$ 分裂，至多一项有非零点值，其余项向 $X$ 的分量均零，因 Yoneda 即是 $a_\lambda$ 在该项的值。这使相应悬移裂入实际靶，矛盾。故 $R_\lambda$ 不可分解。

还要有 $f a_\lambda\ne0$。否则 $f$ 消去纤维的限制箭，故经 $v_\lambda$ 分解。后因子模 $F$ 必为零，因为乘 $t^m$ 在分式格单，故在 $F(P',P')=0$，矛盾。若 $R_\lambda\simeq R_\mu$，同构搬回的 $a_\mu$ 是 $c(t)a_\lambda$，$c$ 为单位。于是
\[
 0=v_\mu c(t)a_\lambda=c(t')(\mu-\lambda)f a_\lambda .
\]
故 $\mu=\lambda$。同一普通维数界内有无穷多不同不可分解，tame 的逐维齐次性给出除有限多外 $\tau R_\lambda\simeq R_\lambda$。由 (4) 得 $m+1=m-1+2d_P$，故若 $d_P>0$ 则 $d_P=1$。

## 4　强制其他标号的误差消失

令 $L$ 满足 §1 条件，先取不可分解。若非可表，$\Delta(P,L)=\Delta(P',L)=n_i(L)$。具体地 $B(P,L)$ 和 $B(P',L)$ 是同一点的 $O$ 模格，在选定基下有相同指数。为核查此点，将 $\tau$ 的作用写成 $\theta_i(L)(-)\theta_i(P)^{-1}$。当 $L$ 固定，按第 250 稿 §2、4 的同支平均行列式公式，$u_i(L)=n_i(L)u_i(P)$，因为 $P,P'$ 已取平衡格。故平移前后两个格的指数相等。若 $L$ 属其他二元轨，则在其自身也取平衡格，此时两个方向间的秩一格双向指数和为一。平移给 $B(P,L),B(P',\tau L)$ 等指数。要得到 $B(P,L),B(P',L)$ 等指数，还可直接用以下比较。

对任一异轨 $L$，记 $x=\delta(P,L),y=\delta(P',L)$，用相对指数即可。由 $\Delta$ 的等式，反向两指数分别为 $n_i(L)-x,n_i(L)-y$。若 $L$ 为另一秩一对，先各自在平衡格中，再将 $L,\tau L$ 一起作相同平移，不改变 $x-y$。在平衡格中，投影到这两对的常数项可以同时取上三角，两对各自相邻，因而对同一外点的两个指数相等。下面给不依赖这一旗描述的直接核查。记两个同向指数矩阵为 $\left(\begin{smallmatrix}x&y\\y&x\end{smallmatrix}\right)$，反向矩阵为一减转置。经一件 $L$ 或 $\tau L$ 的复合从 $P$ 到 $P'$ 必落在 $tO$，两个方向分别给 $x+1-y\ge1,\ y+1-x\ge1$，故 $x=y$。于是
\[
                    q_v(L)=m n_i(L)=q_v(\tau L).
\]
可表情形两边均为零。选一个 $\tau$ 固定的 $R_\lambda$，由 (3) 在 $L$ 处两项误差全零。$\tau L$ 处的两个余核的来源 $F(P',\tau L), F(\tau L,P')$ 亦为零。比较相等的点值，迫使 $F(P,\tau L)=F(\tau L,P)=0$。施平移逆即得 (2)。

同一实际系统的混合单模 $S$ 和正交单模 $T$ 取 $L=H(-,T)|_{\mathcal W}$，正交性给 §1 条件。故 $H(T,\tau S)=0$ 和 $H(\tau S,T)=0$。前者给 $\operatorname{Ext}^1(S,T)=0$。另一方向须用 $H(S,\tau T)=0$，这由 $F(P,\tau L)=0$ 已直接得到。若系统来自另一端，只用两端的对象值及这些稳定 Hom 维数，不要求搬运参数族。

本稿没有从 $d_P=0$ 推出没有正交相邻。相反，剩余的实际邻接全部集中在这个零误差子情形中。

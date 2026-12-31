# 取合痕迹理想后的实际遗传商

项目 2 · 2026 年 12 月 27 日。以下右模。把[两次取迹稿](StAR-tame-two-traces-2026-12-27.md)中的一次箭数识别成普通商代数上的一次箭数。应用时使用实际加性稳定等价。[tame 第 29 稿 §3](../../tame/29-relative-hereditary.md)对应相对一次扩张部分。

## 1　普通模命题

设 $B$ 有限维，$L$ 有限生成，$\mathcal P=\operatorname{add}(B\oplus L)$。称短正合列为相对正合，若它在 $\operatorname{Hom}_B(L,-)$ 下正合。假设每个 $B$ 模 $M$ 都有相对正合列
\[
                     0\longrightarrow P_1\longrightarrow P_0
                              \longrightarrow M\longrightarrow0,
                 \qquad P_0,P_1\in\mathcal P.                         \tag{1}
\]
令 $Q\to L$ 为投射盖，$R$ 为核，定义双侧理想
\[
      I=\sum_{f:Q\to B}f(R),\qquad C=B/I.
\]
它包含于 $\operatorname{rad}B$。若 $B$ 自入射，$I$ 正是 $R=\Omega L$ 在 $B$ 中的迹理想，因每支 $R\to B$ 可沿包含延拓。

**结论。** $C$ 是遗传代数，与 $B$ 有相同普通单模。在 $C$ 模之间，$C$ 的一次扩张等于 $B$ 中的相对一次扩张。

**证明。** 任意 $B$ 模 $Z$ 有
\[
 ZI=0\quad\Longleftrightarrow\quad
 \operatorname{Hom}_B(L,Z)\longrightarrow\operatorname{Hom}_B(Q,Z)
                   \text{ 为同构}.                                 \tag{2}
\]
即 $Q\to Z$ 全杀 $R$。用 $Q$ 是有限自由模的直和项，写成 $Q\to B\to Z$ 的和即可。$C$ 模间的任一短列相对正合。反过来，相对正合列两端若属于 $C$，则由 (2) 比较维数，中项亦属于 $C$。这给出一次扩张的识别。

设 $N\twoheadrightarrow N'$ 为 $C$ 模满射，固定 $C$ 模 $M$。用 (1) 将 $M$ 对 $N'$ 的任一相对扩张写成沿 $P_1\to N'$ 的推出，因为 $P_0$ 可向扩张中项提升。再由 $P_1$ 的相对投射性把该箭提升到 $N$。提升后的推出仍是相对正合列，因 $L\to M$ 可以先提升到原来的 $P_0$。故
\[
                    \operatorname{Ext}^1_C(M,N)\twoheadrightarrow
                               \operatorname{Ext}^1_C(M,N').
\]
将 $C$ 模嵌入内射模并取商，长正合列即给 $\operatorname{Ext}^2_C=0$。证毕。

## 2　对稳定等价的应用

设 $A,B,F,X_i,\mathcal D$ 如[两次取迹稿](StAR-tame-two-traces-2026-12-27.md)，$\mathcal D$ 有限，删掉半单与稳定孤立块。记 $D=\bigoplus_{Z\in\mathcal D}Z$，任选整数 $u$，用实际等价 $G=F\Sigma^u$，取 $L=G D$ 的约化代表。则 (1) 成立。具体地，拉回任一约化模到 $Z$，取三角
\[
      \Omega LZ\to RZ\to Z\to LZ
\]
（此行 $RZ,LZ$ 表示迹及其商）。将右逼近 $RZ\to Z$ 的稳定像补投射到普通满射，令补投射维数在所有代表中极小。核无投射，否则把投射核项在中项中分裂掉再作直和分解，可减少补项。核的稳定类等于 $G\Omega LZ$。对此最后一步，先分出原箭中源端被杀的项和目标端没有达到的直和项，余箭的核对象由极小弱核决定，目标端缺项另贡献它的合痕。等价保持这些对象，保合痕只在对象层使用，见[切分复核 §§2、4](StAR-tame-split-2026-12-27.md)。稳定逼近推出普通相对满，因为经投射分解的箭可沿满射提升。于是 (1) 成立。

§1 给出
\[
       C_u=B/\operatorname{tr}_{B}(F\Sigma^{u-1}D),\qquad
       \dim\operatorname{Ext}^1_{C_u}(T_i,T_j)
                       = N^{\Omega^u X}_{ij}.                       \tag{3}
\]
确实相对一次扩张的连接箭在预合成从 $GD$ 来的每支稳定箭后为零。其在 $A$ 上的对应箭恰经过 $Y_i\to LY_i$，其中 $Y=\Omega^u X$。再利用 $\Omega LY_i$ 来的箭全部进入 $RY_j$，得到两次取迹稿 (1)。无需等价在箭上与移位交换，只用移位对象的对应和同一组复合的消零。维数由不可分解源的端环模长度恢复。

特别地，$u=1$ 用的理想是 $FD$ 本身的迹。若 $N$ 是 $C_1$ 模，则 $p_B(FZ,N)=0$ 对 $Z\in\mathcal D$ 全成立，反向也成立，由迹的定义即可。又 $S_v,\Omega S_v\in\mathcal D$。令 $M=F^{-1}N$，$N$ 无投射项时有
\[
      [M]=\sum_i[N:T_i][X_i],\qquad
      [\operatorname{soc}M]=\sum_i[N:T_i][\operatorname{soc}X_i].     \tag{4}
\]
第一式由[tame 第 17 稿 (1)](../../tame/17-before-cartan.md)的逆向组成公式及 $p_B(FS_v,N)=0$。第二式用 $p_B(F\Omega S_v,N)=0$ 以及 (2) 的同一计算，可知 $\operatorname{Hom}_B(FS_v,N)=\operatorname{Hom}_B(P(FS_v),N)$，前者也是稳定 Hom，取维数即得。这里用到 $B$ 自入射保证 $\operatorname{tr}\Omega(FS_v)$ 由覆盖关系的系数给出。

## 3　tame 的限制

$B$ tame 时，$C_u$ 仍 tame 或表示有限。令 $N$ 记 (3) 的箭矩阵，则
\[
                   I-\tfrac12(N+N^{\mathsf T})\succeq0.              \tag{5}
\]
为完整起见，基本遗传代数的投射根基是投射，逐个按顶分解，沿非零箭严格减小投射长度。故无圈，按路径得到基。路径代数的维向量 $z$ 表示空间维数为 $z^{\mathsf T}Nz$。若 $z\ge0$ 且此数超过 $z^{\mathsf T}z$，用任意高倍 $r z$ 得二次增长的超额。tame 对各维数的不可分解表示只需有限族一参数和有限例外，分解直和后加上基变换群，维数至多 $r^2 z^{\mathsf T}z + r\sum z_i$，矛盾。由齐次性先得非负有理向量，再取极限，最后逐分量取绝对值即得全部实向量。

一般 tame $A$ 的实际输入中，$B$ 的表示型传递依据[四例稿 §2](StAR-tame-four-examples-2026-12-27.md)所列的外部结果。仅用相对正交及补滤过时，不应引用 (3)–(5)。即使给出全部 $C_u$，其单模数仍为 $s(B)$。本命题的用途是 (5) 对实际迹矩阵的限制。

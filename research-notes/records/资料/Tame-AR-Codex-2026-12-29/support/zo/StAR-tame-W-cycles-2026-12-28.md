# 正交限制的误差箭在方向有向圈上必须逐件配对

项目 2，2026 年 12 月 28 日。独立研究稿，待复核。下面使用[旗稿 §§4–6](StAR-tame-W-flags-2026-12-28.md)及其前置输入。对自己配自己的同一二元轨，和 tame [第 251 稿](../../tame/251-paired-error.md)重合。这里允许不同的轨、若干不同方向及额外的可表测试。取全体 (B) 管，假设有非周期对象及非 (B) 管，计算在已知 tame 端内做。$M_X=H(-,X)|_{\mathcal W}$，$\mathcal A$ 表示自然变换，$\Phi$ 表示经有限可表分解的理想，$B=\mathcal A/\Phi$。$\mathbb S=\Sigma\tau$。

## 1　方向有向圈

取有限批实际混合对象的限制，各自是非固定的秩一不可分解项。去重得集合 $\mathcal D$。只假设
\[
                   \Phi(D,D')=0\qquad(D,D'\in\mathcal D).
\]
可取同一实际系统的单位置混合标号。令 $c(L,N)=\dim\Phi(L,\tau N)$。以正规化方向为顶点，每当 $c(D,D')>0$ 就从 $D$ 的方向向 $D'$ 的方向画一支箭，保留两个端点所用的项。允许自环。按通常的普通模一次扩张约定，$c(D,D')$ 是从 $D'$ 到 $D$ 的一部分，故有向图在这里取反向。

**定理。** 在方向互异的有向圈 $i_1,\ldots,i_h,i_1$ 上，设箭为 $P_j\to Q_{j+1}$，其中 $P_j,Q_j$ 均在方向 $i_j$，下标模 $h$。则
\[
\begin{split}
 c(P_j,Q_{j+1})&=1,\\
 c(P_j,D)&=[D=Q_{j+1}],\qquad c(D,Q_{j+1})=[D=P_j]
                       \quad(D\in\mathcal D).
\end{split}                                                         \tag{1}
\]
$P_j,Q_j$ 可以相同，但不能互为平移。$\mathcal D$ 中也不含它们的相反项。对任意与全部 $P_j,Q_j$ 双向 $\Phi$ 正交的可表 $L$，
\[
                    c(P_j,L)=c(L,Q_{j+1})=0.                       \tag{2}
\]
因此对整套实际系统，这些混合标号在相应方向上不允许另接被删单模。若 $P_j=Q_j$ 则两向均被封住。允许 $h=1$ 而两端是不同的轨。

## 2　同时扰动各方向的箭

记 $P=\bigoplus_j P_j$，$Q=\bigoplus_j Q_j$，两者分别由实际混合对象 $X,Y$ 实现。对角端环均为 $O_j=k[[t_j]]$，异方向的 $P_j$ 间及 $\tau Q_j$ 间的自然变换全零，因其 $B$ 格及 $\Phi$ 都零。逐点选[旗稿](StAR-tame-W-flags-2026-12-28.md)的格。取
\[
         u_j:P_j\to\tau Q_j,\qquad
         f_j\in\Phi(P_j,\tau Q_{j+1})\setminus0 .
\]
$u_j$ 模 $\Phi$ 为 $t_j^m$，$m$ 充分大。可令 $u_j t_j=t_j u_j$，两侧的参数分别取靶与源的对角箭。具体地，把任一较低阶提升左乘足够高的参数幂，以消去两乘法的有限维误差。左右参数在各有限维误差上交换且幂零。故 $f_j$ 也可取成被左右参数都杀掉的非零元。

在同一对实际源靶上实现
\[
                v_\lambda=\operatorname{diag}(u_j)
                                      +\sum_j\lambda_j f_j:
                              P\longrightarrow\tau Q,\qquad
                         \lambda_j\in k^\times.                     \tag{3}
\]
这里对实际靶 $\tau Y$ 先作固定充分多次选管评价。由 tame 第 233、236 稿的有限精度稠密性，可令一支实际箭在所有点的模 $\Phi$ 值都为赋值 $m$。异方向在商内没有交叉项，各靶端环的单位使这些块恰为 $t_j^m$。经此识别，余下任意 $\Phi$ 差均可沿实际经 $\mathcal W$ 分解的箭补齐，见 tame 第 240 稿 (1)。因此实际源靶同构类固定。由各点满秩及一般像的秩识别，纤维只有选管和正交管项，正交管部分记 $R_\lambda$。其约化普通维数一致有界。纤维首箭给出 $a_j\in P_j(R_\lambda)$。

## 3　读回参数

对任一限制项 $L$ 或可表函子，限制长正合列及 $\Phi$ 对偶给
\[
\begin{split}
 \dim L(R_\lambda)={}& q_v(L)
   +\dim\operatorname{coker}[\Phi(\tau Q,L)\to\Phi(P,L)]\\
   &+\dim\operatorname{coker}[\Phi(L,\tau P)\to\Phi(L,\tau^2 Q)],\\
 q_v(L)={}&\dim B(P,L)/B(\tau Q,L)\bar v .                          \tag{4}
\end{split}
\]
第二个余核用后接 $\tau v$，来自 $\mathbb S\Omega=\tau$。可表项的 $q_v$ 为零，且对偶用普通稳定 Serre 配对和 Yoneda。此为 tame 第 240 稿 (2)(5) 及第 251 稿 (3) 的直和版。

取 $L=P_j$，两个余核均零。只在自己的方向有 $B$ 项，故
\[
                   P_j(R_\lambda)=O_j a_j\simeq O_j/(t_j^{m+d_j})
\]
其中 $d_j$ 是 $B(\tau Q_j,P_j)$ 的格指数，取 $m$ 大使长度正。每个点值只在 $R_\lambda$ 的一个不可分解项上非零。又 $f_ja_j\ne0$。否则把 $f_j$ 补成从 $P$ 出发的箭，因消去首箭，按内射性经 $v_\lambda$ 分解。其后因子模 $\Phi$ 为零，因各点分式可逆。后因子属于 $\Phi(\tau Q,\tau Q_{j+1})=0$，矛盾。因此
\[
                u_{j+1}a_{j+1}=-\lambda_j f_j a_j\ne0 .
\]
这些式子使各 $a_j$ 全由同一项支撑。其余直和项到实际源的箭为零，由 Yoneda 得出，故其悬移会裂入混合的实际靶，矛盾。于是 $R_\lambda$ 不可分解。

在 $R_\lambda\simeq R_\mu$ 下，两套 $a_j$ 相差各个 $O_j$ 的单位。代入上式，$u_{j+1}$ 可与参数换位，$f_j$ 只保留单位的常数。于是 $\lambda_j,\mu_j$ 相差相邻两个非零常数的比，绕一周得 $\prod_j\lambda_j=\prod_j\mu_j$。因此出现无穷多个有界维数的不同不可分解。由 tame 的逐维齐次性，可取其中一个满足 $\tau R_\lambda\simeq R_\lambda$。

## 4　用固定纤维比较两种点值

取 $L$ 与 $P,Q$ 双向 $\Phi$ 正交，先取单件不可分解。对 (4) 在 $L$ 与 $\tau L$ 比较。$L$ 处两个余核的靶为零，$\tau L$ 处两个余核的源为零。用 $\Phi(\tau L,\tau^2 Q)\simeq\Phi(L,\tau Q)$，得到
\[
 \boxed{\quad
       c(P,L)+c(L,Q)=q_v(L)-q_v(\tau L)
            =\sum_j\langle l_{P_j}+l_{Q_j},l_L\rangle .
 \quad}                                                              \tag{5}
\]
$l$ 为各二元轨上的有向重数差，可表时为零。最后等式由旗的相邻两位置直接算出。固定项不动。对秩一 $L$，每个支撑点上 $q_v$ 的贡献为 $m+\delta(\tau Q_j,L)-\delta(P_j,L)$，其中 $\delta$ 是有向箭格指数。一个二元轨自身的两对角指数均零，交叉指数均一，对其他轨两项指数相同，故差恰为上式。

将 $L$ 取遍 $\mathcal D$。若某方向两项相反，右端在 $L=P_j$ 为零，左端已有一项正值，矛盾。同理不许出现任一端点的相反项。将 (5) 对 $\mathcal D$ 求和，右端恰 $2h$，左端已有每支圈箭各两次正整数贡献。逐件取等正好给 (1)。可表时直接给 (2)，注意不必假设 $\tau^2 L=L$。证明完毕。

## 5　计数边界

这是对整批标号的有向圈约束。能消去同方向不同二元轨之间的分叉，也能消去跨方向回路上的额外入出误差。尚未将跨方向无圈箭、经正交顶点转接的路径或两个系统间的差额计入同一个总数。没有把一般像的箭和 $\Phi$ 箭混同。

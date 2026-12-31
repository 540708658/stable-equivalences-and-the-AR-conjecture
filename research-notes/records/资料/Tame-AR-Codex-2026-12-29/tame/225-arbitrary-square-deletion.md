# 平移平方保持的任意删点集合，增长率差的精确区间式

2026 年 12 月 28 日。实际基本连通表示无限 tame 自入射代数 $A$，代数闭域，普通右模。$\mathcal O$ 是普通单模中的一组，满足
\[
                 \nu\mathcal O=\mathcal O,\qquad
                 \tau_A^2\mathcal O=\mathcal O .
\]
保留角 $D=eAe$ 非空。允许内部箭、重数、保留端与删点间任意箭及多种轨长。由于 $\mathcal O$ 有限，该批全周期，因而可使用第 166 稿。这里不限于 (B) 管，亦不要求标号逐件被平移平方固定。

## 1　公式

按第 166 稿把原端方向嵌入角内方向，在其余方向补 $\kappa_i^A=0$。$W=\bigoplus_{j\in\mathcal O}e_j A e$，保留其在各表示无限块上的项。第 84、164 稿保证这些项位于 (B) 管。对各管用第 224 稿 (1)，以 $N_C$ 计 $W$ 各项内出现的不同子区间，按起点模管秩和长度取并集。置
\[
                  \eta_i=\sum_{C:\,i(C)=i}\frac{N_C}{r_C^2}.
\]
此和只有有限项非零。则
\[
 \boxed{\qquad \kappa_i^D-\kappa_i^A
                 =\frac{\eta_i+\eta_{\sigma i}}2,\qquad
     \sum_i \kappa_i^D-\sum_i\kappa_i^A
                 =\sum_C\frac{N_C}{r_C^2}.\qquad}                   \tag{1}
\]
这是一般有内部箭的版本。若第 221 稿条件成立，各 $W_j$ 是不同齐次管的口，右侧为 $|\mathcal O|$，回到第 223 稿。一般情形不得预先将右侧认作删点数。

## 2　任意周期删点的中间延拓

先给第 220 稿 (4) 一个更短且适用范围更广的证明。$\mathcal O$ 暂只需 $\nu$ 稳定且各项周期。对任一批保留方向 $J$，全部角模 $V,Y$ 有
\[
               \epsilon_J^A(KV,KY)=\epsilon_J^D(V,Y).              \tag{2}
\]
$d_J$ 第一项直接由 $K$ 稳定全忠实及第 166 稿同一箭的秩对应。取
\[
                 L\to F V\to K V\to\Sigma L,
\]
$L$ 为外点模。施 $\tau_A$ 后取 $H(KY,-)$。末项 $H(KY,\mathbb S L)$ 为零，因为 $H(L,KY)=0$，普通底不含外点。故
\[
                  H(KY,I\tau_D V)\twoheadrightarrow H(KY,\tau_A K V).
\]
后接箭在全部原方向上一般可逆，因 $L$ 周期，故在一般像商上还单。用第 220 稿 (1) 得第二项也相等。该证明不要求 $K$ 与 $\tau$ 逐件交换。

## 3　同一个真实对象的左右逼近

恢复 $\tau_A^2\mathcal O=\mathcal O$。令
\[
        \Phi=K^{-1}\Omega_A^4 K,\qquad
        \Psi=K^{-1}\tau_A^2 K=\Phi\nu_D^2 .
\]
因为 $\Omega_A^4\mathcal O=\mathcal O$，$K$ 的像由零次双向正交给出，两者都是角稳定范畴的加性自等价。在非周期对象上均与 $\tau_D$ 交换到对象同构，因加性等价保极小几乎分裂箭及平移，非周期部分没有稳定孤立对象。特别它们保无周期项的对象。

任取无周期项 $V$，记 $X_t=\Omega_A^t K V$，$Z_t=X_t e$，$V'=\Phi V$。有
\[
     X_1=I\Omega_D V,\qquad X_3=F\Sigma_D V',\qquad
            Z_1=\Omega_D V,\qquad Z_3=\Sigma_D V'.
\]
两个相邻普通投射盖的限制给
\[
   Z_2\to P_1\xrightarrow{u}Z_1\to\Sigma_D Z_2,\qquad
   Z_3\xrightarrow{v}P_2\to Z_2\to\Sigma_D Z_3,                     \tag{3}
\]
其中 $P_1,P_2\in\operatorname{add} W$，稳定地忽略内点投射。若有表示有限直积块，可把整个计算投到全部表示无限块之和，因为 $Z_1,Z_3$ 在其余块均零。

$u$ 是右 $\operatorname{add}W$ 逼近。事实上任意 $W_j\to Z_1$ 可由余诱导伴随写成 $e_j A\to X_1$ 的限制，再经普通投射盖分解。内点投射限制为角内投射。对偶地 $v$ 是左逼近，因为 $X_3=F Z_3$，$X_3\to P(X_2)$ 是到内射模的单射，任意 $Z_3\to W_j$ 的诱导伴随可延拓至该模。没有用到外点商半单，也没有要求这两个逼近在角内仍极小。

对 (3) 从两面应用第 224 稿，$B=[Z_2]_{\rm np}$ 同时是右逼近余锥的合痕及左逼近前项的悬移。因此
\[
\begin{split}
 \epsilon_D(B,Y)
   &=\epsilon_D(\Omega_D^2 V,Y)-h_D(\Omega_D Q^+(\Omega_D V),Y),\\
   &=\epsilon_D(\Sigma_D^2 V',Y)+h_D(Q^-(\Sigma_D V'),Y).
\end{split}                                                         \tag{4}
\]
$Y$ 无周期项，$\epsilon_D$ 取角内全部方向。此处已分别扣掉 $Z_2$ 中所有周期项，用的是 (3) 所给的同一个 $Z_2$。同时 (3) 或两条有效三角给 $b^D(\Phi V)=b^D(\Omega_D^4 V)$，故
\[
                           b^D(\Psi V)=b^D(V).                      \tag{5}
\]

## 4　平衡口位置再读出系数

下文在角内略去下标 $D$。在 (4) 代入 $V=\nu^2 X$ 并将第二变量作相应移位，得到
\[
\begin{split}
 \epsilon(\Psi X,Y)
      ={}&\epsilon(\tau^2 X,Y)\\
        &-h(\Omega^3 Q^+(\Omega\nu^2 X),Y)
         -h(\Omega^2 Q^-(\Sigma\Psi X),Y).                          \tag{6}
\end{split}
\]
取所有支撑 $W$ 的管秩的公倍数 $l$，空集时取一。$X,Y$ 各自取 $l$ 个连续平移之和。这样在所涉各管及其移位每个口 $U_a$ 上
\[
                        h(U_a,X)=b_{i(C)}(X)/r_C.
\]
也适用于任意 $\tau^t\Psi^n X$，由交换性和 (5)，以及 $\Omega,\Sigma,\nu$ 移位后的相应方向。对 $Y$ 同理。

令 $i=i(C)$。第一个扣项中 $Q^+$ 在 $C$ 的区间总长为 $N_C b_{\sigma^3 i}(X)/r_C$，因为 $\Omega\nu^2$ 在方向上按 $\sigma^{-3}$ 作用。$\Omega^3$ 后每一单位的区间长度贡献 $b_{\sigma^3 i}(Y)/r_C$。第二扣项中用
\[
 h(\Sigma\Psi X,U_b)=h(U_b,\nu\Psi X)
                         =b_{\sigma^2 i}(X)/r_C ,
\]
及 $\Omega^2$ 后每单位贡献 $b_{\sigma^2 i}(Y)/r_C$。$W$ 为 $\nu$ 稳定，故 $\eta_{\sigma^2 i}=\eta_i$。于是两个扣项合并恰为
\[
                       \sum_i(\eta_i+\eta_{\sigma i}) b_i(X)b_i(Y).
\]
迭代 (6)，中间每步同时平移不改变这个值，得
\[
       \epsilon(\Psi^n X,Y)=
          \epsilon(\tau^{2n} X,Y)-
               n\sum_i(\eta_i+\eta_{\sigma i}) b_i(X)b_i(Y).         \tag{7}
\]

## 5　分别测试原端及新增方向

按每个 $\sigma$ 轨取第 175 稿的实际对象，去掉周期项，再作上节的 $l$ 个平移之和，取 $X=Y$。它的支撑只在该轨且不空。右侧第一项除以 $n$ 的极限为 $2\sum_i\kappa_i^D b_i(X)^2$，由第 182、184 稿的联合平移率。

若该轨丢失，$KX$ 在原端周期，$\Psi^n X$ 仅有有限种对象类，(7) 左边除以 $n$ 后趋零。若该轨保留，(5) 保证两变量都只用此保留轨，故 $\epsilon_D$ 在这里等于其保留部分。由 (2) 得
\[
              \epsilon_D(\Psi^n X,X)=
                        \epsilon_A(\tau_A^{2n}KX,KX).
\]
极限改为 $2\sum_i\kappa_i^A b_i(X)^2$。两个增长率沿该轨恒定，$\eta_i+\eta_{\sigma i}$ 同样恒定。消去非零平方和，即得 (1)。

## 6　计数中还缺的量

现有严格等式
\[
 \big(s(A)+\sum_i\kappa_i^A\big)
      -\big(s(D)+\sum_i\kappa_i^D\big)
           =|\mathcal O|-\sum_C N_C/r_C^2 .                         \tag{8}
\]
该差不含未知的边界秩。它只数角外投射限制在管上的不同子区间。零限制、同管重合、长区间和表示有限部分仍可能使它偏离零。要将 (8) 用于一般计数，尚须比较实际删点数与区间权重，并处理不能同时选择同一角的问题。

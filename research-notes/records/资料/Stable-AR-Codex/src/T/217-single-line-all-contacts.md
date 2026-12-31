# 同一端点的全部接触共用一条线，核的最大角外商只可能漏末层一件

2026 年 12 月 28 日。取一套实际系统，$S$ 为其一件分叉端点单模，按第 208、214 稿假设 $b(S)=e_i$ 及所用长臂的不可约箭有 (B) 锥。设有一支普通箭 $S\to P$，$P$ 为非 (B) 周期单模。记 $\mathcal O$ 为本系统全部非 (B) 周期单模，$e$ 为保留顶点和，$\Lambda$ 为实际基本代数。沿用第 215 稿 $L_S,M_S$。在对象上写
\[
          D=\Theta_i^{-1}S,\qquad A_*=\Theta_i^{-1}FS,\qquad
          F=T_C\tau .
\]
这里 $C$ 是第 208 稿的主管。所有实际普通箭均在本系统一侧作，$H$ 为稳定 Hom。在另一端用同构类的计算只需普通加性等价。

## 1　全部商模的提升判据

第 210、214 稿给出二维的 $H(D,S)$，且在其中
\[
     kq=\operatorname{rad}^{\infty}(D,S)
\]
恰是一条不在任何 (B) 口丢秩的例外线。这里也可在 $D,S$ 直接重复第 214 稿的有限路径计算，两者是同分支同符号的端点，$D$ 比 $S$ 早 $r_C$ 步。取任一非零 $q$，普通代表是满射且唯一，因约化源到普通单模没有非零过投射箭。记 $U=\ker q$，它是无投射项的非 (B) 周期对象。

对任一非零商 $Y$ 属于 $L_S$ 的商格，取 $f:Y\to S$ 为其顶投影。则
\[
 \boxed{\quad
 \operatorname{im}\big[\operatorname{Hom}_\Lambda(D,Y)
                     \xrightarrow{\,f\circ -\,}\operatorname{Hom}_\Lambda(D,S)\big]
    =
 \begin{cases}
 H(D,S)&Y=S,\\
 0&Y=A_*,\\
 kq&\text{其余}.
 \end{cases}\quad}                                                  \tag{1}
\]
三种情况下该箭均单。

证明。每个 $P'\in\mathcal O$ 满足 $h(D,P')=h(S,P')=0$，因为一般变换在这类周期测试上不改 Hom。故普通顶 $D$ 无 $\mathcal O$ 项，$D$ 到 $\ker f$ 无非零普通箭。这给单性，也使 $D\to Y$ 的过投射箭全零。进一步，任何非零 $D\to Y$ 的复合在 $H(D,S)$ 非零，在方向 $i$ 上一般非零，由第 210 稿。故 $h(D,Y)=d_i(D,Y)$。

第 215 稿给 $c_i(Y,S)=0$，全部商使用同一主管位置。除去 $S,A_*$，其余商在别的对，故 $c_i(S,Y)=1$ 及 $c_i(D,Y)=0$。这样的 $Y$ 不在给定端点的分支上，因此唯一的非零一般像直线复合后在无限根基内。$A_*$ 满足 $c_i(D,A_*)=1$，故无非零箭。这证明 (1)。特别每个非零提升都是普通满射，因为它命中靶的整个单顶。

移至给定另一实际端时，只需把 $D,S$ 和这条无限根基线当作同构类、加性子群搬运。普通 Hom 及其标量仍在所取实际端内计算。第 210 稿中向前箭的共同一般核为零这一性质可由所有 (B) 管的联合求值核读出。

## 2　核的最大角外商

对模 $V$ 记 $\bar V=V/Ve\Lambda$。有一个可能的末层修正
\[
\boxed{
\begin{array}{ll}
 L_S\not\simeq A_*:
       &\bar U\simeq M_S,\\[1mm]
 L_S\simeq A_*:
       &\bar U\simeq M_S/\operatorname{soc}M_S,\qquad
                  \operatorname{soc}M_S\simeq\operatorname{top}M_S
                                 \text{ 是同一个单模}.
\end{array}}                                                         \tag{2}
\]
第二行只在第一层恰有一支箭时可能。

事实上 $D/Ue\Lambda$ 是 $S$ 被 $\bar U$ 扩张的模。其顶无 $\mathcal O$ 项，又含且只含一份 $S$，所以是 $L_S$ 的非零商。它恰是 (1) 中 $q$ 能提升的最大元，因为任一提升把 $U$ 送入 $\ker f$，故杀掉 $Ue\Lambda$。反向从此商再投影即可。若 $A_*$ 不出现就得到第一行。若它出现，第 215 稿使它必为最大元 $L_S$，而它以外的全部商有唯一最大元。因此 $M_S$ 只有一个极小非零子模，即简单底，且 $\bar U=M_S/\operatorname{soc}M_S$。对每个 $P'\in\mathcal O$，有
\[
  [\operatorname{soc}M_S:P']
     =h(P',A_*)=h(P',\tau S)
     =\dim\operatorname{Ext}^1_\Lambda(S,P')
     =[\operatorname{top}M_S:P'] .
\]
这里 $T_C,\Theta_i$ 保持非 (B) 测试，末式用第 215 稿的向上覆盖。得 (2)。

特别，即使第二行发生，所漏末层的字母在第一层已经出现。确实 $A_*$ 不可能本身为长度二的商，因第 214 稿及第 215 稿每个长度二的商与 $S$ 在不同对。因此有**不同标号集合**的精确等式
\[
                \operatorname{supp}\bar U=\operatorname{supp}M_S . \tag{3}
\]

## 3　同一条线检测全部一次接触

若 $\operatorname{Ext}^1(S,P')\ne0$ 且 $P'\in\mathcal O$，取长度二的商 $Y$，连接箭 $\delta:S\to\Sigma P'=\mathbb S\tau^{-1}P'$。则
\[
        \boxed{\qquad H(\tau^{-1}P',q)=0,\qquad
                       h(\tau^{-1}P',S)=1 .\qquad}                 \tag{4}
\]
第二式由第 215 稿。由 (1) 有 $\delta q=0$，而任何非零 $\tau^{-1}P'\to S$ 与 $\delta$ 的 Serre 配对均非零，故得第一式。又 $h(\tau^{-1}P',D)=1$，第 210 稿的 (B) 线在这个测试上可逆。所以同一个一次因子对应全部直接接触的唯一特征值。在已知端的多项式模型中，这一线所有充分高次幂同时给出第 212 稿的非 (B) 秩二管口及各 $P'$ 的两向零、非零检验。对给定另一实际端，可将 (4) 的零复合及对象维数搬回已知端做此计算。

(3) 回收的是一个端点可接触的全部标号，仍需跨端点排重。对同一个端点，仅数例外线并不能把长度层或不同字母数恢复出来。这里没有断言存在两支接触的实际例子，也没有把全部非 (B) 口都当作标号。

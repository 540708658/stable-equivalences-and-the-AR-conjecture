# 把中项指数延拓到全部相对移位

2026 年 12 月 28 日。承接[第 282 稿](282-orthogonal-cones.md)的一次扩张匹配。下文只需该稿与第 275、278 稿的输入，不用增长假设和第 294 稿的独立性。

令 $\mathcal G$ 是有限的、对 $\nu$ 封闭的不可分解项清单，两项间只要至少一项非可表即要求 $\Phi$ 为零。允许其中有有限可表，彼此间不要求 $\Phi$ 为零，非可表项只含已配对秩一及秩二。实际单模的可见限制的全部不可分解项与正交单模的可表合在一起便是一例。用 $\phi=\dim\Phi$，$A(P,T)=\phi(P,\tau T)=\phi(T,\Sigma P)$，箭方向为 $T\to P$。$\Sigma^2=\tau^{-1}\nu$，$\mathbb S=\Sigma\tau$。

## 1　无须在端点正交的指数公式

设 $P,T\in\mathcal G$ 是秩一项，$A(P,T)>0$。按第 282 稿取一次扩张
\[
         \cdots\to\Omega T\longrightarrow P\xrightarrow i C
                          \xrightarrow q T\to\Sigma P\to\cdots.
\]
$C$ 为秩二项或一对搭档的直和，$\tau C=C$，同 $\mathcal G$ 双向 $\Phi$ 零。以下只要求 $L$ 满足 $\Phi(C,L)=\Phi(L,C)=0$。则
\[
 \boxed{\quad l_P(L)+l_T(L)
       = A(L,T)+A(P,L)-\phi(P,L)-\phi(L,T).\quad}                 \tag{1}
\]
特别 $L$ 可为 $\mathcal G$ 中任一项的任意移位或平移。确实 $\Phi(\mathcal G,C)=\Phi(C,\mathcal G)=0$，由 $\tau C=C$ 也可同时在 $\mathcal G$ 端施加任意平移，Serre 对偶又处理一步悬移，再用 $\nu$ 稳定性。若 $L$ 含可表项，$l$ 在该项上取零。

证明。因 $\Phi(\Omega C,L)=0$，对偶地 $\Phi(L,\Sigma C)=0$，故第 282 稿 (5) 的两行换成
\[
\begin{split}
 0\longrightarrow B(T,L)\longrightarrow B(C,L)
        \longrightarrow\mathcal A^+(P,L)\longrightarrow
                                      \Phi(\Omega T,L)\longrightarrow0,\\
 0\longrightarrow B(L,P)\longrightarrow B(L,C)
        \longrightarrow\mathcal A^+(L,T)\longrightarrow
                                      \Phi(L,\Sigma P)\longrightarrow0.
\end{split}                                                        \tag{2}
\]
左端例如第一行，所有 $\Phi(T,L)$ 经 $q$ 前合后消失，反向包含由分式满秩给出。右端由长正合列，因连接箭经有限可表分解。把第三项投到 $B$ 后，可能同时失去中间正合和右端满性。第三项的核在第一行长 $\phi(P,L)$，故右端余核维数减中间同调维数恰为 $\phi(\Omega T,L)-\phi(P,L)$。第二行同理。取分式分裂格短正合列与这两列的相对指数，分别等于上述两个差。具体可在每列取逐项包含于箭格的公共小短正合格，模去后取有限维 Euler 和。双向相加时行列式改变量仍抵消。由第 275 稿 (2) 及 $\lambda(C)=0$ 得 (1)。这个步骤不能把第三项直接写作 $B$ 再保持正合。

对每个 $N\in\mathcal G$ 取 $L=\Sigma N$。由双向 $\Phi$ 零、Serre 对偶及 $\tau^2 T=T$ 得
\[
 \boxed{\quad A(T,\nu N)-A(N,P)=l_P(\Sigma N)+l_T(\Sigma N).\quad} \tag{3}
\]
这里 $A(\Sigma N,T)=\phi(T,\Sigma^2 N)=A(T,\nu N)$，最后等号用 $\tau^2 T=T$，无需预设 $\tau^2 N=N$。另有 $\phi(P,\Sigma N)=A(N,P)$，顺序不可反。

## 2　同一 Nakayama 轨内的箭

若 $P$ 的 $\nu$ 轨内部有箭，则有唯一 $a$ 使 $A(P,\nu^aP)=1$，$a$ 按该轨长 $q$ 取模。第 282 稿给出每个位置入、出均饱和，别的 $\nu$ 轨或可表项均不能再接。因此 $\bar P=\tau P$ 不在这个 $\nu$ 轨。事实上若在，则所有 $A(P,\nu^iP)$ 都为零。

令 $l$ 为无向位置 $\{P,\bar P\}$ 的 $\Sigma$ 轨长，有限性由 $\nu^qP=P$、$\tau^2 P=P$ 得出。若 $l$ 奇，由 $\Sigma^{2l}P=P$ 得 $\nu^lP=\bar P$，矛盾。故 $l$ 偶，由 $\nu$ 在位置上为 $\Sigma^2$ 及不换号知 $l=2q$。$\Sigma\nu^i P$ 的位置同 $\nu$ 轨全无交，故 (3) 对 $N=\nu^iP,\ T=\nu^aP$ 给
\[
                [\,i=2a-1\,]=[\,i=-a\,]\quad\bmod q.
\]
从而
\[
                  \boxed{\qquad 3a=1\bmod q.\qquad}                \tag{4}
\]
特别 $3\nmid q$。含环时 $q=1$ 也适用。不能仅由一个箭推出 $a=1$。

$\langle\Sigma,\tau\rangle P$ 共有四个 $\nu$ 轨，以 $\Sigma^i P$ 为代表，$0\le i<4$。其中仅原轨能在 $\mathcal G$ 出现。因为第二步的 $\Phi$ 由 $\phi(P,\tau\nu^aP)=1$ 非零，第一步由 $\phi(\nu^aP,\Sigma P)=1$ 非零，第三步在反向同理。其他位置轨的可能性尚待处理。

## 3　中项之间

同一清单内任意多条箭的中项同 $\mathcal G$ 双向 $\Phi$ 零，且各中项之间亦双向为零。用第 282 稿的中间正合 (4) 即可，不要求不同一次扩张在实际代数上可同时选取。每个中项的全部移位、平移与 $\mathcal G$ 的全部移位、平移之间仍双向为零，各中项相互间同理。理由同第一节。若取有限多支箭及它们的 $\nu$ 移动，为得到有限张全移位清单，还要保证中项的 $\nu$ 轨有限。下稿给出这一点及图限制。

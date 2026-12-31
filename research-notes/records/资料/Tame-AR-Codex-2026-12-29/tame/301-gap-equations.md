# 相对平移的误差层与秩一项的隔离

2026 年 12 月 28 日。用[第 300 稿](300-relative-translation.md)的 $\mathcal F,\mathcal Z,\mathcal C,\mathcal B,T$。写 $b(X,Y)=\dim\mathcal B(X,Y)$，本稿 $b$ 不指一般方向的秩。$\eta_X:X\to TX$ 仍指 $\Phi$ 中的通用元。把 $\Phi$ 作为 $\mathcal Z$ 内的理想取幂，只允许在 $\mathcal Z$ 中作中间分解。

## 1　两种有限误差的精确差

对于 $X,Y\in\mathcal Z$，
\[
\begin{split}
       \dim\Phi(X,Y)/\Phi^2(X,Y)&=b(TX,Y),\\
       \dim\big(\Phi(X,Y)\cap[\mathcal F](X,Y)\big)&=b(TY,\mathbb S X),\\
       \phi(T^{-1}X,Y)-\phi(X,Y)&=b(X,Y)-b(TY,\mathbb S X).           \tag{1}
\end{split}
\]
确实前接 $\eta_X$ 给出 $\mathcal C(TX,Y)\simeq\Phi(X,Y)$，其中 $\Phi$ 的像恰对应平方。任一可表分解箭都经通用元，且前接或后接可表分解箭会消去 $[\mathcal F]$。第二式中交空间等于 $\Phi(X,Y)$ 中前接 $\eta_{T^{-1}X}$ 时的核，按第 300 稿 (1) 即得。由 $\Phi$ 的自然完美配对，其维数等于
\[
     \dim\operatorname{coker}\{\Phi(Y,\mathbb S T^{-1}X)
                           \longrightarrow\Phi(Y,\mathbb S X)\}.
\]
此处后接 $\mathbb S\eta_{T^{-1}X}$ 仍为相应的通用箭，像为 $\Phi^2$。用第一式得第二式。最后 $\dim\mathcal C(X,Y)=\phi(T^{-1}X,Y)$，扣去 $\Phi$ 的像即为 $b$，得第三式。这个公式特别区分了有限可表理想本身与它在另一个商里的像。

$T$ 保持 $\mathcal B$ 的箭维数。事实上 (3) 中的表示同构给出 $\eta_Y f=(Tf)\eta_X$ 在 $\Phi$ 中成立。对 $f=\eta_X$ 用与 $\eta_{TX}$ 的比较，在 $\mathcal C$ 中得到 $T(\eta_X)=\eta_{TX}$，因为前接 $\eta_X$ 从 $\mathcal C(TX,T^2X)$ 到 $\Phi(X,T^2X)$ 是同构。故 $T$ 保持 $\Phi$ 的像，诱导 $\mathcal B$ 的自等价。这里 (3) 指第 300 稿的式号。

## 2　实际表中两种非零箭

以下用第 299 稿的实际表，取 $\mathcal E$ 中一条内箭全轨或相连两条跨轨箭全轨，记这部分为 $\mathcal P$。第 299 稿 (1) 各段给出 $T(\Omega T_P)=P$。确实中间表内项到 $T_P$ 是右逼近，因连接箭属 $\Phi$ 且 $\Phi(\mathcal F,\Sigma P)=0$。因此第 300 稿的表示论证适用，无须另作极小化。所有同构类都在 $\mathcal C$ 内取，表外不可分解在取商前后同构类一一对应，因为被除箭在这些对象的根基内。

* 内箭时 $TP=\Sigma\nu^{-a}P$，$T^3P=\mathbb S P$，见第 298 稿。
* 跨轨时写 $Q\to P$ 为最初一支箭。则 $TQ=\Sigma P,\ TP=\tau^{-1}Q$，故 $T^2P=\mathbb S P,\ T^2Q=\mathbb S Q$。

在两种情形分别令 $m=3,2$，则 $\mathcal P$ 对 $T$、$\mathbb S$ 封闭，且
\[
    \Phi^m(X,L)=\Phi^m(L,X)=0\qquad(X\in\mathcal P,\ L\in\mathcal Z). \tag{2}
\]
因为 $\Phi^m(X,-)$ 必经连续 $m$ 支通用箭，复合在 $\Phi(X,\mathbb S X)=0$ 中。入箭版本用反向通用性。特别若对所有 $X\in\mathcal P$ 有 $b(X,L)=0$，则 $\Phi(\mathcal P,L)=0$，由第 1 节及 (2) 逐步提升。对偶亦然。

按 $X\in\mathcal P$ 求和 (1) 末式，利用 $T$ 保持 $b$，得
\[
                  \boxed{\quad
             \sum_{X\in\mathcal P} b(X,L)
                    =\sum_{X\in\mathcal P} b(L,X) .\quad}             \tag{3}
\]
不要求 $L$ 自身有有限轨，也不预设全部正交部分周期有共同上界。

## 3　有限表相邻位置之间

在每个完备点的循环顺序中，把 $\mathcal F$ 的每个配对位置看作一个标记，秩二项的两次出现分开作标记。固定其他有限测试时按第 275 稿排在同一张表中。相邻标记之间称为一段，只有一个标记时从它后面绕到它前面。不同测试之间是否有表内标记，也可直接由所测箭格是否经 $\mathcal F$ 分解判定。

两个表外秩一项 $X,Y$ 在不同位置时，$b(X,Y)$ 是一或零。恰在同点从 $X$ 到 $Y$ 经过的开段没有标记时取一。不同点则为零。事实上格中最短箭能经标记分解恰是有标记的时候。否则经任一该点标记恰多付一步参数，得到次数至少一的全部相对箭。即使该标记属于秩二项，异项常数及一阶以上矩阵均可只选取对应的一行或一列，故可单独通过该位置。若同一位置，$b(X,X)=1$，$b(X,\bar X)=0$，因为任一该点标记已实现到搭档的最短箭。

$\mathcal P$ 在每一段至多有一个位置。跨轨时由第 297 稿给各个同轨位置之间的中项标记，内箭时用第 298 稿第 2 节，循环地在每个位置之后均有中项标记。中项均在 $\mathcal F$。因此 (3) 给出下列结论。

**隔离。** 任一 $\mathcal Z$ 的表外秩一项，只要同 $\mathcal P$ 某一位置在同一段，就是该位置的两件之一。否则该位置的两件均朝同一方向贡献一，且没有任何反向贡献。每个不在 $\mathcal E$ 也不在 $\mathcal F$ 的 $\mathcal Z$ 秩一项，必同全体 $\mathcal E$ 任意移动双向 $\Phi$ 零，因它对每一组的 $b$ 双向为零，可用 (2)。

一件 $\mathcal Z$ 的表外秩二项 $L$ 若有一次出现位于 $\mathcal P$ 所占的一段，则它的另一次出现也须落在同一组 $\mathcal P$ 所占的某段，并且一次在对应位置之前，一次在对应位置之后。两个标记贡献的 $b$ 可按行列分别计算，故 (3) 迫使上述平衡。此处没有据此排除这样的秩二项。

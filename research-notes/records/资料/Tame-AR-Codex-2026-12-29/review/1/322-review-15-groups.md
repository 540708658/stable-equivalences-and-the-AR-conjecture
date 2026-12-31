# T322 独立复核 15　四类箭组、补轨与初始检测表

见 [10 X1–2](322-review-10-extension.md)、[14 I1–5](322-review-14-saturation.md)。以下都按限制项的同构类计算，$\phi=\dim\Phi$，$\mathbb S=\Sigma\tau=\Omega\nu$。只有配对项用 $\bar P=\tau P$ 记搭档。用 $\mathcal G$ 的稳定性和有限性，不假定某方向上的完备点轨可与另一端逐点按普通单模对齐。

## J1　推广的两向指数式，T295:5–38、T282:39–100，通过

对 $\mathcal G$ 内的箭 $T\to P$，即 $A(P,T)=\phi(T,\Sigma P)>0$，X1–2 给出
\[
 \cdots\longrightarrow\Omega T\xrightarrow\eta P\xrightarrow i C
       \xrightarrow q T\xrightarrow{\Sigma\eta}\Sigma P\longrightarrow\cdots ,
 \quad \tau C=C,\quad \lambda(C)=0 .
\]
这里和以下忽略连接箭整体符号。$C$ 同原表双向 $\Phi$ 零，其所有移动也如此。平移可移到固定的 $C$，一次悬移用 Serre 对偶，余下由 $\Sigma^2=\tau^{-1}\nu$。任取与 $C$ 双向 $\Phi$ 零的 $L$，则 $\Phi(\Omega C,L)=\Phi(L,\Sigma C)=0$。对上述列取两向自然变换，得
\[
\begin{aligned}
0&\to B(T,L)\to B(C,L)\to\operatorname{Nat}(P,L)
      \to\Phi(\Omega T,L)\to0,\\
0&\to B(L,P)\to B(L,C)\to\operatorname{Nat}(L,T)
      \to\Phi(L,\Sigma P)\to0.
\end{aligned}
\]
第一行最左除去 $\Phi(T,L)$，因经 $q$ 预合后它必为零，反向由分式满性。最右由 $\eta\in\Phi$ 及下一项中 $\Phi$ 为零。第二行相反。两行第三项换成 $B$ 时 Euler 差需分别减 $\phi(P,L)$、$\phi(L,T)$。用 X2 同一分式分裂取相反方向的格，临时改基的两个指数抵消，故
\[
 l_P(L)+l_T(L)=A(L,T)+A(P,L)-\phi(P,L)-\phi(L,T).
\]
取 $L=\Sigma N,\ N\in\mathcal G$。$A(P,\Sigma N)=\phi(N,P)=0$，$\phi(\Sigma N,T)=\phi(T,\nu N)=0$，$\phi(T,\Sigma^2N)=\phi(T,\tau\nu N)$ 用 $\tau^2T=T$。因此
\[
 A(T,\nu N)-A(N,P)=l_P(\Sigma N)+l_T(\Sigma N).                  \tag{J}
\]
此处只需内部双向零，未用各条箭之间能在普通模范畴同时扩张。

## J2　中项及其移动有限，T295:56–58、T296:5–7，通过

任意两中项间双向 $\Phi$ 零由 X1 的中间正合先测试另一箭的两端再测试中项。$\tau C=C$ 和 $\nu$ 稳定将消失推到所有移动。若同一箭有两中项 $C,C'$，则 $\Phi(\Omega T,P)$ 一维，故两 $i$ 有同核。由内射性有 $h,h'$ 使 $hi=i',h'i'=i$。若无公共不可分解项，则 $h'h$ 在端环根基中，投到 $B$ 后幂趋于零。具体地 M4 的有限格含全部一阶矩阵，后者为双边理想，模去后根基幂零，迭代得任意高阶。而 $(h'h)^r i=i$ 与 $i$ 分式秩一矛盾。双方都是一件秩二或一对搭档，有公共项就已同构。$\nu$ 轨因此有限，$\tau C=C$ 又给全轨有限。这部分不使用 T296 §2 的树结论。

## J3　内部箭，T295:40–54、T317:5–14，通过，含自环

两条原 $\nu$ 轨间在所有相对移动下双向 $\Phi$ 零等价于两向都无一次箭。将相对移位模四算，零步为原消失，第三步由 Serre 对偶，第一步和第二步分别是两向一次箭。这里 $\Sigma^4=\nu^2$ 指在所考察的非可表项上的同构类，配合 $\Sigma^2=\tau^{-1}\nu$ 才能覆盖所有移动。

一条有箭的轨内不能含搭档，否则两向一次箭为零。位置轨长 $l$ 有限，若为奇则 $\Sigma^{2l}P=P$，推出 $\nu^lP=\bar P$，矛盾。因 $\nu$ 在位置上是 $\Sigma^2$ 且不换回同一位置的另一方向，故 $l=2q$，$q$ 是 $\nu$ 轨长。有向全轨分成四条 $\nu$ 轨。箭两端的 $q$ 相同，由 X2 的出入唯一。若 $T=\nu^a P\to P$，取 $N=\nu^iP$，(J) 右端为零，两项分别为 $[i=2a-1],[i=-a]$，故 $3a=1\bmod q$。另三条轨分别在一步、二步、反向一步处有非零 $\Phi$，不能再入原表。该轨入出都已占满，故与别组全移位正交。$q=1$ 给环，$q=2$ 给两个方向的箭，均无例外。

## J4　跨轨箭，T296:27–42、T317:15–28、49–54，通过

若 $T\to P$ 跨两条 $\nu$ 轨，二者各自没有内部箭，故各自全轨内部双向 $\Phi$ 零，由此两全轨不同。取 $N=\nu^iP$ 代 (J)，第二项零，右边亦零，反向箭全无。直接算
\[
 H_j=\sum_{T'\in\langle\nu\rangle T}\phi(P,\Sigma^j T'),\qquad
 (H_0,H_1,H_2,H_3)=(0,0,1,0).
\]
反向条件为 $H_{j-i-1}=0$，故 $\Sigma^i P,\Sigma^j T$ 两轨能共存恰当 $j-i=0,1\bmod4$，说的是两轨之间的正交。相差零时箭仍从 $T$ 侧到 $P$ 侧，相差一时逆向。因两个相邻二元子集的不同平移交至多一，两边合计最多三条。两条时可补入 $\mathbb S^{-1}T=\Sigma\nu^{-1}T$ 的轨，它同原组两轨及其他组双向零。反向补轨同理。三条时是两步路，可按
\[
 T\to P\to\mathbb S^{-1}T\quad\text{或}\quad\mathbb S P\to T\to P
\]
取代表，因 $A(T,\mathbb S P)=\phi(\tau P,T)=A(P,T)$。这个校正对 $q>1$ 不能省去。

若另一全轨接入，以上判别使相邻全轨间任取原有两条 $\nu$ 轨都必有一次箭。由唯一性，第三轨只能续在 $T$ 前或 $P$ 后。以 $P\to N$ 为例，(J) 右边零，给 $\nu N\to T$，即 $N\to\nu^{-1}T$。前接同理。三者皆满，不再有其余端。余下没有箭的即为自由全轨。以上没有使用 T294 的独立性、极大选管、各端在不同完备点或中项须同轨。


## J5　覆盖与检测，T299:24–30、43–47、T317:30–54、T322:27–35，通过

$\mathcal G$ 的所有移动检测整个 $\mathcal W$。若在 $R$ 上评价全零，可见单模在 $R$ 上都为零。每个正交单模由 I4 的单位真包含的商给出，用相邻移位的长列，正交单模也全零。选管单模此前已删。非投射不可分解向单模的非零普通商箭不能经投射分解，否则到投射盖的提升满且分裂。故 $R=0$。各方向有一支，由可见单模的支撑覆盖。双位置单模的限制整体 $\tau$ 固定且 $\nu$ 置换，和 $\mathcal G$ 双向零，故与 $\mathcal G$ 全部移动双向零。若含搭档，I4 给该全轨已命中 $G$，它不会增加非自由轨。

$\mathcal F_0$ 取秩二原项、自由全轨、各中项的全部移动与不可分解项，第三类两轨时含补轨后的中项。由 J1–4 得有限、全移位封闭，内部及同原表所有移动双向 $\Phi$ 零。所有中项若为搭档，仍由 I4 落在自由全轨。用 $\mathcal E$ 表示非自由项的全部移动。每条非自由全轨都能在某支箭作子项，第三类用两步路的中项与末项。故每个 $P\in\mathcal E$ 有
\[
       \cdots\to\Omega T_P\xrightarrow{\eta_P}P\to C_P\to T_P\to\cdots ,
 \qquad C_P\in\operatorname{add}\mathcal F_0,\quad \Omega T_P\in\mathcal E .
\]
分式加性给覆盖。若 $\mathcal F_0$ 在 $R$ 上为零，$\eta_P(R)$ 可逐次满射。它们都在有限非可表清单的幂零理想 $\Phi$ 中，故全部 $P(R)=0$。原表的检测即给 $R=0$。这里不套用 T299 原来关于没有正交单模的分量假设，也不需要其式 (2) 的第二个幂零界。检测蕴含 $\mathcal Z$ 中没有可表项，是后续取纤维的必要输入。


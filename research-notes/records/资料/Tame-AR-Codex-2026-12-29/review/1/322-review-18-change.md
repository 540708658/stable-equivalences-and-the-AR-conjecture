# T322 独立复核 18　换表公式、方向与选择

用 [16 R6–8](322-review-16-relative.md) 的范畴，$\mathcal F$ 是任一有限全移位检测表。所有计算在同一实际端作。T322 §4 用的是非可表项间 $\Phi(L,N)=0$ 的部分，不用普通砖在可表范畴内的范数二结论。以下写 $A^+=\operatorname{Nat}$，$B=A^+/\Phi$。

## V1　左 $\Phi$ 逼近，T303:5–25、T311:5–19、83–87，通过

对有限表的每一项取 $\Phi(L,F)$ 的基，合在一起，再删去冗余直和项得极小左 $\Phi$ 逼近 $a:L\to C$。冗余可按 $u a=a$ 的非单位 $u$ 删除。具体地在 $B(C,C)=A^+(C,C)$ 模参数后作有限维 Fitting 分解并逐阶提升与 $u$ 对易的幂等，或取有限左 $E$ 模 $\Phi(L,F)$ 的投射盖，$F$ 是表基本和。后一构造以 $B(C,F)$ 作投射，直接给出极小性和唯一性。将 $a$ 补零提升为实际 $I$ 箭，按 X1 的两步分裂，得到逐点长正合
\[
      L\xrightarrow a C\xrightarrow f X\xrightarrow p Q=\Sigma L
                 \xrightarrow{\Sigma a}\Sigma C .                   \tag{V}
\]
$0\to C_{\rm frac}\to X_{\rm frac}\to Q_{\rm frac}\to0$ 正合，由 C5 和 X1，$a$ 一般为零。在表内 $F'$ 上，$\Phi(X,F')$ 中任意 $h$ 满足 $hf=0$，故为 $gp$，$g\in\Phi$ 因 $p$ 分式满。$\Sigma a$ 是移位后的逼近，故 $gp=0$。对偶得 $X\in\mathcal Z$。

若 $L$ 不可分解且 $a\ne0$，在内射 $X$ 内延入 $\mathrm{im}\,f=C/\mathrm{im}\,a$ 的内射包，得直和项。其补经 $p$ 单入 $Q$，自身内射故裂。若非零，则 $Q$ 不可分解迫使 $p$ 裂满，与 $\Sigma a\ne0$ 矛盾。因此 $X$ 由 $a$ 决定到同构。$a=0$ 时极小取 $C=0,X=\Sigma L$。故
\[
 v_{\mathcal F}(L)=\lambda(C)-\lambda(X)
\]
随 $\Sigma,\tau,\nu$ 的有向置换移动，在非平凡稳定子下也成立。直和取分块即可。

若 $\Phi(L,N)=0$，以撇号表 $N$ 的列，任取 $h\in\Phi(X,X')$。先由 $hf=0$ 提为 $h=gp$，$g\in\Phi$。又 $p'g\in\Phi(Q,Q')=0$，故 $g=f'd$，$d\in\Phi$ 因 $f'$ 分式单。$dp\in\Phi(X,C')=0$ 得 $h=0$。这对任何相对移动都能应用，只要原两件间相应的 $\Phi$ 零。

## V2　按两变量分开计指数，T311:21–81，通过

各列先取 $C,Q$ 的格，再按分式分裂给 $X$ 取临时格。以 $\delta(U,V)$ 记完整矩阵格相对 $B(U,V)$ 的指数。对 $M\in\mathcal Z$，前接 (V) 得
\[
 0\to B(Q,M)\to B(X,M)\to B(C,M)\to B(C,M)a\to0.
\]
因为 $p$ 分式满，$\Phi(C,M)=0$，中间在格上的零就是实际零，右端按自然变换复合。于是
\[
       \delta(X-C-Q,M)=\dim B(C,M)a .                               \tag{V1}
\]
对 $M=X'$ 记右侧为 $t$，对 $M=C'$ 是 $\phi(L,C')$。

另一变量对 $A^+(Q,-)$ 用撇号列，令
\[
 s=\dim(\Sigma a')A^+(Q,Q'),\quad
 r=\dim p'_*\Phi(Q,X'),\quad k_0=\dim\ker\{f'_*:A^+(Q,C')\to A^+(Q,X')\} .
\]
三项复形的中部正合，左核 $k_0$、右余核 $s$，均加到中项的相对余维差，因左右项的 Euler 符号相同。具体可先在格上取与分式分裂相容的充分小子格短列，向左项及右项选线性截面，右项经中项提升，左项的像和这些提升给中项的截面。模去所得小短列，三项都有限维。取商前每项指数为 $\delta-\phi$。由 $f'$ 分式单，左核全在 $\Phi$ 内，且 $\ker(p'_*|_{\Phi})=f'_*\Phi(Q,C')$。故
\[
\begin{aligned}
 \delta(Q,X'-C'-Q')
 &=k_0+s+\phi(Q,X')-\phi(Q,C')-\phi(Q,Q')\\
 &=s-\phi(Q,Q')+r.                                                   \tag{V2}
\end{aligned}
\]
在所需的 $\Phi(L,N)=0$ 时 $r=0$。若另取 $L=N$ 为有限可表砖，则非零 $p'_*\Phi(Q,X')$ 会使可表砖裂入 $X'$，故该特例 $r$ 亦为零，但以下不使用。

由左逼近 $f'_*\Phi(L,C')\subseteq B(C,X')a$。此子空间正是后者中 $p'$ 的核，因为经 $f'$ 的提升仍属 $\Phi$。维数为 $\phi(L,C')-s$，此处 $s=\dim a'A^+(L,N)$。于是
\[
        e_{\mathcal F}(L,N)=\dim\{p'ga\}=t-\phi(L,C')+s.
\]
将 (V1) 分别用于 $X',C'$，相减再加 (V2)，得
\[
 \delta(X-C,X'-C')-\delta(Q,Q')=e_{\mathcal F}(L,N)-\phi(L,N)
 \qquad(r=0).
\]
反向等式用相同的对象格，即使两个变量有相同项，也先按两份拷贝选格，转置时逐份交换。M4 的改基指数抵消，且逐点 $n(X-C)=n(Q)$。两边均 $r=0$ 时
\[
 \boxed{\ (v_{\mathcal F}(L),v_{\mathcal F}(N))=
 (\lambda(L),\lambda(N))+\phi(L,N)+\phi(N,L)
      -e_{\mathcal F}(L,N)-e_{\mathcal F}(N,L).\ }                  \tag{V3}
\]
符号来自 $\Delta=n\cdot n'-\lambda\cdot\lambda'$。$\Sigma$ 作用置换坐标并可能换号，故源端内积不变。没有删除跨项重数。

## V3　表内坐标和单向复合，T313:30–44、T314:28–39，通过

对 $M\in\mathcal F$，(V1) 给 $\phi(L,M)$，反向 (V2) 取第一变量 $M$ 得 $-\phi(M,\Sigma L)$，因为 $\Phi(M,\Sigma C)=\Phi(M,X)=0$。相加得
\[
 (v_{\mathcal F}(L)+\lambda(\Sigma L),\lambda(M))
       =\phi(L,M)-\phi(M,\Sigma L).
\]
令 $u_{\mathcal F}=-\Sigma^{-1}v_{\mathcal F}$，代 $M=\Sigma P$ 并用 C6，得到
\[
 (u_{\mathcal F}(L),\lambda(P))=(\lambda(L),\lambda(P))
             +\phi(P,L)-\phi(P,\tau L).
\]
此式不要求 $L$ 与 $\mathcal F$ 间正交。另有
\[
 e_{\mathcal F}(L,N)=
     \dim\{\beta a_L:\beta:C_L\to\Sigma N,\;(\Sigma a_N)\beta=0\}.
\]
因为 $A^+(C_L,-)$ 施于撇号列正合，所有这样的 $\beta$ 恰为 $p_Ng$。此描述只依赖两支逼近，换同构或补零不改像。故单个有序复合维数随 $\nu$ 保持，不仅对称和保持。这是处理二圈所需的额外信息。


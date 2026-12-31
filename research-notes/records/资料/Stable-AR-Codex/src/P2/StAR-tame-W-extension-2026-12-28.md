# 经正交部分分解的连接箭及 Euler 差

项目 2，2026 年 12 月 28 日。独立研究稿，待复核。采用[完备稿](StAR-tame-W-completion-2026-12-28.md)的选管和一般像记号。$\mathcal W\ne0$。只在原端的一套三角结构内计算。$\mathcal A(X,Z)=\operatorname{Nat}(M_X,M_Z)$，$\Phi(X,Z)$ 是经有限可表分解的理想，$B=\mathcal A/\Phi$。在式中省略限制函子符号。这里 $e(X,Z)=\dim\Phi(X,Z)$，对两端无选管项时成立。

## 1　精确公式

给定三角
\[
     L\xrightarrow f M\xrightarrow i N\xrightarrow q\Sigma L,
           \qquad L,M\in\mathcal V,\qquad f\in I(L,M).
\]
于是 $N\in\mathcal V$，且 $b(N)=b(M)+b(\Sigma L)$。确实 $H(U,f)$ 及 $H(U,\Sigma f)$ 对每件选管对象 $U$ 均零。取整口和及整层极限分别相加，两者之差按整层公式排除 $N$ 的选管项。记
\[
 \begin{aligned}
 t_f(Z)&=\dim\big(\mathcal A(M,Z)M_f\big),\\
 s_f(Z)&=\dim\big(M_{\mathbb S f}\mathcal A(Z,\mathbb S L)\big),\\
 \delta_f&=[N]-[M]-[\Sigma L].
 \end{aligned}
\]
两维数有限，因 $M_f\in\Phi(L,M)$，以及 $\mathbb S f$ 的相同结论。对所有 $Z\in\mathcal V$，
\[
 \boxed{\begin{aligned}
       e(\delta_f,Z)&=-s_f(Z)-t_{\Sigma f}(Z),\\
       \epsilon(\delta_f,Z)&=s_f(Z)-t_f(Z).
 \end{aligned}}                                                     \tag{1}
\]
这给[限制稿 (2)](StAR-tame-W-restriction-2026-12-28.md)的推广。那里的 $L$ 属于 $\mathcal W$，这里 $L,M$ 可同时为混合对象，$f$ 不必是单箭或满箭。

## 2　有限可表部分的正合性

长列 $M_L\to M_M\to M_N\to M_{\Sigma L}\to\cdots$ 正合。取到内射 $M_Z$ 的自然箭后长列仍正合。有限可表部分
\[
   \Phi(\Sigma L,Z)\xrightarrow{q^*}\Phi(N,Z)
                               \xrightarrow{i^*}\Phi(M,Z)          \tag{2}
\]
**中间正合**。若 $\alpha\in\Phi(N,Z)$ 且 $\alpha M_i=0$，用 Yoneda 取经 $\mathcal W$ 分解的实际代表 $a:N\to Z$。则 $ai\in J(M,Z)$。因 $i$ 在一般口处单，$J(N,Z)\to J(M,Z)$ 满，对偶正是 $D(Z,\mathbb S M)\to D(Z,\mathbb S N)$ 单。故可减去 $J(N,Z)$ 后使 $ai=0$，于是 $a=cq$。$q$ 在一般口处满，故 $c\in I(\Sigma L,Z)$，给出 (2)。

第一箭的核由完整长列知为 $\mathcal A(\Sigma M,Z)M_{\Sigma f}$，因为这全部都属于 $\Phi$。末箭的余核对偶等于
\[
   \ker\big(\Phi(Z,\mathbb S M)\to\Phi(Z,\mathbb S N)\big)
                   =M_{\mathbb S f}\mathcal A(Z,\mathbb S L).
\]
这里有限可表的双边配对是实际 Serre 配对模去 $J$，只用实际箭的相容性。协变自然箭的长列正合可对限制函子逐点对偶再用同样的内射性，或用 $M_Z$ 平坦并将 $M_{\mathbb S M}$ 表成相应左函子的对偶。得到 (1) 第一式。

## 3　恢复一般像部分

把 $Z$ 作所有方向的重复齐次口评价，记 $q_Z^n:Z\to Z_n$。对上述有限批对象 $K$，由完备稿 (2)，充分大 $n$ 有
\[
        h(K,Z_n)=n\sum_j b_j(K)b_j(Z)+\epsilon(K,Z)+e(K,Z).
\]
确实 $d(Z_n,\mathbb S K)=0$，且 $M_{Z_n}\simeq M_Z$。此时前接 $f$ 的实际秩
\[
           \dim H(M,Z_n) f=t_f(Z).
\]
因为输出在 $I(L,Z_n)$ 中，$J(L,Z_n)=0$，可用限制检出。另一方面 $M_f$ 经一件有限可表 $P_R$ 分解，故前接它只需知道自然箭在 $R$ 上的作用。由完备稿 §3 的有限批逼近及目标端的 $q$ 过渡，任一基向量均能在充分大 $n$ 时实现。前接 $\Sigma f$ 同理。普通长正合列给
\[
          \epsilon(\delta_f,Z)+e(\delta_f,Z)
                         =-t_f(Z)-t_{\Sigma f}(Z).
\]
代入第一式得第二式。这里没有在两个无限维箭空间间直接作差。

## 4　对整族实际单模的约束

令 $S$ 是一套实际系统中的混合单模之和。由稳定正交知 $e(S,S)=0$。取闭包 $\mathcal L$，允许有限直和、取直和项及三角 $M\to N\to Y\to\Sigma M$ 的扩张，其中连接箭的合痕 $f:\Omega Y\to M$ 属于 $I$。则 (1) 第一式和 $e(X,Z)=e(Z,\mathbb S X)$ 给
\[
  e(\mathcal L,\mathcal L)=0,\qquad
  \epsilon(N-M-Y,Z)=-\dim\mathcal A(M,Z)M_f\le0
                        \quad(M,Y,Z\in\mathcal L).                  \tag{3}
\]
具体地，第一式先给任一变量的次可加性，另一个变量用对偶。再用 $s_f(Z)\le e(Z,\mathbb S M)=e(M,Z)=0$。换向也有非正缺额，因为
$\epsilon(Z,\delta_f)=-\epsilon(\delta_f,\tau Z)$ 且 $e(\Omega Y,\tau Z)=e(Z,Y)$，于是 $t_f(\tau Z)=0$。最后这项等式应按 $e(\Omega Y,\tau Z)=e(\tau Z,\mathbb S\Omega Y)=e(\tau Z,\tau Y)$ 阅读。

若 $M,Y$ 属于这套系统，且 $Z=M$，$M_f\ne0$，第二式严格。故一个 $I$ 扩张造成的有限方向变动可以大于零，不能把这些扩张当成在整个 $K_\epsilon$ 上可加。相反，$M_f=0$ 时两项都为零。式 (3) 所处理的是有限可表正交，不要求 $\mathcal L$ 的每件对象都为砖。

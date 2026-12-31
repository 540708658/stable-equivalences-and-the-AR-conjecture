# 任意换表后的有限误差也能分成三份，有向 Euler 式保持原方向

2026 年 12 月 29 日。接[第 311 稿](311-change-of-table.md)及[第 338 稿](338-regular-budget.md)。取任一有限的全移位、平移封闭、内部 $\Phi$ 零的限制表 $\mathcal F$，使用第 311 稿的极小左 $\Phi$ 逼近及其全部移动。不要求检测，不要求 $\mathcal Z$ 有限。允许有限可表作 $L,N$。记 $\mathbb S=\Sigma\tau$，$B=\mathcal A^+/\Phi$。

## 1　精确分解

沿用
\[
  L\xrightarrow{a_L}C_L\xrightarrow{f_L}X_L
                    \xrightarrow{p_L}\Sigma L,\qquad
  e(L,N)=\dim\{p_N g a_L:g:C_L\to X_N\}.
\]
写 $\phi' (L,N)=\phi(X_L,X_N)$。则
\[
           \boxed{\quad
    \phi(L,N)=\phi'(L,N)+e(L,\Omega N)+e(N,\tau L).
              \quad}                                                \tag{1}
\]
这是维数恒等式。可以在原空间上同时指出两个相邻的子空间与商，不主张三份都有规范截面。

证明。令 $r(L,N)=\dim p_N\Phi(\Sigma L,X_N)$。第 338 稿第 1 节的两种投影给自然满射
\[
          p_N\Phi(\Sigma L,X_N)\longrightarrow\Phi(X_L,X_N),
                             \qquad p_Nv\longmapsto v p_L .
\]
其核由 $v p_L=0$ 的 $v$ 产生，即 $v=g\Sigma a_L$，这样的 $v$ 自动属于 $\Phi$。故
\[
                        r(L,N)=\phi'(L,N)+e(L,\Omega N).            \tag{2}
\]
在 $\Phi(\Sigma L,\Sigma N)$ 的 Serre 配对中，左端这个子空间的正交补为
\[
        \{u\in\Phi(\Sigma N,\mathbb S\Sigma L):u p_N=0\}.
\]
用第 276 稿在限制直和项上的完美性及对全部自然变换的相容性。消去一次移位，这些正交补正是 $g a_N:N\to\mathbb S L$。任意 $g:C_N\to\mathbb S L$ 均满足 $a_{\mathbb S L}g=0$，因为该箭属于两个表内对象间的 $\Phi$。由长列及内射性，$g$ 经 $p_{\tau L}$ 提升。于是正交补的维数是 $e(N,\tau L)$，结合 (2) 即得 (1)。这也解释了为何两个 $e$ 中不能同时去掉移位。

## 2　解除原先的零次条件

令 $v(L)=\lambda(C_L)-\lambda(X_L)$，按分式短正合列在两个变量各自取适配格。第 311 稿 (4)(5) 及其第 3 节对任意两项已给
\[
 \begin{split}
  &\delta(X_L-C_L,X_N-C_N)-\delta(\Sigma L,\Sigma N)\\
      &\qquad=e(L,N)-\phi(L,N)+r(L,N)\\
      &\qquad=e(L,N)-e(N,\tau L).
 \end{split}                                                        \tag{3}
\]
双向相加，在无未配对项且 $\tau^2$ 固定限制坐标的情形得到
\[
       (v(L),v(N))=(\lambda(L),\lambda(N))
              -e(L,N)-e(N,L)+e(N,\tau L)+e(L,\tau N).             \tag{4}
\]
特别允许两个可表项之间是非零几乎消失箭。这里 (1) 与第一行的格证明本身不需要无未配对项。

## 3　回到实际对象

$U,V$ 为无选管项的实际对象，$L=M_U,N=M_V$。定义
\[
 \begin{split}
     d_{\mathcal F}(U,V)&=d(U,V)+e(N,\tau L),\\
     \epsilon_{\mathcal F}(U,V)&=d_{\mathcal F}(U,V)
                                      -d_{\mathcal F}(V,\tau U).
 \end{split}
\]
只用 $e(\tau L,\tau N)=e(L,N)$ 及第 276 稿，便有
\[
\begin{split}
       h(U,V)&=d_{\mathcal F}(U,V)+d_{\mathcal F}(V,\mathbb S U)
                                                  +\phi'(L,N),\\
       \epsilon_{\mathcal F}(U,V)&=\epsilon(U,V)+e(N,\tau L)-e(L,N).
\end{split}                                                         \tag{5}
\]
$e(\mathbb S L,\tau N)=e(L,\Omega N)$ 保证第一行的方向。对选管项保留原 $D$ 的路径约定并取限制为零。全周期零方向情形按第 288 稿添口差坐标，则 $\epsilon_{\mathcal F}+\epsilon_{\mathcal F}^t$ 恰为第 338 稿整根的内积。可表项在原 $D$ 中为零。

## 4　普通单模的两层矩阵

沿第 338 稿选表，设实际系统不在两轨饱和例外，且各轨都是真轨。写
\[
        J_{ij}=d_{\mathcal F}(S_j,\tau S_i),\quad
        D_{ij}=d_{\mathcal F}(S_i,\Sigma S_j),\quad
        T_{ij}=\phi'(M_{S_i},M_{\Sigma S_j}).
\]
则普通一次箭数阵为 $Q^{\rm raw}=D+J+T$。对普通单模 $d_{\mathcal F}(S_i,S_j)=[i=j]$，且 $d_{\mathcal F}(S_j,\mathbb S S_i)=0$。可见和选管标号直接由原一般恒等或路径恒等及 (5)。可表标号 $L$ 为砖，$r(L,L)=0$，因为 $p_L$ 的源没有可表直和项，故 $e(L,\tau L)=1$，得同一结论。设 $B_{ij}=D_{ij}-D_{j,\nu^{-1}i}$。由 $\tau S_i=\Sigma^2\nu^{-1}S_i$，两层的有向矩阵按 $S,\Sigma S$ 排为
\[
                    \begin{pmatrix}1-J&B\\0&1-J\end{pmatrix}.     \tag{6}
\]
例如左下角的两项分别来自到 Serre 像和从逆 Serre 像的 $d_{\mathcal F}$，故同为零。

$T$ 只余第 338 稿所占表外位置的一条内部箭。事实上全部 $X_{S_i}$ 双向 $\Phi$ 零，秩二项在任一端可移动 $\tau$ 而不改项，故不出一次箭。任何表外秩一项在同 $\nu$ 轨内已有一支箭，按第 282 稿不能再有其他。不同标号不重复由第 338 稿。每条占用的普通轨内部有且只有一支 $T$ 箭，故其内部 $D,J$ 都为零。

于是去掉每轨互异的表外单位坐标后，两层的 Gram 阵由 (6) 加转置并在两层对角各扣去 $t_i=t(S_i)$。还须确认表外坐标在两层之间也互异，这由第 295 稿内箭全轨有四条不同 $\nu$ 轨且只取一条得到。该 Gram 阵半正定，秩至多 $\rho$。这给一个可以用普通箭检验的明确问题，是否总有
\[
         3\operatorname{rank}G\ \ge\ \operatorname{tr}G
                     =4s'-2\sum_i t_i .                           \tag{7}
\]
若成立便由第 338 稿推出 $s'\le s$。本稿没有从半正定或单独的箭范数直接推断 (7)；还要核查分配到 $D,J$ 的实际限制。

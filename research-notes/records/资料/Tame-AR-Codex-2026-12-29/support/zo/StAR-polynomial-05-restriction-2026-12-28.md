# 5　正交部分非零时的忠实性和限制配对

接[第 4 章](StAR-polynomial-04-hereditary-2026-12-28.md)，保留 §§4.1–4.3。现设 $\mathcal W\ne0$。本章所有 $D,I,J,\epsilon$ 的端点都在 $\mathcal V$，允许含 $\mathcal W$ 项。$\mathcal W$ 中对象的周期性到第 7 章才需要。

## 5.1　先分解零秩箭

有 $I=J+[\mathcal W]$。给 $g\in I(X,Y)$，令 $c=e(X,Y)$。各方向预选 $c+1$ 个不同测试口，由第 4 章 §4.2 取足够多次另选口的评价 $Y\to Y'$，使 $H(Y,Y')$ 到全部测试矩阵的联合像满。$e(X,Y')=c$。故使 $ag\in J(X,Y')$ 的 $a:Y\to Y'$ 构成余维至多 $c$ 的子空间。在每一方向至少一块投影满，否则仅此方向余维已超过 $c$。逐方向取相应行列式非零开集之交，得这样的 $a$ 在全部方向一般可逆。$J(X,Y)\to J(X,Y')$ 后接 $a$ 满，由对偶方向 $D$ 单射。因此可从 $g$ 减去 $J$ 中的一支，使之被 $a$ 消去。余箭经 $a$ 的纤维分解，纤维的一般秩全零，故在 $\mathcal U\oplus\mathcal W$，得式。

## 5.2　一般满秩和正交限制不能分属两个块

记 $M_X=H(-,X)|_{\mathcal W}$，$P_R=M_R$ 对 $R\in\mathcal W$。这些函子内射，点值有限维。事实上 $H(\mathbb S^{-1}X,-)|_{\mathcal W}$ 是协变可表的滤过余极限。取所有 $\mathbb S^{-1}X\to R$，有限图可由直和和三角弱核共同细化，平行箭也用差的弱核等化。对给定点的箭本身在图中，且同值经共同细化相等，故确为所述余极限。其逐点对偶 $M_X$ 内射，由张量与对偶伴随或对滤过余极限取对偶即知。另有
\[
     \operatorname{Nat}(P_R,M_X)=H(R,X),\qquad
     \operatorname{Nat}(M_X,P_R)=M_X(\mathbb S^{-1}R)^*=H(X,R).     \tag{1}
\]

先看一般可逆且 $M_f=0$ 的 $f:X\to Y$。其纤维的 $\mathcal W$ 部分 $R\xrightarrow i X$ 在限制上满。取三角 $L\to R\to X\to\Sigma L$，因测试源在移位下封闭，得 $0\to M_L\to P_R\to M_X\to0$，由内射性分裂。故 $1_{M_X}=M_{ig}$，由 (1) 取 $g:X\to R$。限制到任一可见不可分解项得根基自箭诱导恒等，其限制必为零。

反设一般秩在某一方向非零的箭 $f$ 被 $M$ 消去。令 $o$ 为该方向在悬移下的轨。若 $b(Z)$ 仅支撑于 $o$，$Z$ 可见，取 $f$ 各移位的充分多份之和 $h:L\to L'$，使 $\chi_i(h)\ge b_i(Z)$ 对各方向成立。选在 $h$ 上取到一般秩的测试口。用第 4 章插值两次得
\[
                   Z\to T^n L\xrightarrow{T^n h} T^n L'
                                             \to T^m Z
\]
在这些口上可逆，先嵌入中间核的补，再指定左逆。$T$ 用另一批口，在限制上 $M_{q_X}$ 可逆，由方块知 $M_{T^n h}=0$。所以上段给出 $M_Z=0$。

有非零可见对象只支撑 $o$。在第 4 章半单商 $\mathcal Q$ 中取一件命中 $o$ 的可表 $\bar V$，用实际箭 $a:L\to V$ 表示其轨外等型部分的包含像。可删选管项。在所有轨外方向选对 $a$ 满秩的口，插值得 $v=(T^n a)u:V\to T^n V$ 在轨外一般可逆，轨内为零。其锥删除 $\mathcal U$ 及 $\mathcal W$ 后便是所求，由商中长正合列即知。

若不可分解 $X$ 同时命中轨内和轨外，分别取 $X$ 及上段见证的若干连续移位的和，使轨内各单因子在各自对象出现次数相同，再各取整数份使两者轨内重数一致，得 $X_*,Z_*$。$X_*$ 每个不可分解项都横跨两侧，$M_{Z_*}=0$。取一般在轨内可逆的 $Z_*\to T^n X_*$，锥分解为 $U\oplus L$，$U\in\mathcal U,L\in\mathcal V$。$b(L)$ 只在轨外。故 $D(L,\Sigma Z_*)=D(\Sigma Z_*,\mathbb S L)=0$，由 §5.1 及 $H(\mathcal W,\Sigma Z_*)=0$ 得 $H(L,\Sigma Z_*)=0$。于是 $L$ 裂入 $T^n X_*$，违反 §4.2 保持不可分解性及坐标。这里 $L\ne0$ 由轨外正值。

因而每个可见不可分解项至多命中两侧之一。把轨内可见项及轨内选管放在一侧，其余放到另一侧。可见项之间同样由 §5.1 及双向正交排除跨侧 Hom。涉及选管用第 1 章 (5) 及移位封闭。两侧均非空，第二侧包含 $\mathcal W$。这违反连通性，证明 $\ker M\subseteq I$。

由于 $\ker M=[\mathcal W]^\perp$ 是 Serre 正交补，§5.1 及 $J=I^\perp$ 给
\[
         \boxed{\quad \ker M=J=[\mathcal U],\qquad I=[\mathcal W].\quad} \tag{2}
\]
确切地说，$I\cap[\mathcal W]^\perp=J$ 由 $J^\perp=I$ 和 §5.1 得出，对偶即得余式。没有将两种分解当作直和。

## 5.3　限制商及有限生成子函子

用 $\mathcal A$ 表示可见 $M_X$ 的加性幂等完备闭包，箭为全部自然变换。记 $\Phi$ 为经有限份 $P_R$ 分解的理想，$\mathcal P=\mathcal A/\Phi$，其箭写 $B$。对任意限制模间也用 $B$ 表示同样的商。由 (1)(2)，$D(X,Y)$ 忠实嵌入 $B(M_X,M_Y)$，并有
\[
     \Phi(M_X,M_Y)=I(X,Y)/J(X,Y),\qquad
                   \Phi(K,L)^*\simeq\Phi(L,\mathbb S K).            \tag{3}
\]
后一式也适用于抽象直和项。因 $I/J$ 上的 Serre 迹非退化，对任一经 $P_R$ 分解的箭把两因子写为 $K(\mathbb S^{-1}R)^*$ 与 $L(R)$ 的元，和任一反向箭配对正是在 $R$ 处求值再取该泛函。于是前后接任意自然变换可换位，切出幂等角仍非退化。$\Phi$ 在每张有限可见表上有限维幂零，因其实际提升经 $\mathcal W$ 而在该表的稳定端环根基内。

给有限生成子函子 $N\subseteq M_X$，取 $R\in\mathcal W$ 和 $i:R\to X$ 使其为 $M_i$ 的像。取三角
\[
           \Omega Y\xrightarrow j R\xrightarrow i X
                                   \xrightarrow g Y\to\Sigma R .
\]
$Y$ 没有选管项，否则它到 $\Sigma R$ 的分量零，会裂入 $X$。$g$ 在各一般方向可逆。前接 $\bar g$ 在 $B(M_Y,L)\to B(M_X,L)$ 中为单。若 $u M_g$ 经有限可表分解，先对 $L=M_Z$ 取实际经 $\mathcal W$ 的提升 $v:X\to Z$，则 $vi=0$，故 $v=cg$，且 $c\in I$，由一般可逆性即知。减去 $M_c$ 后 $u$ 杀掉 $M_g$，经 $M_Y$ 在 $P_{\Sigma R}$ 中的像分解，再用 $L$ 内射延拓。故 $u$ 在商中为零。后接的单性用逐点对偶及相反范畴。

定义 $Q_g^+(L),Q_g^-(L)$ 分别为前接和后接的余核。由限制到 $N$ 及内射延拓，
\[
  Q_g^+(L)= B(N,L),\qquad
  \dim Q_g^+(M_Z)=\epsilon(X-Y,Z),\qquad
 \dim\operatorname{im}(D(X,Z)\to B(N,M_Z))=d(X,Z)-d(Y,Z).          \tag{4}
\]
首式中经可表分解的首箭可以先延到 $M_X$，减掉后经 $\operatorname{im}M_g$ 再延到 $M_Y$。末式因为杀掉 $N$ 的实际箭调掉可表误差以后杀掉 $i$，故经 $g$ 分解。中式的额外维数为
\[
    \dim\ker\{J(\Omega Y,Z)\to J(\Omega X,Z)\}
                           =d(Z,\tau Y)-d(Z,\tau X).
\]
事实上 $R\to Z$ 的箭 $u$ 降至 $N$ 的条件正是 $uj\in J$，$uj=0$ 时来自实际 $X\to Z$。任何经可表分解者均属于后者。长正合列给上述核，维数由 Serre 对偶给出。

## 5.4　平移方向

更精确地，
\[
      Q_g^+(L)^*\simeq Q_{\tau g}^-(L),\qquad
                      Q_g^-(L)\simeq Q_g^+(\tau L)^*.              \tag{5}
\]
对 $L=M_Z$，用 $H(R,Z)\times H(Z,\mathbb S R)$ 的 Serre 配对。第一空间中的子商为
\[
           \{u:uj\in J\}/I(X,Z)i ,
\]
另一空间为
\[
           \{v:(\mathbb S i)v\in J\}/(\mathbb S j)I(Z,\tau Y).
\]
前者是 (4) 中的 $B(N,M_Z)$，后者为相反方向的同一计算，可直接用 $M_{\mathbb S j}$ 的像和对偶延拓。两分子正是对侧分母的正交补。配对按 (1) 对自然变换换位，故切直和项也成立。再令 $L$ 换成 $\tau L$ 得第二式。特别，为读 $Q_g^-(M_Y)$ 应测试 $Q_g^+(\tau M_Y)$。若前接余核是 $P$ 的单函子，后接余核在 $\tau^{-1}P$ 处取一。两种方向无矛盾。

## 5.5　有限条件的同时实现

在每方向固定一个齐次口，$T$ 如第 4 章。用 $M_{q_Y^n}$ 的逆识别，$A_n(X,Y)=D(X,T^nY)$ 成为 $B(M_X,M_Y)$ 的递增子空间。方块 (1) 使相乘时过滤次数相加。对每个有限生成 $N\subseteq M_X$，充分高层满到 $B(N,M_Y)$。确实对 (4) 的 $g$，取 $d(T^nY,\tau X)=d(T^nY,\tau Y')=0$，其中 $Y'$ 是此处 $g$ 的靶。实际箭所得维数为
\[
 d(X,T^nY)-d(Y',T^nY)
       =\epsilon(X-Y',T^nY)=\epsilon(X-Y',Y),
\]
因为 $b(X)=b(Y')$。由 (4) 恰好全满。

在点值有限维空间取离散拓扑。自然变换由乘积中的闭线性方程给出，线性紧。所需紧性就是线性方程的有限子系统可解则全体可解，可在行向量的张成空间定义给定泛函再延拓。$\Phi$ 有限维闭，商分离且线性紧。上面限制到 $N$ 的核构成逐点商拓扑的零邻域基，因可表因子能延拓。有限批条件都可在同一有限生成子函子上处理，故
\[
       B(M_X,M_Y)\simeq\varprojlim_N B(N,M_Y),\qquad
                \bigcup_n A_n(X,Y)\text{ 稠密}.                   \tag{6}
\]
在端环上这些核是开左理想。模 $\Phi$ 之前也有稠密性，因为 $\Phi$ 全部在实际第零层。这一章未假定限制项有有限平移轨，亦未在无限清单上选择统一分母。


# 同一个投射复形范畴中由四次连续取值产生的两个遗传角

2026 年 12 月 19 日。用《QH-AR-trace》§§4–6 的实际双短箭输入，$B$ 上短点 $g$，$A$ 上短点 $h$，两点都匹配。每个短点的投射根基模底有各点单模各 $r$ 份，$r\ge5$。仍记 $n=n(A),m=n(B)$，令
\[
        U=\operatorname{basic}\Big(\bigoplus_v T_v\oplus\bigoplus_i X_i\Big),
          \qquad X_i=F S_i,\qquad D=B/\operatorname{soc} B .
\]
$T_v$ 是 $B$ 单模，$S_i$ 是 $A$ 单模，下文 $U,V$ 也表示该族中的对象。$\mathrm H$ 取原自入射代数的稳定 Hom。这里给出的两个遗传角具有可直接比较的普通乘法。它们各自完整的范围要单独确认。

## 1　负次乘法

设 $R^d(U,V)=\mathrm H_B(\Omega^d U,V)$，按合痕平移复合。则
\[
 R^{<0}\cdot R^{<0}=0,\qquad
 R^a\cdot R^b=0\quad\text{若一项负且 } a+b\ge0.                         \tag{1}
\]
确实可把三对象同时移到至少第三阶。由《QH-AR-tails》§§5、7、8，负次箭经半单模，杀掉底且像在底中。两次连续负次必为零。另一种复合也杀底，非负总次由底检测。移回原层得 (1)。故整个负部是平方零双边理想，其与非负部的作用由 Serre 配对及非负部的乘法决定。这里不声称微分分次范畴形式化。

## 2　把两个零层和两个一次层一起放入

取《StAR-triangletilt》的 $\mathcal E_s^+$ 及《StAR-embeddings》的全忠实函子 $\mathsf S$，$s\ge 6$。记 $\mathcal P=K^b(\bigcup_s\mathcal E_s^+)$，有限次运算都在某个有限层完成。取覆盖及提升可沿满包含统一，亦可只在使用的有限层上逐次取。$\mathsf S p_v=T_v$，
\[
  \mathsf S W=[\,\omega W\to p(\operatorname{soc} P_B(W))\,]_{0,1},
       \qquad \omega=\Omega_D .
\]
这里旧标号 $W$ 在 $\underline{D\text{-mod}}$ 中取箭，$p$ 是另添的投射标号。

有实际同构
\[
      \omega T_g=\bigoplus_v T_v^r,\qquad
      \omega T_h=\bigoplus_i X_i^r.                                    \tag{2}
\]
第一式直接。第二式用几乎裂列 $0\to J_AP_h\to P_h\oplus(J_AP_h/\operatorname{soc})\to P_h/\operatorname{soc}\to0$。其两端移到 $B$ 上是 $\Omega T_h,\Sigma T_h$，末箭非零。此处 $\mathrm H_B(\Sigma T_h,T_h)$ 是一维，因 $h$ 为底置换固定点及稳定 Serre 对偶。故中项稳定同构于 $J_B P_h/\operatorname{soc}$，两侧均没有投射项，便得实际同构。由 $T_v$ 已是旧标号且 $\omega$ 升一层，所有 $X_i$ 均是旧标号。

有完整的普通同态表，$a,b\ge0$，
\[
 \operatorname{Hom}_{\mathcal P}(\mathsf S^a U,\mathsf S^b V[j])
    \simeq
 \begin{cases}
       R^{a-b}(U,V)& j=0,\ a\ge b,\\
       R^{a-b+1}(U,V)& j=1,\ a+1<b,\\
       0&\text{其他}.
 \end{cases}                                                         \tag{3}
\]
**验证。** 同升足够多层后，$\mathsf S^d U$ 是
\[
       [\,\Omega_B^d U/\operatorname{soc}
                 \xrightarrow{\gamma}p(\operatorname{soc}\Omega_B^d U)\,]_{0,1}.
\]
$d=1$ 用定义。下一步对去底三角的末箭施 $\mathsf S$，在零次给
$\omega(\Omega_B^d U/\operatorname{soc})\to\operatorname{soc}\Omega_B^d U$，它由覆盖拉回给出，按《QH-AR-tails》(5)(6) 是分裂满射。可缩去的部分正是这个底，余下核为 $\Omega_B^{d+1} U/\operatorname{soc}$，其微分为下一次覆盖根基包含。这也证明所有需要的直和项都在有限层。高阶复形是《StAR-translate》(1) 的 $D_{d,U}[-1]$。该稿 (2)(5) 对两族混合仍成立，因从旧项到高阶的箭经去底投射、非负次箭由底检测、负次箭杀底三条都在《QH-AR-tails》§§7–9 对混合族成立。于是得到 (3)，全忠实性把公式降回所取层。$a+1=b$ 时一次的核是零次稳定 Hom 到底的限制核，即使跨族也为零。

尤其在只取 $U,\mathsf S U$ 两层时可以直接核对乘法。$U\to V$ 的普通 $D$ 箭模 $D$ 投射因子化恰给 $\mathrm H_B(U,V)$。因为经 $\Sigma T_w$ 的两段具有次数 $1,-1$，由 (1) 复合稳定为零。反向 $B$ 投射因子化总经 $D$ 投射。复形 $\mathsf S U\to V$ 无零次同伦，给 $\underline{\operatorname{Hom}}_D(\omega U,V)$。每支 $\Omega_B U\to V$ 杀底，因覆盖中各单底都由短箭乘出，$V$ 被所涉短箭杀掉。经 $D$ 投射分解后预合成去底箭，得到次数 $2,-1$，再用 (1)。反向 $B$ 投射因子化可把源和中间投射同时去底。因此这一块恰为 $\operatorname{Ext}_B^1(U,V)$。与两侧的复合由覆盖提升及后合成给出，正是该扩张双模的作用。

## 3　四个连续对象

写 $\operatorname{thick}$ 表有直和项封闭的三角闭包。设
\[
  \mathcal H_T=\operatorname{thick}(T_v,\mathsf S T_v:v),\qquad
  \mathcal H_X=\operatorname{thick}(X_i,\mathsf S X_i:i).
\]
则
\[
 \begin{split}
 \mathcal H_T&=\operatorname{thick}(p_g,\mathsf S p_g,\mathsf S^2p_g,\mathsf S^3p_g),\\
 \mathcal H_X&=\operatorname{thick}(p_h,\mathsf S p_h,\mathsf S^2p_h,\mathsf S^3p_h).
 \end{split}                                                         \tag{4}
\]
例如由 (2) 有三角
\[
   \mathsf S^2p_h\to\bigoplus_i X_i^r\to p_h\to\mathsf S^2p_h[1].        \tag{5}
\]
再施一次 $\mathsf S$，得两个方向的包含。反向用 $\mathsf S p_h=X_h$ 和 $\mathsf S^2p_h=\mathsf S X_h$。$g$ 同理。再多取 $d$ 次就得到相应族第零到第 $d+1$ 层的厚闭包。

由 (3) 两族定义中所列的各自两层都是完整倾斜对象，分别在各自子范畴内。普通端范畴是二部箭图的路范畴，只有从 $\mathsf S T_v$ 到 $T_w$ 的 $\operatorname{Ext}_B^1(T_v,T_w)$，或从 $\mathsf S X_i$ 到 $X_j$ 的 $\operatorname{Ext}_A^1(S_i,S_j)$。两组端环对立的整体维数均为一，按层排列的 Cartan 均单位三角，行列式均为一。标号数分别为 $2m,2n$。

## 4　为什么两个范围仍有差别

两组一起取，删掉重复项后，仍由 (3) 得到倾斜对象。记匹配项数为 $c$。合起来的范畴 $\mathcal H$ 是一个普通代数的有界投射同伦范畴，其标号数为 $2(n+m-c)$。对角两层都是 $\underline{\operatorname{End}}_B(U)$，层间块为上述扩张双模。每层的未匹配部分为根基平方零，非恒等箭是顶、底箭。匹配标号在该层孤立，由稳定半砖性得到。若有未匹配，未匹配图每点都有出入箭，故该层整体维数无穷。单层简单模的无限投射分解在没有出箭到另一层的那一侧仍是极小分解，故合起来也无穷。

在 $\mathcal H$ 内部，交 $\mathcal H_T\cap\mathcal H_X$ 恰由两层匹配项生成。因为有界投射复形可消去可缩项，极小代表逐项唯一。两个投射子集各自张成的厚闭包就是极小复形逐项属于该子集的对象。因此交的秩为 $2c$，两个子范畴的余下自由秩分别为 $2(m-c),2(n-c)$。

更具体地，只把 $p_h$ 添到 $\mathcal H_T$，由 (5) 已经取回所有 $X_i$。反向用 (5) 可恢复 $p_h$，所以这一步恰增加 $n-c$ 个独立标号。再添 $\mathsf S^3p_h$ 又恰增加 $n-c$ 个。更换 $g,h$ 得 $m-c$。这给出一个整体维数一的起点和可精确计算的生成性障碍。即使起点有左右投影，添进的一个例外对象也可以产生任意大的秩跳跃。它的正交投影不保证不可分解。不能从四个对象的个数推断两个遗传角等秩。


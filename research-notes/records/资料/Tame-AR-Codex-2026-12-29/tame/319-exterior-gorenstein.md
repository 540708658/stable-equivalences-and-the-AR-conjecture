# 平移平方保持的外点商必为至多一维 Gorenstein

2026 年 12 月 29 日。该引理不要求 tame，也不要求增长。设 $\Lambda$ 为代数闭域上基本有限维自入射代数，右模。$\mathcal O$ 是对 $\nu$ 及稳定对象上的 $\tau^2$ 封闭的一批非投射普通单模。保留幂等元 $e$，$D=e\Lambda e$，$\Gamma=\Lambda/\Lambda e\Lambda$。对外点 $i$ 记
\[
 P_i=e_i\Lambda,\quad G_i=e_i\Gamma,\quad
 V_i=P_i e,\quad F=-\otimes_D e\Lambda,\quad
 \tau^2 S_i=S_{\rho i}.
\]
$\nu$ 的点置换约定为 $\nu P_i=P_{\nu i}$。因此 $\operatorname{soc} P_j=S_{\nu^{-1}j}$。假设所用的 $G_i$ 没有 $\Lambda$ 投射直和项，若 $V_i=0$ 则 $G_i=P_i$，这时须把它另作投射零项，见下文。

## 1　相对核与注入维数

自然乘法给出
\[
   0\longrightarrow K_i\longrightarrow FV_i
              \longrightarrow \Omega_\Lambda G_i\longrightarrow0 .   \tag{1}
\]
其中像为 $P_i e\Lambda$，$K_i e=0$。对任一 $\Gamma$ 模 $Y$，有
\[
   \boxed{\quad
    \operatorname{Hom}_\Gamma(K_i,Y)
      \simeq \operatorname{Ext}^2_\Lambda(G_i,Y)
      \simeq D_k\operatorname{Ext}^1_\Gamma(Y,G_{\nu^{-1}\rho i}).
    \quad}                                                         \tag{2}
\]
第一式用 $FV_i$ 到 $Y$ 无 Hom 及一次扩张。前者由伴随，后者可将 $V_i$ 的角内投射表示施 $F$，前两项均由 $e\Lambda$ 的和构成，Hom 复形的前两项均为零。第二式用稳定 Serre 对偶及
$\Omega^4\nu=\nu^{-1}\tau^2$，再用第 227 稿 (1) 和两端为外点模时一次扩张全在外点。该稿 (1) 的理由是外点投射的逐层截断由向外点单模的全基扩张及其锥恢复，不用 $\Gamma$ 自入射。

若 $G_i=P_i$，其稳定值为零，$K_i=0$。全基扩张的同一证明在出现投射的最后一步只给稳定零，但足以得 $G_{\rho i}$ 仍为 $\Lambda$ 投射。因而 (2) 同样成立，且无需预先剔除这类外点。

由 (2)，对任一单射 $Y_1\hookrightarrow Y_2$，从 $Y_2$ 到每个 $\Gamma$ 投射的一次扩张满射到从 $Y_1$ 的一次扩张。给任意 $Y$ 取投射盖短列 $0\to Y_1\to Y_2\to Y\to0$，上项源为零，故 $\operatorname{Ext}^2_\Gamma(Y,\Gamma)=0$。反代数中 $\tau^2$ 作用对应原来的逆平方，仍置换外点单模。对偶同证
\[
       \boxed{\qquad
          \operatorname{id}\Gamma_\Gamma\le1,\qquad
          \operatorname{id}{}_\Gamma\Gamma\le1 .
              \qquad}                                             \tag{3}
\]
这只给一维上界。特别 $K_i=0$ 等价于 $G_{\nu^{-1}\rho i}$ 为 $\Gamma$ 内射，全部为零才回到第 227 稿的自入射情形。

## 2　角外投射限制之间漏掉的普通箭

对外点 $i,j$ 有短正合列
\[
 \boxed{\quad
  0\to H_\Lambda(G_i,G_j)
   \longrightarrow H_D(V_i,V_j)
   \longrightarrow \operatorname{Hom}_\Lambda(K_i,P_j)\to0 .
       \quad}                                                      \tag{4}
\]
最后一项为 $D_k(K_i e_{\nu^{-1}j})$，由 (2) 也等于
$D_k\operatorname{Ext}^1_\Gamma(I_{\nu^{-1}j},G_{\nu^{-1}\rho i})$，
其中 $I_a=D_k(\Gamma e_a)$。

证明。先用 $\operatorname{Hom}_D(V_i,V_j)=\operatorname{Hom}_\Lambda(FV_i,P_j)$，对 (1) 作普通 Hom。向 $K_i$ 的限制满，因为 $P_j$ 内射。核中各箭经 $\Omega G_i$，都可延拓到 $P_i$。一切经角内投射的 $D$ 箭在此核内，因其中前一因子 $V_i\to e_lD$ 对应 $P_i\to e_l\Lambda$ 的限制。这里可直接用
\[
 \operatorname{Hom}_D(V_i,e_l D)
       \simeq D_k(V_i e_{\nu^{-1}l})
       =D_k(P_i e_{\nu^{-1}l})
       \simeq \operatorname{Hom}_\Lambda(P_i,P_l)
\]
且同构由限制给出，$l$ 为内点。后一因子亦可沿投射提升。

$G_i\to G_j$ 取投射盖之间的提升，在 $e$ 上给一支 $D$ 箭。更换提升时差落在 $P_j e\Lambda$，故可经角内投射的和分解。若所得 $D$ 箭经角内投射分解，则由上段可在提升中减去这样的分解，余箭在 $V_i$ 上为零，因而杀掉 $P_i e\Lambda$，使原 $G_i\to G_j$ 经 $P_j$ 分解。反向对任一经投射的箭可先提升后一支到 $P_j$，即得限制为零的提升。这证明核恰为 (4) 首项，首箭与复合相容。

**用途。** 含正交单模时可一次取全部外点，逐件 $\tau^2$ 固定由第 284 稿给出。两件不同外点可能在同一个角内管口重复，不能把 $H_D$ 中的同构都当作 $G_i$ 间的箭。(4) 显式指出这种现象必须付出的缺额。它本身没有把外点个数变成稳定不变量。

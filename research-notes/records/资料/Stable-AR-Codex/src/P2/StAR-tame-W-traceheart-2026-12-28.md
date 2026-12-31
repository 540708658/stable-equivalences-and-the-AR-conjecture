# 选管的迹商、组成重数及一个有限表示型的子商

项目 2，2026 年 12 月 28 日。独立研究稿，待复核。普通右模。在一套有实际模范畴实现的单模上计算。代数记 $\Lambda$，可取已知 tame 自入射端，也可取与它普通加性稳定等价的任一自入射端。去掉半单及稳定孤立块。使用[选管稿 §§1–2](StAR-tame-orthogonal-tubes-2026-12-28.md)、[补回稿 §2](StAR-tame-fill-2026-12-28.md)。记稳定 Hom 为 $H$，一般像商为 $D$，$d=\dim D$，$\epsilon(X,Y)=d(X,Y)-d(Y,\tau X)$，$I,J$ 为原来的两个理想，$J=I^\perp$。此稿的普通迹理想用 $K$ 表示。

## 1　同时取所有选管作测试

把实际普通单模分作三组 $\mathcal S_u,\mathcal S_w,\mathcal S_m$，分别落在 $\mathcal U$、$\mathcal W$ 及两者以外。顶点和记作 $u,w,e$，三者之和为一。取
\[
 K=\operatorname{tr}_{\mathcal U}\Lambda,\qquad
 C=\Lambda/(K+\Lambda u\Lambda),\qquad C_m=C/CwC .
\]
在 $\mathcal U$ 上一律取无投射项的实际代表。$K$ 是包含于根基的双侧理想。允许无穷多管，因 $\Lambda$ 有限维，作为迹理想可由有限批箭的像相加实现。$C$ 的普通单模为 $\mathcal S_w,\mathcal S_m$，$C_m$ 只有后者。$C/CeC=\Lambda/\Lambda(u+e)\Lambda$，因为 $\mathcal U$ 的普通顶无 $\mathcal S_w$，从 $\mathcal U$ 到右端的箭全零。

对 $U\in\mathcal U$ 取投射盖 $P_U\to U$。对任意模 $Z$，
\[
 ZK=0\ \Longleftrightarrow\
   \operatorname{Hom}_\Lambda(U,Z)\to\operatorname{Hom}_\Lambda(P_U,Z)
                      \text{ 对所有 }U\text{ 满}.                    \tag{1}
\]
事实上 $\Omega\mathcal U=\mathcal U$，而 $\Omega U\to\Lambda$ 的普通箭沿 $\Omega U\to P_U$ 全部延拓。因而从所有 $P_U$ 到 $\Lambda$ 的箭在核上的像之和正是 $K$。将 $P_U$ 写成有限自由模的直和项即得。$ZK=0$ 也使 $U\to Z$ 的全部经投射箭为零。所以对每个 $C$ 模 $Z$ 有函子同构
\[
     H(U,Z)=\operatorname{Hom}_\Lambda(U,Z)
                  \simeq\operatorname{Hom}_\Lambda(P_U,Z).          \tag{2}
\]
这里不能把 $H$ 换成到任意 $\Lambda$ 模的普通 Hom。

$C$ 模间的短列在 $\operatorname{Hom}_\Lambda(U,-)$ 下正合。反之两端为 $C$ 模而有此满性时，中项也为 $C$ 模，按 (1) 比较维数并用 $u$ 支撑即可。这与[旧迹商稿 (2)](StAR-tame-trace-quotient-2026-12-27.md)的初等部分相同，没有假设 $\mathcal U$ 给一步相对投射分解。

## 2　恰为角上的普通像

每个 $C$ 模在稳定范畴中都无 $\mathcal U$ 项。可按组成列归纳。三角 $Y\to N\to X\xrightarrow f\Sigma Y$ 中，两端在 $\mathcal V$，由上节 $H(U,f)=0$，因而所有移位也成立。于是对每个整层 $N_l$，$h(N_l,N)=h(N_l,Y)+h(N_l,X)$。整口和与极限斜率的非负差排除 $N$ 的 $\mathcal U$ 直和项。也可以直接用 (2) 在组成列上作同样的加法。$C$ 模有可能含投射项，稳定计算前将其删掉。$b(Z)=\sum_i[Z:S_i]b(S_i)$。

对任意 $C$ 模 $X,Y$ 有
\[
 \boxed{\begin{aligned}
    D(X,Y)&\simeq\operatorname{im}\big(\operatorname{Hom}_C(X,Y)
                         \longrightarrow\operatorname{Hom}_{eCe}(Xe,Ye)\big),\\
    \operatorname{Ext}^1_C(X,Y)&=I(X,\Sigma Y)
                  \ \subseteq\ H(X,\Sigma Y).
 \end{aligned}}                                                     \tag{3}
\]
第一式用 (2) 及所有 $P_U$ 的顶在 $C$ 的支撑中恰覆盖 $e$。事实上 $H(\mathcal U,S_i)\ne0$ 对每件混合单模成立，因 $S_i\notin\mathcal W$，而 $\mathcal S_w$ 全零。故从全部 $U$ 作测试为零等价于普通箭在 $e$ 上为零。经投射分解的箭已在此核内。第二式用 §1 的扩张判定及投射源对末箭可提升。两式都依赖两端在 $\mathcal V$ 时 $I=\ker H(\mathcal U,-)$。先删 $u$ 是为保证这一点，不能擅自向只有有限路径表的 $\mathcal U$ 源套用第一式。

## 3　投射和内射给出组成列

写 $P_i=e_i C,\ I_j^C=D_k(C e_j)$ 为 $C$ 上投射与内射，$Z^0$ 是最大 $C/CeC$ 子模，$Z_0=ZeC$。则对每件 $C$ 模
\[
 \boxed{\qquad
    \epsilon(P_i,Z)=[Z/Z^0:S_i],\qquad
    \epsilon(Z,I_j^C)=[Z_0:S_j].
 \qquad}                                                             \tag{4}
\]
因 $J\subseteq I$，由 (3) 知
$d(Z,\tau P_i)=\dim J(P_i,\Sigma Z)=0$，另一侧内射同理。按 (3) 第一式，从 $P_i$ 来的箭被消去当且仅当像在 $Z^0$ 内，到 $I_j^C$ 的箭被消去当且仅当杀掉 $Z_0$，即得。特别
\[
           \epsilon(P_i,I_j^C)=\dim e_i C e C e_j .
\]
采用右模约定，$[I_j^C:S_i]=\dim e_i C e_j$。当 $i$ 或 $j$ 属 $e$ 时，两端之间无需删掉路径。

(4) 对 $C$ 的任意再取顶点商仍成立，只需把所有符号取在该商内，余下活跃顶点之和代替 $e$。因普通顶点商按组成因子支撑对扩张封闭，(3) 第二式不变。于是 $C_m$ 上 $D$ 就是普通 Hom，$\epsilon$ 的投射行和内射列就是全部普通组成重数，且
\[
              \Phi(M_X,M_Y)=0\quad(X,Y\in\operatorname{mod}C_m).
\]
确实 $D(X,Y)$ 已等于普通 Hom，$I(X,Y)=0$。若 $\mathcal W\ne0$，这些模的限制只含有限种不可分解项，即[平方界 (4)](StAR-tame-W-square-2026-12-28.md)中 $\mathbb S D_{\rm rad}$ 清单的项。$D_{\rm rad}$ 是该实际端根基清单之和，这个推论使用它有限。因为对 $\mathcal S_w$ 的普通底也零，此处对全体实际单模的 $\Phi$ 测试同时为零。

## 4　取全部 (B) 管时的有限性

设原 tame 端有非周期对象，$\mathcal U$ 取所有 (B) 管，使用 tame 第 142、171 稿和[一般口稿](StAR-tame-generic-mouths-2026-12-28.md)的检出结论。此时所有平移周期对象的 $b$ 都为零，所有非周期不可分解对象的 $b$ 非零。则两套实际端各自的 $C_m$ 都是**有限表示型**。

事实上每件非零 $C_m$ 模有 $b\ne0$，因 §2 已给普通组成重数上的非负相加性，且每个混合标号有正坐标。其不可分解项在原端均非周期。同一个固定普通维数界内这样的项只有有限多个，理由是 [Crawley–Boevey 的逐维齐次性](https://arxiv.org/abs/1407.7576)（该文摘要回述所用正向定理）。对另一实际端无需预设 tame。其固定维数界给原端每个普通单模到这些项的稳定 Hom 一致界，因为对应源只有有限批，维数由局部端环上的长度给出。于是原端的普通底长有界，内射包给维数界。故那一端也有逐维有限性。最后用 [Bongartz 对第二 Brauer–Thrall 命题的证明](https://arxiv.org/abs/1611.02017)即可。若 $e=0$，$C_m$ 为零，此结论空真。

这一步不能把 $(B)$ 管全部换成任意非 $(B)$ 选管，因为此时平移周期模也可有正坐标。也未证明整个 $C$ 有限表示型。

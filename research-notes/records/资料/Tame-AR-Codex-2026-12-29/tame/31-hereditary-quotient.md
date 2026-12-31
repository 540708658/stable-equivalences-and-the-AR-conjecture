# 由测试族确定的最大遗传商与路径重数限制

2026 年 12 月 27 日。[第 29 稿](29-relative-hereditary.md)给出一次扩张无环。[第 30 稿](30-two-directions.md)把两次整分裂合并。这里证明无环图实际上给出一个最大商代数，在普通模、稳定模以及 Cartan 列三个位置都能读出同一张路径矩阵。以下不假设另一端保留任何已知箭图呈示。

## 1. 假设及结论

沿用第 30 稿 §1 的两个检测和逼近条件。将清单的直和送到 $B$ 后取约化代表 $M$，置 $\mathcal P=\operatorname{add}(B\oplus M)$。以下证明只在 $B$ 端普通模范畴作，使用如下两件事。

* 各单模 $T_i$ 都是 $M$ 的顶的直和项。这由检测得到。
* 每个 $B$ 模有长度至多一的 $\mathcal P$ 相对投射分解。相对正合指普通正合且从 $\mathcal P$ 各对象施行 Hom 后正合。见第 29 稿 §3，特别是其中的提升公式 (4)。

令 $I$ 为 $\Omega_B M$ 在右正则模上的迹，$H=B/I$。记 $J=\operatorname{rad}B$。则

1. $\operatorname{soc} B\subseteq I\subseteq J$。$H$ 是保留所有标号的最大商，使 $M/MI$ 在该商上投射。
2. $H$ 是有限无环箭图的路径代数。它的箭数矩阵恰是第 29 稿的 $N$，方向由 $i\to j$ 表示 $\operatorname{Ext}^1_{\mathcal P}(T_i,T_j)$。
3. 令 $H$ 模由商映射视为 $B$ 模。任意两个这种模之间，经 $B$ 投射分解的箭全零。故普通 $\operatorname{mod} H$ 在 $\mathcal T_B$ 中全忠实。
4. 当 $B$ tame，$2I_m-N-N^{\mathsf T}$ 半正定。这里 $I_m$ 是 $m$ 阶单位矩阵，$m=s(B)$。由[第 1 稿 §5](01-audit.md)，题设的任意另一端满足此条件。

## 2. 最小理想

取 $Q\to M$ 的投射盖。$\Omega M$ 的像在 $QJ$ 内，又包含 $\operatorname{soc}Q$，因为 $M$ 约化。$Q$ 含全部不可分解投射。把 $\Omega M$ 到 $B$ 的箭沿嵌入延拓，可见 $I$ 就是 $\Omega M\subset Q$ 在各个投射坐标上的系数生成的双边理想。因此有上述两个包含。若 $I'\subseteq J$，则
\[
 M/MI'\text{ 在 }B/I'\text{ 上投射}
    \ \Longleftrightarrow\ \Omega M\subseteq QI'
    \ \Longleftrightarrow\ I\subseteq I'.                            \tag{1}
\]
第一步因为 $Q/QI'$ 仍是该模的投射盖。这说明了最大性。

## 3. 相对滤过等价于被 $I$ 消去

令 $\mathcal U$ 为从单模经有限次相对扩张得到的模。每个 $Z\in\mathcal U$ 都有以下性质。任取子模 $L\subseteq Z$，商映射 $Z\to Z/L$ 是相对满射。

用相对扩张次数归纳。性质对单模成立。若 $0\to Z_1\to Z\to Z_2\to0$ 相对正合，给定 $P\in\mathcal P$ 和 $P\to Z/L$，先投至 $Z_2/\operatorname{im}(L)$，提升到 $Z_2$ 再提升到 $Z$。余差落在 $Z_1/(Z_1\cap L)$，再提升到 $Z_1$ 即可。这证明性质对相对扩张封闭。

具有此性质的模取任意子模、商模仍有此性质。对子模 $V\subset Z$ 的商 $V/L$，先看成 $Z/L$ 的子模，提升的箭必落入 $V$。对于商使用子模原像即可。反过来，对具有此性质的模取普通组成列，其每一步都相对正合。因此该性质恰好刻画 $\mathcal U$。

令 $I'$ 为 $\mathcal U$ 全部对象的共同右零化理想。由于 $B$ 有限维，有限多对象的有限多个向量的右零化子交已是 $I'$。由向量给出嵌入 $B/I'\to\bigoplus_l Z_l$，$Z_l\in\mathcal U$，故 $B/I'\in\mathcal U$。取直和与商得 $\mathcal U=\operatorname{mod}(B/I')$。其中所有满射均相对，故 $M/MI'$ 在该商上投射。由 (1) 得 $I\subseteq I'$。反向，$H$ 模之间任意满射均相对，因来自 $M$ 的箭先经过投射 $H$ 模 $M/MI$。故每个 $H$ 模在 $\mathcal U$ 中，$I'\subseteq I$。这完成识别。

## 4. 遗传性与普通箭图

若 $U,V\in\mathcal U$，则
\[
             \operatorname{Ext}^1_H(U,V)=\operatorname{Ext}^1_{\mathcal P}(U,V)
              \ \subseteq\ \operatorname{Ext}^1_B(U,V).              \tag{2}
\]
由 §3，一边的所有扩张都相对，另一边的所有扩张中项仍在 $\mathcal U$。等价关系也相同。第 29 稿 (4) 说明 $\operatorname{Ext}^1_H(U,-)$ 沿每个满射都满。取任意 $H$ 模到其内射包的短列，用长正合列即得 $\operatorname{Ext}^2_H(U,-)=0$。

给每个 $H$ 单模取投射盖 $Q_i$。根基 $\operatorname{rad}Q_i$ 是投射，故同构于 $\bigoplus_j Q_j^{N_{ij}}$。这给出无环性，因为每步沿箭投射长度严格下降。选取箭代表得到路径代数到 $H$ 的满射，用上述递推按点计算投射维数，和路径数相等，故为同构。特别
\[
                 C_H=(I_m-N^{\mathsf T})^{-1}.
\]

## 5. 过投射箭消失，及 Cartan 的逐项下界

写 $L=\{b\in B:bI=0\}$。它是双边理想，作为右 $H$ 模是内射，因为 $\operatorname{Hom}_B(H,B)$ 是限制函子的右伴随作用在内射上的值。有
\[
                           L\subseteq I.                              \tag{3}
\]
考虑 $H$ 模箭 $L\hookrightarrow B\twoheadrightarrow H$。其像是遗传代数上投射模的子模，故投射。若非零，从 $L$ 到像的满射分裂，得到 $L$ 的非零直和项在 $B\to H$ 下单。可是任一非零子模都交 $\operatorname{soc} B$ 非零，而 $\operatorname{soc} B\subseteq I$，矛盾。

从被 $I$ 消去的模到 $B$ 的箭落入 $L$，再从 $B$ 到另一这样的模必消去 $I$，便证全忠实性。按 $P_B$ 为 Nakayama 置换矩阵、$C_B$ 为投射组成列矩阵的惯例，$e_j B$ 底标号为 $P_B^{-1}j$。$e_j L$ 正是这个单模在 $H$ 上的内射包，因为其内射性已证，且含整个单底。顶商 $e_j H$ 与之在 (3) 的滤过中分居两层，故
\[
        \boxed{\quad C_B\ \ge\ C_H+C_H^{\mathsf T}P_B^{-1}
                       \quad\text{逐项成立} .\quad}                 \tag{4}
\]
等号当且仅当 $L=I$，也即 $I^2=0$。

还令 $H^+_{Ui}=h(U,X_i)$，令 $E$ 的第 $U$ 列为 $d_B(FU)$，$U\in\mathcal C$。由 $FU/(FU)I$ 是 $H$ 投射且普通顶相同，得到
\[
                    E\ \ge\ C_H(H^+)^{\mathsf T}.                    \tag{5}
\]
(4)、(5) 中的 $C_B,E$ 在给出 $X_i$ 后都可用[第 17 稿](17-before-cartan.md)的双向整变换计算。对任一 $U$，若 $\Sigma U\in\mathcal C$，则 $FU$ 同构于某个 $\Omega M$ 的直和项，所以每个 $FU\to B$ 的像都在 $I$ 内。于是对 $H$ 模 $Z$ 还有精确公式
\[
         h_B(FU,Z)=\dim\operatorname{Hom}_H(FU/(FU)I,Z)
                            =\sum_i H^+_{Ui}\,d_i(Z).
\]

**能闭合的情形。** 如果 (4) 取等，取 $H$ 的顶点幂等元和箭代表在 $B$ 中的提升，因 $H$ 无路径关系而给出代数截面。于是 $B=H\oplus I$ 有 $0,1$ 次分次，根基齐次且全部投射单底为一次。对 $B$ 用[第 25 稿](25-mixed-orbits.md)即可得 $s(A)=s(B)$ 及非孤立部分的 Nakayama 循环型相同。该条件完全可以在已知端用候选标号检验。

## 6. tame 的额外条件

若 $B$ tame，则对 $H$ 的每个维数向量 $v$，模的参数数至多 $\sum_i v_i$。理由是 $H$ 模的分解与同构在 $B$ 中完全相同，有限多一参数族取直和后可按商关系限制到相应可构造部分。另一方面路径代数的表示空间为维数 $\sum N_{ij}v_iv_j$ 的仿射空间，换基群维数为 $\sum v_i^2$。代入所有正整数倍的 $v$，除以倍数平方并取极限，得到
\[
               \sum_i v_i^2-\sum_{ij}N_{ij}v_i v_j\ge0 .
\]
非负整数向量已足够，因为换成逐项绝对值只会减小左边，再用有理稠密性。这就给出 $2I_m-N-N^{\mathsf T}\succeq0$，而不需调用箭图分类。

## 7. 适用范围

这套路径限制使用实际等价恢复另一端的相对正合列。$I$ 是由测试族及等价决定的最大商的核，未假定它是根基幂。特别 $I=J$ 时 $N=0$，(4) 只留下顶底两层的计数，不能由此得一般等数。

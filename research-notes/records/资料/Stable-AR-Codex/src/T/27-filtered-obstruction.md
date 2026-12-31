# 球面上的滤过障碍，连真实单模像也会失去正交

2026 年 12 月 27 日。这里排除一种把[第 25 稿](25-mixed-orbits.md)用于无非零分次情形的设想。即使 $A$ 和 $\operatorname{gr}A$ 同为 tame 对称，箭图、Cartan 矩阵和所有投射单底都不变，也不能保证给对端单模的各个约化原像选取相容滤过，使伴随分次后仍然稳定正交。

## 1. 同箭图的两端

取八面体的通常球面三角剖分。一种完全组合的描述是取三对相对顶点 $x_\pm,y_\pm,z_\pm$，每两个不同字母之间连边，每个各取一个符号的三元组为一个三角面。按球面定向给各面排循环序，即 $(x_\epsilon,y_\delta,z_\eta)$ 在 $\epsilon\delta\eta=+1$ 时取原序，负时反序。相邻面在公共边上方向相反。

取剖分的十二条边为箭图顶点，每个面中从一条边走向下一条边给箭，面内的三圈置换记为 $f$，转到另一面的后继记为 $g$。六条 $g$ 圈恰是八面体六个顶点的四条关联边的循环。令 $A$ 为全部参数和权为一的加权曲面代数，$\bar\alpha$ 为同源的另一箭。记从 $\alpha$ 起沿 $g$ 长三、长四的路径分别为 $A_\alpha,B_\alpha$。则
\[
   \alpha(f\alpha)=A_{\bar\alpha},\qquad
   B_\alpha=B_{\bar\alpha}.
\]
每个投射的基为顶、两支各长三的真前缀和公共底，其中 $B_\alpha$ 非零。依据 [Erdmann–Skowroński，Theorems 1.1、1.2 及 §5](https://arxiv.org/pdf/1703.02346#page=4)，这是非多项式增长 tame 对称四周期代数，十二点排除四面体例外。本例与[第 2 稿](02-families.md)中同样有十二点的 $AA$ 不同。

取根基的降滤过。上述基中的长度正是根基层次数。沿 $g$ 的前缀可逐箭增长，转入 $f$ 的二次乘积只会升到更深一层，非零的三角面三次乘积就是公共底。由此或直接按路径乘法，$\operatorname{gr} A$ 保持这组基，所有 $\alpha(f\alpha)$ 都为零，两支 $g$ 圈仍在长四处等于公共底。更具体地，任意长至少 $r$ 的路径只能表示为长度至少 $r$ 的基路的组合。纯 $g$ 路径直接如此，含 $f$ 转弯的路径将那两箭换成长三前缀，长度严格增加，超过幂零指数即停止。故前缀基给出每层基。

因此 $\operatorname{gr}A$ 是一个对称特殊双列代数。取各单底路径系数之和即给非退化对称迹，真 $g$ 前缀由其互补段配对。去掉投射的模由模去单底的串代数给出，故 tame。这里也可用 [Weighted Surface Algebras 中双列退化及其路径基](https://arxiv.org/pdf/1703.02346#page=13)。两端 Gabriel 箭图完全相同，投射长度都是八，普通 Cartan 矩阵相同。给伴随分次代数的投射放顶在零次时，底都在四次。

## 2. 一对真实的对端单模像

任取一个三角面，记其箭依次为
\[
              i\xrightarrow{\alpha}j\xrightarrow{\beta}k
                     \xrightarrow{\gamma}i .
\]
这里 $k$ 是一个顶点标号。令 $P_u=e_u A$，取右模
\[
          M=\gamma A\subset P_k,\qquad
          N=A_{\bar\alpha}A\subset P_i,\qquad
          \mathcal X=\{M,N\}\cup\{S_v:v\ne i,k\}.
\]
两点 $i,k$ 对应的两条剖分边只有一个公共端点。故 $e_k A e_i$ 恰由 $\gamma$ 张成，$e_i A e_k$ 恰由它的长三互补段 $A_{\bar\alpha}$ 张成。二者按两种顺序的乘积均为相应单底。

$M$ 有五个基向量，即 $\gamma$ 开始的四个非空 $g$ 前缀和 $\gamma\alpha$。后者是从 $\bar\gamma$ 开始的长三真前缀。它再乘 $\beta$ 给 $B_\gamma$。其余 $g$ 前缀的终点绕 $i,k$ 的公共端点走，绝不会到达对边 $j$。故 $M e_j$ 一维，唯一可能非零的入、出箭作用就是
\[
               \gamma \ \xrightarrow{\alpha}\ \gamma\alpha
                         \ \xrightarrow{\beta}\ B_\gamma .           \tag{1}
\]
事实上第二个非空 $g$ 前缀开始不能转向 $f$ 的箭，长三前缀 $\gamma\alpha$ 只可沿其所在 $g$ 圈补最后一箭。$N$ 为长二模，从 $k$ 经 $\gamma$ 到 $i$。$M,N$ 的顶分别为 $S_i,S_k$，底分别为 $S_k,S_i$，在 $i,k$ 处各有一个组成因子。

**直接检查。** $M,N$ 的普通自箭均为标量，因顶生成元所在位置仅一维。二者双向普通 Hom 都一维，均为顶到底的箭，分别由
\[
       M\hookrightarrow P_k\twoheadrightarrow N,\qquad
       N\hookrightarrow P_i\twoheadrightarrow M
\]
给出，非零性由两段互补路径相乘得到。故稳定 Hom 双向为零。其余单模与这两件在两个方向都正交。还可直接检查生成。列 $0\to S_i\to N\to S_k\to0$ 旋转后给 $N\to S_k\to P_i/S_i\to$。$P_i/S_i$ 有商 $M$，核的组成因子都在 $i,k$ 外，故 $S_k$ 属于扩张闭包。再用 $M\to S_i\to P_k/\operatorname{rad} M\to$，第三项有商 $N$，核同样只用其余单模，因而得到 $S_i$。

**实际等价。** 更强地，$\mathcal X$ 是一次 Okuyama 变异产生的真实单模像。这里给出识别以免同时假定某种分类结论。用 [Dugas，公式 (5.3) 和 Corollary 5.2](https://arxiv.org/pdf/1207.7338#page=12)，取变异子集 $\mathcal U=\{S_v:v\ne i,k\}$。它在 Nakayama 下稳定。相应倾斜复形诱导的导出等价把新代数的单模送到 $\mu^+_{\mathcal U}(\operatorname{simples}A)[-1]$。新代数仍对称。在稳定范畴中，$\mathcal U$ 逐个不动。

令 $e=e_i+e_k$。对 $u=i,k$，取
\[
            R_u=(\operatorname{rad}P_u)eA,\qquad
            L_u=\operatorname{rad}P_u/R_u.
\]
$L_u$ 只含 $\mathcal U$ 的组成因子。从 $S_u[-1]$ 到这类模 $Y$ 的导出箭为 $\operatorname{Ext}^1_A(S_u,Y)$，自然同构于 $\operatorname{Hom}_A(\operatorname{rad}P_u,Y)$，因为 $\operatorname{Hom}_A(P_u,Y)=0$。这些箭唯一经商 $L_u$ 分解，故该商对应的导出箭就是极小左逼近。其锥为 $P_u/R_u$。整体右移 $[-1]$ 后在稳定范畴给出 $\Omega(P_u/R_u)=R_u$。上面的互补路径说明 $R_i=N,\ R_k=M$，二者都含各自的投射底。因此所得的确是 $\mathcal X$。这一步只用来验证反例来自实际等价。

## 3. 任意选滤过仍无法保持正交

给每个标号任取相容的有限、穷尽、分离降滤过，使其成为根基滤过上的滤过模。顶点幂等元保滤过，故每个顶点的总维数不变。每支原箭在 $\operatorname{gr} M$ 中的作用由它的原作用诱导，原来作用为零的箭仍为零。由 (1)，在 $j$ 处只可能有 $\alpha$ 入、$\beta$ 出，两边的相邻空间和 $j$ 处都一维。但 $\alpha\beta=0$ 在伴随分次代数中成立。因此至少有一支箭的作用为零。

* 若 $\alpha$ 作用为零，$\operatorname{gr} M$ 的顶含 $S_j$。
* 若 $\beta$ 作用为零，$\operatorname{gr} M$ 的底含 $S_j$。

$\operatorname{gr} M$ 总长五，小于最小投射长度八，故这些箭在稳定范畴非零。原族中 $S_j$ 是另一个标号，它的伴随分次忘次后仍是 $S_j$。所以无论怎样选滤过，都会失去两两稳定正交。改变滤过中的整体平移也无用。

## 4. 障碍的范围

甚至可以预先选任意一套整数箭权降滤过，使箭图不变、全部 $g$ 圈的次序乘积保留且同处非零底次数 $d$，并使三角面转弯允许升到更深层。每面三箭的权和至多 $d$。若每一面都取等，按面求和是 $8d$，按 $g$ 圈求和是 $6d$，矛盾。故至少一个面严格小于 $d$。在该面选第 2 节的族，长二转弯在伴随分次中为零，重复第 3 节即得同一障碍。这里要求伴随分次的单底和投射长度如上保持。

这证明不存在一套上述固定滤过能给**所有**实际单模像逐项保正交。根基滤过时则给出一个固定的实际族，对它的每一种相容模滤过都失败。它没有排除先按给定标号族改动代数滤过，或允许标号在退化时增减组成因子的机制。两端单模数在本例本来就相同。

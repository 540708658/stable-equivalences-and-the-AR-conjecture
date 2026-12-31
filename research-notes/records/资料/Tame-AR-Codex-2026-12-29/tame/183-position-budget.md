# 有号率、非齐次管秩和一份跨方向代价

2026 年 12 月 28 日。第 180–182 稿的计数推论。$i$ 是检测方向，$\kappa_i$ 为该方向的有号平移率。令 $\mathcal B_i$ 为其秩大于一的全部 (B) 管，$m_i=|\mathcal B_i|$。置
\[
   \alpha_i=\kappa_i-\sum_{C\in\mathcal B_i}\frac1{r_C},\qquad
   \rho_i=2-m_i-\alpha_i
         =2-\kappa_i-\sum_{C\in\mathcal B_i}(1-1/r_C).              \tag{1}
\]
在本稿中，$i$ 上的单位对象是不可分解且 $b_i=1$ 的对象。此处不把方向数当成标号数。

## 1　结论

只要 $i$ 上有单位对象，必有 $\rho_i\ge0$。更强地，
\[
 \boxed{\begin{array}{ll}
  \rho_i\ge1,
     &\text{若有某个 }i\text{ 单位对象还命中任何其他方向},\\
  \rho_i\ge1-1/\operatorname{den}(\alpha_i),
     &\text{对全部有单位对象的方向}.
 \end{array}}                                                       \tag{2}
\]
其中 $\operatorname{den}$ 表示最小正分母。若 $\rho_i<1$，则每个单位对象只命中 $i$，且 $\rho_i=1-1/d_i'$，$d_i'=\operatorname{den}(\alpha_i)$。第 181 稿 (3) 中的余距离此时只有零和一两种，余距离零类共 $d_i'$ 个，平移在其上作单个 $d_i'$ 循环。

合痕轨长 $q>1$ 时，第 175 稿相邻单位列保证该轨每点至少有一个单位对象。特别当 $\rho_i<1$ 时，该稿的相邻单位列对象去掉周期项后一定裂成两件各支撑一个方向的对象，不能是一件不可分解模。当 $\kappa_i>0$ 且有共同命中时，
\[
             \sum_{C\in\mathcal B_i}(1-1/r_C)\le 1-\kappa_i<1.
\]
所以至多有一条非齐次 (B) 管。若有一条，则 $\kappa_i\le 1/r_C$。这些数值结论不要求整个代数周期或任意轨长相同。

## 2　位移的平均代价

固定两个 $i$ 单位对象 $X,Y$，以下在不混淆时略去下标 $i$。第 181 稿给
\[
  D(X,\tau^nY)=2+c(X,\tau^nY)-c(X,\tau^{n+1}Y).
\]
第 182 稿 (6) 给 $c(X,\tau^n Y)=n\kappa_i+O(1)$。对 $0\le n<N$ 取平均，左边趋于 $2-\kappa_i$。在每条 $C\in\mathcal B_i$ 上，$\tau$ 使唯一位置减一，故不同位置指示的平均为 $1-1/r_C$。相减得
\[
      \boxed{\qquad
         \lim_{N\to\infty}\frac1N
          \sum_{n=0}^{N-1}\overline D_i(X,\tau^nY)=\rho_i .
                   \qquad}                                        \tag{3}
\]
这同时适用于 $Y=X$，且余项是非负整数。若 $\rho_i<1$，任意两件的余距离零类必在同一平移轨内。对 $Y=X$，存在正整数 $n$ 使 $\overline D_i(X,\tau^n X)=0$，否则平均至少为一。因而所有余距离零类组成单个有限平移轨。

## 3　为什么共同命中一定多花一份

若 $\overline D_i(X,\tau^n X)=0$ 对某个 $n>0$ 成立，则 $X$ 只命中 $i$。事实上取 $N$ 是 $n$ 及所有 $r_C$ 的公倍数，平移保持余距离，故余距离仍为零。所有位置相同，第 181 稿给 $\tau^N X\simeq\Theta_i^l X$ 对某个整数 $l$ 成立。若 $b_j(X)>0$ 且 $j\ne i$，对 $\tau^{aN}X$ 用 $\epsilon_j(X,-)$ 测试。等式右侧由第 182 稿 (5) 对所有 $a$ 有界，左侧由该稿 (6) 的非零率无界，矛盾。这就由 (3) 得到 (2) 的第一条。

## 4　分母和精确余距离

给定一个单位对象 $X$，令
\[
           \mu_n=c(X,\tau^n X)-\sum_{C\in\mathcal B_i}\lceil n/r_C\rceil,
                 \qquad n\in\mathbb Z .
\]
则
\[
   \mu_{a+b}\le\mu_a+\mu_b,\quad
   \mu_n+\mu_{1-n}=2-m_i,\quad
        0\le\mu_n-n\alpha_i\le\rho_i.                               \tag{4}
\]
核对第一条时不能把两个次可加式直接相减。取固定顺序令 $T$ 为所有 $T_C$ 各一次的复合。第 180 稿 (5) 和与 $\tau$ 交换说明 $T$ 同时作用时保持 $c$。第 181 稿逐口位置式说明
\[
                          \mu_n=c(X,(T\tau)^n X).
\]
事实上每个口从比原位置小 $n$ 步起，作 $n$ 次正向转动，终点落回原位置，每次转入原位置扣一，共扣 $\lceil n/r_C\rceil$ 次。负向用反变换，扣数为负或零。不同管不影响这些位置，故不需各固定管变换彼此交换。于是第一条来自 $c$ 的三角不等式。第二条用 $c(X,\tau^nX)+c(X,\tau^{1-n}X)=2$ 以及两个上取整之和恰为一。由第 182 稿，$\mu_n=n\alpha_i+O(1)$，第一条应用于同一个 $n$ 的正倍，再令倍数趋于无穷，得下界。第二条给上界。

因 $\mu_n$ 为整数，$\rho_i\ge\sup_n(\lceil n\alpha_i\rceil-n\alpha_i)=1-1/d_i'$。若 $\rho_i<1$，则 $\mu_n=\lceil n\alpha_i\rceil$，代入 $n=1$ 得 $\rho_i=1-1/d_i'$。再由位置式
\[
  \overline D_i(X,\tau^n X)=\mu_n+\mu_{-n}=[d_i'\nmid n].
\]
结合 §2 的单轨性即得 §1 的分类。

## 5　标号数与周期口同时约束

假设 $\rho_i<1$。令 $p_{i,1}$ 为系统内 $b_i=1$ 的标号数，$f_C$ 为第 168 稿检出位置数。每一件这样的标号恰提供一组位置，其中每个 $C$ 有 $f_C$ 种可能，再加一个 $d_i'$ 种可能的余距离零类。不同正交标号的 $D_i\ge2$，所以这些组中任两组必须至少两个位置不同。于是令
\[
                  \mathcal L=(d_i',\ (f_C)_{C\in\mathcal B_i})
\]
为带重数的正整数表，得
\[
             \boxed{\qquad
                    p_{i,1}\le \frac{\prod_{v\in\mathcal L} v}
                                      {\max_{v\in\mathcal L}v}.
                         \qquad}                                   \tag{5}
\]
删去最大坐标，其余编码仍为单射。特别若表内只有两项 $u,v$ 大于一，$2p_{i,1}\le u+v$；只有一项或没有时 $p_{i,1}\le1$。若 $d_i'=1$ 且恰有两条管，$2p_{i,1}\le f_{C_1}+f_{C_2}$，两项位置数在第 168 稿总数式中正好可作减项。

这一步没有从 $b_i=1$ 的标号数推出全部非周期标号数。多重方向、取值大于一的对象及非 (B) 周期标号仍须另行控制。无方向时 (1)–(5) 都不应套用。

# 有正交单模的分量也有全移位检测表

2026 年 12 月 29 日。承接[第 287](287-maximal-orthogonal-components.md)、[289](289-exceptional-completion.md)、[291](291-orthogonal-contacts.md)、[292](292-cyclic-paired-orbits.md) 稿。以编号为准。设 $\mathcal U$ 是非空极大相容选管，$\mathcal H$ 是 $\mathcal W$ 中有普通单模的分量，$\mathcal O=(S_j)$ 为这些单模的唯一 $\nu$ 轨，$q=|\mathcal O|$。使用原端内的实际三角。假设第 287、289、291、292 稿的单轨结构和口识别。

**定理。** 取
\[
                \mathcal F_{\mathcal O}
                   =\bigcup_{i=0}^{3}\Sigma^i\mathcal L_{\mathcal O}.
\]
这 $4q$ 件有向秩一项组成一张满足第 300 稿三条件的检测表。而且其共同核理想 $J_{\mathcal F_{\mathcal O}}$ 在 $\mathcal H$ 上幂零。全体 $4q$ 件均取自实际可见单模限制及其移位，不需要逐件单独实现。单模轨本身不是检测表的一部分。

## 1　从角内可见项产生一个短外点模

沿用 $D=e\Lambda e$、$W_j=e_j\Lambda e$，外点商 $\Gamma$，以及诱导 $F$、余诱导 $I$ 和中间延拓 $K$。$L(Y)=\ker(FY\to IY)$。角内可见 $Y$ 给出
\[
      0\to L(Y)\to FY\to KY\to0,\qquad
                          FY\simeq\Sigma_\Lambda K\Omega_D Y
                                      \quad\text{于稳定范畴}.        \tag{1}
\]
后一式可直接验证。为 $Y$ 取 $D$ 投射盖，诱导后为 $FY$ 的投射盖，核由角内顶点生成，因它是 $F\Omega_DY$ 的商。该核的普通底也在角内，且限制为 $\Omega_DY$，所以为 $K\Omega_DY$。由第 289 稿，$FY,KY$ 限制到 $\mathcal H$ 后都在 $\operatorname{add}\mathcal F_{\mathcal O}$，所有移位亦然。

第 84 稿 (3) 给 $D_k(L(Y)e_j)=H_D(Y,W_{\nu j})$。这些同构对外点的右乘相容，对偶侧为 $W_{\nu j}$ 间相应箭的后合，直接由张量 Hom 伴随和 Nakayama 搬运。由第 228 稿 (1) 外点的稳定端环是 $\Gamma/(\operatorname{rad}\Gamma)^2$，故
\[
                         L(Y)(\operatorname{rad}\Gamma)^2=0.        \tag{2}
\]
可取 $L(Y)\ne0$。例如 $W_j$ 的普通底中取一件单模 $V$，则 $H_D(V,W_j)\ne0$，因 $W_j$ 无投射项。$V$ 不可能是所选管里的单模，角内那批额外管 $\mathcal E$ 无单模，其他选管同 $W_j$ 双向正交。也不能在角内正交部分，故 $Y=V$ 可见。于是 $L(Y)$ 有非零不可分解项 $N$，它是 $S_j$ 或顶为 $S_j$、底为 $S_{gj}$ 的长度二单列模，$g$ 是外点圈后继。两者都在 $\mathcal H$。

## 2　由长度二恢复全部单模的检出

若 $R\in\mathcal H$ 被全表消去，由 (1) 得对于任意移位、$\nu$ 次幂，有
\[
                   H_\Lambda(R,\Sigma^a\nu^b N)=0.
\]
若 $N$ 为单模，$\nu$ 传递即给出所有 $S_j$ 的消失。长度二情形，取各 $\nu$ 移动的短列，连接箭 $\delta_i:S_i\to\Sigma S_{gi}$ 及其全体移位都在 $H(R,-)$ 上给同构。但是 $\delta_i$ 在稳定根基内。否则短列的中项投射，然而 $P_i e=W_i\ne0$，中项被 $e$ 消去。全部 $\Sigma^a S_i$ 只有有限多个同构类，因 $\tau^2 S_i=S_i,\ \Sigma^4S_i=\nu^2 S_i$。故任意充分长的这样的连续乘积均为零，只能有
\[
                         H(R,\Sigma^a S_i)=0
                          \quad\text{对一切 }i,a .
\]
$\mathcal H=\operatorname{thick}(\mathcal O)$，故 $R=0$。也可只对普通单模求值，表已经覆盖全部可见项在本分量的限制，其余正交和选管单模无贡献。全表的有限性、双向 $\Phi$ 零、移位封闭和点覆盖分别由第 289、291、292 稿得出。

## 3　共同核理想的定量形式

在 $\mathcal H$ 中，若理想 $J$ 的 $a,b$ 次幂分别被 $H(-,X),H(-,Y)$ 杀掉，则对三角 $X\to Z\to Y\to\Sigma X$，$J^{a+b}$ 被 $H(-,Z)$ 杀掉。先作 $b$ 次前合，箭到 $Y$ 的像为零，提升到 $X$ 后再前合 $a$ 次即可。

取 $J=J_{\mathcal F_{\mathcal O}}$。由 (1) 旋转后作上述检验，$J^2$ 对 $N$ 的所有移动消失。取 $r$ 为全部 $\Sigma^a S_i$ 的基本直和的稳定端环根基幂零指数。长度二情形，连续 $r$ 支移动后的 $\delta$ 复合为零。其锥由 $r$ 个 $N$ 的移动滤过，由八面体归纳。于是 $J^{2r}$ 对该锥消失，因复合零，端点的移位是锥的直和项，故对全部 $S_i$ 亦消失。若 $N$ 长度一同一界也成立。故
\[
                   J^{2r}\subseteq J_{S_*},\qquad
                       J^{2r\ell\ell(\Lambda)}=0
\]
其中 $S_*$ 为原端全部普通单模和。这里的三角和八面体只在有正交单模的实际端中使用。

**范围。** 这一步使第 300、301、303 稿的构造可在有单模分量使用。第 302 稿仍不能直接照搬，因为可表标号 $M_{\mathcal O}$ 不在该非可表清单中，不能从 $\Phi(\mathcal F_{\mathcal O},X)=0$ 推出 $\Phi(M_{\mathcal O},X)=0$。

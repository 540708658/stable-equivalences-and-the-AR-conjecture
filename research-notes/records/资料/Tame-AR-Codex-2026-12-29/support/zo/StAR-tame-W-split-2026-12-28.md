# 每个有限清单上都能读出正交部分的不可分解重数

项目 2，2026 年 12 月 28 日。独立研究稿，待复核。用[限制稿](StAR-tame-W-restriction-2026-12-28.md)、[完备稿](StAR-tame-W-completion-2026-12-28.md)及其假设。尤其 $\mathcal U$ 是补全选管，$\mathcal W=\mathcal U^\perp\ne0$，$M_X=H(-,X)|_{\mathcal W}$。混合对象没有 $\mathcal U$ 或 $\mathcal W$ 项。$B$ 为自然变换模经有限可表分解。取全部 $M_X$ 在 $B$ 中的加性及幂等完备闭包 $\mathcal P$，写 $m_P(X)$ 为不可分解 $P\in\mathcal P$ 在 $M_X$ 中的直和重数。$K_\epsilon$ 是除掉两侧根基的稳定分裂数值群，$K_U$ 为全部选管对象生成的子群。

## 1　单独读出任一项

**定理。** 对任意有限批混合对象 $X_1,\dots,X_t$，令 $X=\bigoplus X_i$。对 $M_X$ 的每种不可分解直和项 $P$，存在一支实际稳定三角
\[
  R\longrightarrow X\longrightarrow Y\to\Sigma R,\qquad
                          R\in\mathcal W,\quad Y\in\mathcal V
\]
使
\[
                  \epsilon(X-Y,X_i)=m_P(X_i)\qquad(1\le i\le t).
                                                                    \tag{1}
\]
行 $\epsilon(X-Y,-)$ 在所有实际对象上非负。这里的实现箭可依赖整个有限清单。没有断言同时分开无穷多个类型的只需一支箭。

**证明。** 置 $M=M_X$，$A_*=\operatorname{End}M$，$B_*=B(M,M)$，$F=\ker(A_*\to B_*)$。$F$ 有限维，且幂零。确实其元素全由经过 $\mathcal W$ 的 $X$ 的自箭限制得到，后者属有限维稳定端环的根基。完备稿 §6 给 $B_*$ 一个余维有限的开双边理想，其幂定义完备分离拓扑且包含于 Jacobson 根基。故 $B_*$ 半完备，可在有限维商中先取原始幂等元，再逐级提升。因而 $\mathcal P$ 是 Krull–Schmidt 范畴，每件对象只含有限种项。各剩余除环均为 $k$。

设 $L$ 为与 $P$ 对应的单左 $B_*$ 模。取左理想 $D\subset B_*$ 使 $B_*/D=L$，其逆像 $D'\subset A_*$ 含 $F$。置
\[
            K=\bigcap_{a\in D'}\ker a\subset M .
\]
则 $\{u\in A_*:uK=0\}=D'$。事实上 $B_*$ 左 Noether，$F$ 有限维，故 $D'$ 由有限支 $a_1,\dots,a_h$ 左生成。$uK=0$ 令 $u$ 经列箭 $M\to M^h$ 的像分解，由 $M$ 内射延到 $M^h$，即 $u\in D'$。

对 $K$ 内所有有限生成子函子 $N$，左理想 $D_N'=\{u:uN=0\}$ 都含 $D'$，交为 $D'$。$A_*/D'$ 有限维，取有限和即得一个 $N$ 使 $D_N'=D'$。由内射性，$\operatorname{Nat}(N,M)=A_*/D'$，经有限可表分解的箭是 $F$ 的限制，故为零。于是
\[
                         B(N,M)=L.
\]
将 $N$ 用有限可表满到，限制稿 §3 给所求三角。投影到 $M_{X_i}$ 的幂等元在 $L$ 上的秩恰为 $m_P(X_i)$，由限制稿 (2) 得 (1)。这个证明也说明为何不能把所有有限生成子函子当成有限表示函子。

## 2　限制同构能升成一支选管锥箭

若混合对象 $X,Y$ 满足 $M_X\simeq M_Y$ 于 $\mathcal P$，则该同构可提升为自然函子同构，因为 $\operatorname{End}(M_X\oplus M_Y)$ 内经有限可表分解的理想幂零。由完备稿 §§3、6，可取 $a:X\to Y_n$，它在 $M_{q_Y^n}$ 的识别下与所给同构在半单商中一致。这里稠密性只需对有限批测试使用，根基是开的。故 $M_a$ 在 $B$ 中可逆，也就在自然变换范畴中可逆。

对 $\mathcal W$ 全部源和全部移位作长正合，可得 $\operatorname{Cone}(a)\in\mathcal W^\perp=\mathcal U$，最后用[双正交稿](StAR-tame-double-perp-2026-12-28.md)。这一步不能把有限批测试上的可逆直接当作对全部源可逆。先过开根基再提升是必要的。

若 $R\to X\to Y'\to\Sigma R$ 有 $R\in\mathcal U,\ X,Y'\in\mathcal V$，则
\[
                 [X]-[Y']=-[\Sigma R]\quad\text{于 }K_\epsilon .   \tag{2}
\]
对 $Z\in\mathcal V$ 右端的值是 $h(Z,\mathbb S R)=h(R,Z)$，用完备稿 (1)。对 $Z\in\mathcal U$，左端是 $h(X,Z)-h(Y',Z)$。由长正合，等于 $H(X,Z)\to H(R,Z)$ 的秩减 $H(\Sigma R,Z)\to H(Y',Z)$ 的秩。第一支的像正是 $J(R,Z)$。一向因经 $\mathcal V$ 分解的管间箭落在无限根基，另一向因 $J(\Omega Y',Z)=0$。同样第二支的核是 $J(\Sigma R,Z)$。于是结果为 $d(Z,\mathbb S R)-d(\Sigma R,Z)$，正是 (2)。

## 3　整个剩余数值群的精确描述

有短正合列
\[
  \boxed{\quad 0\to K_U\to K_\epsilon
        \xrightarrow{[X]\mapsto[M_X]}
            \langle [M_X]:X\in\mathcal T\rangle
                    \subseteq K_0^\oplus(\mathcal P)\to0 .\quad}    \tag{3}
\]
其中右项指像子群，未假设每个幂等项都单独实现。确实任一有限支撑数值关系在 (1) 下都给每个重数的关系，$M_X$ 对选管和 $\mathcal W$ 项在 $B$ 中均为零。这给良定义性。反过来，若两个和的限制类相等，去掉选管及 $\mathcal W$ 项后所余混合对象的限制同构。用 §2 和 (2) 先对 $a$ 再对 $q_Y^n$，即得差在 $K_U$ 中。这里 $\mathcal W$ 项本身在 $K_\epsilon$ 中全零。

若 $r_b$ 是全部对象列 $b(X)$ 的有理秩，$r_C$ 是管秩，则
\[
       \operatorname{rk}K_U
            =r_b+\sum_{C\in\mathcal U}(r_C-1).                     \tag{4}
\]
对选管与选管配对，只剩有限路径 Euler 差，每条管按口的矩阵为单位阵减循环置换，准长更高的类可按占用区间拆成各口之和。这一点可由路径最低准长公式逐项相减，或由管的逐层短列得到。对管外对象 $Z$，管内的 $V$ 作用值是 $-h(Z,\tau V)$，在逐层分解中同样相加，因为无限根基余项无网格缺额，见 tame [第 170 稿 §2](../../tame/170-all-periodic-slots.md)。故每管内先剩 $r_C-1$ 个独立方向，整轨和剩在混合对象上的 $-b_C(\Sigma Z)$，给 (4)。这里仅取对象值的秩，不用箭秩独立性来增加它。

## 4　计数下界与缺口

给一套实际系统 $\mathcal Z$，$m=|\mathcal Z|$。按[补标号稿](StAR-tame-fill-2026-12-28.md)取 $2m$ 个独立类 $u_j,\Sigma u_j$，用其混合部分涉及的有限清单形成重数矩阵 $V$，每列对应一个虚类，每行对应一个 $P$。于是
\[
              2m\le \operatorname{rk} K_U+\operatorname{rk}V .
\]
还可只看 $\mathcal W$ 中的标号。每个此种 $T$ 补回类 $u_T=X_T-S(T)$ 的行和 $\Sigma u_T$ 的行在 $K_U$ 上恒零，且在对应 $2|\mathcal Z\cap\mathcal W|$ 个列上幺模。因此这些列在限制重数群中生成同秩的整直和因子。具体说，对任何限制项 $P$ 都可取 $\dim B(N_T,P)$，对移位也如此，作为左逆的各整行，再乘幺模矩阵的逆。这里 $N_T$ 是补回箭的限制核。特意保留 $X_T$，单取保留单模作靶时这些行全部取零。

(3) 是对所有未检出管同时成立的消元，(1) 给出了逆向的实际箭检验。尚未得到对全部混合对象的直和项种数的统一有限界，也没有断言上式右边对某套实现恰为 $2m$。同一个一般秩列允许若干不同的限制类型。

# 把有限清单的上界压到平移边界

项目 2，2026 年 12 月 28 日。研究证明，待独立审定。对普通加性稳定等价的两套实际单模同时给界，**允许非 (B) 管，且不用任何管假设**。与[补回稿](StAR-tame-fill-2026-12-28.md)同样一次测试标号及其悬移，但这次配对秩有先验上界。两种配对不相等，下面保留各项修正。

## 1　结论

令 $\mathcal T=\underline{\mathrm{mod}}A$，$A$ 为代数闭域上的有限维自入射代数。删去半单块及稳定孤立部分。孤立对象个数直接比较，不在此处比较其 Nakayama 置换。记稳定 Hom 为 $H$，$\Sigma=\Omega^{-1}$，$\mathbb S=\Sigma\tau=\Omega\nu$。设 $\mathcal C$ 是一组互异的不可分解对象，以下也用同一字母表示其加性闭包。要求

* 对每个 $M$ 有三角
\[
     K_M\to Q_M\xrightarrow{q_M}M\to\Sigma K_M,\qquad
     K_M,Q_M\in\mathcal C,\quad H(\mathcal C,q_M)\text{ 满}.          \tag{1}
\]
* 任一非零 $V$ 均有 $H(\mathcal C,V)\ne0$。

置 $B_{\mathcal C}=\mathcal C\setminus\tau\mathcal C$，集合差按不可分解同构类取。右逼近可取极小，记 $a_M=\langle Q_M\rangle-\langle K_M\rangle$，尖括号是分裂群重数。令 $\mathcal Z$ 为任意普通加性稳定等价下的实际单模像，大小 $m$，允许恒等等价。还可共同施加任意稳定自等价。则
\[
 \boxed{\qquad
  2m-\#(\mathcal Z\cap\mathcal C)-\#(\Sigma\mathcal Z\cap\mathcal C)
                    \ \le\ |B_{\mathcal C}| .\qquad}                 \tag{2}
\]
更精确地，对两个有序列 $\mathcal Z,\Sigma\mathcal Z$ 各自删去落入 $\mathcal C$ 的项，余下每项 $X$ 取 $a_{\tau X}$ 在 $B_{\mathcal C}$ 的坐标，所得列共同在整数上分裂独立。可把右边再换成**实际出现的不同边界坐标数**。若第一条只对部分对象成立，下面的全系统无圈性不能径直沿用。

有限 $\mathcal C$ 下，将 $\mathcal Z$ 同时平移到充分远，两项交集只剩平移周期的标号。设其中有 $p$ 件非周期、$z$ 件周期，$\mathcal Z_{\rm per}$ 为周期标号，则
\[
  2(p+z)\le |B_{\mathcal C}|+
    \min_{a\in\mathbb Z}
     \big(\#(\Sigma^a\mathcal Z_{\rm per}\cap\mathcal C)
       +\#(\Sigma^{a+1}\mathcal Z_{\rm per}\cap\mathcal C)\big).       \tag{3}
\]
这里可先将全族移 $a$ 步，再取周期标号的共同平移周期的大倍数。若 $\mathcal C$ 在 $\nu$ 下封闭，边界和分裂均与 $\nu$ 相容。依 (3) 不能把各个标号的独立最小值先求和。

## 2　有限秩的原因

令 $[C]$ 表示经该清单分解的稳定箭理想，置
\[
 \rho_C(X,Y)=\dim H(X,Y)/[C](X,Y),\qquad
 I_C(Y,Z)=\{f:Y\to Z\mid H(C,f)=0\},\qquad
 b_Y(U)=\dim I_C(Y,\Sigma U).
\]
由 Serre 非退化性有 $\rho_C(X,Y)=b_Y(\tau X)$。的确 $Y\to\mathbb S X$ 与所有 $X\to C\to Y$ 的复合正交，恰当它杀掉所有 $C\to Y$。考虑稳定分裂群上的双线性型
\[
 \boxed{\quad \xi_C(X,Y)=\rho_C(X,Y)-\rho_C(Y,\tau X)
       =\sum_{U\in B_{\mathcal C}} (a_{\tau X})_U
                                \rho_C(\tau^{-1}U,Y).\quad}          \tag{4}
\]
这一步不要求清单检测非零对象。对 (1) 取 $M=\tau X$，有向量空间正合列
\[
 0\to H(Y,M)/[C](Y,M)\to I_C(Y,\Sigma K_M)
   \to I_C(Y,\Sigma Q_M)\to I_C(Y,\Sigma M)\to0.                    \tag{5}
\]
首个箭后接连接箭，核由右逼近性识别。中间的正合性须核对提升仍被清单杀掉。若箭到 $\Sigma Q_M$ 已被杀掉，且在 $\Sigma M$ 上为零，先取其到 $\Sigma K_M$ 的任一提升。因 $H(C,\Sigma K_M)\to H(C,\Sigma Q_M)$ 单，提升自动被杀掉。最后的满性则把 $Y\to\Sigma M$ 经 $Y\to\Sigma K_Y$ 分解，接着用 $K_Y\in\mathcal C$ 把 $K_Y\to M$ 提至 $Q_M$。数维数即得 (4)，因 $U\in\tau\mathcal C$ 时 $\rho_C(\tau^{-1}U,Y)=0$。所以秩至多是边界大小。这里没有将 $\xi_C$ 擅自视为同时平移不变的型。

## 3　为何同一上界内可计两份

对任何一套实际单模像 $Z_i$，矩阵 $b_{Z_i}(Z_j)$ 严格可三角化，即同时置换行列后严格上三角。这是 tame [第 29 稿 §§3–4](../../tame/29-relative-hereditary.md) 的相对遗传论证，下面写清对 (1) 的依赖。

在实际端把清单送过去并加全部投射，称末箭对这批模的 Hom 测试均满的短正合列为相对正合。稳定测试和普通测试等价，因为过投射箭沿满射提升。每件普通模有一步相对投射分解。对约化模取 (1) 的末箭在实际端的代表，补投射使满。核的约化部分在对象层就是送来的 $K_M$，其余项投射。这里使用非孤立部分上加性稳定等价恢复锥对象，见 [第 3 稿 §1](../../tame/03-euler.md)。也可以直接取该稳定箭的极小弱核再补回没有映到中项的部分，不能把原等价预设为三角。原端 $I_C(Z_i,\Sigma Z_j)$ 的非零性只需箭的合成、对象的悬移和清单，故正好检测实际端的非零相对一次扩张。

一步分解使任意相对满射 $L\to N$ 诱导相对 $\operatorname{Ext}^1(M,L)\to\operatorname{Ext}^1(M,N)$ 满，因从第一相对核来的箭可提升。若有任意长的相对扩张路径，沿路径从末端反向逐步提升，得到任意长的普通单列模。每一步得到 $0\to L\to L'\to T\to0$，$T$ 单，模掉 $\operatorname{rad}L$ 后仍非分裂，于是 $\operatorname{rad}L'=L$。这违反实际代数的 Loewy 长度界。故无圈。相同结论适用于 $\tau^{-1}\mathcal C,\mathbb S^{-1}\mathcal C$，因悬移及平移保持 (1)。

在 $\mathcal Z,\Sigma\mathcal Z$ 上分别删掉清单内的项。其余各条对角线上 $\rho_C$ 取一，异标号间取零，因稳定正交且不可分解恒等不会经清单分解。由 (4) 左半式，两个对角块需扣的矩阵为
\[
 \dim I_{\tau^{-1}C}(Z_i,\Sigma Z_j),\qquad
 \dim I_{\mathbb S^{-1}C}(Z_i,\Sigma Z_j),
\]
均如上严格可三角化。又
\[
 \xi_C(\Sigma Z_i,Z_j)
  =\dim I_C(Z_j,\nu Z_i)-\dim I_C(\mathbb S Z_i,\mathbb S Z_j)=0 .
\]
因为 $\nu$ 置换系统，同系统间的箭只有零与同构，后者被检测。故整体矩阵经各块内重排为单位上三角。由 (4) 的分解，它在边界格中给出整左逆。这证明 (2)，不需等价保标量。若事先允许两个删余序列重合，则同一对象会使该方阵有重复行，故证明也排除这种重合。

## 4　实际可取的清单及与旧稿的边界

$\mathcal E=\operatorname{ind}\operatorname{Sub}(A/\operatorname{soc}A)$ 和 $\mathcal D=\operatorname{ind}\operatorname{Fac}J_A$ 均可用。前者取普通右逼近，因含去底投射而满，其核仍在清单加性闭包。后者令 $R M$ 是全部从 $\mathcal D$ 到 $M$ 的普通像之和，$L M=M/R M$ 半单，因 $R M$ 包含根基。用 $R M\to M$ 的三角，$a_M=\langle R M\rangle-\langle\Omega L M\rangle$。两份清单均含全部单模。tame 时有限性按 [第 28 稿 §§1–2](../../tame/28-trace-bijection.md) 引用的 Chen–Chen–Wen–Xia 结果及对偶，(2) 本身不依赖这项有限性定理。

对 $\mathcal E$，由 [第 133 稿 (1)](../../tame/133-zero-remainder.md)，$\rho_{\mathcal E}(X,Y)$ 就是根基切分秩 $i(Y,\mathbb S X)$。在两个非周期尾上，[两尾稿 (1)](StAR-tame-tail-sandwich-2026-12-28.md) 给出 $0\le \rho_{\mathcal E}-d\le e$，差在被选管的正交部分内。不能把 $\rho_{\mathcal E}$ 直接换成 $d$，也不能移用补回稿的单底差类而不计此误差。

当前未证明 $|B_{\mathcal C}|$ 连同 (3) 的周期补项总能压到 $2s(A)$。若只用 $|\mathcal D|$ 或 $|\mathcal E|$，直接丢失了 (4) 中的全部零行。该界旨在对两套实际系统作同一上界，不表示每份任取清单都足以完成计数。


## 5　为何不能在所有对象上直接求秩上界

**反例。** 对任意 $p\ge3$ 取
\[
        A=k[x,y]/(xy,x^p-y^p),\qquad \bar A=A/(x^p).
\]
此处 $\operatorname{soc} A=kx^p$，取 $x^p$ 系数为迹得到对称非退化配对。它是对称特殊双列代数，故 tame，参见 [Schroll，Trivial extensions of gentle algebras and Brauer graph algebras](https://www.sciencedirect.com/science/article/pii/S0021869315004093)。根基平方零商已有无穷多参数的长二模。普通单模只有一件。

对 $1\le l,c\le p-1$ 令
\[
 U_l=A/(y,x^l),\qquad Z_l=\Sigma^2 U_l,\qquad Y_c=A/(x^c).
\]
$U_l$ 以 $1\mapsto x^{p-l}$ 嵌入 $\bar A$，故在 $\mathcal E$ 中。先嵌入 $A$，用 $1\mapsto x^{p+1-l}$，余核 $A/(x^{p+1-l})$ 再以 $1\mapsto (x^l,y)$ 嵌入 $A^2$，核的计算是 $\operatorname{ann}(x^l)\cap\operatorname{ann}(y)=(x^{p+1-l})$（当 $l=1$ 包含共同单底）。两次均为内射包，故
\[
      Z_l=A^2/(x^l,y)A,\qquad \tau Z_l=U_l .
\]
有精确的单位下三角子阵
\[
             \boxed{\qquad \xi_{\mathcal E}(Z_l,Y_c)
                       =\rho_{\mathcal E}(Z_l,Y_c)=[l\ge c].\qquad}  \tag{6}
\]
第二个 $\rho$ 项为零，因为 $\tau Z_l$ 属于清单。普通箭由两生成元的像 $u,v$ 给出，满足 $x^l u+y v=0$。在 $Y_c$ 中两支根基理想交为零，故 $v$ 必在根基，$u$ 能取单位恰当 $l\ge c$。若两者均在根基，箭经 $\operatorname{rad}Y_c$ 分解，该模为两条长度不超过 $p-1$ 的纯支之和，属于 $\operatorname{add}\mathcal E$。

反向，$Z_l\to\bar A$ 的两生成元像都在根基，因为 $x^l,y$ 两支非零且不交。任一其他不可分解 $E\in\mathcal E$ 嵌入 $\bar A^t$ 时像必在根基，否则某一坐标给到 $\bar A$ 的满射，在 $\bar A$ 模中分裂。故 $E$ 被 $y^{p-1}$ 消去，它到 $Y_c$ 的任何箭都进根基。过投射箭同样进根基，因为 $Z_l$ 约化。这证明 (6)。对偶有 $\xi_{\mathcal D}(X,Y)=-\xi_{\mathcal E}(\tau^{-1}D_k X,D_kY)$。

因此即使在单模数恒一的家族中，**整个配对的秩**也无统一上界，不能靠把边界大小换成全矩阵的实际秩来修补。该反例用到不必属于任何系统的测试模，没有排除只对实际标号及其共同移位作进一步压缩。


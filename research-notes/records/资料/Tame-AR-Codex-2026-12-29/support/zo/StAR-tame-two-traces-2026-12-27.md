# 两次取迹后的整主元、支撑压缩及其限制

项目 2 · 2026 年 12 月 27 日。右模，$A$ 在代数闭域上基本自入射，无半单块。实际等价时令 $F:\underline{\rm mod}\,A\to\underline{\rm mod}\,B$ 为加性等价，$X_i$ 为 $B$ 普通单模 $T_i$ 的原像。此处和下文所有稳定对象取无投射项代表。计数保留 $m=s(B),n=s(A)$，$h$ 为非单 $X_i$ 的个数，$d$ 为未匹配 $A$ 点数，故 $m-n=h-d$。稳定 Hom 维数记 $h_A$。

[tame 第 29 稿 §4](../../tame/29-relative-hereditary.md)同时得到了下文单组的 (1)。此处另用真切分高度来证明，允许没有给出另一端的滤过族。合并的关键是把 (1) 用到 $\Omega X$，再与 $X$ 的完整根基切分放在同一张清单上。无需假定等价保指定三角或 $k$ 线性。

## 1　从严格下降证明单组整数分裂

置 $\mathcal D=\operatorname{ind}\operatorname{Fac} J_A$，$W_v=\Omega S_v$，$\mathcal D_0=\mathcal D\setminus\{W_v\}$。对模 $Z$ 令 $RZ$ 为所有 $W_v\to Z$ 的像之和，$LZ=Z/RZ$。这个迹也收集了所有从 $\mathcal D$ 来的箭。$RZ$ 含 $ZJ$，因而 $LZ$ 半单。每个单模属于 $\mathcal D$，故非零 $Z$ 有 $RZ\ne0$。记分裂重数为 $\langle-\rangle$，置
\[
       e(Z)=\langle RZ\rangle-\langle\Omega LZ\rangle .
\]

对任何满足[相对缺额稿](StAR-relative-defect-2026-12-27.md)条件 1、2 的约化族 $Y_i$，有
\[
 h_A(e(Y_i),Y_j)=\delta_{ij}-N_{ij},\qquad
 N_{ij}=\dim\operatorname{im}
 \big(\operatorname{Ext}^1_A(LY_i,RY_j)\to
                             \operatorname{Ext}^1_A(Y_i,Y_j)\big).     \tag{1}
\]
且 $N$ 非负，在某一共同排序下严格上三角。这里第一变量按分裂群线性延拓。事实上对 $\Omega LY_i\to RY_i\to Y_i\to LY_i$ 施行逆变稳定 Hom。由 $RY_i$ 的包含在底上非零，来自 $H(Y_i,Y_j)$ 的像维数是 $\delta_{ij}$。下一段余核由 $\Omega LY_i\to Y_j$ 给出，所有这种箭都经过 $RY_j$，故得 (1)。当两边迹均为真子模时，用[高度稿 (5)](StAR-relative-height-2026-12-27.md)得到 $N_{ij}>0$ 只可能从高到低。$RY_i=Y_i$ 时整行零，把这类点放到最后即可。

这段证明可以直接在非自入射的相对问题中用。将清单换成所有普通投射根基的商的不可分解项，并加入全部普通单模，取这整个清单的迹。普通投射根基无投射内射直和项，取商也不产生此类项。单标号本身就在清单中，非单标号的投射覆盖为投射内射，故 $P(LY_i)$ 亦然。用普通列
\[
        0\to\Omega LY_i\to RY_i\oplus P(LY_i)\to Y_i\to0
\]
代替旋转。在向 $Y_j$ 的 Hom 列中，核端经投射内射的箭可以沿首箭延拓，故余核仍是上述扩张像。中间准确性由同样的延拓并相减得到，因而 (1) 在相对商中仍成立。特别不必有另一端代数。此处得的是 $h_A(-,Y_j)$ 这一方向。

## 2　第二组主元和真正使用的坐标

回到自入射情形。记
\[
 U_i=X_iJ,\quad K_i=R(\Omega X_i),\quad
 H_{jZ}=h_A(X_j,Z),\quad t_i=[\operatorname{top} X_i],\quad
 \lambda_i=[L(\Omega X_i)] .
\]
令 $W$ 表示 $v\mapsto\langle W_v\rangle$。有两个事实。

* 对非单 $X_i$，$U_i,K_i$ 均属于 $\operatorname{add}\mathcal D_0$。任一 $W_v$ 嵌入约化模会分裂，将包含到 $P_v$ 的箭延拓后像只能在 $W_v$。$U_i$ 在根基中不可能有这种分裂项，而不可分解 $\Omega X_i$ 也不可能同构于 $W_v$。并且
\[
                 K_i=\operatorname{rad}\Omega(X_i/\operatorname{soc}X_i).
\]
确实用同一个投射盖源 $P$，后一个合痕是 $\operatorname{soc}X_i$ 在 $P$ 中的原像。任一 $W_v\to\Omega X_i$ 接入 $P$ 后沿 $P_v$ 延拓，延拓的像落在该原像内。反向取满到该原像的投射，限制到根基即可。因而 $K_i$ 的分裂重数就是[tame 第 28 稿 (1)](../../tame/28-trace-bijection.md)中 $X_i/\operatorname{soc}X_i$ 的重新编号。
* $\Omega X$ 也满足条件 1、2。正交由合痕自等价。对任意约化模 $M$，将 $\Sigma M$ 补投射后的普通旗逐步作马蹄，得到对 $M$ 补投射后的 $\Omega X$ 旗。由[相对缺额稿 (12)](StAR-relative-defect-2026-12-27.md)，$\nu X_j\simeq X_{\rho j}$，$\rho$ 保持非单标号。并且
\[
                  h_A(X_j,Z)=h_A(Z,\Omega X_{\rho j}).
\]
直接计算即可。$\dim\operatorname{Hom}(Z,\nu P(X_j))=\dim\operatorname{Hom}(P(X_j),Z)$，减去 $p(Z,\nu X_j)=p(X_j,Z)$ 后给 $\dim\operatorname{Hom}(Z,\Omega\nu X_j)$。再减去 $p(Z,\Omega\nu X_j)=p(\Omega X_j,Z)=\dim\operatorname{Hom}(P(X_j),Z)-\dim\operatorname{Hom}(X_j,Z)$ 即得。

将行、列都限于非单标号，$W$ 只取 $d$ 个未匹配点，$\lambda_i^*$ 指投影到这些点。对每个非单标号置
\[
       a_i=\langle U_i\rangle-Wt_i,\qquad
       b_i=\langle K_i\rangle-W\lambda_i^* .
\]
$X_i$ 的顶只含未匹配点。删掉的已匹配 $W_v$ 在 $H$ 的这些行上全为零，因为 $h_A(X_j,W_v)=h_A(S_v,\nu X_j)$。对 $a_i$ 用真切分，对 $b_i$ 用 (1) 于 $\Omega X$，得
\[
     d_X a_i=\mathbf e_i,\qquad H a_i=0,\qquad
     (H b_i)_j=\delta_{i,\rho j}-N^{\Omega X}_{i,\rho j}.            \tag{2}
\]
$d_X$ 是相对最短重数，实际等价时等于 $d_F$，见[切分复核 §§2–3](StAR-tame-split-2026-12-27.md)。右边是单位三角阵的主子阵再作置换，仍幺模。先用 $H$ 读出 $b$ 系数再用 $d_X$ 读出 $a$ 系数，故 **$2h$ 列一起整分裂**。所有构造与 $\nu$ 交换，等变左逆取实际小矩阵的逆，不依赖所用排序。

## 3　联合秩界

令 $U,K$ 是 $\langle U_i\rangle,\langle K_i\rangle$ 在 $\mathcal D_0$ 的矩阵。对任意系数域均有
\[
          \boxed{\quad 2h\le d+\operatorname{rk}[U,K].\quad}         \tag{3}
\]
事实上 (2) 的全部列只占用 $W$ 和所列两个子空间。有实际等价时先剔除稳定孤立块，以上也可逐特征空间计算，取轨道和则把计数换为轨道数。若只用坐标集合，设 $\mathcal L$ 为 $U,K$ 中实际出现的不可分解项的并，再加未匹配的 $W_v$。则两份非单标号置换格同时分裂嵌入 $\mathbb Z[\mathcal L]$，所以[切分复核 (2)](StAR-tame-split-2026-12-27.md)的每个素数幂和单位根条件都能对这两份同时使用。

若另有切分差矩阵 $Z$ 的列留在同一清单、$d_X Z=HZ=0$，则这些列与前 $2h$ 列的张成空间没有交。记 $Z_0$ 为删去 $W$ 行后的矩阵，只允许使用未匹配 $W$，则
\[
              2h+\operatorname{rk}Z\le d+\operatorname{rk}[U,K,Z_0].
\]
可先用[消元稿 §1](StAR-tame-elimination-2026-12-27.md)消去清单外坐标。若保留已匹配 $W$，须重新计入相应行数。

(3) 的右侧还可能超过 $d+h$。不能只根据两个矩阵各有 $h$ 列便把并秩估成 $h$。第二组主元使用了自入射性，未把它用于一般相对商。

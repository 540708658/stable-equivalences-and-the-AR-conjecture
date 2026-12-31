# T322 独立复核 16　非方阵实现、相对平移与误差层

输入为 [04 C5–8](322-review-04-completion.md)、[05 M1–4](322-review-05-orders.md)、[15 J5](322-review-15-groups.md)。对任一有限全移位检测表 $\mathcal F$ 作复核，表覆盖每一点且内部双向 $\Phi=0$。置 $\mathcal Z=\mathcal F^{\perp_\Phi}$，双向消失，$\mathcal C=\mathcal Z/[\mathcal F]$ 在自然变换中取商，$\mathcal B=B|_{\mathcal Z}/[\mathcal F]$ 在格上取商，$b(X,Y)=\dim\mathcal B(X,Y)$，勿与 T322 的第二极值混用。以下 $T$ 专指相对平移。

## R6　非方阵满分式秩提升，T300:24–40、T270:23–53、T246:19–25，通过

对 $q:C\to X$ 取两个实际可见对象 $Z,Y$，使
\[
 M_Z=C\oplus X'\oplus C',\quad M_Y=X\oplus X',\qquad
 q_0=(q,1_{X'},0):M_Z\longrightarrow M_Y
\]
按直和分块理解。先取 $Y$ 再追加含 $C,X'$ 的实际限制即可。设 $q$ 逐点分式满。在同表取 C8 的参数 $c$，必要时取幂使其中心且两向杀掉 $\Phi$，像记 $w$。以分式右逆乘 $w^D$ 后提升为 $b$，则 $q_0bc=c^{D+1}$ 在靶成立。源变化 $1+bcu$ 是单位，因 $c$ 在根基。故 $q_0+c^{D+1}u$ 是 $q_0$ 到**源**同构。C7–8 的固定精度逼近和 $\Phi$ 的零步提升使此箭可由实际 $Z\to T_{\rm ev}^mY$ 给出，靶用口评价识别。

限制实际纤维后可删 $1_{X'}$ 及其全部移位。对纤维限制到 $C\oplus C'$ 的箭，取 $0\oplus C'$ 的逆像，逐点满到 $C'$。逐点对偶后用 $(C')^*$ 内射得截面，故可要求截面接到 $C\oplus C'$ 正好为 $0\oplus1$。按同一分解删去各移位的平凡段，得
\[
  \cdots\to\Omega C\to\Omega X\xrightarrow{\eta}K
          \xrightarrow i C\xrightarrow q X\to\Sigma K\to\cdots .       \tag{R}
\]
这些是逐点正合列。实际箭在任一支的秩为对应一般秩，因 C7 的分式嵌入保秩。各固定方向取一个同时一般的口测试实际纤维三角，原箭和前一步移位均满，得核、像和各箭秩。实际纤维容有选管或正交部分，前者限制零，后者分式零，二者一般秩都零。删补项后仍有 $0\to K_{\rm frac}\to C_{\rm frac}\to X_{\rm frac}\to0$，$\eta\in\Phi$。分式单的余纤维反向证明，用左乘单位及内射性。这里从未把抽象秩列无条件当成实际秩列。

## R7　逼近及双向可表，T300:9–22、42–66，通过

$\mathcal Z$ 无有限可表项，由检测及 Yoneda。覆盖保证 $B$ 内经表分解的箭包含充分深的全部格，故两种商 Hom 都有限维。非表内不可分解项间 $[\mathcal F]$ 落在根基，取商不合并或分裂这些同构类。

以 $F$ 表示检测表基本和。$E=B(F,F)=\operatorname{Nat}(F,F)$ 有限于完备一元参数环上，$B(F,X)$ 是有限右 $E$ 模。可用同一参数的深幂作标量，投射盖给出极小右逼近 $q:C\to X$，逐点分式满。具体地，先在根基商上按重数取投射和，提升生成元，Nakayama 给满射，根基商极小给右极小。所有移位仍是逼近。对 (R) 施加 $\operatorname{Nat}(F,-)$ 保正合，因为各项逐点有限维、反向逐点对偶的靶 $F^*$ 内射。得
\[
       0\to\operatorname{Nat}(F,K)\to B(F,C)\to B(F,X)\to0 .
\]
于是 $\Phi(F,K)=0$，Serre 对偶给另一向。$i$ 是左逼近，由 $\Phi(\Omega X,F)=0$。若 $K$ 含表内项，投影经 $i$ 延拓，$q$ 消去非零裂单，矛盾。若 $X$ 无表内项，则 $i$ 左极小，否则 $C$ 上被 $i$ 消去的裂满经 $q$ 分解，迫使 $X$ 有表内项。

对 $L\in\mathcal Z$，前接 $\eta$ 与后接 $\Sigma\eta$ 给
\[
 \mathcal C(K,L)\simeq\Phi(\Omega X,L),\qquad
 \mathcal C(L,X)\simeq\Phi(L,\Sigma K).                              \tag{R1}
\]
第一式的像包含在右端，反向因前接 $\Omega q$ 在 $\Phi$ 上零。核是经 $i$ 分解的箭，恰为 $[\mathcal F]$。第二式用 $q$。由表示唯一性，对 $\Sigma X$ 用第一式定义 $TX$，通用元为 $\eta_X:X\to TX$。将同段的第二式整体移回便得 $\mathcal C(-,X)=\Phi(-,TX)$，通过**同一个** $\eta_X$。故 $\mathcal C(X,Y)\to\mathcal C(TX,TY)$ 同构，任意左逼近的反向构造给本质满。$\Sigma,\tau$ 等与 $T$ 交换到同构，因表示的双函子相容。对非极小逼近同样得到商中的 (R1)。由 C6 对偶，$\mathcal C(X,Y)^*=\mathcal C(Y,\mathbb S T^{-2}X)$，无需商有三角结构。

## R8　误差层，T301:5–22，通过，区分交与像

令 $\Phi^2$ 的中间项限于 $\mathcal Z$。因 $\Phi$ 两向消掉 $[\mathcal F]$，它是 $\mathcal C$ 上的双函子。任一 $\Phi$ 箭经 $\eta_X$ 分解，可取自然变换代表复合，故 $\Phi(TX,Y)$ 在 $\mathcal C(TX,Y)$ 的像恰对应 $\Phi^2(X,Y)$。于是
\[
 \dim(\Phi/\Phi^2)(X,Y)=b(TX,Y).
\]
$\Phi(X,Y)$ 中经表分解的部分恰为前接 $\eta_{T^{-1}X}$ 之核。对偶后是后接 $\mathbb S\eta_{T^{-1}X}$ 的余核，其像是 $\Phi^2(Y,\mathbb S X)$，由通用元的两向性质。故
\[
 \dim(\Phi\cap[\mathcal F])(X,Y)=b(TY,\mathbb S X),\quad
 \phi(T^{-1}X,Y)-\phi(X,Y)=b(X,Y)-b(TY,\mathbb S X).                 \tag{R2}
\]
自然性给 $(Tu)\eta_X=\eta_Yu$ 在 $\Phi$ 内成立，取 $u=\eta_X$，再用前接同构，得 $T(\eta_X)=\eta_{TX}$ 在 $\mathcal C$ 内成立。故 $T$ 保持 $\Phi$ 的像，诱导 $\mathcal B$ 自等价。没有假设 $\Phi\to\mathcal C$ 单。

## R9　有限轨平衡与幂零，T301:24–43、T317:38–60，通过

初始表 $\mathcal F_0$ 上任意非自由组 $\mathcal P$ 对应的 X1 箭 $X\to Y$ 给 $TX=\Sigma Y$，因为中项到 $X$ 的箭是右逼近，任一从表内项来的箭后接连接箭属于零 $\Phi$。相对平移与移动交换。故每组是单一 $T,\Sigma,\tau$ 联合轨。第二类 $TP=\Sigma\nu^{-a}P$，由 $3a=1\bmod q$ 得 $T^3P=\Sigma^3\nu^{-1}P=\mathbb S P$。第三类 $T^2=\Sigma^2\mathbb S^{-1}=\mathbb S$，这里用 J4 的代表及 $\tau^2=1$。第四类由三角路末端为 $\nu^{-1}$ 移动也得 $T^3=\mathbb S$。这些是相关项的同构类等式。

取 $m=3,2,3$ 分别对应三组。$\Phi(X,\mathbb S X)=0$ 由自身 $\Phi(X,X)=0$ 对偶得到。任意 $m$ 重 $\Phi$ 复合从 $X$ 出发，可先从第一支提取 $\eta_X$，第二支与剩下的自然变换复合后仍属 $\Phi$，再提取 $\eta_{TX}$，依此归纳。连续 $m$ 支通用箭的复合已为零。入向同理。这只要求每一步的中间项在 $\mathcal Z$。若 $b(\mathcal P,L)=0$，则 $\Phi(X,L)=\Phi^2(X,L)=\Phi(TX,L)\eta_X$，再迭代即零，不需要所有表外项同时幂零。反向同理。按有限 $\mathcal P$ 对 (R2) 求和，得
\[
               \sum_{X\in\mathcal P}b(X,L)=
               \sum_{X\in\mathcal P}b(L,X) .                         \tag{R3}
\]
未要求 $L$ 的轨有限。T301 对第三、第四类的适用由上述直接计算给出，不引用早期 T297–298 的位置分隔结论。


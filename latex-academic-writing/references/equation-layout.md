# 公式布局示例与验收

用于新稿的关键公式编排、复杂行内表达式重排，以及读者反馈公式难读时的复查。这里补充 LaTeX 布局判断；符号含义、粗斜体和单位沿用共用公式技能。既有模板与用户明确选择优先。

## 从正文中提取关键关系

行内适合 `\(k>0\)`、`\(R_c=0\)` 及短定义。一个句子里接连出现基本解、积分表示、离散式和两组系数时，先拆清论述，再分别展示需要读者逐项阅读的关系。公式后就近解释首次出现的符号，不把全部说明挤进公式内部。

展示式使用数学结构：分式用 `\frac`，分段用 `cases`，积分及求和由展示环境给出合适尺寸与上下限。不要把普通文本、手动空格、斜杠链或图片当作可编辑的数学结构。短行内分数或比值仍可按所在句子的可读性使用紧凑写法。

长公式先按数学结构拆开：例如总热阻可先定义为若干热阻之和，再写热流与总热阻的关系；不要继续叠加分式层数或用 `\resizebox` 压小整式。修改时核对量纲、正负号、求和范围与原始表达式等价。

## 环境与字体

下面是一份可单独编译的排版示例，不是用户算例或计算数据。使用 XeLaTeX、`unicode-math`，采用与 Times 风格正文协调的一组字体。已有模板若采用其他匹配字体，保留其选择；不要在现有工程中机械追加第二套数学字体宏包。

~~~tex
\documentclass[UTF8,a4paper,zihao=-4,fontset=fandol]{ctexart}
\usepackage[margin=2.5cm]{geometry}
\usepackage{fontspec}
\setmainfont{TeX Gyre Termes}
\usepackage{amsmath,unicode-math}
\setmathfont{TeX Gyre Termes Math}
\usepackage[hidelinks]{hyperref}
\begin{document}

材料参数满足 \(k>0\)。采用外法向约定，界面两侧有
\begin{equation}
  \left\{\begin{aligned}
    k_aq_a+k_bq_b &= 0,\\
    T_a-T_b+R_c k_aq_a &= 0.
  \end{aligned}\right.
  \label{eq:interface}
\end{equation}
式\eqref{eq:interface}分别表达热流守恒与温度跳跃关系。

离散边界积分方程写为
\begin{equation}
  \frac{1}{2}T_i+\sum_{j=1}^{N}H_{ij}T_j
  =\sum_{j=1}^{N}G_{ij}q_j,
  \qquad i=1,\ldots,N.
  \label{eq:discrete}
\end{equation}
其中 \(G_{ij}\)、\(H_{ij}\) 为标量影响系数。

分段场单独展示为
\begin{equation}
  T(x,y)=
  \begin{cases}
    x\left(1+\dfrac{B}{r^2}\right), & r\geq a,\\[4pt]
    \dfrac{2x}{1+\kappa}, & r<a.
  \end{cases}
  \label{eq:piecewise}
\end{equation}
这里 \(r=\sqrt{x^2+y^2}\)，其余符号在使用处定义。

较长的热阻关系可引入辅助量，按等号对齐：
\begin{align}
  R_{\mathrm{tot}}
    &=\frac{L_1}{k_1}+R_c+\frac{L_2}{k_2}+\frac{1}{h},
    \label{eq:resistance}\\
  Q&=\frac{\Delta T}{R_{\mathrm{tot}}}.
    \label{eq:heat}
\end{align}
式\eqref{eq:resistance}与式\eqref{eq:heat}可分别引用；
若只需一个总编号，可改用 \texttt{equation} 内的 \texttt{aligned}。

\end{document}
~~~

只有一个公式组总编号时，在外层 `equation` 中设置 `\label`；需要逐行编号时，放在 `align` 的对应行。辅助关系不被单独引用时，可用相应无编号环境，不要求为了版式统一而把所有公式编号。

## 分页与视觉复查

- 先让 TeX 自然分页。若最终 PDF 中引出语停在页末、公式单独落到次页，可在该处局部使用 `\nopagebreak[4]` 或合适的局部保留空间办法，再检查页面上下两端。避免把所有公式和前后段落绑定成不可分割长块。
- 一般不让一个紧凑的界面条件组或分段函数跨页。确实很长的推导可在数学上自然的位置续页，不使用全局禁止或允许分页来掩盖局部问题。
- 公式尺寸跟随正文；在最终阅读尺寸确认分母、上下标和求和限清楚，编号不贴住式子，公式上下留白适度。不要用固定的大间距、空白页或更小字号补救结构问题。
- 检查数学字体实际嵌入及显示，尤其是向量与标量、希腊字母、积分号和成对括号。正文与数学字体“均存在”并不等于视觉协调。
- 逐项核对公式内容，再看所在页和相邻页：裁切、重叠、断行、孤立引出语、连续公式过密及因绑定造成的大块空白。保留 `\label`/`\eqref`，编译至引用稳定。无 `Overfull` 警告仍需看最终 PDF。

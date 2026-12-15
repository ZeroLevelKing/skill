---
name: latex-academic-writing
description: "创建、撰写、润色、编译和检查 LaTeX 学术论文与期刊投稿源码，维护 .tex、.bib、公式、图表及交叉引用。英文新稿默认采用 Writing_in_English 的 Elsevier elsarticle 模板，支持已有工程和指定期刊模板。幻灯片交给 Beamer 技能。"
---

# LaTeX 学术论文写作

涉及学术内容时先读同级 [学术撰写](../academic-writing/SKILL.md)，据此处理论证、证据和中英文表达。仅修编译或排版时保持原文及论断强度。只请求片段时返回能嵌入当前导言区的源码，说明新增依赖。

## 选择工程

- 修改已有项目时定位主文件、子文件、文献后端和构建配置，尽可能先复现原稿。保留用户的类文件、宏、标签、引用键、分文件方式和未完成改动。换模板时在副本中迁移。
- 有指定期刊或课程模板时优先遵从，核实其实际投稿要求。保留模板自带的前置信息、字体、页边距和文献样式，避免重复加载冲突宏包。
- 无指定模板的英文新稿，复制 [main.tex](assets/elsarticle/main.tex) 和 [references.bib](assets/elsarticle/references.bib) 到独立工作目录，按需新建 figures/。该骨架源自 Writing_in_English.zip，采用 elsarticle 的 preprint、12pt 和单栏设置。不要把教学样稿的作者、模型、图件、合成数值、参考文献或课程说明带入新稿。
- 中文稿优先使用现有中文模板。没有指定时可用 ctexart 和 XeLaTeX，重建相应的题名、摘要和关键词结构，检查中文字体与书签。不要把 elsarticle 的 frontmatter 原样移植到其他文档类。

## 从研究材料到各节

1. 将研究问题、比较基准、图表、数据来源、文献证据和可支持的结论对应起来。缺材料时先写有依据的部分，关键缺项在交付说明中列出。
2. 引言按具体问题综合已有研究，说明本文解决的缺口。理论部分交代假设、控制方程与初边值条件，方法部分说明如何求解和验证。根据研究类型合并、改名或删除骨架中的章节。
3. 结果按研究问题组织。先在正文引出图表，报告变化幅度、单位、工况及比较对象，再结合理论或对照解释机制。区分直接测量、计算结果和推断。数值论文分别说明离散误差、收敛性和物理验证所能支持的判断。
4. 结论回应问题，最后核对标题、摘要、关键词和正文的范围、术语、数值及有效数字。只填真实署名、单位、通讯信息、致谢和声明。匿名稿同时检查 PDF 元数据。

## 默认模板约定

- 在 frontmatter 内填写题名、作者、摘要和 keyword。用 inst1 等键关联作者与地址，用 \sep 分隔关键词。按需启用骨架中的通讯作者示例，在姓名后以 \texorpdfstring{\corref{cor1}}{} 保留可见标记并避免污染 PDF 作者字段。用 \ead 和 \cortext 配对填写邮箱与脚注。
- 沿用 amsmath、amssymb。行内量用数学模式，单式用 equation，多行推导用 align，分段与矩阵用 cases 和 bmatrix。符号首次出现时定义，物理量与单位用 siunitx 的 \qty、\unit 等。公式作为句子成分保留必要标点。用 Equation~\eqref{eq:model} 自动引用，避免双重括号。
- 图片使用相对路径，线图优先已有矢量 PDF，照片或栅格场图保留足够分辨率。源包图片在根目录，骨架声明了 figures/，复用工程时按实际路径核对同名文件。用 \linewidth 控制宽度，单图可从 0.85\linewidth 起调。并排子图可各用 0.45\linewidth，内部图片用 \linewidth，两个 subfigure 之间用 \hfill% 且不插空行。检查最终是否并排。
- 图题在下、表题在上，三线表用 booktabs，数值列可用 S 对齐，单位写入列头。图表及子图的 \label 放在对应 \caption 之后。用 Fig.~\ref{fig:chain}、Table~\ref{tab:parameters} 等引用，章节标签用 sec: 前缀。保留已有命名体系。
- 默认用 \cite{key} 和 BibTeX。首次引用时取消 main.tex 末尾 \bibliographystyle{elsarticle-num} 与 \bibliography{references} 两行的注释。核对每个键与实际文献、引用位置及原文支持范围。使用 Zotero 导出时保留稳定键，避免手改会被自动导出覆盖的库。已有 biblatex 工程沿用其后端与输出命令。

## 编译与交付

在工程根目录运行默认命令，按工程替换入口和引擎。

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error main.tex
~~~

- XeLaTeX 工程改用 -xelatex。缺少 latexmk 时，运行相应引擎，按实际引用运行 bibtex main 或 biber main，再编译至引用稳定。首次出错先查首个真实错误，修复后复编。
- 检查最终 .log 和文献日志中的缺字、未解析引用、重复标签、溢出版心及书签警告。渲染 PDF 检查首页、公式、图表与子图、分页和参考文献。区分编译成功、视觉检查和学术核实的范围。
- 完整交付包括可编辑源码、所需图片、文献库、项目专用依赖和 PDF。投稿打包按目标要求处理 .bbl、类与样式文件，在干净目录复编，排除缓存、无关材料和个人绝对路径。说明实际编译命令、验证范围与遗留问题。

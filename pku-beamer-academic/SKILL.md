---
name: pku-beamer-academic
description: 使用 LaTeX Beamer 创建、修改和编译学术报告幻灯片（slides、slider、答辩、组会、研讨会、会议报告），默认采用北京大学风格。用户要求制作学术报告 slides 且未指定格式时也使用此 skill；明确要求 PPTX、Google Slides 或其他格式时遵从指定格式。
---

# 北京大学学术 Beamer

面向学术报告生成可继续编辑的 LaTeX 项目与编译后的 PDF。使用中文或英文取决于用户和听众，不把所有报告都写成中文。

## 必须保留的用户偏好

- 内容页参考 Beamer 的 Madrid 学术主题，默认 16:9、浅灰页面，以北大红作为基准色：页面标题色带采用红底浅色字，正文保持深色。正文内容分组采用开放式排版：深色小标题、细分隔线、与页面一致的背景及留白，不使用红底白字的大块标题帽、粉色底板、圆角卡片、阴影或嵌套框。封面和结束页采用独立版式：官方横式组合标识、左对齐深色大标题、细分隔线和底部北大红饰带，不使用大圆角色块面板。无侧栏、阴影、装饰水印、导航条和翻页图标；设置 `\setbeamertemplate{navigation symbols}{}`。内容页页脚以细线分隔，显示简短作者、学校、报告短标题及当前页/总页数。
- 中文正文和标题均为黑体 `SimHei`，英文正文和标题均为 `Times New Roman`，公式为 `Latin Modern Math`。Beamer 默认无衬线字体可能覆盖英文选择，因此同时设置 `\setmainfont` 与 `\setsansfont`，使用 `professionalfonts` 和 `serif` 字体主题。
- 用 XeLaTeX 编译，不用 pdfLaTeX。通过 `ctex` 的 `fontset=none` 明确控制中文字体，通过 `unicode-math` 明确控制公式字体。不要同时加载 `mathptmx`、`newtxmath` 等替换公式字体的包。
- 内容页及备份页标题栏右端留出 20mm 浅色区域，红色色带到此为止；官方校徽 `assets/pku-logo.png` 居中放在这块留白中，与标题栏垂直对齐，不叠在红底上。默认标题栏高 14mm，校徽距页顶 2.5mm、右边 5.5mm，高 9mm。长标题在红色色带内换行或缩短，不能侵入校徽区。封面及结束页改用 `assets/pku-lockup.png` 官方“校徽＋中英文校名”横式组合，置于左上方，不重复叠加圆形校徽。用模板的 `\PKUSpecialPagetrue` / `\PKUSpecialPagefalse` 在对应 frame 外切换。保持纵横比与留白；不要重绘、拉伸、裁切或用普通字体拼出官方校名组合。色彩和来源见 [品牌资源](references/branding.md)。
- 在结论页之后设置独立结束页，与封面共用 `\PKUSpecialLayout`，显示“谢谢 / Questions and discussion”、报告人及学校。封面和结束页用 plain、noframenumbering，不显示正文页脚。封面标题最多两行，过长时调整分行和纵向间距，避免与副标题及报告人信息重叠。按报告语言调整文案；只在用户提供时添加联系方式。有备份材料时结束页位于主报告末尾、备份页之前。
- 内容页红色标题栏仅右上、右下角采用 2mm 圆角，左侧保持贴齐页面直角；右侧校徽留白区保持不变。
- 用户明确指定其他比例、主题或字体时，以当次要求为准。

## 工作方式

1. 从现有材料识别研究问题、核心贡献、方法、证据、局限和结论。根据时长与听众调整篇幅；信息缺失时采用可说明的合理假设，只追问会改变主要内容的事项。
2. 将 `assets/main.tex`、`assets/pku-logo.png` 和 `assets/pku-lockup.png` 复制到报告专属项目目录，保持相对路径。按真实材料改写样稿；样稿中的二次函数只是字体与公式测试，不是科研结论。
3. 每页围绕一个论点组织内容，优先结果导向的标题、可读的图表和少量关键公式。复杂推导放备份页。不要用 `shrink` 或极小字号掩盖超载。解释新符号；真实图表保留单位、图例、误差定义和来源。不编造文献、数据、结果或作者身份。
4. 在目标环境检查 `xelatex`、`latexmk`、`kpsewhich`，以及 `beamer.cls`、`ctex.sty`、`unicode-math.sty` 与所需字体。当前机器的已验证环境见 [环境记录](references/environment.md)，但记录不替代实际编译。缺少商业字体时先检查 Windows 已安装字体，不从不明站点下载字体；没有合法字体来源时报告缺失，不悄悄改成替代字体。
5. 在项目目录运行 `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`。若没有 latexmk，运行 XeLaTeX 至少两遍，直到交叉引用和总页数稳定。有参考文献时按实际后端运行 BibTeX/Biber 并复编。
6. 检查日志中的编译错误、缺字、字体替代、未定义引用和 overfull box。用 `pdffonts main.pdf` 核对嵌入字体，中文可显示为 `SimHei` 或 `SimHei,Bold`，英文为 `TimesNewRomanPS...`，数学为 `LatinModernMath...`；按实际使用字形判断，不要求未使用的字体变体出现。
7. 用 `pdftoppm -scale-to 1600 -png main.pdf preview` 渲染并查看页面，确认无裁切、重叠、缺字、低对比及导航按钮。重点检查封面、最密集内容页、公式页和末页。修改后重编译并复查受影响页面。
8. 交付完整 `.tex` 项目、相对路径引用的资源和最终 PDF，说明编译命令与实际验证结果。不要把本机字体二进制复制进项目，也不要把生成的缓存或测试日志当成模板资产。

默认自动匹配上述学术幻灯片任务，也可显式调用 `$pku-beamer-academic`。

## 同一小节跨页

- 小节首页用带标题的普通 `frame`。同一推导、图表或算例一页放不下时，按内容自然分段，后续页优先用 `\begin{PKUContinuation} ... \end{PKUContinuation}`，每页一个环境，可连续使用。不要为了演示版式而强行拆页。
- 续页省去红色标题栏、右上校徽及其占位，正文从上方开始，可直接接续公式、图表或使用简短的正文小标题。保留正文页脚和连续页码。不要加 `\frametitle`、`plain` 或 `noframenumbering`。新小节或独立新主题换回 `\begin{frame}{标题}`，自动恢复标题栏和校徽。
- 主模板的二次函数示例包含一张有标题的首页和两张续页。编译后检查续页顶部、页脚、页码和下一张普通页的标题栏。

## 正文分组样式

- 普通页保留北大红标题栏，续页按上节省略。正文 block 使用独立的轻量样式。
- 默认 block 使用深色标题、细线和开放式正文；exampleblock 与 alertblock 同样保持无面板、无阴影的轻量层级。强调重点用文字、少量红色标记与布局完成，不靠叠加色块。
- 多个研究任务或评价维度优先使用模板 `\PKUResearchRow{序号}{研究问题}{任务内容}{补充说明}`，从上到下对齐；序号可按语义需要使用，不为装饰强行编号。不要默认采用截图式的红帽圆角三卡片布局。
- 小标题保持简洁，避免单字掉到下一行；超长内容改写、合理分行或拆页，不缩小正文硬塞。
- `assets/content-groups-demo.tex` 是可编译的布局示例，需与两张品牌 PNG 放在同一项目目录；其中任务文字来自用户提供的截图，仅演示排版，不作为其他报告的研究材料。预览见 `assets/content-groups-preview.png`。

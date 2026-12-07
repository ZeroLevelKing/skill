# 本机环境

检查日期：2026-10-26；Windows；用户 ZL。

- TeX Live 2026：`C:\texlive\2026\bin\windows`，含 XeLaTeX、LuaLaTeX、latexmk、kpsewhich。
- `beamer.cls`、`ctex.sty`、`unicode-math.sty` 已由 kpsewhich 找到。
- 黑体：`C:\Windows\Fonts\simhei.ttf`，fontspec 家族名 `SimHei`。
- Times New Roman：`C:\Windows\Fonts\times.ttf`，以及 `timesbd.ttf`、`timesi.ttf`、`timesbi.ttf`。
- Latin Modern Math：`C:\texlive\2026\texmf-dist\fonts\opentype\public\lm-math\latinmodern-math.otf`。
- `pdffonts` 可用；`pdftoppm` 来自 Codex 捆绑 Poppler 运行时，其他机器需另行检查。

字体已存在，不需要额外下载。黑体缺少独立粗体时模板使用 XeTeX 的 AutoFakeBold；英文粗体和斜体使用 Times New Roman 原生变体。

字体文件存在并不等于正确嵌入；以样稿实际编译与 `pdffonts` 结果为准。更换机器或 TeX 环境后重新检查。

本次验证：随附模板经 latexmk + XeLaTeX 编译生成 5 页 PDF，包含独立结束页；最终日志无 Warning、缺字或 overfull/underfull box。`pdffonts` 确认 SimHei、TimesNewRomanPSMT、TimesNewRomanPS-BoldMT、TimesNewRomanPS-ItalicMT 和 LatinModernMath 均已嵌入。页面经渲染检查，无导航按钮、裁切或重叠。内容页校徽位于标题栏右端浅色留白区，封面与结束页使用官方横式组合标识。skill 已通过官方 `quick_validate.py` 校验。

latexmk 启动时 Perl 的 locale 环境变量提示回退到 Windows 中文区域设置，但编译成功，不影响上述字体和输出；无需为此修改系统区域设置。

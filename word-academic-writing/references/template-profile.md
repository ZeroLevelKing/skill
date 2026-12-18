# 当前个人模板基线

此记录是 2026-11-25 的检查结果。使用时优先读取 `artifact-template-academic` 的当前配置和参考文档；本技能不另存参考 DOCX。

| 项目 | 中文参考 | 英文参考 |
|---|---|---|
| 文件 | `assets/reference.docx` | `assets/reference-en.docx` |
| 当前演示页数 | 3 | 4 |
| 纸张与栏数 | A4 单栏 | A4 单栏 |
| 页边距 | 上约 3.0 cm，下约 2.5 cm，左右约 2.6 cm | 同左 |
| 正文基线 | 中文正文样式 10.5 pt、1.5 倍行距、首行约两字；宋体，西文 Times New Roman | Normal 为 Times New Roman 12 pt，约 1.3 倍行距、首行 24 pt |
| 标题 | 中文题名 18 pt；中文一至三级标题 14/12/10.5 pt，黑体 | 使用英文参考的 Title 和 heading 1/2/3，后者为 16/14/13 pt |
| 图表标题 | 中文，无重复英文题注 | 英文 |
| Zotero CSL | `china-national-standard-gb-t-7714-2025-numeric` | `ieee` |
| Zotero locale | `zh-CN` | `en-US` |
| 公式 | 1 个 MathType `Equation.DSMT4` 示例对象 | 同左 |
| 公式编号 | `MACROBUTTON MTPlaceRef`、`SEQ MTEqn` | 同左 |
| 图表编号 | 各 1 个 `SEQ Figure`、`SEQ Table` | 同左 |
| 表格 | 1 个示例三线表 | 1 个示例三线表 |

这些是个人模板设置，不是所有中文或英文期刊的强制要求。样式会继承属性，也可能有局部直接格式；不能仅凭 style XML 中某个属性缺失判断字体或字号错误。编号同样可能继承自标题样式，段落没有 `numPr` 不代表标题是静态编号。

## 已知的占位内容

- 两个模板均预配置 Zotero 文档首选项，但没有实际 `ZOTERO_ITEM CSL_CITATION` 或 `ZOTERO_BIBL` 域；这符合空白模板用途。
- 示例 `[1-2]`、`图1`、`表1`、`Eq. (1)` 等部分正文引用是普通文本，不是已关联的动态引用。
- 没有现成 REF/PAGEREF 交叉引用。正式稿需要在插入实际对象后建立。
- 中文有 2 个、英文有 3 个显式分页符，用于章节展示，不是正式论文页数要求。
- 作者、基金、正文、图位和参考文献说明仍为占位内容，写稿时按真实材料替换或删除。
- 未发现修订插入、修订删除或批注范围标记，也未发现 `EN.CITE` / `EN.REFLIST` 或 `EN.*` 文档变量。

## 可复用的检查方法

运行 `scripts/inspect_docx.py` 可读取节设置、使用的样式、题注文本、域、OLE 对象、Zotero 首选项、分页符、表格及修订标记；输出 JSON，默认只读。

应结合 Word 实际渲染、插件刷新和语义核对。工具报告中的字段数不是“可投稿”判断；已存在 MathType 对象不证明新输入公式已经正确转为 MathType。


## 行内公式基线

两份参考的 `m:mathPr/m:mathFont` 均为 Latin Modern Math，当前参考不含行内 OMML 示例。行内公式强制使用 Word 原生 OMML，独立公式继续使用 MathType；行内字号随正文，保留中文 1.5 倍及英文 1.3 倍的可伸展行距，不使用固定行高。实际字体、基线与复杂行内公式的行距须随稿渲染验证；本次只更新规则，不将其记为已完成实际行内样例测试。

## 既有 Zotero 验证记录

Validated on this computer on 2026-11-25 with Zotero 10.0.6 and Word 16.0: GB/T 7714-2025 numeric, GB/T 7714-2015 numeric, APA 7, IEEE, Nature, Chicago author-date, Elsevier Harvard and NLM/Vancouver. Actual Zotero Refresh generated four dynamic citations and a dynamic bibliography in each test; repeated-source identity, grouped citations and MathType OLE objects were preserved. A GB2025 citation-order reversal changed the repeated citation from [1] to [2]. Tests used two journal articles from the existing library, not exhaustive validation of every item type or journal-specific requirement.

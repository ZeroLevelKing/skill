---
name: artifact-template-academic
description: "Create a document using the 默认学术论文 Academic template and its retained reference file. Use when the user selects this template, names 默认学术论文 Academic, or explicitly invokes $artifact-template-academic. 默认中英文学术写作模板：中文按国内理工类期刊通用投稿结构设置，含宋体正文、黑体标题、双语摘要、单中文图表标题、自动编号及顺序编码参考文献；保留英文版本。"
---

# 默认学术论文 Academic

Create a document from this template. Keep the reference file unchanged.

## Workflow

1. Read `artifact-template.json` and resolve its paths relative to this skill directory.
2. Load [@documents](plugin://documents@openai-primary-runtime) and invoke its reference/template workflow with the retained file.
3. Treat the user's prompt and available sources as the content input. Do not invent facts merely to fill a template slot.
4. Clone or import the reference instead of replacing its visual system with generic defaults.
5. Render and verify the finished document, then return the final artifact.

## Fidelity

Preserve page setup, sections, styles, lists, tables, headers, footers, and recurring page elements.

User instructions control requested content and explicit deviations. The retained reference controls layout and formatting where the user has not requested a change.

## Language selection and manuscript defaults

For Chinese manuscripts use assets/reference.docx. For full English manuscripts use assets/reference-en.docx. Clone the selected reference; do not overwrite retained references when creating manuscripts. Chinese body uses Songti 10.5 pt, 1.5 line spacing and two-character first-line indentation; titles and headings use Heiti, and Latin text uses Times New Roman. Preserve the A4 single-column geometry, bilingual front matter and Chinese-only figure/table captions in Chinese manuscripts, three-line tables, and each language reference's styles. Remove demonstration page breaks when continuous manuscript flow is preferred. These are template defaults; follow the target journal for exact requirements. Never invent author details, funding or references.

## Inline Word equations and displayed MathType equations

Inline equations MUST use Word native editable OMML (Insert Equation / Alt+=), stored as m:oMath directly within the text paragraph, not MathType OLE, images or plain text approximations. Use Latin Modern Math, already set as m:mathPr/m:mathFont in both references, and match the surrounding body font size (Chinese body 10.5 pt; English body 12 pt). Retain the surrounding paragraph style and expandable multiple line spacing (Chinese body 1.5; English Normal 1.3); do not impose exact line heights or manual baseline shifts to squeeze equations. Prefer compact inline fractions and limits; move overly tall expressions to displayed equations and check the rendered paragraph. Check actual font availability and report substitution rather than silently choosing another math font. These references currently contain no inline example, so defaults alone do not prove rendered inline behavior.

Standalone physical unit symbols (including W, mW, kW, K, Pa, s and compound units), even without a preceding value, MUST also use native Word inline OMML in prose, captions, unit definitions and editable table headers/cells. Use upright units and percent signs; standalone % signs, percentages and fractions also require OMML, with fractions represented by editable fraction structures. A mathematical variable sharing a unit letter is formatted according to its defined meaning, not automatically treated as a unit.

Research numeric results also MUST use native Word inline OMML, including standalone data values, fractions, percentages, scientific notation, ranges, ratios and uncertainty expressions in abstracts, body text, captions and editable table cells. Keep each complete numeric expression together (number plus unit or percentage sign), using upright numerals/units/percent signs and Latin Modern Math. Preserve exact values and significant digits. Do not convert section/page numbers, figure/table/equation numbering fields, Zotero citation fields or bibliographic metadata into math. Do not rewrite source datasets or numbers embedded in existing images as a side effect of manuscript formatting.

Displayed equations continue to use editable MathType 7 OLE objects (Equation.DSMT4). Preserve them and create new displayed equations through MathType. Use Right-numbered, Insert Number and Insert Reference for numbered equations; preserve MACROBUTTON MTPlaceRef and SEQ MTEqn fields, centered equations and right-aligned parenthesized numbers. Do not replace displayed MathType equations with OMML or pictures, or substitute generic SEQ Equation numbering, without an explicit user request. Report when MathType is unavailable.

## Zotero citations and bibliography

Use Zotero Word integration to manage dynamic citations and bibliography in both language references. The default Chinese style is china-national-standard-gb-t-7714-2025-numeric with zh-CN locale; the default English style is ieee with en-US locale, using sequential square-bracket numbers [1], [2]. APA is an optional tested style, not the English default. Keep ZOTERO_PREF_* document properties, with fieldType Field and automatic updates enabled. Do not restore the previous EndNote EN.* settings or EN.CITE/EN.REFLIST fields.

Use Add/Edit Citation for verified real Zotero library records and Add/Edit Bibliography for the reference list; use Refresh after citation order or metadata changes. Use Document Preferences to switch the entire manuscript to the target journal's CSL style. Preserve ZOTERO_ITEM CSL_CITATION and ZOTERO_BIBL CSL_BIBLIOGRAPHY fields. Do not hand-type live reference numbers, fabricate references, mix EndNote and Zotero citation fields, or unlink citations unless explicitly requested for a final submission copy. Remove the bibliography instruction paragraph when generating the actual bibliography. Inline numeric examples in blank references remain instructional placeholders, not real citations.

Match the CSL edition explicitly. GB/T 7714-2025 is the Chinese default; use the installed 2015 style only when requested by the journal. For English styles use en-US unless another locale is required, to avoid Chinese punctuation in APA page ranges. Control bibliography font, alignment and hanging indents through Word's Bibliography style as required by the journal. Report Zotero connection or missing-style failures instead of substituting static text.

Validated on this computer on 2026-11-25 with Zotero 10.0.6 and Word 16.0: GB/T 7714-2025 numeric, GB/T 7714-2015 numeric, APA 7, IEEE, Nature, Chicago author-date, Elsevier Harvard and NLM/Vancouver. Actual Zotero Refresh generated four dynamic citations and a dynamic bibliography in each test; repeated-source identity, grouped citations and MathType OLE objects were preserved. A GB2025 citation-order reversal changed the repeated citation from [1] to [2]. Tests used two journal articles from the existing library, not exhaustive validation of every item type or journal-specific requirement.

## Figure and table caption language

For Chinese manuscripts, use Chinese-only figure titles and table titles by default. Do not automatically append English captions, subfigure titles or duplicated English numbering. Retain automatic numbering, figure titles below figures and table titles above tables. Add bilingual captions only when the user or the target journal explicitly requires them. This choice does not remove bilingual manuscript title/abstract/keywords and does not change the full English reference.

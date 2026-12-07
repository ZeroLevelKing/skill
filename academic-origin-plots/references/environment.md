# 本机 Origin 自动化环境

核验日期：2026-11-25。以下路径为本机配置，其他机器应重新探测。

- OriginPro 2025b，程序：`C:\Program Files\OriginLab\Origin2025b\Origin64.exe`。
- Conda 环境：`origin`，Python 3.13.18。
- Python：`C:\Users\ZL\miniconda3\envs\origin\python.exe`。
- 已安装：originpro 1.1.15、OriginExt 1.2.6、pywin32 312、NumPy 2.5.5、pandas 3.1.1。统计任务需要额外包时按实际需求安装；Matplotlib、XeLaTeX、Poppler 不是此绘图流程的必需依赖。

在 Anaconda Prompt 激活 `conda activate origin` 后执行：

```powershell
python scripts/make_examples.py --output '项目内的全新输出目录'
```

也可直接调用上述环境的 `python.exe`。普通终端的 `conda` 入口若异常，本机可用基础 Python 的 `python -m conda` 管理环境。路径始终加引号，不沿用旧版 skill 的 PYTHONPATH 绘图库目录。

已实测 Python 控制 Origin 写入和读回数据、作图、保存 PNG/OGGU/OPJU，以及 OGGU 重开后的绘图数据读取。新版示例还通过了完整 OPJU 重开、源工作表数据和图形绘图数据核验。受限工具沙箱曾出现 COM 指针错误，普通桌面进程权限下同一环境通过；每个实际任务仍需核验自己的工程。

Word 按导师确认的 `Ctrl+J → Ctrl+V` 使用可编辑 OLE 对象。另一次“从 OGGU 文件插入”的测试失败；只读检查发现其图对象 CLSID 仅在 32 位注册表视图中，而 Office 为 64 位。该原因尚未经修复复测确认，不应据此修改注册表或宣称所有 OLE 路径不可用。

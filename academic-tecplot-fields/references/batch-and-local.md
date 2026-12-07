# 本机与批处理经验

2026-11-26 实测，环境变化后重新探测，不把以下路径和故障当作所有机器的通则。

## 本机

- Tecplot 360 EX 2025 R1：`C:\Program Files\Tecplot\Tecplot 360 EX 2025 R1\bin\tec360.exe`。标准目录的受限查询曾未发现，正常桌面权限下卸载注册表 DisplayIcon 和开始菜单定位成功。受限查询无结果不能直接认定未安装。
- Conda `origin`：`C:\Users\ZL\miniconda3\envs\origin\python.exe`，Python 3.13.18。该环境已安装 pytecplot 1.7.2；技能名称及工具分工不取决于环境名字。
- PyTecplot 1.8.1 和 1.7.2 均在加载本机 `tecutilbatch.dll` 后初始化退出，未返回可用引擎，原因未查明；切换英文临时工作目录未解决。不能据此声称 Tecplot 本身或许可证不可用。
- 同机 `tec360.exe -b macro.mcr` 实际成功导出四个三维场视图并保存自包含 LPK，重开后图像逐像素一致。因此当前优先使用原生宏批处理，无须反复降级 Python 包。

## 可复用调用方式

Python 用 `subprocess.run([str(exe), '-b', macro.name], cwd=work_dir, timeout=60, capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)` 启动任务。在需要的环境中执行，Windows 后台启动按工具要求隐藏窗口。不要经记事本、ShellExecute、os.startfile 或资源管理器文件关联打开数据和宏。

在可写的任务目录保存输入、宏和日志，宏中相对路径以工作目录为基准。英文临时目录可用于兼容性诊断；若使用临时目录，必须把最终数据、宏和布局一并复制回正式交付目录。它并非本次 Python 引擎退出的已验证修复。

Tecplot 此次遇到宏错误仍返回进程码0；读取 `batch.log` 的错误并核对本次生成时间。每次导出先使用新文件名/独立目录，或仅清理本任务的旧目标文件，避免读取过期图片。宏需按已安装版 `doc/360-scripting-guide.html` 核对。

## 宏语法与数据

- 设置图框用 `$!FRAMELAYOUT`，不是 `$!FRAME LAYOUT`。
- 保存含数据布局用 `$!SAVELAYOUT 'name.lpk' INCLUDEDATA=YES`，重开用 `$!OPENLAYOUT 'name.lpk'`。
- 此版颜色枚举不接受 `GRAY`；可用有效内置色或显式自定义色，先查文档。
- 三维方向标用 `$!THREEDAXIS FRAMEAXIS {XYPOS {X=12 Y=75} SIZE=8}` 等调整；位置是此次版面选择，不是固定标准。
- 单元变量用 `CELLCENTERED` 和 `PRIMARYVALUE` 配合。此次使用 `AVERAGECELL` 的试图明显压低角部热流误差，改用原值后重新核对最大值17.283%。该数值属于课程算例，不可照搬到其他数据。
- 多分区 FE 三角面文件可按面重复所需节点。连接序号必须对应各区局部节点表；节点数和单元数不同，BLOCK 中每个变量的数值个数按变量位置决定。
- 三维导出曾因 VIEW FIT 把模型贴到边缘；适度增加 VIEWWIDTH 留白。字体变大后需重新摆放色标；温度色标下缘及方向标重叠均应在最终图幅检查。

## 二维单面

只需要顶面误差时，把该面的单元筛出，用 X、Y 和原始连接关系绘制 Cartesian2D。不必为了“空间场”附带灰色立方体。面位置例如 `z=20 mm` 放进图注。侧面若为 `x=常数`，用 Y、Z；若为倾斜平面，先定义局部正交坐标。多个面投影后重叠时，不要直接拼成一个二维图。

`assets/single-face-2d.mcr` 假定输入 `face_field.dat` 仅含一个平面区，前三变量为局部面内坐标 u、v 及单元标量，连接仍为原始三角形；标量在变量3处。它是需适配的起点，不能无检查套用任意网格。色标范围、名称和单位来自真实数据，不从模板推断。

## 重开与宿主文档

保存后复制 LPK 到独立目录，不复制外部 DAT，原生批处理 OPENLAYOUT 并重新导出。比较解码像素，此次 PNG 二进制哈希不同而解码像素完全相同；不要把不同元数据判成绘图不一致。

本次 Word 修订保留12个 MathType和9个 Origin OLE，仅把两张几何图换成图片。题注文字可能跨多个 w:t；按完整段落识别再替换普通文本尾部，保留 SEQ/REF 域和书签。插图后以 Word 原生PDF逐页查看，不能仅凭对象数量断言版式正确。

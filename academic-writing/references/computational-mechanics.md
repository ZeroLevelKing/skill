# 计算力学中英文术语表

本表提供论文、汇报和图表的默认用词。先确认定义、单位和统计范围，再选对应行。表内译名为写作建议，未逐条获得国家标准审定。已定义的缩写可在同一稿件中复用。原文引用、软件字段和文献原题保留原貌。

## 存储与计算性能

|中文|英文|适用范围与辨析|
|---|---|---|
|矩阵存储量|matrix storage|给出存储的元素数或字节数，说明是否包含索引、块表等。只计数值数组时首次写明范围|
|存储空间|storage space|泛指存储资源需求。报告具体矩阵数据量时用矩阵存储量|
|存储复杂度|storage complexity|随问题规模增长的渐近阶。有限范围的实测拟合指数应单列|
|进程峰值内存占用量|peak process memory usage|注明测量工具、指标和采样区间。若实际记录的是峰值工作集，具体写进程峰值工作集（peak working set size）|
|计算量|computational work|以运算次数等衡量。若只统计浮点运算，说明计数方法|
|计算复杂度|computational complexity|说明规模变量和算法假设，区分渐近阶与实测时间|
|计算成本|computational cost|概括资源需求，量化时指明所用指标。按上下文区分计算量与计算时间|
|计算开销|computational overhead|相对于基准额外引入的工作，如压缩或通信。说明基准|
|计算效率|computational efficiency|概括性能时给出支撑指标及比较条件|
|计算时间|computation time|以秒等时间单位计量，区分实际经过时间和 CPU 时间|
|矩阵组装时间|matrix assembly time|说明积分、压缩等操作是否计入|
|迭代求解时间|iterative solution time|注明预处理构造等是否计入，区别于单次迭代时间|
|总计算时间|total computation time|说明计时起止点，避免重复累计重叠阶段|
|加速比|speedup|相同任务和精度要求下，基准时间除以对比时间。分别注明迭代求解加速比和全流程加速比|

## 数值计算与精度

|中文|英文|适用范围与辨析|
|---|---|---|
|相对误差|relative error|明确参考解、范数和分母，参考量为零时另行处理|
|绝对误差|absolute error|标量误差的绝对值或已定义的误差范数，保留单位|
|均方根误差|root mean square error (RMSE)|说明样本范围、权重及归一化。区别于物理量自身的均方根值|
|相对误差容限|relative error tolerance|允许误差的设定值。指明约束对象，如 ACA 块近似，区分实测解误差|
|收敛容差|convergence tolerance|控制迭代停止的阈值，注明残差定义和归一化方式|
|收敛准则|convergence criterion|完整的判定条件，容差是其中的参数|
|收敛阶|order of convergence|区分理论阶和观测阶，说明细化变量|
|迭代次数|number of iterations|明确算法、停止条件及重启计数方式|
|数值稳定性|numerical stability|给出判据与考察范围，不用误差大小代替稳定性分析|
|计算精度|computational accuracy|结合参考值和误差指标，浮点精度另述|
|时间步长|time step size|相邻时间层间隔，区别于时间步编号和总步数|
|时间步长控制参数|time-step control parameter|给出定义及相关特征尺度|
|时间推进格式|time-marching scheme|指时间离散与推进规则|
|网格尺寸|mesh size|说明特征长度的定义。以面元数比较时直接标明面元数|

## 边界元与矩阵计算

|中文|英文|适用范围与辨析|
|---|---|---|
|边界元法|boundary element method (BEM)|首次出现时定义缩写|
|时域边界元法|time-domain boundary element method (TDBEM)|突出时域求解|
|边界单元|boundary element|可指线单元或面单元，按几何维数判断|
|面元数|number of surface elements|统计离散表面的面单元。与节点数、自由度数分别定义|
|自由度数|number of degrees of freedom|注明是否已施加约束|
|影响系数矩阵|influence coefficient matrix|根据控制方程辨认，区别于施加边界条件后的系统矩阵|
|稠密矩阵|dense matrix|分块稠密表示仍可能存储全部元素|
|稀疏矩阵|sparse matrix|区别于低秩压缩表示|
|低秩近似|low-rank approximation|区分近似秩、精确秩和误差限|
|自适应交叉近似|adaptive cross approximation (ACA)|区分算法名称与实际的选主元策略|
|数值秩|numerical rank|依赖阈值与判据，未经核对不等同于算法保留项数|
|矩阵与向量的乘积|matrix–vector product|强调所得结果。描述运算时用矩阵与向量相乘（matrix–vector multiplication）|

## 跨载体应用

- 论文、幻灯片和图表共用一份项目术语表。若已将“矩阵存储量”定义为低秩因子与稠密块数值数组所占空间，后文和坐标轴继续用“矩阵存储量”，不要轮换“存储成本”“存储代价”“使用量”。进程内存按实际测量指标另列。
- 标题可用“网格规模对迭代求解时间和总计算时间的影响”。两幅子图分别用“迭代求解时间”和“总计算时间”。若同时给出两种加速比，计算范围与时间指标一一对应。
- 不把 ACA 相对误差容限、迭代求解器收敛容差、温度相对误差归为同一指标。不同论文的原始定义不同，先核实再比较。
- 成稿前按概念逐项查找同义变体，核对中文名、英文名、缩写、符号、单位和统计范围。对判定为同一概念的变体统一改写，保留有意义的差异。

## 来源与边界

- [GB/T 7713.2—2022《学术论文编写规则》](https://std.samr.gov.cn/gb/search/gbDetailed?id=F159DFC2A91247EFE05397BE0A0AF334) 第 5.9 节用于科技名词的选取和前后一致性。具体优先顺序采用用户确认的写作偏好。
- [郑昌军等《基于自适应交叉近似边界元法的快速声学灵敏度分析》](https://pubs.cstam.org.cn/data/article/cjcm/preview/pdf/jslxxb201404001.pdf) 提供计算量、存储量及求解效率等中文用例。
- 用户提供的 Tingji Wang 等英文稿 Time-Weighted Stabilization for Long-Term Time Marching in Three-Dimensional Elastodynamic Boundary Element Analysis 提供时域边界元、时间推进和性能分析的英文用例。中文译名按领域语境选用。
- 用户提供的 ACA 课程报告和汇报用于区分具体计量范围。新任务以其自身的算法、数据和测量定义为准。

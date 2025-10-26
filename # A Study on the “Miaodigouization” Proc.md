# A Study on the “Miaodigouization” Process in Central Henan from a Digital Archaeology Perspective: An Analysis Based on Settlement Spatial and Ecological Niche Models
## Assignment 1: Design Document
### buleprint: First, quantitatively compare the similarities and differences in spatial distribution patterns between late Peiligang and early Miaodigou settlements. Subsequently, construct models to reveal the ecological niche strategies adopted by ancient populations in both periods. Simulate pathways to explore potential routes of cultural influence transmission. Comprehensively evaluate the debate between the “replacement theory” and “integration theory,” providing objective evidence based on large-scale spatial data.
### Research questions
- What:<br>
 This study examines two opposing hypotheses regarding “Miaodigouization”—the “population replacement theory” and the “cultural fusion theory”—by quantitatively analyzing and comparing the spatial distribution patterns and environmental site selection strategies of late Peiligang and early Miaodigou settlements, while simulating potential pathways of cultural transmission.
- When: <br>
Benchmark Period: Late Peiligang Culture (c. 6200–5000 BCE).<br>
Transition Period: Early Miaodigou Culture (c. 4000–3500 BCE).<br>
Focus: The transitional phase between these two periods, specifically examining the process of shift from the former to the latter.
- Where:<br> 
Core Research Area: Central Henan region, corresponding to present-day central Henan Province.<br>
Geographical Scope: Typically refers to the plains and hilly areas south of the Yellow River and east of the western Henan mountains, centered around Mount Song, constituting the core region of the Central Plains.<br>
Extended Considerations: When simulating cultural transmission pathways, southern Shanxi and the Guanzhong region (core area of the Miaodigou Culture) are incorporated as starting points for interaction.<br>
- Who:<br>
Late Peiligang Culture inhabitants: Represented an indigenous cultural group in central Henan.<br>
Early Miaodigou Culture inhabitants: Represented a population that emerged in central Henan following cultural transformation.
- Why:<br>
Transcending traditional ceramic typological comparisons, this study offers a novel, quantifiable framework for the “substitution versus integration” debate by examining “survival strategies” and “human-land relationships.”
### Actionable Hypothesis
- If “population replacement” is the dominant mechanism, then settlements from the late Peiligang culture and early Miaodigou culture should exhibit statistically significant differences in spatial distribution patterns and environmental site selection preferences.<br>
- If “cultural assimilation” is the dominant mechanism, then despite changes in material culture (such as pottery), the underlying logic of subsistence economies remains continuous. Consequently, settlements from the late Peiligang Culture and early Miaodigou Culture exhibit no significant differences in spatial distribution patterns or environmental site selection preferences, but rather demonstrate a high degree of continuity.<br>
### Technology choices
|技术工具|选择理由|具体应用|
|:-----|:-------:|-------:|
|Python|Flexibility, reliable, and repeatability|use geopandas,for efficient processing of site point vector data, performing spatial joins and attribute management|
|GIS|Spatial analyses|a map of time and space|
|rasterio|analyses|For professional reading, processing, and writing of raster data such as DEMs|
|richdem|analyses|Used for high-performance hydrological analysis, assisting in cost surface construction|
|图像处理工具 (如ImageJ或Photoshop)|Raw data|Standardised measurements|
### Can consult AI but will be critiqued in class
I strategically employed AI as a research assistant to enhance efficiency, but it did not replace my core academic work.
All core academic conclusions are based on my personal analysis of raw archaeological data (site information) and geographic data. AI merely helped me write the code to perform these analyses more quickly.
## Assignment 2: Research Journal
### 研究进度追踪表
**项目名称：数字考古视角下的豫中地区"庙底沟化"进程研究**
| 阶段 | 核心任务 | 完成标准 |  备注 |
|------|-----------|----------|------------|
| **第一阶段：准备与数据收集** | 文献综述与理论框架搭建 | 完成论文第二章初稿（文献综述） | |
| | 建立遗址时空数据库 | 包含裴李岗晚期、庙底沟早期所有遗址坐标与属性的Excel/CSV表 | |
| | 收集并预处理环境数据 | 在QGIS中加载好研究区的DEM、河流矢量图 | |
| **第二阶段：核心分析** | 宏观格局分析（GIS） | 生成两张核密度图与一份分布模式比较报告 | |
| | 微观选址分析（Python） | 完成环境变量提取、统计检验，并输出结果图表 | |
| | 生态位建模（Python） | 运行MaxEnt/逻辑回归模型，得到两张生态位比较图 | |
| | 成本路径模拟（GIS） | 生成1-2条从晋南/关中断豫中的最小成本路径图 ||
| **第三阶段：写作与整合** | 结果整合与初稿撰写 | 完成论文第四、五章初稿，将图表与分析结果整合 | |
| | 讨论、结论与摘要 | 完成全部论文草稿 | |
| **第四阶段：修改与提交** | 修改、润色、格式调整 | 提交终稿 | |


## Assignment 3: Zotero Management
- References
洞庭湖流域史前聚落时空演变研究_杜心宇<br>
海岱地区青铜时代遗址分布时空特征研究_周保华<br>
河南仰韶文化的发现与研究——纪念仰韶文化发现80周年_孙广清<br>
黄河流域原始社会晚期遗址图（新石器时代）<br>
基于可视性分析的遗址分布特...店下层文化架子山遗址群为例_宋晋<br>
略论渭水流域 8 ~5k aB. P. 环境演变与文化发展的关系<br>
裴李岗时代与中国文明起源_韩建业<br>
中—晚全新世姚江河谷平原古...分布变化及动因的GIS分析_林芳由<br>
Ren, G.; Zhang, L. A Preliminary Mapped Summary of Holocene Pollen Data for Northeast China. Quaternary Science Reviews 1998, 17 (6–7), 669–688. https://doi.org/10.1016/S0277-3791(98)00017-1.<br>
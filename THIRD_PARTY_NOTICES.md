# 山河纪年 · 第三方数据与许可声明

本文件说明《山河纪年 · 中国与世界历史时空图谱》（下称“本项目”）使用的第三方来源、许可与衍生关系。

- 本项目是独立的中国与世界历史时空教学演示项目，**不是** [江山时序 Jiangshan Atlas](https://github.com/DeanChensj/jiangshan-map) 的官方页面，也与上游项目无隶属或背书关系。
- 本项目原创代码、页面编辑与整理（除特别标明的第三方内容外）按 **GPL-3.0** 发布；完整条款见仓库根目录 [LICENSE](LICENSE)。
- 本项目所用第三方资料的许可不因本项目而改变。使用、复制或再分发时，请同时遵守下列各条。

## 1. 历史疆域快照（`data/territories.json`）

- 主要来源：**[江山时序 Jiangshan Atlas](https://github.com/DeanChensj/jiangshan-map)**，版权 © 2026 DeanChensj，GPL-3.0。
  - 本项目只取用其快照数据中的 `polity`（政权轮廓）图层，未包含其 `prefecture`（府州边界）图层；后者据上游说明源于 CHGIS 等数据，不属于 GPL-3.0，本项目没有复制或再分发。
  - 数据构建时通过镜像仓库 [norfan/fork-jiangshan-map](https://github.com/norfan/fork-jiangshan-map) 的公开文件读取快照；内容按上游仓库 GPL-3.0 条款使用。
  - 上游要求转用时注明“江山时序 Jiangshan Atlas”并链接到仓库，并说明衍生关系；本项目在页面“数据与方法”和各快照来源处保留指向上游的链接。
- 早期快照（西周 `hb_zhou`、春秋 `hb_spring`）：取自 **[Historical Basemaps](https://github.com/aourednik/historical-basemaps)**，GPL-3.0。
- 上游来源为 GPL-3.0，故本项目对上述快照的转写、选择与整理同样按 GPL-3.0 提供；完整条款见 [LICENSE](LICENSE)。
- 提示：历史政权疆域是示意性多边形，不是现代测绘边界；上游亦声明这些边界为近似值。

## 2. 世界底图与现代中国参照

- 世界陆地面与国界：**Natural Earth**，1:50m Admin 0 Countries，公有领域（public domain）。
  - 网站：<https://www.naturalearthdata.com/>。
  - 使用条款说明：<https://www.naturalearthdata.com/about/terms-of-use/>。
- 本项目的 `data/world-base.geojson` 与 `data/china-modern.geojson` 为对其数据的选取与合并（现代中国轮廓合并了中国大陆、台湾、香港、澳门等国家/地区面），不属于任何历史年份的边界。

## 3. 黄河下游河道

- 河道几何：**[TracksOfYu/geodata](https://github.com/TracksOfYu/geodata)**，“The Yellow River: A Database”，MIT License。
  - 本项目使用其 `physical_data/yellow-river-course-changes.geojson` 中的部分河道线，按历史阶段合并、删减并做地理坐标简化。
  - 原始数据：<https://github.com/TracksOfYu/geodata/blob/main/physical_data/yellow-river-course-changes.geojson>。

### MIT License (TracksOfYu/geodata)

```
MIT License

Copyright (c) 2023 The Yellow River: A Database

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 4. 地图前端库

- **Leaflet 1.9.4**，版权 (c) 2010–2023 Volodymyr Agafonkin、(c) 2010–2011 CloudMade，BSD 2-Clause License。
  - 项目：<https://leafletjs.com/>；
  - 本项目在 `vendor/leaflet.js`、`vendor/leaflet.css` 中随附未修改的库文件，并在文件头保留版权声明。

### BSD 2-Clause License (Leaflet)

```
BSD 2-Clause License

Copyright (c) 2010-2023, Volodymyr Agafonkin
Copyright (c) 2010-2011, CloudMade
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

## 5. 仅作为核对参考、未随项目再分发的资料

- **CHGIS / TGAZ**（China Historical Geographic Information System，哈佛大学与复旦大学）：本项目在杭州、成都等个别城市名称与年代条目中链接其 TGAZ 公开页面作交叉核对；未下载、内嵌、批量复制或再分发其 GIS 数据集或府州边界图层。建议引用格式：*CHGIS, Version: 6. © Fairbank Center for Chinese Studies of Harvard University and the Center for Historical Geographical Studies at Fudan University, 2016.* CHGIS 不对本项目的错误或遗漏负责。
- **谭其骧主编《中国历史地图集》**：仅用于方法论比较与历史地名核对；本项目未复制图集图像或矢量数据。
- 中国古代正史、编年史、地方志与诗文：本项目只做简短转述或节引，并在条目详情中给出书名、卷次及可公开访问的链接（如 [中国哲学书电子化计划](https://ctext.org/zh)）。这些作品的版权状态依其原始版本而异；如需引用，请核对原书或权威校点本。
- 现代政府、大学、博物馆、UNESCO、Encyclopaedia Britannica 与新闻网页：仅在来源表中链接用于核对，未将完整页面内容再分发到本项目数据文件中。
- 欧洲史与中西关系参考的吴于廑、齐世荣主编《世界史》及《大秦景教流行中国碑》等文献：仅作为书证引用，未复制整部作品或碑文全文。
- 世界史（欧洲以外）参考 Britannica 的 Ancient Egypt、Mesopotamia、Hammurabi、India、Chandragupta、Ashoka、Gupta dynasty、Islamic world、Mongol empire、Delhi sultanate、Mali empire、Mūsā I of Mali、History of Ethiopia、Great Zimbabwe、Maya、Aztec、Tenochtitlán、Inca、Transatlantic slave trade、Mughal Empire、Battle of Plassey、American Revolution、Haitian Revolution、Wars of independence、Scramble for Africa、Great Depression、League of Nations 等专题，以及联合国官方历史页面；中国史补充参考《汉书》《旧唐书》《新唐书》《宋史》《金史》《元史》《明史》《清史稿》及《盐铁论》《梦溪笔谈》《洗冤集录》《本草纲目》《天工开物》等。均只作核对、链接与简短转述，未复制整页内容或整部作品。
- 朝鲜半岛史参考的《三国史记》《三国遗事》《高丽史》《朝鲜王朝实录》及韩国国史编纂委员会《우리역사넷》：仅作为书证和核对链接引用，未复制整部作品或整页内容。
- 日本史与日本侵略参考的联合国国际法委员会《远东国际军事法庭宪章》、UNESCO 世界记忆名录“南京大屠杀档案”、联合国消除对妇女歧视委员会对日本的审议文件、中共中央党校公开文章与网络课程，以及 IWM、NLB、AWM、NIOD、美国国家二战博物馆的公开页面：均只作核对、链接与简短转述，未复制整份文件或整页内容。
- 东南亚部分参考 11 个国家的 Britannica 国别条目、《汉书》《元史》《明史》及周达观《真腊风土记》等中国文献、《学习时报》“古代历史上的中泰友好交往”、澳门记忆的1603年马尼拉屠杀华人条目、Journal of Asian History 的明朝—澜沧关系研究：均只作核对、链接与简短转述，未复制整页内容或整部作品。
- 新增人物（魏征、范仲淹、王安石、苏轼、于谦、胡宗宪、曾国藩、胡适、郁达夫）参考《旧唐书》《新唐书》《宋史》《明史》《清史稿》《贞观政要》《范文正公年谱》《苏轼年谱》《王荆公年谱考略》《于忠肃公集》《筹海图编》《曾国藩年谱》《胡适全集》《郁达夫全集》，以及中央研究院胡适纪念馆、中国作家网等公开页面；均只作核对、链接与简短转述，未复制整页内容或整部作品。

## 6. 引用建议

> 山河纪年项目：《山河纪年 · 中国与世界历史时空图谱》，数据版本 0.12.0（2026-12）。引用具体史实时，请优先引用条目详情中列出的原始来源。

如发现来源、系年、定位或授权信息有误，请优先核对原始文献或机构页面，并在后续版本修订时附上可核对来源。

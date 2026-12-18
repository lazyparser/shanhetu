# 数据构建与校验脚本

运行网页本身**不需要**这些脚本。它们保留了 v0.12.0 数据的整理与核对过程，供维护和复查使用。除 `build_geodata.py` 调用系统 `curl` 下载网络文件、`build_standalone.py` 通过 Node/npx 调用 esbuild 打包前端外，脚本只用 Python 3 标准库；不依赖 npm 包安装到项目中。

> 这些脚本做的是格式与引用完整性检查，不是历史事实的自动校验。具体史实的核对仍须回到条目列出的原始来源。

## 校验

```bash
python3 tools/validate_data.py
```

检查项目：

- 各数据文件的唯一 ID、事件/城市/人物/时代/快照的日期字段与时间顺序；
- 事件与人物节点在无月日时是否仍标注“仅系年/月”的相应精度；事件可选字段 `originalDate` 与 `historiography` 的类型；
- 所有来源 ID 是否存在于 `data/sources.json`；
- 每条事件、城市记录、人物节点、人物作品是否有来源；
- 经纬度是否在范围内；
- 河道线是否至少有 2 个点、疆域快照是否有 feature；
- `method.json` 的必要字段。

脚本不检查：网址是否仍可访问、来源内容是否确实支持该条文字、日期换算是否全部正确，以及史料本身的反证。

主历史时间轴范围由 `js/chrono.js` 的 `TIMELINE_START` / `TIMELINE_END` 控制；当前范围为约前2070年（夏）至1949年12月31日。人物模式另用 `BIO_TIMELINE_END`（1997年2月19日）延伸时间轴。`js/app.js` 的 `prepareData` 会在加载时按主时间轴范围筛选事件和时代，但不会修改或删除 JSON 中的原始记录。

## 构建脚本

| 脚本 | 输出 | 依赖 |
| --- | --- | --- |
| `build_events.py` | `data/events.json` | 无网络依赖；数据写在脚本里，并调用 `classical_events.py` 纳入三史增补、调用 `ming_events.py` 纳入明代增补、调用 `modern_events.py` 纳入1840—1949年近代事件、调用 `europe_events.py` 纳入欧洲史与中西关系事件并补齐“中西关系”标签、调用 `korea_events.py` 纳入朝鲜半岛史与中韩关系事件并补齐“中韩关系”标签、调用 `japan_events.py` 纳入日本史与日本侵略中国、东南亚事件、调用 `southeast_events.py` 纳入东南亚 11 国与中东南亚关系事件并补齐标签、调用 `china_supplement_events.py` 纳入汉唐宋元明清补充条目、调用 `world_events.py` 纳入欧洲以外世界史条目、调用 `display_delay.py` 为点事件写入显示延时 |
| `classical_events.py` | 无独立输出（事件定义模块） | 无网络依赖 |
| `ming_events.py` | 无独立输出（明代事件定义模块） | 无网络依赖 |
| `modern_events.py` | 无独立输出（近代事件定义模块） | 无网络依赖 |
| `europe_events.py` | 无独立输出（欧洲史与中西关系事件模块） | 无网络依赖；含 `CONTACT_IDS` 以给既有事件补“中西关系”标签 |
| `korea_events.py` | 无独立输出（朝鲜半岛史与中韩关系事件模块） | 无网络依赖；为既有壬辰援朝等事件补“中韩关系”标签 |
| `japan_events.py` | 无独立输出（日本史与日本侵略中国、东南亚事件模块） | 无网络依赖；给南京大屠杀条目补 UNESCO 书证 |
| `southeast_events.py` | 无独立输出（东南亚 11 国与中东南亚关系事件模块） | 无网络依赖；给既有日本侵略东南亚和郑和条目补筛选标签 |
| `china_supplement_events.py` | 无独立输出（汉、唐、宋、元、明、清补充事件模块） | 无网络依赖 |
| `world_events.py` | 无独立输出（欧洲以外世界史模块：埃及、两河流域、印度、伊斯兰世界、非洲、美洲与全球节点） | 无网络依赖 |
| `display_delay.py` | 无独立输出（点事件显示延时模块） | 无网络依赖；按日期精度、类别和标题关键词写入 displayDelay，不推算历史持续时间 |
| `build_cities.py` | `data/cities.json` | 无网络依赖 |
| `build_people.py` | `data/people.json` | 无网络依赖；调用 `people_extra.py` 与 `people_more.py` 纳入新增人物 |
| `people_extra.py` | 无独立输出（新增人物定义模块） | 无网络依赖 |
| `people_more.py` | 无独立输出（魏征、范仲淹、王安石、苏轼、于谦、胡宗宪、曾国藩、胡适、郁达夫定义模块） | 无网络依赖 |
| `build_standalone.py` | 根目录 `shanhe-jinian-standalone.html` | 需要 Node/npx（调用 esbuild）；把 CSS、Leaflet、前端脚本、`data/` 全部内嵌为一个文件 |
| `build_dynasties.py` | `data/dynasties.json` | 无网络依赖 |
| `build_rivers.py` | `data/rivers.json` | 读取 `/tmp/research/yellow.geojson`；需要先从 [TracksOfYu/geodata](https://github.com/TracksOfYu/geodata/blob/main/physical_data/yellow-river-course-changes.geojson) 获取该文件 |
| `build_geodata.py` | `data/world-base.geojson`、`data/china-modern.geojson`、`data/territories.json` | 需要网络访问 jsDelivr，或已有 `/tmp/shanhe_geo_cache` 与 `/tmp/research` 缓存；会从 Historical Basemaps 与 norfan/fork-jiangshan-map 抓取数据 |

### 重建命令

```bash
python3 tools/build_events.py
python3 tools/build_cities.py
python3 tools/build_people.py
python3 tools/build_dynasties.py
# 有相应缓存或网络时：
python3 tools/build_rivers.py
python3 tools/build_geodata.py
```

`build_geodata.py` 与 `build_rivers.py` 的原始缓存路径写死在脚本顶部。项目交付不包含这些临时缓存；数据文件已经随项目提供。若需要重跑，请先准备原始 GeoJSON，或核对脚本顶部的下载地址与缓存键。

`tools/dynasty_phases.json` 是制作时代分期时使用的中间资料，不是网页运行时读取的文件。

## JS 语法检查

页面不需要构建，但改动 `js/app.js` 后可做一次语法检查：

```bash
node --input-type=module --check < js/app.js
```

## 来源与许可

数据来源、许可和衍生关系见仓库根目录的 [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)。

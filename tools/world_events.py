#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""欧洲以外的世界史事件模块。

补充埃及、两河流域、印度、伊斯兰世界、非洲、美洲与全球性节点，供
“世界史”视图（欧洲史 + 非欧洲世界史）与“全部”视图使用。条目只做
节点式编年，不替代各区域通史；年代有争议者保留“约”或时段，不补造
精确日期。
"""


def add_all(ev):
    # ------------------------------------------------------------
    # 古代埃及、两河流域
    # ------------------------------------------------------------
    ev('egypt-middle-kingdom', '埃及中王国时期', 'politics', '底比斯（今埃及卢克索）', 32.64, 25.68, -2055, to=(-1650,),
       precision='range', approx=True, summary='古埃及第十一、十二王朝时期，以底比斯为政治中心，重新统一尼罗河流域；法老修建水利、远征努比亚，文学与行政制度亦有所发展。',
       sources=[('britannica_ancient_egypt', 'Middle Kingdom')], tags=['世界史', '埃及'],
       date_note='约当前2055—前1650年；古埃及年代学存在不同方案，本图取常见分期。',
       loc_note='以中王国政治中心底比斯示意。')
    ev('hammurabi-code', '《汉谟拉比法典》', 'culture', '巴比伦（今伊拉克希拉附近）', 44.42, 32.54, -1754,
       precision='year', approx=True, summary='古巴比伦国王汉谟拉比在位期间颁布法典，以阿卡德语楔形文字刻写，涉及财产、契约、婚姻、伤害与司法程序；其“以眼还眼”等条款是研究古代近东法律的重要材料。',
       sources=[('britannica_mesopotamia', 'Mesopotamia'), ('britannica_hammurabi', 'Hammurabi')],
       tags=['世界史', '两河流域'], date_note='通常系于约前1754年；法典的年代与汉谟拉比在位年表仍有讨论。')
    ev('ramesses-ii', '拉美西斯二世统治埃及', 'politics', '底比斯（今埃及卢克索）', 32.64, 25.68, -1279, to=(-1213,),
       precision='range', approx=True, summary='古埃及新王国第十九王朝法老拉美西斯二世在位六十余年，与赫梯帝国争夺叙利亚并缔结和约，修建阿布辛贝神庙等大型建筑；其统治是埃及帝国晚期的关键阶段。',
       sources=[('britannica_ancient_egypt', 'New Kingdom')], tags=['世界史', '埃及'],
       date_note='约当前1279—前1213年；本图取常见年代，古代近东绝对年代仍有不同方案。',
       loc_note='以底比斯—卢克索示意。')

    # ------------------------------------------------------------
    # 南亚
    # ------------------------------------------------------------
    ev('vedic-period', '吠陀时期', 'culture', '恒河流域（今印度北部）', 78.0, 25.0, -1500, to=(-500,),
       precision='range', approx=True, summary='雅利安人进入南亚次大陆北部后形成的吠陀文化时期，以《梨俱吠陀》等文献、祭祀传统和种姓制度的形成为重要特征；后期出现奥义书思想与恒河流域城市国家。',
       sources=[('britannica_india', 'India')], tags=['世界史', '印度'],
       date_note='约当前1500—前500年；具体分期依考古与文献诠释而变。',
       loc_note='以恒河中游区域示意，不代表单一政治中心。')
    ev('maurya-empire', '孔雀王朝', 'politics', '华氏城（今印度巴特那）', 85.14, 25.61, -322, to=(-185,),
       precision='range', approx=True, summary='旃陀罗笈多建立孔雀王朝，统一恒河流域并控制印度西北部；其孙阿育王时期帝国达到鼎盛，后逐渐衰落。孔雀王朝是南亚次大陆早期的大型统一国家。',
       sources=[('britannica_maurya', 'Chandragupta'), ('britannica_india', 'India')],
       tags=['世界史', '印度'], date_note='约当前322—前185年；建立与灭亡年代为通行分期。')
    ev('ashoka', '阿育王与佛教护持', 'politics', '华氏城（今印度巴特那）', 85.14, 25.61, -268, to=(-232,),
       precision='range', approx=True, summary='孔雀王朝阿育王在羯陵伽战争后转向佛教，刻写石柱与摩崖诏书，宣扬“正法”，并向斯里兰卡及中亚、希腊化世界派遣传教者；其统治影响远超政治疆域。',
       sources=[('britannica_ashoka', 'Ashoka'), ('britannica_india', 'India')],
       tags=['世界史', '印度'], date_note='约当前268—前232年；本图取阿育王在位时段。')
    ev('gupta-empire', '笈多王朝', 'culture', '华氏城（今印度巴特那）', 85.14, 25.61, 320, to=(550,),
       precision='range', approx=True, summary='旃陀罗笈多一世建立笈多王朝，在恒河流域建立相对统一的政权；其时期印度教文化、梵文文学、数学与天文学发展，被视为南亚古典文化的重要阶段。',
       sources=[('britannica_gupta', 'Gupta dynasty'), ('britannica_india', 'India')],
       tags=['世界史', '印度'], date_note='约320—550年；本图取通行起讫。')
    ev('delhi-sultanate', '德里苏丹国', 'politics', '德里（今印度德里）', 77.21, 28.61, 1206, to=(1526,),
       precision='range', summary='1206年库特卜丁·艾巴克在德里建立苏丹国，历经奴隶王朝、哈勒吉、图格鲁克、赛义德与洛迪等王朝，控制北印度广大地区；1526年为莫卧儿帝国取代。',
       sources=[('britannica_delhi_sultanate', 'Delhi sultanate'), ('britannica_india', 'India')],
       tags=['世界史', '印度', '伊斯兰世界'], date_note='1206—1526年；本图取该时段。')
    ev('mughal-empire', '莫卧儿帝国', 'politics', '阿格拉（今印度阿格拉）', 78.02, 27.18, 1526, to=(1858,),
       precision='range', summary='巴布尔在帕尼帕特战役后建立莫卧儿帝国，阿克巴时期扩张并推行宗教包容、财税与行政改革；帝国在18世纪衰落，1858年被英国正式废止。',
       sources=[('britannica_mughal', 'Mughal Empire'), ('britannica_india', 'India')],
       tags=['世界史', '印度', '伊斯兰世界'], date_note='1526—1858年；本图取帝国建立至英国废止莫卧儿王朝的时段。')
    ev('plassey', '普拉西战役', 'war', '普拉西（今印度西孟加拉邦）', 88.25, 23.80, 1757,
       precision='year', summary='英国东印度公司罗伯特·克莱武率军击败孟加拉纳瓦卜西拉杰-乌德-道拉的军队，随后控制孟加拉税收与贸易。此役是英国在印度建立殖民统治的重要转折点。',
       sources=[('britannica_plassey', 'Battle of Plassey'), ('britannica_india', 'India')],
       tags=['世界史', '印度'])
    ev('indian-independence', '印度独立与印巴分治', 'politics', '新德里（今印度新德里）', 77.21, 28.61, 1947,
       precision='year', summary='英国议会通过《印度独立法》，英属印度分为印度和巴基斯坦两个自治领，印度于8月15日独立；分治伴随大规模人口迁徙与暴力冲突。',
       sources=[('britannica_india', 'India')], tags=['世界史', '印度'],
       date_note='1947年8月15日印度独立；本图取年份。')

    # ------------------------------------------------------------
    # 伊斯兰世界、欧亚草原
    # ------------------------------------------------------------
    ev('hijra', '希吉拉：穆罕默德迁往麦地那', 'culture', '麦地那（今沙特阿拉伯）', 39.61, 24.47, 622,
       precision='year', summary='穆罕默德及其追随者从麦加迁往麦地那，建立以伊斯兰信仰为纽带的共同体。这次迁徙后来成为伊斯兰历的纪元起点。',
       sources=[('britannica_islamic_world', 'Islamic world')], tags=['世界史', '伊斯兰世界'],
       date_note='通常以公元622年为希吉拉年；伊斯兰历元年与公历年的对应需按具体历法换算。')
    ev('abbasid-caliphate', '阿拔斯王朝', 'politics', '巴格达（今伊拉克巴格达）', 44.36, 33.31, 750, to=(1258,),
       precision='range', summary='阿拔斯家族推翻倭马亚王朝，建立以巴格达为中心的哈里发国家；阿拔斯时期伊斯兰世界在政治制度、商业网络、翻译运动与科学文化方面达到繁盛，1258年蒙古军攻陷巴格达。',
       sources=[('britannica_islamic_world', 'Islamic world'), ('britannica_mongol_empire', 'Mongol empire')],
       tags=['世界史', '伊斯兰世界'], date_note='750—1258年；本图取王朝起讫。')
    ev('mongol-empire', '成吉思汗建立大蒙古国', 'politics', '斡难河（今蒙古国）', 110.0, 48.0, 1206,
       precision='year', summary='铁木真在斡难河源召开忽里台，被推举为成吉思汗，建立大蒙古国；此后蒙古军东征西讨，建立横跨欧亚的帝国，深刻改变了13—14世纪欧亚政治与交通格局。',
       sources=[('britannica_mongol_empire', 'Mongol empire')], tags=['世界史', '蒙古', '欧亚'],
       loc_note='以斡难河源附近示意；大蒙古国早期政治中心随季节移动。')

    # ------------------------------------------------------------
    # 非洲
    # ------------------------------------------------------------
    ev('aksum', '阿克苏姆王国', 'politics', '阿克苏姆（今埃塞俄比亚）', 38.72, 14.13, 100, to=(940,),
       precision='range', approx=True, summary='阿克苏姆王国位于红海西岸，控制红海贸易，铸币并使用吉兹文字，4世纪以后以基督教为国教；其政治与文化影响延续至中世纪。',
       sources=[('britannica_ethiopia', 'History of Ethiopia')], tags=['世界史', '非洲'],
       date_note='约1—10世纪；本图取通行分期的大致范围。', loc_note='以阿克苏姆城址示意。')
    ev('mali-empire', '马里帝国', 'politics', '尼亚尼（今马里）', -8.0, 11.4, 1235, to=(1600,),
       precision='range', approx=True, summary='马里帝国在西非兴起，控制尼日尔河上游与跨撒哈拉贸易，以黄金、盐和纺织贸易著称；其统治范围内有廷巴克图、杰内等商业与学术中心。',
       sources=[('britannica_mali', 'Mali empire'), ('britannica_mansa_musa', 'Mūsā I of Mali')],
       tags=['世界史', '非洲'], date_note='约1235—1600年；本图取通行的大致起讫。',
       loc_note='以早期王都尼亚尼示意；马里帝国疆域与中心随时期变化。')
    ev('mansa-musa-hajj', '曼萨·穆萨朝觐', 'culture', '开罗（今埃及开罗）', 31.24, 30.04, 1324,
       precision='year', summary='马里帝国曼萨·穆萨前往麦加朝觐，途经开罗等地，携带大量黄金并广泛施赠；此行使马里与西非的财富和贸易网络为伊斯兰世界及地中海世界所熟知。',
       sources=[('britannica_mansa_musa', 'Mūsā I of Mali'), ('britannica_mali', 'Mali empire')],
       tags=['世界史', '非洲', '伊斯兰世界'], date_note='朝觐在1324—1325年前后；本图取1324年。',
       loc_note='以朝觐途经开罗示意，不代表朝觐终点。')
    ev('great-zimbabwe', '大津巴布韦', 'culture', '大津巴布韦（今津巴布韦）', 30.93, -20.27, 1100, to=(1450,),
       precision='range', approx=True, summary='南部非洲绍纳人建立的石构都邑与贸易中心，遗址包括王宫、围垣和房屋，输出黄金、象牙等，与印度洋沿岸贸易网络相连；其政治中心地位在15世纪后衰落。',
       sources=[('britannica_great_zimbabwe', 'Great Zimbabwe')], tags=['世界史', '非洲'],
       date_note='约11—15世纪；本图取1100—1450年的大致范围。')

    # ------------------------------------------------------------
    # 美洲
    # ------------------------------------------------------------
    ev('maya-classic', '玛雅古典期', 'culture', '蒂卡尔（今危地马拉）', -89.61, 17.22, 250, to=(900,),
       precision='range', approx=True, summary='玛雅文明古典期，低地城邦如蒂卡尔、卡拉克穆尔、科潘等兴盛，使用成熟象形文字、历法与祭祀建筑，发展城市国家体系；9—10世纪南部低地古典城邦衰落。',
       sources=[('britannica_maya', 'Maya')], tags=['世界史', '美洲'],
       date_note='约250—900年；本图取古典期的通行分期。', loc_note='以蒂卡尔作为南部低地古典城邦示意。')
    ev('tenochtitlan', '特诺奇蒂特兰建城', 'city', '特诺奇蒂特兰（今墨西哥城）', -99.13, 19.43, 1325,
       precision='year', summary='墨西加人（阿兹特克人）在特斯科科湖中的岛上建立特诺奇蒂特兰。城市以运河、堤道和浮岛农业扩展，后成为阿兹特克帝国首都，1521年被西班牙征服者攻陷。',
       sources=[('britannica_tenochtitlan', 'Tenochtitlán'), ('britannica_aztec', 'Aztec')],
       tags=['世界史', '美洲'], date_note='传统建城年为1325年；具体年代存在讨论。')
    ev('inca-empire', '印加帝国', 'politics', '库斯科（今秘鲁库斯科）', -71.97, -13.53, 1438, to=(1533,),
       precision='range', summary='印加帝国以库斯科为中心，通过道路、驿站与结绳记事体系治理安第斯山区，疆域沿太平洋岸和安第斯山脉南北延伸；1533年西班牙征服者俘杀阿塔瓦尔帕后帝国瓦解。',
       sources=[('britannica_inca', 'Inca')], tags=['世界史', '美洲'],
       date_note='约1438—1533年；本图取扩张至西班牙征服的时段。', loc_note='以帝国首都库斯科示意。')
    ev('atlantic-slave-trade', '大西洋奴隶贸易', 'economy', '西非海岸（今加纳一带）', -1.35, 5.08, 1501, to=(1867,),
       precision='range', summary='约16世纪初至19世纪，欧洲奴隶贩子将大量非洲人经海路贩卖至美洲，用于种植园、矿业和家内劳动。贸易造成非洲人口与社会的巨大损失，也塑造了美洲的族群与种植园经济。',
       sources=[('britannica_slave_trade', 'Transatlantic slave trade')],
       tags=['世界史', '非洲', '美洲', '全球'],
       date_note='约1501—1867年；本图取大西洋贸易的通行大致范围，具体起讫依地区与航线而异。',
       loc_note='以西非几内亚湾海岸的埃尔米纳一带示意。')

    # ------------------------------------------------------------
    # 近代与全球性事件
    # ------------------------------------------------------------
    ev('american-revolution', '美国独立战争', 'war', '费城（今美国宾夕法尼亚）', -75.16, 39.95, 1775, to=(1783,),
       precision='range', summary='北美十三殖民地对英国统治的反抗发展为独立战争，1776年《独立宣言》宣布独立，1783年《巴黎条约》确认美国独立。战争推动了共和制度与启蒙政治在美洲的实验。',
       sources=[('britannica_american_revolution', 'American Revolution')], tags=['世界史', '美洲'],
       date_note='1775—1783年；本图取战争起讫。', loc_note='以费城作为大陆会议与革命政治中心示意。')
    ev('haitian-revolution', '海地革命', 'war', '圣多明各（今海地）', -72.34, 18.54, 1791, to=(1804,),
       precision='range', summary='法属圣多明各的奴隶起义发展为反对殖民与奴隶制的革命，杜桑·卢维杜尔等领导军队击败法国、西班牙与英国干涉军；1804年海地宣布独立，成为拉丁美洲第一个独立国家。',
       sources=[('britannica_haitian_revolution', 'Haitian Revolution')], tags=['世界史', '美洲', '非洲'],
       date_note='1791—1804年；本图取起义至独立。', loc_note='以圣多明各（今海地）示意。')
    ev('latin-american-wars', '拉丁美洲独立战争', 'war', '加拉加斯（今委内瑞拉）', -66.90, 10.50, 1810, to=(1825,),
       precision='range', summary='西属美洲与葡属巴西在拿破仑战争和启蒙思想影响下爆发独立运动，玻利瓦尔、圣马丁等领导战争，1820年代大部分拉丁美洲国家独立，但社会结构与奴隶制并未随之根本改变。',
       sources=[('britannica_latin_america', 'Wars of independence, Latin American history')],
       tags=['世界史', '美洲'], date_note='1810—1825年；本图取独立战争的主要时段。',
       loc_note='以加拉加斯作为南美北部独立运动中心示意。')
    ev('scramble-for-africa', '列强瓜分非洲', 'politics', '柏林（今德国柏林）', 13.40, 52.52, 1884, to=(1914,),
       precision='range', summary='1884—1885年柏林会议后，欧洲列强加速对非洲的殖民扩张与边界划定，至一战前几乎整个非洲被瓜分。瓜分过程与非洲本土政治、贸易和社会结构激烈碰撞，其边界影响延续至今。',
       sources=[('britannica_scramble_africa', 'Scramble for Africa')], tags=['世界史', '非洲'],
       date_note='1884—1914年；本图取柏林会议至一战前。', loc_note='以柏林会议地点示意。')
    ev('great-depression', '大萧条', 'economy', '纽约（今美国纽约）', -74.01, 40.71, 1929, to=(1939,),
       precision='range', summary='1929年纽约股市崩盘后，世界经济陷入长期衰退，工业产出、贸易与就业大幅下降；各国采取关税、货币与救济政策，政治极化加剧，成为理解二战前国际秩序的重要背景。',
       sources=[('britannica_great_depression', 'Great Depression')], tags=['世界史', '美洲', '全球'],
       date_note='1929—1939年；本图取股市崩盘至二战前的时间段。', loc_note='以纽约证券交易所所在地示意。')
    ev('league-of-nations', '国际联盟成立', 'politics', '日内瓦（今瑞士日内瓦）', 6.14, 46.20, 1920,
       precision='year', summary='第一次世界大战后，国际联盟根据《凡尔赛条约》成立，总部设于日内瓦，试图通过集体安全、仲裁与裁军维护和平；美国未加入，国联在1930年代面对侵略时缺乏有效行动。',
       sources=[('britannica_league_of_nations', 'League of Nations')], tags=['世界史', '全球'],
       date_note='国际联盟于1920年1月成立；本图取年份。')
    ev('un-founded', '联合国成立', 'politics', '旧金山（今美国加利福尼亚）', -122.42, 37.77, 1945,
       precision='year', summary='1945年旧金山会议上，50个国家签署《联合国宪章》；同年10月24日宪章生效，联合国正式成立。其宗旨包括维护国际和平与安全、促进合作与人权，是二战后国际秩序的核心制度。',
       sources=[('un_history', 'History of the United Nations')], tags=['世界史', '全球'],
       date_note='《联合国宪章》于1945年6月26日签署，10月24日生效；本图取年份。',
       loc_note='以签署地旧金山示意。')

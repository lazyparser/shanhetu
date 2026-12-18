#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""欧洲史与中西关系事件模块。

欧洲史部分选取自古代希腊至1949年的节点，用于给中国时间轴提供可比较的
欧洲历史坐标；不是欧洲通史的完整编年。中西关系部分以正史、条约汇编和
可核对的参考来源为据，重点覆盖丝绸之路、汉—罗马、景教、马可·波罗、
郑和下西洋尾声、葡萄牙人来华、明末耶稣会、清代对俄关系、马戛尔尼使团
和近代冲突。所有条目都带 tags：欧洲史 / 中西关系。"""


def add_all(ev):
    H = 'britannica_history_of_europe'
    W = 'world_history'

    # ------------------------------------------------------------
    # 欧洲史节点（古代至1949）
    # ------------------------------------------------------------
    ev('olympics-776', '古代奥林匹亚竞技会', 'culture', '奥林匹亚（今希腊）', 21.63, 37.64, -776,
       precision='year', approx=True, summary='传统纪年以公元前776年为首届奥林匹亚竞技会；赛会每四年举行一次，是希腊各邦共同的宗教与竞技盛事，现代奥林匹克运动会即溯源于此。',
       sources=[(H, 'Ancient Greece'), (W, '古代史编')], tags=['欧洲史'], featured=True,
       date_note='传统纪年；古代赛会的实际起源早于前776年，本届年代为通行说法。')
    ev('persian-wars', '希波战争', 'war', '马拉松（今希腊）', 23.98, 38.15, -490, to=(-479,), precision='range',
       summary='希腊城邦联盟抵御波斯帝国入侵，经马拉松、萨拉米斯、普拉提亚等战役击退波斯；雅典和斯巴达在战争中崛起，希腊古典文明进入繁盛期。',
       sources=[(H, 'Ancient Greece'), (W, '古代史编')], tags=['欧洲史'])
    ev('peloponnesian-war', '伯罗奔尼撒战争', 'war', '雅典（今希腊）', 23.727, 37.984, -431, to=(-404,), precision='range',
       summary='以雅典为首的提洛同盟与以斯巴达为首的伯罗奔尼撒同盟长期争霸，雅典最终战败；战争消耗了希腊城邦实力，改变了东地中海政治格局。',
       sources=[(H, 'Ancient Greece'), (W, '古代史编')], tags=['欧洲史'])
    ev('alexander-conquests', '亚历山大东征', 'war', '佩拉（今希腊）', 22.52, 40.76, -334, to=(-323,), precision='range',
       summary='马其顿国王亚历山大率军东征，击败波斯帝国，进军中亚和印度河流域；东征促进希腊文化与西亚、埃及文明的接触，形成希腊化世界。',
       sources=[(H, 'Ancient Greece'), (W, '古代史编')], tags=['欧洲史'])
    ev('roman-republic-founded', '罗马共和国建立', 'politics', '罗马（今意大利）', 12.496, 41.903, -509,
       summary='罗马驱逐末代国王卢基乌斯·塔克文，建立由执政官、元老院和公民大会构成的共和国制度；罗马由此进入扩张阶段。',
       sources=[(H, 'Roman Republic'), (W, '古代史编')], tags=['欧洲史'])
    ev('punic-wars', '布匿战争', 'war', '迦太基（今突尼斯）', 10.323, 36.853, -264, to=(-146,), precision='range',
       summary='罗马与迦太基争夺西地中海霸权，前后三次布匿战争；第三次战争后迦太基城被毁，罗马确立环地中海优势。',
       sources=[(H, 'Roman Republic'), (W, '古代史编')], tags=['欧洲史'])
    ev('caesar-rubicon', '恺撒渡过卢比孔河', 'politics', '卢比孔河（今意大利北部）', 12.40, 44.10, -49,
       summary='恺撒率军渡过卢比孔河，元老院宣布其为公敌，罗马内战爆发；内战最终导致共和国制度瓦解，为帝制的建立铺路。',
       sources=[(H, 'Roman Republic'), (W, '古代史编')], tags=['欧洲史'])
    ev('roman-empire-founded', '奥古斯都建立元首制', 'politics', '罗马（今意大利）', 12.496, 41.903, -27,
       summary='屋大维结束罗马内战，元老院授予其“奥古斯都”称号；元首制确立，通常被视为罗马帝国历史的开端。',
       sources=[(H, 'Roman Empire'), (W, '古代史编')], tags=['欧洲史'])
    ev('edict-milan', '米兰敕令', 'culture', '米兰（今意大利）', 9.190, 45.464, 313,
       summary='罗马皇帝君士坦丁与李锡尼颁布米兰敕令，承认基督教合法地位，停止帝国对基督教的大规模迫害；基督教在罗马帝国中的地位显著上升。',
       sources=[(H, 'Roman Empire'), (W, '古代史编')], tags=['欧洲史'])
    ev('byzantine-empire', '拜占庭帝国', 'politics', '君士坦丁堡（今土耳其伊斯坦布尔）', 28.979, 41.008, 330, to=(1453, 5, 29), precision='range',
       summary='君士坦丁在博斯普鲁斯海峡建立君士坦丁堡，东罗马帝国延续近千年，保存希腊罗马文化并发展东正教传统；1453年为奥斯曼帝国所灭。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('fall-western-roman-empire', '西罗马帝国灭亡', 'politics', '罗马（今意大利）', 12.496, 41.903, 476,
       summary='日耳曼雇佣军首领奥多亚克废黜西罗马末帝罗慕路斯·奥古斯都路斯，西罗马帝国灭亡；通常作为欧洲古代与中世纪的分界之一。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('justinian-code', '《查士丁尼法典》', 'culture', '君士坦丁堡（今土耳其伊斯坦布尔）', 28.979, 41.008, 529,
       summary='东罗马皇帝查士丁尼下令编纂罗马法，529年公布《查士丁尼法典》，与后来的法学著作合为《民法大全》，成为欧洲罗马法传统的重要基础。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('charlemagne-emperor', '查理曼加冕为帝', 'politics', '罗马（今意大利）', 12.496, 41.903, 800,
       summary='教皇利奥三世在罗马为法兰克国王查理曼加冕为“罗马人的皇帝”，加洛林帝国成为西欧政治中心，中世纪基督教王权与教权关系由此展开。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('great-schism', '东西方教会大分裂', 'culture', '君士坦丁堡（今土耳其伊斯坦布尔）', 28.979, 41.008, 1054,
       summary='罗马教皇使节与君士坦丁堡牧首相互绝罚，基督教东西方教会大分裂，逐渐形成以罗马为中心的天主教和以君士坦丁堡为中心的东正教。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('first-crusade', '第一次十字军东征', 'war', '耶路撒冷', 35.213, 31.768, 1096, to=(1099,), precision='range',
       summary='教皇乌尔班二世号召西欧封建主和骑士进军圣地，十字军1099年攻占耶路撒冷，建立十字军国家；此后近两百年还有多次东征。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('magna-carta', '《大宪章》', 'politics', '兰尼米德（今英国）', -0.55, 51.44, 1215,
       summary='英格兰贵族迫使约翰王签署《大宪章》，限制王权、确认贵族和教会特权，并涉及税收与司法程序；后被追认为英国宪政传统的重要源头。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('black-death', '黑死病席卷欧洲', 'disaster', '热那亚（今意大利）', 8.934, 44.407, 1347, to=(1351,), precision='range',
       summary='黑死病经地中海商路传入欧洲，1347—1351年间造成欧洲人口约三分之一死亡；劳动力短缺与社会动荡深刻改变庄园制、宗教生活和城市秩序。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('hundred-years-war', '百年战争', 'war', '法兰西（今法国）', 2.352, 48.857, 1337, to=(1453,), precision='range',
       summary='英法两国围绕法国王位继承和英格兰在法领地展开长期战争，法国最终收复大部分领土；战争推动两国民族认同和军事制度变革。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'])
    ev('fall-constantinople', '君士坦丁堡陷落', 'war', '君士坦丁堡（今土耳其伊斯坦布尔）', 28.979, 41.008, 1453, 5, 29, precision='day',
       summary='奥斯曼苏丹穆罕默德二世攻占君士坦丁堡，拜占庭帝国灭亡；基督教欧洲与奥斯曼帝国长期对峙的新阶段由此开始，欧洲通往东方的传统陆路也受到冲击。',
       sources=[(H, 'The Middle Ages'), (W, '古代史编')], tags=['欧洲史'], featured=True)
    ev('renaissance', '文艺复兴', 'culture', '佛罗伦萨（今意大利）', 11.255, 43.770, 1350, to=(1600,), precision='range', approx=True,
       summary='以意大利城市为中心的思想文化运动，学者复兴古典希腊罗马学问，发展人文主义、文学艺术和新的自然观；起止时间学界无统一界说，本图取1350—1600年作示意时段。',
       sources=[(H, 'The Renaissance'), (W, '近代史编')], tags=['欧洲史'], date_note='文艺复兴没有单一始年年份，本图用约1350—1600年表示其主要时段。')
    ev('printing-press', '古腾堡活字印刷术', 'culture', '美因茨（今德国）', 8.271, 49.999, 1450,
       precision='year', approx=True, summary='德意志美因茨的古腾堡改良金属活字印刷术，约1450年印刷《古腾堡圣经》；文本复制成本大幅下降，对宗教改革、科学传播和欧洲识字文化影响深远。',
       sources=[(H, 'The Renaissance'), (W, '近代史编')], tags=['欧洲史'], date_note='具体发明年代与最早印刷品年代均有讨论，本图取约1450年。')
    ev('columbus-1492', '哥伦布抵达美洲', 'economy', '圣萨尔瓦多岛（今巴哈马）', -74.50, 24.10, 1492, 10, 12, precision='day',
       summary='西班牙支持的哥伦布船队横渡大西洋，抵达巴哈马群岛，随后到达古巴和伊斯帕尼奥拉；欧洲由此开启对美洲的殖民扩张，全球贸易和物种交流发生剧变。',
       sources=[(H, 'The Age of Exploration'), ('britannica_age_of_exploration', 'Columbus’s voyages'), (W, '近代史编')], tags=['欧洲史'])
    ev('vasco-da-gama-1498', '达·伽马抵达印度', 'economy', '卡利卡特（今印度科泽科德）', 75.780, 11.248, 1498,
       summary='葡萄牙航海家达·伽马绕过好望角抵达印度卡利卡特，开辟欧洲直达印度洋的海上航线；此后葡萄牙在亚洲建立商站和殖民据点，欧洲与印度洋贸易格局改变。',
       sources=[(H, 'The Age of Exploration'), ('britannica_age_of_exploration', 'Vasco da Gama'), (W, '近代史编')], tags=['欧洲史'])
    ev('magellan-expedition', '麦哲伦船队环球航行', 'economy', '塞维利亚（今西班牙）', -5.984, 37.389, 1519, to=(1522,), precision='range',
       summary='西班牙资助的麦哲伦船队自塞维利亚启航，穿过大西洋、太平洋到达菲律宾；麦哲伦死于当地，船队于1522年返回西班牙，完成首次环球航行。',
       sources=[(H, 'The Age of Exploration'), ('britannica_age_of_exploration', 'Magellan’s circumnavigation'), (W, '近代史编')], tags=['欧洲史'])
    ev('protestant-reformation', '马丁·路德与宗教改革', 'culture', '维滕贝格（今德国）', 12.646, 51.877, 1517, 10, 31, precision='day',
       summary='马丁·路德在维滕贝格发表《九十五条论纲》，质疑赎罪券与教皇权威；宗教改革迅速传播，形成路德宗等新教派别，动摇罗马教廷的宗教统一。',
       sources=[(H, 'The Reformation'), (W, '近代史编')], tags=['欧洲史'])
    ev('council-of-trent', '特伦托会议', 'culture', '特伦托（今意大利）', 11.120, 46.070, 1545, to=(1563,), precision='range',
       summary='天主教会在特伦托召开会议，回应宗教改革，重申教义、整顿教会纪律并推动教育；这次会议是反宗教改革的核心事件。',
       sources=[(H, 'The Reformation'), (W, '近代史编')], tags=['欧洲史'])
    ev('copernicus-1543', '哥白尼《天体运行论》', 'science', '纽伦堡（今德国）', 11.077, 49.454, 1543,
       summary='哥白尼《天体运行论》出版，提出太阳居中的日心说，挑战托勒密地心体系；这一学说后经伽利略、开普勒和牛顿发展，成为近代科学革命的重要起点。',
       sources=[(H, 'The Scientific Revolution'), (W, '近代史编')], tags=['欧洲史'])
    ev('thirty-years-war', '三十年战争', 'war', '布拉格（今捷克）', 14.438, 50.076, 1618, to=(1648,), precision='range',
       summary='神圣罗马帝国内部的宗教、宪制与王朝冲突升级为欧洲大战，德意志地区遭受严重人口和经济破坏；战争以《威斯特伐利亚和约》结束。',
       sources=[(H, 'The Thirty Years’ War'), (W, '近代史编')], tags=['欧洲史'])
    ev('peace-of-westphalia', '《威斯特伐利亚和约》', 'politics', '明斯特（今德国）', 7.626, 51.960, 1648,
       summary='威斯特伐利亚和约结束三十年战争，确认主权国家原则和宗教宽容安排，被视为近代国际关系体系形成的重要节点。',
       sources=[(H, 'The Thirty Years’ War'), (W, '近代史编')], tags=['欧洲史'])
    ev('newton-principia', '牛顿《自然哲学的数学原理》', 'science', '伦敦（今英国）', -0.127, 51.507, 1687,
       summary='牛顿出版《自然哲学的数学原理》，提出运动三定律和万有引力定律，建立经典力学体系；此书成为启蒙时代科学世界观的重要基础。',
       sources=[(H, 'The Scientific Revolution'), (W, '近代史编')], tags=['欧洲史'])
    ev('glorious-revolution', '光荣革命', 'politics', '伦敦（今英国）', -0.127, 51.507, 1688,
       summary='英国议会与威廉三世合作驱逐詹姆斯二世，随后通过《权利法案》限制王权，确立议会主权原则；该事件被视为君主立宪制形成的重要节点。',
       sources=[(H, 'The Enlightenment'), (W, '近代史编')], tags=['欧洲史'])
    ev('encyclopedie', '狄德罗《百科全书》', 'culture', '巴黎（今法国）', 2.352, 48.857, 1751, to=(1772,), precision='range',
       summary='狄德罗与达朗贝尔主编的《百科全书》在巴黎陆续出版，汇集启蒙时代的科学、技术、哲学与社会批评，传播理性与知识，是欧洲启蒙运动的重要文本。',
       sources=[(H, 'The Enlightenment'), (W, '近代史编')], tags=['欧洲史'])
    ev('french-revolution', '法国大革命', 'politics', '巴黎（今法国）', 2.352, 48.857, 1789, 7, 14, to=(1799, 11, 9), precision='range',
       summary='法国财政危机和社会矛盾引发三级会议、国民议会和攻占巴士底狱，革命废除旧制度与封建特权，经历共和国、恐怖统治和热月政变；1799年拿破仑政变结束革命阶段。',
       sources=[(H, 'The French Revolution'), (W, '近代史编')], tags=['欧洲史'], featured=True)
    ev('napoleon-emperor', '拿破仑称帝', 'politics', '巴黎（今法国）', 2.352, 48.857, 1804, 12, 2, precision='day',
       summary='拿破仑·波拿巴在巴黎圣母院加冕为法兰西皇帝，建立第一帝国；其战争重塑欧洲政治版图，也传播了革命时期的部分制度与法律。',
       sources=[(H, 'The French Revolution and Napoleon'), (W, '近代史编')], tags=['欧洲史'])
    ev('vienna-congress', '维也纳会议', 'politics', '维也纳（今奥地利）', 16.373, 48.208, 1815,
       summary='拿破仑战败后，欧洲列强在维也纳召开会议，重划战后领土与势力范围，形成以均势为核心的欧洲协调体系。',
       sources=[(H, 'The 19th Century'), (W, '近代史编')], tags=['欧洲史'])
    ev('industrial-revolution', '工业革命', 'economy', '曼彻斯特（今英国）', -2.242, 53.480, 1760, to=(1840,), precision='range', approx=True,
       summary='英国棉纺织、蒸汽机、铁路和工厂制度兴起，生产力与城市化迅速推进；工业化随后扩散至欧洲大陆。本图取约1760—1840年为示意时段。',
       sources=[(H, 'The Industrial Revolution'), (W, '近代史编')], tags=['欧洲史'], featured=True,
       date_note='工业革命没有单一始年，本图用约1760—1840年表示其主要阶段。')
    ev('spring-of-nations', '欧洲1848年革命', 'politics', '维也纳（今奥地利）', 16.373, 48.208, 1848,
       summary='欧洲多国相继爆发革命，要求自由、宪政、民族独立与社会改革；多数革命在保守势力反扑下失败，但推动了民族国家建构和政治变革。',
       sources=[(H, 'The 19th Century'), (W, '近代史编')], tags=['欧洲史'])
    ev('italian-unification', '意大利统一', 'politics', '都灵（今意大利）', 7.686, 45.070, 1861,
       summary='撒丁王国在加富尔、加里波第等人推动下主导意大利统一，1861年意大利王国成立；1870年意大利军队进入罗马，完成统一进程。',
       sources=[(H, 'The 19th Century'), (W, '近代史编')], tags=['欧洲史'])
    ev('german-unification', '德意志帝国成立', 'politics', '凡尔赛（今法国）', 2.132, 48.805, 1871, 1, 18, precision='day',
       summary='普法战争后，德意志各邦在凡尔赛宫镜厅宣布成立德意志帝国，威廉一世为皇帝、俾斯麦为首相；德国统一改变了欧洲均势。',
       sources=[(H, 'The 19th Century'), (W, '近代史编')], tags=['欧洲史'])
    ev('world-war-i', '第一次世界大战', 'war', '萨拉热窝（今波斯尼亚和黑塞哥维那）', 18.413, 43.856, 1914, 6, 28, to=(1918, 11, 11), precision='range',
       summary='萨拉热窝事件引发第一次世界大战，同盟国与协约国在欧洲及中东、非洲等地交战；1918年德国停战，四个帝国崩溃，凡尔赛体系建立。',
       sources=[(H, 'The World Wars'), ('britannica_world_war_i', 'World War I'), (W, '现代史编')], tags=['欧洲史'], featured=True)
    ev('russian-revolution', '俄国十月革命', 'politics', '彼得格勒（今俄罗斯圣彼得堡）', 30.315, 59.938, 1917, 11, 7, precision='day',
       summary='二月革命推翻沙皇后，布尔什维克在十月革命中夺取政权，建立苏维埃政府；俄国随后退出第一次世界大战，欧洲政治版图出现新的社会主义国家。',
       sources=[(H, 'The World Wars'), ('britannica_world_war_i', 'Russian Revolution'), (W, '现代史编')], tags=['欧洲史'])
    ev('versailles-treaty', '《凡尔赛条约》', 'politics', '凡尔赛（今法国）', 2.132, 48.805, 1919, 6, 28, precision='day',
       summary='巴黎和会签订《凡尔赛条约》，对德国施加领土割让、巨额赔偿和军备限制，并设立国际联盟；战后秩序埋下新的国际矛盾。',
       sources=[(H, 'The World Wars'), (W, '现代史编')], tags=['欧洲史'])
    ev('world-war-ii', '第二次世界大战（欧洲战场）', 'war', '但泽（今波兰格但斯克）', 18.646, 54.352, 1939, 9, 1, to=(1945, 5, 8), precision='range',
       summary='德国入侵波兰引发欧洲大战，纳粹德国与轴心国扩张；1945年5月德国无条件投降，欧洲战场结束。战争造成巨大人员伤亡，并促成战后欧洲秩序重组。',
       sources=[(H, 'The World Wars'), ('britannica_world_war_ii', 'World War II'), (W, '现代史编')], tags=['欧洲史'], featured=True)
    ev('holocaust', '纳粹大屠杀', 'war', '奥斯维辛（今波兰）', 19.204, 50.034, 1941, to=(1945,), precision='range',
       summary='纳粹政权在第二次世界大战期间系统性地迫害和屠杀犹太人、罗姆人、残障人士等群体；约六百万犹太人遇害。大屠杀是欧洲现代史上最严重的反人类罪行之一。',
       sources=[('britannica_holocaust', 'Holocaust'), (H, 'The World Wars'), (W, '现代史编')], tags=['欧洲史'])
    ev('marshall-plan', '马歇尔计划', 'economy', '巴黎（今法国）', 2.352, 48.857, 1947, 6, 5, precision='day',
       summary='美国提出欧洲复兴计划，向西欧提供大规模经济援助，促进战后重建、贸易恢复和欧洲经济合作；该计划也是冷战初期美欧关系的重要基础。',
       sources=[(H, 'The Postwar World'), ('britannica_world_war_ii', 'Marshall Plan'), (W, '现代史编')], tags=['欧洲史'])
    ev('nato-founded', '北大西洋公约组织成立', 'politics', '华盛顿（今美国）', -77.036, 38.907, 1949, 4, 4, precision='day',
       summary='美国、加拿大与西欧国家签署《北大西洋公约》，建立集体防御组织；北约成立标志冷战中欧洲安全结构的形成。',
       sources=[(H, 'The Postwar World'), (W, '现代史编')], tags=['欧洲史'])

    # ------------------------------------------------------------
    # 中西关系若干节点
    # ------------------------------------------------------------
    ev('silk-road', '陆上丝绸之路', 'economy', '长安（今陕西西安）', 108.94, 34.34, -138, to=(1453,), precision='range', approx=True,
       summary='张骞通西域后，连接中国与中亚、西亚、地中海的陆路贸易与文化交流网络逐渐展开，丝绸、香料、宗教、技术及人员往来其间。19世纪德国地理学家李希霍芬将其称为“丝绸之路”。它不是一条固定道路，而是多条路线和长期交流的总称。',
       sources=[('britannica_silk_road', 'Silk Road'), ('unesco_silkroads', 'Chang’an-Tianshan Corridor')], tags=['中西关系', '丝绸之路'], featured=True,
       date_note='以张骞首次出使西域为示意起点，以1453年君士坦丁堡陷落为示意下限；实际路线和年代并非单一连续。')
    ev('rome-embassy-166', '大秦使团抵达汉日南', 'politics', '日南（今越南中部）', 108.00, 16.00, 166,
       summary='《后汉书·西域传》载延熹九年（166），大秦王安敦遣使自日南徼外贡献象牙、犀角、玳瑁，始通中国。大秦一般指罗马帝国，这是中国正史所记罗马使团首次来华。',
       sources=[('houhanshu', '《西域传·大秦》'), (H, 'Roman Empire')], tags=['中西关系', '汉'],
       date_note='《后汉书》系于延熹九年；日本学者有将“安敦”比定罗马皇帝安敦尼·庇护等的讨论。')
    ev('nestorian-mission-635', '景教传入长安', 'culture', '长安（今陕西西安）', 108.94, 34.34, 635,
       summary='《大秦景教流行中国碑》载贞观九年（635）叙利亚教士阿罗本至长安，唐太宗允其传教；基督教东方教会（景教）由此传入中国。781年所立景教碑是重要实物证据。',
       sources=[('nestorian_stele', '碑文贞观九年条'), ('britannica_nestorianism', 'Nestorianism in China')], tags=['中西关系', '唐', '宗教'])
    ev('byzantine-embassy-643', '拂菻遣使入唐', 'politics', '长安（今陕西西安）', 108.94, 34.34, 643,
       summary='《新唐书·拂菻传》记拂菻（拜占庭帝国）遣使入唐；唐代史书所记拂菻来使通说以643年为首个使团，此后仍有多次。',
       sources=[('xintangshu', '《拂菻传》'), (H, 'The Early Middle Ages')], tags=['中西关系', '唐'],
       date_note='年份依通说；唐代拂菻使团的次数和具体年代尚有讨论。')
    ev('marco-polo-arrival', '马可·波罗抵达元上都', 'culture', '上都（今内蒙古正蓝旗）', 116.18, 42.36, 1275,
       summary='威尼斯商人马可·波罗随父、叔经波斯、中亚来华，约1275年抵达元上都，后在大都任职；1295年返抵威尼斯。《马可·波罗行纪》使欧洲获得关于元朝中国的系统性见闻。',
       sources=[('britannica_marco_polo', 'Marco Polo in China'), (W, '古代史编')], tags=['中西关系', '元'],
       date_note='抵华年份约1275年，学界有不同推算。')
    ev('zhenghe-end-1433', '郑和第七次下西洋结束', 'politics', '刘家港（今江苏太仓）', 121.10, 31.45, 1433,
       summary='郑和第七次下西洋于1433年结束，前后七次远航历成祖、仁宗、宣宗三朝，最远到达红海沿岸和非洲东海岸。郑和船队主要活动于东南亚和印度洋，没有到达欧洲；它代表了15世纪前期印度洋海上交通的规模。',
       sources=[('mingshi', '卷304《郑和传》')], tags=['中西关系', '明', '航海'])
    ev('portuguese-arrival-1514', '葡萄牙人抵达中国沿海', 'economy', '屯门（今香港、深圳一带）', 113.97, 22.40, 1514,
       summary='葡萄牙人若热·阿尔瓦雷斯抵达中国沿海，通常被视为欧洲人首次经海路直接到达中国；此后葡萄牙使团、商人和传教士陆续来华，中西海上接触进入新阶段。',
       sources=[('mingshi', '卷325《佛郎机传》'), ('britannica_age_of_exploration', 'Portuguese voyages to Asia')], tags=['中西关系', '明'],
       date_note='通说以1514年为葡萄牙人首次抵达中国沿海之年；明史佛郎机传所记朝贡使团与随后贸易活动的时间更为复杂。')
    ev('macau-1557', '葡萄牙人获准居留澳门', 'politics', '澳门（今中国澳门）', 113.543, 22.199, 1557,
       summary='葡萄牙人以贸易和防海盗为名获准在澳门居留，通常以1557年作为澳门开埠之年；明朝仍设官管理并征收地租。澳门逐渐成为葡萄牙在东亚的贸易与传教据点。',
       sources=[('britannica_macau', 'Portuguese settlement'), ('mingshi', '卷325《佛郎机传》')], tags=['中西关系', '明', '澳门'],
       date_note='1557年为通行说法；葡萄牙人实际入居和明朝管理方式有一个渐进过程。')
    ev('ricci-arrival-1583', '利玛窦进入肇庆', 'culture', '肇庆（今广东肇庆）', 112.465, 23.052, 1583,
       summary='耶稣会士利玛窦与罗明坚进入广东肇庆，学习汉语、绘制世界地图并向士大夫介绍西方科学；此后经韶州、南昌、南京，1601年进入北京。',
       sources=[('mingshi', '卷326《意大里亚传》'), ('britannica_ricci', 'Matteo Ricci in China')], tags=['中西关系', '明', '天主教'])
    ev('euclid-1607', '《几何原本》前六卷译成', 'science', '北京（今北京）', 116.40, 39.90, 1607,
       summary='利玛窦与徐光启在北京完成《几何原本》前六卷的翻译，1607年刊行；这是欧洲几何学系统传入中国的重要文本，对明清数学和天文学产生影响。',
       sources=[('mingshi', '卷326《意大里亚传》'), ('britannica_ricci', 'Matteo Ricci in China')], tags=['中西关系', '明', '科学'])
    ev('dutch-taiwan-1624', '荷兰人占领台湾南部', 'politics', '大员（今台湾台南安平）', 120.16, 23.00, 1624,
       summary='荷兰东印度公司进入台湾南部，在大员建立热兰遮城，实行殖民统治和转口贸易；1662年被郑成功驱逐。荷兰人在台湾的活动是17世纪欧洲东印度公司与东亚贸易的一部分。',
       sources=[('mingshi', '卷325《和兰传》'), ('taiwan_tongshi', '荷兰据台及其统治')], tags=['中西关系', '明', '台湾'])
    ev('kyakhta-1727', '中俄《恰克图条约》', 'politics', '恰克图（今蒙古国与俄罗斯边境）', 106.47, 50.35, 1727,
       summary='中俄签订《恰克图条约》，划定中段边界并规定边境贸易；恰克图成为清代对俄陆路贸易的重要口岸。',
       sources=[('zhongwai_jiuyuezhang', '《恰克图条约》'), ('qingshigao', '《邦交志》')], tags=['中西关系', '清', '俄国'])
    ev('macartney-1793', '马戛尔尼使团觐见乾隆帝', 'politics', '承德避暑山庄（今河北承德）', 117.94, 40.98, 1793,
       summary='英国马戛尔尼使团在承德避暑山庄觐见乾隆帝，提出开埠、驻使等要求，遭清廷拒绝；使团回国后的报告和清廷的礼仪争议，加深了双方对彼此政治体制和外交观念的认识。',
       sources=[('britannica_macartney', 'Macartney Embassy'), ('qingshigao', '《邦交志》《高宗本纪》')], tags=['中西关系', '清', '英国'],
       date_note='使团1793年9月14日在避暑山庄觐见；本图取年份。')
    ev('chinese-laborers-wwi', '中国劳工赴欧参加一战后勤', 'war', '法国（今法国）', 2.352, 48.857, 1916, to=(1918,), precision='range',
       summary='英国和法国在中国招募约14万华工，赴欧洲战场从事挖壕、装卸、修路、工厂劳动等后勤工作；华工在战地死伤和疾病中付出代价，是中国与欧洲近代最大规模的一次人员接触之一。',
       sources=[('cass_wwi_laborers', '一战华工招募与赴欧'), (W, '现代史编')], tags=['中西关系', '民国', '一战'])


# 已经在既有编年数据中的中西关系条目；构建时统一补上“中西关系”标签。
CONTACT_IDS = {
    'zhangqian', 'xiyu-duhu', 'banchao', 'zhenghe',
    'ming-ricci-beijing', 'ming-ricci-death', 'ming-xu-guangqi-death',
    'zheng-taiwan', 'nerchinsk',
    'humen', 'opium-war', 'treaty-bogue', 'nanjing-treaty', 'treaty-huangpu',
    'arrow-war', 'guangzhou-fall', 'tianjin-treaty', 'dagu-battle',
    'beijing-convention-1860', 'russia-beijing-convention-1860', 'summer-palace',
    'aigun-treaty', 'tarbagatai-treaty', 'ili-occupied', 'st-petersburg-treaty',
    'triple-intervention', 'li-lobanov', 'port-arthur-lease',
    'russia-invades-manchuria', 'blagoveshchensk-massacre', 'russia-occupies-mukden',
    'russia-withdrawal-agreement', 'russo-japanese-war', 'port-arthur-siege',
    'mukden-battle', 'tsushima-battle', 'portsmouth-treaty', 'haishenwai-consulate',
    'self-strengthening', 'sino-french-war', 'japan-seizes-qingdao', 'boxer', 'xinchou',
    'may-fourth', 'sino-soviet-treaty-1945', 'soviet-invasion-northeast',
}


def apply_contact_tags(events):
    """为已有及新增条目补齐中西关系标签，保持旧有标签顺序。"""
    for e in events:
        if e['id'] in CONTACT_IDS and '中西关系' not in e['tags']:
            e['tags'].append('中西关系')

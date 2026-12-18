#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""东南亚各国与中东南亚关系事件模块。

“东南亚”标记东南亚区域事件；“中国—东南亚”标记中国与东南亚之间的
使节、朝贡、战争、贸易、华人社会与殖民冲突等接触；国家标签用于国别
统计。日本侵略东南亚条目也会补上“东南亚”及国家标签，但不会因此
进入中国史范围。
"""


def add_all(ev):
    SEA = '东南亚'
    CN = '中国—东南亚'
    VN, LA, TH, KH, PH, MM, MY, SG, ID, BN, TL = (
        '越南', '老挝', '泰国', '柬埔寨', '菲律宾', '缅甸',
        '马来西亚', '新加坡', '印度尼西亚', '文莱', '东帝汶',
    )

    # ---------------- 越南 ----------------
    ev('vietnam-chinese-rule', '越南北属时期', 'politics', '交趾（今越南北部）', 105.85, 21.03, -111, to=(938,), precision='range',
       summary='汉武帝灭南越国后，在越南北部和中部设置交趾、九真、日南等郡，越南进入长达近千年的“北属时期”。期间虽有二征夫人等地方起事，但郡县体制、汉字与儒学持续传入；938年吴权击败南汉后，越南走向自主。',
       sources=[('hanshu', '《西南夷两粤朝鲜传》'), ('britannica_vietnam', 'Chinese rule of Vietnam')], tags=[SEA, CN, VN], featured=True,
       date_note='以公元前111年汉武帝灭南越国、置郡县为起点，至938年吴权击败南汉为止；其间地方政权与短暂独立时期并存。')
    ev('vietnam-ngo-dynasty', '吴权击败南汉，越南走向自主', 'war', '白藤江（今越南海防）', 106.75, 20.83, 938,
       summary='吴权在白藤江设伏击败南汉军队，结束中国王朝对越南北部的直接郡县统治。此后越南先后出现丁朝、前黎朝、李朝等自主王朝，但仍长期使用汉字并维持与中国的朝贡关系。',
       sources=[('britannica_vietnam', 'Ngo dynasty and Battle of Bach Dang')], tags=[SEA, CN, VN])
    ev('vietnam-mongol-invasions', '元朝三次进攻安南', 'war', '升龙（今越南河内）', 105.85, 21.03, 1258, to=(1288,), precision='range',
       summary='元世祖忽必烈三次派军进攻安南（大越），越南陈朝以陈兴道等将领组织抵抗，元军因地形、气候和补给困难屡次受挫。战争结束后，安南仍保持对元的朝贡关系。',
       sources=[('yuanshi', '《安南传》'), ('britannica_vietnam', 'Mongol invasions of Vietnam')], tags=[SEA, CN, VN], date_note='1258年、1285年、1287—1288年三次元军进攻。')
    ev('vietnam-ming-occupation', '明朝占领安南，设交趾布政使司', 'politics', '升龙（今越南河内）', 105.85, 21.03, 1407, to=(1427,), precision='range',
       summary='明成祖派军灭胡朝，改安南为交趾，设都指挥使司、布政使司、按察使司，直接纳入明朝行政体系。越南各地持续反抗；黎利领导蓝山起义，1427年明军撤出，1428年黎利建立后黎朝。',
       sources=[('mingshi', '《安南传》'), ('britannica_vietnam', 'Ming occupation of Vietnam')], tags=[SEA, CN, VN], featured=True)
    ev('french-indochina', '法国建立印度支那联邦', 'politics', '河内（今越南河内）', 105.85, 21.03, 1887,
       summary='法国在占领越南、柬埔寨后，于1887年建立印度支那联邦；1893年老挝被纳入，1899年广州湾（今广东湛江）也成为租借地。联邦由法国总督统治，是法国在东南亚的殖民统治框架。',
       sources=[('britannica_vietnam', 'French Indochina'), ('britannica_cambodia', 'French protectorate')], tags=[SEA, VN, LA, KH],
       date_note='1887年联邦成立；1893年纳入老挝，本图按联邦形成过程标注。')
    ev('vietnam-independence-1945', '胡志明宣布越南独立', 'politics', '河内（今越南河内）', 105.85, 21.03, 1945, 9, 2, precision='day',
       summary='日本投降后，胡志明在河内巴亭广场宣读《独立宣言》，宣告越南民主共和国成立。此后法国试图恢复殖民统治，越南进入长期战争；本图主时间轴止于1949年。',
       sources=[('britannica_vietnam', 'Vietnam and the August Revolution')], tags=[SEA, VN])

    # ---------------- 老挝 ----------------
    ev('lan-xang-founded', '澜沧王国建立', 'politics', '琅勃拉邦（今老挝）', 102.14, 19.89, 1353,
       summary='法昂（Fa Ngum）在湄公河流域建立澜沧王国（Lān Xāng），以琅勃拉邦为早期中心，后迁都万象。澜沧王国是东南亚大陆地区的重要王国，与邻近的越、泰、缅和明朝都有交往。',
       sources=[('britannica_laos', 'Lan Xang kingdom')], tags=[SEA, LA])
    ev('laos-ming-tribute', '澜沧王国首次遣使明朝', 'politics', '琅勃拉邦（今老挝）', 102.14, 19.89, 1402,
       summary='澜沧王国于1402年首次派遣朝贡使团前往明朝，此后二百余年间多次遣使。研究指出明朝与澜沧的关系虽以朝贡礼仪为形式，但实际受距离、地方权力与缅甸、越南竞争影响。',
       sources=[('mingshi', '《老挝传》'), ('jseas_lanxang', 'The Ming Dynasty and the Lān Xāng Kingdom (1402–1613)')], tags=[SEA, CN, LA], loc_note='使团赴明朝贡；本点在澜沧王国早期都城琅勃拉邦。')
    ev('laos-french-protectorate', '老挝成为法国保护国', 'politics', '万象（今老挝）', 102.6, 17.97, 1893,
       summary='法国借暹罗与法属印度支那的边界冲突，迫使暹罗签订条约，将湄公河左岸的老挝地区置于法国保护之下，随后纳入法属印度支那联邦。老挝传统的澜沧—琅勃拉邦王统被保留为殖民行政体系的一部分。',
       sources=[('britannica_laos', 'French protectorate of Laos')], tags=[SEA, LA])
    ev('laos-independence-1945', '老挝宣布独立', 'politics', '万象（今老挝）', 102.6, 17.97, 1945, 10, 12, precision='day',
       summary='日本投降后，老挝民族主义者与王族组成“自由老挝”（Lao Issara）政府，宣布脱离法国独立。1946年法国重新控制老挝，1953年法国承认老挝完全独立；1953年不在本图主时间轴内。',
       sources=[('britannica_laos', 'Lao Issara and independence')], tags=[SEA, LA])

    # ---------------- 泰国 ----------------
    ev('sukhothai-founded', '素可泰王国建立', 'politics', '素可泰（今泰国）', 99.82, 17.0, 1238,
       summary='素可泰王国在湄南河流域兴起，通常被视为泰国历史上第一个重要的泰族王国。素可泰在兰甘亨王时期扩展势力，并创造泰文字母，留下早期泰文碑铭。',
       sources=[('britannica_thailand', 'Sukhothai kingdom')], tags=[SEA, TH])
    ev('ayutthaya-founded', '阿瑜陀耶王国建立', 'politics', '阿瑜陀耶（今泰国大城）', 100.57, 14.35, 1351,
       summary='乌通王在湄南河下游建立阿瑜陀耶（大城）王国，此后四百余年成为东南亚大陆最重要的贸易与政治中心之一。阿瑜陀耶同中国明、清王朝保持朝贡与贸易关系，也吸纳大量华人移民。',
       sources=[('britannica_thailand', 'Ayutthaya kingdom')], tags=[SEA, TH])
    ev('thailand-ming-tribute', '暹罗遣使明朝', 'politics', '阿瑜陀耶（今泰国大城）', 100.57, 14.35, 1371,
       summary='《明太祖实录》记载，1371年（洪武四年）暹罗国王参烈昭毗牙遣使出访明朝，此后暹罗与明朝使者往来频繁。阿瑜陀耶的中国移民、贸易和朝贡关系，构成中泰长期交往的重要资源。',
       sources=[('mingshi', '《暹罗传》'), ('studytimes_thailand', '古代历史上的中泰友好交往')], tags=[SEA, CN, TH], loc_note='使团赴明朝贡；本点在阿瑜陀耶都城。')
    ev('bowring-treaty', '《鲍林条约》与暹罗被迫开放', 'politics', '曼谷（今泰国）', 100.5, 13.75, 1855,
       summary='英国与暹罗签订《鲍林条约》，规定英国商品只缴一次低额关税、英人在暹罗享有治外法权等。此后俄、法、美等国相继取得类似权益，暹罗被迫进入不平等条约体系；暹罗也因此成为英法殖民势力之间的缓冲国。',
       sources=[('britannica_thailand', 'Bowring Treaty')], tags=[SEA, TH])
    ev('thailand-1932-revolution', '暹罗立宪革命', 'politics', '曼谷（今泰国）', 100.5, 13.75, 1932, 6, 24, precision='day',
       summary='人民党发动政变，推翻绝对君主制，迫使拉玛七世颁布宪法，暹罗从绝对君主制转向君主立宪制。此后泰国政局长期在军人集团、王室与政党之间变动。',
       sources=[('britannica_thailand', '1932 revolution and constitutional monarchy')], tags=[SEA, TH])

    # ---------------- 柬埔寨 ----------------
    ev('angkor-founded', '吴哥王朝建立', 'politics', '吴哥（今柬埔寨）', 103.87, 13.41, 802,
       summary='阇耶跋摩二世在荔枝山举行仪式，宣告吴哥王朝的建立。此后吴哥逐渐成为高棉人的政治与宗教中心，修建吴哥窟、巴戎寺等大型寺庙；吴哥王朝通过朝贡、贸易与军事与周边政权交往。',
       sources=[('britannica_cambodia', 'Khmer empire and Angkor')], tags=[SEA, KH])
    ev('zhou-daguan-cambodia', '周达观出使真腊并撰《真腊风土记》', 'culture', '吴哥（今柬埔寨）', 103.87, 13.41, 1296, to=(1297,), precision='range',
       summary='元朝使节周达观随使团前往真腊（吴哥王朝），在吴哥居留约一年，回国后撰成《真腊风土记》，记录都城、王室、社会、宗教、物产、贸易和华人生活，是研究吴哥时代真腊最重要的中文文献。',
       sources=[('zhenla_fengtu_ji', '周达观《真腊风土记》'), ('britannica_cambodia', 'Angkor and the Khmer empire')], tags=[SEA, CN, KH], loc_note='使团出使真腊；本点在吴哥。')
    ev('cambodia-french-protectorate', '柬埔寨成为法国保护国', 'politics', '金边（今柬埔寨）', 104.92, 11.55, 1863,
       summary='法国迫使柬埔寨国王诺罗敦签订保护条约，柬埔寨成为法国保护国，随后成为法属印度支那的一部分。法国保留柬埔寨王室，但实际控制其外交、财政和防务。',
       sources=[('britannica_cambodia', 'French protectorate')], tags=[SEA, KH])

    # ---------------- 菲律宾 ----------------
    ev('manila-founded-1571', '西班牙建立马尼拉城', 'politics', '马尼拉（今菲律宾）', 120.98, 14.6, 1571,
       summary='西班牙殖民者黎牙实比在击败马尼拉的当地统治者后建立马尼拉城，并宣布为西属东印度群岛首府。马尼拉由此成为西班牙在亚洲的贸易与传教中心，也是中国、美洲和东南亚贸易的交汇点。',
       sources=[('britannica_philippines', 'Spanish colonization and Manila')], tags=[SEA, PH])
    ev('philippines-chinese-massacre-1603', '马尼拉西班牙当局屠杀华人', 'war', '马尼拉（今菲律宾）', 120.98, 14.6, 1603, 10, 6, precision='day',
       summary='西班牙殖民当局以华人“谋叛”为借口，派兵进攻马尼拉城外帕西格河边的中国城（八连），屠杀大量华人，估计遇难者一万五千至二万五千人。此类屠杀反映西班牙对华人社区的猜忌与暴力，也反映华人作为菲律宾经济中介的重要性。',
       sources=[('macaumemory_philippines', '澳门记忆：马尼拉屠杀华人'), ('britannica_philippines', 'Chinese in Spanish Philippines')], tags=[SEA, CN, PH], featured=True)
    ev('philippines-revolution-1896', '菲律宾革命爆发', 'war', '马尼拉（今菲律宾）', 120.98, 14.6, 1896,
       summary='卡蒂普南（Katipunan）在博尼法西奥领导下发动反西班牙革命，1896年革命在吕宋多地爆发。1898年西班牙在美西战争中战败，菲律宾随后转入美国统治；1899—1902年发生菲美战争。',
       sources=[('britannica_philippines', 'Philippine Revolution')], tags=[SEA, PH])
    ev('philippines-independence-1946', '菲律宾独立', 'politics', '马尼拉（今菲律宾）', 120.98, 14.6, 1946, 7, 4, precision='day',
       summary='美国依据1946年《菲律宾独立条约》正式承认菲律宾独立，罗哈斯就任首任总统。菲律宾在二战中经历日本占领与马尼拉战役，独立后仍面临战争破坏、经济重建与美军基地问题。',
       sources=[('britannica_philippines', 'Philippine independence')], tags=[SEA, PH])

    # ---------------- 缅甸 ----------------
    ev('pagan-founded', '蒲甘王朝建立', 'politics', '蒲甘（今缅甸）', 94.86, 21.17, 849,
       summary='缅族在伊洛瓦底江中游建立蒲甘城，逐渐发展为蒲甘王朝（849—1297）。11至12世纪阿奴律陀、江喜陀等国王统一缅甸大部，大力修建佛塔，蒲甘成为上座部佛教中心。',
       sources=[('britannica_myanmar', 'Pagan kingdom')], tags=[SEA, MM])
    ev('mongol-invasion-burma', '元朝进攻缅甸', 'war', '蒲甘（今缅甸）', 94.86, 21.17, 1277, to=(1287,), precision='range',
       summary='元朝与缅甸的边境冲突升级，元军在1277年及此后多次进攻缅甸。1287年元军攻占蒲甘，蒲甘王朝瓦解，缅甸进入分裂时期；元朝在缅甸北部设置土司机构，双方保持朝贡联系。',
       sources=[('yuanshi', '《缅甸传》'), ('britannica_myanmar', 'Mongol invasions of Burma')], tags=[SEA, CN, MM], date_note='1277年元缅边境战事，1283年、1287年元军深入缅甸。')
    ev('british-burma-wars', '英国三次侵缅战争', 'war', '仰光（今缅甸）', 96.16, 16.87, 1824, to=(1885,), precision='range',
       summary='英国通过1824—1826年、1852年和1885年三次战争逐步占领缅甸，1885年灭贡榜王朝，1886年将缅甸并入英属印度。英国殖民统治改变了缅甸经济、族群关系和行政体系。',
       sources=[('britannica_myanmar', 'British Burma and the Anglo-Burmese Wars')], tags=[SEA, MM], date_note='第一次1824—1826、第二次1852、第三次1885年；1886年并入英属印度。')
    ev('burma-independence-1948', '缅甸独立', 'politics', '仰光（今缅甸）', 96.16, 16.87, 1948, 1, 4, precision='day',
       summary='缅甸脱离英国独立，建立缅甸联邦，吴努任总理。独立前缅甸经历日本占领、昂山与日军合作后转向同盟国、1947年昂山被刺等事件；独立后缅甸继续处理克钦、掸、克伦等族群的政治安排。',
       sources=[('britannica_myanmar', 'Burmese independence')], tags=[SEA, MM])

    # ---------------- 马来西亚 ----------------
    ev('malacca-sultanate', '马六甲苏丹国建立', 'politics', '马六甲（今马来西亚）', 102.25, 2.2, 1402,
       summary='马六甲苏丹国在马来半岛西岸建立，凭借马六甲海峡的贸易位置迅速成为中国、印度、阿拉伯和东南亚商品的集散地。马六甲与明朝建立朝贡关系，接受明廷册封，也接待郑和船队。',
       sources=[('britannica_malaysia', 'Malacca Sultanate')], tags=[SEA, MY])
    ev('zhenghe-malacca', '郑和首航满剌加', 'politics', '马六甲（今马来西亚）', 102.25, 2.2, 1405,
       summary='郑和第一次下西洋的船队经过满剌加（马六甲）。此后明朝多次册封满剌加国王，满剌加也多次遣使朝贡；郑和船队在满剌加设立仓库、补充给养，马六甲成为郑和远航的重要中转站。',
       sources=[('mingshi', '《满剌加传》'), ('britannica_malaysia', 'Malacca and Ming China')], tags=[SEA, CN, MY], loc_note='郑和船队到达满剌加；本点在马六甲。')
    ev('portuguese-malacca', '葡萄牙占领马六甲', 'war', '马六甲（今马来西亚）', 102.25, 2.2, 1511,
       summary='葡萄牙舰队在阿尔布克尔克指挥下攻占马六甲，控制马六甲海峡的贸易。葡萄牙此后修建圣地亚哥城堡等防御工事，马六甲苏丹王室退往柔佛等地，继续与葡萄牙、荷兰和当地势力争夺。',
       sources=[('britannica_malaysia', 'Portuguese Malacca')], tags=[SEA, MY])

    # ---------------- 新加坡 ----------------
    ev('raffles-singapore', '莱佛士建立新加坡殖民地', 'politics', '新加坡', 103.82, 1.35, 1819, 1, 29, precision='day',
       summary='英国东印度公司官员莱佛士与柔佛苏丹及天猛公签订条约，在新加坡设立贸易站。新加坡自由港政策吸引大量中国、马来、印度和阿拉伯商人，逐渐成为东南亚转口贸易和华人移民中心；英国于1824年正式获得新加坡。',
       sources=[('britannica_singapore', 'Raffles and the founding of Singapore')], tags=[SEA, SG])

    # ---------------- 印度尼西亚 ----------------
    ev('srivijaya', '三佛齐（室利佛逝）海上王国', 'politics', '巴邻旁（今印度尼西亚巨港）', 104.75, -2.99, 600, to=(1300,), precision='range', approx=True,
       summary='三佛齐（室利佛逝，Srivijaya）以苏门答腊南部为中心，控制马六甲海峡和巽他海峡的贸易，是7至13世纪东南亚最重要的海上王国之一。中国唐宋时期的商船、僧侣和使节往来于三佛齐，当地受到印度佛教与马来文化影响。',
       sources=[('britannica_indonesia', 'Srivijaya')], tags=[SEA, ID],
       date_note='7—13世纪，约650—1377年间兴衰；本图取约600—1300年作示意。')
    ev('majapahit-founded', '满者伯夷王国建立', 'politics', '满者伯夷（今印度尼西亚）', 112.38, -7.55, 1293,
       summary='满者伯夷（Majapahit）在爪哇东部建立，14世纪在哈奄·武禄王时期扩张，控制爪哇、苏门答腊、巴厘等地，成为东南亚海岛地区的重要帝国。其印度教—佛教文化、贸易网络和行政体系影响至今。',
       sources=[('britannica_indonesia', 'Majapahit empire')], tags=[SEA, ID])
    ev('batavia-chinese-massacre', '巴达维亚屠杀华人', 'war', '巴达维亚（今印度尼西亚雅加达）', 106.85, -6.21, 1740,
       summary='荷兰东印度公司因担心华人人口增长与所谓“叛乱”，在巴达维亚（今雅加达）对华人进行大规模屠杀，数千至上万华人遇害。此后荷属东印度各地华人社区长期受到限制与歧视。',
       sources=[('britannica_indonesia', 'Chinese in the Dutch East Indies')], tags=[SEA, CN, ID])
    ev('indonesia-independence-1945', '印度尼西亚宣布独立', 'politics', '雅加达（今印度尼西亚）', 106.85, -6.21, 1945, 8, 17, precision='day',
       summary='日本投降后，苏加诺与哈达在雅加达宣读《独立宣言》，宣布印度尼西亚独立。荷兰拒绝承认，随后爆发独立战争；1949年荷兰被迫承认印度尼西亚主权。',
       sources=[('britannica_indonesia', 'Indonesian independence')], tags=[SEA, ID])
    ev('dutch-recognition-1949', '荷兰承认印度尼西亚主权', 'politics', '雅加达（今印度尼西亚）', 106.85, -6.21, 1949, 12, 27, precision='day',
       summary='经过独立战争与海牙圆桌会议，荷兰于1949年12月27日正式将主权移交给印度尼西亚联邦，印度尼西亚获得国际承认。西新几内亚（今巴布亚）仍在荷兰控制下，至1962—1963年才转入印度尼西亚。',
       sources=[('britannica_indonesia', 'Dutch recognition and Indonesian sovereignty')], tags=[SEA, ID], loc_note='主权移交在海牙完成；本点标在雅加达。')

    # ---------------- 文莱 ----------------
    ev('brunei-ming-visit', '渤泥国王麻那惹加那访问明朝', 'politics', '斯里巴加湾（今文莱）', 114.94, 4.89, 1408,
       summary='永乐六年（1408），渤泥国王麻那惹加那偕王后、弟妹、子女及陪臣一百五十余人来明朝访问，受到明成祖礼遇；国王后在南京病逝，葬于南京。明朝与渤泥的朝贡关系是中文文献中记载的早期中国—文莱交往。',
       sources=[('mingshi', '《渤泥传》'), ('britannica_brunei', 'Brunei and Ming China')], tags=[SEA, CN, BN], loc_note='渤泥国王率团访问明朝；本点在渤泥都城。')
    ev('brunei-british-protectorate', '文莱成为英国保护国', 'politics', '斯里巴加湾（今文莱）', 114.94, 4.89, 1888,
       summary='英国与文莱签订保护条约，文莱成为英国保护国，外交与防务由英国控制。文莱在二战后继续为英国保护国，1984年才获得完全独立；1984年不在本图主时间轴内。',
       sources=[('britannica_brunei', 'British protectorate of Brunei')], tags=[SEA, BN])

    # ---------------- 东帝汶 ----------------
    ev('portuguese-timor', '葡萄牙在帝汶建立殖民统治', 'politics', '帝力（今东帝汶）', 125.57, -8.56, 1702,
       summary='葡萄牙在帝汶岛建立殖民据点，帝汶逐渐成为葡萄牙在东南亚的殖民领地，以檀香木贸易闻名。帝汶岛西部后来为荷兰控制，东部保留葡萄牙统治，形成现代东帝汶的殖民边界基础。',
       sources=[('britannica_timor_leste', 'Portuguese Timor')], tags=[SEA, TL])
    ev('japanese-occupation-timor', '日本占领帝汶', 'war', '帝力（今东帝汶）', 125.57, -8.56, 1942,
       summary='太平洋战争爆发后，日本军队于1942年占领葡属帝汶，澳大利亚与荷兰军队曾在岛上进行游击抵抗。日本占领持续至1945年；战后东帝汶恢复葡萄牙统治，1975年宣布独立，2002年成为独立国家。',
       sources=[('britannica_timor_leste', 'Japanese occupation of Timor')], tags=[SEA, TL])

    return None


# 既有日本侵略东南亚条目补入“东南亚”及国别标签；既有郑和条目补入
# “中国—东南亚”。这些标签只改变筛选归属，不新增事件。
JAPAN_SEA_COUNTRIES = {
    'japan-indochina-1940': ['越南', '老挝', '柬埔寨'],
    'japan-thailand-1941': ['泰国'],
    'malaya-campaign': ['马来西亚'],
    'fall-singapore': ['新加坡'],
    'sook-ching': ['新加坡'],
    'philippines-campaign': ['菲律宾'],
    'bataan-death-march': ['菲律宾'],
    'dutch-east-indies-campaign': ['印度尼西亚'],
    'burma-campaign': ['缅甸'],
    'burma-railway': ['泰国', '缅甸'],
}


def add_once(tags, value):
    if value not in tags:
        tags.append(value)


def apply_southeast_tags(events):
    for e in events:
        eid = e['id']
        tags = e['tags']
        if '日本侵略东南亚' in tags:
            add_once(tags, '东南亚')
            for country in JAPAN_SEA_COUNTRIES.get(eid, []):
                add_once(tags, country)
        if eid in ('zhenghe', 'zhenghe-end-1433'):
            add_once(tags, '东南亚')
            add_once(tags, '中国—东南亚')
    return None

# -*- coding: utf-8 -*-
"""Ming dynasty events: broad coverage, with a focus on 1587 and after.

All entries are anchored to the regnal year used by the source. Traditional
dates are kept in originalDate; month/day values are not fabricated by
converting lunar dates to the Gregorian calendar. Sources are cited at the
level of the Ming History (明史) chapter or Qing History Draft (清史稿)
chapter; the Qi Jiguang death month is additionally checked against the
Shandong local-history archive.
"""

PLACES = {
    '南京': ('南京（今江苏南京）', 118.80, 32.06),
    '北京': ('北京（今北京）', 116.40, 39.90),
    '北平': ('北平（今北京）', 116.40, 39.90),
    '斡难河': ('斡难河（今蒙古国东北部）', 112.0, 48.5),
    '乐安': ('乐安（今山东惠民）', 117.51, 37.49),
    '应州': ('应州（今山西应县）', 113.19, 39.55),
    '南昌': ('南昌（今江西南昌）', 115.85, 28.68),
    '江陵': ('江陵（今湖北荆州）', 112.24, 30.33),
    '登州': ('登州（今山东蓬莱）', 120.75, 37.81),
    '赫图阿拉': ('赫图阿拉（今辽宁新宾）', 125.03, 41.73),
    '开封': ('开封（今河南开封）', 114.31, 34.80),
    '郧阳': ('郧阳（今湖北十堰）', 110.82, 32.83),
    '洮州': ('洮州（今甘肃临潭）', 103.35, 34.69),
    '永昌': ('永昌（今云南保山）', 99.16, 25.11),
    '宁夏镇': ('宁夏镇（今宁夏银川）', 106.23, 38.49),
    '王京': ('王京（今韩国首尔）', 126.98, 37.56),
    '平壤': ('平壤（今朝鲜平壤）', 125.75, 39.03),
    '碧蹄馆': ('碧蹄馆（今韩国高阳）', 126.84, 37.66),
    '南原': ('南原（今韩国南原）', 127.33, 35.42),
    '日本伏见': ('伏见（今日本京都）', 135.76, 34.94),
    '露梁': ('露梁（今韩国南海岛附近）', 127.87, 34.85),
    '播州': ('播州（今贵州遵义）', 106.93, 27.73),
    '海龙囤': ('海龙囤（今贵州遵义北）', 106.82, 27.75),
    '抚顺': ('抚顺（今辽宁抚顺）', 123.95, 41.86),
    '清河堡': ('清河堡（今辽宁本溪东北）', 124.30, 41.30),
    '开原': ('开原（今辽宁开原）', 124.03, 42.55),
    '辽阳': ('辽阳（今辽宁辽阳）', 123.17, 41.27),
    '广宁': ('广宁（今辽宁北镇）', 121.80, 41.60),
    '宁远': ('宁远（今辽宁兴城）', 120.72, 40.61),
    '沈阳': ('沈阳（今辽宁沈阳）', 123.43, 41.80),
    '锦州': ('锦州（今辽宁锦州）', 121.13, 41.10),
    '松山': ('松山（今辽宁锦州南）', 121.16, 41.02),
    '济南': ('济南（今山东济南）', 117.00, 36.67),
    '巨鹿': ('巨鹿（今河北巨鹿）', 115.04, 37.22),
    '荥阳': ('荥阳（今河南荥阳）', 113.38, 34.79),
    '白水': ('白水（今陕西白水）', 109.59, 35.18),
    '周至': ('周至（今陕西周至）', 108.22, 34.16),
    '洛阳': ('洛阳（今河南洛阳）', 112.45, 34.62),
    '襄阳': ('襄阳（今湖北襄阳）', 112.14, 32.01),
    '潼关': ('潼关（今陕西潼关）', 110.25, 34.55),
    '西安': ('西安（今陕西西安）', 108.94, 34.34),
    '成都': ('成都（今四川成都）', 104.07, 30.66),
    '阜城': ('阜城（今河北阜城）', 116.18, 37.86),
    '吴桥': ('吴桥（今河北吴桥）', 116.90, 37.65),
    '重庆': ('重庆（今重庆）', 106.55, 29.56),
    '郓城': ('郓城（今山东郓城）', 115.94, 35.60),
    '凤阳': ('凤阳（今安徽凤阳）', 117.56, 32.87),
}


def add_all(ev):
    def add(eid, title, cat, place, y, *, original_date, summary, sources, tags,
            date_note='', loc_note='', featured=False, historiography='', approx=False):
        if isinstance(place, str):
            display, lon, lat = PLACES[place]
        else:
            display, lon, lat = place
        ev(eid, title, cat, display, lon, lat, y, precision='year', approx=approx,
           summary=summary, sources=sources, tags=tags, loc_note=loc_note,
           date_note=date_note, featured=featured, original_date=original_date,
           historiography=historiography)

    # ---------------- 洪武至隆庆 ----------------
    add('ming-huweiyong', '胡惟庸案与废除丞相', 'politics', '南京', 1380,
        original_date='洪武十三年正月',
        summary='明太祖以谋反罪诛杀丞相胡惟庸及其党羽，随后罢中书省、废丞相，六部直接向皇帝负责。秦汉以来的丞相制度从此废除，皇权进一步集中。',
        sources=[('mingshi', '卷2《太祖本纪二》')], tags=['明', '洪武'], featured=True)
    add('ming-jianwen-accession', '太祖崩，建文帝即位', 'politics', '南京', 1398,
        original_date='洪武三十一年闰五月',
        summary='明太祖朱元璋病逝，皇太孙朱允炆即位，改元建文。建文帝与齐泰、黄子澄等谋削藩，与诸王矛盾激化。',
        sources=[('mingshi', '卷3《太祖本纪三》'), ('mingshi', '卷4《恭闵帝本纪》')], tags=['明', '建文'])
    add('ming-jingnan', '靖难之役爆发', 'war', '北平', 1399,
        original_date='建文元年七月',
        summary='燕王朱棣以诛齐泰、黄子澄为名，在北平起兵，史称“靖难之役”。战争持续四年，燕军最终南下攻入南京。',
        sources=[('mingshi', '卷4《恭闵帝本纪》'), ('mingshi', '卷5《成祖本纪一》')], tags=['明', '建文', '靖难'], featured=True)
    add('ming-yongle-accession', '燕王入南京，成祖即位', 'politics', '南京', 1402,
        original_date='建文四年六月',
        summary='燕军渡江攻入南京，建文帝下落不明；燕王朱棣即皇帝位，是为明成祖，废建文年号，次年改元永乐。',
        sources=[('mingshi', '卷5《成祖本纪一》')], tags=['明', '永乐'])
    add('ming-yongle-north', '成祖首次北征漠北', 'war', '斡难河', 1410,
        original_date='永乐八年五月',
        summary='明成祖亲征蒙古鞑靼部，在斡难河大败本雅失里，又败阿鲁台，随后班师；此后成祖多次北征。',
        sources=[('mingshi', '卷6《成祖本纪二》')], tags=['明', '永乐', '蒙古'], loc_note='斡难河为行军决战区域，本点为示意。')
    add('ming-renzong-accession', '成祖崩，仁宗即位', 'politics', '北京', 1424,
        original_date='永乐二十二年七月至八月',
        summary='明成祖在北征回师途中崩于榆木川，太子朱高炽即位，是为仁宗，次年改元洪熙。仁宗即位后罢西洋宝船、停云南交阯采办，并释放因言事被囚官员。',
        sources=[('mingshi', '卷7《成祖本纪三》'), ('mingshi', '卷8《仁宗本纪》')], tags=['明', '洪熙'])
    add('ming-hanwang-rebellion', '汉王朱高煦叛乱，宣宗亲征平定', 'war', '乐安', 1426,
        original_date='宣德元年八月',
        summary='汉王朱高煦在乐安起兵反叛，宣宗亲征，围城后高煦出降，叛乱迅速平定；高煦被废为庶人。',
        sources=[('mingshi', '卷9《宣宗本纪》')], tags=['明', '宣德'])
    add('ming-yingzong-accession', '宣宗崩，英宗即位', 'politics', '北京', 1435,
        original_date='宣德十年正月',
        summary='明宣宗崩，太子朱祁镇即位，是为英宗，年号正统。太皇太后张氏与杨士奇、杨荣、杨溥等辅政，王振逐渐被信用。',
        sources=[('mingshi', '卷9《宣宗本纪》'), ('mingshi', '卷10《英宗前纪》')], tags=['明', '正统'])
    add('ming-beijing-defense', '北京保卫战，景帝即位', 'war', '北京', 1449,
        original_date='正统十四年八月至九月',
        summary='土木堡败后，瓦剌也先挟英宗南侵，兵临北京。兵部侍郎于谦力主坚守，拥立郕王朱祁钰为帝，主持北京城下防御并击退瓦剌。',
        sources=[('mingshi', '卷10《英宗前纪》'), ('mingshi', '卷11《景帝本纪》'), ('mingshi', '卷170《于谦传》')],
        tags=['明', '土木堡', '瓦剌'], featured=True)
    add('ming-duomen', '夺门之变，英宗复辟', 'politics', '北京', 1457,
        original_date='天顺元年正月',
        summary='石亨、徐有贞、曹吉祥等乘景帝病重，迎太上皇英宗复位，改元天顺；于谦、王文等被捕杀，景帝被废。',
        sources=[('mingshi', '卷12《英宗后纪》'), ('mingshi', '卷170《于谦传》')], tags=['明', '天顺'])
    add('ming-xichang', '明廷设西厂，汪直提督', 'politics', '北京', 1477,
        original_date='成化十三年正月',
        summary='明宪宗增设西厂，由太监汪直提督，侦缉官民，权势超过锦衣卫与东厂；数月后因群臣反对暂罢，随即复设。',
        sources=[('mingshi', '卷14《宪宗本纪二》'), ('mingshi', '卷304《宦官一·汪直》')], tags=['明', '成化', '宦官'])
    add('ming-hongzhi-accession', '宪宗崩，孝宗即位', 'politics', '北京', 1487,
        original_date='成化二十三年九月',
        summary='明宪宗崩，太子朱祐樘即位，是为孝宗，次年改元弘治。孝宗斥逐成化朝佞幸，任用贤臣，后世称“弘治中兴”。',
        sources=[('mingshi', '卷15《孝宗本纪》')], tags=['明', '弘治'])
    add('ming-zhengde-accession', '孝宗崩，武宗即位', 'politics', '北京', 1505,
        original_date='弘治十八年五月',
        summary='明孝宗崩，太子朱厚照即位，是为武宗，次年改元正德。其后宠信刘瑾等宦官，朝政渐乱。',
        sources=[('mingshi', '卷16《武宗本纪》')], tags=['明', '正德'])
    add('ming-liujin', '刘瑾伏诛', 'politics', '北京', 1510,
        original_date='正德五年八月',
        summary='权宦刘瑾以谋反下狱，旋即被杀；其党羽被清洗。明廷恢复正德二年以来所更改的部分政令，但宦官与厂卫的权势并未根本改变。',
        sources=[('mingshi', '卷16《武宗本纪》'), ('mingshi', '卷304《宦官一·刘瑾》')], tags=['明', '正德', '宦官'])
    add('ming-yingzhou', '应州之战', 'war', '应州', 1517,
        original_date='正德十二年十月',
        summary='蒙古小王子部入犯阳和、应州，武宗自称总督军务威武大将军，亲督诸军与战五日，蒙古军引去。',
        sources=[('mingshi', '卷16《武宗本纪》')], tags=['明', '正德', '蒙古'])
    add('ming-ningwang', '宁王之乱，王守仁平叛', 'war', '南昌', 1519,
        original_date='正德十四年六月至七月',
        summary='宁王朱宸濠在南昌起兵，顺江东下；南赣巡抚王守仁集兵攻南昌，在樵舍大败叛军，擒获宸濠。',
        sources=[('mingshi', '卷16《武宗本纪》'), ('mingshi', '卷195《王守仁传》')], tags=['明', '正德', '宁王之乱'])
    add('ming-shizong-accession', '武宗崩，世宗即位', 'politics', '北京', 1521,
        original_date='正德十六年四月',
        summary='明武宗无子而崩，内阁与皇太后迎兴献王长子朱厚熜入京继位，是为世宗，次年改元嘉靖。',
        sources=[('mingshi', '卷17《世宗本纪一》')], tags=['明', '嘉靖'])
    add('ming-daliyi', '大礼议激化，左顺门事件', 'politics', '北京', 1524,
        original_date='嘉靖三年七月',
        summary='世宗欲尊生父兴献王为皇考，群臣反对。七月，群臣伏阙固争，世宗命锦衣卫逮捕，一百三十四人下狱，十六人死于杖下；另有官员被廷杖、谪戍。',
        sources=[('mingshi', '卷17《世宗本纪一》')], tags=['明', '嘉靖', '大礼议'])
    add('ming-gengxu', '庚戌之变', 'war', '北京', 1550,
        original_date='嘉靖二十九年八月',
        summary='俺答汗率蒙古军自古北口入塞，掠通州、京师近郊，京城戒严；明廷急调援兵，俺答饱掠后北去。',
        sources=[('mingshi', '卷18《世宗本纪二》')], tags=['明', '嘉靖', '蒙古'])
    add('ming-wanli-accession', '穆宗崩，万历帝即位', 'politics', '北京', 1572,
        original_date='隆庆六年六月',
        summary='明穆宗崩，皇太子朱翊钧即位，是为神宗，次年改元万历。张居正与司礼监太监冯保逐渐掌握朝政。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历'])
    add('ming-zhang-juzheng-death', '首辅张居正卒', 'politics', '北京', 1582,
        original_date='万历十年六月',
        summary='内阁首辅张居正病逝。他在万历初年推行考成法、清丈田亩与一条鞭法，整饬边防，使明朝财政有所改善；卒后被追夺官阶、籍没家产。',
        sources=[('mingshi', '卷20《神宗本纪一》'), ('mingshi', '卷213《张居正传》')], tags=['明', '万历', '张居正'])
    add('ming-nurhaci-rise', '努尔哈赤起兵', 'war', '赫图阿拉', 1583,
        original_date='万历十一年五月',
        summary='建州女真首领努尔哈赤以父祖遗甲起兵，攻打尼堪外兰，克图伦城，开始统一建州女真各部的进程。',
        sources=[('mingshi', '卷20《神宗本纪一》'), ('qingshigao', '卷1《太祖本纪》')], tags=['明', '万历', '建州女真'],
        loc_note='起兵后克图伦城；以赫图阿拉（后金都城）示意。')
    add('ming-zhang-juzheng-confiscation', '籍没张居正家', 'politics', '江陵', 1584,
        original_date='万历十二年四月',
        summary='明廷以张居正生前专权、贪墨等罪，籍没其家，家属流放；其部分改革措施随后被废止。',
        sources=[('mingshi', '卷20《神宗本纪一》'), ('mingshi', '卷213《张居正传》')], tags=['明', '万历', '张居正'])

    add('ming-hai-rui-death', '海瑞卒于南京', 'politics', '南京', 1587,
        original_date='万历十五年',
        summary='南京右都御史海瑞卒于官，遗物简陋，同僚醵金敛葬；南京百姓罢市，白衣冠送丧者夹岸。他以清直著称，曾疏谏嘉靖帝，并在地方推行清丈与一条鞭法。',
        sources=[('mingshi', '卷226《海瑞传》')], tags=['明', '万历', '海瑞'], featured=True)
    add('ming-qi-jiguang-death', '戚继光卒于登州', 'war', '登州', 1587,
        original_date='万历十五年十二月',
        summary='抗倭名将戚继光晚年被劾罢归登州，万历十五年十二月病卒。他曾在浙东、福建平定倭患，后镇守蓟门十六年，著有《纪效新书》《练兵实纪》。',
        sources=[('mingshi', '卷212《戚继光传》'), ('qijiguang_shandong', '第二辑《最后岁月》，引《戚少保年谱耆编》卷十二')],
        tags=['明', '万历', '戚继光'], featured=True,
        date_note='万历十五年十二月，公历已入1588年1月；具体卒日有异说，本页仅作年轴定位。',
        historiography='《明史》本传未载具体卒日；《戚少保年谱耆编》与《孟诸戚公墓志铭》记其卒于腊日，日期有腊月初八、十二月二十日等说。')
    add('ming-wanli15-disasters', '万历十五年京师疫、北方旱荒', 'disaster', '北京', 1587,
        original_date='万历十五年四月至七月',
        summary='四月京师旱、大疫；七月江北蝗，江南大水，山西、陕西、河南、山东大旱，并河决开封。八月，明廷以灾情频仍，敕抚按官惩贪、理冤狱、蠲租振恤。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '灾荒'])
    add('ming-wanli15-kaifeng-flood', '黄河决开封', 'river', '开封', 1587,
        original_date='万历十五年七月',
        summary='万历十五年七月，黄河在开封决口；明廷对受灾州县蠲租振恤。本图黄河河道为示意线。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '黄河'], loc_note='黄河下游故道为示意，具体决口位置待考。')
    add('ming-wanli15-yunyang-mutiny', '郧阳兵变', 'war', '郧阳', 1587,
        original_date='万历十五年十一月',
        summary='郧阳兵噪，巡抚都御史李材被罢。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '兵变'])
    add('ming-wanli-shrink-court', '万历帝临御渐简', 'politics', '北京', 1589,
        original_date='万历十七年三月',
        summary='万历十七年三月，免升授官面谢，此后临御渐简。神宗长期深居宫中，章奏留中，朝臣难以面奏政事。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '怠政'], featured=True)
    add('ming-taohe-campaign', '洮河之役：明军抵御火落赤', 'war', '洮州', 1590,
        original_date='万历十八年六月至七月',
        summary='青海蒙古部长火落赤犯旧洮州，副总兵李联芳败没；七月再犯河州、临洮，总兵官刘承嗣败绩。明廷命郑雒经略陕西四镇及山西、宣、大边务，并遣廷臣阅边。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '蒙古'])
    add('ming-shen-shixing-retires', '首辅申时行致仕', 'politics', '北京', 1591,
        original_date='万历十九年九月',
        summary='内阁首辅申时行致仕；赵志皋、张位入阁。此前言官与阁臣围绕国本、边事等屡有争论。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '内阁'])
    add('ming-burma-incursion', '缅甸入寇云南永昌、腾越', 'war', '永昌', 1591,
        original_date='万历十九年正月',
        summary='缅甸军入寇永昌、腾越，云南驻军防御。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '缅甸'])
    add('ming-ningxia-campaign', '宁夏之役：哱拜据城反明', 'war', '宁夏镇', 1592,
        original_date='万历二十年三月至九月',
        summary='宁夏致仕副总兵哱拜杀巡抚党馨、副使石继芳，据城反；明廷调李如松、叶梦熊等征讨，九月平定。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '宁夏之役'])
    add('ming-imjin-war-start', '日军侵朝，明朝决意援朝', 'war', '王京', 1592,
        original_date='万历二十年五月',
        summary='丰臣秀吉命日军侵朝，攻陷王京，朝鲜国王李昖北奔义州并求援；明廷以朝鲜为藩篱，决定出兵援朝。',
        sources=[('mingshi', '卷20《神宗本纪一》'), ('mingshi', '卷320《朝鲜传》'), ('mingshi', '卷322《日本传》')],
        tags=['明', '万历', '朝鲜', '日本'], featured=True)
    add('ming-imjin-pyeongyang-defeat', '祖承训援朝败于平壤', 'war', '平壤', 1592,
        original_date='万历二十年七月',
        summary='副总兵祖承训率明军援朝，与日军战于平壤，败绩，仅以身免；明廷改以宋应昌经略、李如松提督东征。',
        sources=[('mingshi', '卷20《神宗本纪一》'), ('mingshi', '卷322《日本传》')], tags=['明', '万历', '朝鲜'])
    add('ming-pyeongyang-victory', '平壤大捷', 'war', '平壤', 1593,
        original_date='万历二十一年正月',
        summary='李如松率明军攻平壤，大败日军，收复黄海、平安、京畿、江原四道；小西行长退守龙山，加藤清正等退还王京。',
        sources=[('mingshi', '卷20《神宗本纪一》'), ('mingshi', '卷320《朝鲜传》')], tags=['明', '万历', '朝鲜'], featured=True)
    add('ming-bicheon-battle', '碧蹄馆之战', 'war', '碧蹄馆', 1593,
        original_date='万历二十一年正月',
        summary='李如松乘胜进攻王京，轻骑至碧蹄馆遇日军，败绩，退驻开城；此后明朝与日本转入长期议和。',
        sources=[('mingshi', '卷20《神宗本纪一》'), ('mingshi', '卷320《朝鲜传》')], tags=['明', '万历', '朝鲜'])
    add('ming-imjin-armistice', '明日开始议和', 'politics', '王京', 1593,
        original_date='万历二十一年六月',
        summary='日军使小西飞请款，明廷封贡议和之议起；此后双方经过多年交涉，战事暂告缓和。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '朝鲜'])
    add('ming-mining-tax-start', '明廷始遣中官开矿、榷税', 'economy', '北京', 1596,
        original_date='万历二十四年七月',
        summary='神宗遣中官在畿内开矿，随后推行河南、山东、山西、浙江、陕西等地；又于通州榷税，各省渐设税使。群臣屡谏不听，矿税成为晚明社会矛盾的重要来源。',
        sources=[('mingshi', '卷20《神宗本纪一》')], tags=['明', '万历', '矿税'], featured=True)
    add('ming-imjin-second-invasion', '日军再侵朝鲜，明廷复议征倭', 'war', '南原', 1597,
        original_date='万历二十五年正月',
        summary='朝鲜再请援，明廷复议征倭，以麻贵为备倭总兵官，邢玠总督军务；日军攻破南原，进逼王京。',
        sources=[('mingshi', '卷21《神宗本纪二》'), ('mingshi', '卷320《朝鲜传》')], tags=['明', '万历', '朝鲜'])
    add('ming-bozhou-rebellion', '播州杨应龙起兵', 'war', '播州', 1597,
        original_date='万历二十五年七月',
        summary='播州宣慰使杨应龙起兵，掠合江、綦江；明廷与播州土司的矛盾进一步激化。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历', '播州'])
    add('ming-hideyoshi-death', '丰臣秀吉死，日军撤离朝鲜', 'war', '日本伏见', 1598,
        original_date='万历二十六年七月',
        summary='福建都御史金学曾报丰臣秀吉于七月九日死亡，侵朝日军均有归志；不久日军开始从朝鲜撤退。',
        sources=[('mingshi', '卷320《朝鲜传》')], tags=['明', '万历', '朝鲜', '日本'],
        loc_note='丰臣秀吉死于伏见，本点为示意。')
    add('ming-noryang-battle', '露梁海战，朝鲜之役结束', 'war', '露梁', 1598,
        original_date='万历二十六年十一月',
        summary='陈璘等率明军水师在露梁海域邀击救援日军，日军败退；十一月，清正先走，诸倭扬帆尽归，朝鲜之役结束。',
        sources=[('mingshi', '卷21《神宗本纪二》'), ('mingshi', '卷320《朝鲜传》')], tags=['明', '万历', '朝鲜', '日本'])

    add('ming-bozhou-campaign', '明廷发兵征播州', 'war', '播州', 1599,
        original_date='万历二十七年三月',
        summary='李化龙总督川、湖、贵州军务，分路进讨杨应龙；杨应龙同年攻陷綦江，明廷加征四川、湖广田赋。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历', '播州'])
    add('ming-bozhou-pacified', '海龙囤破，播州平', 'war', '海龙囤', 1600,
        original_date='万历二十八年六月',
        summary='李化龙分八路进兵，攻克海龙囤，杨应龙自缢，播州之役结束；明廷以播州平告天下。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历', '播州'])
    add('ming-crown-prince', '立朱常洛为皇太子', 'politics', '北京', 1601,
        original_date='万历二十九年十月',
        summary='神宗立皇长子朱常洛为皇太子，封子朱常洵为福王、朱常浩为瑞王、朱常润为惠王、朱常瀛为桂王。持续多年的国本之争暂告段落。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历', '国本之争'], featured=True)
    add('ming-ricci-beijing', '利玛窦入京师', 'culture', '北京', 1601,
        original_date='万历二十九年',
        summary='意大利耶稣会士利玛窦抵达北京，进献方物；神宗嘉其远来，赐馆舍廪饩，利玛窦遂留居北京，士大夫多与交往。此前他在广东、南京等地活动。',
        sources=[('mingshi', '卷326《外国七·意大里亚》')], tags=['明', '万历', '中外交流'])
    add('ming-yaoshu-case', '妖书案起', 'politics', '北京', 1603,
        original_date='万历三十一年十一月',
        summary='京师发现匿名“妖书”，指神宗欲更易太子、斥责郑贵妃；神宗震怒，命五城大索，株连甚众。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历', '党争'])
    add('ming-ricci-death', '利玛窦卒于北京', 'culture', '北京', 1610,
        original_date='万历三十八年四月',
        summary='利玛窦卒于北京，明廷赐葬西郊。其来华传教与西学东渐对晚明士大夫产生重要影响。',
        sources=[('mingshi', '卷326《外国七·意大里亚》')], tags=['明', '万历', '中外交流'])
    add('ming-tingji-case', '梃击案', 'politics', '北京', 1615,
        original_date='万历四十三年五月',
        summary='蓟州男子张差持梃闯入慈庆宫，击伤守门内侍，下狱；刑部提牢主事王之寀审讯，案件牵涉郑贵妃、福王，成为晚明“梃击案”。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历', '梃击案'])
    add('ming-later-jin-founded', '努尔哈赤建后金', 'politics', '赫图阿拉', 1616,
        original_date='天命元年正月',
        summary='努尔哈赤在赫图阿拉即汗位，建元天命，国号金，史称后金；他此前已统一建州女真，并开始向海西、东海诸部扩张。',
        sources=[('qingshigao', '卷1《太祖本纪》')], tags=['明', '万历', '后金'], featured=True)
    add('ming-fushun-battle', '后金攻陷抚顺', 'war', '抚顺', 1618,
        original_date='万历四十六年四月',
        summary='努尔哈赤以“七大恨”誓师伐明，率军攻破抚顺，明游击李永芳降；总兵张承胤率援军追击，败死。明廷起用杨镐经略辽东。',
        sources=[('mingshi', '卷21《神宗本纪二》'), ('qingshigao', '卷1《太祖本纪》')], tags=['明', '万历', '后金'])
    add('ming-qinghe-battle', '后金攻破清河堡', 'war', '清河堡', 1618,
        original_date='万历四十六年七月',
        summary='后金军入鸦鹘关，攻破清河堡，明守将邹储贤等战死；辽东防线进一步动摇。',
        sources=[('mingshi', '卷21《神宗本纪二》'), ('qingshigao', '卷1《太祖本纪》')], tags=['明', '万历', '后金'])
    add('ming-liaoxiang-levy', '明廷加派辽饷', 'economy', '北京', 1618,
        original_date='万历四十六年九月',
        summary='因辽东用兵，明廷加派天下田赋，后世称“辽饷”；此后又有剿饷、练饷，合称“三饷”，成为明末财政苛重的重要因素。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历', '辽饷'])
    add('ming-kaiyuan-fall', '后金攻陷开原', 'war', '开原', 1619,
        original_date='万历四十七年六月',
        summary='后金军攻克开原，总兵马林败没；辽东重镇继续失陷。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历', '后金'])
    add('ming-xiong-tingbi-command', '熊廷弼经略辽东', 'politics', '辽阳', 1619,
        original_date='万历四十七年六月',
        summary='杨镐丧师后，明廷以熊廷弼为兵部右侍郎兼右佥都御史，经略辽东，整饬防务；未几开原、铁岭相继失陷。',
        sources=[('mingshi', '卷21《神宗本纪二》'), ('mingshi', '卷259《熊廷弼传》')], tags=['明', '万历', '辽东'])
    add('ming-wanli-death', '万历帝崩', 'politics', '北京', 1620,
        original_date='万历四十八年七月',
        summary='明神宗朱翊钧病逝，在位四十八年，葬定陵；遗诏罢矿税、织造等项。',
        sources=[('mingshi', '卷21《神宗本纪二》')], tags=['明', '万历'])
    add('ming-guangzong-accession', '光宗即位，改元泰昌', 'politics', '北京', 1620,
        original_date='万历四十八年八月',
        summary='皇太子朱常洛即位，是为光宗，以次年改元泰昌；他即位后发帑金犒边、罢矿税、起用建言废斥诸臣。',
        sources=[('mingshi', '卷21《神宗本纪二》附《光宗》')], tags=['明', '泰昌'])
    add('ming-red-pill', '红丸案：光宗崩', 'politics', '北京', 1620,
        original_date='泰昌元年九月',
        summary='光宗患病，鸿胪寺官李可灼进红丸；服后驾崩。首辅方从哲等受到追论，红丸案与梃击、移宫并称晚明“三案”。',
        sources=[('mingshi', '卷21《神宗本纪二》附《光宗》')], tags=['明', '泰昌', '红丸案'])
    add('ming-move-palace', '移宫案', 'politics', '北京', 1620,
        original_date='泰昌元年九月',
        summary='光宗崩后，李选侍据乾清宫，挟皇长子。杨涟、左光斗等坚决要求移宫，李选侍遂移居哕鸾宫，皇长子得以即位。',
        sources=[('mingshi', '卷22《熹宗本纪》'), ('mingshi', '卷244《杨涟传》')], tags=['明', '泰昌', '移宫案'])
    add('ming-tianqi-accession', '熹宗即位', 'politics', '北京', 1620,
        original_date='泰昌元年九月',
        summary='皇长子朱由校即位，是为熹宗，次年改元天启；封乳母客氏为奉圣夫人，魏忠贤逐渐专权。',
        sources=[('mingshi', '卷22《熹宗本纪》')], tags=['明', '天启'])
    add('ming-liaoshen-fall', '后金攻陷沈阳、辽阳', 'war', '辽阳', 1621,
        original_date='天启元年三月',
        summary='后金军攻陷沈阳、辽阳，明经略袁应泰自焚死，总兵贺世贤等战死；辽东大部分失陷，京师戒严。',
        sources=[('mingshi', '卷22《熹宗本纪》'), ('qingshigao', '卷1《太祖本纪》')], tags=['明', '天启', '后金'])
    add('ming-she-chongming-rebellion', '奢崇明起兵，四川大乱', 'war', '重庆', 1621,
        original_date='天启元年九月',
        summary='永宁宣抚使奢崇明起兵，杀巡抚徐可求，据重庆，分兵攻合江、泸州等地；同年十月围成都，明廷以朱燮元巡抚四川，组织防御。',
        sources=[('mingshi', '卷22《熹宗本纪》')], tags=['明', '天启', '奢安之乱'])
    add('ming-guangning-battle', '广宁之战', 'war', '广宁', 1622,
        original_date='天启二年正月',
        summary='后金军攻西平堡，明总兵刘渠、祁秉忠等败死；王化贞弃广宁逃走，熊廷弼退入山海关，辽东防线崩溃。',
        sources=[('mingshi', '卷22《熹宗本纪》'), ('mingshi', '卷259《熊廷弼传》')], tags=['明', '天启', '后金'])
    add('ming-xu-hongru-rebellion', '徐鸿儒起义', 'war', '郓城', 1622,
        original_date='天启二年五月',
        summary='白莲教首领徐鸿儒在山东起兵，连下郓城、邹县、滕县，后被明军镇压。',
        sources=[('mingshi', '卷22《熹宗本纪》')], tags=['明', '天启', '起义'])
    add('ming-wei-zhongxian-dongchang', '魏忠贤总督东厂', 'politics', '北京', 1623,
        original_date='天启三年十二月',
        summary='魏忠贤受命总督东厂，与客氏相结，厂卫侦缉与官员依附进一步扩张。',
        sources=[('mingshi', '卷22《熹宗本纪》')], tags=['明', '天启', '阉党'])
    add('ming-yang-lian-impeachment', '杨涟劾魏忠贤二十四大罪', 'politics', '北京', 1624,
        original_date='天启四年六月',
        summary='左副都御史杨涟上疏，列魏忠贤二十四大罪，请诛之；朝臣相继论列，熹宗不纳，魏忠贤借机清洗东林党人。',
        sources=[('mingshi', '卷22《熹宗本纪》'), ('mingshi', '卷244《杨涟传》')], tags=['明', '天启', '东林党'])
    add('ming-six-gentlemen', '六君子之狱', 'politics', '北京', 1625,
        original_date='天启五年三月',
        summary='魏忠贤借汪文言案逮杨涟、左光斗、魏大中、周朝瑞、袁化中、顾大章，六人下镇抚司狱，相继死狱中。',
        sources=[('mingshi', '卷22《熹宗本纪》'), ('mingshi', '卷244《杨涟传》')], tags=['明', '天启', '东林党'])
    add('ming-ningyuan-battle', '宁远之战', 'war', '宁远', 1626,
        original_date='天启六年正月',
        summary='后金军围宁远，袁崇焕与总兵满桂凭城固守，以西洋火炮击退进攻；后金军解围，努尔哈赤退兵。',
        sources=[('mingshi', '卷22《熹宗本纪》'), ('mingshi', '卷259《袁崇焕传》'), ('qingshigao', '卷1《太祖本纪》')],
        tags=['明', '天启', '后金', '宁远之战'], featured=True)
    add('ming-nurhaci-death', '努尔哈赤卒', 'politics', '沈阳', 1626,
        original_date='天命十一年八月',
        summary='努尔哈赤病逝于返回沈阳途中，年六十八；后金政权由其子皇太极继承。',
        sources=[('qingshigao', '卷1《太祖本纪》')], tags=['明', '天启', '后金'],
        loc_note='努尔哈赤崩于爱鸡堡，本图以沈阳示意。')
    add('ming-hongtaiji-accession', '皇太极即位', 'politics', '沈阳', 1626,
        original_date='天命十一年九月',
        summary='皇太极在沈阳即汗位，改次年为天聪元年；他随后调整对汉、蒙古政策，加强中央集权。',
        sources=[('qingshigao', '卷2《太宗本纪一》')], tags=['明', '天启', '后金'])
    add('ming-xizong-death', '熹宗崩，崇祯帝即位', 'politics', '北京', 1627,
        original_date='天启七年八月',
        summary='明熹宗崩，信王朱由检即位，是为思宗，次年改元崇祯；即位后清除魏忠贤势力。',
        sources=[('mingshi', '卷22《熹宗本纪》'), ('mingshi', '卷23《庄烈帝本纪一》')], tags=['明', '崇祯'])
    add('ming-wei-zhongxian-death', '魏忠贤伏诛', 'politics', '凤阳', 1627,
        original_date='天启七年十一月',
        summary='魏忠贤被安置凤阳，途中自缢；明廷随后清算魏党，罢撤各边镇守内臣。',
        sources=[('mingshi', '卷23《庄烈帝本纪一》')], tags=['明', '崇祯', '魏忠贤'],
        loc_note='《明史》本纪记安置凤阳、途中自缢；本点以凤阳示意。')

    add('ming-shaanxi-uprising', '陕西大饥，农民起义爆发', 'war', '白水', 1628,
        original_date='崇祯元年',
        summary='陕西大饥，延绥缺饷；白水王二、府谷王嘉胤等相继起事，安塞高迎祥等响应。明末农民战争由此展开。',
        sources=[('mingshi', '卷23《庄烈帝本纪一》'), ('mingshi', '卷309《李自成传》')], tags=['明', '崇祯', '民变'])
    add('ming-jisi-crisis', '己巳之变：后金入塞，京师戒严', 'war', '北京', 1629,
        original_date='崇祯二年十月',
        summary='皇太极绕开宁远防线，从大安口入塞，攻遵化、逼北京；袁崇焕、满桂等入援，京师戒严。',
        sources=[('mingshi', '卷23《庄烈帝本纪一》'), ('qingshigao', '卷2《太宗本纪一》')], tags=['明', '崇祯', '后金', '己巳之变'])
    add('ming-yuan-chonghuan-death', '袁崇焕被杀', 'politics', '北京', 1630,
        original_date='崇祯三年八月',
        summary='崇祯帝以谋叛等罪杀袁崇焕；袁崇焕曾在宁远、宁锦等地抵御后金，其死使辽东防务更趋被动。',
        sources=[('mingshi', '卷23《庄烈帝本纪一》'), ('mingshi', '卷259《袁崇焕传》')], tags=['明', '崇祯', '袁崇焕'])
    add('ming-kong-youde-rebellion', '孔有德吴桥兵变', 'war', '吴桥', 1631,
        original_date='崇祯四年闰十一月',
        summary='登州游击孔有德率援辽兵至吴桥，因军饷等问题兵变，连陷陵县、临邑、商河、齐东、新城；次年攻陷登州，围莱州。',
        sources=[('mingshi', '卷23《庄烈帝本纪一》')], tags=['明', '崇祯', '孔有德'])
    add('ming-xu-guangqi-death', '徐光启卒', 'science', '北京', 1633,
        original_date='崇祯六年十月',
        summary='礼部尚书兼东阁大学士徐光启卒。他曾从利玛窦学习天文、历算、火器，主持修历，编撰《崇祯历书》，并讲求屯田、盐策、水利等实务。',
        sources=[('mingshi', '卷251《徐光启传》')], tags=['明', '崇祯', '徐光启'])
    add('ming-xingyang-assembly', '荥阳大会', 'war', '荥阳', 1635,
        original_date='崇祯八年正月',
        summary='高迎祥、张献忠、李自成、罗汝才等十三家七十二营首领大会于荥阳，议定分兵拒敌；此后农民军东下，焚凤阳皇陵。',
        sources=[('mingshi', '卷309《李自成传》')], tags=['明', '崇祯', '民变'])
    add('ming-qing-dynasty', '皇太极称帝，定国号大清', 'politics', '沈阳', 1636,
        original_date='崇德元年四月',
        summary='皇太极在盛京祭告天地，受尊号，改元崇德，定国号为大清；清朝正式建立。',
        sources=[('qingshigao', '卷3《太宗本纪二》')], tags=['明', '崇祯', '清'], featured=True)
    add('ming-li-zicheng-chuangwang', '李自成继任闯王', 'war', '周至', 1636,
        original_date='崇祯九年七月',
        summary='高迎祥被俘后，农民军余部推李自成为闯王；李自成此后成为明末农民军主力。',
        sources=[('mingshi', '卷309《李自成传》')], tags=['明', '崇祯', '李自成'],
        loc_note='高迎祥在周至被俘，余部推李自成为闯王；本点为事件地域示意。')
    add('ming-qing-incursion-1638', '清军入塞，京师戒严', 'war', '北京', 1638,
        original_date='崇祯十一年九月',
        summary='清军从墙子岭入塞，攻陷高阳，致仕大学士孙承宗死之；京师戒严，卢象升等入援。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '清'])
    add('ming-lu-xiangsheng-death', '卢象升战死巨鹿', 'war', '巨鹿', 1638,
        original_date='崇祯十一年十二月',
        summary='宣大总督卢象升率军在巨鹿与清军作战，兵败战死；明廷失去一位重要统帅。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '清'],
        date_note='崇祯十一年十二月，公历已入1639年1月；本图按原书纪年系于1638年。')
    add('ming-jinan-fall', '清军攻陷济南', 'war', '济南', 1639,
        original_date='崇祯十二年正月',
        summary='清军深入山东，攻破济南，德王朱由枢被执，布政使张秉文等死之；清军随后北归。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '清'])
    add('ming-songjin-battle', '松锦之战', 'war', '锦州', 1641,
        original_date='崇祯十四年四月',
        summary='清军围锦州，祖大寿拒守；洪承畴率八镇兵援锦，驻松山；八月援兵战败，吴三桂等自松山遁。锦州之围持续至次年。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》'), ('qingshigao', '卷3《太宗本纪二》')], tags=['明', '崇祯', '清', '松锦之战'])
    add('ming-luoyang-fall', '李自成陷洛阳，杀福王', 'war', '洛阳', 1641,
        original_date='崇祯十四年正月',
        summary='李自成攻破洛阳，杀福王朱常洵及原兵部尚书吕维祺等；明朝宗藩受到沉重打击。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '李自成'], featured=True)
    add('ming-xiangyang-fall', '张献忠陷襄阳', 'war', '襄阳', 1641,
        original_date='崇祯十四年二月',
        summary='张献忠攻破襄阳，杀襄王朱翊铭、贵阳王朱常法等；湖北大震。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '张献忠'])
    add('ming-songshan-fall', '清军克松山，洪承畴降清', 'war', '松山', 1642,
        original_date='崇祯十五年二月',
        summary='清军攻破松山，蓟辽总督洪承畴被俘后降清；巡抚丘民仰、总兵曹变蛟等战死。随后祖大寿以锦州降清。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》'), ('qingshigao', '卷3《太宗本纪二》')], tags=['明', '崇祯', '清', '松锦之战'])
    add('ming-kaifeng-flood', '李自成决河灌开封', 'river', '开封', 1642,
        original_date='崇祯十五年九月',
        summary='李自成围开封，掘黄河灌城；城陷，士民溺死者甚众，开封遭受毁灭性破坏。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '黄河', '李自成'], featured=True)
    add('ming-xiangyang-li', '李自成据襄阳', 'war', '襄阳', 1642,
        original_date='崇祯十五年十二月',
        summary='李自成攻陷襄阳，据之；左良玉南逃，农民军控制河南、湖广大片地区。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '李自成'])
    add('ming-tongguan-fall', '李自成破潼关，孙传庭战死', 'war', '潼关', 1643,
        original_date='崇祯十六年十月',
        summary='李自成攻破潼关，督师孙传庭战死；明军在关中主力覆没，李自成随后连下陕西州县。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '李自成'])
    add('ming-xian-fall', '李自成取西安', 'war', '西安', 1643,
        original_date='崇祯十六年十月',
        summary='李自成攻占西安，秦王朱存枢降；巡抚冯师孔等死。李自成在关中建立政权基础。',
        sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明', '崇祯', '李自成'])
    add('ming-hongtaiji-death', '皇太极崩，福临即位', 'politics', '沈阳', 1643,
        original_date='崇德八年八月',
        summary='清太宗皇太极崩，诸王议立皇太极第九子福临为帝，以济尔哈朗、多尔衮辅政，次年改元顺治。',
        sources=[('qingshigao', '卷4《世祖本纪一》')], tags=['明', '崇祯', '清'])
    add('ming-dashun-founded', '李自成在西安称王，国号大顺', 'politics', '西安', 1644,
        original_date='崇祯十七年正月',
        summary='李自成在西安称王，国号大顺，改元永昌，设置官属；随后率军东进，直指北京。',
        sources=[('mingshi', '卷309《李自成传》')], tags=['明', '崇祯', '李自成'])
    add('ming-zhang-xianzhong-chengdu', '张献忠在成都称大西国王', 'politics', '成都', 1644,
        original_date='崇祯十七年十一月',
        summary='张献忠攻入成都后称大西国王，改元大顺，以成都为西京；其政权控制四川大部分地区。',
        sources=[('mingshi', '卷309《张献忠传》')], tags=['明', '崇祯', '张献忠'])

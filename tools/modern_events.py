# -*- coding: utf-8 -*-
"""Modern Chinese history events, 1840-1949.

The module is focused on foreign invasion and frontier/territorial history,
especially Japan's and Russia's expansion in Taiwan, the Northeast, and the
Russian Far East. Dates are Gregorian. Every entry cites a primary source,
an official history, or a standard scholarly collection.
"""

PLACES = {
    '北京': ('北京（今北京）', 116.40, 39.90),
    '天津': ('天津（今天津）', 117.20, 39.13),
    '大沽口': ('大沽口（今天津）', 117.70, 38.98),
    '塘沽': ('塘沽（今天津）', 117.66, 38.98),
    '广州': ('广州（今广东广州）', 113.26, 23.13),
    '虎门': ('虎门（今广东东莞）', 113.67, 22.82),
    '澳门': ('澳门（今澳门）', 113.54, 22.19),
    '定海': ('定海（今浙江舟山）', 122.20, 30.00),
    '上海': ('上海（今上海）', 121.47, 31.23),
    '南京': ('南京（今江苏南京）', 118.80, 32.06),
    '福州': ('福州（今福建福州）', 119.30, 26.08),
    '台湾': ('台湾（今台湾）', 121.00, 23.70),
    '台北': ('台北（今台湾台北）', 121.56, 25.03),
    '牡丹社': ('牡丹社（今台湾屏东牡丹乡）', 120.78, 22.13),
    '雾社': ('雾社（今台湾南投仁爱乡）', 121.13, 24.02),
    '那霸': ('那霸（今日本冲绳）', 127.68, 26.21),
    '南京': ('南京（今江苏南京）', 118.80, 32.06),
    '青岛': ('青岛（今山东青岛）', 120.38, 36.07),
    '济南': ('济南（今山东济南）', 117.00, 36.67),
    '沈阳': ('沈阳（今辽宁沈阳）', 123.43, 41.80),
    '皇姑屯': ('皇姑屯（今辽宁沈阳）', 123.40, 41.81),
    '长春': ('长春（今吉林长春）', 125.32, 43.82),
    '旅顺': ('旅顺（今辽宁大连）', 121.26, 38.81),
    '大连': ('大连（今辽宁大连）', 121.62, 38.91),
    '威海卫': ('威海卫（今山东威海）', 122.12, 37.50),
    '黄海': ('黄海大东沟海域', 124.00, 39.50),
    '瑷珲': ('瑷珲（今黑龙江黑河）', 127.53, 50.25),
    '海兰泡': ('海兰泡（今俄罗斯布拉戈维申斯克）', 127.54, 50.29),
    '海参崴': ('海参崴（符拉迪沃斯托克，今俄罗斯符拉迪沃斯托克）', 131.89, 43.12),
    '塔城': ('塔城（今新疆塔城）', 82.98, 46.75),
    '伊犁': ('伊犁（今新疆伊宁）', 81.28, 43.92),
    '东京': ('东京（今日本东京）', 139.69, 35.68),
    '莫斯科': ('莫斯科（今俄罗斯莫斯科）', 37.62, 55.75),
    '圣彼得堡': ('圣彼得堡（今俄罗斯圣彼得堡）', 30.36, 59.93),
    '朴茨茅斯': ('朴茨茅斯（今美国新罕布什尔州）', -70.76, 43.07),
    '承德': ('承德（今河北承德）', 117.96, 40.95),
    '喜峰口': ('喜峰口（今河北迁西）', 118.36, 40.17),
    '正太铁路': ('正太铁路沿线（今河北、山西）', 113.65, 38.00),
    '武汉': ('武汉（今湖北武汉）', 114.30, 30.59),
    '台儿庄': ('台儿庄（今山东枣庄）', 117.73, 34.56),
    '重庆': ('重庆（今重庆）', 106.55, 29.56),
    '香港': ('香港（今香港）', 114.17, 22.28),
    '昆明': ('昆明（今云南昆明）', 102.71, 25.04),
    '开罗': ('开罗（今埃及开罗）', 31.24, 30.04),
    '西安': ('西安（今陕西西安）', 108.94, 34.34),
    '东北': ('东北（今辽宁、吉林、黑龙江）', 125.00, 45.00),
    '豫湘桂': ('豫湘桂战场（今河南、湖南、广西）', 112.00, 27.00),
    '中南半岛': ('缅甸、云南交界（中国远征军入缅作战区域）', 98.50, 23.50),
}


def add_all(ev):
    def add(eid, title, cat, place, y, m=None, d=None, *, to=None, precision=None,
            summary, sources, tags=(), loc_note='', date_note='', featured=False,
            approx=False):
        if isinstance(place, str):
            display, lon, lat = PLACES[place]
        else:
            display, lon, lat = place
        if precision is None:
            precision = 'range' if to else ('day' if d else ('month' if m else 'year'))
        ev(eid, title, cat, display, lon, lat, y, m, d, to=to, precision=precision,
           approx=approx, summary=summary, sources=sources, tags=tags,
           loc_note=loc_note, date_note=date_note, featured=featured)

    # ===================== 1840—1860 =====================
    add('dinghai-battle', '英军攻占定海', 'war', '定海', 1840, 7, 5,
        summary='英军舰队北上，攻占浙江定海。定海之战是鸦片战争初期英军在中国沿海的重要军事行动，清廷沿海防务受到震动。',
        sources=[('qingshigao', '《宣宗本纪》'), ('britannica_opiumwars', 'Opium Wars')],
        tags=['近代', '鸦片战争', '英国'])
    add('sanyuanli-resistance', '三元里抗英', 'war', '广州', 1841, 5, 30,
        summary='广州城北三元里等乡民众自发抗击英军，围攻英军营地，展示了广东民众的抵抗力量。',
        sources=[('qingshigao', '《宣宗本纪》'), ('britannica_opiumwars', 'Opium Wars')],
        tags=['近代', '鸦片战争', '英国'])
    add('treaty-bogue', '中英《虎门条约》', 'politics', '虎门', 1843, 10, 8,
        summary='中英签订《五口通商附粘善后条款》（虎门条约），规定领事裁判权、最惠国待遇、租地建屋等特权，进一步扩大英国在条约体系中的利益。',
        sources=[('zhongwai_jiuyuezhang', '《虎门条约》')], tags=['近代', '不平等条约', '英国'])
    add('treaty-wanghia', '中美《望厦条约》', 'politics', '澳门', 1844, 7, 3,
        summary='中美签订《望厦条约》，美国取得领事裁判权、协定关税、军舰进入通商口岸等特权，并扩大了对华贸易与传教权利。',
        sources=[('zhongwai_jiuyuezhang', '《望厦条约》')], tags=['近代', '不平等条约', '美国'])
    add('treaty-huangpu', '中法《黄埔条约》', 'politics', '广州', 1844, 10, 24,
        summary='中法签订《黄埔条约》，法国取得领事裁判权等特权，并规定可在通商口岸建造教堂；此后外国传教士取得在通商口岸传教的权利。',
        sources=[('zhongwai_jiuyuezhang', '《黄埔条约》')], tags=['近代', '不平等条约', '法国'])
    add('arrow-war', '英军炮轰广州，第二次鸦片战争爆发', 'war', '广州', 1856, 10, 23,
        summary='英国以亚罗号事件为借口炮轰广州，随后法国以马神甫事件为借口联合出兵，第二次鸦片战争爆发。',
        sources=[('qingshigao', '《文宗本纪》'), ('britannica_opiumwars', 'Second Opium War')],
        tags=['近代', '第二次鸦片战争', '英国', '法国'])
    add('guangzhou-fall', '英法联军攻陷广州', 'war', '广州', 1857, 12, 29,
        summary='英法联军攻陷广州，俘获两广总督叶名琛；此后联军北上，进逼天津。',
        sources=[('qingshigao', '《文宗本纪》'), ('britannica_opiumwars', 'Second Opium War')],
        tags=['近代', '第二次鸦片战争', '英国', '法国'])
    add('tianjin-treaty', '中英法俄美《天津条约》', 'politics', '天津', 1858, 6, 26,
        summary='第二次鸦片战争期间，清政府先后与俄、美、英、法签订《天津条约》，允许外国公使进驻北京、增开商埠、外国船只航行长江等。',
        sources=[('zhongwai_jiuyuezhang', '《中英天津条约》《中法天津条约》'), ('qingshigao', '《文宗本纪》')],
        tags=['近代', '不平等条约', '第二次鸦片战争'])
    add('aigun-treaty', '中俄《瑷珲条约》', 'politics', '瑷珲', 1858, 5, 28,
        summary='清黑龙江将军奕山与俄国东西伯利亚总督穆拉维约夫签订《瑷珲条约》，将黑龙江以北、外兴安岭以南大片中国领土划归俄国，乌苏里江以东地区规定为“共管”。',
        sources=[('zhongwai_jiuyuezhang', '《中俄瑷珲条约》'), ('cass_haishenwai', '海参崴历史沿革')],
        tags=['近代', '俄国侵华', '不平等条约', '东北', '海参崴'], featured=True)
    add('dagu-battle', '第二次大沽口之战', 'war', '大沽口', 1859, 6, 25,
        summary='英法联军再次进犯大沽口，清军在大沽炮台击退联军。此前清廷在大沽增筑炮台、设置防具。',
        sources=[('qingshigao', '《文宗本纪》'), ('britannica_opiumwars', 'Second Opium War')],
        tags=['近代', '第二次鸦片战争', '英国', '法国'])
    add('beijing-convention-1860', '中英法《北京条约》', 'politics', '北京', 1860, 10, 24,
        summary='英法联军攻入北京后，清政府与英国、法国交换《天津条约》批准书并签订《北京条约》，增开天津为商埠、割九龙司给英国、增加赔款等。',
        sources=[('zhongwai_jiuyuezhang', '《中英北京条约》《中法北京条约》'), ('qingshigao', '《文宗本纪》')],
        tags=['近代', '不平等条约', '第二次鸦片战争', '英国', '法国'])
    add('russia-beijing-convention-1860', '中俄《北京条约》签订，乌苏里江以东归俄', 'politics', '北京', 1860, 11, 14,
        summary='清政府与俄国签订《北京条约》，确认《瑷珲条约》并割让乌苏里江以东包括海参崴在内的大片领土。此后俄国将海参崴改名符拉迪沃斯托克，意为“控制东方”。',
        sources=[('zhongwai_jiuyuezhang', '《中俄北京条约》'), ('cass_haishenwai', '海参崴历史沿革')],
        tags=['近代', '俄国侵华', '不平等条约', '东北', '海参崴'], featured=True)
    add('haishenwai-1860', '俄国在海参崴建城，改名符拉迪沃斯托克', 'politics', '海参崴', 1860,
        summary='俄国依据《中俄北京条约》占有乌苏里江以东后，在海参崴建立军事据点。该城被改名为符拉迪沃斯托克（意为“统治东方”），原住中国人仍有相当数量留居。',
        sources=[('cass_haishenwai', '海参崴历史沿革')],
        tags=['近代', '俄国侵华', '海参崴'], featured=True)

    # ===================== 1864—1891 =====================
    add('tarbagatai-treaty', '中俄《勘分西北界约记》', 'politics', '塔城', 1864, 10, 7,
        summary='清政府与俄国签订《中俄勘分西北界约记》，划定两国西北边界，沙俄据此割占巴尔喀什湖以东、以南的大片中国领土。',
        sources=[('zhongwai_jiuyuezhang', '《中俄勘分西北界约记》')],
        tags=['近代', '俄国侵华', '不平等条约'])
    add('ili-occupied', '沙俄占领伊犁', 'politics', '伊犁', 1871,
        summary='沙俄以“代管”为名出兵占领伊犁，此后长期拒不撤军；清政府多次交涉，至1881年《中俄伊犁条约》签订后才收回部分失地。',
        sources=[('qingshigao', '《穆宗本纪》')],
        tags=['近代', '俄国侵华', '新疆'])
    add('japan-taiwan-1874', '日本出兵台湾（牡丹社事件）', 'war', '牡丹社', 1874,
        summary='日本以琉球漂民在台湾南部被杀为借口，派西乡从道率军登陆台湾，清廷命沈葆桢赴台交涉并加强防务；日军其后撤回。',
        sources=[('qingshigao', '《穆宗本纪》'), ('riben_qinhua_qishinian', '关于1874年侵台各节')],
        tags=['近代', '日本侵华', '台湾'])
    add('ryukyu-annexed', '日本吞并琉球', 'politics', '那霸', 1879, 4, 4,
        summary='日本实行“琉球处分”，废琉球王国，设冲绳县。琉球长期与清朝保持宗藩关系，清政府就琉球问题对日交涉未获结果。',
        sources=[('riben_qinhua_qishinian', '关于琉球处分各节')],
        tags=['近代', '日本侵华'])
    add('st-petersburg-treaty', '中俄《伊犁条约》', 'politics', '圣彼得堡', 1881, 2, 24,
        summary='曾纪泽在圣彼得堡与俄国签订《中俄伊犁条约》及附约，收回伊犁九城和特克斯河流域，但仍割让霍尔果斯河以西等大片领土，并增加赔款。',
        sources=[('zhongwai_jiuyuezhang', '《中俄伊犁条约》')],
        tags=['近代', '俄国侵华', '不平等条约', '新疆'])
    add('sino-french-war', '中法战争爆发', 'war', '福州', 1884, 8, 23,
        summary='法国为扩大在越南的殖民利益，向中国沿海发动进攻；法舰突袭福州马尾，福建水师损失惨重。清军后在台湾、镇南关等地抗击法军，战争以《中法新约》结束。',
        sources=[('qingshigao', '《德宗本纪》')], tags=['近代', '法国', '中法战争'])
    add('taiwan-province', '台湾建省', 'politics', '台北', 1885,
        summary='清政府将台湾府升格为台湾省，首任巡抚为刘铭传。台湾成为当时中国第20个行省，标志着清廷对台湾防务与治理的加强。',
        sources=[('gov_taiwan_white', '一、台湾是中国的一部分'), ('taiwan_tongshi', '有关台湾建省纪事')],
        tags=['近代', '台湾'], featured=True)

    # ===================== 1894—1898 =====================
    add('yellow-sea-battle', '黄海海战', 'war', '黄海', 1894, 9, 17,
        summary='北洋舰队与日本联合舰队在黄海大东沟海域激战，北洋舰队损失多艘军舰，丧失黄海制海权。此后北洋舰队退守威海卫。',
        sources=[('qingshigao', '《德宗本纪》'), ('britannica_1st_sinojapanese', 'First Sino-Japanese War')],
        tags=['近代', '日本侵华', '甲午战争'])
    add('lushun-massacre', '旅顺大屠杀', 'war', '旅顺', 1894, 11, 21,
        summary='日军攻占旅顺后，对城内中国居民进行大规模屠杀。死难人数中外记载不一，是甲午战争中震惊国际的暴行。',
        sources=[('britannica_1st_sinojapanese', 'First Sino-Japanese War'), ('riben_qinhua_qishinian', '关于旅顺屠杀的记载')],
        tags=['近代', '日本侵华', '甲午战争'])
    add('weihaiwei-fall', '威海卫陷落，北洋海军覆灭', 'war', '威海卫', 1895, 2, 17,
        summary='日军攻占威海卫南北岸炮台，北洋舰队困守刘公岛；丁汝昌、刘步蟾等自杀，北洋海军覆灭。',
        sources=[('qingshigao', '《德宗本纪》'), ('britannica_1st_sinojapanese', 'First Sino-Japanese War')],
        tags=['近代', '日本侵华', '甲午战争'])
    add('taiwan-republic', '台湾民主国成立', 'politics', '台北', 1895, 5, 25,
        summary='《马关条约》割台消息传至台湾后，台湾绅民推唐景崧为总统，改元永清，成立台湾民主国，组织抗日；随后在日军进攻下解体。',
        sources=[('taiwan_tongshi', '《台湾通史》乙未纪事')],
        tags=['近代', '日本侵华', '台湾'])
    add('japan-invades-taiwan', '日军登陆台湾，乙未抗日开始', 'war', '台北', 1895, 5, 29,
        summary='日军近卫师团自澳底登陆，随后攻占基隆、台北并南下。台湾军民展开乙未抗日，持续数月，是1895年台湾人民反割台斗争的主要军事行动。',
        sources=[('taiwan_tongshi', '《台湾通史》乙未纪事'), ('riben_qinhua_qishinian', '关于1895年侵台各节')],
        tags=['近代', '日本侵华', '台湾'], loc_note='日军登陆地点在澳底（今台湾新北贡寮），本点以台北示意。')
    add('japan-rule-taiwan', '日本在台湾的殖民统治', 'politics', '台北', 1895, 5, 29, to=(1945, 10, 25),
        summary='自1895年日军登陆至1945年日本投降，日本在台湾实行总督府殖民统治，镇压抗日运动、推行差别教育、掠夺资源并后期推行皇民化，直至战败投降。',
        sources=[('gov_taiwan_white', '一、台湾是中国的一部分'), ('riben_qinhua_qishinian', '关于日本统治台湾各节')],
        tags=['近代', '日本侵华', '台湾'], precision='range',
        date_note='以1895年5月29日日军登陆台湾为起点，以1945年10月25日中国恢复对台湾行使主权为下限。')
    add('triple-intervention', '三国干涉还辽', 'politics', '东京', 1895, 4, 23,
        summary='俄国、德国、法国要求日本将《马关条约》中割占的辽东半岛归还中国；日本随后向清政府勒索赎辽费三千万两白银，撤出辽东半岛。',
        sources=[('qingshigao', '《德宗本纪》')], tags=['近代', '日本侵华', '俄国侵华', '德国', '法国'])
    add('li-lobanov', '中俄密约', 'politics', '莫斯科', 1896, 6, 3,
        summary='清政府特使李鸿章与俄国签订《御敌互相援助条约》（中俄密约），俄国取得中东铁路修筑权，并在“共同防日”名义下扩大在中国东北的势力。',
        sources=[('qingshigao', '《德宗本纪》'), ('zhongwai_jiuyuezhang', '《中俄密约》')],
        tags=['近代', '俄国侵华', '东北'])
    add('port-arthur-lease', '沙俄强租旅顺、大连', 'politics', '旅顺', 1898, 3, 27,
        summary='清政府与俄国签订《旅大租地条约》，俄国租借旅顺、大连及附近水面25年，并取得中东铁路南满支线修筑权，整个辽东半岛成为俄国势力范围。',
        sources=[('cass_luda', '《中俄旅大租地条约》'), ('zhongwai_jiuyuezhang', '《旅大租地条约》')],
        tags=['近代', '俄国侵华', '东北'])

    # ===================== 1900—1905 =====================
    add('russia-invades-manchuria', '沙俄出兵占领东三省', 'war', '东北', 1900, 7, 16,
        summary='八国联军侵华期间，沙俄以保护中东铁路和侨民为名，出兵黑龙江、吉林、盛京，制造海兰泡惨案，先后占领东三省主要城市，形成长期军事占领。',
        sources=[('shae_qinhua_shi', '关于1900年出兵东三省各章'), ('qingshigao', '《德宗本纪》')],
        tags=['近代', '俄国侵华', '东北'], featured=True)
    add('blagoveshchensk-massacre', '海兰泡惨案', 'war', '海兰泡', 1900, 7, 16,
        summary='沙俄军队在海兰泡强行驱赶中国居民，进行大规模屠杀，并将部分人赶入黑龙江；江东六十四屯亦遭俄军清洗。死难人数诸书记载不一。',
        sources=[('shae_qinhua_shi', '关于海兰泡、江东六十四屯惨案各节')],
        tags=['近代', '俄国侵华', '东北'])
    add('russia-occupies-mukden', '俄军占领盛京', 'war', '沈阳', 1900, 10, 1,
        summary='俄军攻占盛京（今沈阳），东三省主要城镇先后被占领。俄方随后拒绝按期撤军，东北危机加深。',
        sources=[('shae_qinhua_shi', '关于俄军占领东三省各节')],
        tags=['近代', '俄国侵华', '东北'])
    add('russia-withdrawal-agreement', '中俄《交收东三省条约》', 'politics', '北京', 1902, 4, 8,
        summary='中俄签订《交收东三省条约》，约定俄军分三期撤出东三省。此后俄方拒不履行，反借故增兵，成为日俄战争的重要背景。',
        sources=[('zhongwai_jiuyuezhang', '《交收东三省条约》')],
        tags=['近代', '俄国侵华', '东北'])
    add('russo-japanese-war', '日俄战争爆发，清廷宣布局外中立', 'war', '旅顺', 1904, 2, 8,
        summary='日本海军偷袭旅顺俄国舰队，日俄战争爆发。战场主要在中国东北，清廷宣布“局外中立”，中国人民深受战火之害。',
        sources=[('qingshigao', '《德宗本纪》'), ('britannica_russojapanese', 'Russo-Japanese War')],
        tags=['近代', '日本侵华', '俄国侵华', '东北'], featured=True)
    add('port-arthur-siege', '旅顺口之战', 'war', '旅顺', 1904, 8, 1, to=(1905, 1, 2),
        summary='日军围攻旅顺要塞，经过长期争夺，1905年1月俄军投降。旅顺口之战是日俄战争中的关键战役。',
        sources=[('britannica_russojapanese', 'Russo-Japanese War'), ('riben_qinhua_qishinian', '关于日俄战争各节')],
        tags=['近代', '日本侵华', '俄国侵华', '东北'], precision='range')
    add('mukden-battle', '奉天会战', 'war', '沈阳', 1905, 2, 20, to=(1905, 3, 10),
        summary='日俄两军在奉天（今沈阳）附近进行大规模会战，俄军败退。日本取得陆战优势，但兵力消耗亦大。',
        sources=[('britannica_russojapanese', 'Russo-Japanese War'), ('riben_qinhua_qishinian', '关于日俄战争各节')],
        tags=['近代', '日本侵华', '俄国侵华', '东北'], precision='range')
    add('tsushima-battle', '对马海战', 'war', ('对马海峡（今朝鲜海峡）', 129.50, 34.50), 1905, 5, 27,
        summary='日本联合舰队在对马海峡歼灭俄国波罗的海舰队增援舰队，日本取得制海权，日俄战争胜负基本底定。',
        sources=[('britannica_russojapanese', 'Russo-Japanese War')],
        tags=['近代', '日本侵华', '俄国侵华'])
    add('portsmouth-treaty', '日俄《朴茨茅斯和约》', 'politics', '朴茨茅斯', 1905, 9, 5,
        summary='日俄在美国朴茨茅斯签订和约，俄国将旅顺、大连租借权和南满铁路权益转让给日本，并将库页岛南部割让日本。和约涉及中国领土主权，清政府未获参与。',
        sources=[('britannica_russojapanese', 'Russo-Japanese War'), ('riben_qinhua_qishinian', '关于日俄议和与南满权益各节')],
        tags=['近代', '日本侵华', '俄国侵华', '东北'])
    add('haishenwai-consulate', '清廷增设海参崴总领事', 'politics', '海参崴', 1909,
        summary='清廷在宣统元年增设海参崴总领事。海参崴在1860年后已属俄国，但当地仍有大量中国商民、工人聚居，领事馆是清廷保护华侨与华商的重要机构。',
        sources=[('qingshigao', '《宣统皇帝本纪》')],
        tags=['近代', '俄国侵华', '海参崴'])

    # ===================== 1914—1936 =====================
    add('japan-seizes-qingdao', '日本出兵山东，攻占青岛', 'war', '青岛', 1914, 11, 7,
        summary='第一次世界大战爆发后，日本以对德宣战为名出兵山东，攻占德国租借的青岛和胶州湾，接管德国在山东的权益。',
        sources=[('riben_qinhua_qishinian', '关于日本出兵山东各节')],
        tags=['近代', '日本侵华', '山东'])
    add('twenty-one-demands', '日本提出“二十一条”', 'politics', '北京', 1915, 1, 18,
        summary='日本向袁世凯政府提出“二十一条”，要求继承德国在山东的权益、扩大在南满和东部内蒙古的权益、控制汉冶萍公司等。5月9日袁世凯政府接受其中大部分要求。',
        sources=[('riben_qinhua_qishinian', '关于二十一条各节')],
        tags=['近代', '日本侵华', '东北'])
    add('jinan-incident', '济南惨案', 'war', '济南', 1928, 5, 3,
        summary='日本以保护侨民为名出兵山东，在济南杀害中国军民，制造济南惨案；国民革命军绕道北伐。',
        sources=[('riben_qinhua_qishinian', '关于济南惨案各节')],
        tags=['近代', '日本侵华', '山东'])
    add('huanggutun-incident', '皇姑屯事件', 'war', '皇姑屯', 1928, 6, 4,
        summary='日本关东军在沈阳皇姑屯炸毁张作霖乘坐的列车，张作霖伤重身死。日本企图乘机控制东北，东北局势继续恶化。',
        sources=[('riben_qinhua_qishinian', '关于皇姑屯事件各节')],
        tags=['近代', '日本侵华', '东北'])
    add('wushe-incident', '雾社事件', 'war', '雾社', 1930, 10, 27,
        summary='台湾雾社地区的赛德克族在莫那·鲁道领导下起义，袭击日本殖民统治机构，遭日本军警残酷镇压。起义体现了台湾原住民反抗日本殖民统治的斗争。',
        sources=[('gov_wushe', '莫那·鲁道传')],
        tags=['近代', '日本侵华', '台湾'])
    add('japan-occupies-northeast', '日本占领中国东北', 'war', '东北', 1931, 9, 18, to=(1945, 8, 15),
        summary='九一八事变后，日军陆续占领东三省，1932年扶植伪满洲国，实行殖民统治，直至1945年日本战败投降。',
        sources=[('gov_century', '1931年9月18日条'), ('riben_qinhua_qishinian', '关于九一八事变与伪满洲国各节')],
        tags=['近代', '日本侵华', '东北'], precision='range',
        date_note='以1931年9月18日九一八事变为起点，以1945年8月15日日本宣布无条件投降为下限。')
    add('january-28-incident', '一·二八事变', 'war', '上海', 1932, 1, 28,
        summary='日军在上海挑起事端，进攻闸北；第十九路军等部奋起抵抗，淞沪抗战爆发。后双方签订《淞沪停战协定》。',
        sources=[('riben_qinhua_qishinian', '关于一·二八事变各节'), ('zgkrzs', '关于淞沪抗战的章节')],
        tags=['近代', '日本侵华', '上海'])
    add('manchukuo-founded', '伪满洲国成立', 'politics', '长春', 1932, 3, 1,
        summary='日本在长春扶植清逊帝溥仪为“执政”，宣布成立伪满洲国；1934年改称“满洲帝国”，溥仪称帝。该政权是日本侵略中国东北的傀儡政权。',
        sources=[('riben_qinhua_qishinian', '关于伪满洲国成立各节')],
        tags=['近代', '日本侵华', '东北'])
    add('rehe-campaign', '日军攻占热河', 'war', '承德', 1933, 3, 4,
        summary='日军进攻热河，占领承德；长城防线告急，中国军队展开长城抗战。',
        sources=[('riben_qinhua_qishinian', '关于热河、长城作战各节')],
        tags=['近代', '日本侵华', '华北'])
    add('great-wall-defense', '长城抗战', 'war', '喜峰口', 1933, 3, 5, to=(1933, 5, 31),
        summary='中国军队在喜峰口、罗文峪、古北口等长城一线抗击日军，第二十九军等部英勇作战；因装备和指挥等方面的劣势，长城防线最终失利。',
        sources=[('riben_qinhua_qishinian', '关于长城抗战各节'), ('zgkrzs', '关于长城抗战的章节')],
        tags=['近代', '日本侵华', '华北'], precision='range')
    add('tanggu-truce', '《塘沽协定》', 'politics', '塘沽', 1933, 5, 31,
        summary='国民政府与日本签订《塘沽协定》，默认日军占领东三省和热河，并将冀东划为非武装区，华北局势进一步恶化。',
        sources=[('riben_qinhua_qishinian', '关于塘沽协定各节')],
        tags=['近代', '日本侵华', '华北'])
    add('december-9th-movement', '一二·九运动', 'politics', '北京', 1935, 12, 9,
        summary='在中共领导下，北平学生举行抗日救国示威游行，反对华北自治，要求停止内战、一致对外，掀起全国抗日救亡运动新高潮。',
        sources=[('gov_century', '1935年12月9日条')],
        tags=['近代', '抗日战争', '学生运动'])
    add('xian-incident', '西安事变', 'politics', '西安', 1936, 12, 12,
        summary='张学良、杨虎城在西安扣留蒋介石，要求停止内战、联共抗日；中共派周恩来等赴西安调停，促成事变和平解决，为抗日民族统一战线形成奠定基础。',
        sources=[('gov_century', '1936年12月12日条')],
        tags=['近代', '抗日战争'])

    # ===================== 1937—1945 =====================
    add('shanghai-battle', '淞沪会战', 'war', '上海', 1937, 8, 13, to=(1937, 11, 12),
        summary='日军进攻上海，中国军队组织淞沪会战，激战三个月，粉碎日本“三个月灭亡中国”的企图；11月上海沦陷。',
        sources=[('zgkrzs', '关于淞沪会战的章节'), ('riben_qinhua_qishinian', '关于八一三事变各节')],
        tags=['近代', '日本侵华', '抗日战争'], precision='range')
    add('taierzhuang-battle', '台儿庄战役', 'war', '台儿庄', 1938, 3, 20, to=(1938, 4, 7),
        summary='中国军队在台儿庄地区围歼日军一部，取得抗战初期正面战场的重要胜利，鼓舞了全国军民。',
        sources=[('zgkrzs', '关于台儿庄战役的章节')],
        tags=['近代', '日本侵华', '抗日战争'], precision='range')
    add('wuhan-battle', '武汉会战', 'war', '武汉', 1938, 6, 12, to=(1938, 10, 27),
        summary='日军进攻武汉，中国军队组织武汉会战，历时四个多月。武汉、广州失守后，抗日战争进入相持阶段。',
        sources=[('zgkrzs', '关于武汉会战的章节')],
        tags=['近代', '日本侵华', '抗日战争'], precision='range')
    add('chongqing-bombing', '重庆大轰炸', 'war', '重庆', 1938, 2, 18, to=(1943, 8, 23),
        summary='日军对重庆进行长期战略轰炸，造成大量平民伤亡。重庆作为国民政府陪都，在轰炸中坚持抗战。',
        sources=[('zgkrzs', '关于日军轰炸重庆的章节')],
        tags=['近代', '日本侵华', '抗日战争'], precision='range')
    add('hundred-regiments', '百团大战', 'war', '正太铁路', 1940, 8, 20, to=(1941, 1, 24),
        summary='八路军在华北发动百团大战，破袭交通线、攻击日伪据点，是抗日战争中八路军发动的大规模进攻战役。',
        sources=[('gov_century', '1940年8月20日条')],
        tags=['近代', '抗日战争'], precision='range')
    add('hongkong-fall', '香港沦陷', 'war', '香港', 1941, 12, 25,
        summary='日军进攻香港，英军抵抗后投降，香港进入日占时期。',
        sources=[('zgkrzs', '关于太平洋战争与香港沦陷的章节')],
        tags=['近代', '日本侵华', '抗日战争'])
    add('yunnan-expedition', '中国远征军入缅作战', 'war', '中南半岛', 1942, 2,
        summary='中国远征军进入缅甸，与盟军协同作战，并保障滇缅公路、驼峰航线。第一次入缅作战失利后部分部队撤回，1943年后重新整训反攻。',
        sources=[('zgkrzs', '关于中国远征军与滇缅战场的章节')],
        tags=['近代', '日本侵华', '抗日战争'])
    add('cairo-declaration', '《开罗宣言》', 'politics', '开罗', 1943, 12, 1,
        summary='中、美、英三国发表《开罗宣言》，宣布日本所窃取的中国领土，如东北、台湾、澎湖列岛等，应归还中国。',
        sources=[('gov_taiwan_white', '一、台湾是中国的一部分')],
        tags=['近代', '台湾', '抗日战争'], featured=True)
    add('ichigo-operation', '豫湘桂战役', 'war', '豫湘桂', 1944, 4, 17, to=(1944, 12, 10),
        summary='日军发动豫湘桂战役，国民党军队在正面战场大溃退，日军打通大陆交通线；日军兵力更加分散。',
        sources=[('zgkrzs', '关于豫湘桂战役的章节'), ('gov_century', '1944年有关条')],
        tags=['近代', '日本侵华', '抗日战争'], precision='range')
    add('soviet-invasion-northeast', '苏联出兵中国东北', 'war', '东北', 1945, 8, 9,
        summary='苏联对日宣战，百万苏军从东、西、北三面进入东北，关东军迅速崩溃；日本于8月15日宣布无条件投降。',
        sources=[('people_soviet_1945', '1945年8月出兵东北')],
        tags=['近代', '苏联', '东北', '抗日战争'], featured=True)
    add('china-theater-surrender', '中国战区日军投降', 'politics', '南京', 1945, 9, 9,
        summary='中国战区日军投降签字仪式在南京举行，冈村宁次向何应钦递交投降书。',
        sources=[('zgkrzs', '关于中国战区受降的章节')],
        tags=['近代', '日本侵华', '抗日战争'])
    add('taiwan-retrocession', '台湾光复', 'politics', '台北', 1945, 10, 25,
        summary='中国战区台湾省受降仪式在台北举行，中国政府宣告恢复对台湾行使主权。被日本占领五十年的台湾、澎湖重归中国主权管辖。',
        sources=[('gov_taiwan_white', '一、台湾是中国的一部分'), ('gov_century', '1945年10月25日条')],
        tags=['近代', '台湾', '抗日战争'], featured=True)
    add('sino-soviet-treaty-1945', '中苏签订《友好同盟条约》', 'politics', '莫斯科', 1945, 8, 14,
        summary='国民政府与苏联签订《中苏友好同盟条约》及附件，规定共同对日作战，并涉及旅顺、大连、中东铁路和南满铁路等权益；条约还涉及外蒙古问题。',
        sources=[('zhongwai_jiuyuezhang', '《中苏友好同盟条约》')],
        tags=['近代', '苏联', '东北'])

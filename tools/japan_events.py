#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""日本史与日本侵略中国、东南亚事件模块。

“日本史”标记日本自身的历史节点；“日本侵华”沿用既有标签，用于中国
抗日战争与日本侵华事件；“日本侵略东南亚”标记1940—1945年日本对东南
亚各国的军事进攻、占领与殖民统治。中国史视图保留日本侵华条目，但不把
日本自身历史或仅在东南亚发生的条目误算成中国史。
"""


def add_all(ev):
    JH = '日本史'
    JC = '日本侵华'
    JS = '日本侵略东南亚'

    # ---------------- 日本自身历史 ----------------
    ev('yamatai-himiko', '邪马台国与卑弥呼遣使曹魏', 'politics', '邪马台国（今日本九州北部一带，位置有争议）', 130.4, 33.6, 239,
       summary='《三国志·魏志·倭人传》载景初三年（239）邪马台国女王卑弥呼遣使曹魏，魏明帝赐“亲魏倭王”称号。邪马台国的位置有九州说与近畿说等争论，是日本早期国家形成的重要文献线索。',
       sources=[('sanguozhi', '《魏志·倭人传》'), ('britannica_japan', 'Yamatai and early Japan')], tags=[JH],
       date_note='《三国志》系于景初三年；邪马台国地理与卑弥呼的年代仍存在学术讨论。',
       loc_note='邪马台国位置未定，本点为示意。')
    ev('taika-reform', '大化改新', 'politics', '飞鸟（今日本奈良县）', 135.8, 34.4, 645,
       summary='中大兄皇子与中臣镰足等发动政变，消灭苏我氏，随后以“大化”为年号推进律令国家建设，仿照中国隋唐制度建立公地公民、户籍与班田收授等制度。',
       sources=[('nihon_shoki', '《皇极纪》大化元年'), ('britannica_japan', 'Taika era reforms')], tags=[JH])
    ev('nara-capital', '平城京迁都', 'politics', '平城京（今日本奈良）', 135.8, 34.68, 710,
       summary='元明天皇迁都平城京（今奈良），仿照唐长安的棋盘式街道规划都城。奈良时代佛教兴盛，日本多次派遣遣唐使，律令制度和唐代文化进一步传入日本。',
       sources=[('britannica_japan', 'Nara period'), ('world_history', '古代史编')], tags=[JH])
    ev('heian-capital', '平安京迁都', 'politics', '平安京（今日本京都）', 135.77, 35.01, 794,
       summary='桓武天皇迁都平安京（今京都），开启平安时代。朝廷逐渐形成以藤原氏摄关政治为代表的结构，贵族文化和佛教发展；遣唐使于894年停止。',
       sources=[('britannica_japan', 'Heian period')], tags=[JH])
    ev('kamakura-shogunate', '镰仓幕府建立', 'politics', '镰仓（今日本神奈川）', 139.55, 35.32, 1192,
       summary='源赖朝被任命为征夷大将军，建立镰仓幕府；武士集团掌握实际政权，天皇与朝廷仍保留名义权威。日本进入幕府政治时代。',
       sources=[('britannica_japan', 'Kamakura period')], tags=[JH])
    ev('mongol-invasions-japan', '元军两次侵日', 'war', '博多湾（今日本福冈）', 130.4, 33.6, 1274, to=(1281,), precision='range',
       summary='元世祖忽必烈两次派军渡海进攻日本，均因日本军抵抗、台风和补给困难而失败，日本称“蒙古来袭”。战争强化了日本的对外防御意识和武士集团的权力。',
       sources=[('yuanshi', '《日本传》'), ('britannica_japan', 'Mongol invasions of Japan')], tags=[JH])
    ev('muromachi-shogunate', '室町幕府建立', 'politics', '京都（今日本京都）', 135.77, 35.01, 1338,
       summary='足利尊氏建立幕府，以京都而不是镰仓为政治中心，史称室町幕府。南北朝对立、守护大名成长和日明勘合贸易构成室町时代的重要特征。',
       sources=[('britannica_japan', 'Muromachi period')], tags=[JH],
       date_note='足利尊氏1336年建立幕府政权，1338年受封征夷大将军；本图取1338年。')
    ev('sengoku-period', '战国时代', 'war', '京都（今日本京都）', 135.77, 35.01, 1467, to=(1615,), precision='range',
       summary='应仁之乱后，日本进入群雄割据的战国时代。织田信长、丰臣秀吉等逐步统一日本；1590年丰臣秀吉完成全国统一，1615年丰臣氏为德川氏所灭。',
       sources=[('britannica_japan', 'Sengoku period')], tags=[JH])
    ev('tokugawa-shogunate', '江户幕府建立', 'politics', '江户（今日本东京）', 139.69, 35.68, 1603,
       summary='德川家康被任命为征夷大将军，在江户建立幕府。江户时代日本形成幕藩体制和士农工商身份秩序，城市经济与町人文化发展，直至1867年大政奉还。',
       sources=[('britannica_japan', 'Tokugawa period')], tags=[JH])
    ev('sakoku-edict', '锁国体制确立', 'politics', '长崎（今日本长崎）', 129.87, 32.75, 1639,
       summary='江户幕府在多次禁教和贸易管制后，于1639年驱逐葡萄牙人并限制对外贸易；此后日本通过长崎出岛与荷兰、中国等有限通商，维持锁国体制。',
       sources=[('britannica_japan', 'Sakoku')], tags=[JH])
    ev('meiji-restoration', '明治维新', 'politics', '江户（今日本东京）', 139.69, 35.68, 1868,
       summary='王政复古和戊辰战争推翻幕府，明治天皇政府随后推行废藩置县、地税改革、殖产兴业、文明开化等政策，建立中央集权近代国家；日本此后走上对外扩张道路。',
       sources=[('britannica_japan', 'Meiji Restoration')], tags=[JH], featured=True)
    ev('february-26-incident', '二二六事件', 'politics', '东京（今日本东京）', 139.69, 35.68, 1936, 2, 26, precision='day',
       summary='日本陆军青年将校发动政变，袭击东京军政要人，企图建立军部主导的“昭和维新”政权。政变失败后，军部对政治的支配进一步加强，日本加速走向全面侵华战争。',
       sources=[('britannica_japan', 'February 26 Incident')], tags=[JH])
    ev('pearl-harbor', '日本偷袭珍珠港', 'war', '珍珠港（今美国夏威夷）', -157.95, 21.35, 1941, 12, 7, precision='day',
       summary='日本海军袭击美国夏威夷珍珠港，太平洋战争由此爆发。日本同时进攻东南亚英、美、荷殖民地；美国、英国等对日宣战，中国抗日战争成为世界反法西斯战争的一部分。',
       sources=[('britannica_japan', 'Pearl Harbor attack'), ('iwm_east_asia', 'Britain’s war in East Asia')], tags=[JH], featured=True)
    ev('japan-surrender', '日本宣布无条件投降', 'war', '东京（今日本东京）', 139.69, 35.68, 1945, 8, 15, precision='day',
       summary='日本天皇宣布接受《波茨坦公告》，宣布无条件投降；9月2日在东京湾签署投降书。中国抗日战争和第二次世界大战先后结束。',
       sources=[('un_imtfe', 'Charter and establishment of the IMTFE'), ('britannica_japan', 'Japan’s surrender')], tags=[JH])
    ev('tokyo-trial', '远东国际军事法庭（东京审判）', 'politics', '东京（今日本东京）', 139.69, 35.68, 1946, 5, 3, to=(1948, 11, 12), precision='range',
       summary='盟军设立远东国际军事法庭，在东京审判日本甲级战犯，审理侵略战争、战争罪和反人类罪。东京审判确认了日本发动侵略战争的国家责任，但未起诉全部战争犯罪，包括细菌战与“慰安妇”制度等问题长期受到批评。',
       sources=[('un_imtfe', 'International Military Tribunal for the Far East'), ('britannica_japan', 'Tokyo War Crimes Trial')], tags=[JH], featured=True)
    ev('postwar-constitution', '《日本国宪法》施行', 'politics', '东京（今日本东京）', 139.69, 35.68, 1947, 5, 3, precision='day',
       summary='在盟军占领下制定的《日本国宪法》施行，确立国民主权、和平主义与基本人权原则，天皇成为象征性元首。日本战后国家体制由此重建。',
       sources=[('britannica_japan', 'Postwar Japan and the Constitution')], tags=[JH])

    # ---------------- 日本侵华总览 ----------------
    ev('japan-invasion-china-overview', '日本侵华战争（1931—1945）', 'war', '沈阳（今辽宁沈阳）', 123.43, 41.8, 1931, 9, 18, to=(1945, 9, 2), precision='range',
       summary='日本先制造九一八事变侵占中国东北，1937年发动全面侵华战争，占领大片中国领土并制造南京大屠杀等暴行。中国以全民族抗战牵制日本陆军主力，与反法西斯同盟共同赢得胜利。',
       sources=[('ccps_china_theater', '中国战区与日本侵华'), ('ccps_war_resistance', '抗战精神与全民族抗战'), ('un_imtfe', 'Tokyo Tribunal and Japanese aggression')], tags=[JC], featured=True,
       date_note='以1931年9月18日九一八事变为起点，至1945年9月2日日本签署投降书。')
    ev('comfort-women', '日军“慰安妇”制度', 'war', '上海（今上海）', 121.47, 31.23, 1932, to=(1945,), precision='range', approx=True,
       summary='日本军队在侵华战争和太平洋战争期间强征妇女充当“慰安妇”，在亚洲各地设立军事性奴隶制度。受害者主要来自中国、朝鲜半岛、东南亚等地，也有荷兰等欧洲国家女性；这是日军战争犯罪的重要组成部分。',
       sources=[('un_cedaw_japan', 'Committee on the Elimination of Discrimination against Women, Japan review'), ('iwm_comfort', 'Sexual slavery in Japan')], tags=[JC, JS], featured=True,
       date_note='1932年上海事变后日军开始设立“慰安所”，至1945年日本战败；本图取约1932—1945年。',
       loc_note='慰安所遍及中国、朝鲜半岛、东南亚和太平洋地区；本点以上海为示意。')

    # ---------------- 日本入侵东南亚 ----------------
    ev('japan-indochina-1940', '日军进驻法属印度支那北部', 'war', '河内（今越南河内）', 105.83, 21.03, 1940, 9, 22, precision='day',
       summary='日本迫使维希法国同意日军进驻印度支那北部，取得海空基地和向中国西南进攻的跳板；日本随后在1941年进一步控制印度支那南部。',
       sources=[('britannica_japan', 'Japanese expansion into Indochina'), ('world_history', '现代史编')], tags=[JS])
    ev('japan-thailand-1941', '日军进攻泰国并取得过境权', 'war', '曼谷（今泰国曼谷）', 100.5, 13.75, 1941, 12, 8, precision='day',
       summary='日本军队在进攻东南亚的同时在泰国登陆，泰国政府同意日军过境并与日本结盟。泰国成为日军进攻马来亚和缅甸的通道。',
       sources=[('britannica_japan', 'Japanese advance into Southeast Asia')], tags=[JS])
    ev('malaya-campaign', '日军进攻马来亚', 'war', '哥打巴鲁（今马来西亚）', 102.24, 6.13, 1941, 12, 8, to=(1942, 1, 31), precision='range',
       summary='日军在马来亚北部登陆，沿陆路迅速南下，英军节节败退；1942年1月英军撤往新加坡。马来亚战役是日本“南进”战略的关键一步。',
       sources=[('iwm_east_asia', 'Malaya and the fall of Singapore'), ('britannica_japan', 'Malayan campaign')], tags=[JS])
    ev('fall-singapore', '新加坡陷落', 'war', '新加坡', 103.82, 1.35, 1942, 2, 15, precision='day',
       summary='日军攻占新加坡，英军总司令白思华率约8万人投降，这是英军历史上最大规模的投降。日本随后将新加坡更名为“昭南岛”，进行军事占领。',
       sources=[('iwm_singapore', 'Why did Singapore fall?'), ('britannica_japan', 'Fall of Singapore')], tags=[JS])
    ev('sook-ching', '肃清大屠杀', 'war', '新加坡', 103.82, 1.35, 1942, 2, 21, to=(1942, 3, 4), precision='range',
       summary='日军在新加坡对华人展开“肃清”行动，以甄别“抗日分子”为名，将大量青壮年华人拘禁、处决；大量平民遇难。这是日本占领新加坡期间最严重的暴行之一。',
       sources=[('nlb_sookching', 'Operation Sook Ching')], tags=[JS])
    ev('philippines-campaign', '日军进攻菲律宾', 'war', '马尼拉（今菲律宾）', 120.98, 14.6, 1941, 12, 8, to=(1942, 5, 6), precision='range',
       summary='日本军队进攻菲律宾，美军与菲律宾军队退守巴丹半岛和科雷希多岛，最终投降，日本占领菲律宾。1944—1945年美军反攻，1945年马尼拉战役造成大量平民伤亡。',
       sources=[('britannica_japan', 'Philippines campaign'), ('national_ww2_museum_bataan', 'Battle of Bataan')], tags=[JS])
    ev('bataan-death-march', '巴丹死亡行军', 'war', '巴丹半岛（今菲律宾）', 120.4, 14.67, 1942, 4, 9, precision='day',
       summary='约7万美军和菲律宾战俘在巴丹半岛投降后，被日军强迫徒步行军至战俘营，沿途遭受虐待、饥饿和杀害，大量战俘死亡。',
       sources=[('national_ww2_museum_bataan', 'Bataan Death March')], tags=[JS])
    ev('dutch-east-indies-campaign', '日军进攻荷属东印度', 'war', '巴达维亚（今印度尼西亚雅加达）', 106.85, -6.21, 1942, 1, 11, to=(1942, 3, 9), precision='range',
       summary='日军进攻荷属东印度（今印度尼西亚），荷兰殖民军在短时间内投降。日本占领期间实行军事统治和强制劳动，大量印尼平民被征用为“劳务者”（romusha）。',
       sources=[('niod_japanese_occupation', 'Japanese occupation and Pacific War'), ('britannica_japan', 'Dutch East Indies campaign')], tags=[JS])
    ev('burma-campaign', '日军进攻缅甸', 'war', '仰光（今缅甸）', 96.16, 16.87, 1942, 1, to=(1942, 5), precision='range',
       summary='日军从泰国进攻缅甸，占领仰光和曼德勒，切断滇缅公路，威胁中国西南国际通道。此后盟军与中国远征军长期反攻，至1945年收复缅甸。',
       sources=[('iwm_burma', 'Burma campaign'), ('britannica_japan', 'Burma campaign')], tags=[JS])
    ev('burma-railway', '泰缅铁路（“死亡铁路”）', 'war', '泰缅边境', 98.5, 15.0, 1942, to=(1943,), precision='range',
       summary='日军强征盟军战俘和东南亚劳工修建连接泰国与缅甸的铁路，工程在恶劣条件下进行，大量战俘和劳工因饥饿、疾病和虐待死亡，故被称为“死亡铁路”。',
       sources=[('awm_burma_railway', 'F Force on the Burma–Thailand Railway')], tags=[JS])
    ev('japanese-occupation-seasia', '日本对东南亚的军事占领', 'politics', '新加坡（今新加坡）', 103.82, 1.35, 1941, 12, 8, to=(1945, 8, 15), precision='range',
       summary='太平洋战争爆发后，日本在数月内占领马来亚、新加坡、菲律宾、荷属东印度、缅甸和法属印度支那等地，建立军事统治并掠夺资源。日本占领是东南亚近代史上的重大转折，也推动了当地民族解放运动。',
       sources=[('un_imtfe', 'Charter and establishment of the IMTFE'), ('britannica_japan', 'Japanese occupation of Southeast Asia'), ('ccps_china_theater', '中国战区与太平洋战争')], tags=[JS], featured=True)


# 给既有南京大屠杀条目补入 UNESCO 世界记忆名录书证。
NANJING_SOURCE = {'id': 'unesco_nanjing', 'loc': 'Documents of Nanjing Massacre'}


def apply_japan_tags(events):
    for e in events:
        if e['id'] == 'nanjing-massacre' and not any(s['id'] == 'unesco_nanjing' for s in e['sources']):
            e['sources'].append(NANJING_SOURCE)

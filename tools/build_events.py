#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = []
def ev(id, title, cat, place, lon, lat, y, m=None, d=None, *, to=None, precision='year', approx=False, summary='', sources=(), tags=(), loc_note='', date_note='', featured=False, original_date='', historiography=''):
    start = {'y': y, 'm': m, 'd': d}
    if to is not None:
        end = {'y': to[0], 'm': to[1] if len(to) > 1 else None, 'd': to[2] if len(to) > 2 else None}
    else:
        end = None
    E.append({
        'id': id, 'title': title, 'category': cat,
        'from': start, 'to': end, 'precision': precision, 'approx': approx,
        'place': {'name': place, 'lon': lon, 'lat': lat, 'locNote': loc_note},
        'summary': summary, 'dateNote': date_note,
        'sources': [{'id': a, 'loc': b} for a, b in sources],
        'tags': list(tags), 'featured': featured,
        'originalDate': original_date, 'historiography': historiography,
    })

# ---------------- 新石器时代至青铜时代 ----------------
ev('hemudu', '河姆渡文化', 'culture', '河姆渡（今浙江余姚）', 121.356, 29.974, -5000, to=(-3000,), precision='range', approx=True,
   summary='长江下游地区的新石器时代文化，以稻作农业、干栏式建筑、漆器和象牙雕刻著称。遗址年代约距今7000—5000年。',
   sources=[('hemudu_museum', '河姆渡遗址展陈与年代说明')], tags=['新石器时代'], date_note='原报告以距今年代表示，此处按距今7000—5000年折算，仅作时间轴定位。', loc_note='浙江余姚河姆渡镇。', featured=True)
ev('banpo', '仰韶文化半坡类型', 'culture', '半坡（今陕西西安）', 109.047, 34.272, -4700, to=(-3600,), precision='range', approx=True,
   summary='黄河流域仰韶文化的代表性聚落，发现环壕、半地穴式房屋、粟作遗存和彩陶。遗址年代约距今6700—5600年。',
   sources=[('banpo_museum', '半坡遗址展陈与年代说明')], tags=['新石器时代'], date_note='以距今约6700—5600年折算，仅供时间轴定位。')
ev('liangzhu', '良渚古城与水利系统', 'culture', '良渚（今浙江杭州余杭）', 119.984, 30.394, -3300, to=(-2300,), precision='range', approx=True,
   summary='长江下游规模宏大的史前都邑，具有宫城、外郭、祭坛、高等级墓葬与水利系统，被视为中华文明起源的重要实证。2019年列入世界遗产。',
   sources=[('unesco_liangzhu', 'Liangzhu Archaeological Site')], tags=['新石器时代', '世界遗产'], date_note='世界遗产申报所用年代为距今约5300—4300年，折算为约前3300—前2300年。', featured=True)
ev('taosi', '陶寺遗址', 'culture', '陶寺（今山西襄汾）', 111.497, 35.886, -2300, to=(-1900,), precision='range', approx=True,
   summary='晋南汾河河谷的超大型史前聚落，有城墙、宫殿区、王级大墓、观象祭祀遗迹和朱书文字。常被用以讨论“最初中国”与早期国家起源。',
   sources=[('taosi_museum', '陶寺遗址博物馆展陈')], tags=['新石器时代末段', '文明起源'], date_note='年代约距今4300—3900年，折算为约前2300—前1900年。')
ev('erlitou', '二里头都邑', 'culture', '二里头（今河南偃师）', 112.691, 34.696, -1750, to=(-1530,), precision='range', approx=True,
   summary='以宫城、井字形道路、青铜礼器作坊和绿松石器作坊为核心的早期国家都邑，是探索夏文化和早期王朝的重要遗址。',
   sources=[('erlitou_museum', '二里头遗址展陈')], tags=['青铜时代', '早期国家'], date_note='采用约前1750—前1530年的常用年代框架，学界仍有讨论。')
ev('zhengzhou-shang', '郑州商城', 'city', '郑州商城（今河南郑州）', 113.675, 34.752, -1600, to=(-1300,), precision='range', approx=True,
   summary='商代前期的都邑性城址，有内外城垣、宫殿区、青铜器窖藏和铸铜作坊。学界多认为其与商王仲丁所都之隞或汤都亳有关，尚存讨论。',
   sources=[('henan_kaogu', '郑州商城遗址考古与研究')], tags=['青铜时代', '商'], date_note='约当前1600—前1300年，具体年代仍有讨论。', loc_note='郑州商城遗址。')
ev('yinxu', '盘庚迁殷与殷墟', 'culture', '殷墟（今河南安阳）', 114.316, 36.122, -1300, to=(-1046,), precision='range', approx=True,
   summary='商王盘庚迁都于殷，历经八代十二王。殷墟出土甲骨文、青铜礼器和王陵，是商代晚期都城的核心遗址，2006年列入世界遗产。',
   sources=[('shiji', '卷3《殷本纪》'), ('unesco_yinxu', 'Yin Xu')], tags=['商', '甲骨文', '世界遗产'], date_note='约当前1300—前1046年，为夏商周断代工程与传统纪年结合的常用框架。', featured=True)
ev('sanxingdui', '三星堆祭祀坑', 'culture', '三星堆（今四川广汉）', 104.200, 30.993, -1200, to=(-1000,), precision='range', approx=True,
   summary='古蜀文明的都邑与祭祀中心，青铜神树、纵目面具、金杖、象牙等反映高度发达的区域文明。祭祀坑年代约当今前12—前11世纪。',
   sources=[('sanxingdui_museum', '三星堆遗址展陈与祭祀坑年代说明')], tags=['青铜时代', '古蜀文明'], date_note='祭祀坑年代约当前1200—前1000年；不同测年与分期意见并存。')

# ---------------- 西周、春秋、战国 ----------------
ev('muye', '牧野之战与周武王克商', 'war', '牧野（今河南新乡一带）', 113.90, 35.30, -1046, precision='year', approx=False,
   summary='周武王联合庸、蜀、羌、髳等方国，在牧野击败商纣王军队，商朝灭亡，西周建立。',
   sources=[('shiji', '卷4《周本纪》'), ('xiashangzhou_duandai', '武王伐纣年代')], tags=['西周'], loc_note='牧野具体位置有异说，取今河南新乡一带。')
ev('guoren', '国人暴动与共和行政', 'politics', '镐京（今陕西西安）', 108.746, 34.237, -841, precision='year', summary='周厉王专利暴虐，国人暴动，厉王出奔彘；周公、召公共同行政，史称“共和行政”。这一年也是中国历史上有确切纪年的开始。', sources=[('shiji', '卷4《周本纪》')], tags=['西周'])
ev('quanrong', '犬戎攻破镐京', 'war', '镐京（今陕西西安）', 108.746, 34.237, -771, precision='year', summary='犬戎联合申侯等攻破镐京，周幽王被杀，西周灭亡。', sources=[('shiji', '卷4《周本纪》')], tags=['西周'])
ev('pingwang', '周平王东迁洛邑', 'politics', '洛邑（今河南洛阳）', 112.454, 34.619, -770, precision='year', summary='周平王东迁洛邑，东周开始。此后王室衰微，诸侯争霸。', sources=[('shiji', '卷4《周本纪》')], tags=['东周'])
ev('chengpu', '城濮之战', 'war', '城濮（今山东鄄城西南，一说河南陈留）', 115.45, 35.55, -632, precision='year', summary='晋文公率晋、齐、秦、宋联军大败楚军，晋国确立中原霸权，晋文公成为霸主。', sources=[('zuozhuan', '僖公二十八年'), ('shiji', '卷39《晋世家》')], tags=['春秋'], loc_note='古战场位置有异说，本图取其常见说法。')
ev('kongzi-born', '孔子生于鲁国陬邑', 'culture', '陬邑（今山东曲阜）', 116.991, 35.597, -551, precision='year', summary='孔子生于鲁国昌平乡陬邑，名丘，字仲尼。其后创立的儒家学说深刻影响了东亚政治、伦理与教育传统。', sources=[('shiji', '卷47《孔子世家》'), ('sep_confucius', 'Biography and historical context')], tags=['春秋', '思想'], date_note='传统纪年；出生月日不在此采用。', featured=True)
ev('hangou', '吴王夫差开邗沟', 'economy', '邗城（今江苏扬州）', 119.413, 32.394, -486, precision='year', summary='吴国筑邗城、开邗沟，沟通长江与淮河，被视为中国大运河最早的有据河段之一。', sources=[('zuozhuan', '哀公九年“吴城邗，沟通江淮”')], tags=['春秋', '水利', '运河'])
ev('sanjia', '三家分晋', 'politics', '洛邑（周王城）', 112.454, 34.619, -403, precision='year', summary='周威烈王册命晋大夫魏斯、赵籍、韩虔为诸侯，晋国名存实亡。司马光《资治通鉴》以此年为开篇。', sources=[('zztj', '卷1 周威烈王二十三年')], tags=['战国'], featured=True)
ev('shangyang', '商鞅在秦变法', 'politics', '栎阳（今陕西西安阎良）', 109.226, 34.663, -356, precision='year', summary='秦孝公任用商鞅推行变法，奖励耕战、编制户籍、推行县制与连坐法，使秦国国力迅速增强。变法的第二次大规模推行在公元前350年。', sources=[('shiji', '卷68《商君列传》')], tags=['战国', '变法'], loc_note='变法初行于栎阳。')
ev('maling', '马陵之战', 'war', '马陵（今地有争议）', 118.37, 34.61, -341, precision='year', summary='齐将田忌、军师孙膑在马陵设伏，大败魏军，魏将庞涓自杀，太子申被俘，魏国霸权受挫。', sources=[('shiji', '卷65《孙子吴起列传》')], tags=['战国'], loc_note='马陵地望有山东郯城、莘县、河北大名等说，本图取郯城说示意。')
ev('qin-bashu', '秦灭巴蜀', 'war', '成都（古蜀都）', 104.066, 30.658, -316, precision='year', summary='秦惠文王遣司马错等伐蜀，灭蜀后又取巴、苴，设蜀郡、巴郡，为秦提供富庶的粮仓与东进基地。', sources=[('shiji', '卷5《秦本纪》'), ('huayangguozhi', '卷3《蜀志》')], tags=['战国'])
ev('changping', '长平之战', 'war', '长平（今山西高平）', 112.923, 35.797, -260, precision='year', summary='秦将白起大破赵军，赵括战死，赵军主力损失惨重。此役为秦统一六国扫除了最大军事障碍之一。', sources=[('shiji', '卷73《白起王翦列传》')], tags=['战国'], featured=True)
ev('daliang', '王贲引河水灌大梁', 'war', '大梁（今河南开封）', 114.308, 34.797, -225, precision='year', summary='秦将王贲攻魏都大梁，引黄河、鸿沟之水灌城，三个月后大梁城坏，魏王假投降，魏国灭亡。', sources=[('shiji', '卷44《魏世家》')], tags=['战国', '黄河', '水攻'])
ev('qin-unify', '秦统一六国', 'politics', '咸阳（秦都）', 108.709, 34.330, -221, precision='year', summary='秦王政先后灭韩、赵、魏、楚、燕、齐，结束战国长期分裂，建立中国历史上第一个统一的中央集权王朝，自称始皇帝。', sources=[('shiji', '卷6《秦始皇本纪》')], tags=['秦'], featured=True)
ev('mengtian', '蒙恬北击匈奴，收复河套', 'war', '九原（今内蒙古包头）', 109.840, 40.657, -215, precision='year', summary='秦将蒙恬率军北击匈奴，收复河南地（河套地区），设九原郡等，并连接、增筑长城。', sources=[('shiji', '卷88《蒙恬列传》'), ('shiji', '卷110《匈奴列传》')], tags=['秦'])
ev('lingnan', '秦取岭南，设南海等郡', 'war', '番禺（今广东广州）', 113.264, 23.129, -214, precision='year', summary='秦平定岭南，设南海、桂林、象郡，中原制度与人群大规模进入岭南。', sources=[('shiji', '卷113《南越列传》'), ('shiji', '卷6《秦始皇本纪》')], tags=['秦'])

# ---------------- 秦汉 ----------------
ev('dazexiang', '大泽乡起义', 'war', '大泽乡（今安徽宿州东南）', 117.07, 33.63, -209, precision='year', summary='陈胜、吴广率戍卒在大泽乡起义，喊出“王侯将相宁有种乎”，揭开秦末农民战争的序幕。', sources=[('shiji', '卷48《陈涉世家》')], tags=['秦末'])
ev('julu', '巨鹿之战', 'war', '巨鹿（今河北平乡）', 115.03, 37.22, -207, precision='year', summary='项羽破釜沉舟，率楚军大破秦军主力，秦将章邯后降，秦朝统治摇摇欲坠。', sources=[('shiji', '卷7《项羽本纪》')], tags=['秦末'])
ev('gaixia', '垓下之战与楚汉相争终结', 'war', '垓下（今安徽固镇）', 117.35, 33.32, -202, precision='year', summary='刘邦联合韩信、彭越等合围项羽，楚军兵败，项羽突围至乌江自刎。', sources=[('shiji', '卷7《项羽本纪》'), ('shiji', '卷8《高祖本纪》')], tags=['楚汉'])
ev('baideng', '白登之围', 'war', '白登（今山西大同东北）', 113.40, 40.10, -200, precision='year', summary='汉高祖刘邦亲征匈奴，被冒顿单于围困于白登山七日，后以和亲、岁奉等条件解围。', sources=[('shiji', '卷110《匈奴列传》')], tags=['西汉'])
ev('qiguo', '七国之乱', 'war', '睢阳（今河南商丘）', 115.65, 34.40, -154, precision='year', summary='吴王刘濞联合楚、赵等六国以“诛晁错，清君侧”为名起兵，汉景帝派周亚夫等平叛，三个月后平定。', sources=[('shiji', '卷106《吴王濞列传》')], tags=['西汉'])
ev('zhangqian', '张骞出使西域', 'politics', '长安（今陕西西安）', 108.94, 34.34, -138, precision='year', summary='汉武帝派张骞出使大月氏，欲联兵夹击匈奴。张骞被匈奴扣留十余年，前126年归汉，带回西域诸国信息，史称“凿空西域”。', sources=[('shiji', '卷123《大宛列传》')], tags=['西汉', '丝绸之路'], featured=True)
ev('hexi', '霍去病河西之战', 'war', '河西走廊（今甘肃张掖一带）', 100.45, 38.93, -121, precision='year', summary='汉将霍去病两次出击河西，大破匈奴浑邪王、休屠王部，浑邪王率众降汉，汉朝控制河西走廊，先后置武威、酒泉等郡。', sources=[('shiji', '卷111《卫将军骠骑列传》'), ('hanshu', '卷6《武帝纪》')], tags=['西汉', '河西'])
ev('mobei', '漠北之战', 'war', '漠北（今蒙古国南部）', 105.0, 47.0, -119, precision='year', summary='卫青、霍去病各率骑兵深入漠北，重创匈奴单于部和左贤王部，匈奴势力退出漠南。', sources=[('shiji', '卷111《卫将军骠骑列传》')], tags=['西汉'], loc_note='漠北为广阔区域，本点为示意位置。')
ev('nanyue', '汉武帝平南越', 'war', '番禺（今广东广州）', 113.264, 23.129, -111, precision='year', summary='汉军分路攻入南越，焚番禺城，南越国灭亡。汉设南海、苍梧、交趾、九真、日南等九郡。', sources=[('shiji', '卷113《南越列传》'), ('hanshu', '卷6《武帝纪》')], tags=['西汉', '岭南'])
ev('xiyu-duhu', '西汉设西域都护府', 'politics', '乌垒城（今新疆轮台一带）', 84.25, 41.78, -60, precision='year', summary='汉宣帝以郑吉为骑都尉，护西域南北道诸国，治乌垒城。西域都护府的设置标志西域正式纳入汉朝行政管辖体系。', sources=[('hanshu', '卷96下《西域传》'), ('hanshu', '卷8《宣帝纪》')], tags=['西汉', '西域'], loc_note='乌垒城的具体位置有不同考证，本点为示意。')
ev('wangmang', '王莽代汉建新', 'politics', '常安（今陕西西安）', 108.94, 34.34, 9, precision='year', summary='王莽接受孺子婴禅让，建立新朝，改长安为常安，推行托古改制，并改易官制、币制与地名。', sources=[('hanshu', '卷99《王莽传》')], tags=['新'], date_note='新朝建立年月日不在此细列。')
ev('han-restored', '刘秀称帝，东汉建立', 'politics', '洛阳（今河南洛阳）', 112.454, 34.619, 25, precision='year', summary='刘秀在鄗南称帝，沿用汉号，不久定都洛阳，史称东汉。', sources=[('houhanshu', '卷1上《光武帝纪》'), ('zztj', '卷40')], tags=['东汉'], original_date='建武元年六月', historiography='《后汉书·光武帝纪》与《资治通鉴》卷40并见；称帝于鄗南，定都洛阳。')
ev('banchao', '班超使西域', 'politics', '疏勒（今新疆喀什）', 75.99, 39.47, 73, precision='year', summary='班超随窦固出击北匈奴后，奉命出使西域，在鄯善、于阗、疏勒等地活动，后任西域都护，经营西域三十余年。', sources=[('houhanshu', '卷47《班超传》')], tags=['东汉', '西域'], date_note='仅取班超始使西域之年。')
ev('paper', '蔡伦改进造纸术', 'science', '洛阳（今河南洛阳）', 112.454, 34.619, 105, precision='year', summary='东汉和帝时，宦官蔡伦总结并改进造纸工艺，使用树皮、麻头、破布、旧渔网等原料造纸，后世称“蔡侯纸”。', sources=[('houhanshu', '卷78《宦者列传·蔡伦》')], tags=['东汉', '科技'])
ev('seismograph', '张衡造候风地动仪', 'science', '洛阳（今河南洛阳）', 112.454, 34.619, 132, precision='year', summary='东汉太史令张衡制成候风地动仪，以八龙衔丸、蟾蜍承之的机械装置监测地震方位。原器已失传，今存为复原模型。', sources=[('houhanshu', '卷59《张衡传》')], tags=['东汉', '科技'])
ev('yellow-turban', '黄巾起义', 'war', '巨鹿（今河北平乡）', 115.03, 37.22, 184, precision='year', summary='张角以太平道组织民众，号称“黄天当立”，率黄巾军起事，虽被镇压，但东汉中央权威由此严重削弱。', sources=[('houhanshu', '卷71《皇甫嵩传》'), ('houhanshu', '卷8《灵帝纪》')], tags=['东汉末'])
ev('guandu', '官渡之战', 'war', '官渡（今河南中牟东北）', 113.98, 34.72, 200, precision='year', summary='曹操以少胜多，在官渡击败袁绍大军，焚其乌巢粮草，奠定了统一北方的基础。', sources=[('sanguozhi', '卷1《武帝纪》'), ('zztj', '卷63')], tags=['东汉末'], featured=True)
ev('chibi', '赤壁之战', 'war', '赤壁（今湖北赤壁）', 113.90, 29.72, 208, precision='year', summary='孙权、刘备联军在赤壁以火攻大破曹操水军，阻止曹操南下，奠定三国鼎立的基础。', sources=[('sanguozhi', '卷54《周瑜传》'), ('zztj', '卷65')], tags=['东汉末'], loc_note='赤壁古战场地望有蒲圻（今赤壁市）、黄州等说，本图取蒲圻说。', featured=True)
ev('caopi', '曹丕代汉，建立曹魏', 'politics', '洛阳（今河南洛阳）', 112.454, 34.619, 220, precision='year', summary='曹操去世后，曹丕逼汉献帝禅位，建立魏朝，定都洛阳，东汉灭亡。', sources=[('sanguozhi', '卷2《文帝纪》')], tags=['三国'])
ev('sunquan', '孙权称帝，定都建业', 'politics', '武昌（今湖北鄂州）', 114.884, 30.396, 229, precision='year', summary='孙权在武昌称帝，国号吴，同年稍后迁都建业。三国鼎立局面正式确立。', sources=[('sanguozhi', '卷47《吴主传》')], tags=['三国'], loc_note='称帝于武昌，旋迁建业；本点标示称帝地。')
ev('zhugeliang', '诸葛亮病逝五丈原', 'war', '五丈原（今陕西岐山）', 107.63, 34.32, 234, precision='year', summary='诸葛亮率蜀军第五次北伐，屯兵五丈原与司马懿相持百余日，八月病逝，遗命退军。', sources=[('sanguozhi', '卷35《诸葛亮传》')], tags=['三国'])
ev('jin-unify', '西晋灭吴，统一全国', 'war', '建业（今江苏南京）', 118.80, 32.06, 280, precision='year', summary='晋武帝六路伐吴，王濬楼船顺江而下，吴主孙皓投降，三国分立局面结束。', sources=[('jinshu', '卷3《武帝纪》'), ('jinshu', '卷42《王濬传》')], tags=['西晋'], featured=True)
ev('yongjia', '永嘉之乱：洛阳陷落', 'war', '洛阳（今河南洛阳）', 112.454, 34.619, 311, precision='year', summary='匈奴汉国军队攻破洛阳，晋怀帝被俘，大量士族与百姓南迁，史称“永嘉之乱”“衣冠南渡”。', sources=[('jinshu', '卷5《怀帝纪》'), ('zztj', '卷87')], tags=['西晋', '十六国'])
ev('feishui', '淝水之战', 'war', '淝水（今安徽寿县一带）', 116.78, 32.58, 383, precision='year', summary='东晋以八万北府兵大破前秦苻坚号称百万的大军，前秦迅速瓦解，北方再度分裂。', sources=[('jinshu', '卷79《谢玄传》'), ('zztj', '卷105')], tags=['东晋', '十六国'], featured=True)
ev('xiaowen', '北魏孝文帝迁都洛阳', 'politics', '洛阳（今河南洛阳）', 112.454, 34.619, 494, precision='year', summary='北魏孝文帝自平城迁都洛阳，推行改汉姓、易服冠、通婚姻、用汉语等改革，加速北魏政权与中原社会的融合。', sources=[('weishu', '卷7下《高祖纪下》')], tags=['南北朝', '改革'])
ev('sui-unify', '隋灭陈，结束南北分裂', 'war', '建康（今江苏南京）', 118.80, 32.06, 589, precision='year', summary='隋文帝命晋王杨广等率军渡江，攻占建康，俘陈后主，自西晋末年以来近三百年的南北分裂局面结束。', sources=[('suishu', '卷2《高祖纪下》')], tags=['隋'])
ev('grand-canal', '隋开大运河', 'economy', '洛阳（今河南洛阳）', 112.454, 34.619, 605, precision='year', summary='隋炀帝命开凿通济渠等，以洛阳为中心，北接涿郡、南达余杭，连接海河、黄河、淮河、长江、钱塘江五大水系。', sources=[('suishu', '卷3《炀帝纪上》')], tags=['隋', '运河', '水利'], date_note='仅标通济渠大规模开凿之年，运河系统为分段陆续建成。')
ev('xuanwumen', '玄武门之变', 'politics', '长安（今陕西西安）', 108.94, 34.34, 626, precision='year', summary='秦王李世民在长安宫城北门玄武门设伏，杀太子李建成、齐王李元吉，随后被立为太子并继位，是为唐太宗。', sources=[('zztj', '卷191'), ('xintangshu', '卷2《太宗本纪》')], tags=['唐'])
ev('wencheng', '文成公主入藏', 'politics', '逻些（今西藏拉萨）', 91.172, 29.652, 641, precision='year', summary='唐太宗以宗女文成公主嫁吐蕃赞普松赞干布，唐蕃和亲，中原的农桑、医药、历法、工艺等进一步传入吐蕃。', sources=[('jiutangshu', '卷196上《吐蕃传上》'), ('xintangshu', '卷216上《吐蕃传上》')], tags=['唐', '唐蕃'])
ev('anshi', '安史之乱爆发', 'war', '范阳（今北京一带）', 116.40, 39.90, 755, precision='year', summary='平卢、范阳、河东三镇节度使安禄山以讨杨国忠为名在范阳起兵，攻陷洛阳、长安。叛乱持续八年，唐朝由盛转衰。', sources=[('jiutangshu', '卷200上《安禄山传》'), ('zztj', '卷217')], tags=['唐'], featured=True)
ev('mawei', '马嵬驿之变', 'politics', '马嵬驿（今陕西兴平西）', 108.31, 34.31, 756, precision='year', summary='安史之乱中，唐玄宗逃往蜀地，行至马嵬驿，禁军哗变，杀杨国忠，逼玄宗赐死杨贵妃。', sources=[('jiutangshu', '卷9《玄宗本纪下》'), ('zztj', '卷218')], tags=['唐'])
ev('liangshui', '杨炎推行两税法', 'economy', '长安（今陕西西安）', 108.94, 34.34, 780, precision='year', summary='唐德宗采纳杨炎建议，废租庸调制，改行两税法，按户等与田亩分夏秋两次征税，是中国古代赋税制度的重要转折。', sources=[('jiutangshu', '卷118《杨炎传》')], tags=['唐', '经济'])
ev('huangchao', '黄巢军攻入长安', 'war', '长安（今陕西西安）', 108.94, 34.34, 880, precision='year', summary='黄巢率起义军攻入长安，建立大齐政权。唐僖宗逃往成都，唐朝中央统治进一步瓦解。', sources=[('jiutangshu', '卷200下《黄巢传》'), ('zztj', '卷254')], tags=['唐末'], date_note='《资治通鉴》系于广明元年（880）十二月；公历已入881年1月。本系统按传统纪年标作880年，待后续按日换算。')
ev('zhuwen', '朱温代唐，建立后梁', 'politics', '开封（今河南开封）', 114.308, 34.797, 907, precision='year', summary='宣武军节度使朱温逼唐哀帝禅位，建立后梁，定都开封，唐朝灭亡，五代十国开始。', sources=[('jiuwudaishi', '卷1《梁书·太祖纪》'), ('zztj', '卷266')], tags=['五代十国'], loc_note='朱温在开封称帝，后梁都开封。')
ev('chenqiao', '陈桥兵变，北宋建立', 'politics', '陈桥驿（今河南开封东北）', 114.48, 34.95, 960, precision='year', summary='后周殿前都点检赵匡胤在陈桥驿被拥立为帝，建立宋朝，随后接受周恭帝禅位，定都开封。', sources=[('songshi', '卷1《太祖本纪》')], tags=['北宋'])
ev('chanyuan', '澶渊之盟', 'politics', '澶州（今河南濮阳）', 115.03, 35.76, 1005, precision='year', summary='宋辽在澶州订盟：宋每年向辽输银十万两、绢二十万匹，双方约为兄弟之国，各守疆界。此后宋辽长期维持和平。', sources=[('songshi', '卷7《真宗本纪》'), ('songshi', '卷281《寇准传》')], tags=['北宋', '辽'])
ev('wanganshi', '王安石变法', 'politics', '开封（今河南开封）', 114.308, 34.797, 1069, precision='year', summary='宋神宗任用王安石为参知政事，推行青苗、募役、农田水利、保甲、市易等新法，以富国强兵。变法引起长期党争。', sources=[('songshi', '卷327《王安石传》')], tags=['北宋', '改革'])
ev('jingkang', '靖康之变', 'war', '开封（今河南开封）', 114.308, 34.797, 1127, precision='year', summary='金军攻破开封，俘宋徽宗、宋钦宗及宗室、大臣等北去，北宋灭亡。康王赵构南渡建立南宋。', sources=[('songshi', '卷23《钦宗本纪》')], tags=['北宋', '金'], featured=True)
ev('shaoxing', '绍兴和议', 'politics', '临安（今浙江杭州）', 120.16, 30.27, 1141, precision='year', summary='南宋与金订立和议，宋向金称臣、纳贡，双方东以淮水、西以大散关为界。岳飞于同年稍后被杀害。', sources=[('songshi', '卷29《高宗本纪六》'), ('jinshi', '卷4《熙宗本纪》')], tags=['南宋', '金'])
ev('caizhou', '蒙古灭金', 'war', '蔡州（今河南汝南）', 114.36, 33.00, 1234, precision='year', summary='蒙古与南宋联军攻破蔡州，金哀宗自缢，金朝灭亡。此后蒙古与南宋直接对峙。', sources=[('songshi', '卷41《理宗本纪一》'), ('yuanshi', '卷2《太宗本纪》')], tags=['金', '蒙古'])
ev('yuan-founded', '忽必烈定国号“大元”', 'politics', '大都（今北京）', 116.40, 39.90, 1271, precision='year', summary='忽必烈取《易经》“大哉乾元”之义，定国号为大元，次年定都大都。', sources=[('yuanshi', '卷7《世祖本纪四》')], tags=['元'])
ev('yamen', '崖山海战，南宋灭亡', 'war', '崖山（今广东江门新会）', 113.05, 22.25, 1279, precision='year', summary='宋元崖山海战，宋军大败，陆秀夫背负幼帝赵昺投海，南宋灭亡，元朝完成全国统一。', sources=[('songshi', '卷47《瀛国公本纪》'), ('yuanshi', '卷127《张弘范传》')], tags=['南宋', '元'])
ev('red-turban', '红巾军起义', 'war', '颍州（今安徽阜阳）', 115.82, 32.90, 1351, precision='year', summary='韩山童、刘福通等以“明王出世”为号召，在颍州发动红巾军起义，元末群雄并起。', sources=[('yuanshi', '卷42《顺帝本纪五》'), ('mingshi', '卷1《太祖本纪一》')], tags=['元末'])
ev('ming-founded', '朱元璋称帝，明朝建立', 'politics', '应天（今江苏南京）', 118.80, 32.06, 1368, precision='year', summary='朱元璋在应天称帝，国号大明，年号洪武。同年明军攻入大都，元顺帝北逃。', sources=[('mingshi', '卷2《太祖本纪二》')], tags=['明'], original_date='洪武元年正月')
ev('zhenghe', '郑和下西洋', 'politics', '刘家港（今江苏太仓）', 121.10, 31.45, 1405, precision='year', summary='明成祖命郑和率庞大船队自刘家港出发，七下西洋，最远到达非洲东海岸和红海沿岸，是中国古代规模最大的远洋航行。', sources=[('mingshi', '卷304《郑和传》')], tags=['明', '航海'], featured=True, original_date='永乐三年六月')
ev('move-capital', '明朝迁都北京', 'politics', '北京（今北京）', 116.40, 39.90, 1421, precision='year', summary='明成祖营建北京宫殿、城垣，正式迁都北京，以南京为留都，形成两京制度。', sources=[('mingshi', '卷7《成祖本纪三》')], tags=['明'])
ev('tumu', '土木堡之变', 'war', '土木堡（今河北怀来东南）', 115.54, 40.42, 1449, precision='year', summary='明英宗亲征瓦剌，在土木堡被也先军队围困并俘虏，随行重臣多死，明朝京师震动。', sources=[('mingshi', '卷10《英宗本纪前》')], tags=['明', '瓦剌'], original_date='正统十四年八月')
ev('sarhu', '萨尔浒之战', 'war', '萨尔浒（今辽宁抚顺东）', 124.05, 41.88, 1619, precision='year', summary='努尔哈赤率后金军集中兵力、各个击破，大败分路进攻的明军，明朝在辽东转入守势。', sources=[('mingshi', '卷21《神宗本纪二》'), ('qingshigao', '卷1《太祖本纪》')], tags=['明', '后金'], featured=True, original_date='万历四十七年三月')
ev('beijing-1644', '李自成攻入北京，明亡', 'war', '北京（今北京）', 116.40, 39.90, 1644, 4, 25, precision='day', summary='李自成大顺军攻入北京，明思宗朱由检自缢于煤山，明朝灭亡。', sources=[('mingshi', '卷24《庄烈帝本纪二》')], tags=['明末'], date_note='公历日期依常见中西历对照；传统纪年为崇祯十七年三月十九日。', original_date='崇祯十七年三月')
ev('qing-entry', '清军入关', 'war', '山海关（今河北秦皇岛）', 119.75, 40.01, 1644, precision='year', summary='吴三桂引清军入关，多尔衮率清军在山海关一带击败李自成军，随后进驻北京。', sources=[('qingshigao', '卷4《世祖本纪一》')], tags=['清'], date_note='山海关之战与清军入关为同一年的连续事件，本图仅系年。')
ev('zheng-taiwan', '郑成功收复台湾', 'war', '热兰遮城（今台湾台南）', 120.20, 22.99, 1662, precision='year', summary='郑成功击败荷兰东印度公司军队，围攻热兰遮城，荷兰殖民者投降，台湾重回中国版图。', sources=[('qingshigao', '卷224《郑成功传》')], tags=['明郑', '台湾'])
ev('qing-taiwan', '清统一台湾', 'politics', '澎湖（今台湾澎湖）', 119.57, 23.57, 1683, precision='year', summary='福建水师提督施琅在澎湖海战大败郑军刘国轩部，郑克塽降清，清朝统一台湾，次年在台设府。', sources=[('qingshigao', '卷260《施琅传》')], tags=['清', '台湾'])
ev('nerchinsk', '中俄签订《尼布楚条约》', 'politics', '尼布楚（今俄罗斯涅尔琴斯克）', 116.58, 51.98, 1689, 9, 7, precision='day', summary='清朝与沙俄签订《尼布楚条约》，划定外兴安岭—格尔必齐河—额尔古纳河一线东段边界，是清朝与欧洲国家签订的第一个边界条约。', sources=[('qingshigao', '卷7《圣祖本纪二》'), ('britannica_nerchinsk', 'Treaty of Nerchinsk')], tags=['清', '中俄关系'])

# ---------------- 晚清 ----------------
ev('humen', '虎门销烟', 'politics', '虎门（今广东东莞）', 113.673, 22.815, 1839, 6, 3, precision='month', summary='钦差大臣林则徐在广东开展禁烟，将收缴的鸦片在虎门海滩当众销毁，自6月3日开始，至6月25日结束。', sources=[('qingshigao', '卷369《林则徐传》'), ('lin_zexu_ji', '禁烟奏稿、日记')], tags=['清', '鸦片'], date_note='6月3日为销烟开始日；结束日为6月25日。', featured=True)
ev('opium-war', '第一次鸦片战争', 'war', '广州（今广东广州）', 113.26, 23.13, 1840, precision='year', summary='英国以虎门销烟等为借口发动侵华战争。清军在广东、福建、浙江、江苏等地屡战屡败，1842年被迫签订《南京条约》。', sources=[('qingshigao', '《宣宗本纪》'), ('britannica_opiumwars', 'First Opium War')], tags=['清', '鸦片战争', '近代'], featured=True)
ev('nanjing-treaty', '中英《南京条约》', 'politics', '南京（今江苏南京）', 118.80, 32.06, 1842, 8, 29, precision='day', summary='清廷被迫与英国签订《南京条约》，割让香港岛、开放五口通商、赔款并协定关税。中国开始沦为半殖民地半封建社会。', sources=[('britannica_nanjing', 'Treaty of Nanking'), ('qingshigao', '《宣宗本纪》')], tags=['清', '不平等条约', '近代'])
ev('jintian', '太平天国金田起义', 'war', '金田村（今广西桂平）', 110.08, 23.45, 1851, 1, 11, precision='day', summary='洪秀全率拜上帝会会众在广西金田村起义，建号太平天国，随后转战广西、湖南、湖北，定都南京。', sources=[('qingshigao', '卷20《文宗本纪》'), ('britannica_taiping', 'Taiping Rebellion')], tags=['清', '太平天国'], featured=True)
ev('summer-palace', '英法联军火烧圆明园', 'war', '北京（今北京）', 116.30, 40.00, 1860, 10, precision='month', summary='第二次鸦片战争中，英法联军攻入北京，占据并焚毁圆明园，大量文物珍宝被劫掠。', sources=[('qingshigao', '《文宗本纪》'), ('britannica_opiumwars', 'Second Opium War')], tags=['清', '第二次鸦片战争'], date_note='焚毁发生在1860年10月，具体日期诸说不一，本图仅标月份。')
ev('self-strengthening', '洋务运动', 'economy', '北京/上海/天津等地', 116.40, 39.90, 1861, to=(1894,), precision='range', summary='清廷部分官僚以“自强”“求富”为口号，兴办近代军事工业、民用企业、新式学堂、电报与海军，开启中国早期现代化。甲午战败标志其阶段性失败。', sources=[('qingshigao', '《文宗本纪》《穆宗本纪》《德宗本纪》'), ('britannica_selfstrengthening', 'Self-Strengthening Movement')], tags=['清', '近代化'], date_note='以1861年总理各国事务衙门设立为起点，以1894年甲午战争爆发为下限。')
ev('sino-japanese', '甲午战争爆发', 'war', '丰岛海域（今韩国牙山湾外）', 126.25, 36.95, 1894, 7, 25, precision='day', summary='日本海军在丰岛海域袭击清军运兵船，甲午战争爆发。此战中北洋海军全军覆没，清朝被迫签订《马关条约》。', sources=[('qingshigao', '《德宗本纪》'), ('britannica_1st_sinojapanese', 'First Sino-Japanese War')], tags=['清', '甲午战争', '日本侵华'], featured=True)
ev('shimonoseki', '中日《马关条约》', 'politics', '马关（今日本下关）', 130.941, 33.958, 1895, 4, 17, precision='day', summary='清廷全权大臣李鸿章与日本签订《马关条约》，承认朝鲜“独立”，割让台湾全岛及附属岛屿、澎湖列岛、辽东半岛，赔款白银二亿两，增开沙市、重庆、苏州、杭州为商埠。', sources=[('britannica_shimonoseki', 'Treaty of Shimonoseki'), ('qingshigao', '《德宗本纪》')], tags=['清', '不平等条约', '日本侵华', '台湾'], featured=True)
ev('hundred-days', '戊戌变法（百日维新）', 'politics', '北京（今北京）', 116.40, 39.90, 1898, 6, 11, to=(1898, 9, 21), precision='range', summary='光绪帝在康有为、梁启超等推动下颁布一系列改革诏令，涉及官制、教育、实业、军事等。慈禧太后发动政变，变法仅历103天即告失败。', sources=[('qingshigao', '《德宗本纪》'), ('britannica_hundreddays', 'Hundred Days of Reform')], tags=['清', '戊戌变法'], date_note='自1898年6月11日颁布《明定国是诏》至9月21日政变。', featured=True)
ev('boxer', '八国联军攻入北京', 'war', '北京（今北京）', 116.40, 39.90, 1900, 8, 14, precision='day', summary='义和团运动兴起后，英、美、法、德、俄、日、意、奥八国联军侵华，攻入北京。慈禧太后挟光绪帝西逃。', sources=[('qingshigao', '《德宗本纪》'), ('britannica_boxer', 'Boxer Rebellion')], tags=['清', '八国联军', '日本侵华', '俄国侵华'])
ev('xinchou', '《辛丑条约》', 'politics', '北京（今北京）', 116.40, 39.90, 1901, 9, 7, precision='day', summary='清廷与十一国签订《辛丑条约》，赔款白银4.5亿两，划定使馆界，拆除大沽炮台，禁止中国人民反帝，改总理衙门为外务部。中国完全陷入半殖民地半封建社会的深渊。', sources=[('britannica_boxerprotocol', 'Boxer Protocol'), ('qingshigao', '《德宗本纪》')], tags=['清', '不平等条约'])
ev('keju-abolished', '废除科举制度', 'politics', '北京（今北京）', 116.40, 39.90, 1905, precision='year', summary='清廷诏令自丙午科起停止乡试、会试，延续一千三百余年的科举制度走向终结，新式学堂与留学教育加速发展。', sources=[('qingshigao', '《德宗本纪》')], tags=['清', '教育'])
ev('wuchang', '武昌起义', 'war', '武昌（今湖北武汉）', 114.30, 30.553, 1911, 10, 10, precision='day', summary='湖北新军中的革命党人在武昌发动起义，占领楚望台军械库，成立湖北军政府。各省纷纷响应，清朝统治迅速瓦解。', sources=[('qingshigao', '卷25《宣统皇帝本纪》'), ('britannica_xinhai', 'Chinese Revolution of 1911')], tags=['清', '辛亥革命'], featured=True)
ev('roc-founded', '中华民国成立', 'politics', '南京（今江苏南京）', 118.80, 32.06, 1912, 1, 1, precision='day', summary='孙中山在南京宣誓就任中华民国临时大总统，宣告中华民国成立，改用阳历。', sources=[('britannica_xinhai', 'Chinese Revolution of 1911')], tags=['中华民国'])
ev('qing-abdication', '清帝退位', 'politics', '北京（今北京）', 116.40, 39.90, 1912, 2, 12, precision='day', summary='隆裕太后颁布清帝退位诏书，宣布溥仪退位，授权袁世凯组织临时共和政府。清朝灭亡，两千余年帝制结束。', sources=[('qingshigao', '卷25《宣统皇帝本纪》')], tags=['清', '中华民国'])
ev('may-fourth', '五四运动', 'culture', '北京（今北京）', 116.40, 39.90, 1919, 5, 4, precision='day', summary='北京学生因巴黎和会决定将德国在山东的权益转交日本，举行游行示威，提出“外争主权，内除国贼”等口号。运动迅速扩展为全国性的反帝爱国运动与新文化运动。', sources=[('gov_2019_may4', '纪念五四运动100周年大会讲话'), ('britannica_mayfourth', 'May Fourth Movement')], tags=['民国', '新文化运动', '日本侵华'], featured=True)
ev('cpc-founded', '中国共产党成立', 'politics', '上海（今上海）', 121.476, 31.220, 1921, 7, 23, precision='day', summary='中国共产党第一次全国代表大会在上海法租界望志路106号开幕，最后一天会议转移到浙江嘉兴南湖游船上举行，宣告中国共产党成立。', sources=[('gov_century', '1921年7月23日条')], tags=['民国', '中共'])
ev('mukden', '九一八事变', 'war', '沈阳（今辽宁沈阳）', 123.431, 41.805, 1931, 9, 18, precision='day', summary='日本关东军炸毁沈阳北郊柳条湖附近南满铁路路轨，反诬中国军队所为，随即进攻东北军驻地北大营和沈阳城。东北三省相继沦陷。', sources=[('gov_century', '1931年9月18日条')], tags=['民国', '抗日战争', '日本侵华', '东北'], featured=True)
ev('long-march', '中国工农红军长征', 'war', '于都（今江西于都）', 115.415, 25.952, 1934, 10, to=(1936, 10), precision='range', summary='中央红军从江西于都等地出发，历经四渡赤水、巧渡金沙江、强渡大渡河、飞夺泸定桥、翻雪山过草地，1935年10月到达陕北吴起镇；1936年10月三大主力红军在甘肃会宁等地会师。', sources=[('gov_century', '1934年10月—1936年10月条'), ('britannica_longmarch', 'Long March')], tags=['民国', '红军'], date_note='起止月份取中央红军出发与三大主力会师的大致时段。', featured=True)
ev('marco-polo', '七七事变（卢沟桥事变）', 'war', '卢沟桥（今北京丰台）', 116.213, 39.849, 1937, 7, 7, precision='day', summary='日军在北平西南卢沟桥附近演习时借口一名士兵失踪，要求进入宛平城搜查，遭拒后向中国守军开枪并炮轰宛平城。中国全民族抗战由此开始。', sources=[('gov_century', '1937年7月7日条')], tags=['民国', '抗日战争', '日本侵华'], featured=True)
ev('nanjing-massacre', '南京大屠杀', 'war', '南京（今江苏南京）', 118.80, 32.06, 1937, 12, 13, precision='day', summary='日军侵占南京后，在长达六周的时间内，对南京市民和放下武器的中国士兵进行大规模屠杀、强奸、抢劫和纵火。', sources=[('gov_century', '1937年12月13日条'), ('zgkrzs', '关于南京大屠杀的章节')], tags=['民国', '抗日战争', '日本侵华'], featured=True)
ev('wwii-end', '日本签署投降书，二战结束', 'politics', '东京湾（今日本东京湾）', 139.75, 35.30, 1945, 9, 2, precision='day', summary='日本外相重光葵、参谋总长梅津美治郎在东京湾美国海军“密苏里”号战列舰上签署投降书。中国将9月3日定为中国人民抗日战争胜利纪念日。', sources=[('gov_century', '1945年9月2日条')], tags=['民国', '抗日战争', '二战', '日本侵华'], featured=True)
ev('prc-founded', '中华人民共和国成立', 'politics', '北京（今北京）', 116.40, 39.90, 1949, 10, 1, precision='day', summary='毛泽东在天安门城楼宣告中华人民共和国中央人民政府成立。此前中国人民政治协商会议第一届全体会议于9月21日至30日在北平召开。', sources=[('gov_century', '1949年10月1日条')], tags=['中华人民共和国'], featured=True)
ev('korean-war', '中国人民志愿军入朝作战', 'war', '安东（今辽宁丹东）', 124.40, 40.13, 1950, 10, 19, precision='day', summary='中国人民志愿军跨过鸭绿江赴朝鲜半岛作战。1953年7月27日，朝鲜停战协定在板门店签字。', sources=[('gov_century', '1950年10月19日、1953年7月27日条')], tags=['中华人民共和国', '抗美援朝'], loc_note='以志愿军跨江地点安东（今丹东）标示。')
ev('first-five-year', '第一个五年计划', 'economy', '北京（今北京）', 116.40, 39.90, 1953, to=(1957,), precision='range', summary='中国实施第一个五年计划，集中力量建设以苏联援建的156项重点工程为中心的工业体系，为社会主义工业化奠定初步基础。', sources=[('gov_century', '1953—1957年条')], tags=['中华人民共和国', '经济建设'])
ev('great-leap', '“大跃进”与人民公社化运动', 'politics', '北京（今北京）', 116.40, 39.90, 1958, to=(1960,), precision='range', summary='1958年发动“大跃进”和农村人民公社化运动，出现高指标、瞎指挥、浮夸风等严重失误，国民经济遭遇严重困难。1961年起实行“调整、巩固、充实、提高”方针。', sources=[('gov_century', '1958—1961年条')], tags=['中华人民共和国'], date_note='以1958年运动全面发动至1960年冬中央开始纠正“左”倾错误为大致时段。')
ev('first-atomic-bomb', '中国第一颗原子弹爆炸成功', 'science', '罗布泊（今新疆罗布泊）', 90.06, 40.52, 1964, 10, 16, precision='day', summary='中国在新疆罗布泊核试验场成功爆炸第一颗原子弹，成为世界上第五个拥有核武器的国家。', sources=[('gov_century', '1964年10月16日条')], tags=['中华人民共和国', '科技'], featured=True)
ev('cultural-revolution', '“文化大革命”', 'politics', '北京（今北京）', 116.40, 39.90, 1966, 5, to=(1976, 10), precision='range', summary='1966年5月中共中央政治局扩大会议通过《五一六通知》，“文化大革命”全面发动。1976年10月粉碎“四人帮”，历时十年的内乱结束。1981年《关于建国以来党的若干历史问题的决议》对其作出彻底否定的评价。', sources=[('gov_century', '1966—1976年条')], tags=['中华人民共和国'], date_note='以1966年5月《五一六通知》至1976年10月粉碎“四人帮”为大致时段。')
ev('un-seat', '恢复中国在联合国的合法席位', 'politics', '纽约（今美国纽约）', -74.006, 40.7128, 1971, 10, 25, precision='day', summary='联合国大会第26届会议通过第2758号决议，恢复中华人民共和国在联合国的一切合法权利，承认中华人民共和国政府是中国在联合国的唯一合法代表。', sources=[('gov_century', '1971年10月25日条')], tags=['中华人民共和国', '外交'])
ev('tangshan', '唐山大地震', 'disaster', '唐山（今河北唐山）', 118.18, 39.63, 1976, 7, 28, precision='day', summary='河北省唐山市发生里氏7.8级强烈地震，造成重大人员伤亡和财产损失。', sources=[('gov_century', '1976年7月28日条')], tags=['中华人民共和国', '灾害'], loc_note='震中位于唐山市区。')
ev('third-plenum', '中共十一届三中全会', 'politics', '北京（今北京）', 116.40, 39.90, 1978, 12, 18, precision='day', summary='全会重新确立解放思想、实事求是的思想路线，作出把党和国家工作中心转移到经济建设上来、实行改革开放的历史性决策。', sources=[('gov_century', '1978年12月18日条')], tags=['中华人民共和国', '改革开放'], featured=True)
ev('shenzhen-city', '深圳建市', 'city', '深圳（今广东深圳）', 114.058, 22.543, 1979, 3, 5, precision='day', summary='国务院批复同意宝安县改设为深圳市，以宝安县行政区域为深圳市行政区域。', sources=[('shenzhen_history', '宝安县“五立五撤”')], tags=['中华人民共和国', '城市'], date_note='1979年3月5日国务院批复；同年3月22日深圳市革命委员会成立。')
ev('sez', '设立经济特区', 'economy', '深圳（今广东深圳）', 114.058, 22.543, 1980, 8, 26, precision='day', summary='第五届全国人大常委会批准在广东省深圳、珠海、汕头和福建省厦门设置经济特区，实行特殊经济政策与管理体制。', sources=[('gov_century', '1980年8月26日条')], tags=['中华人民共和国', '改革开放'])
ev('southern-tour', '邓小平南方谈话', 'economy', '深圳（今广东深圳）', 114.058, 22.543, 1992, 1, 19, precision='day', summary='邓小平视察武昌、深圳、珠海、上海等地并发表重要谈话，强调坚持党的基本路线，抓住时机发展自己，更大胆地改革开放。', sources=[('gov_century', '1992年1月18日—2月21日条')], tags=['中华人民共和国', '改革开放'], loc_note='谈话行程包括武昌、深圳、珠海、上海等地，本点以深圳标示。')
ev('hk-return', '香港回归', 'politics', '香港（今中国香港）', 114.169, 22.319, 1997, 7, 1, precision='day', summary='中英两国政府香港政权交接仪式举行，中国对香港恢复行使主权，设立香港特别行政区，实行“一国两制”。', sources=[('gov_century', '1997年7月1日条')], tags=['中华人民共和国', '香港'])
ev('macau-return', '澳门回归', 'politics', '澳门（今中国澳门）', 113.543, 22.199, 1999, 12, 20, precision='day', summary='中葡两国政府澳门政权交接仪式举行，中国对澳门恢复行使主权，设立澳门特别行政区。', sources=[('gov_century', '1999年12月20日条')], tags=['中华人民共和国', '澳门'])
ev('wto', '中国加入世界贸易组织', 'economy', '北京（今北京）', 116.40, 39.90, 2001, 12, 11, precision='day', summary='中国正式成为世界贸易组织第143个成员，标志着中国对外开放进入新阶段。', sources=[('gov_century', '2001年12月11日条')], tags=['中华人民共和国', '对外开放'])
ev('shenzhou-5', '神舟五号载人飞行成功', 'science', '酒泉卫星发射中心（今甘肃酒泉）', 100.291, 40.963, 2003, 10, 15, precision='day', summary='神舟五号载人飞船在酒泉卫星发射中心发射升空，杨利伟成为中国首位进入太空的航天员，次日安全返回。', sources=[('gov_century', '2003年10月15日条')], tags=['中华人民共和国', '航天'], featured=True)
ev('wenchuan', '汶川大地震', 'disaster', '汶川（今四川汶川）', 103.59, 31.48, 2008, 5, 12, precision='day', summary='四川省汶川县发生里氏8.0级特大地震，造成重大人员伤亡和财产损失。', sources=[('gov_century', '2008年5月12日条')], tags=['中华人民共和国', '灾害'], loc_note='震中位于汶川县映秀镇一带。')
ev('beijing-olympics', '北京夏季奥运会开幕', 'culture', '北京（今北京）', 116.40, 39.90, 2008, 8, 8, precision='day', summary='第29届夏季奥林匹克运动会在北京国家体育场开幕。', sources=[('gov_century', '2008年8月8日条')], tags=['中华人民共和国', '体育'])
ev('shanghai-expo', '上海世博会开幕', 'culture', '上海（今上海）', 121.49, 31.19, 2010, 5, 1, precision='day', summary='中国2010年上海世界博览会开幕，主题为“城市，让生活更美好”，是首次在发展中国家举办的综合类世博会。', sources=[('gov_century', '2010年5月1日条')], tags=['中华人民共和国', '世博会'])
ev('poverty-alleviation', '脱贫攻坚战取得全面胜利', 'politics', '北京（今北京）', 116.40, 39.90, 2021, 2, 25, precision='day', summary='全国脱贫攻坚总结表彰大会举行，宣告现行标准下农村贫困人口全部脱贫、贫困县全部摘帽，绝对贫困问题得到历史性解决。', sources=[('gov_century', '2021年2月25日条')], tags=['中华人民共和国'], date_note='以总结表彰大会宣告全面胜利之日标示。')
ev('beijing-winter-olympics', '北京冬季奥运会开幕', 'culture', '北京（今北京）', 116.40, 39.90, 2022, 2, 4, precision='day', summary='第24届冬季奥林匹克运动会在北京国家体育场开幕，北京成为全球首个“双奥之城”。', sources=[('gov_2022_olympics', '北京冬奥会开幕式')], tags=['中华人民共和国', '体育'])
ev('change6', '嫦娥六号实现月球背面采样返回', 'science', '四子王旗（今内蒙古四子王旗）', 111.68, 42.52, 2024, 6, 25, precision='day', summary='嫦娥六号返回器携带月球背面样品在内蒙古四子王旗预定区域着陆，任务取得圆满成功，实现世界首次月球背面采样返回。', sources=[('cnsa_change6', '嫦娥六号任务圆满成功')], tags=['中华人民共和国', '航天'], featured=True)
ev('vday80', '纪念抗战胜利80周年大会', 'politics', '北京（今北京）', 116.40, 39.90, 2025, 9, 3, precision='day', summary='纪念中国人民抗日战争暨世界反法西斯战争胜利80周年大会在北京天安门广场举行。', sources=[('xinhua_2025_vday', '纪念大会在京隆重举行')], tags=['中华人民共和国'], date_note='2025年其余重要历史事件尚待后续版本补充。')

# ---------------- 黄河 / 运河 专题事件 ----------------
ev('yellow-602', '黄河宿胥口改道（传统记载）', 'river', '宿胥口（今河南浚县、滑县间）', 114.55, 35.68, -602, precision='year', approx=False,
   summary='《汉书·沟洫志》载“周定王五年，河徙”，传统上视为黄河下游有明确记载的第一次大改道。具体年代、决口地点与河道走向，现代研究仍有争议。', sources=[('hanshu', '卷29《沟洫志》')], tags=['黄河', '改道'], date_note='传统纪年；具体年份与河道走向有争议，本图仅作示意。', loc_note='故道地望说法不一，本点为示意。')
ev('wangjing-river', '王景治河', 'river', '荥阳—千乘（今河南、山东黄河下游）', 113.38, 34.79, 69, to=(70,), precision='range', summary='东汉明帝命王景、王吴治理黄河，筑堤自荥阳至千乘入海，此后黄河下游出现相对安流的局面。', sources=[('houhanshu', '卷76《循吏列传·王景》')], tags=['黄河', '水利', '东汉'], date_note='治河工程大致在永平十二年至十三年（69—70）。')
ev('shanghu-1048', '商胡埽决口，黄河北流', 'river', '澶州商胡埽（今河南濮阳东）', 115.20, 35.76, 1048, precision='year', summary='北宋庆历八年，黄河在澶州商胡埽决口，河道向北改道，经河北平原入海，是为“北流”。此后宋廷在“北流”“东流”之间反复争论与筑堤。', sources=[('songshi', '卷91《河渠志一》')], tags=['黄河', '改道', '北宋'])
ev('ducong-1128', '杜充决河，黄河南流夺淮', 'river', '滑州（今河南滑县）', 114.52, 35.58, 1128, precision='year', summary='南宋建炎二年，东京留守杜充为阻金军，在滑州决开黄河。黄河由泗水入淮，形成长期南流夺淮的局面。', sources=[('songshi', '卷25《高宗本纪二》')], tags=['黄河', '改道', '南宋'])
ev('yangwu-1194', '阳武决口，黄河夺淮固定化', 'river', '阳武（今河南原阳）', 113.97, 35.05, 1194, precision='year', summary='金明昌五年，黄河在阳武决口，经封丘、长垣、砀山至徐州入泗夺淮入海。此后数百年间，黄河南流成为主流格局，深刻改变黄淮海平原的水系与聚落。', sources=[('jinshi', '卷27《河渠志》'), ('resci_river', '黄河下游改道与夺淮入海')], tags=['黄河', '改道', '金'], featured=True)
ev('tongwaxiang', '铜瓦厢决口，黄河改道北流', 'river', '兰阳铜瓦厢（今河南兰考东坝头）', 114.97, 34.92, 1855, 8, 1, precision='day', summary='咸丰五年，黄河在兰阳铜瓦厢决口，先向西北后折东北，夺山东大清河入渤海，结束七百余年夺淮入海的局面，形成今日黄河下游河道的基本走向，并塑造现代黄河三角洲。', sources=[('yrcc_plan', '河道概况'), ('yrcc_kaifeng', '铜瓦厢决口'), ('kepu_river', '黄河下游河道变迁')], tags=['黄河', '改道', '清'], featured=True)
ev('huayuankou-1938', '花园口决堤，黄河再次南流', 'river', '郑州花园口（今河南郑州）', 113.67, 34.90, 1938, 6, 9, precision='day', summary='抗日战争期间，国民政府为阻滞日军西进，在郑州花园口炸开黄河大堤，黄河改道经颍河、涡河入淮，形成大片黄泛区，直至1947年才堵复归故。', sources=[('yrcc_plan', '1938—1947年黄河改道南流'), ('kepu_river', '花园口决堤与堵复')], tags=['黄河', '改道', '民国'], featured=True)
ev('huayuankou-1947', '花园口堵复，黄河回归今道', 'river', '郑州花园口（今河南郑州）', 113.67, 34.90, 1947, 3, 15, precision='day', summary='花园口口门堵复工程完成，黄河回归1855年铜瓦厢改道后形成的河道，经山东入渤海。', sources=[('yrcc_plan', '1947年花园口口门堵复'), ('kepu_river', '黄河下游河道变迁')], tags=['黄河', '改道', '民国'])

try:
    from classical_events import add_all as _add_classical_events
    _add_classical_events(ev)
except ImportError as exc:
    raise SystemExit('missing tools/classical_events.py: ' + str(exc))

try:
    from ming_events import add_all as _add_ming_events
    _add_ming_events(ev)
except ImportError as exc:
    raise SystemExit('missing tools/ming_events.py: ' + str(exc))

try:
    from modern_events import add_all as _add_modern_events
    _add_modern_events(ev)
except ImportError as exc:
    raise SystemExit('missing tools/modern_events.py: ' + str(exc))

try:
    from europe_events import add_all as _add_europe_events, apply_contact_tags as _apply_europe_contact_tags
    _add_europe_events(ev)
    _apply_europe_contact_tags(E)
except ImportError as exc:
    raise SystemExit('missing tools/europe_events.py: ' + str(exc))

try:
    from korea_events import add_all as _add_korea_events, apply_korea_tags as _apply_korea_tags
    _add_korea_events(ev)
    _apply_korea_tags(E)
except ImportError as exc:
    raise SystemExit('missing tools/korea_events.py: ' + str(exc))

try:
    from japan_events import add_all as _add_japan_events, apply_japan_tags as _apply_japan_tags
    _add_japan_events(ev)
    _apply_japan_tags(E)
except ImportError as exc:
    raise SystemExit('missing tools/japan_events.py: ' + str(exc))

try:
    from southeast_events import add_all as _add_southeast_events, apply_southeast_tags as _apply_southeast_tags
    _add_southeast_events(ev)
    _apply_southeast_tags(E)
except ImportError as exc:
    raise SystemExit('missing tools/southeast_events.py: ' + str(exc))

try:
    from china_supplement_events import add_all as _add_china_supplement_events
    _add_china_supplement_events(ev)
except ImportError as exc:
    raise SystemExit('missing tools/china_supplement_events.py: ' + str(exc))

try:
    from world_events import add_all as _add_world_events
    _add_world_events(ev)
except ImportError as exc:
    raise SystemExit('missing tools/world_events.py: ' + str(exc))

try:
    from display_delay import apply_display_delays
    apply_display_delays(E)
except ImportError as exc:
    raise SystemExit('missing tools/display_delay.py: ' + str(exc))

out = {'meta': {'title': '山河纪年 · 编年史事', 'version': '0.12.0', 'dateConvention': '年份以历史纪年书写，负数为公元前；月、日未知时留空，不以默认值冒充史实。', 'sourceNote': '每条史事至少列出一项来源；月日不详者仅作年或月定位，并在 dateNote 中说明。'}, 'events': E}
json.dump(out, open(os.path.join(ROOT,'data','events.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('events', len(E))
from collections import Counter
print(Counter(e['category'] for e in E))
print(Counter(e['precision'] for e in E))

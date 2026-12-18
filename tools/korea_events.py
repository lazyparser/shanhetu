#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""朝鲜半岛史与中韩关系事件模块。

“朝鲜半岛”用于标记半岛自身的历史节点，“中韩关系”用于标记中国政权
与朝鲜半岛政权之间的战争、册封、使团、援助等接触。主历史时间轴仍止于
1949年；朝鲜战争及半岛后期历史只在既有原始数据中保留或不在本版编年显示。
"""


def add_all(ev):
    K = '朝鲜半岛'
    CK = '中韩关系'

    # ---------------- 古朝鲜至三国 ----------------
    ev('gojoseon-legacy', '古朝鲜（传统纪年至前108年）', 'politics', '王险城（今朝鲜平壤一带）', 125.75, 39.02, -2070, to=(-108,), precision='range', approx=True,
       summary='《三国遗事》将古朝鲜的起源追溯到檀君，传统纪年前2333年；历史学界通常把古朝鲜视为公元前一千纪至前108年的朝鲜半岛北部政治体。本图受主时间轴起点限制，只显示前2070年至前108年的部分。',
       sources=[('samguk_yusa', '《古朝鲜》条'), ('britannica_korea', 'Korea: early history')], tags=[K], featured=True,
       date_note='传统纪年始于前2333年，早于本图时间轴起点（前2070）；此处显示前2070年至前108年的时段，檀君叙事属于后世追述。',
       loc_note='以王险城（今平壤）为示意中心；古朝鲜的都城与疆域尚无定论。')
    ev('wiman-joseon', '卫满朝鲜建立', 'politics', '王险城（今朝鲜平壤）', 125.75, 39.02, -194,
       summary='燕人卫满率众东渡浿水，投奔古朝鲜，后推翻准王，建立卫满朝鲜，都王险城。卫满朝鲜与汉朝保持时断时续的臣属关系。',
       sources=[('shiji', '卷115《朝鲜列传》'), ('hanshu', '《地理志》乐浪条')], tags=[CK, '汉'],
       date_note='卫满建国的年份一般系于前194年，具体年代仍有讨论。')
    ev('han-conquest-gojoseon', '汉灭卫满朝鲜，设四郡', 'war', '王险城（今朝鲜平壤）', 125.75, 39.02, -108,
       summary='汉武帝派楼船将军杨仆、左将军荀彘进攻卫满朝鲜，攻占王险城。汉朝随后设置乐浪、玄菟、真番、临屯四郡，直接统治朝鲜半岛北部部分地区。',
       sources=[('shiji', '卷115《朝鲜列传》'), ('hanshu', '卷6《武帝纪》、卷28《地理志》')], tags=[CK, '汉'])
    ev('goguryeo-founded', '高句丽建国', 'politics', '卒本（今辽宁桓仁一带）', 125.36, 41.20, -37,
       precision='year', approx=True, summary='《三国史记》载高句丽始祖朱蒙于公元前37年建立高句丽。高句丽先后以卒本、国内城、平壤为中心，与中原王朝、鲜卑、百济、新罗长期互动，是三国时代半岛北部的重要政权。',
       sources=[('samguk_sagi', '《高句丽本纪》'), ('britannica_korea', 'Korea: Three Kingdoms')], tags=[K],
       date_note='前37年为《三国史记》传统纪年，早期建国年代带有传说性质。')
    ev('baekje-founded', '百济建国', 'politics', '慰礼城（今韩国首尔）', 126.98, 37.57, -18,
       precision='year', approx=True, summary='《三国史记》载温祚于公元前18年建立百济。百济以慰礼城、熊津、泗沘等地为都，与高句丽、新罗及中国南朝、唐朝有密切往来，是半岛西南部的重要政权。',
       sources=[('samguk_sagi', '《百济本纪》'), ('britannica_korea', 'Korea: Three Kingdoms')], tags=[K],
       date_note='前18年为《三国史记》传统纪年。')
    ev('silla-founded', '新罗建国', 'politics', '金城（今韩国庆州）', 129.22, 35.84, -57,
       precision='year', approx=True, summary='《三国史记》载朴赫居世于公元前57年建立新罗。新罗以金城（今庆州）为中心，后来与唐朝结盟，先后统一百济和高句丽，建立统一新罗。',
       sources=[('samguk_sagi', '《新罗本纪》'), ('britannica_korea', 'Korea: Three Kingdoms')], tags=[K],
       date_note='前57年为《三国史记》传统纪年。')
    ev('goguryeo-sui-war', '高句丽—隋战争', 'war', '平壤（今朝鲜平壤）', 125.75, 39.02, 598, to=(614,), precision='range',
       summary='隋文帝、隋炀帝多次大举进攻高句丽，隋军于612年围攻平壤附近失败；连年战争使隋朝国力严重消耗，也促成高句丽与突厥等势力的复杂外交。',
       sources=[('zztj', '卷178—181'), ('samguk_sagi', '《高句丽本纪》')], tags=[CK, '隋'])
    ev('baekje-falls', '唐灭百济', 'war', '泗沘（今韩国扶余）', 126.91, 36.28, 660,
       summary='唐军与新罗联军攻灭百济，俘获义慈王；此后百济遗民曾请求日本支援，在白江口之战失败，百济故地逐渐纳入新罗与唐朝的控制。',
       sources=[('xintangshu', '《百济传》'), ('samguk_sagi', '《百济本纪》《新罗本纪》')], tags=[CK, '唐'])
    ev('goguryeo-falls', '唐灭高句丽', 'war', '平壤（今朝鲜平壤）', 125.75, 39.02, 668,
       summary='唐与新罗联军攻占平壤，高句丽不久灭亡；唐朝在辽东和半岛北部设置安东都护府，其后新罗统一半岛大部分地区，形成统一新罗。',
       sources=[('xintangshu', '《高丽传》'), ('samguk_sagi', '《高句丽本纪》')], tags=[CK, '唐'])
    ev('unified-silla', '统一新罗', 'politics', '金城（今韩国庆州）', 129.22, 35.84, 668, to=(935,), precision='range',
       summary='新罗在唐高宗时期与唐朝联合消灭百济和高句丽，随后统一朝鲜半岛中南部，史称统一新罗。其都城金城（今庆州）是佛教、儒学与海上贸易中心，935年为高丽所取代。',
       sources=[('samguk_sagi', '《新罗本纪》'), ('britannica_korea', 'Korea: Unified Silla')], tags=[K])
    ev('balhae-founded', '渤海建国', 'politics', '东牟山（今吉林敦化一带）', 128.23, 43.37, 698,
       summary='高句丽遗民大祚荣在东北地区建立震国，后自称渤海，7世纪末至8世纪与唐、新罗、日本及契丹往来。渤海都城上京龙泉府位于今黑龙江宁安。',
       sources=[('xintangshu', '《北狄传·渤海》'), ('britannica_korea', 'Korea: Parhae')], tags=[K])
    ev('balhae-falls', '渤海为契丹所灭', 'war', '上京龙泉府（今黑龙江宁安）', 129.13, 44.35, 926,
       summary='契丹（辽）向西攻灭渤海，渤海王族和大批遗民南迁或投奔高丽。渤海灭亡后，朝鲜半岛进入以高丽为中心的新阶段。',
       sources=[('liaoshi', '《太祖本纪》'), ('britannica_korea', 'Korea: Parhae')], tags=[K])

    # ---------------- 高丽与朝鲜王朝 ----------------
    ev('goryeo-founded', '高丽建国', 'politics', '开京（今朝鲜开城）', 126.55, 37.97, 918,
       summary='王建建立高丽王朝，定都开京（今开城），取“高丽”为国号，宣示继承高句丽。高丽与五代、宋、辽、金、元等政权均有使节和贸易往来。',
       sources=[('goryeosa', '《太祖世家》'), ('britannica_korea', 'Korea: Koryo dynasty')], tags=[K], featured=True)
    ev('goryeo-khitan-war', '高丽—契丹战争', 'war', '开京（今朝鲜开城）', 126.55, 37.97, 993, to=(1019,), precision='range',
       summary='契丹（辽）多次进攻高丽，高丽在龟州等地击退辽军并维持北部边界。战争强化了高丽的国家认同和军事制度。',
       sources=[('goryeosa', '《显宗世家》《兵志》'), ('liaoshi', '《圣宗本纪》')], tags=[K, '辽'])
    ev('goryeo-mongol-invasions', '蒙古入侵高丽', 'war', '开京（今朝鲜开城）', 126.55, 37.97, 1231, to=(1270,), precision='range',
       summary='蒙古军多次入侵高丽，高丽朝廷一度迁都江华岛，最终向蒙古（元）称臣；元朝以高丽为藩属，双方形成联姻与朝贡关系。',
       sources=[('goryeosa', '《高宗世家》《元宗世家》'), ('yuanshi', '《高丽传》')], tags=[CK, '元'])
    ev('goryeo-falls', '高丽灭亡，朝鲜王朝建立', 'politics', '开京（今朝鲜开城）', 126.55, 37.97, 1392,
       summary='高丽末期政局动荡，新进士大夫李成桂在威化岛回师后掌握政权，1392年即位，建立朝鲜王朝，定都汉阳，高丽灭亡。',
       sources=[('goryeosa', '《恭让王世家》'), ('joseon_sillok', '《太祖实录》')], tags=[K])
    ev('joseon-founded', '朝鲜王朝建立', 'politics', '汉城（今韩国首尔）', 126.98, 37.57, 1392,
       summary='李成桂建立朝鲜王朝，随后定都汉城（今首尔），尊明为宗，接受明朝册封；朝鲜王朝延续至1910年，是朝鲜半岛最后一个传统王朝。',
       sources=[('joseon_sillok', '《太祖实录》'), ('britannica_korea', 'Korea: Joseon dynasty')], tags=[K], featured=True)
    ev('hangul-promulgated', '《训民正音》颁行', 'culture', '汉城（今韩国首尔）', 126.98, 37.57, 1446,
       summary='朝鲜世宗主持创制的训民正音（谚文）于1446年颁行，为朝鲜语提供表音文字；士大夫阶层长期仍以汉字为主要书面文字，直至近代谚文地位上升。',
       sources=[('joseon_sillok', '《世宗实录》'), ('britannica_korea', 'Korea: Joseon dynasty')], tags=[K], featured=True)
    ev('manchu-invasions-korea', '后金与清两次侵朝（丁卯、丙子之役）', 'war', '汉城（今韩国首尔）', 126.98, 37.57, 1627, to=(1637,), precision='range',
       summary='后金1627年侵朝，朝鲜被迫与后金结盟；1636—1637年皇太极亲征，朝鲜被迫与明朝断绝宗藩关系，改向后金（清）称臣朝贡。',
       sources=[('qingshigao', '《太宗本纪》'), ('joseon_sillok', '《仁祖实录》')], tags=[CK, '清'])
    ev('donghak-movement', '东学农民运动', 'politics', '古阜（今韩国井邑）', 126.85, 35.57, 1894,
       summary='1894年全琫准等在古阜率东学农民起义，提出“辅国安民”“斥倭斥洋”等口号，起义迅速蔓延。朝鲜政府请求清朝派兵，日本也借机出兵，成为甲午战争的重要背景。',
       sources=[('korea_history_net', '东学农民运动'), ('britannica_korea', 'Korea: Donghak movement')], tags=[K],
       date_note='起义自1894年1月古阜民乱爆发，4月以后扩大为全国性运动。')
    ev('japan-annexation-korea', '日本吞并朝鲜', 'politics', '汉城（今韩国首尔）', 126.98, 37.57, 1910, 8, 29, precision='day',
       summary='日本通过《日韩合并条约》正式吞并朝鲜半岛，设朝鲜总督府，实行殖民统治。朝鲜王朝灭亡，朝鲜半岛进入1910—1945年日本殖民时期。',
       sources=[('britannica_korea', 'Korea: Japanese occupation'), ('korea_history_net', '日帝强占期')], tags=[K], featured=True)
    ev('march-first-movement', '三一运动', 'politics', '汉城（今韩国首尔）', 126.98, 37.57, 1919, 3, 1, precision='day',
       summary='朝鲜半岛各地在1919年3月1日举行大规模独立示威，反对日本殖民统治；运动虽被镇压，却推动了大韩民国临时政府的成立和朝鲜独立运动的发展。',
       sources=[('britannica_korea', 'Korea: March First Movement'), ('korea_history_net', '三一运动')], tags=[K], featured=True)
    ev('korean-provisional-government', '大韩民国临时政府成立', 'politics', '上海（今上海）', 121.47, 31.23, 1919,
       summary='三一运动后，朝鲜独立运动人士在中国上海成立大韩民国临时政府，作为海外独立运动的代表机构；此后长期在中国各地活动，直到1945年日本战败后迁回朝鲜半岛。',
       sources=[('britannica_korea', 'Korea: independence movement'), ('korea_history_net', '大韩民国临时政府')], tags=[K])

    # ---------------- 分治与现代国家 ----------------
    ev('korea-divided-1945', '朝鲜半岛以三八线分治', 'politics', '三八线（今朝韩非军事区一带）', 126.68, 37.96, 1945,
       summary='日本投降后，美苏以北纬38度线为界分别接受日军投降，朝鲜半岛实际形成南北两个受不同阵营影响的政治区域，为1948年南北分别建政埋下基础。',
       sources=[('britannica_korea', 'Korea: division at the 38th parallel'), ('britannica_korean_war', 'Korean War: origins')], tags=[K], featured=True)
    ev('rok-founded', '大韩民国成立', 'politics', '汉城（今韩国首尔）', 126.98, 37.57, 1948, 8, 15, precision='day',
       summary='在联合国监督下，朝鲜半岛南部举行选举，1948年8月15日大韩民国成立，李承晚任首任总统；朝鲜半岛南北分治格局进一步固定。',
       sources=[('britannica_korea', 'Korea: Republic of Korea')], tags=[K])
    ev('dprk-founded', '朝鲜民主主义人民共和国成立', 'politics', '平壤（今朝鲜平壤）', 125.75, 39.02, 1948, 9, 9, precision='day',
       summary='朝鲜半岛北部成立朝鲜民主主义人民共和国，金日成为内阁首相；南北政权都宣称代表整个朝鲜半岛，1948年以后分裂格局持续。',
       sources=[('britannica_korea', 'Korea: Democratic People’s Republic of Korea')], tags=[K])


# 已有编年中涉及朝鲜半岛的条目。统一补“中韩关系”标签。
KOREA_CONTACT_IDS = {
    'tj-gaogouli',
    'ming-imjin-war-start', 'ming-imjin-pyeongyang-defeat',
    'ming-pyeongyang-victory', 'ming-bicheon-battle', 'ming-imjin-armistice',
    'ming-imjin-second-invasion', 'ming-hideyoshi-death', 'ming-noryang-battle',
    'korean-war',
}


def apply_korea_tags(events):
    for e in events:
        if e['id'] in KOREA_CONTACT_IDS and '中韩关系' not in e['tags']:
            e['tags'].append('中韩关系')
        if e['id'] == 'korean-war' and not any(s['id'] == 'britannica_korean_war' for s in e['sources']):
            e['sources'].append({'id': 'britannica_korean_war', 'loc': 'Korean War'})

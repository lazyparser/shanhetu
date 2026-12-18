#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, os, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = '/tmp/research/yellow.geojson'
raw = json.load(open(SRC, encoding='utf-8'))
by_id = {f['properties']['id']: f for f in raw['features']}

def simplify_line(line, tol=0.015):
    # Douglas-Peucker
    pts = []
    for p in line:
        q = [round(float(p[0]),3), round(float(p[1]),3)]
        if not pts or pts[-1] != q: pts.append(q)
    if len(pts) < 3: return pts
    def dp(pts, eps):
        if len(pts) < 3: return pts
        ax, ay = pts[0]; bx, by = pts[-1]
        dx, dy = bx-ax, by-ay; den = math.hypot(dx, dy)
        maxd, idx = 0.0, 0
        for i in range(1, len(pts)-1):
            px, py = pts[i]
            d = abs(dx*(ay-py) - (ax-px)*dy)/den if den else math.hypot(px-ax, py-ay)
            if d > maxd: maxd, idx = d, i
        if maxd > eps:
            return dp(pts[:idx+1], eps)[:-1] + dp(pts[idx:], eps)
        return [pts[0], pts[-1]]
    return dp(pts, tol)

def get_lines(fid):
    g = by_id[fid]['geometry']
    lines = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
    out = []
    for line in lines:
        s = simplify_line(line)
        if len(s) >= 2: out.append(s)
    return out

phases = [
 {'id':'preqin','label':'先秦','dateLabel':'约前5000—前350年','from':-5000,'to':-351,'ids':[1],'name':'禹贡九河与山经河（多股分流示意）',
  'impact':'先秦时期黄河下游尚未筑起统一堤防，河道在今河北平原多股分流、散漫入海。“禹贡九河”是后世文献对上古河道的追述，不能等同于某一年的实测水系；本层据数据集取示意线。','confidence':'低：早期河道年代与分流格局均待考。'},
 {'id':'han','label':'战国至两汉','dateLabel':'前350—公元69年','from':-350,'to':69,'ids':[2],
  'name':'战国至两汉：北流故道（示意）',
  'impact':'战国时各国始沿河筑堤，河道渐趋固定。西汉时下游大体经今河北平原入渤海，决口与改道仍频；东汉永平年间王景治河后河线进一步稳定。','confidence':'中：代表线取自数据集，具体分流与决口待补。'},
 {'id':'wangjing','label':'东汉至北宋','dateLabel':'70—1047年','from':70,'to':1047,'ids':[6],
  'name':'王景治河后的故道',
  'impact':'东汉永平十二年（69）至十三年（70）王景、王吴治河，筑堤自荥阳至千乘入海。此后黄河下游进入相对安流期，直至北宋庆历八年（1048）商胡埽决口。','confidence':'中：河道为示意线，安流时段亦非绝对无决溢。'},
 {'id':'shanghu','label':'北宋北流','dateLabel':'1048—1127年','from':1048,'to':1127,'ids':[17],
  'name':'商胡埽决口后的北流',
  'impact':'北宋庆历八年（1048）黄河在澶州商胡埽决口，河道向北改道，经河北平原北部入海，是为“北流”。宋廷内部围绕“北流”“东流”长期争论，河道多次摆动。','confidence':'中：本层取北流代表线，东流等分流未逐一绘出。'},
 {'id':'south','label':'南宋至明','dateLabel':'1128—1546年','from':1128,'to':1546,'ids':[26],
  'name':'夺淮入海（南流，示意）',
  'impact':'南宋建炎二年（1128）杜充决河后，黄河由泗入淮，南流夺淮逐渐固定。金明昌五年（1194）阳武决口后，黄淮海平原的水系、湖泊与聚落格局进一步被重塑，泥沙淤积形成大片黄泛区与故道高地。','confidence':'低—中：1128—1547年间河道摆动频繁，本层以金元之际的代表线示意。'},
 {'id':'ming','label':'明至清咸丰','dateLabel':'1547—1854年','from':1547,'to':1854,'ids':[38],
  'name':'单一南流夺淮河道',
  'impact':'明代后期至清咸丰五年，黄河下游主要经徐州、淮安一带夺淮入黄海，河线长期维持单一南流。1855年铜瓦厢改道后，此道断流，成为今天的“废黄河”故道。','confidence':'中：1547—1855年代表线来自数据集；此前分流未全示。'},
 {'id':'tongwaxiang','label':'清咸丰至民国','dateLabel':'1855—1937年','from':1855,'to':1937,'ids':[39],
  'name':'铜瓦厢改道后的北流',
  'impact':'咸丰五年（1855）黄河在兰阳铜瓦厢决口，先向西北后折东北，夺山东大清河入渤海，结束七百余年夺淮入海的局面，形成今日下游河道的基本走向。鲁北新的三角洲在利津一带不断淤长，华北平原北部的水利与聚落随之重组。','confidence':'中：代表线为1855—1938年故道，具体决口与分流待补。'},
 {'id':'huayuankou','label':'抗日战争时期','dateLabel':'1938—1946年','from':1938,'to':1946,'ids':[40],
  'name':'花园口决堤后的南流',
  'impact':'1938年6月9日，国民政府为阻滞日军，在郑州花园口炸开黄河大堤，黄河改道经颍河、涡河入淮，形成跨河南、安徽、江苏数十县的大片黄泛区；鲁北河道断流。','confidence':'中：南流泛道以数据集代表线示意，泛区范围未绘面。'},
 {'id':'present','label':'当代','dateLabel':'1947年至今','from':1947,'to':None,'ids':[39],
  'name':'花园口堵复后的今河道（近似）',
  'impact':'1947年3月15日花园口口门堵复完成，黄河回归1855年铜瓦厢改道后形成的河道，经山东入渤海。今日下游为“地上悬河”，仍是华北平原防洪、供水与生态格局的关键。','confidence':'中：旧数据集缺少1947年后的有效独立线，本层以1855—1938年代表线近似；1976年以来河口三角洲的摆动未单独绘出。'}
]

out_phases = []
for ph in phases:
    lines = []
    for fid in ph['ids']:
        lines += get_lines(fid)
    raw_end = None
    # label at an eastern point on the drawn course (near the sea / terminal reach)
    if lines:
        pts = [p for l in lines for p in l]
        raw_end = max(pts, key=lambda p: p[0])
    out_phases.append({'id': ph['id'], 'label': ph['label'], 'dateLabel': ph['dateLabel'], 'from': ph['from'], 'to': ph['to'],
                       'name': ph['name'], 'impact': ph['impact'], 'confidence': ph['confidence'],
                       'datasetIds': ph['ids'], 'labelAt': raw_end, 'lines': lines})
out = {'meta': {'title':'山河纪年 · 黄河下游河道变迁', 'note':'仅绘制黄河下游及入海河段；河道线为示意性代表线，不代表任何一年的精确水系。', 'dataCredit':'河道几何取自 TracksOfYu/geodata (MIT)；历史解释参考黄河水利委员会、科普中国与《资源科学》相关研究。', 'sourceUrl':'https://github.com/TracksOfYu/geodata/blob/main/physical_data/yellow-river-course-changes.geojson'},
       'phases': out_phases}
json.dump(out, open(os.path.join(ROOT,'data','rivers.json'),'w',encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('phases', len(out_phases), 'total lines', sum(len(p['lines']) for p in out_phases))
for p in out_phases:
    print(p['id'], p['from'], p['to'], 'lines', len(p['lines']), 'labelAt', p['labelAt'])

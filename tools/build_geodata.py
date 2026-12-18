#!/usr/bin/env python3
"""Build local boundary / basemap data for 山河纪年.

Sources:
  * aourednik/historical-basemaps (GPL-3.0) for early China snapshots
  * DeanChensj/jiangshan-map (GPL-3.0; polity outlines derived from historical-basemaps) for 403 BCE–1949 CE snapshots
  * Natural Earth 1:50m countries for the modern world basemap and modern China reference
Only polity / country geometry is extracted. No CHGIS-derived prefecture geometry is used.
"""
import json, os, re, subprocess, sys, math, hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
CACHE = '/tmp/shanhe_geo_cache'
RESEARCH = '/tmp/research'
JSDELIVR = 'https://cdn.jsdelivr.net/gh/norfan/fork-jiangshan-map@main/'
HB_CDN = 'https://cdn.jsdelivr.net/gh/aourednik/historical-basemaps@master/'
NE_URL = 'https://cdn.jsdelivr.net/gh/nvkelso/natural-earth-vector@master/geojson/ne_50m_admin_0_countries.geojson'
os.makedirs(DATA, exist_ok=True)
os.makedirs(CACHE, exist_ok=True)

# Snapshot selection: key -> effective start year (for phase ordering)
# Derived from js/map_data.js phases in jiangshan-map. The initial date of each
# dynasty/phase comes from the list order; we store explicit starts here for clarity.
JIANG_KEYS = [
    's_zhanguo_a','s_zhanguo_b1','s_qin_a','s_qin_b','s_qin_chuhan',
    's_xihan_a','s_xihan_b2','s_xihan_b','s_xihan_c','s_donghan_a','s_donghan',
    's_sanguo_220','s_sanguo_a','s_xijin_a','s_nanbei_a','s_sui_a2','s_sui',
    's_tang_0','s_tang_a2','s_tang_wz2','s_tang_a5','s_tang_b1','s_tang_d2','s_wudai_a','s_wudai_d','s_wudai_e',
    's_beisong_a0','s_beisong_b0','s_beisong_b1','s_beisong_b2','s_beisong_c','s_beisong_d','s_nansong_1127','s_nansong_a0','s_nansong_a','s_nansong_g',
    's_yuan_a','s_yuan_b','s_ming_0a','s_ming_a','s_ming_b',
    's_qing_a00','s_qing_a2','s_qing_c','s_qing_d','s_qing_e','s_qing_e2','s_qing_e4','s_qing_f','s_qing_g',
    's_roc_a0','s_roc_w4','s_roc_a','s_roc','s_roc_1938','s_roc_c','s_roc_d',
]

def derive_jiang_start_map():
    """Resolve each phase snapshot's effective start year from js/map_data.js metadata."""
    data = json.load(open(os.path.join(os.path.dirname(__file__), 'dynasty_phases.json'), encoding='utf-8'))
    out = {}
    for d in data:
        prev = d['from']
        for ph in d.get('phases', []):
            if ph['snap'] not in out:
                out[ph['snap']] = (prev, d['title'])
            prev = ph['until']
    return out

JIANG_FULL = derive_jiang_start_map()
JIANG = {k: JIANG_FULL[k] for k in JIANG_KEYS if k in JIANG_FULL}

# early snapshots from historical-basemaps (year label in file)
HB = {
    'hb_zhou': (-1046, '西周', 'world_bc1000.geojson'),
    'hb_spring': (-771, '春秋', 'world_bc500.geojson'),
}

def curl(url, out):
    if os.path.exists(out) and os.path.getsize(out) > 200:
        return True
    tmp = out + '.part'
    for attempt in range(3):
        p = subprocess.run(['curl', '-sSL', '--retry', '2', '--max-time', '60', url, '-o', tmp], capture_output=True)
        if p.returncode == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 200:
            os.replace(tmp, out)
            return True
        subprocess.run(['sleep', '1'])
    return False

def load_tree():
    tree_path = os.path.join(CACHE, 'tree.json')
    if not os.path.exists(tree_path):
        subprocess.run(['curl', '-sSL', '--retry', '2', '--max-time', '60',
                        'https://api.github.com/repos/norfan/fork-jiangshan-map/git/trees/main?recursive=1',
                        '-o', tree_path], check=False)
    tree = json.load(open(tree_path, encoding='utf-8'))
    out = {}
    for x in tree.get('tree', []):
        p = x['path']
        if p.startswith('data/atlas/') and p.endswith('.geojson'):
            out[os.path.splitext(os.path.basename(p))[0]] = p
    return out

def get_json(url, cache_name):
    path = os.path.join(CACHE, cache_name)
    if not curl(url, path):
        raise RuntimeError('download failed ' + url)
    return json.load(open(path, encoding='utf-8'))

def simplify_ring(ring, tol):
    # ring: list of [lon,lat]; Douglas-Peucker, keep closed ring
    if len(ring) < 5:
        return ring
    def dp(pts, eps):
        if len(pts) < 3:
            return pts
        # find max perpendicular distance
        ax, ay = pts[0]; bx, by = pts[-1]
        dx, dy = bx-ax, by-ay
        den = math.hypot(dx, dy)
        maxd, idx = 0.0, 0
        for i in range(1, len(pts)-1):
            px, py = pts[i]
            if den == 0:
                d = math.hypot(px-ax, py-ay)
            else:
                d = abs(dx*(ay-py) - (ax-px)*dy) / den
            if d > maxd:
                maxd, idx = d, i
        if maxd > eps:
            left = dp(pts[:idx+1], eps)
            right = dp(pts[idx:], eps)
            return left[:-1] + right
        return [pts[0], pts[-1]]
    closed = ring[0] == ring[-1]
    pts = ring[:-1] if closed else ring
    out = dp(pts, tol)
    if closed:
        out = out + [out[0]]
    return out

def clean_ring(ring, tol):
    # round and remove duplicates, then simplify and drop tiny rings
    r = []
    for pt in ring:
        p = [round(float(pt[0]), 3), round(float(pt[1]), 3)]
        if not r or r[-1] != p:
            r.append(p)
    if len(r) < 4:
        return []
    if r[0] != r[-1]:
        r.append(r[0])
    r = simplify_ring(r, tol)
    if len(r) < 4:
        return []
    # remove rings with tiny bbox
    xs = [p[0] for p in r]; ys = [p[1] for p in r]
    if (max(xs)-min(xs)) < 0.05 and (max(ys)-min(ys)) < 0.05:
        return []
    return r

def simplify_geom(geom, tol):
    if not geom:
        return None
    t = geom.get('type'); c = geom.get('coordinates')
    def poly(coords):
        rings = []
        for ring in coords:
            cr = clean_ring(ring, tol)
            if cr:
                rings.append(cr)
        return rings
    if t == 'Polygon':
        rings = poly(c)
        return {'type': 'Polygon', 'coordinates': rings} if rings else None
    if t == 'MultiPolygon':
        polys = []
        for coords in c:
            rings = poly(coords)
            if rings:
                polys.append(rings)
        return {'type': 'MultiPolygon', 'coordinates': polys} if polys else None
    return None

def bbox_of(geom):
    xs, ys = [], []
    def walk(c):
        if isinstance(c[0], (int, float)):
            xs.append(c[0]); ys.append(c[1])
        else:
            for x in c: walk(x)
    if geom: walk(geom['coordinates'])
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None

def intersects_asia(geom):
    b = bbox_of(geom)
    if not b: return False
    minx, miny, maxx, maxy = b
    # East / Central / South Asia context only (keeps data small and legible)
    return not (maxx < 40 or minx > 155 or maxy < 5 or miny > 62)

def main():
    tree = load_tree()
    # ---------- historical-basemaps early snapshots ----------
    snapshots = []
    hb_cache = os.path.join(CACHE, 'hb')
    os.makedirs(hb_cache, exist_ok=True)
    early_specs = [
        ('hb_zhou', -1046, '西周', 'bounded', 'world_bc1000.geojson', [('Zhoa', '周', 'main')]),
        ('hb_spring', -771, '春秋', 'bounded', 'world_bc500.geojson', [('Zhou states', '周及诸侯', 'main')]),
    ]
    for key, start, period, mn, fn, feats in early_specs:
        path = os.path.join(hb_cache, fn)
        if not os.path.exists(path):
            # prefer local research copy
            local = os.path.join(RESEARCH, 'hb', fn)
            if os.path.exists(local):
                import shutil; shutil.copy(local, path)
            else:
                curl(HB_CDN + 'geojson/' + fn, path)
        j = json.load(open(path, encoding='utf-8'))
        outs = []
        for hb_name, zh, role in feats:
            for f in j['features']:
                if f.get('properties', {}).get('NAME') == hb_name:
                    geom = simplify_geom(f.get('geometry'), 0.03)
                    if geom:
                        outs.append({'type': 'Feature', 'id': zh, 'properties': {'title': zh, 'role': role, 'sourceName': hb_name, 'tint': '#8c6a3f'}, 'geometry': geom})
        snapshots.append({'id': key, 'start': start, 'period': period, 'source': 'historical-basemaps', 'sourceUrl': 'https://github.com/aourednik/historical-basemaps', 'sourceFile': fn, 'features': {'type': 'FeatureCollection', 'features': outs}})
        print('HB', key, len(outs))

    # ---------- jiangshan snapshots: resolve only polity features ----------
    file_cache = {}
    feature_cache = {}
    def get_snapshot_file(skey):
        if skey in file_cache:
            return file_cache[skey]
        rel = tree.get(skey)
        if not rel:
            raise KeyError('unknown snapshot ' + skey)
        j = get_json(JSDELIVR + quote(rel), 'js_' + skey + '.json')
        file_cache[skey] = j
        feature_cache[skey] = {f['id']: f for f in j.get('features', [])}
        return j

    def resolve(ref, cur_key):
        if '/' in ref:
            other, fid = ref.split('/', 1)
            fmap = feature_cache.get(other)
            if fmap is None:
                get_snapshot_file(other)
                fmap = feature_cache[other]
            if fid not in fmap:
                print('  !! missing', ref, 'referenced by', cur_key, file=sys.stderr)
                return None
            return fmap[fid]
        fmap = feature_cache.get(cur_key, {})
        return fmap.get(ref)

    # Download in parallel first; deps discovered during resolution are fetched synchronously.
    def fetch_key(k):
        try:
            get_snapshot_file(k); return k, None
        except Exception as e:
            return k, str(e)
    with ThreadPoolExecutor(max_workers=6) as ex:
        for k, err in ex.map(fetch_key, list(JIANG)):
            if err: print('download error', k, err)

    for key, (start, period) in JIANG.items():
        j = get_snapshot_file(key)
        meta = j.get('snapshot') or {}
        caption = meta.get('caption', '') if isinstance(meta, dict) else ''
        note = meta.get('note', '') if isinstance(meta, dict) else ''
        refs = meta.get('polities', []) if isinstance(meta, dict) else []
        outs = {}
        for ref in refs:
            try:
                f = resolve(ref, key)
            except Exception as e:
                print('  resolve error', key, ref, e, file=sys.stderr); continue
            if not f: continue
            p = f.get('properties', {})
            role = p.get('role', 'neighbor')
            if role not in ('main', 'rival', 'protectorate', 'neighbor'):
                continue
            geom = simplify_geom(f.get('geometry'), 0.025 if role != 'neighbor' else 0.06)
            if not geom: continue
            if role == 'neighbor' and not intersects_asia(geom):
                continue
            fid = f.get('id', p.get('title'))
            # avoid duplicate ids
            base_id = fid; n = 2
            while fid in outs:
                fid = f'{base_id}#{n}'; n += 1
            outs[fid] = {
                'type': 'Feature', 'id': fid,
                'properties': {'title': p.get('title', fid), 'role': role, 'tint': p.get('tint'), 'anchor': p.get('anchor'), 'sourceFeatureId': f.get('id')},
                'geometry': geom,
            }
        snapshots.append({'id': key, 'start': start, 'period': period, 'caption': caption, 'note': note, 'source': 'jiangshan', 'sourceKey': key, 'features': {'type': 'FeatureCollection', 'features': list(outs.values())}})
        print(key, 'features', len(outs), 'roles', {r: sum(1 for x in outs.values() if x['properties']['role']==r) for r in ('main','rival','protectorate','neighbor')})
    # Remove neighbor features if they dominate data: keep only within Asia already.
    # ---------- modern China reference + base world ----------
    ne_path = os.path.join(CACHE, 'ne50.geojson')
    if not os.path.exists(ne_path):
        local = os.path.join(RESEARCH, 'ne50.geojson')
        if os.path.exists(local):
            import shutil; shutil.copy(local, ne_path)
        else:
            curl(NE_URL, ne_path)
    ne = json.load(open(ne_path, encoding='utf-8'))
    base_feats = []
    china_parts = []
    for f in ne['features']:
        p = f['properties']
        a3 = p.get('ADM0_A3')
        admin = p.get('ADMIN')
        if a3 in ('TWN', 'HKG', 'MAC'):
            china_parts.append(f)
            continue
        geom = simplify_geom(f.get('geometry'), 0.02)
        if geom:
            base_feats.append({'type': 'Feature', 'properties': {'name': admin, 'a3': a3, 'sovereignt': p.get('SOVEREIGNT')}, 'geometry': geom})
    for f in ne['features']:
        if f['properties'].get('ADM0_A3') == 'CHN':
            china_parts.insert(0, f)
    # merge China + Taiwan + HK + Macao polygons
    polys = []
    for f in china_parts:
        g = simplify_geom(f['geometry'], 0.015)
        if not g: continue
        if g['type'] == 'Polygon': polys.append(g['coordinates'])
        elif g['type'] == 'MultiPolygon': polys.extend(g['coordinates'])
    modern = {'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'id': 'china-modern', 'properties': {'title': '中国（现代疆域参考）', 'role': 'main', 'tint': '#8f3b2e'}, 'geometry': {'type': 'MultiPolygon', 'coordinates': polys}}]}
    world = {'type': 'FeatureCollection', 'features': base_feats}
    json.dump(world, open(os.path.join(DATA, 'world-base.geojson'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(modern, open(os.path.join(DATA, 'china-modern.geojson'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    # ---------- write combined territories ----------
    snapshots.sort(key=lambda x: x['start'])
    out = {'generatedBy': 'tools/build_geodata.py', 'licenseNotes': {'jiangshan': 'Polity outlines in 江山时序 are derived from historical-basemaps (GPL-3.0); original snapshot files carry their own attribution. No CHGIS/Hartwell prefecture geometry is included here.', 'historical-basemaps': 'GPL-3.0', 'naturalEarth': 'Public domain'}, 'snapshots': snapshots}
    json.dump(out, open(os.path.join(DATA, 'territories.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('territories bytes', os.path.getsize(os.path.join(DATA, 'territories.json')))
    print('world bytes', os.path.getsize(os.path.join(DATA, 'world-base.geojson')), 'modern bytes', os.path.getsize(os.path.join(DATA, 'china-modern.geojson')))

if __name__ == '__main__':
    main()

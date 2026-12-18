import * as C from './chrono.js';

/* ============================================================
   山河纪年 · application logic
   Vanilla ES modules + Leaflet 1.9.4 (vendored).
   ============================================================ */

const L = window.L;
const PRECISION_LABEL = { year: '仅系年', month: '仅系月', day: '系日', range: '时段' };
const PRECISION_UNIT = { year: '年', month: '月', day: '日' };
const CATEGORY = {
  war: { label: '战争', char: '战', color: '#b23a2b' },
  politics: { label: '政治', char: '政', color: '#405a78' },
  culture: { label: '文教', char: '文', color: '#55745f' },
  economy: { label: '经济', char: '经', color: '#a8762f' },
  river: { label: '黄河·水利', char: '河', color: '#3d6d7a' },
  science: { label: '科技', char: '科', color: '#6f5a8a' },
  city: { label: '城市', char: '城', color: '#8a6736' },
  disaster: { label: '灾害', char: '灾', color: '#9b5a3b' },
};
const STOP_KIND = {
  birth: { label: '诞生', color: '#b23a2b' },
  travel: { label: '行旅', color: '#3d6d7a' },
  office: { label: '仕宦', color: '#405a78' },
  event: { label: '事件', color: '#b23a2b' },
  writing: { label: '著述', color: '#55745f' },
  study: { label: '问学', color: '#a8762f' },
  death: { label: '辞世', color: '#6b6257' },
};
const PERSON_COLORS = {
  confucius: '#4f6f5b',
  libai: '#3b5d7d',
  dufu: '#a6762f',
  liangqichao: '#b23a2b',
  linzexu: '#3d6d7a',
  lihongzhang: '#705a86',
  baijuyi: '#8a6a3c',
  zuozongtang: '#6f5a8a',
  huxueyan: '#8a5a3c',
  kangyouwei: '#805a3b',
  qiujin: '#7d4e57',
  luxun: '#4e6b4a',
  lidazhao: '#8c3b32',
  zhouenlai: '#355f7a',
  dengxiaoping: '#3f6a58',
  weizheng: '#586d7c',
  fanzhongyan: '#7b5a3a',
  wanganshi: '#6e5a70',
  sushi: '#4e6b5e',
  yuqian: '#8a4b3a',
  huzongxian: '#5f6f45',
  zengguofan: '#6b4f6b',
  hushi: '#3f5c69',
  yudafu: '#8a4f5a',
};
const ERA_ACCENT = ['#b23a2b', '#3f6a58', '#304c68', '#a67c3d', '#6f5a8a', '#3d6d7a', '#8a5a3c', '#4e6b4a'];
const SOURCE_KIND_ORDER = ['primary', 'scholarly', 'official', 'reference', 'data'];
const SOURCE_KIND_FALLBACK = { primary: '典籍', scholarly: '学术', official: '机构', reference: '参考', data: '数据' };
const LAYER_DEFAULTS = { territory: true, modern: true, cities: true, rivers: true, events: true, routes: true, geoLabels: true };
const WORLD_BOUNDS = L.latLngBounds([[-58, -165], [78, 180]]);
const CHINA_BOUNDS = L.latLngBounds([[17.2, 71.8], [54.2, 135.8]]);
const WORLD_ZOOM_LIMIT = 2.9;
const MIN_VIEW_SPAN = 30; // a 31-day window at the deepest zoom
const PRC_DAY = C.dayFromParts({ y: 1949, m: 10, d: 1 });
const AUTO_VIEW_SPAN = { year: null, month: 1826, day: 92 };
// Playback advances real calendar time instead of hopping between key events.
// It aims to cross the visible window in about 40 seconds, but caps the unit
// speed so the large date readout stays legible on very wide windows.
const PLAY_TARGET_VIEW_SECONDS = 40;
const PLAY_MAX_UNITS_PER_SEC = { year: 4, month: 4, day: 6 };
const PLAY_UNIT_DAYS = { year: 365.2425, month: 30.436875, day: 1 };
const BIO_INITIAL_DWELL_MS = 800;
const BIO_DWELL_MS = 1400;
const BIO_TRAVEL_MS = 1100;
const PLAYBACK_SPEEDS = [10, 5, 2, 1, 0.5, 0.1];
const HISTORY_SCOPES = [
  { id: 'all', label: '全部' },
  { id: 'china', label: '中国史' },
  { id: 'world', label: '世界史' },
  { id: 'europe', label: '欧洲史' },
  { id: 'exchange', label: '中西关系' },
  { id: 'korea', label: '朝鲜半岛' },
  { id: 'chinaKorea', label: '中韩关系' },
  { id: 'japan', label: '日本' },
  { id: 'japanWar', label: '日本侵略' },
  { id: 'southeastAsia', label: '东南亚' },
  { id: 'southeastAsiaChina', label: '东南亚关系' },
];
const HISTORY_SCOPE_LABELS = Object.fromEntries(HISTORY_SCOPES.map(s => [s.id, s.label]));
// Some source label points sit beside Beijing or other crowded labels. Keep the
// river badge on the lower course in a quieter part of Shandong instead.
const RIVER_LABEL_POINTS = { present: [119.0, 37.45], tongwaxiang: [119.0, 37.45], shanghu: [116.1, 37.55] };
const GEO_LABELS = [
  // world-scale labels
  { text: '中国', lon: 103.5, lat: 35.5, cls: 'world', world: true },
  { text: '俄罗斯', lon: 92, lat: 59, cls: 'world', world: true },
  { text: '蒙古', lon: 103, lat: 47.3, cls: 'world', world: true },
  { text: '印度', lon: 79, lat: 22, cls: 'world', world: true },
  { text: '中南半岛', lon: 103, lat: 15.5, cls: 'world', world: true },
  { text: '日本海', lon: 135, lat: 40, cls: 'world sea', world: true },
  { text: '太平洋', lon: 154, lat: 24, cls: 'world sea', world: true },
  { text: '印度洋', lon: 79, lat: 8, cls: 'world sea', world: true },
  { text: '中亚', lon: 66, lat: 43.5, cls: 'world', world: true },
  { text: '西伯利亚', lon: 104, lat: 63, cls: 'world', world: true },
  { text: '朝鲜半岛', lon: 127.6, lat: 38.4, cls: 'world', world: true },
  { text: '日本', lon: 138.8, lat: 36.6, cls: 'world', world: true },
  // China-scale labels
  { text: '渤海', lon: 120.2, lat: 38.7, cls: 'sea', world: false },
  { text: '黄海', lon: 123.4, lat: 35.2, cls: 'sea', world: false },
  { text: '东海', lon: 125.6, lat: 28.6, cls: 'sea', world: false },
  { text: '南海', lon: 115.2, lat: 17.0, cls: 'sea', world: false },
  { text: '蒙古高原', lon: 104.0, lat: 46.0, cls: 'region', world: false },
  { text: '青藏高原', lon: 88.5, lat: 33.6, cls: 'region', world: false },
  { text: '塔里木盆地', lon: 83.5, lat: 39.6, cls: 'region', world: false },
  { text: '黄土高原', lon: 108.8, lat: 36.9, cls: 'region', world: false },
  { text: '华北平原', lon: 116.2, lat: 36.2, cls: 'region', world: false },
  { text: '四川盆地', lon: 105.5, lat: 30.3, cls: 'region', world: false },
  { text: '长江中下游平原', lon: 114.8, lat: 30.6, cls: 'region', world: false },
  { text: '云贵高原', lon: 104.5, lat: 25.6, cls: 'region', world: false },
];

const WORLD_LABEL_MIN_ZOOM = { '中国': 0.8, '俄罗斯': 0.8, '印度': 0.8, '太平洋': 0.9, '印度洋': 0.9, '蒙古': 1.8, '西伯利亚': 2.0, '中亚': 2.0, '中南半岛': 2.2, '朝鲜半岛': 2.3, '日本': 2.3, '日本海': 2.3 };

const state = {
  mode: 'macro',
  cursorDay: C.dayFromParts({ y: 1900, m: 1, d: 1 }),
  precision: 'year',
  historyScope: 'all',
  viewStart: C.TIMELINE_START_DAY,
  viewEnd: C.TIMELINE_END_DAY,
  selectedEventId: null,
  selectedCityId: null,
  selectedRiverId: null,
  personId: 'libai',
  personIds: ['libai'],
  stopIndex: 0,
  layers: { ...LAYER_DEFAULTS },
  playing: null,
  playbackSpeed: 1,
  mobileInfoOpen: false,
  methodTab: 'guide',
  stored: { macro: null, bio: null },
  skipIntro: false,
  initialWorldView: false,
};

let D = {};
let map = null;
let ready = false;
const refs = {
  stage: null, infoCard: null, rightPanel: null, panelContent: null,
  timeline: null, ruler: null, canvas: null, timelineRange: null, tlCursor: null, tlTicks: null, tlHover: null,
  tlReadout: null, tlViewLabel: null, btnPlay: null, playLabel: null, playSpeed: null,
  loading: null, toastTimer: null,
  baseLayer: null, modernRef: null, territoryLayer: null, territoryKey: null,
  cityGroup: null, eventGroup: null, riverGroup: null, riverLabelGroup: null,
  polityLabelGroup: null, routeGroup: null, stopGroup: null, intersectionGroup: null, geoLabelGroup: null,
  cityMarkers: [], eventsById: new Map(), geoLabelEntries: [],
  layerRefs: {},
  updateRAF: 0, labelRAF: 0, timelineRAF: 0,
  playRAF: 0, playLastTs: 0, playDisplayDay: null, playReadoutKey: '',
  bioPhase: null, bioDwellStart: 0, bioDwellBaseMs: 0, bioDwellUntil: 0, bioTravel: null, bioTargetIndex: null, bioTransitPrecision: null,
  timeFloat: null, timeFloatKicker: null, timeFloatDate: null, timeFloatSub: null, timeFloatProgress: null, timeFloatKey: '',
  lastTerritoryKey: undefined, lastCityKey: undefined, lastRiverKey: undefined, lastEventKey: undefined, lastBioKey: undefined,
  lastInfoHtml: '', lastInfoKey: '', panelHtml: '', panelContext: '', lastMethodHtml: '',
  cityMarkersKey: '',
  mobileInfoDismissed: false,
};

/* ---------------- Small utilities ---------------- */
const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const isMobile = () => window.matchMedia('(max-width: 1180px)').matches;
const prefersReduced = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function esc(value) {
  return String(value ?? '').replace(/[&<>"']/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]));
}
function hexToRgba(hex, alpha) {
  const h = hex.replace('#', '');
  const full = h.length === 3 ? h.split('').map(c => c + c).join('') : h;
  const n = parseInt(full, 16);
  return `rgba(${(n >> 16) & 255}, ${(n >> 8) & 255}, ${n & 255}, ${alpha})`;
}
function yearShort(y) { return y < 0 ? `前${Math.abs(y)}` : String(y); }
function periodYearText(y) {
  if (y < 0) return `前${Math.abs(y)}`;
  return String(y);
}
function anyRangeText(from, to) {
  if (to == null) return `${periodYearText(from)}—今`;
  return `${periodYearText(from)}—${periodYearText(to)}`;
}
function compactParts(p, precision) {
  let s = p.y < 0 ? `前${Math.abs(p.y)}` : String(p.y);
  if (precision === 'month') s += `年${p.m}月`;
  else if (precision === 'day') s += `年${p.m}月${p.d}日`;
  return s;
}
function compactPartsPlain(p, precision) {
  let s = p.y < 0 ? `前${Math.abs(p.y)}` : String(p.y);
  if (precision === 'month') s += `.${p.m}`;
  else if (precision === 'day') s += `.${p.m}.${p.d}`;
  return s;
}
function compactEventDate(ev) {
  if (ev.hasRange) return `${compactPartsPlain(ev.from, ev.startPrecision)}—${compactPartsPlain(ev.to, ev.endPrecision)}`;
  return compactParts(ev.from, ev.precision);
}
function compactViewDate(day, precision, end = false) {
  const p = C.partsFromDay(day);
  const y = p.y < 0 ? `前${Math.abs(p.y)}` : String(p.y);
  if (precision === 'year') return `${y}`;
  if (precision === 'month') return `${y}.${p.m}`;
  return `${y}.${p.m}.${p.d}`;
}
function usageRangeText(startDay, endDay) {
  const a = C.partsFromDay(startDay), b = C.partsFromDay(endDay);
  if (a.y === b.y) {
    if (a.m === 1 && b.m === 12) return `${yearShort(a.y)}年`;
    if (b.m === 12 && a.d === 1) return `${yearShort(a.y)}年${a.m}月—12月`;
    return `${yearShort(a.y)}年${a.m}月—${b.m}月`;
  }
  if (a.m === 1 && b.m === 12) return `${yearShort(a.y)}—${yearShort(b.y)}年`;
  return `${yearShort(a.y)}年${a.m}月—${yearShort(b.y)}年${b.m}月`;
}
function iso(date) { return date.toISOString().slice(0, 10); }

/* ---------------- Data loading and preparation ---------------- */
async function fetchJson(path) {
  const res = await fetch(path, { cache: 'no-store' });
  if (!res.ok) throw new Error(`${path} 返回 ${res.status}`);
  return res.json();
}
async function loadRaw() {
  const paths = {
    events: 'data/events.json', cities: 'data/cities.json', people: 'data/people.json', rivers: 'data/rivers.json',
    territories: 'data/territories.json', world: 'data/world-base.geojson', modern: 'data/china-modern.geojson',
    sources: 'data/sources.json', dynasties: 'data/dynasties.json', method: 'data/method.json',
  };
  const entries = await Promise.all(Object.entries(paths).map(async ([key, path]) => [key, await fetchJson(path)]));
  return Object.fromEntries(entries);
}

function prepareEvent(ev, order) {
  const hasRange = !!ev.to;
  const startPrecision = ev.precision === 'range' ? C.nativePrecision(ev.from) : ev.precision;
  const endPrecision = hasRange ? (ev.precision === 'range' ? C.nativePrecision(ev.to) : ev.precision) : startPrecision;
  const startDay = C.resolutionDay(ev.from, startPrecision);
  const endDay = hasRange ? C.unitWindow(C.resolutionDay(ev.to, endPrecision), endPrecision).end : C.unitWindow(startDay, startPrecision).end;
  const dateText = hasRange ? C.formatRange(ev.from, ev.to, ev.approx) : C.formatDateParts(ev.from, ev.precision, ev.approx);
  let precisionLabel = ev.precision === 'range' ? '时段' : (PRECISION_LABEL[ev.precision] || '系年');
  if (ev.precision === 'year' && ev.originalDate) precisionLabel = '年轴定位';
  if (ev.precision === 'month' && ev.originalDate) precisionLabel = '月轴定位';
  const timelinePrecision = startPrecision;
  const displayDelay = hasRange ? null : (ev.displayDelay || null);
  const displayDelayText = displayDelay ? C.formatDelay(displayDelay) : '';
  let displayEndDay = endDay;
  let displayEndText = '';
  if (displayDelay) {
    displayEndDay = Math.max(endDay, C.addCalendarDelay(startDay, displayDelay) - 1);
    const endParts = C.partsFromDay(displayEndDay);
    const endPrecision = displayDelay.d ? 'day' : (displayDelay.m ? 'month' : 'year');
    displayEndText = C.formatDateParts(endParts, endPrecision, false);
  }
  return { ...ev, order, hasRange, startPrecision, endPrecision, startDay, endDay, dateText, precisionLabel, timelinePrecision, displayDelay, displayDelayText, displayEndDay, displayEndText };
}

function prepareCity(city) {
  const records = city.records.map((r, i) => ({
    ...r, order: i, fromDay: C.dayFromParts({ y: r.from, m: 1, d: 1 }), toDay: r.to == null ? null : C.dayFromParts({ y: r.to, m: 1, d: 1 }, 'end'),
  }));
  return { ...city, records };
}

function preparePerson(person, pIndex) {
  const stops = person.stops.map((s, i) => {
    const precision = s.precision || C.nativePrecision(s);
    const resolutionDays = { year: C.resolutionDay(s, 'year'), month: C.resolutionDay(s, 'month'), day: C.resolutionDay(s, 'day') };
    const dateText = C.formatDateParts(s, precision, s.approx);
    return { ...s, index: i, precision, resolutionDays, dateText, anchorDay: resolutionDays[precision] };
  });
  return { ...person, order: pIndex, color: PERSON_COLORS[person.id] || '#b23a2b', stops };
}

function prepareEra(era, index) {
  return { ...era, index, accent: ERA_ACCENT[index % ERA_ACCENT.length], startDay: C.dayFromParts(era.from, 'start'), endDay: C.dayFromParts(era.to, 'end') };
}

function prepareRiverPhase(phase) {
  const fromDay = C.dayFromParts({ y: phase.from, m: 1, d: 1 });
  const endDay = phase.to == null ? C.TIMELINE_END_DAY : C.unitWindow(C.resolutionDay({ y: phase.to, m: 1, d: 1 }, 'year'), 'year').end;
  return { ...phase, fromDay, endDay };
}

function buildKeyDays() {
  const set = new Set();
  for (const e of D.eras) set.add(e.startDay);
  for (const s of D.snapshots) set.add(s.startDay);
  for (const ev of D.events) set.add(ev.startDay);
  for (const c of D.cities) for (const r of c.records) set.add(r.fromDay);
  for (const r of D.rivers) set.add(r.fromDay);
  set.add(PRC_DAY);
  return Array.from(set).filter(d => d >= C.TIMELINE_START_DAY && d <= C.TIMELINE_END_DAY).sort((a, b) => a - b);
}

function prepareData(raw) {
  D = {};
  D.raw = raw;
  D.method = raw.method;
  D.sources = raw.sources;
  D.sourceById = new Map(D.sources.map(s => [s.id, s]));
  D.sourceKindLabel = { ...SOURCE_KIND_FALLBACK };
  for (const s of D.sources) D.sourceKindLabel[s.kind] = s.kindLabel || D.sourceKindLabel[s.kind] || s.kind;
  // The visible timeline runs from Xia (c. 2070 BCE) through 1949. The raw
  // JSON files retain the wider 5000 BCE—2025 research set for future range
  // changes; out-of-range events and eras are excluded from the current page.
  D.eras = raw.dynasties.eras.map(prepareEra).filter(e => e.endDay >= C.TIMELINE_START_DAY && e.startDay <= C.TIMELINE_END_DAY);
  D.snapshots = raw.territories.snapshots.map(s => ({ ...s, startDay: C.dayFromParts({ y: s.start, m: 1, d: 1 }) })).sort((a, b) => a.startDay - b.startDay);
  D.snapByKey = new Map(D.snapshots.map(s => [s.id, s]));
  D.rivers = raw.rivers.phases.map(prepareRiverPhase);
  D.riverById = new Map(D.rivers.map(p => [p.id, p]));
  D.cities = raw.cities.cities.map(prepareCity);
  D.cityById = new Map(D.cities.map(c => [c.id, c]));
  D.people = raw.people.people.map(preparePerson);
  D.personById = new Map(D.people.map(p => [p.id, p]));
  D.events = raw.events.events.map(prepareEvent)
    .filter(ev => ev.startDay >= C.TIMELINE_START_DAY && ev.startDay <= C.TIMELINE_END_DAY)
    .sort((a, b) => a.startDay - b.startDay || (a.order - b.order));
  D.eventById = new Map(D.events.map(e => [e.id, e]));
  D.world = raw.world;
  D.modern = raw.modern;
  D.keyDays = buildKeyDays();
  D.stats = computeStats();
}

function loadLayerPrefs() {
  try {
    const raw = localStorage.getItem('shanhe.layers.v1');
    if (!raw) return;
    const parsed = JSON.parse(raw);
    for (const key of Object.keys(LAYER_DEFAULTS)) if (typeof parsed[key] === 'boolean') state.layers[key] = parsed[key];
  } catch (e) { /* localStorage can be unavailable in private contexts */ }
}
function saveLayerPrefs() {
  try { localStorage.setItem('shanhe.layers.v1', JSON.stringify(state.layers)); } catch (e) { /* ignore */ }
}

/* ---------------- Snapshot & era lookup ---------------- */
function getEraForDay(day) {
  let found = null;
  for (const e of D.eras) if (day >= e.startDay && day <= e.endDay) {
    if (!found || e.startDay > found.startDay) found = e;
  }
  if (found) return found;
  // fallback for dates inside the global range but between era rows
  let prev = D.eras[0];
  for (const e of D.eras) if (day >= e.startDay) prev = e;
  return prev;
}
function getSnapshotForDay(day) {
  if (day >= PRC_DAY) return { kind: 'modern', snap: null, start: 1949.75 };
  let found = null;
  for (const s of D.snapshots) if (s.startDay <= day) found = s; else break;
  if (!found) return null;
  const idx = D.snapshots.indexOf(found);
  const next = D.snapshots[idx + 1] || null;
  const useEnd = next ? next.startDay - 1 : PRC_DAY - 1;
  return { kind: 'historical', snap: found, start: found.start, useEnd, next };
}
function activeCityRecord(city, year) {
  // Changeovers often happen within a year. Treat same-year boundary records as
  // successive states and let the later record win, matching the detail panel.
  let found = null;
  for (const r of city.records) {
    if (year >= r.from && (r.to == null || year <= r.to)) found = r;
  }
  return found;
}
function currentRiverPhase(day) {
  let found = D.rivers[0];
  for (const p of D.rivers) if (p.fromDay <= day) found = p; else break;
  return found;
}
function currentPerson() {
  return D.personById.get(state.personId) || D.people[0];
}

function selectedPersons() {
  const ids = Array.isArray(state.personIds) ? state.personIds : [];
  let people = ids.map(id => D.personById.get(id)).filter(Boolean);
  const primary = currentPerson();
  if (primary && !people.some(p => p.id === primary.id)) people.unshift(primary);
  return people.length ? people : [currentPerson()];
}

function personStopIndexAt(person, day, precision) {
  const usePrecision = ['year', 'month', 'day'].includes(precision) ? precision : 'year';
  let idx = -1;
  for (let i = 0; i < person.stops.length; i++) {
    if (person.stops[i].resolutionDays[usePrecision] <= day) idx = i;
    else break;
  }
  return idx;
}

function haversineKm(lon1, lat1, lon2, lat2) {
  const rad = Math.PI / 180;
  const dLat = (lat2 - lat1) * rad;
  const dLon = (lon2 - lon1) * rad;
  const a = Math.sin(dLat / 2) ** 2 + Math.cos(lat1 * rad) * Math.cos(lat2 * rad) * Math.sin(dLon / 2) ** 2;
  return 6371.0088 * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
}

function bioDateGapText(days) {
  if (days < 1) return '同期';
  if (days < 365) return `约${Math.max(1, Math.round(days / 30.44))}个月`;
  return `约${(days / 365.2425).toFixed(1)}年`;
}

function bioShortPlace(name) {
  return String(name || '').replace(/（[^）]*）/g, '').trim() || String(name || '');
}

const BIO_INTERSECTION_CACHE = { key: '', items: [] };

function selectedPersonIntersections(persons) {
  const key = persons.map(p => p.id).join('|');
  if (BIO_INTERSECTION_CACHE.key === key) return BIO_INTERSECTION_CACHE.items;
  const items = computePersonIntersections(persons);
  BIO_INTERSECTION_CACHE.key = key;
  BIO_INTERSECTION_CACHE.items = items;
  return items;
}

function computePersonIntersections(persons) {
  const out = [];
  const seen = new Set();
  for (let ai = 0; ai < persons.length; ai++) {
    for (let bi = ai + 1; bi < persons.length; bi++) {
      const A = persons[ai], B = persons[bi];
      for (let i = 0; i < A.stops.length; i++) {
        const a = A.stops[i];
        for (let j = 0; j < B.stops.length; j++) {
          const b = B.stops[j];
          const distance = haversineKm(a.lon, a.lat, b.lon, b.lat);
          if (distance > 100) continue;
          const dayDiff = Math.abs(a.anchorDay - b.anchorDay);
          const key = `${A.id}|${B.id}|${Math.round(((a.lat + b.lat) / 2) * 2)}|${Math.round(((a.lon + b.lon) / 2) * 2)}`;
          if (seen.has(key)) continue;
          seen.add(key);
          const placeA = bioShortPlace(a.place), placeB = bioShortPlace(b.place);
          out.push({
            id: `${A.id}-${B.id}-${i}-${j}`,
            a: { person: A, stop: a, index: i },
            b: { person: B, stop: b, index: j },
            distance, dayDiff,
            kind: dayDiff <= 730 ? 'near' : 'far',
            kindLabel: dayDiff <= 730 ? '时空相近' : '同地异时',
            placeText: placeA === placeB ? placeA : `${placeA} / ${placeB}`,
            lat: (a.lat + b.lat) / 2,
            lon: (a.lon + b.lon) / 2,
          });
        }
      }
    }
  }
  out.sort((a, b) => {
    const order = { near: 0, far: 1 };
    return order[a.kind] - order[b.kind] || a.dayDiff - b.dayDiff || a.distance - b.distance;
  });
  return out;
}

// Macro mode shows historical events through 1949; biography mode continues to
// 1997 so the later lives of Zhou Enlai and Deng Xiaoping remain navigable.
function timelineEndDay() {
  return state.mode === 'bio' ? C.BIO_TIMELINE_END_DAY : C.TIMELINE_END_DAY;
}

/* ---------------- Deep links and initial state ---------------- */
function setInitialState(raw) {
  const params = new URLSearchParams(window.location.search);
  const fullStart = C.TIMELINE_START_DAY, fullEnd = C.TIMELINE_END_DAY;
  const bioFullEnd = C.BIO_TIMELINE_END_DAY;
  const macroDefaultDay = C.dayFromParts({ y: 1900, m: 1, d: 1 });
  state.stored.macro = { day: macroDefaultDay, precision: 'year', viewStart: fullStart, viewEnd: fullEnd };
  const defPerson = D.personById.get('libai') || D.people[0];
  const defStop = defPerson.stops[0];
  state.personId = defPerson.id;
  state.personIds = [defPerson.id];
  state.stopIndex = 0;
  state.stored.bio = { day: defStop.resolutionDays[defStop.precision], precision: defStop.precision, viewStart: fullStart, viewEnd: bioFullEnd };
  state.mode = 'macro';
  state.cursorDay = macroDefaultDay;
  state.precision = 'year';
  state.viewStart = fullStart;
  state.viewEnd = fullEnd;
  state.selectedEventId = null; state.selectedCityId = null; state.selectedRiverId = null;
  state.mobileInfoOpen = false; state.playing = null;
  state.historyScope = 'all';
  const scopeParam = params.get('scope');
  if (HISTORY_SCOPE_LABELS[scopeParam]) state.historyScope = scopeParam;
  state.initialWorldView = params.get('view') === 'world' || (!params.get('view') && ['world', 'europe', 'exchange', 'japan', 'japanWar', 'southeastAsia', 'southeastAsiaChina'].includes(state.historyScope));

  if (params.get('mode') === 'bio') state.mode = 'bio';
  const listedPersons = (params.get('persons') || '')
    .split(',')
    .map(id => id.trim())
    .filter(id => D.personById.has(id));
  if (listedPersons.length) state.personIds = Array.from(new Set(listedPersons));
  if (params.get('person') && D.personById.has(params.get('person'))) {
    state.personId = params.get('person');
    if (listedPersons.length) {
      if (!state.personIds.includes(state.personId)) state.personIds.unshift(state.personId);
    } else {
      state.personIds = [state.personId];
    }
  } else if (listedPersons.length) {
    state.personId = state.personIds[0];
  }
  if (!state.personIds.length) state.personIds = [state.personId];
  const maxLinkYear = state.mode === 'bio' ? C.BIO_TIMELINE_END.y : C.TIMELINE_END.y;
  const precisionParam = ['year', 'month', 'day'].includes(params.get('precision')) ? params.get('precision') : null;
  let dateParts = null;
  if (params.get('date')) {
    const m = /^(-?\d+)-(\d{1,2})-(\d{1,2})$/.exec(params.get('date'));
    if (m) {
      const y = Number(m[1]), month = Number(m[2]), day = Number(m[3]);
      if (Number.isFinite(y) && y !== 0 && y >= C.TIMELINE_START.y && y <= maxLinkYear && month >= 1 && month <= 12 && day >= 1 && day <= 31) dateParts = { y, m: month, d: day };
    }
  } else if (params.get('year') != null) {
    const y = Number(params.get('year'));
    if (Number.isFinite(y) && Number.isInteger(y) && y !== 0 && y >= C.TIMELINE_START.y && y <= maxLinkYear) dateParts = { y, m: null, d: null };
  }
  const dateDay = dateParts
    ? (dateParts.d != null ? C.dayFromParts(dateParts) : (dateParts.m != null ? C.dayFromParts({ y: dateParts.y, m: dateParts.m, d: 1 }) : C.dayFromParts({ y: dateParts.y, m: 1, d: 1 })))
    : null;
  const datePrecision = dateParts ? (dateParts.d != null ? 'day' : (dateParts.m != null ? 'month' : 'year')) : null;

  if (state.mode === 'bio') {
    const person = currentPerson();
    if (dateParts) {
      let idx = -1;
      for (let i = 0; i < person.stops.length; i++) {
        if (person.stops[i].resolutionDays[datePrecision] <= dateDay) idx = i; else break;
      }
      if (idx >= 0) {
        state.stopIndex = idx;
        if (precisionParam) {
          state.precision = precisionParam;
          state.cursorDay = C.snapToPrecision(dateDay, precisionParam);
        } else {
          const stop = person.stops[idx];
          state.precision = stop.precision;
          state.cursorDay = stop.resolutionDays[stop.precision];
        }
      } else {
        state.stopIndex = -1;
        state.precision = precisionParam || datePrecision;
        state.cursorDay = C.snapToPrecision(dateDay, state.precision);
      }
    } else {
      const stop = person.stops[0];
      state.stopIndex = 0;
      state.precision = precisionParam || stop.precision;
      state.cursorDay = precisionParam ? C.snapToPrecision(stop.resolutionDays[stop.precision], precisionParam) : stop.resolutionDays[stop.precision];
    }
    state.stored.bio = { day: state.cursorDay, precision: state.precision, viewStart: fullStart, viewEnd: bioFullEnd };
  } else {
    if (dateParts) {
      state.precision = precisionParam || datePrecision;
      state.cursorDay = C.snapToPrecision(dateDay, state.precision);
    } else if (precisionParam) {
      state.precision = precisionParam;
    }
    state.stored.macro = { day: state.cursorDay, precision: state.precision, viewStart: fullStart, viewEnd: fullEnd };
  }
  state.viewStart = fullStart;
  state.viewEnd = state.mode === 'bio' ? bioFullEnd : fullEnd;
  state.skipIntro = Boolean(params.get('year') != null || params.get('date') || params.get('mode') || params.get('person') || params.get('view') || params.get('precision') || params.get('scope'));
  if (state.initialWorldView) state.skipIntro = true;
}

/* ---------------- Main update loop ---------------- */
function scheduleUpdate() {
  if (refs.updateRAF) return;
  refs.updateRAF = requestAnimationFrame(() => {
    refs.updateRAF = 0;
    updateAll();
  });
}

function updateAll() {
  if (!ready) return;
  updateTimelineChrome();
  updateTerritory();
  updateCities();
  updateRivers();
  updateEvents();
  updateBioMap();
  updateGeoLabelVisibility();
  updateInfoCard();
  updateRightPanel();
  updateLayerControls();
  updatePlayUI();
  applyZoomVisibility();
}

/* Placeholder for the rest of the app logic; filled below. */

/* ============================================================
   Map
   ============================================================ */
function baseWorldStyle() {
  return { fillColor: '#e7ddc8', fillOpacity: 0.98, color: '#c7b9a0', weight: 0.65, opacity: 0.8 };
}
function modernReferenceStyle() {
  return { color: '#304c68', weight: 1.3, opacity: 0.62, dashArray: '5 6', fill: false };
}

function createPanes() {
  const paneDefs = {
    basePane: 400, territoryPane: 410, modernPane: 420, geoPane: 425,
    riverPane: 430, riverLabelPane: 432, polityLabelPane: 435,
    bioRoutePane: 440, cityPane: 450, eventPane: 460, bioPane: 470,
  };
  for (const [name, z] of Object.entries(paneDefs)) {
    const pane = map.createPane(name);
    pane.style.zIndex = String(z);
  }
}

function initMap() {
  map = L.map('map', {
    zoomControl: false,
    attributionControl: false,
    minZoom: 0.8,
    maxZoom: 9,
    zoomSnap: 0.25,
    zoomDelta: 0.5,
    wheelPxPerZoomLevel: 100,
    worldCopyJump: true,
    preferCanvas: false,
  });
  map.setView([27, 104], 2.2, { animate: false });
  createPanes();

  refs.baseLayer = L.geoJSON(D.world, { pane: 'basePane', interactive: false, style: baseWorldStyle }).addTo(map);
  refs.modernRef = L.geoJSON(D.modern, { pane: 'modernPane', interactive: false, style: modernReferenceStyle });
  if (state.layers.modern) refs.modernRef.addTo(map);

  refs.cityGroup = L.layerGroup().addTo(map);
  refs.eventGroup = L.layerGroup().addTo(map);
  refs.riverGroup = L.layerGroup().addTo(map);
  refs.riverLabelGroup = L.layerGroup().addTo(map);
  refs.polityLabelGroup = L.layerGroup().addTo(map);
  refs.routeGroup = L.layerGroup().addTo(map);
  refs.stopGroup = L.layerGroup().addTo(map);
  refs.intersectionGroup = L.layerGroup().addTo(map);
  refs.geoLabelGroup = L.layerGroup().addTo(map);

  initGeoLabels();

  map.on('zoomend', () => {
    applyZoomVisibility();
    scheduleCityLabelLayout();
  });
  map.on('moveend', scheduleCityLabelLayout);
  map.on('click', () => {
    if (!refs.layerRefs.popover || refs.layerRefs.popover.hidden) return;
    closeLayerPopover();
  });
}

function initGeoLabels() {
  refs.geoLabelEntries = [];
  refs.geoLabelGroup.clearLayers();
  for (const g of GEO_LABELS) {
    const icon = L.divIcon({
      className: 'geo-label-wrap',
      html: `<div class="geo-label ${g.cls}">${esc(g.text)}</div>`,
      iconSize: [0, 0], iconAnchor: [0, 0],
    });
    const marker = L.marker([g.lat, g.lon], { pane: 'geoPane', interactive: false, icon, keyboard: false });
    marker.addTo(refs.geoLabelGroup);
    refs.geoLabelEntries.push({ marker, world: !!g.world, minZoom: g.world ? (WORLD_LABEL_MIN_ZOOM[g.text] || 0) : 0 });
  }
}

function applyZoomVisibility() {
  if (!map || !refs.stage) return;
  const zoom = map.getZoom();
  const far = zoom < WORLD_ZOOM_LIMIT;
  refs.stage.classList.toggle('zoom-far', far);
  refs.stage.classList.toggle('zoom-dense', zoom < 3.35);
  for (const entry of refs.geoLabelEntries) {
    const el = entry.marker.getElement();
    if (!el) continue;
    const target = el.querySelector('.geo-label');
    if (!target) continue;
    const show = state.layers.geoLabels && (entry.world ? (far && zoom >= entry.minZoom) : !far);
    target.style.display = show ? '' : 'none';
  }
}

function updateGeoLabelVisibility() {
  applyZoomVisibility();
}

function scheduleCityLabelLayout() {
  if (refs.labelRAF) return;
  refs.labelRAF = requestAnimationFrame(() => {
    refs.labelRAF = 0;
    layoutCityLabels();
    layoutActiveStopLabel();
  });
}

function layoutActiveStopLabel() {
  if (!map || state.mode !== 'bio' || state.stopIndex < 0) return;
  const marker = document.querySelector('.stop-marker.is-primary-active');
  const label = marker?.querySelector('.stop-active-label');
  if (!marker || !label) return;
  marker.classList.remove('label-left');
  const stop = currentPerson().stops[state.stopIndex];
  if (!stop) return;
  const point = map.latLngToContainerPoint([stop.lat, stop.lon]);
  const mapRect = map.getContainer().getBoundingClientRect();
  let leftLimit = mapRect.left + 8;
  let rightLimit = mapRect.right - 8;
  if (!isMobile()) {
    leftLimit = Math.max(leftLimit, refs.infoCard.getBoundingClientRect().right + 10);
    rightLimit = Math.min(rightLimit, refs.rightPanel.getBoundingClientRect().left - 10);
  }
  const x = mapRect.left + point.x;
  const width = label.offsetWidth || 0;
  if (x + 31 + width > rightLimit && x - 31 - width >= leftLimit) marker.classList.add('label-left');
}

function layoutCityLabels() {
  if (!map) return;
  const markers = refs.cityMarkers;
  if (!markers.length) return;
  const zoom = map.getZoom();
  if (zoom < WORLD_ZOOM_LIMIT) return;
  const entries = [];
  const allowedPriority = zoom < 3.2 ? 1 : (zoom < 3.9 ? 2 : 3);
  for (const item of markers) {
    const el = item.marker.getElement();
    if (!el) continue;
    const inner = el.querySelector('.city-marker');
    const label = el.querySelector('.city-name');
    if (!inner || !label) continue;
    inner.classList.remove('is-collided', 'label-above', 'label-below');
    const selected = item.city.id === state.selectedCityId;
    if (!selected && item.city.priority > allowedPriority) { inner.classList.add('is-collided'); continue; }
    const pt = map.latLngToContainerPoint(item.marker.getLatLng());
    entries.push({ item, inner, label, x: pt.x, y: pt.y, w: label.offsetWidth, h: label.offsetHeight || 18, selected, priority: item.city.priority });
  }
  entries.sort((a, b) => (Number(b.selected) - Number(a.selected)) || (a.priority - b.priority));
  const placed = [];
  const overlaps = (a, b) => a.x1 < b.x2 && a.x2 > b.x1 && a.y1 < b.y2 && a.y2 > b.y1;
  for (const e of entries) {
    // Try three positions: level with the dot, above, and below. Dense areas such as
    // the Yangtze delta then keep more names visible without deleting the dots.
    const candidates = [
      { cls: '', dy: 0 },
      { cls: 'label-above', dy: -15 },
      { cls: 'label-below', dy: 15 },
    ];
    let chosen = null;
    for (const c of candidates) {
      const box = { x1: e.x + 9, x2: e.x + 14 + e.w, y1: e.y + c.dy - e.h / 2 - 2, y2: e.y + c.dy + e.h / 2 + 2 };
      if (!placed.some(p => overlaps(box, p))) { chosen = { c, box }; break; }
    }
    if (chosen) {
      if (chosen.c.cls) e.inner.classList.add(chosen.c.cls);
      placed.push(chosen.box);
    } else if (!e.selected) {
      e.inner.classList.add('is-collided');
    } else {
      placed.push({ x1: e.x + 9, x2: e.x + 14 + e.w, y1: e.y - e.h / 2 - 2, y2: e.y + e.h / 2 + 2 });
    }
  }
}

function getFocusPadding(factor = 0.8) {
  const stageRect = refs.stage.getBoundingClientRect();
  const size = map.getSize();
  if (isMobile()) {
    const panelRect = refs.rightPanel.getBoundingClientRect();
    const tlRect = refs.timeline.getBoundingClientRect();
    const limit = Math.min(panelRect.top, tlRect.top) - stageRect.top;
    return {
      left: 10 * factor,
      right: 10 * factor,
      top: 44 * factor,
      bottom: size.y - limit + 10 * factor,
    };
  }
  const infoRect = refs.infoCard.getBoundingClientRect();
  const panelRect = refs.rightPanel.getBoundingClientRect();
  const tlRect = refs.timeline.getBoundingClientRect();
  return {
    left: (infoRect.right - stageRect.left + 20) * factor,
    right: (stageRect.right - panelRect.left + 20) * factor,
    top: 18 * factor,
    bottom: (stageRect.bottom - tlRect.top + 18) * factor,
  };
}

function fitChina(animate = true) {
  if (!map) return;
  const pad = getFocusPadding(0.86);
  const opts = {
    paddingTopLeft: [pad.left, pad.top],
    paddingBottomRight: [pad.right, pad.bottom],
    maxZoom: 5.2,
    animate,
    duration: animate ? (prefersReduced() ? 0 : 1.8) : 0,
    easeLinearity: 0.25,
  };
  map.flyToBounds(CHINA_BOUNDS, opts);
}

function fitWorld(animate = true) {
  if (!map) return;
  const pad = getFocusPadding(0.72);
  map.flyToBounds(WORLD_BOUNDS, {
    paddingTopLeft: [pad.left, pad.top],
    paddingBottomRight: [pad.right, pad.bottom],
    maxZoom: 3,
    animate,
    duration: animate ? (prefersReduced() ? 0 : 1.4) : 0,
  });
}

function focusPoint(lon, lat, minZoom = 4.5) {
  if (!map) return;
  const zoom = Math.max(map.getZoom(), minZoom);
  const pad = getFocusPadding(0.94);
  const size = map.getSize();
  const usableCenter = L.point((pad.left + (size.x - pad.right)) / 2, (pad.top + (size.y - pad.bottom)) / 2);
  const point = map.project(L.latLng(lat, lon), zoom);
  const center = map.unproject(point.add(L.point(size.x / 2 - usableCenter.x, size.y / 2 - usableCenter.y)), zoom);
  map.flyTo(center, zoom, { animate: !prefersReduced(), duration: prefersReduced() ? 0 : 0.85, easeLinearity: 0.25 });
}

function fitPersonRoutes(persons, animate = true) {
  const stops = (persons || []).flatMap(p => p.stops || []);
  if (!map || !stops.length) return;
  const bounds = L.latLngBounds(stops.map(s => [s.lat, s.lon]));
  const pad = getFocusPadding(0.84);
  map.flyToBounds(bounds, {
    paddingTopLeft: [pad.left, pad.top],
    paddingBottomRight: [pad.right, pad.bottom],
    maxZoom: 5,
    animate,
    duration: prefersReduced() ? 0 : 1.1,
    easeLinearity: 0.25,
  });
}

function fitPersonRoute(person, animate = true) {
  fitPersonRoutes([person], animate);
}

/* ============================================================
   Territory, cities, rivers, events, biography routes
   ============================================================ */
function snapshotStyle(feature) {
  const p = feature.properties || {};
  const tint = p.tint || (p.role === 'main' ? '#b23a2b' : '#a76246');
  if (p.role === 'main') {
    return { fillColor: tint, fillOpacity: 0.20, color: tint, weight: 1.8, opacity: 0.92, lineJoin: 'round' };
  }
  if (p.role === 'rival') {
    return { fillColor: tint, fillOpacity: 0.20, color: tint, weight: 1.15, opacity: 0.86, lineJoin: 'round' };
  }
  if (p.role === 'protectorate') {
    return { fillColor: tint, fillOpacity: 0.10, color: tint, weight: 1.1, opacity: 0.74, dashArray: '4 5', lineJoin: 'round' };
  }
  return { fillColor: '#cfc2a8', fillOpacity: 0.40, color: '#a99b82', weight: 0.65, opacity: 0.55, dashArray: '2 4' };
}

function snapshotLabelList(snapshot) {
  if (snapshot.id === 'hb_zhou') return [{ title: '周', role: 'main', anchor: [112.7, 34.6] }];
  if (snapshot.id === 'hb_spring') return [{ title: '周及诸侯', role: 'main', anchor: [112.7, 34.9] }];
  const features = snapshot.features?.features || [];
  const labels = [];
  const used = new Set();
  const push = (f, role, max) => {
    const p = f.properties || {};
    if (!p.anchor || !Array.isArray(p.anchor)) return;
    const title = p.title || f.id;
    if (!title || used.has(title)) return;
    if (labels.filter(l => l.role === role).length >= max) return;
    used.add(title);
    labels.push({ title, role, anchor: p.anchor });
  };
  const main = features.filter(f => f.properties?.role === 'main');
  for (const f of main) push(f, 'main', 1);
  const rivals = features.filter(f => f.properties?.role === 'rival');
  for (const f of rivals) {
    const title = f.properties?.title || '';
    // Leaseholds, coalitions and small dependencies carry parenthetical qualifiers;
    // these are better read from the snapshot caption than stamped across the map.
    if (title.length > 8 || /[（(·／]/.test(title)) continue;
    push(f, 'rival', 8);
  }
  const prot = features.filter(f => f.properties?.role === 'protectorate');
  for (const f of prot) {
    const title = f.properties?.title || '';
    if (/[（(·／]/.test(title)) continue;
    push(f, 'protectorate', 2);
  }
  return labels;
}

function addPolityLabels(labels) {
  refs.polityLabelGroup.clearLayers();
  for (const item of labels) {
    if (!Array.isArray(item.anchor) || item.anchor.length < 2) continue;
    const html = `<div class="polity-label ${esc(item.role)}">${esc(item.title)}</div>`;
    const icon = L.divIcon({ className: 'polity-label-wrap', html, iconSize: [0, 0], iconAnchor: [0, 0] });
    const marker = L.marker([item.anchor[1], item.anchor[0]], { pane: 'polityLabelPane', interactive: false, icon, keyboard: false });
    marker.addTo(refs.polityLabelGroup);
  }
}

function updateTerritory() {
  if (!map) return;
  if (!state.layers.territory) {
    if (refs.territoryLayer) { map.removeLayer(refs.territoryLayer); refs.territoryLayer = null; }
    refs.territoryKey = null;
    refs.polityLabelGroup.clearLayers();
    return;
  }
  const info = getSnapshotForDay(state.cursorDay);
  if (!info) {
    if (refs.territoryLayer) { map.removeLayer(refs.territoryLayer); refs.territoryLayer = null; }
    refs.territoryKey = null;
    refs.polityLabelGroup.clearLayers();
    return;
  }
  const key = info.kind === 'modern' ? 'modern' : info.snap.id;
  if (key === refs.territoryKey && refs.territoryLayer) return;
  if (refs.territoryLayer) { map.removeLayer(refs.territoryLayer); refs.territoryLayer = null; }
  if (info.kind === 'modern') {
    refs.territoryLayer = L.geoJSON(D.modern, {
      pane: 'territoryPane', interactive: false,
      style: () => ({ fillColor: '#b23a2b', fillOpacity: 0.16, color: '#8f2e23', weight: 1.8, opacity: 0.9, lineJoin: 'round' }),
    }).addTo(map);
    addPolityLabels([{ title: '中国', role: 'main', anchor: [104.0, 35.2] }]);
  } else {
    const snap = info.snap;
    refs.territoryLayer = L.geoJSON(snap.features, {
      pane: 'territoryPane', interactive: false, style: snapshotStyle,
    }).addTo(map);
    addPolityLabels(snapshotLabelList(snap));
  }
  refs.territoryKey = key;
}

function updateCities() {
  if (!map) return;
  if (!state.layers.cities) {
    refs.cityGroup.clearLayers();
    refs.cityMarkers = [];
    refs.lastCityKey = null;
    return;
  }
  const year = C.partsFromDay(state.cursorDay).y;
  const active = [];
  for (const city of D.cities) {
    const rec = activeCityRecord(city, year);
    if (rec) active.push({ city, rec });
  }
  const key = active.map(x => `${x.city.id}:${x.rec.name}:${x.city.id === state.selectedCityId ? '1' : '0'}`).join('|');
  if (key === refs.lastCityKey) return;
  refs.lastCityKey = key;
  refs.cityGroup.clearLayers();
  refs.cityMarkers = [];
  for (const { city, rec } of active) {
    const selected = city.id === state.selectedCityId;
    const html = `<div class="city-marker priority-${city.priority}${selected ? ' is-selected' : ''}"><span class="city-dot"></span><span class="city-name">${esc(rec.name)}</span></div>`;
    const icon = L.divIcon({ className: 'city-marker-wrap', html, iconSize: [0, 0], iconAnchor: [0, 0] });
    const marker = L.marker([city.coords[1], city.coords[0]], { pane: 'cityPane', icon, riseOnHover: true, zIndexOffset: 200 });
    const tip = `<b>${esc(rec.name)}</b><br>今${esc(city.modern)}${state.mode === 'macro' ? ' · 点击查看沿革' : ''}`;
    marker.bindTooltip(tip, { direction: 'top', offset: [0, -8], opacity: 1 });
    marker.on('click', () => {
      if (state.mode !== 'macro') return;
      if (state.playing) stopPlayback();
      selectCity(city.id);
    });
    marker.addTo(refs.cityGroup);
    refs.cityMarkers.push({ marker, city, rec });
  }
  scheduleCityLabelLayout();
}

function updateRivers() {
  if (!map) return;
  if (!state.layers.rivers) {
    refs.riverGroup.clearLayers();
    refs.riverLabelGroup.clearLayers();
    refs.lastRiverKey = null;
    return;
  }
  const phase = currentRiverPhase(state.cursorDay);
  const selected = state.selectedRiverId === phase.id;
  const key = `${phase.id}:${selected ? '1' : '0'}`;
  if (key === refs.lastRiverKey) return;
  refs.lastRiverKey = key;
  refs.riverGroup.clearLayers();
  refs.riverLabelGroup.clearLayers();
  const lowConfidence = ['preqin', 'south', 'huayuankou'].includes(phase.id);
  for (const line of phase.lines) {
    const poly = L.polyline(line, {
      pane: 'riverPane', color: selected ? '#1f5867' : '#3d6d7a', weight: selected ? 3.6 : 2.4, opacity: selected ? 0.98 : 0.86,
      lineJoin: 'round', lineCap: 'round', dashArray: lowConfidence ? '7 5' : null,
    });
    poly.bindTooltip(`<b>黄河下游 · ${esc(phase.label)}</b><br>${esc(phase.dateLabel)} · 点击查看改道说明`, { sticky: true });
    poly.on('click', () => {
      if (state.mode !== 'macro') return;
      if (state.playing) stopPlayback();
      selectRiverPhase(phase.id, { fly: false });
    });
    poly.addTo(refs.riverGroup);
  }
  const labelAt = RIVER_LABEL_POINTS[phase.id] || phase.labelAt;
  if (labelAt) {
    const label = L.divIcon({
      className: 'river-label-wrap',
      html: `<div class="river-label"><span class="r-glyph">河</span><span>黄河下游<small>${esc(phase.label)} · 示意</small></span></div>`,
      iconSize: [0, 0], iconAnchor: [0, 0],
    });
    const marker = L.marker([labelAt[1], labelAt[0]], { pane: 'riverLabelPane', icon: label, riseOnHover: true });
    marker.bindTooltip(`<b>黄河下游</b><br>${esc(phase.name)}`, { direction: 'top', offset: [0, -10] });
    marker.on('click', () => {
      if (state.mode !== 'macro') return;
      if (state.playing) stopPlayback();
      selectRiverPhase(phase.id, { fly: false });
    });
    marker.addTo(refs.riverLabelGroup);
  }
}

function inChinaScope(ev) {
  const t = ev.tags;
  if (t.includes('欧洲史') || t.includes('世界史') || t.includes('朝鲜半岛')) return false;
  if (t.includes('日本史') && !t.includes('日本侵华')) return false;
  if (t.includes('日本侵略东南亚') && !t.includes('日本侵华')) return false;
  if (t.includes('东南亚') && !t.includes('中国—东南亚') && !t.includes('日本侵华')) return false;
  return true;
}

function historyScopeEvents() {
  if (state.historyScope === 'world') return D.events.filter(ev => ev.tags.includes('世界史') || ev.tags.includes('欧洲史'));
  if (state.historyScope === 'europe') return D.events.filter(ev => ev.tags.includes('欧洲史'));
  if (state.historyScope === 'exchange') return D.events.filter(ev => ev.tags.includes('中西关系'));
  if (state.historyScope === 'chinaKorea') return D.events.filter(ev => ev.tags.includes('中韩关系'));
  if (state.historyScope === 'korea') return D.events.filter(ev => ev.tags.includes('朝鲜半岛') || ev.tags.includes('中韩关系'));
  if (state.historyScope === 'japan') return D.events.filter(ev => ev.tags.includes('日本史') || ev.tags.includes('日本侵华') || ev.tags.includes('日本侵略东南亚'));
  if (state.historyScope === 'japanWar') return D.events.filter(ev => ev.tags.includes('日本侵华') || ev.tags.includes('日本侵略东南亚'));
  if (state.historyScope === 'southeastAsia') return D.events.filter(ev => ev.tags.includes('东南亚'));
  if (state.historyScope === 'southeastAsiaChina') return D.events.filter(ev => ev.tags.includes('中国—东南亚'));
  if (state.historyScope === 'china') return D.events.filter(inChinaScope);
  return D.events;
}

function getEventContext(day, precision) {
  const win = C.unitWindow(day, precision);
  const active = [];
  const prev = [];
  const next = [];
  for (const ev of historyScopeEvents()) {
    if (ev.displayEndDay >= win.start && ev.startDay <= win.end) active.push(ev);
    else if (ev.displayEndDay < win.start) prev.push(ev);
    else if (ev.startDay > win.end) next.push(ev);
  }
  prev.sort((a, b) => a.displayEndDay - b.displayEndDay);
  next.sort((a, b) => a.startDay - b.startDay);
  return {
    window: win,
    active,
    prev: prev.slice(-2).reverse(),
    next: next.slice(0, 2),
    prevCount: prev.length,
    nextCount: next.length,
  };
}

function updateEvents() {
  if (!map) return;
  if (state.mode !== 'macro' || !state.layers.events) {
    refs.eventGroup.clearLayers();
    refs.lastEventKey = null;
    return;
  }
  const ctx = getEventContext(state.cursorDay, state.precision);
  const listMap = new Map();
  for (const ev of ctx.active) listMap.set(ev.id, { ev, near: false });
  // Map markers show only the events of the current time unit (plus any selected event).
  if (state.selectedEventId && !listMap.has(state.selectedEventId)) {
    const ev = D.eventById.get(state.selectedEventId);
    if (ev) listMap.set(ev.id, { ev, near: false });
  }
  const list = Array.from(listMap.values());
  const key = `${state.precision}:${state.cursorDay}:${state.selectedEventId || ''}:${list.map(x => x.ev.id).join(',')}`;
  if (key === refs.lastEventKey) return;
  refs.lastEventKey = key;
  refs.eventGroup.clearLayers();
  refs.eventsById = new Map();
  for (const { ev, near } of list) {
    if (!ev.place || !Number.isFinite(ev.place.lon) || !Number.isFinite(ev.place.lat)) continue;
    const cat = CATEGORY[ev.category] || CATEGORY.politics;
    const selected = ev.id === state.selectedEventId;
    const icon = L.divIcon({
      className: 'event-marker-wrap',
      html: `<div class="event-marker${near ? ' is-near' : ''}${selected ? ' is-selected' : ''}" style="background:${cat.color}">${esc(cat.char)}</div>`,
      iconSize: [0, 0], iconAnchor: [0, 0],
    });
    const marker = L.marker([ev.place.lat, ev.place.lon], { pane: 'eventPane', icon, riseOnHover: true, zIndexOffset: selected ? 800 : 0 });
    marker.bindTooltip(`<b>${esc(ev.title)}</b><br>${esc(compactEventDate(ev))} · 点击查看`, { direction: 'top', offset: [0, -12] });
    marker.on('click', () => {
      if (state.mode !== 'macro') return;
      if (state.playing) stopPlayback();
      selectEvent(ev.id, { fly: true });
    });
    marker.addTo(refs.eventGroup);
    refs.eventsById.set(ev.id, marker);
  }
}

/* ---------------- Biography routes ---------------- */
function toRad(d) { return d * Math.PI / 180; }
function toDeg(r) { return r * 180 / Math.PI; }
function greatCirclePoints(a, b) {
  const lon1 = a.lon, lat1 = a.lat, lon2 = b.lon, lat2 = b.lat;
  const phi1 = toRad(lat1), phi2 = toRad(lat2);
  const lam1 = toRad(lon1), lam2 = toRad(lon2);
  const dphi = phi2 - phi1, dlam = lam2 - lam1;
  const h = Math.sin(dphi / 2) ** 2 + Math.cos(phi1) * Math.cos(phi2) * Math.sin(dlam / 2) ** 2;
  const delta = 2 * Math.asin(Math.min(1, Math.sqrt(h)));
  if (delta < 1e-6) return [[lat1, lon1], [lat2, lon2]];
  const n = clamp(Math.ceil(delta / toRad(4)), 4, 72);
  const pts = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n;
    const A = Math.sin((1 - t) * delta) / Math.sin(delta);
    const B = Math.sin(t * delta) / Math.sin(delta);
    const x = A * Math.cos(phi1) * Math.cos(lam1) + B * Math.cos(phi2) * Math.cos(lam2);
    const y = A * Math.cos(phi1) * Math.sin(lam1) + B * Math.cos(phi2) * Math.sin(lam2);
    const z = A * Math.sin(phi1) + B * Math.sin(phi2);
    pts.push([toDeg(Math.atan2(z, Math.sqrt(x * x + y * y))), toDeg(Math.atan2(y, x))]);
  }
  return pts;
}
function splitAtAntimeridian(points) {
  const parts = [];
  let current = [];
  for (const pt of points) {
    if (!current.length) { current.push(pt); continue; }
    const prev = current[current.length - 1];
    if (Math.abs(pt[1] - prev[1]) > 180) {
      const eastToWest = prev[1] > 0 && pt[1] < 0;
      const lonPrev = prev[1], lonCur = pt[1];
      const f = eastToWest ? (180 - lonPrev) / (lonCur + 360 - lonPrev) : (-180 - lonPrev) / (lonCur - 360 - lonPrev);
      const latCross = prev[0] + (pt[0] - prev[0]) * f;
      const crossLon = eastToWest ? 180 : -180;
      current.push([latCross, crossLon]);
      parts.push(current);
      current = [[latCross, -crossLon], pt];
    } else {
      current.push(pt);
    }
  }
  if (current.length) parts.push(current);
  return parts;
}
function buildRoutePolylines(stops, personColor, ghost = false) {
  const lines = [];
  const style = ghost
    ? { pane: 'bioRoutePane', color: personColor, weight: 1.2, opacity: 0.34, dashArray: '3 7', interactive: false, lineCap: 'round' }
    : { pane: 'bioRoutePane', color: personColor, weight: 2.4, opacity: 0.92, interactive: false, lineCap: 'round', lineJoin: 'round' };
  for (let i = 0; i < stops.length - 1; i++) {
    const a = stops[i], b = stops[i + 1];
    const pts = splitAtAntimeridian(greatCirclePoints(a, b));
    for (const part of pts) {
      if (part.length >= 2) lines.push(L.polyline(part, style));
    }
  }
  return lines;
}

function updateBioMap() {
  if (!map) return;
  const persons = selectedPersons();
  const active = state.mode === 'bio' && persons.length > 0;
  const routesVisible = active && state.layers.routes;
  const key = active
    ? `bio:${state.personId}:${state.layers.routes ? 'r' : '-'}:${persons.map(p => `${p.id}:${personStopIndexAt(p, state.cursorDay, state.precision)}`).join('|')}`
    : 'off';
  if (key === refs.lastBioKey) return;
  refs.lastBioKey = key;
  refs.routeGroup.clearLayers();
  refs.stopGroup.clearLayers();
  refs.intersectionGroup.clearLayers();
  if (!active) return;
  for (const person of persons) {
    const color = person.color;
    const idxNow = personStopIndexAt(person, state.cursorDay, state.precision);
    if (routesVisible) {
      const ghostLines = buildRoutePolylines(person.stops, color, true);
      for (const line of ghostLines) line.addTo(refs.routeGroup);
      const traveled = person.stops.slice(0, idxNow + 1);
      if (traveled.length >= 2) {
        const solid = buildRoutePolylines(traveled, color, false);
        for (const line of solid) line.addTo(refs.routeGroup);
      }
    }
    person.stops.forEach((s, idx) => {
      const isFuture = idx > idxNow;
      const isActive = idx === idxNow;
      const isPrimaryActive = isActive && person.id === state.personId;
      const cls = `stop-marker${isFuture ? ' is-future' : (isActive ? ' is-active' : ' is-past')}${isPrimaryActive ? ' is-primary-active' : ''}`;
      const html = `<div class="${cls}" style="--person-color:${color}">${idx + 1}${isPrimaryActive ? `<span class="stop-active-label"><b>${esc(s.title)}</b><small>${esc(s.dateText)} · ${esc(s.place)}</small></span>` : ''}</div>`;
      const icon = L.divIcon({ className: 'stop-marker-wrap', html, iconSize: [0, 0], iconAnchor: [0, 0] });
      const marker = L.marker([s.lat, s.lon], { pane: 'bioPane', icon, riseOnHover: true, zIndexOffset: isActive ? 500 : 0 });
      marker.bindTooltip(`<b>${esc(person.name)} · ${esc(s.title)}</b><br>${esc(s.dateText)} · ${esc(s.place)}`, { direction: 'top', offset: [0, -12] });
      marker.on('click', () => focusBioStop(person.id, idx, { fly: true }));
      marker.addTo(refs.stopGroup);
    });
  }
  if (routesVisible) {
    const intersections = selectedPersonIntersections(persons);
    for (const item of intersections.slice(0, 12)) {
      const marker = L.circleMarker([item.lat, item.lon], {
        pane: 'bioPane', radius: 8, color: '#a67c3d', weight: 1.5, opacity: 0.95,
        fillColor: '#fff5df', fillOpacity: 0.9, dashArray: '3 3', className: 'bio-intersection-circle',
      });
      marker.bindTooltip(`<b>${esc(item.a.person.name)} × ${esc(item.b.person.name)}</b><br>${esc(item.kindLabel)} · ${esc(item.placeText)}<br>${esc(item.a.stop.dateText)} · ${esc(item.b.stop.dateText)}`, { direction: 'top', offset: [0, -10] });
      marker.on('click', () => focusBioIntersection(item.a.person.id, item.a.index, item.lat, item.lon));
      marker.addTo(refs.intersectionGroup);
    }
  }
  scheduleCityLabelLayout();
}

/* ============================================================
   Timeline
   ============================================================ */
function initTimeline() {
  refs.timeline = $('#timeline');
  refs.ruler = $('#tlRuler');
  refs.canvas = $('#tlCanvas');
  refs.timelineRange = $('#tlRange');
  refs.tlCursor = $('#tlCursor');
  refs.tlTicks = $('#tlTicks');
  refs.tlHover = $('#tlHover');
  refs.tlReadout = $('#tlReadout');
  refs.tlViewLabel = $('#tlViewLabel');
  refs.btnPlay = $('#btnPlay');
  refs.playLabel = $('#playLabel');
  refs.playSpeed = $('#playSpeed');
  if (refs.playSpeed) refs.playSpeed.value = String(state.playbackSpeed);

  syncTimelineRange();
  refs.timelineRange.addEventListener('input', onRangeInput);
  refs.timelineRange.addEventListener('pointerdown', () => { if (state.playing) stopPlayback(); });
  refs.timelineRange.addEventListener('keydown', onRangeKeyDown);
  refs.ruler.addEventListener('pointermove', onRulerPointerMove);
  refs.ruler.addEventListener('pointerleave', hideTimelineHover);
  refs.ruler.addEventListener('wheel', onRulerWheel, { passive: false });
  refs.ruler.addEventListener('dblclick', () => { if (state.playing) stopPlayback(); resetTimelineView(); });
  $$('.tl-zoom button').forEach(btn => {
    btn.addEventListener('click', () => {
      if (state.playing) stopPlayback();
      const action = btn.dataset.tlZoom;
      if (action === 'in') zoomTimeline(2);
      else if (action === 'out') zoomTimeline(0.5);
      else resetTimelineView();
    });
  });
  if ('ResizeObserver' in window) {
    const ro = new ResizeObserver(() => scheduleTimelineDraw());
    ro.observe(refs.ruler);
  }
  window.addEventListener('resize', () => {
    if (map) map.invalidateSize();
    scheduleTimelineDraw();
    scheduleCityLabelLayout();
  });
  drawTimeline();
}

function scheduleTimelineDraw() {
  if (refs.timelineRAF) return;
  refs.timelineRAF = requestAnimationFrame(() => {
    refs.timelineRAF = 0;
    drawTimeline();
  });
}

function syncTimelineRange() {
  if (!refs.timelineRange) return;
  const r = refs.timelineRange;
  r.min = String(state.viewStart);
  r.max = String(state.viewEnd);
  r.step = '1';
  if (Number(r.value) !== state.cursorDay || Number(r.min) !== state.viewStart || Number(r.max) !== state.viewEnd) r.value = String(clamp(state.cursorDay, state.viewStart, state.viewEnd));
}

function viewLabelText() {
  const full = timelineEndDay() - C.TIMELINE_START_DAY;
  const span = state.viewEnd - state.viewStart;
  if (span >= full) return '全览';
  const p = span > 365 * 3 ? 'year' : (span > 60 ? 'month' : 'day');
  return `聚焦 ${compactViewDate(state.viewStart, p)}—${compactViewDate(state.viewEnd, p)}`;
}

function playbackVisualDay() {
  return state.playing && refs.playDisplayDay != null ? refs.playDisplayDay : state.cursorDay;
}

function liveReadoutContext() {
  if (state.playing === 'bio' && refs.bioPhase === 'travel') {
    return {
      day: Math.floor(refs.playDisplayDay ?? state.cursorDay),
      precision: refs.bioTransitPrecision || state.precision,
    };
  }
  return { day: state.cursorDay, precision: state.precision };
}

function setTimelineReadoutDom(day, precision) {
  if (!refs.tlReadout) return null;
  const readout = C.cursorReadout(day, precision);
  const eraWord = refs.tlReadout.querySelector('.tl-era-word');
  const year = refs.tlReadout.querySelector('.tl-year');
  const rest = refs.tlReadout.querySelector('.tl-rest');
  if (eraWord) eraWord.textContent = readout.era;
  if (year) year.textContent = readout.year;
  if (rest) rest.textContent = readout.rest;
  if (refs.timelineRange) refs.timelineRange.setAttribute('aria-valuetext', `${readout.era}${readout.year}${readout.rest}`);
  return readout;
}

function updateTimelineCursorDom(day) {
  const realDay = clamp(day, state.viewStart, state.viewEnd);
  const r = refs.timelineRange;
  if (r) {
    if (Number(r.min) !== state.viewStart) r.min = String(state.viewStart);
    if (Number(r.max) !== state.viewEnd) r.max = String(state.viewEnd);
    const wanted = String(clamp(Math.round(realDay), state.viewStart, state.viewEnd));
    if (r.value !== wanted) r.value = wanted;
  }
  const width = refs.ruler?.clientWidth || 0;
  if (width > 0) {
    const span = Math.max(1, state.viewEnd - state.viewStart);
    const pct = clamp((realDay - state.viewStart) / span, 0, 1);
    const usable = Math.max(1, width - 14);
    refs.tlCursor.style.left = `${7 + pct * usable}px`;
  }
}

function updateTimelineChrome() {
  if (!refs.tlReadout) return;
  const readoutCtx = liveReadoutContext();
  setTimelineReadoutDom(readoutCtx.day, readoutCtx.precision);
  updateTimelineCursorDom(playbackVisualDay());
  if (refs.tlViewLabel) refs.tlViewLabel.textContent = viewLabelText();
  const span = state.viewEnd - state.viewStart;
  const full = timelineEndDay() - C.TIMELINE_START_DAY;
  const inBtn = $('[data-tl-zoom="in"]');
  const outBtn = $('[data-tl-zoom="out"]');
  const resetBtn = $('[data-tl-zoom="reset"]');
  if (inBtn) inBtn.disabled = span <= MIN_VIEW_SPAN;
  if (outBtn) outBtn.disabled = span >= full;
  if (resetBtn) resetBtn.disabled = span >= full;
  updatePrecisionButtons();
}

function updatePrecisionButtons() {
  $$('.precision button').forEach(btn => {
    const active = btn.dataset.precision === state.precision;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-pressed', active ? 'true' : 'false');
  });
}

function drawTimeline() {
  if (!refs.ruler) return;
  drawTimelineCanvas();
  renderTimelineTicks();
  updateTimelineChrome();
}

function dayToPercent(day) {
  const span = Math.max(1, state.viewEnd - state.viewStart);
  return clamp((day - state.viewStart) / span, 0, 1);
}

function drawTimelineCanvas() {
  const canvas = refs.canvas;
  if (!canvas) return;
  const rect = refs.ruler.getBoundingClientRect();
  const w = rect.width, h = rect.height;
  if (w < 10 || h < 4) return;
  const dpr = Math.min(2, window.devicePixelRatio || 1);
  canvas.width = Math.round(w * dpr);
  canvas.height = Math.round(h * dpr);
  const ctx = canvas.getContext('2d');
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, w, h);
  const start = state.viewStart, end = state.viewEnd;
  const span = Math.max(1, end - start);
  const xOf = day => ((day - start) / span) * w;

  // Era ribbon
  const ribbonY = 4, ribbonH = 6;
  for (const era of D.eras) {
    if (era.endDay < start || era.startDay > end) continue;
    const x1 = clamp(xOf(era.startDay), 0, w);
    const x2 = clamp(xOf(era.endDay), 0, w);
    if (x2 <= x1) continue;
    ctx.fillStyle = hexToRgba(era.accent, 0.72);
    ctx.fillRect(x1, ribbonY, Math.max(1, x2 - x1), ribbonH);
  }

  // Event density strip
  const bins = Math.max(80, Math.floor(w / 3));
  const counts = new Array(bins).fill(0);
  for (const ev of historyScopeEvents()) {
    if (ev.startDay < start || ev.startDay > end) continue;
    const idx = clamp(Math.floor(((ev.startDay - start) / span) * bins), 0, bins - 1);
    counts[idx]++;
  }
  const maxCount = Math.max(1, ...counts);
  const baseline = h - 4;
  const maxHeight = Math.max(10, h * 0.56);
  const binW = w / bins;
  for (let i = 0; i < bins; i++) {
    const c = counts[i];
    if (!c) continue;
    const barH = Math.max(1.5, Math.sqrt(c / maxCount) * maxHeight);
    ctx.fillStyle = i % 2 === 0 ? 'rgba(178, 58, 43, 0.22)' : 'rgba(178, 58, 43, 0.15)';
    ctx.fillRect(Math.floor(i * binW) + 0.25, baseline - barH, Math.max(1, binW * 0.62), barH);
  }
  // baseline
  ctx.strokeStyle = 'rgba(38, 52, 43, 0.22)';
  ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(0, baseline + 0.5);
  ctx.lineTo(w, baseline + 0.5);
  ctx.stroke();
  // a few tiny ticks along the baseline to suggest depth
  ctx.strokeStyle = 'rgba(38, 52, 43, 0.15)';
  const tickCount = 48;
  for (let i = 0; i <= tickCount; i++) {
    const x = Math.round((i / tickCount) * w) + 0.5;
    const major = i % 6 === 0;
    ctx.beginPath();
    ctx.moveTo(x, baseline + 0.5);
    ctx.lineTo(x, baseline + 0.5 + (major ? 4 : 2));
    ctx.stroke();
  }
}

function buildTimelineTicks(start, end, width) {
  const viewDays = end - start + 1;
  const target = clamp(Math.floor(width / 95), 4, 11);
  const ticks = [];
  if (viewDays > 730) {
    const years = viewDays / 365.2425;
    const steps = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000];
    const step = steps.find(s => years / s <= target) || 5000;
    const sp = C.partsFromDay(start), ep = C.partsFromDay(end);
    const first = Math.ceil(sp.y / step) * step;
    for (let y = first; y <= ep.y; y += step) {
      if (y === 0) continue;
      const day = C.dayFromParts({ y, m: 1, d: 1 });
      if (day >= start && day <= end) ticks.push({ day, label: C.yearTickLabel(y) });
    }
    if (!ticks.length) {
      const mid = C.partsFromDay(Math.round((start + end) / 2));
      ticks.push({ day: Math.round((start + end) / 2), label: C.yearTickLabel(mid.y) });
    }
    return ticks;
  }
  if (viewDays > 60) {
    const months = viewDays / 30.44;
    const msteps = [1, 2, 3, 4, 6, 12, 24, 36, 48];
    const step = msteps.find(s => months / s <= target) || 48;
    const sp = C.astroPartsFromDay(start);
    let prevY = null;
    for (let k = 0; ; k++) {
      const absMonth = sp.y * 12 + (sp.m - 1) + k * step;
      const ay = Math.floor(absMonth / 12);
      const m = absMonth - ay * 12 + 1;
      const day = C.daysFromCivil(ay, m, 1);
      if (day > end) break;
      if (day < start) continue;
      const hy = C.histFromAstro(ay);
      const label = prevY === null || hy !== prevY ? `${yearShort(hy)}年${m}月` : `${m}月`;
      ticks.push({ day, label });
      prevY = hy;
    }
    return ticks;
  }
  const dsteps = [1, 2, 3, 5, 7, 10, 14, 21, 30, 60];
  const step = dsteps.find(s => viewDays / s <= target) || 60;
  let prev = null;
  for (let k = 0; ; k++) {
    const day = start + k * step;
    if (day > end) break;
    const p = C.partsFromDay(day);
    let label = '';
    if (!prev || p.y !== prev.y) label += `${p.y < 0 ? '前' + Math.abs(p.y) : p.y}年`;
    if (!prev || p.y !== prev.y || p.m !== prev.m) label += `${p.m}月`;
    label += `${p.d}日`;
    ticks.push({ day, label });
    prev = p;
  }
  return ticks;
}

function renderTimelineTicks() {
  if (!refs.tlTicks) return;
  const width = refs.ruler.clientWidth;
  if (width < 10) return;
  const ticks = buildTimelineTicks(state.viewStart, state.viewEnd, width);
  refs.tlTicks.innerHTML = '';
  const frag = document.createDocumentFragment();
  for (const tick of ticks) {
    const span = document.createElement('span');
    const pct = dayToPercent(tick.day) * 100;
    const p = C.partsFromDay(tick.day);
    span.className = `tl-tick ${p.y < 0 ? 'is-bce' : 'is-ce'}`;
    span.textContent = tick.label;
    span.style.left = `${pct}%`;
    if (pct <= 0.5) { span.style.transform = 'translateX(0)'; }
    else if (pct >= 99.5) { span.style.transform = 'translateX(-100%)'; }
    else { span.style.transform = 'translateX(-50%)'; }
    frag.appendChild(span);
  }
  refs.tlTicks.appendChild(frag);
}

function onRangeInput(e) {
  const raw = Number(e.target.value);
  // In coarse precision modes the thumb normally snaps to the beginning of the
  // year/month. When the timeline is zoomed inside a unit (or its start is off
  // screen), fall back to the exact day so the thumb can still cross the view.
  let target = C.snapToPrecision(raw, state.precision);
  if (target < state.viewStart || target > state.viewEnd) target = raw;
  if (target !== raw) e.target.value = String(target);
  setCursor(target, { fromSlider: true, noSnap: true });
}

function onRangeKeyDown(e) {
  if (e.key === 'ArrowLeft' || e.key === 'ArrowRight' || e.key === 'ArrowUp' || e.key === 'ArrowDown') {
    e.preventDefault();
    e.stopPropagation();
    const dir = (e.key === 'ArrowLeft' || e.key === 'ArrowDown') ? -1 : 1;
    stepUnit(dir * (e.shiftKey ? 10 : 1));
  } else if (e.code === 'Space') {
    e.preventDefault();
    e.stopPropagation();
    togglePlayback();
  }
}

function onRulerWheel(e) {
  e.preventDefault();
  if (!e.deltaY) return;
  if (state.playing) stopPlayback();
  zoomTimeline(e.deltaY < 0 ? 1.5 : 1 / 1.5);
}

function onRulerPointerMove(e) {
  if (!refs.ruler) return;
  const rect = refs.ruler.getBoundingClientRect();
  if (!rect.width) return;
  const usable = Math.max(1, rect.width - 14);
  const x = clamp(e.clientX - rect.left - 7, 0, usable);
  const day = Math.round(state.viewStart + (x / usable) * (state.viewEnd - state.viewStart));
  const label = C.formatDateParts(C.partsFromDay(day), state.precision, false);
  refs.tlHover.textContent = label;
  refs.tlHover.style.left = `${7 + x}px`;
  refs.tlHover.classList.add('is-visible');
}

function hideTimelineHover() {
  if (refs.tlHover) refs.tlHover.classList.remove('is-visible');
}

function zoomTimeline(factor) {
  const span = state.viewEnd - state.viewStart;
  const full = timelineEndDay() - C.TIMELINE_START_DAY;
  const candidate = Math.round(span / factor);
  const newSpan = clamp(candidate, MIN_VIEW_SPAN, full);
  if (newSpan === span) return;
  setTimelineViewSpan(newSpan, state.cursorDay);
}

function setTimelineViewSpan(newSpan, anchorDay) {
  const full = timelineEndDay() - C.TIMELINE_START_DAY;
  newSpan = clamp(Math.round(newSpan), MIN_VIEW_SPAN, full);
  const curSpan = Math.max(1, state.viewEnd - state.viewStart);
  const anchor = clamp(anchorDay, state.viewStart, state.viewEnd);
  let ns = Math.round(anchor - newSpan / 2);
  ns = clamp(ns, C.TIMELINE_START_DAY, timelineEndDay() - newSpan);
  setTimelineView(ns, ns + newSpan);
}

function setTimelineView(start, end) {
  const fullSpan = timelineEndDay() - C.TIMELINE_START_DAY;
  let ns = clamp(start, C.TIMELINE_START_DAY, timelineEndDay() - MIN_VIEW_SPAN);
  let ne = clamp(end, ns + MIN_VIEW_SPAN, timelineEndDay());
  if (ne - ns > fullSpan) ns = C.TIMELINE_START_DAY, ne = timelineEndDay();
  if (ns === state.viewStart && ne === state.viewEnd) return false;
  state.viewStart = ns;
  state.viewEnd = ne;
  // If the user zooms/scrolls such that the cursor would leave the window, keep it in view.
  if (state.cursorDay < ns || state.cursorDay > ne) state.cursorDay = clamp(state.cursorDay, ns, ne);
  hideTimelineHover();
  syncTimelineRange();
  saveActiveModeState();
  drawTimeline();
  return true;
}

function resetTimelineView() {
  setTimelineView(C.TIMELINE_START_DAY, timelineEndDay());
}

function ensureCursorVisible() {
  const span = state.viewEnd - state.viewStart;
  const full = timelineEndDay() - C.TIMELINE_START_DAY;
  if (span >= full) return false;
  if (state.cursorDay >= state.viewStart && state.cursorDay <= state.viewEnd) return false;
  const ns = clamp(state.cursorDay - Math.floor(span / 2), C.TIMELINE_START_DAY, timelineEndDay() - span);
  state.viewStart = ns;
  state.viewEnd = ns + span;
  hideTimelineHover();
  syncTimelineRange();
  saveActiveModeState();
  drawTimeline();
  return true;
}

function applyPrecisionZoom(precision) {
  const maxSpan = AUTO_VIEW_SPAN[precision];
  if (!maxSpan) return;
  const span = state.viewEnd - state.viewStart;
  if (span > maxSpan) setTimelineViewSpan(maxSpan, state.cursorDay);
}

/* ============================================================
   Shared HTML helpers
   ============================================================ */
function getSource(id) { return D.sourceById.get(id); }
function sourceLinkHtml(ref, opts = {}) {
  const src = getSource(ref.id);
  if (!src) return `<span class="source-plain"><span class="source-kind">来源</span><span class="src-loc">${esc(ref.loc || ref.id)}</span></span>`;
  const title = esc(src.title || ref.id);
  const loc = opts.withLoc !== false && ref.loc && !(src.title || '').includes(ref.loc) ? ` · ${esc(ref.loc)}` : '';
  const cite = esc([src.citation, src.note].filter(Boolean).join(' '));
  const body = `<span class="source-kind">${esc(src.kindLabel || src.kind || '来源')}</span><span class="src-loc">${title}${loc}</span>`;
  if (src.url) return `<a class="source-link" href="${esc(src.url)}" target="_blank" rel="noopener noreferrer" title="${cite}">${body}<span class="src-arrow">↗</span></a>`;
  return `<span class="source-plain" title="${cite}">${body}</span>`;
}
function sourcesBlock(sources, heading = '史料与来源') {
  if (!sources || !sources.length) return `<div class="source-list"><div class="source-heading">${esc(heading)}</div><div class="source-empty">来源待补充。</div></div>`;
  return `<div class="source-list"><div class="source-heading">${esc(heading)}</div>${sources.map(s => sourceLinkHtml(s)).join('')}</div>`;
}
function inlineSources(sources) {
  if (!sources || !sources.length) return '来源待补充';
  const shown = sources.slice(0, 3).map(ref => {
    const src = getSource(ref.id);
    if (!src) return esc(ref.id);
    const cite = esc([src.citation, src.note].filter(Boolean).join(' '));
    const label = esc(src.title || ref.id);
    return src.url ? `<a href="${esc(src.url)}" target="_blank" rel="noopener noreferrer" title="${cite}">${label}</a>` : `<span title="${cite}">${label}</span>`;
  }).join('、');
  return shown + (sources.length > 3 ? ' 等' : '');
}
function categoryBadge(catId) {
  const cat = CATEGORY[catId] || CATEGORY.politics;
  return `<span class="badge category" style="--cat-color:${cat.color};--cat-soft:${hexToRgba(cat.color, 0.10)}"><span class="cat-dot"></span>${esc(cat.label)}</span>`;
}
function precisionBadge(ev) {
  return `<span class="badge precision">${esc(ev.precisionLabel)}</span>`;
}
function approxBadge(ev) {
  return ev.approx ? '<span class="badge approx">约</span>' : '';
}
function sourceWorkBadge(ev) {
  const ids = new Set(ev.sources.map(s => s.id));
  const n = ['shiji', 'zztj', 'sanguozhi'].filter(id => ids.has(id)).length;
  return n >= 3 ? '<span class="badge">三史同证</span>' : n >= 2 ? '<span class="badge">两史互见</span>' : '';
}
function mobileCloseButton() {
  return '<button type="button" class="mobile-close" data-action="close-info" aria-label="关闭详情">×</button>';
}
function backButton() {
  return '<button type="button" class="back-btn" data-action="back">← 返回</button>';
}
function workQuoteHtml(work) {
  if (!work || !work.title) return '';
  return `<div class="work-quote">
    <div class="work-title">${esc(work.title)}</div>
    ${work.quote ? `<div class="work-text">「${esc(work.quote)}」</div>` : ''}
    ${work.note ? `<div class="work-note">${esc(work.note)}</div>` : ''}
  </div>`;
}
function snapshotSourceHtml(snapInfo) {
  if (!snapInfo) return '';
  if (snapInfo.kind === 'modern') {
    const src = getSource('natural_earth');
    return `<div class="snapshot-source">来源：<a href="${esc(src.url)}" target="_blank" rel="noopener noreferrer">Natural Earth 1:50m Admin 0 Countries（公有领域）</a> · <button type="button" class="link-btn" data-open-method>方法与缺口</button></div>`;
  }
  const snap = snapInfo.snap;
  const srcId = snap.source === 'historical-basemaps' ? 'historical_basemaps' : 'jiangshan_atlas';
  const src = getSource(srcId);
  const label = snap.source === 'historical-basemaps' ? 'Historical Basemaps（GPL-3.0）' : '江山时序 / Historical Basemaps（GPL-3.0）';
  return `<div class="snapshot-source">来源：<a href="${esc(src?.url || '#')}" target="_blank" rel="noopener noreferrer">${esc(label)}</a> · <button type="button" class="link-btn" data-open-method>方法与缺口</button></div>`;
}

/* ============================================================
   Info card content
   ============================================================ */
function renderInfoCardHtml() {
  if (state.mode === 'bio') {
    const person = currentPerson();
    const stop = person.stops[state.stopIndex] || null;
    return renderBioInfo(person, stop);
  }
  if (state.selectedEventId) {
    const ev = D.eventById.get(state.selectedEventId);
    if (ev) return renderEventInfo(ev);
  }
  if (state.selectedCityId) {
    const city = D.cityById.get(state.selectedCityId);
    if (city) return renderCityInfo(city);
  }
  if (state.selectedRiverId) {
    const phase = D.riverById.get(state.selectedRiverId);
    if (phase) return renderRiverInfo(phase);
  }
  return renderEraInfo(getEraForDay(state.cursorDay), getSnapshotForDay(state.cursorDay));
}

function renderEraInfo(era, snapInfo) {
  let snapBox = '';
  if (!snapInfo) {
    snapBox = `<div class="snapshot-box placeholder-box">
      <div class="ph-label">疆域快照 · 待补充</div>
      <div class="ph-title">该时段尚无可靠的政权疆域矢量面</div>
      <div class="snapshot-caption">约前2070—前1046年，本图只显示考古遗址点与现代中国轮廓参照，不用推测性的“疆域”多边形填充空白。待获得可核对的考古学文化空间范围数据后再补充。</div>
      <div class="snapshot-source"><button type="button" class="link-btn" data-open-method>查看数据缺口说明</button></div>
    </div>`;
  } else if (snapInfo.kind === 'modern') {
    const useStr = usageRangeText(PRC_DAY, C.TIMELINE_END_DAY);
    snapBox = `<div class="snapshot-box">
      <div class="snapshot-label">疆域快照 · 现代参考</div>
      <div class="snapshot-title">中华人民共和国 · 现代疆域参考</div>
      <div class="snapshot-caption">1949年10月以后的逐年边界变化尚未复原。本图仅以 Natural Earth 1:50m 现代国家面作为位置参照，不代表1949年或任何特定年份的历史边界。</div>
      <div class="snapshot-note">用于 ${esc(useStr)}。台湾、香港、澳门并入同一图层显示；南海诸岛及其他细节未按标准地图细绘。细虚线为同一现代疆域的位置参照。</div>
      ${snapshotSourceHtml(snapInfo)}
    </div>`;
  } else {
    const snap = snapInfo.snap;
    const useStr = usageRangeText(snap.startDay, snapInfo.useEnd);
    const visibleNote = snap.note && !/^(州郡政区|府州政区|路府政区|府州)/.test(snap.note) ? snap.note : '';
    snapBox = `<div class="snapshot-box">
      <div class="snapshot-label">疆域快照 · 示意性近似</div>
      <div class="snapshot-title">${esc(snap.caption || snap.period || snap.id)}</div>
      ${visibleNote ? `<div class="snapshot-caption">${esc(visibleNote)}</div>` : ''}
      <div class="snapshot-note">本图在 ${esc(useStr)} 沿用这份最近可用的快照，用于呈现大致格局，不是该年的实测边界。轮廓与政区均高度简化；细虚线仅为今日中国国界参照。</div>
      ${snapshotSourceHtml(snapInfo)}
    </div>`;
  }
  return `${mobileCloseButton()}
    <div class="card-accent" style="--accent:${era.accent}"></div>
    <div class="card-kicker"><span class="kicker-dot" style="background:${era.accent}"></span><span>山河编年 · 时代与疆域</span></div>
    <div class="card-title">${esc(era.name)}</div>
    <div class="card-years">${esc(era.label)}</div>
    <p class="card-summary">${esc(era.summary)}</p>
    <p class="detail-note"><b>分期与概述参考：</b>${inlineSources(era.sources)}</p>
    <div class="rule"></div>
    ${snapBox}`;
}

function eventDetailNote(ev) {
  let out = '';
  if (ev.originalDate) out += `<p class="detail-note"><b>原书纪日：</b>${esc(ev.originalDate)}</p>`;
  if (ev.dateNote) out += `<p class="detail-note"><b>系年：</b>${esc(ev.dateNote)}</p>`;
  else if (ev.originalDate) out += '<p class="detail-note"><b>时间轴：</b>按可靠年份定位；原书日期按原样保留，未换算为公历月日。</p>';
  else if (ev.precision === 'year') out += '<p class="detail-note"><b>数据粒度：</b>本条目暂仅系年，月、日待补充。</p>';
  else if (ev.precision === 'month') out += '<p class="detail-note"><b>数据粒度：</b>本条目暂仅系月，日待补充。</p>';
  if (!ev.hasRange && ev.displayDelay) {
    out += `<p class="detail-note"><b>显示延时：</b>${esc(ev.displayDelayText)}（展示至${esc(ev.displayEndText)}；为动画连贯所设的展示参数，非史料记载的事件持续时间）</p>`;
  }
  if (ev.historiography) out += `<p class="detail-note"><b>史料考异：</b>${esc(ev.historiography)}</p>`;
  if (ev.place?.locNote) out += `<p class="detail-note"><b>地点：</b>${esc(ev.place.locNote)}</p>`;
  return out;
}

function renderEventInfo(ev) {
  const cat = CATEGORY[ev.category] || CATEGORY.politics;
  return `${mobileCloseButton()}
    ${backButton()}
    <div class="card-accent" style="--accent:${cat.color}"></div>
    <div class="card-kicker"><span class="kicker-dot" style="background:${cat.color}"></span><span>${esc(cat.label)} · 编年史事</span></div>
    <div class="detail-title">${esc(ev.title)}</div>
    <div class="meta-row">${categoryBadge(ev.category)}${precisionBadge(ev)}${approxBadge(ev)}${ev.originalDate ? '<span class="badge">原书纪日</span>' : ''}${sourceWorkBadge(ev)}</div>
    <div class="detail-date">${esc(ev.dateText)}　·　${esc(ev.place.name)}</div>
    <p class="detail-summary">${esc(ev.summary)}</p>
    ${eventDetailNote(ev)}
    ${sourcesBlock(ev.sources)}
    ${ev.tags?.length ? `<div class="meta-row" style="margin-top:12px">${ev.tags.map(t => `<span class="badge">${esc(t)}</span>`).join('')}</div>` : ''}`;
}

function renderCityInfo(city) {
  const year = C.partsFromDay(state.cursorDay).y;
  const active = activeCityRecord(city, year);
  const records = city.records.map(r => {
    const isCurrent = active === r;
    return `<div class="city-record${isCurrent ? ' is-current' : ''}">
      <div class="city-record-head">
        <span class="city-record-name">${esc(r.name)}</span>
        <span class="city-record-dates">${esc(anyRangeText(r.from, r.to))}</span>
      </div>
      <div class="city-record-note">${esc(r.note)}</div>
      <div class="city-record-sources">来源：${inlineSources(r.sources)}</div>
    </div>`;
  }).join('');
  return `${mobileCloseButton()}
    ${backButton()}
    <div class="card-accent" style="--accent:var(--gold)"></div>
    <div class="card-kicker"><span class="kicker-dot" style="background:var(--gold)"></span><span>城市沿革 · ${esc(city.region)}</span></div>
    <div class="card-title">${esc(city.modern)}</div>
    <div class="meta-row">
      <span class="badge" style="border-color:rgba(178,58,43,.3);color:var(--cinnabar)">${active ? `当前显示：${esc(active.name)}` : '本年份无名称记录'}</span>
      <span class="badge precision">年精度</span>
    </div>
    <p class="detail-summary">${esc(city.summary)}</p>
    <p class="detail-note"><b>读法：</b>城市图层按年切换名称；改名常发生在同一年内，本图取该年较新的名称，因此同一年可能出现新旧名称并见。月日级改名尚未逐一按日切换。${city.nameNote ? ' ' + esc(city.nameNote) : ''}</p>
    <div class="city-record-list">${records}</div>`;
}

function renderRiverInfo(phase) {
  const phases = D.rivers.map(p => `<button type="button" class="river-phase-item${p.id === phase.id ? ' is-current' : ''}" data-action="river-phase" data-phase-id="${esc(p.id)}">
      <span class="rp-date">${esc(p.dateLabel)}</span>
      <span class="rp-name">${esc(p.name)}</span>
    </button>`).join('');
  const riverSources = [
    { id: 'geodata_yellow', loc: `datasetIds: ${phase.datasetIds.join(', ')}` },
    { id: 'yrcc_plan', loc: '黄河下游河道概况' },
    { id: 'yrcc_kaifeng', loc: '铜瓦厢决口与治河机构' },
    { id: 'kepu_river', loc: '1855、1938、1947年河道变迁' },
    { id: 'resci_river', loc: '1194年阳武决口与夺淮入海' },
  ];
  return `${mobileCloseButton()}
    ${backButton()}
    <div class="card-accent" style="--accent:var(--river)"></div>
    <div class="card-kicker"><span class="kicker-dot" style="background:var(--river)"></span><span>黄河下游 · 改道示意</span></div>
    <div class="card-title" style="color:var(--river)">${esc(phase.name)}</div>
    <div class="meta-row"><span class="badge precision">${esc(phase.dateLabel)}</span><span class="badge">示意性代表河道</span></div>
    <p class="detail-summary">${esc(phase.impact)}</p>
    <p class="detail-note"><b>说明：</b>${esc(phase.confidence)} 河道线不代表任何一年的实测水系，且只绘下游及入海河段。</p>
    <div class="river-phase-list">${phases}</div>
    ${sourcesBlock(riverSources, '河道数据与历史说明')}`;
}

function renderBioInfo(person, stop) {
  const profile = `<div class="profile-top">
      <div class="profile-seal" style="--person-color:${person.color}">${esc(person.seal)}</div>
      <div><div class="profile-name">${esc(person.name)}</div><div class="profile-dates">${esc(person.dates)} · ${esc(person.style)}</div></div>
    </div>
    <p class="profile-role">${esc(person.role)}</p>
    <p class="profile-summary">${esc(person.summary)}</p>
    <p class="detail-note"><b>生平参考：</b>${inlineSources(person.sources)}</p>`;
  if (!stop) {
    return `${mobileCloseButton()}
      <div class="card-accent" style="--accent:${person.color}"></div>
      <div class="card-kicker"><span class="kicker-dot" style="background:${person.color}"></span><span>人物行迹 · ${esc(person.era)}</span></div>
      ${profile}
      <div class="bio-waiting">时间轴还没有到达${esc(person.name)}的出生年份。把时间轴拖到“${esc(person.stops[0]?.dateText || person.dates)}”，或点击右侧的“下一站”，开始这段行迹。</div>
      <p class="bio-extra-note"><b>说明：</b>${esc(person.travelNote)}</p>`;
  }
  const kind = STOP_KIND[stop.kind] || { label: '行迹', color: '#b23a2b' };
  const stopNo = state.stopIndex + 1;
  const travel = stop.place && stop.locNote ? `<p class="detail-note"><b>地点：</b>${esc(stop.locNote)}</p>` : '';
  const dateChip = stop.approx ? '<span class="badge approx">约年</span>' : '';
  return `${mobileCloseButton()}
    <div class="card-accent" style="--accent:${person.color}"></div>
    <div class="card-kicker"><span class="kicker-dot" style="background:${person.color}"></span><span>人物行迹 · ${esc(person.era)}</span></div>
    ${profile}
    <div class="rule"></div>
    <div class="bio-stop-kicker"><span class="badge category" style="--cat-color:${kind.color};--cat-soft:${hexToRgba(kind.color, 0.10)}">${esc(kind.label)}</span><span>第 ${stopNo} / ${person.stops.length} 站</span></div>
    <div class="bio-stop-date">${esc(stop.dateText)} ${dateChip}</div>
    <div class="bio-stop-title">${esc(stop.title)}</div>
    <div class="bio-stop-place">${esc(stop.place)}</div>
    <p class="detail-summary">${esc(stop.summary)}</p>
    ${workQuoteHtml(stop.work)}
    ${stop.dateNote ? `<p class="detail-note"><b>系年：</b>${esc(stop.dateNote)}</p>` : ''}
    ${travel}
    ${sourcesBlock(stop.sources)}
    <p class="bio-extra-note"><b>说明：</b>${esc(person.travelNote)}</p>`;
}

function setInfoCardHtml(html) {
  if (html === refs.lastInfoHtml) return;
  refs.lastInfoHtml = html;
  refs.infoCard.innerHTML = html;
  refs.infoCard.scrollTop = 0;
}

function updateInfoCard() {
  if (!refs.infoCard) return;
  setInfoCardHtml(renderInfoCardHtml());
  refs.infoCard.classList.toggle('mobile-open', !!state.mobileInfoOpen);
}

/* ============================================================
   Right panel content
   ============================================================ */
function eventItemHtml(ev, near) {
  const cat = CATEGORY[ev.category] || CATEGORY.politics;
  const selected = ev.id === state.selectedEventId;
  const flags = [];
  if (ev.tags.includes('欧洲史')) flags.push('<span class="event-flag region">欧洲史</span>');
  if (ev.tags.includes('世界史')) flags.push('<span class="event-flag region">世界史</span>');
  if (ev.tags.includes('中西关系')) flags.push('<span class="event-flag region">中西关系</span>');
  if (ev.tags.includes('朝鲜半岛')) flags.push('<span class="event-flag region">朝鲜半岛</span>');
  if (ev.tags.includes('中韩关系')) flags.push('<span class="event-flag region">中韩关系</span>');
  if (ev.tags.includes('日本史')) flags.push('<span class="event-flag region">日本史</span>');
  if (ev.tags.includes('日本侵华')) flags.push('<span class="event-flag region">日本侵华</span>');
  if (ev.tags.includes('日本侵略东南亚')) flags.push('<span class="event-flag region">日本侵略东南亚</span>');
  if (ev.tags.includes('东南亚')) flags.push('<span class="event-flag region">东南亚</span>');
  if (ev.tags.includes('中国—东南亚')) flags.push('<span class="event-flag region">中国—东南亚</span>');
  if (ev.approx) flags.push('<span class="event-flag">约</span>');
  if (ev.hasRange) flags.push('<span class="event-flag">时段</span>');
  else if (ev.precision === 'year') flags.push('<span class="event-flag">' + (ev.originalDate ? '年轴定位' : '仅系年') + '</span>');
  else if (ev.precision === 'month') flags.push('<span class="event-flag">' + (ev.originalDate ? '月轴定位' : '仅系月') + '</span>');
  return `<button type="button" class="event-item${near ? ' is-near' : ''}${selected ? ' is-selected' : ''}" data-event-id="${esc(ev.id)}" style="--cat-color:${cat.color}">
    <span class="event-item-top"><span class="cat-label"><span class="cat-dot"></span>${esc(cat.label)}</span><span class="event-date">${esc(compactEventDate(ev))}</span></span>
    <span class="event-title">${esc(ev.title)}</span>
    <span class="event-place">${esc(ev.place.name)}</span>
    ${ev.originalDate ? `<span class="event-orig">原书：${esc(ev.originalDate)}</span>` : ''}
    ${flags.length ? `<span class="event-flags">${flags.join('')}</span>` : ''}
  </button>`;
}

function renderMacroPanel() {
  const ctx = getEventContext(state.cursorDay, state.precision);
  const era = getEraForDay(state.cursorDay);
  const snapInfo = getSnapshotForDay(state.cursorDay);
  const title = C.formatDateParts(C.partsFromDay(state.cursorDay), state.precision, false);
  const snapText = !snapInfo ? '疆域快照待补' : (snapInfo.kind === 'modern' ? '现代疆域参考' : '最近可用疆域快照');
  const scope = state.historyScope;
  const scopeTabs = HISTORY_SCOPES.map(item => `<button type="button" class="scope-tab${scope === item.id ? ' is-active' : ''}" data-history-scope="${esc(item.id)}" aria-pressed="${scope === item.id ? 'true' : 'false'}">${esc(item.label)}</button>`).join('');
  const scopeSub = scope === 'world'
    ? `世界史 · 欧洲史与欧洲以外世界史 · 中国纪年“${era.name}”作时间参照`
    : scope === 'europe'
    ? `欧洲史 · 中国纪年“${era.name}”作时间参照 · 史事随光标定位`
    : scope === 'exchange'
      ? `中西关系 · 中国纪年“${era.name}”作时间参照 · 史事随光标定位`
      : scope === 'korea'
        ? `朝鲜半岛 · 中国纪年“${era.name}”作时间参照 · 史事随光标定位`
        : scope === 'chinaKorea'
          ? `中韩关系 · 中国纪年“${era.name}”作时间参照 · 史事随光标定位`
          : scope === 'japan'
            ? `日本 · 中国纪年“${era.name}”作时间参照 · 史事随光标定位`
            : scope === 'japanWar'
              ? `日本侵略 · 中国纪年“${era.name}”作时间参照 · 史事随光标定位`
              : scope === 'southeastAsia'
                ? `东南亚 · 中国纪年“${era.name}”作时间参照 · 史事随光标定位`
                : scope === 'southeastAsiaChina'
                  ? `东南亚关系 · 中国纪年“${era.name}”作时间参照 · 史事随光标定位`
                  : scope === 'china'
                ? `中国史 · ${era.name} · ${snapText} · 史事随光标定位`
                : `${era.name} · ${snapText} · 史事随光标定位`;
  const activeHtml = ctx.active.length
    ? ctx.active.map(ev => eventItemHtml(ev, false)).join('')
    : `<div class="placeholder-card"><div class="ph-title">此时段暂无系年史事</div><div class="ph-text">下方列出最近的前后事件。空白处将在后续版本中据可考史料继续补充，不以推测填充。</div></div>`;
  const prevHtml = ctx.prev.length ? `<div class="group-head"><span>此前最近</span><span class="line"></span><span class="group-num">${ctx.prev.length}${ctx.prevCount > ctx.prev.length ? ' / ' + ctx.prevCount : ''}</span></div>${ctx.prev.map(ev => eventItemHtml(ev, true)).join('')}` : '';
  const nextHtml = ctx.next.length ? `<div class="group-head"><span>此后最近</span><span class="line"></span><span class="group-num">${ctx.next.length}${ctx.nextCount > ctx.next.length ? ' / ' + ctx.nextCount : ''}</span></div>${ctx.next.map(ev => eventItemHtml(ev, true)).join('')}` : '';
  const html = `<div class="panel-head">
      <div class="panel-kicker"><span class="kicker-dot" style="background:${era.accent}"></span><span>CHRONICLE · 编年</span></div>
      <div class="panel-title-row"><h2 class="panel-title">${esc(title)}</h2><span class="panel-count">本期 ${ctx.active.length} 条</span></div>
      <div class="panel-sub">${esc(scopeSub)}</div>
      <div class="scope-tabs" role="group" aria-label="史事范围">${scopeTabs}</div>
    </div>
    <div class="panel-scroll">
      <div class="group-head"><span>本期</span><span class="line"></span><span class="group-num">${ctx.active.length}</span></div>
      ${activeHtml}
      ${prevHtml}
      ${nextHtml}
    </div>`;
  return { html, context: `macro:${state.precision}:${ctx.window.start}:${state.historyScope}` };
}

function stopItemHtml(person, stop) {
  const idx = stop.index;
  const active = idx === state.stopIndex;
  const past = idx < state.stopIndex;
  return `<button type="button" class="stop-item${past ? ' is-past' : ''}${active ? ' is-active' : ''}" data-stop-index="${idx}" style="--person-color:${person.color}">
    <span class="stop-rail"><span class="stop-dot">${idx + 1}</span></span>
    <span class="stop-body">
      <span class="stop-year">${esc(stop.dateText)}</span>
      <span class="stop-title">${esc(stop.title)}${stop.work ? '<span class="stop-work-mark">文</span>' : ''}</span>
      <span class="stop-place">${esc(stop.place)}</span>
    </span>
  </button>`;
}

function renderBioPanel() {
  const person = currentPerson();
  const selected = selectedPersons();
  const stopIndex = state.stopIndex;
  const tabs = D.people.map(p => {
    const isSelected = state.personIds.includes(p.id);
    const isPrimary = p.id === person.id;
    const title = isPrimary ? '当前人物；再点一次可移除（至少保留一位）' : (isSelected ? '已选；点击设为当前人物' : '点击加入多人轨迹');
    return `<button type="button" class="person-tab${isSelected ? ' is-selected' : ''}${isPrimary ? ' is-active' : ''}" data-person-id="${esc(p.id)}" aria-pressed="${isSelected ? 'true' : 'false'}" aria-current="${isPrimary ? 'true' : 'false'}" title="${title}" style="--person-color:${p.color}"><span class="seal">${esc(p.seal)}</span><span>${esc(p.name)}</span></button>`;
  }).join('');
  const progress = stopIndex >= 0 ? `${stopIndex + 1} / ${person.stops.length} 站` : '尚未出生';
  const playing = state.playing === 'bio';
  const prevDisabled = stopIndex <= 0;
  const nextDisabled = stopIndex >= person.stops.length - 1;
  const stopsHtml = person.stops.map(s => stopItemHtml(person, s)).join('');
  const works = person.works || [];
  const worksHtml = works.length ? `<details class="works-details">
      <summary><span>著述一览</span><span class="line"></span><span class="group-num">${works.length} 种</span></summary>
      <div class="works-list">
        ${works.map(w => `<div class="work-item">
          <div class="work-item-title">${esc(w.title)}</div>
          ${w.quote ? `<div class="work-item-quote">「${esc(w.quote)}」</div>` : ''}
          ${w.note ? `<div class="work-item-note">${esc(w.note)}</div>` : ''}
          ${w.source ? `<div class="work-item-source">${sourceLinkHtml({ id: w.source }, { withLoc: false })}</div>` : ''}
        </div>`).join('')}
      </div>
    </details>` : '';
  const intersections = selected.length > 1 ? selectedPersonIntersections(selected) : [];
  const shownIntersections = intersections.slice(0, 8);
  const intersectionHtml = selected.length < 2
    ? '<div class="bio-intersection-empty">再选一位人物，可查看同地或近时的轨迹交集。</div>'
    : (shownIntersections.length
      ? `<div class="bio-intersection-note">按地点相距 ≤ 100 公里列出；颜色和姓名可帮助发现共同生活、活动或经过的时空区域。这里只做轨迹比对，不代表人物确曾见面或交往。</div>${shownIntersections.map(item => {
        const a = item.a, b = item.b;
        return `<button type="button" class="bio-intersection-item" data-bio-intersection data-inter-person="${esc(a.person.id)}" data-inter-stop="${a.index}" data-inter-lat="${item.lat}" data-inter-lon="${item.lon}">
          <span class="inter-pair"><span style="color:${a.person.color}">${esc(a.person.name)}</span> × <span style="color:${b.person.color}">${esc(b.person.name)}</span><span class="inter-kind">${esc(item.kindLabel)}</span></span>
          <span class="inter-title">${esc(item.placeText)}</span>
          <span class="inter-meta">${esc(a.stop.dateText)} · ${esc(b.stop.dateText)} · 相距约 ${Math.max(1, Math.round(item.distance))} 公里 · 时间差${esc(bioDateGapText(item.dayDiff))}</span>
        </button>`;
      }).join('')}`
      : '<div class="bio-intersection-empty">当前所选人物暂未发现地点相距 100 公里以内的轨迹交集。</div>');
  const selectedNames = selected.map(p => p.name).join('、');
  const summary = `<div class="bio-selection-summary"><span>已选 ${selected.length} 人：${esc(selectedNames)}</span>${selected.length > 1 ? '<button type="button" class="bio-solo-btn" data-action="bio-solo">仅显示当前人物</button>' : '<span class="bio-multi-tip">点击姓名可多选</span>'}</div>`;
  const interHead = `<div class="group-head"><span>轨迹交集</span><span class="line"></span><span class="group-num">${selected.length > 1 ? (intersections.length > shownIntersections.length ? `${shownIntersections.length} / ${intersections.length}` : String(intersections.length)) : '—'}</span></div>`;
  const html = `<div class="panel-head">
      <div class="panel-kicker"><span class="kicker-dot" style="background:${person.color}"></span><span>BIOGRAPHY · 人物行迹</span></div>
      <div class="panel-title-row"><h2 class="panel-title">${esc(person.name)}</h2><span class="panel-count">${esc(progress)}</span></div>
      <div class="panel-sub">${esc(person.dates)} · ${esc(person.role)}</div>
      <div class="person-tabs" role="group" aria-label="选择人物，可多选">${tabs}</div>
      ${summary}
      <div class="bio-controls">
        <button type="button" class="bio-nav-btn" data-bio-nav="prev" aria-label="上一站" title="上一站" ${prevDisabled ? 'disabled' : ''}>‹</button>
        <button type="button" class="bio-play-btn${playing ? ' is-playing' : ''}" data-action="bio-play" aria-label="${playing ? '暂停行迹巡礼' : '开始行迹巡礼'}" title="播放当前人物行迹；其他已选人物轨迹随光标同步">${playing ? 'Ⅱ 暂停' : '▶ 行迹巡礼'}</button>
        <button type="button" class="bio-nav-btn" data-bio-nav="next" aria-label="下一站" title="下一站" ${nextDisabled ? 'disabled' : ''}>›</button>
      </div>
      <button type="button" class="bio-route-btn" data-action="fit-route">查看所选行迹 ↗</button>
      <div class="bio-hint">点击姓名可多选；深色为当前人物，其他已选人物轨迹同时显示。当前人物再点一次可移除（至少保留一位）。拖动时间轴，各人的行迹会按年代同步推进。主历史时间轴止于1949年，人物模式延伸至${C.BIO_TIMELINE_END.y}年。</div>
    </div>
    <div class="panel-scroll">
      ${interHead}
      ${intersectionHtml}
      ${worksHtml}
      <div class="group-head"><span>行迹节点</span><span class="line"></span><span class="group-num">${person.stops.length}</span></div>
      ${stopsHtml}
    </div>`;
  return { html, context: `bio:${person.id}` };
}

function updateRightPanel() {
  if (!refs.panelContent) return;
  const result = state.mode === 'bio' ? renderBioPanel() : renderMacroPanel();
  const sameContext = refs.panelContext === result.context;
  refs.panelContext = result.context;
  if (result.html === refs.panelHtml) return;
  const oldScroll = refs.panelContent.querySelector('.panel-scroll');
  const oldTop = oldScroll ? oldScroll.scrollTop : 0;
  refs.panelHtml = result.html;
  refs.panelContent.innerHTML = result.html;
  const scroller = refs.panelContent.querySelector('.panel-scroll');
  if (!scroller) return;
  scroller.scrollTop = sameContext ? oldTop : 0;
  const activeStop = scroller.querySelector('.stop-item.is-active');
  if (activeStop && selectedPersons().length === 1) activeStop.scrollIntoView({ block: 'nearest' });
}

/* ============================================================
   State transitions
   ============================================================ */
function saveActiveModeState() {
  const target = state.stored[state.mode];
  if (!target) return;
  target.day = state.cursorDay;
  target.precision = state.precision;
  target.viewStart = state.viewStart;
  target.viewEnd = state.viewEnd;
}

function setCursor(day, opts = {}) {
  const clamped = clamp(day, C.TIMELINE_START_DAY, timelineEndDay());
  const snapped = opts.noSnap ? clamped : C.snapToPrecision(clamped, state.precision);
  if (snapped === state.cursorDay) {
    syncTimelineRange();
    if (opts.forceUpdate) scheduleUpdate();
    return;
  }
  if (state.playing && !opts.fromPlay) stopPlayback();
  state.cursorDay = snapped;
  if (state.mode === 'macro') {
    state.selectedEventId = null;
    state.selectedCityId = null;
    state.selectedRiverId = null;
    state.mobileInfoOpen = false;
  } else {
    syncStopFromCursor();
  }
  ensureCursorVisible();
  saveActiveModeState();
  scheduleUpdate();
}

function stepUnit(delta) {
  if (!ready) return;
  if (state.playing) stopPlayback();
  const next = C.stepDay(state.cursorDay, state.precision, delta);
  setCursor(next, { fromKey: true });
}

function setPrecision(precision) {
  if (!['year', 'month', 'day'].includes(precision)) return;
  if (precision === state.precision) return;
  if (state.playing) stopPlayback();
  state.precision = precision;
  if (state.mode === 'bio') {
    const person = currentPerson();
    const stop = person.stops[state.stopIndex];
    if (stop) state.cursorDay = stop.resolutionDays[precision];
    else state.cursorDay = C.snapToPrecision(state.cursorDay, precision);
  } else {
    state.cursorDay = C.snapToPrecision(state.cursorDay, precision);
    state.selectedEventId = null;
    state.selectedCityId = null;
    state.selectedRiverId = null;
    state.mobileInfoOpen = false;
  }
  applyPrecisionZoom(precision);
  ensureCursorVisible();
  saveActiveModeState();
  syncTimelineRange();
  drawTimeline();
  scheduleUpdate();
}

function selectEvent(id, opts = {}) {
  if (state.mode !== 'macro') return;
  const ev = D.eventById.get(id);
  if (!ev) return;
  if (state.playing) stopPlayback();
  state.precision = ev.timelinePrecision;
  state.cursorDay = C.snapToPrecision(ev.startDay, state.precision);
  state.selectedEventId = id;
  state.selectedCityId = null;
  state.selectedRiverId = null;
  state.mobileInfoOpen = true;
  // Jumping to a day- or month-precision event is a good moment to focus the time
  // axis around it, as long as the user has not already zoomed in more tightly.
  if (state.precision === 'day' || state.precision === 'month') applyPrecisionZoom(state.precision);
  ensureCursorVisible();
  saveActiveModeState();
  syncTimelineRange();
  updateAll();
  drawTimeline();
  if (opts.fly !== false) focusPoint(ev.place.lon, ev.place.lat, 4.6);
}

function selectCity(id) {
  if (state.mode !== 'macro') return;
  const city = D.cityById.get(id);
  if (!city) return;
  if (state.playing) stopPlayback();
  state.selectedCityId = id;
  state.selectedEventId = null;
  state.selectedRiverId = null;
  state.mobileInfoOpen = true;
  saveActiveModeState();
  scheduleUpdate();
}

function selectRiverPhase(phaseId, opts = {}) {
  if (state.mode !== 'macro') return;
  const phase = D.riverById.get(phaseId);
  if (!phase) return;
  if (state.playing) stopPlayback();
  state.precision = 'year';
  state.cursorDay = C.snapToPrecision(phase.fromDay, 'year');
  state.selectedRiverId = phaseId;
  state.selectedEventId = null;
  state.selectedCityId = null;
  state.mobileInfoOpen = true;
  ensureCursorVisible();
  saveActiveModeState();
  syncTimelineRange();
  updateAll();
  drawTimeline();
}

function clearSelections() {
  if (state.playing) stopPlayback();
  state.selectedEventId = null;
  state.selectedCityId = null;
  state.selectedRiverId = null;
  state.mobileInfoOpen = false;
  saveActiveModeState();
  scheduleUpdate();
}

function updateModeTabs() {
  $$('.mode-tab').forEach(btn => {
    const active = btn.dataset.mode === state.mode;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-pressed', active ? 'true' : 'false');
  });
}

function setMode(mode) {
  if (mode !== 'macro' && mode !== 'bio') return;
  if (mode === state.mode) return;
  if (state.playing) stopPlayback();
  saveActiveModeState();
  state.mode = mode;
  state.selectedEventId = null;
  state.selectedCityId = null;
  state.selectedRiverId = null;
  state.mobileInfoOpen = false;
  document.body.classList.toggle('mode-bio', mode === 'bio');
  const target = state.stored[mode];
  if (target) {
    state.cursorDay = target.day;
    state.precision = target.precision;
    state.viewStart = target.viewStart;
    state.viewEnd = target.viewEnd;
  }
  if (mode === 'bio') {
    if (!Array.isArray(state.personIds) || !state.personIds.length) state.personIds = [state.personId];
    if (!state.personIds.includes(state.personId)) state.personIds.unshift(state.personId);
    syncStopFromCursor();
  }
  ensureCursorVisible();
  updateModeTabs();
  refs.lastCityKey = null;
  refs.panelContext = '';
  refs.lastInfoHtml = '';
  updateAll();
  drawTimeline();
  if (mode === 'bio') fitPersonRoutes(selectedPersons(), true);
  else fitChina(true);
}

function setPerson(id) {
  const person = D.personById.get(id);
  if (!person) return;
  if (state.playing) stopPlayback();
  if (!Array.isArray(state.personIds) || !state.personIds.length) state.personIds = [state.personId];
  const selected = state.personIds;
  if (!selected.includes(person.id)) {
    state.personIds = [...selected, person.id];
    state.personId = person.id;
  } else if (state.personId === person.id) {
    if (selected.length === 1) {
      showToast('至少保留一位人物；可先加入另一位后再取消当前人物。');
      return;
    }
    state.personIds = selected.filter(pid => pid !== person.id);
    state.personId = state.personIds[0];
  } else {
    state.personId = person.id;
  }
  if (!state.personIds.includes(state.personId)) state.personIds.unshift(state.personId);
  syncStopFromCursor();
  state.selectedEventId = null;
  state.selectedCityId = null;
  state.selectedRiverId = null;
  state.mobileInfoOpen = true;
  ensureCursorVisible();
  saveActiveModeState();
  refs.panelContext = '';
  refs.lastBioKey = null;
  updateAll();
  drawTimeline();
  fitPersonRoutes(selectedPersons(), true);
}

function soloCurrentPerson() {
  if (state.mode !== 'bio') return;
  if (state.playing) stopPlayback();
  state.personIds = [state.personId];
  syncStopFromCursor();
  refs.lastBioKey = null;
  refs.panelContext = '';
  updateAll();
  drawTimeline();
  fitPersonRoutes([currentPerson()], true);
}

function syncStopFromCursor() {
  const person = currentPerson();
  state.stopIndex = personStopIndexAt(person, state.cursorDay, state.precision);
}

function selectStop(index, opts = {}) {
  if (state.mode !== 'bio') return;
  const person = currentPerson();
  const stop = person.stops[index];
  if (!stop) return;
  if (state.playing && !opts.fromPlay) stopPlayback();
  state.stopIndex = index;
  state.precision = stop.precision;
  state.cursorDay = stop.resolutionDays[stop.precision];
  state.selectedEventId = null;
  state.selectedCityId = null;
  state.selectedRiverId = null;
  if (opts.openInfo !== false) state.mobileInfoOpen = true;
  ensureCursorVisible();
  saveActiveModeState();
  syncTimelineRange();
  updateAll();
  drawTimeline();
  if (opts.fly !== false) focusPoint(stop.lon, stop.lat, 4.4);
}

function focusBioStop(personId, index, opts = {}) {
  if (state.mode !== 'bio') return;
  const person = D.personById.get(personId);
  if (!person || !person.stops[index]) return;
  if (state.playing) stopPlayback();
  if (!Array.isArray(state.personIds)) state.personIds = [state.personId];
  if (!state.personIds.includes(personId)) state.personIds.push(personId);
  state.personId = personId;
  selectStop(index, { fly: opts.fly !== false, openInfo: opts.openInfo !== false });
}

function focusBioIntersection(personId, index, lat, lon) {
  if (state.mode !== 'bio') return;
  focusBioStop(personId, index, { fly: false, openInfo: true });
  focusPoint(lon, lat, 4.9);
}

function stepStop(delta) {
  if (state.mode !== 'bio') return;
  if (state.playing) stopPlayback();
  const person = currentPerson();
  const current = state.stopIndex;
  let next = current + delta;
  if (current < 0) next = delta > 0 ? 0 : -1;
  if (next < 0 || next >= person.stops.length) return;
  selectStop(next, { fly: true });
}

/* ============================================================
   Playback
   ============================================================ */
function updatePlayUI() {
  updatePlaybackHint();
  if (!refs.btnPlay) return;
  const playing = !!state.playing;
  refs.btnPlay.classList.toggle('is-playing', playing);
  refs.btnPlay.setAttribute('aria-pressed', playing ? 'true' : 'false');
  refs.btnPlay.setAttribute('aria-label', playing ? '暂停' : (state.mode === 'bio' ? '自动巡礼人物行迹' : '自动巡游时间轴'));
  if (refs.playLabel) refs.playLabel.textContent = playing ? '暂停' : (state.mode === 'bio' ? '行迹巡礼' : '自动巡游');
  const bioBtn = refs.panelContent ? refs.panelContent.querySelector('[data-action="bio-play"]') : null;
  if (bioBtn) {
    bioBtn.classList.toggle('is-playing', state.playing === 'bio');
    bioBtn.setAttribute('aria-label', state.playing === 'bio' ? '暂停行迹巡礼' : '开始行迹巡礼');
    bioBtn.textContent = state.playing === 'bio' ? 'Ⅱ 暂停' : '▶ 行迹巡礼';
  }
}

function coarserPrecision(a, b) {
  const rank = { year: 0, month: 1, day: 2 };
  if (!(a in rank)) return b;
  if (!(b in rank)) return a;
  return rank[a] <= rank[b] ? a : b;
}

function normalizePlaybackSpeed(value) {
  const n = Number(value);
  return PLAYBACK_SPEEDS.includes(n) ? n : 1;
}

function setPlaybackSpeed(value) {
  state.playbackSpeed = normalizePlaybackSpeed(value);
  if (refs.playSpeed) refs.playSpeed.value = String(state.playbackSpeed);
  if (state.playing === 'bio') adjustBioPlaybackSpeed(performance.now());
}

function playbackDaysPerSecond() {
  const viewDays = Math.max(1, state.viewEnd - state.viewStart + 1);
  const precision = state.precision;
  const unitDays = PLAY_UNIT_DAYS[precision] || 1;
  const maxUnits = PLAY_MAX_UNITS_PER_SEC[precision] || 4;
  const base = Math.min(viewDays / PLAY_TARGET_VIEW_SECONDS, maxUnits * unitDays);
  return base * (state.playbackSpeed || 1);
}

function easeInOutCubic(t) {
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
}

function playbackHintContext() {
  const base = liveReadoutContext();
  if (state.mode === 'bio') {
    const person = currentPerson();
    if (state.playing === 'bio' && refs.bioPhase === 'travel' && refs.bioTravel) {
      return { ...base, kicker: '行迹巡礼', sub: `${person.name} · 前往第 ${refs.bioTravel.targetIndex + 1} / ${person.stops.length} 站` };
    }
    const progress = state.stopIndex >= 0 ? `第 ${state.stopIndex + 1} / ${person.stops.length} 站` : '尚未抵达首站';
    return { ...base, kicker: '行迹巡礼', sub: `${person.name} · ${progress}` };
  }
  const era = getEraForDay(base.day);
  return { ...base, kicker: '自动巡游', sub: era ? `${era.name} · ${era.label}` : '山河编年' };
}

function updatePlaybackHint() {
  const el = refs.timeFloat;
  if (!el) return;
  if (!state.playing) {
    el.classList.remove('is-visible');
    refs.timeFloatKey = '';
    return;
  }
  const hint = playbackHintContext();
  const readout = C.cursorReadout(hint.day, hint.precision);
  const key = `${hint.kicker}|${hint.sub}|${readout.era}|${readout.year}|${readout.rest}`;
  if (key !== refs.timeFloatKey) {
    refs.timeFloatKey = key;
    if (refs.timeFloatKicker) refs.timeFloatKicker.textContent = hint.kicker;
    if (refs.timeFloatSub) refs.timeFloatSub.textContent = hint.sub;
    if (refs.timeFloatDate) {
      refs.timeFloatDate.innerHTML = `<span class="tf-era">${readout.era}</span><span class="tf-year">${readout.year}</span><span class="tf-rest">${readout.rest}</span>`;
    }
  }
  if (refs.timeFloatProgress) {
    const visual = playbackVisualDay();
    const win = C.unitWindow(Math.floor(visual), hint.precision);
    const unitLength = Math.max(1, win.end - win.start + 1);
    refs.timeFloatProgress.style.width = `${(clamp((visual - win.start) / unitLength, 0, 1) * 100).toFixed(2)}%`;
  }
  el.classList.add('is-visible');
}

function stopPlayback(opts = {}) {
  if (refs.playRAF) { cancelAnimationFrame(refs.playRAF); refs.playRAF = 0; }
  const wasPlaying = !!state.playing;
  const previewDay = refs.playDisplayDay;
  if (wasPlaying && opts.commit !== false) {
    if (state.mode === 'bio') {
      const stop = currentPerson().stops[state.stopIndex];
      if (stop) state.cursorDay = stop.resolutionDays[stop.precision];
      else if (previewDay != null) state.cursorDay = clamp(Math.floor(previewDay), C.TIMELINE_START_DAY, timelineEndDay());
      syncStopFromCursor();
    } else if (previewDay != null) {
      state.cursorDay = clamp(Math.floor(previewDay), C.TIMELINE_START_DAY, timelineEndDay());
    }
    saveActiveModeState();
    syncTimelineRange();
  }
  refs.playDisplayDay = null;
  refs.playLastTs = 0;
  refs.bioPhase = null;
  refs.bioDwellUntil = 0;
  refs.bioTravel = null;
  refs.bioTargetIndex = null;
  refs.bioTransitPrecision = null;
  refs.playReadoutKey = '';
  if (!wasPlaying) {
    updatePlaybackHint();
    return;
  }
  state.playing = null;
  updatePlayUI();
  if (opts.commit !== false) scheduleUpdate();
}

function togglePlayback() {
  if (state.playing) { stopPlayback(); return; }
  if (state.mode === 'macro') startMacroPlayback();
  else startBioPlayback();
}

function startMacroPlayback() {
  if (state.playing) return;
  const win = C.unitWindow(state.cursorDay, state.precision);
  if (state.cursorDay >= C.TIMELINE_END_DAY || win.end >= C.TIMELINE_END_DAY) {
    showToast('已到时间轴终点。可拖动游标或点击“全览”重新开始。');
    return;
  }
  state.selectedEventId = null;
  state.selectedCityId = null;
  state.selectedRiverId = null;
  state.mobileInfoOpen = false;
  state.playing = 'macro';
  refs.playDisplayDay = state.cursorDay;
  refs.playLastTs = 0;
  refs.playReadoutKey = '';
  refs.bioPhase = null;
  refs.bioTravel = null;
  refs.bioTargetIndex = null;
  refs.bioTransitPrecision = null;
  updatePlayUI();
  scheduleUpdate();
  refs.playRAF = requestAnimationFrame(stepMacroPlayback);
}

function stepMacroPlayback(now) {
  if (state.playing !== 'macro') return;
  if (!refs.playLastTs) refs.playLastTs = now;
  const dt = Math.min(0.12, Math.max(0, (now - refs.playLastTs) / 1000));
  refs.playLastTs = now;
  const speed = playbackDaysPerSecond();
  const current = refs.playDisplayDay ?? state.cursorDay;
  const next = current + speed * dt;
  if (next >= C.TIMELINE_END_DAY) {
    state.cursorDay = C.TIMELINE_END_DAY;
    refs.playDisplayDay = C.TIMELINE_END_DAY;
    ensureCursorVisible();
    stopPlayback();
    updateAll();
    drawTimeline();
    showToast('已到时间轴终点。');
    return;
  }
  refs.playDisplayDay = next;
  const snapped = C.snapToPrecision(Math.floor(next), state.precision);
  if (snapped !== state.cursorDay) {
    state.cursorDay = snapped;
    ensureCursorVisible();
    saveActiveModeState();
    syncTimelineRange();
    updateAll();
  }
  updateTimelineCursorDom(next);
  updatePlaybackHint();
  refs.playRAF = requestAnimationFrame(stepMacroPlayback);
}

function startBioPlayback() {
  if (state.playing) return;
  const person = currentPerson();
  if (!person.stops.length) return;
  if (state.stopIndex >= person.stops.length - 1) {
    state.mobileInfoOpen = false;
    selectStop(0, { fromPlay: true, fly: false, openInfo: false });
  }
  state.mobileInfoOpen = false;
  state.playing = 'bio';
  refs.playDisplayDay = state.cursorDay;
  refs.playLastTs = 0;
  refs.playReadoutKey = '';
  refs.bioPhase = 'dwell';
  refs.bioDwellBaseMs = BIO_INITIAL_DWELL_MS;
  refs.bioDwellStart = performance.now();
  refs.bioDwellUntil = refs.bioDwellStart + refs.bioDwellBaseMs / (state.playbackSpeed || 1);
  refs.bioTravel = null;
  refs.bioTargetIndex = null;
  refs.bioTransitPrecision = null;
  updatePlayUI();
  scheduleUpdate();
  refs.playRAF = requestAnimationFrame(stepBioPlayback);
}

function stepBioPlayback(now) {
  if (state.playing !== 'bio') return;
  if (refs.bioPhase === 'travel' && refs.bioTravel) {
    const travel = refs.bioTravel;
    const t = clamp((now - travel.start) / travel.duration, 0, 1);
    const day = travel.from + (travel.to - travel.from) * easeInOutCubic(t);
    refs.playDisplayDay = day;
    const ctx = liveReadoutContext();
    const key = `${ctx.day}|${ctx.precision}`;
    if (key !== refs.playReadoutKey) {
      refs.playReadoutKey = key;
      setTimelineReadoutDom(ctx.day, ctx.precision);
    }
    updateTimelineCursorDom(day);
    updatePlaybackHint();
    if (t >= 1) finishBioTravel();
    refs.playRAF = requestAnimationFrame(stepBioPlayback);
    return;
  }
  if (now >= refs.bioDwellUntil) {
    if (!beginBioTravel(now)) return;
  }
  updateTimelineCursorDom(refs.playDisplayDay ?? state.cursorDay);
  updatePlaybackHint();
  refs.playRAF = requestAnimationFrame(stepBioPlayback);
}

function adjustBioPlaybackSpeed(now) {
  if (state.playing !== 'bio') return;
  const speed = state.playbackSpeed || 1;
  if (refs.bioPhase === 'travel' && refs.bioTravel) {
    const travel = refs.bioTravel;
    const progress = travel.duration > 0 ? clamp((now - travel.start) / travel.duration, 0, 1) : 1;
    travel.duration = BIO_TRAVEL_MS / speed;
    travel.start = now - progress * travel.duration;
    return;
  }
  if (refs.bioPhase === 'dwell' && refs.bioDwellBaseMs > 0) {
    const oldDuration = refs.bioDwellUntil - refs.bioDwellStart;
    const progress = oldDuration > 0 ? clamp((now - refs.bioDwellStart) / oldDuration, 0, 1) : 1;
    const newDuration = refs.bioDwellBaseMs / speed;
    refs.bioDwellStart = now - progress * newDuration;
    refs.bioDwellUntil = refs.bioDwellStart + newDuration;
  }
}

function beginBioTravel(now) {
  if (state.playing !== 'bio') return false;
  const person = currentPerson();
  const nextIndex = state.stopIndex < 0 ? 0 : state.stopIndex + 1;
  if (nextIndex >= person.stops.length) {
    stopPlayback();
    showToast('行迹已至终点。');
    return false;
  }
  const nextStop = person.stops[nextIndex];
  const currentStop = state.stopIndex >= 0 ? person.stops[state.stopIndex] : null;
  const from = refs.playDisplayDay ?? state.cursorDay;
  const to = nextStop.resolutionDays[nextStop.precision];
  const transitPrecision = coarserPrecision(currentStop ? currentStop.precision : state.precision, nextStop.precision);
  refs.bioTravel = { from, to, targetIndex: nextIndex, precision: transitPrecision, start: now, duration: BIO_TRAVEL_MS / (state.playbackSpeed || 1) };
  refs.bioTargetIndex = nextIndex;
  refs.bioTransitPrecision = transitPrecision;
  refs.bioPhase = 'travel';
  refs.playReadoutKey = '';
  updatePlaybackHint();
  return true;
}

function finishBioTravel() {
  if (state.playing !== 'bio' || !refs.bioTravel) return;
  const travel = refs.bioTravel;
  const target = currentPerson().stops[travel.targetIndex];
  refs.bioTravel = null;
  refs.bioTargetIndex = null;
  refs.bioTransitPrecision = null;
  refs.bioPhase = 'dwell';
  refs.bioDwellBaseMs = BIO_DWELL_MS;
  refs.bioDwellStart = performance.now();
  refs.bioDwellUntil = refs.bioDwellStart + refs.bioDwellBaseMs / (state.playbackSpeed || 1);
  refs.playReadoutKey = '';
  if (!target) { stopPlayback(); return; }
  refs.playDisplayDay = target.resolutionDays[target.precision];
  selectStop(travel.targetIndex, { fromPlay: true, fly: false, openInfo: false });
}

let toastTimeout = null;
function showToast(message) {
  const toast = $('#toast');
  if (!toast) return;
  toast.textContent = message;
  toast.classList.add('is-visible');
  if (toastTimeout) clearTimeout(toastTimeout);
  toastTimeout = setTimeout(() => toast.classList.remove('is-visible'), 2800);
}

/* ============================================================
   Layers
   ============================================================ */
function updateLayerControls() {
  for (const key of Object.keys(LAYER_DEFAULTS)) {
    const box = document.querySelector(`[data-layer="${key}"]`);
    if (box) box.checked = !!state.layers[key];
  }
  if (!map || !refs.modernRef) return;
  const has = map.hasLayer(refs.modernRef);
  if (state.layers.modern && !has) refs.modernRef.addTo(map);
  if (!state.layers.modern && has) map.removeLayer(refs.modernRef);
}

function setLayer(key, checked) {
  if (!(key in LAYER_DEFAULTS)) return;
  state.layers[key] = !!checked;
  saveLayerPrefs();
  if (state.playing) stopPlayback();
  updateAll();
}

function openLayerPopover() {
  const pop = $('#layersPopover');
  if (!pop) return;
  pop.hidden = false;
  const btn = $('#btnLayers');
  if (btn) btn.setAttribute('aria-expanded', 'true');
}
function closeLayerPopover() {
  const pop = $('#layersPopover');
  if (!pop) return;
  pop.hidden = true;
  const btn = $('#btnLayers');
  if (btn) btn.setAttribute('aria-expanded', 'false');
}
function toggleLayerPopover() {
  const pop = $('#layersPopover');
  if (!pop) return;
  if (pop.hidden) openLayerPopover(); else closeLayerPopover();
}

/* ============================================================
   Global keyboard
   ============================================================ */
function onGlobalKeyDown(e) {
  const backdrop = $('#methodBackdrop');
  if (backdrop && !backdrop.hidden) {
    if (e.key === 'Escape') { e.preventDefault(); closeMethod(); }
    return;
  }
  if (e.key === 'Escape') {
    const pop = $('#layersPopover');
    if (pop && !pop.hidden) { closeLayerPopover(); return; }
    if (state.selectedEventId || state.selectedCityId || state.selectedRiverId) {
      clearSelections();
      return;
    }
    if (state.mobileInfoOpen) {
      state.mobileInfoOpen = false;
      scheduleUpdate();
    }
    return;
  }
  const tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : '';
  const typing = ['input', 'textarea', 'select'].includes(tag) || (e.target && e.target.isContentEditable);
  if (typing) return;
  if (e.code === 'Space' || e.key === ' ') {
    if (tag === 'button' || tag === 'a') return;
    e.preventDefault();
    togglePlayback();
    return;
  }
  if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
    e.preventDefault();
    const dir = e.key === 'ArrowLeft' ? -1 : 1;
    stepUnit(dir * (e.shiftKey ? 10 : 1));
  }
}

/* ============================================================
   Data coverage statistics and method modal
   ============================================================ */
function computeStats() {
  const precision = { day: 0, month: 0, year: 0, range: 0 };
  const category = {};
  for (const k of Object.keys(CATEGORY)) category[k] = 0;
  for (const ev of D.events) {
    if (precision[ev.precision] != null) precision[ev.precision]++;
    category[ev.category] = (category[ev.category] || 0) + 1;
  }
  const sourceKinds = {};
  for (const s of D.sources) sourceKinds[s.kind] = (sourceKinds[s.kind] || 0) + 1;
  const stops = D.people.flatMap(p => p.stops);
  const stopsPrecision = { day: 0, month: 0, year: 0 };
  for (const s of stops) stopsPrecision[s.precision] = (stopsPrecision[s.precision] || 0) + 1;
  const usedSources = new Set();
  for (const ev of D.events) for (const s of ev.sources) usedSources.add(s.id);
  for (const c of D.cities) {
    for (const s of c.sources) usedSources.add(s.id);
    for (const r of c.records) for (const s of r.sources) usedSources.add(s.id);
  }
  for (const p of D.people) {
    for (const s of p.sources) usedSources.add(s.id);
    for (const s of p.stops) for (const src of s.sources) usedSources.add(src.id);
    for (const w of p.works) if (w.source) usedSources.add(w.source);
  }
  const works = { shiji: 0, zztj: 0, sanguozhi: 0 };
  let classicalEvents = 0, multiWork = 0, allThree = 0, originalDates = 0, classicalOriginalDates = 0, historiographyNotes = 0;
  for (const ev of D.events) {
    const ids = new Set(ev.sources.map(src => src.id));
    const found = Object.keys(works).filter(id => ids.has(id));
    for (const id of found) works[id]++;
    if (found.length) classicalEvents++;
    if (found.length >= 2) multiWork++;
    if (found.length === 3) allThree++;
    if (ev.originalDate) originalDates++;
    if (found.length && ev.originalDate) classicalOriginalDates++;
    if (ev.historiography) historiographyNotes++;
  }
  const mingEvents = D.events.filter(ev => ev.from.y >= 1368 && ev.from.y <= 1644 && inChinaScope(ev));
  const mingLateEvents = mingEvents.filter(ev => ev.from.y >= 1587);
  const mingLateCategory = {};
  for (const k of Object.keys(CATEGORY)) mingLateCategory[k] = 0;
  for (const ev of mingLateEvents) mingLateCategory[ev.category] = (mingLateCategory[ev.category] || 0) + 1;
  const ming = {
    total: mingEvents.length,
    late: mingLateEvents.length,
    mingshi: mingEvents.filter(ev => ev.sources.some(src => src.id === 'mingshi')).length,
    qingshigao: mingEvents.filter(ev => ev.sources.some(src => src.id === 'qingshigao')).length,
    originalDates: mingEvents.filter(ev => ev.originalDate).length,
    year1587: mingEvents.filter(ev => ev.from.y === 1587).length,
    lateCategory: mingLateCategory,
  };
  const modernEvents = D.events.filter(ev => ev.from.y >= 1840 && ev.from.y <= 1949 && inChinaScope(ev));
  const modernCategory = {};
  for (const k of Object.keys(CATEGORY)) modernCategory[k] = 0;
  for (const ev of modernEvents) modernCategory[ev.category] = (modernCategory[ev.category] || 0) + 1;
  const europeEvents = D.events.filter(ev => ev.tags.includes('欧洲史'));
  const europeCategory = {};
  for (const k of Object.keys(CATEGORY)) europeCategory[k] = 0;
  for (const ev of europeEvents) europeCategory[ev.category] = (europeCategory[ev.category] || 0) + 1;
  const worldNonEuropeEvents = D.events.filter(ev => ev.tags.includes('世界史'));
  const worldEvents = D.events.filter(ev => ev.tags.includes('世界史') || ev.tags.includes('欧洲史'));
  const worldCategory = {};
  for (const k of Object.keys(CATEGORY)) worldCategory[k] = 0;
  for (const ev of worldEvents) worldCategory[ev.category] = (worldCategory[ev.category] || 0) + 1;
  const worldRegionDefs = [
    { label: '埃及', tag: '埃及' }, { label: '两河流域', tag: '两河流域' }, { label: '印度', tag: '印度' },
    { label: '伊斯兰世界', tag: '伊斯兰世界' }, { label: '非洲', tag: '非洲' }, { label: '美洲', tag: '美洲' },
    { label: '蒙古 / 欧亚', tag: '蒙古' }, { label: '全球', tag: '全球' },
  ];
  const worldRegions = worldRegionDefs.map(p => ({ label: p.label, value: worldNonEuropeEvents.filter(ev => ev.tags.includes(p.tag)).length }));
  const contactEvents = D.events.filter(ev => ev.tags.includes('中西关系'));
  const contactPeriods = [
    { label: '1500年前', test: ev => ev.from.y < 1500 },
    { label: '1500—1699', test: ev => ev.from.y >= 1500 && ev.from.y < 1700 },
    { label: '1700—1839', test: ev => ev.from.y >= 1700 && ev.from.y < 1840 },
    { label: '1840—1949', test: ev => ev.from.y >= 1840 },
  ].map(p => ({ label: p.label, value: contactEvents.filter(p.test).length }));
  const europe = { total: europeEvents.length, category: europeCategory };
  const world = { total: worldEvents.length, nonEurope: worldNonEuropeEvents.length, europe: europeEvents.length, category: worldCategory, regions: worldRegions };
  const contacts = { total: contactEvents.length, periods: contactPeriods };
  const chinaTotal = D.events.filter(inChinaScope).length;
  const displayDelayPoints = D.events.filter(ev => ev.displayDelay).length;
  const koreaEvents = D.events.filter(ev => ev.tags.includes('朝鲜半岛') || ev.tags.includes('中韩关系'));
  const koreaCategory = {};
  for (const k of Object.keys(CATEGORY)) koreaCategory[k] = 0;
  for (const ev of koreaEvents) koreaCategory[ev.category] = (koreaCategory[ev.category] || 0) + 1;
  const koreaPeriodDefs = [
    { label: '668年前', test: ev => ev.from.y < 668 },
    { label: '668—917', test: ev => ev.from.y >= 668 && ev.from.y < 918 },
    { label: '918—1391', test: ev => ev.from.y >= 918 && ev.from.y < 1392 },
    { label: '1392—1909', test: ev => ev.from.y >= 1392 && ev.from.y < 1910 },
    { label: '1910—1949', test: ev => ev.from.y >= 1910 },
  ];
  const koreaPeriods = koreaPeriodDefs.map(p => ({ label: p.label, value: koreaEvents.filter(p.test).length }));
  const korea = {
    total: koreaEvents.length,
    pure: koreaEvents.filter(ev => ev.tags.includes('朝鲜半岛')).length,
    chinaKorea: koreaEvents.filter(ev => ev.tags.includes('中韩关系')).length,
    category: koreaCategory,
    periods: koreaPeriods,
  };
  const japanHistoryEvents = D.events.filter(ev => ev.tags.includes('日本史'));
  const japanChinaEvents = D.events.filter(ev => ev.tags.includes('日本侵华'));
  const japanSEAsiaEvents = D.events.filter(ev => ev.tags.includes('日本侵略东南亚'));
  const japanAggressionEvents = D.events.filter(ev => ev.tags.includes('日本侵华') || ev.tags.includes('日本侵略东南亚'));
  const japanAllEvents = D.events.filter(ev => ev.tags.includes('日本史') || ev.tags.includes('日本侵华') || ev.tags.includes('日本侵略东南亚'));
  const japanPeriodDefs = [
    { label: '1931年前', test: ev => ev.from.y < 1931 },
    { label: '1931—1936', test: ev => ev.from.y >= 1931 && ev.from.y < 1937 },
    { label: '1937—1940', test: ev => ev.from.y >= 1937 && ev.from.y < 1941 },
    { label: '1941—1945', test: ev => ev.from.y >= 1941 },
  ];
  const japanPeriods = japanPeriodDefs.map(p => ({ label: p.label, value: japanAggressionEvents.filter(p.test).length }));
  const japan = {
    history: japanHistoryEvents.length,
    china: japanChinaEvents.length,
    southeastAsia: japanSEAsiaEvents.length,
    aggression: japanAggressionEvents.length,
    total: japanAllEvents.length,
    periods: japanPeriods,
  };
  const seaCountryDefs = [
    { id: 'vietnam', label: '越南', tag: '越南' },
    { id: 'laos', label: '老挝', tag: '老挝' },
    { id: 'thailand', label: '泰国', tag: '泰国' },
    { id: 'cambodia', label: '柬埔寨', tag: '柬埔寨' },
    { id: 'philippines', label: '菲律宾', tag: '菲律宾' },
    { id: 'myanmar', label: '缅甸', tag: '缅甸' },
    { id: 'malaysia', label: '马来西亚', tag: '马来西亚' },
    { id: 'singapore', label: '新加坡', tag: '新加坡' },
    { id: 'indonesia', label: '印度尼西亚', tag: '印度尼西亚' },
    { id: 'brunei', label: '文莱', tag: '文莱' },
    { id: 'timor', label: '东帝汶', tag: '东帝汶' },
  ];
  const seaEvents = D.events.filter(ev => ev.tags.includes('东南亚'));
  const seaChinaEvents = D.events.filter(ev => ev.tags.includes('中国—东南亚'));
  const seaJapanEvents = D.events.filter(ev => ev.tags.includes('日本侵略东南亚'));
  const seaCountries = seaCountryDefs.map(c => ({ id: c.id, label: c.label, value: seaEvents.filter(ev => ev.tags.includes(c.tag)).length }));
  const southeastAsia = {
    total: seaEvents.length,
    chinaRelations: seaChinaEvents.length,
    japanAggression: seaJapanEvents.length,
    countries: seaCountries,
    countryCount: seaCountries.filter(c => c.value > 0).length,
  };
  const modern = {
    total: modernEvents.length,
    japan: modernEvents.filter(ev => ev.tags.includes('日本侵华')).length,
    russia: modernEvents.filter(ev => ev.tags.includes('俄国侵华') || ev.tags.includes('苏联')).length,
    tsarist: modernEvents.filter(ev => ev.tags.includes('俄国侵华')).length,
    soviet: modernEvents.filter(ev => ev.tags.includes('苏联')).length,
    taiwan: modernEvents.filter(ev => ev.tags.includes('台湾')).length,
    northeast: modernEvents.filter(ev => ev.tags.includes('东北')).length,
    category: modernCategory,
  };
  return {
    eventsTotal: D.events.length,
    precision,
    approxEvents: D.events.filter(e => e.approx).length,
    category,
    sourceKinds,
    sourcesTotal: D.sources.length,
    usedSources: usedSources.size,
    snapshotsTotal: D.snapshots.length,
    citiesTotal: D.cities.length,
    cityRecordsTotal: D.cities.reduce((n, c) => n + c.records.length, 0),
    peopleTotal: D.people.length,
    stopsTotal: stops.length,
    stopsPrecision,
    riversTotal: D.rivers.length,
    erasTotal: D.eras.length,
    works, classicalEvents, multiWork, allThree, originalDates, classicalOriginalDates, historiographyNotes, ming, modern, europe, world, contacts, korea, japan, southeastAsia, chinaTotal, displayDelayPoints,
  };
}

function barChart(items) {
  const max = Math.max(...items.map(i => i.value), 1);
  return `<div class="bars">${items.map(i => `<div class="bar-row"><span class="bar-label" title="${esc(i.label)}">${esc(i.label)}</span><span class="bar-track"><span class="bar-fill" style="display:block;width:${i.value ? Math.max(2, (i.value / max) * 100) : 0}%;background:${i.color || 'var(--cinnabar)'}"></span></span><span class="bar-val">${i.value}</span></div>`).join('')}</div>`;
}

function statCard(value, label, small = false) {
  return `<div class="stat-card${small ? ' small' : ''}"><div class="stat-num">${esc(value)}</div><div class="stat-label">${esc(label)}</div></div>`;
}

function upstreamNoticeHtml() {
  return `<p class="credit-block"><b>上游与衍生关系：</b>本页面是独立的中国历史时空教学演示项目，不是 <a href="https://github.com/DeanChensj/jiangshan-map" target="_blank" rel="noopener noreferrer">江山时序 Jiangshan Atlas</a> 的官方页面。政权轮廓仅取用其 <code>polity</code> 图层（GPL-3.0），未包含其 CHGIS 府州边界；现代底图取自 <a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener noreferrer">Natural Earth</a>，黄河河道取自 <a href="https://github.com/TracksOfYu/geodata" target="_blank" rel="noopener noreferrer">TracksOfYu/geodata</a>。上游项目与历史底图的作者不对本页面的编辑、简化或任何错误负责。</p>`;
}

function buildGuideHtml() {
  const m = D.method;
  const principles = (m.principles || []).map(p => `<p><b>${esc(p.title)}</b>　${esc(p.text)}</p>`).join('');
  const limits = (m.limits || []).map(t => `<li>${esc(t)}</li>`).join('');
  const legendCats = Object.values(CATEGORY).map(c => `<span class="legend-item"><span class="legend-dot" style="background:${c.color}"></span>${esc(c.label)}</span>`).join('');
  const legendStops = Object.values(STOP_KIND).map(c => `<span class="legend-item"><span class="legend-dot" style="background:${c.color}"></span>${esc(c.label)}</span>`).join('');
  return `<p class="method-lead">${esc(m.intro)}</p>
    <div class="guide-grid">
      <div class="guide-block"><h4>拖动时间 · 连续巡游</h4><p>底部时间轴是主入口：拖动朱砂游标，左侧详情与右侧史事列表同步更新。底部“年 / 月 / 日”是<b>浏览精度</b>，不等于每条史实的记载精度；史料只系年的，详情会明确标记“仅系年”。按播放键后，时间不再按关键事件跳转，而是按连续日期平滑推进；画面上方会浮现放大的当前纪年，年份、月份或日期随进度实时变化，底部细线显示当前年/月/日内的进度。再次按播放键或空格即可暂停。</p></div>
      <div class="guide-block"><h4>缩放时间轴 · 放大时段</h4><p>在全览中，从夏到1949年的刻度较密。把鼠标放在时间轴上滚动，或使用工具栏的 <b>＋ / − / 全览</b>，可以放大当前时段；双击时间轴恢复全览。切换为“日”精度时，时间轴会自动聚焦到光标附近约三个月，方便逐日拖动。自动巡游的基础速度会随当前时间窗和浏览精度调整：把时间轴放大到较短时段后，时间会走得更慢；全览时则按可读的速度上限推进。时间轴工具栏的“速度”选项可在此基础上叠加 10x / 5x / 2x / 1x / 0.5x / 0.1x 倍率，默认 1x。</p></div>
      <div class="guide-block"><h4>山河编年</h4><p>点击地图上的史事圆标或右侧卡片，会跳到该史的日期、地点与来源。点击城市圆点，可以查看这座城市随年代变化的名称沿革；点击黄河线条，可以查看改道阶段及其对华北平原的影响。</p></div>
      <div class="guide-block"><h4>事件显示延时</h4><p>没有明确结束时间的点事件有一个“显示延时”：它只决定该事件在地图和右栏列表中多停留多久，便于播放动画时阅读；它不是历史事件的持续时间，也不会改动史料日期。已有史料起止的跨期事件直接按起止显示。详情中会同时标出延时长度和展示终点的日期。</p></div>
      <div class="guide-block"><h4>世界史、欧洲史、朝鲜半岛、日本、东南亚与史事范围</h4><p>右栏列表顶部的“史事范围”可以在“全部 / 中国史 / 世界史 / 欧洲史 / 中西关系 / 朝鲜半岛 / 中韩关系 / 日本 / 日本侵略 / 东南亚 / 东南亚关系”间切换。“世界史”是欧洲史与欧洲以外世界史的并集，“欧洲史”仍保留为单独比较层；世界史、欧洲史、朝鲜半岛、日本与东南亚事件使用本地地点和同一时间轴。切换后时间轴事件密度、“本期”列表与地图标记只显示对应范围。选择世界史、欧洲史、朝鲜半岛、日本或东南亚时，中国纪年只作为时间参照；地图不绘制欧洲、朝鲜半岛、日本或东南亚的历史政权边界。“朝鲜半岛”是半岛自身历史与中韩关系接触的并集，“中韩关系”只显示双边接触条目；“日本”是日本自身历史、日本侵华与日本侵略东南亚的并集，“日本侵略”只显示后两者；“东南亚”是东南亚国家史、中国—东南亚关系与既有日本侵略东南亚标签的并集，“东南亚关系”只显示中国—东南亚关系条目。</p></div>
      <div class="guide-block"><h4>人物行迹（可多选）</h4><p>切换到“人物行迹”，可在二十四位人物间切换，也可以同时选多人：点击姓名加入或切换当前人物，深色为当前人物，其他已选人物的浅色虚线是后续路线、实线是已行经路线；当前人物再点一次可移除（至少保留一位）。拖动时间轴，各人的行迹会按年代同步推进，当前人物的站点会放大并标出。右栏“轨迹交集”列出地点相距 100 公里以内的跨人物节点，按“时空相近 / 同地异时”排序，只作轨迹比对，不代表人物确曾见面。点击交集可定位到相应站点。行迹巡礼仍按当前人物播放，其他已选人物轨迹随光标同步；主历史时间轴止于1949年，人物模式延伸至1997年。</p></div>
      <div class="guide-block"><h4>底图与视角</h4><p>底图使用 Natural Earth 1:50m 国家面，作为全球位置参照；历史政权轮廓叠加其上。右上角可切换“世界视角”与“聚焦中国”，图层面板可开关疆域、现代参考、城市、黄河、史事、路线与地理注记。</p></div>
      <div class="guide-block"><h4>颜色与符号</h4><p>不同颜色区分史事类别与人物节点类型；<b>暖色圆点</b>是政权或人物事件，<b>蓝色线</b>是黄河下游代表河道，<b>红褐色虚线</b>是今日中国国界参照，<b>细虚线</b>是史事或人物尚未发生/尚未行经的提示。</p></div>
    </div>
    <h3>数据原则</h3>
    ${principles}
    <h3>图例</h3>
    <div class="legend-grid">${legendCats}</div>
    <div class="legend-grid">${legendStops}</div>
    <h3>时间轴与日期约定</h3>
    <ul class="dense-list">
      <li>年份按历史纪年显示：公元前年份用负数存储，界面写作“公元前 / 前”，不设公元0年。</li>
      <li>“日”精度的游标按公历（格里高利历）向前外推，仅用于时间轴定位；本系统没有把中国史料中的传统历法日期统一换算为公历日，原始纪年说明保留在条目详情中。</li>
      <li>事件、人物节点和地名的具体精度各自独立：有的只到年，有的已到日。时间轴的平移、缩放、自动巡游只是在这些精度框架内定位，不会凭空增加精度。</li>
      <li>年轴定位的事件按原书传统纪年所属的年份定位；原书没有详细月日的，界面标为“仅系年”并注明“月、日待补充”；附有原书纪日的，另保留其年、月、日。农历年末跨公历年的个案（如黄巢入长安、关羽败亡、司马炎即位）已在条目详情中注明。</li>
      <li>从《史记》《资治通鉴》《三国志》增补的条目，在详情中提供“原书纪日”与“史料考异”；多书同见者合并为一条并标“两史互见”。原书日期多为传统历，时间轴仅按年份定位，不把它们伪装成换算好的公历月日。</li>
      <li>大约5900 BCE至前1046年没有可靠的政权疆域矢量面；此时段只显示考古遗址点，不绘制推测性的国界或文化区范围。</li>
    </ul>
    <h3>边界与图层的限度</h3>
    <ul>${limits}</ul>
    <h3>快捷键</h3>
    <div class="key-row"><span><kbd>←</kbd> <kbd>→</kbd> 按当前精度微调</span><span><kbd>Shift</kbd> + <kbd>←</kbd>/<kbd>→</kbd> 移动10个单位</span><span><kbd>空格</kbd> 自动巡游 / 暂停</span><span><kbd>Esc</kbd> 返回 / 关闭</span><span><kbd>滚轮</kbd> 缩放时间轴</span><span><kbd>双击时间轴</kbd> 回到全览</span></div>
    ${upstreamNoticeHtml()}`;
}

function buildSourcesHtml() {
  const groups = new Map();
  for (const s of D.sources) {
    const k = s.kind || 'reference';
    if (!groups.has(k)) groups.set(k, []);
    groups.get(k).push(s);
  }
  const order = SOURCE_KIND_ORDER.concat(Array.from(groups.keys()).filter(k => !SOURCE_KIND_ORDER.includes(k)));
  const groupsHtml = order.filter(k => groups.has(k)).map(k => {
    const list = groups.get(k).slice().sort((a, b) => (a.title || '').localeCompare(b.title || '', 'zh-Hans-CN'));
    const label = D.sourceKindLabel[k] || SOURCE_KIND_FALLBACK[k] || k;
    const entries = list.map(s => `<div class="source-entry">
        <div class="source-entry-title"><span class="source-kind-label">${esc(s.kindLabel || label)}</span>${esc(s.title || s.id)}</div>
        <div class="source-entry-cite">${esc(s.citation || '')}</div>
        ${s.note ? `<div class="source-entry-note">${esc(s.note)}</div>` : ''}
        ${s.url ? `<a class="source-entry-link" href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">${esc(s.url)} ↗</a>` : '<div class="source-entry-cite">（无在线链接，按纸本或档案文献引用）</div>'}
      </div>`).join('');
    return `<section class="source-group"><div class="source-group-title"><span>${esc(label)} · ${list.length}</span></div><div class="source-grid">${entries}</div></section>`;
  }).join('');
  return `<p class="method-lead">本页所有史事、人物行迹、城市沿革与黄河说明在条目详情中都附有来源。本标签页是全部来源条目的总表，按文献类型分组；带“↗”的条目可直接打开原文或机构页面。</p>
    <div class="callout"><b>怎样核对：</b>先看详情页里列出的书名、卷次或机构页面，再回到原始文本或机构页面核对。若发现引文、系年或定位有误，欢迎在下一版本修订——请附上可核对来源。</div>
    <p>当前共 <b>${D.sources.length}</b> 条来源记录，其中 <b>${D.stats.usedSources}</b> 条被事件、城市或人物条目直接引用。数据库、地图与百科类来源主要用于定位和交叉核对，关键史实尽量落到典籍、考古报告或机构页面上。</p>
    ${groupsHtml}
    <div class="credit-block"><b>数据与许可：</b>${esc(D.method.attribution)}</div>
    ${upstreamNoticeHtml()}`;
}

function buildCoverageHtml() {
  const s = D.stats;
  const yearWithOriginal = D.events.filter(e => e.precision === 'year' && e.originalDate).length;
  const yearOnly = s.precision.year - yearWithOriginal;
  const catItems = Object.entries(s.category).filter(([, v]) => v > 0).sort((a, b) => b[1] - a[1]).map(([k, v]) => ({ label: CATEGORY[k]?.label || k, value: v, color: CATEGORY[k]?.color || '#b23a2b' }));
  const mingCatItems = Object.entries(s.ming.lateCategory).filter(([, v]) => v > 0).sort((a, b) => b[1] - a[1]).map(([k, v]) => ({ label: CATEGORY[k]?.label || k, value: v, color: CATEGORY[k]?.color || '#b23a2b' }));
  const modernCatItems = Object.entries(s.modern.category).filter(([, v]) => v > 0).sort((a, b) => b[1] - a[1]).map(([k, v]) => ({ label: CATEGORY[k]?.label || k, value: v, color: CATEGORY[k]?.color || '#b23a2b' }));
  const europeCatItems = Object.entries(s.europe.category).filter(([, v]) => v > 0).sort((a, b) => b[1] - a[1]).map(([k, v]) => ({ label: CATEGORY[k]?.label || k, value: v, color: CATEGORY[k]?.color || '#b23a2b' }));
  const worldCatItems = Object.entries(s.world.category).filter(([, v]) => v > 0).sort((a, b) => b[1] - a[1]).map(([k, v]) => ({ label: CATEGORY[k]?.label || k, value: v, color: CATEGORY[k]?.color || '#b23a2b' }));
  const worldRegionItems = s.world.regions.filter(p => p.value > 0).map((p, i) => ({ label: p.label, value: p.value, color: ['#b23a2b', '#3f6a58', '#304c68', '#a67c3d', '#6d5c86', '#8a5a3c', '#4f7a83', '#7a5a4a'][i % 8] }));
  const contactPeriodItems = s.contacts.periods.map((p, i) => ({ label: p.label, value: p.value, color: ['#b23a2b', '#3f6a58', '#304c68', '#a67c3d'][i % 4] }));
  const koreaCatItems = Object.entries(s.korea.category).filter(([, v]) => v > 0).sort((a, b) => b[1] - a[1]).map(([k, v]) => ({ label: CATEGORY[k]?.label || k, value: v, color: CATEGORY[k]?.color || '#b23a2b' }));
  const koreaPeriodItems = s.korea.periods.map((p, i) => ({ label: p.label, value: p.value, color: ['#b23a2b', '#3f6a58', '#304c68', '#a67c3d', '#6d5c86'][i % 5] }));
  const japanPeriodItems = s.japan.periods.map((p, i) => ({ label: p.label, value: p.value, color: ['#b23a2b', '#3f6a58', '#304c68', '#a67c3d'][i % 4] }));
  const seaCountryItems = s.southeastAsia.countries.map((c, i) => ({ label: c.label, value: c.value, color: ['#b23a2b', '#3f6a58', '#304c68', '#a67c3d', '#6d5c86', '#8a5a3c'][i % 6] }));
  const precItems = [
    { label: '精确到日', value: s.precision.day, color: '#b23a2b' },
    { label: '精确到月', value: s.precision.month, color: '#a8762f' },
    { label: '年轴·附纪日', value: yearWithOriginal, color: '#5f7f6a' },
    { label: '仅系年', value: yearOnly, color: '#3f6a58' },
    { label: '时段 / 跨期', value: s.precision.range, color: '#304c68' },
  ];
  const sourceItems = Object.entries(s.sourceKinds).sort((a, b) => b[1] - a[1]).map(([k, v], i) => ({ label: D.sourceKindLabel[k] || SOURCE_KIND_FALLBACK[k] || k, value: v, color: ['#b23a2b', '#3f6a58', '#304c68', '#a67c3d', '#6d5c86', '#8a6a4c'][i % 6] }));
  const stopItems = [
    { label: '人物节点 · 日', value: s.stopsPrecision.day || 0, color: '#b23a2b' },
    { label: '人物节点 · 月', value: s.stopsPrecision.month || 0, color: '#a8762f' },
    { label: '人物节点 · 年', value: s.stopsPrecision.year || 0, color: '#3f6a58' },
  ];
  const gapsHtml = (D.method.gaps || []).map(g => `<div class="gap-item"><div class="gap-area">${esc(g.area)}<em>${esc(g.status)}</em></div><div class="gap-text">${esc(g.text)}</div></div>`).join('');
  const dataFiles = ['events.json', 'cities.json', 'people.json', 'rivers.json', 'territories.json', 'dynasties.json', 'sources.json', 'method.json'];
  const links = dataFiles.map(f => `<a class="data-link" href="data/${f}" target="_blank" rel="noopener">${f} ↗</a>`).join('');
  return `<p class="method-lead">以下统计不是人口、经济等历史量化数据，而是<b>当前主历史时间轴（夏，约前2070—1949年）内的数据集覆盖情况</b>：它告诉读者哪些时段和主题已有条目、精确到什么粒度、还缺什么。页面按时间轴范围筛选后，由 data/ 下的 JSON 实时计算；原始 JSON 保留范围外条目，供以后调整时间轴时复用。人物行迹在人物模式下延伸至1997年，以容纳周恩来、邓小平的完整生平。</p>
    <div class="stat-grid">
      ${statCard(s.eventsTotal, '编年史事')}
      ${statCard(s.precision.day, '日精度史事（不含时段）', true)}
      ${statCard(s.snapshotsTotal, '历史疆域快照')}
      ${statCard(s.citiesTotal, '城市')}
      ${statCard(s.peopleTotal, '人物')}
      ${statCard(s.stopsTotal, '人物行迹节点', true)}
      ${statCard(s.riversTotal, '黄河下游阶段')}
      ${statCard(s.sourcesTotal, '来源条目 (\u5176\u4e2d\u76f4\u63a5\u5f15\u7528 ' + s.usedSources + ')', true)}
    </div>
    <div class="chart-block">
      <div class="chart-cols">
        <div><div class="chart-title">史事的时间精度与原书纪日</div>${barChart(precItems)}</div>
        <div><div class="chart-title">史事类别</div>${barChart(catItems)}</div>
        <div><div class="chart-title">来源类型</div>${barChart(sourceItems)}</div>
        <div><div class="chart-title">人物节点的日期精度</div>${barChart(stopItems)}</div>
      </div>
    </div>
    <p>当前 <b>${s.eventsTotal}</b> 条史事中，单点系日的 <b>${s.precision.day}</b> 条、系月的 <b>${s.precision.month}</b> 条、年轴定位的 <b>${s.precision.year}</b> 条（其中 <b>${yearWithOriginal}</b> 条附原书纪日、<b>${yearOnly}</b> 条暂仅系年），另有 <b>${s.precision.range}</b> 条跨期时段；带“约”标记的 <b>${s.approxEvents}</b> 条。点事件中有 <b>${s.displayDelayPoints}</b> 条设置“显示延时”，用于在动画播放时保持一段可见窗口；跨期条目仍直接采用史料起止。显示延时是展示参数，不是史料记载的事件持续时间，详见下文“显示延时与动画连贯”。</p>城市共 <b>${s.citiesTotal}</b> 座、<b>${s.cityRecordsTotal}</b> 条名称记录；人物 <b>${s.peopleTotal}</b> 位、<b>${s.stopsTotal}</b> 个行迹节点（人物模式延伸至1997年）；历史疆域快照 <b>${s.snapshotsTotal}</b> 张（另有1张现代参考底图）；时代分期 <b>${s.erasTotal}</b> 段。</p>
    <h3>三史编年：拆解、定位与互证</h3>
    <p>《史记》《资治通鉴》《三国志》是本页历史叙事的核心史源。增补条目按“同一史事只立一条”的原则拆分与合并：能相互印证的年、月、日与人物、地点并入同一条，书证列于来源；多书同见者在详情中标为“两史互见”。原始纪日保存在“原书纪日”，具体的取舍与歧异写入“系年”或“史料考异”，例如“三顾茅庐”的系年争议、关羽败亡与司马炎即位的年末跨年。本版集中增补了先秦至五代的可编年条目，原书日期多以年号纪年，部分含月份或干支日。</p>
    <div class="stat-grid">
      ${statCard(s.classicalEvents, '三史相关条目')}
      ${statCard(s.works.shiji, '《史记》相关条目')}
      ${statCard(s.works.zztj, '《资治通鉴》相关条目')}
      ${statCard(s.works.sanguozhi, '《三国志》相关条目')}
      ${statCard(s.multiWork, '两史互见')}
      ${statCard(s.classicalOriginalDates, '三史附原书纪日', true)}
    </div>
    <p>三书的时代范围并不完全重叠：《史记》叙事止于汉武帝时期，《三国志》主要记载汉末至西晋灭吴前后，而《资治通鉴》贯穿前403—959年。因此《史记》—《通鉴》与《三国志》—《通鉴》可以两两互见，同一事件同时见于三书的条目为 <b>${s.allThree}</b> 条；这不是检索遗漏，而是史书断限所决定的。三史相关条目共 <b>${s.classicalEvents}</b> 条，其中两史互见 <b>${s.multiWork}</b> 条。</p>
    <p>原书日期多数使用传统历（年号纪年、朔望月、干支日）。本版没有把这些日期批量换算为公历，以免制造精度幻觉；时间轴仍按可靠的年份定位，原书纪日另存于条目列表、详情以及“原书纪日”标签中。没有原书纪日的年精度条目仍明确标注“仅系年”。</p>
    <h3>明史增补：以万历十五年为转折</h3>
    <p>本轮把《明史》本纪、列传和《清史稿》相关本纪作为明代增补的主要书证，重点覆盖万历十五年（1587）及其后的政治、军事、财政、灾荒与中外关系。当前中国史范围内，明代纪年（1368—1644）共显示 <b>${s.ming.total}</b> 条事件，其中万历十五年及以后 <b>${s.ming.late}</b> 条；含《明史》书证的 <b>${s.ming.mingshi}</b> 条、含《清史稿》书证的 <b>${s.ming.qingshigao}</b> 条（两项可重叠），附原书纪日 <b>${s.ming.originalDates}</b> 条。</p>
    <div class="stat-grid">
      ${statCard(s.ming.total, '明代纪年范围内事件')}
      ${statCard(s.ming.late, '万历十五年以后')}
      ${statCard(s.ming.year1587, '万历十五年当年')}
      ${statCard(s.ming.mingshi, '《明史》书证事件')}
      ${statCard(s.ming.qingshigao, '《清史稿》书证事件')}
      ${statCard(s.ming.originalDates, '明史附原书纪日', true)}
    </div>
    <div class="chart-block">
      <div class="chart-title">万历十五年以后事件类别</div>
      ${barChart(mingCatItems)}
    </div>
    <p>明代增补优先选择能够互相定位的关键史事：万历三大征、国本之争与“晚明三案”、矿税与辽饷、东林党争、后金—清初的兴起以及明末农民战争。后金与清初纪事以《清史稿》本纪与《明史》并参；戚继光卒月另据山东地情档案所引《戚少保年谱耆编》。</p>
    <p>明代史事大多在原书中有月、日甚至干支，本版仍将其保存在“原书纪日”，不把农历日期批量换算为公历；时间轴采用原书纪年定位，因此新增条目以年精度为主。这种处理牺牲了部分时间轴上的月日定位，但避免了把换算误差伪装成精确日期。</p>
    <h3>近代外患与边疆：1840—1949</h3>
    <p>当前中国史范围内，1840—1949年共显示 <b>${s.modern.total}</b> 条事件；按标签统计，与日本侵华相关的 <b>${s.modern.japan}</b> 条、与俄国/苏联相关的 <b>${s.modern.russia}</b> 条（其中沙俄 <b>${s.modern.tsarist}</b> 条、苏联 <b>${s.modern.soviet}</b> 条）、与台湾相关的 <b>${s.modern.taiwan}</b> 条、与东北相关的 <b>${s.modern.northeast}</b> 条。上述类别按事件标签计数，同一事件可能同时属于多个类别。</p>
    <div class="stat-grid">
      ${statCard(s.modern.total, '1840—1949年事件')}
      ${statCard(s.modern.japan, '日本侵华相关')}
      ${statCard(s.modern.russia, '俄国/苏联相关')}
      ${statCard(s.modern.taiwan, '台湾相关')}
      ${statCard(s.modern.northeast, '东北相关')}
    </div>
    <div class="chart-block">
      <div class="chart-title">1840—1949年事件类别</div>
      ${barChart(modernCatItems)}
    </div>
    <p>本版以《清史稿》、王铁崖《中外旧约章汇编》、中国社会科学院近代史研究所《沙俄侵华史》《日本侵华七十年史》、国台办与国新办《台湾问题与新时代中国统一事业》白皮书、军事科学院《中国抗日战争史》等为基础书证，补入1840年以后的外交、战争、条约与边疆事件。重点包括：海参崴从《瑷珲条约》到《北京条约》的割占与改名；沙俄租借旅大、出兵东三省；1904—1905年日俄战争及其和约；日本侵占台湾、东北和全面侵华；1945年苏联出兵东北与台湾光复。</p>
    <p>本版补充的史料多以《瑷珲条约》《北京条约》《马关条约》等条约文本、《清史稿》本纪及民国以来成体系的史料汇编为依据；日期按公历书写，具体节点请在时间轴与条目详情中核对。</p>
    <h3>欧洲史与中西关系：欧洲作为可浏览的内容层</h3>
    <p>本轮把欧洲史纳入同一时间轴与地图：当前可见 <b>${s.europe.total}</b> 条欧洲史事件，覆盖古代希腊、罗马、中世纪、文艺复兴与宗教改革、法国大革命与工业革命、两次世界大战及战后初期；另有 <b>${s.contacts.total}</b> 条带“中西关系”标签的事件。右栏“史事范围”可在“全部 / 中国史 / 世界史 / 欧洲史 / 中西关系 / 朝鲜半岛 / 中韩关系 / 日本 / 日本侵略 / 东南亚 / 东南亚关系”之间切换：“世界史”是欧洲史与欧洲以外世界史的并集，“中国史”保留中国事件、与欧洲、朝鲜半岛和东南亚有关的接触条目以及日本侵华战争；“欧洲史”中显示的中国纪年只作时间参照。上述计数按事件标签统计，同一事件可以同时出现在多个范围中。</p>
    <div class="stat-grid">
      ${statCard(s.europe.total, '欧洲史事件')}
      ${statCard(s.contacts.total, '中西关系事件')}
      ${statCard(s.chinaTotal, '中国史视图事件（含中西、中韩关系）')}
    </div>
    <div class="chart-block">
      <div class="chart-title">欧洲史事件类别</div>
      ${barChart(europeCatItems)}
    </div>
    <div class="chart-block">
      <div class="chart-title">中西关系事件分期</div>
      ${barChart(contactPeriodItems)}
    </div>
    <p>欧洲史选取与中国时间轴可比较的节点，不是欧洲通史的全部；地图不绘制欧洲历史政权边界，欧洲史中的“中国纪年”是共享时间轴的参照，不是对欧洲的分期。郑和船队主要活动于东南亚、印度洋和东非，没有到达欧洲，因此本系统把它作为印度洋海上交通与中西关系背景保留，而不标成“郑和到欧洲”。</p>
    <p>欧洲史通史主要依据 Encyclopaedia Britannica 的《History of Europe》和吴于廑、齐世荣主编《世界史》；中西关系条目优先采用《后汉书》《新唐书》《明史》《清史稿》等正史和条约汇编，并辅以 UNESCO 丝绸之路、Britannica 对马可·波罗、利玛窦、澳门、马戛尔尼使团等专题的条目。具体条目均可在详情中查看书证和原书纪日；仍有异的年份保留“约”或说明，不补造日期。</p>
    <h3>世界史：欧洲以外的文明与全球网络</h3>
    <p>本版把世界史从“欧洲史”扩展为“欧洲史 + 欧洲以外世界史”。当前“世界史”范围共有 <b>${s.world.total}</b> 条事件，其中欧洲史 <b>${s.world.europe}</b> 条、欧洲以外世界史 <b>${s.world.nonEurope}</b> 条；两组的统计口径可以重叠。新增内容覆盖古埃及、两河流域、南亚、伊斯兰世界、非洲、美洲，以及成吉思汗、大西洋奴隶贸易、美国独立、海地革命、瓜分非洲、大萧条、国际联盟与联合国等跨区域节点。右栏“史事范围”的“世界史”是欧洲史与欧洲以外世界史的并集，“欧洲史”仍保留为单独的比较层；“中国史”的范围不纳入世界史条目。</p>
    <div class="stat-grid">
      ${statCard(s.world.total, '世界史范围事件')}
      ${statCard(s.world.nonEurope, '欧洲以外世界史')}
      ${statCard(s.world.europe, '欧洲史事件', true)}
      ${statCard(s.contacts.total, '中西关系事件', true)}
    </div>
    <div class="chart-block">
      <div class="chart-title">世界史事件类别</div>
      ${barChart(worldCatItems)}
    </div>
    <div class="chart-block">
      <div class="chart-title">欧洲以外世界史的区域分布（同一事件可属多个区域）</div>
      ${barChart(worldRegionItems)}
    </div>
    <p>世界史条目只取可编年的节点，不是各区域通史的完整叙述。埃及中王国、汉谟拉比法典、拉美西斯二世、吠陀时期、孔雀王朝、笈多王朝等古代年代多标“约”或时段，采用 Britannica 的通行分期；马里帝国、阿克苏姆、大津巴布韦、玛雅古典期、印加帝国等也以大致时段表示，因为其起讫与政治中心在学界仍有讨论。跨区域事件如大西洋奴隶贸易、列强瓜分非洲、大萧条等，只标注与全球史有关的节点，不以欧洲或单一国家视角替代区域史。</p>
    <p>书证方面，欧洲以外世界史优先采用 Encyclopaedia Britannica 的 Ancient Egypt、Mesopotamia、Hammurabi、India、Chandragupta、Ashoka、Gupta dynasty、Islamic world、Mongol empire、Delhi sultanate、Mali empire、Mūsā I of Mali、History of Ethiopia、Great Zimbabwe、Maya、Aztec、Tenochtitlán、Inca、Transatlantic slave trade、Mughal Empire、Battle of Plassey、American Revolution、Haitian Revolution、Wars of independence、Scramble for Africa、Great Depression、League of Nations 等专题；联合国成立采用联合国官方历史页面。中国史本轮补充则以《汉书》《旧唐书》《新唐书》《宋史》《金史》《元史》《明史》《清史稿》，以及《盐铁论》《梦溪笔谈》《洗冤集录》《本草纲目》《天工开物》为书证。</p>
    <h3>朝鲜半岛与中韩关系：作为第三个比较层</h3>
    <p>本轮把朝鲜半岛史与中韩关系作为独立比较层：当前可见 <b>${s.korea.total}</b> 条与朝鲜半岛相关的事件，其中半岛自身历史 <b>${s.korea.pure}</b> 条、带“中韩关系”标签的接触事件 <b>${s.korea.chinaKorea}</b> 条。右栏“朝鲜半岛”展示两者的并集，“中韩关系”只显示双边接触；“中国史”保留中国事件、与欧洲和朝鲜半岛有关的接触条目以及日本侵华战争。朝鲜半岛自身的王朝更迭（古朝鲜、三国、统一新罗与渤海、高丽、朝鲜王朝）与中韩之间的战争、册封、朝贡、使团和援助，是两条相互关联但不能互相替代的线索。</p>
    <div class="stat-grid">
      ${statCard(s.korea.total, '朝鲜半岛相关事件')}
      ${statCard(s.korea.pure, '半岛自身历史')}
      ${statCard(s.korea.chinaKorea, '中韩关系接触')}
    </div>
    <div class="chart-block">
      <div class="chart-title">朝鲜半岛相关事件类别</div>
      ${barChart(koreaCatItems)}
    </div>
    <div class="chart-block">
      <div class="chart-title">朝鲜半岛相关事件分期</div>
      ${barChart(koreaPeriodItems)}
    </div>
    <p>分期上，古朝鲜、三国（高句丽、百济、新罗）之后是统一新罗与渤海，继而高丽、朝鲜王朝、1910—1945年日本殖民统治、1945年三八线分治和1948年南北分别建国。中韩关系方面，汉设四郡、隋唐与高句丽/百济的战争、新罗与唐的同盟、高丽与蒙古（元）的关系、朝鲜与明/清的宗藩与战争、壬辰援朝、近代朝鲜独立运动和1950年中国人民志愿军入朝，分别属于不同性质的接触。壬辰战争和丙子之役等条目，既出现在中国史范围，也出现在朝鲜半岛/中韩关系范围。</p>
    <p>材料上，半岛早期历史采用《三国史记》《三国遗事》，高丽与朝鲜时代采用《高丽史》《朝鲜王朝实录》，并参用韩国国史编纂委员会的《우리역사넷》和大英百科 Korea 条目；中国一侧采用《史记》《汉书》《新唐书》《明史》《清史稿》等。高句丽、百济、新罗的传统建国年代（前37、前18、前57年）来自后世史书，早期史事带有传说色彩，图中标为“约”或加注说明；宫廷实录也带有王朝立场，不能简单当作现代民族国家叙事。</p>
    <p>朝鲜半岛作为“第三个比较层”仍有边界：主历史时间轴止于1949年，朝鲜战争（1950—1953）及此后的南北关系不在主时间轴显示，原始数据中保留有1950年“中国人民志愿军入朝作战”条目；地图不绘制朝鲜半岛的历史政权边界。古朝鲜传统纪年始于前2333年，早于本图前2070年的起点，因此本图只显示前2070年之后的部分。朝鲜战争时期的历史如果需要在时间轴上呈现，应另设时间范围，而不是悄悄突破现有主时间轴的终点。</p>
    <h3>日本史与日本侵略：中国与东南亚</h3>
    <p>本轮把日本自身历史与日本侵略史分开，又并列呈现：当前日本相关事件 <b>${s.japan.total}</b> 条，其中日本自身历史 <b>${s.japan.history}</b> 条、日本侵华 <b>${s.japan.china}</b> 条、日本侵略东南亚 <b>${s.japan.southeastAsia}</b> 条；后两组去重后共 <b>${s.japan.aggression}</b> 条（“慰安妇”制度等跨区域事件兼属两组）。右栏“日本”显示三组并集，“日本侵略”只显示日本侵华与侵略东南亚；“中国史”保留日本侵华条目以及中国抗日战争，但不把日本自身历史或仅在东南亚发生的条目算作中国史。日本对朝鲜半岛的殖民统治在“朝鲜半岛”层中另行呈现，不计入这里的“日本侵略”标签。</p>
    <div class="stat-grid">
      ${statCard(s.japan.total, '日本相关事件')}
      ${statCard(s.japan.history, '日本自身历史', true)}
      ${statCard(s.japan.china, '日本侵华', true)}
      ${statCard(s.japan.southeastAsia, '日本侵略东南亚', true)}
      ${statCard(s.japan.aggression, '侵略事件（去重）', true)}
    </div>
    <div class="chart-block">
      <div class="chart-title">日本侵华与东南亚侵略事件分期</div>
      ${barChart(japanPeriodItems)}
    </div>
    <p>日本自身历史的选点覆盖邪马台国、大化改新、奈良与平安、镰仓与室町幕府、战国、江户幕府、锁国、明治维新、二二六事件、珍珠港、战败投降、东京审判和1947年宪法。日本侵华部分在既有 41 条近代日本侵华事件之外，增加“日本侵华战争（1931—1945）”总览和“慰安妇”制度，连同既有条目形成 1874 年以来对台湾、中国东北、华北、华东、华南及中国沿海的侵略线索。东南亚侵略部分覆盖日军进驻法属印度支那、进攻泰国、马来亚、新加坡、菲律宾、荷属东印度和缅甸，以及肃清行动、巴丹死亡行军、泰缅铁路和“慰安妇”制度等暴行。</p>
    <p>本条目的重点书证按来源类型分工：联合国系统使用国际法委员会所收《远东国际军事法庭宪章》（1946）、UNESCO“南京大屠杀档案”和联合国消除对妇女歧视委员会对日本第九次定期报告的审议（2024）；中共中央党校使用《正确二战史观视野下的中国战区》（2025）和“弘扬伟大抗战精神”网络课程；历史机构网站使用帝国战争博物馆（IWM）、新加坡国家图书馆（NLB）、澳大利亚战争纪念馆（AWM）、荷兰战争、大屠杀与种族灭绝研究所（NIOD）和美国国家二战博物馆的公开页面。日本史通史主要依据 Britannica Japan 及《日本书纪》等，既有侵华条目继续使用中国正史、民国档案与《清史稿》等书证。</p>
    <p>日本史与日本侵略的范围仍有限：日本自身历史只取节点，不是日本通史全编；日本侵略中国、东南亚的条目重点在军事进攻、占领与暴行，未覆盖全部经济掠夺、移民、劳工和战后赔偿问题。主历史时间轴仍止于1949年，日本战后历史只到1947年宪法与1948年东京审判结束；1950年以后的经济高速增长、自卫队、日美同盟和战后赔偿等不在主时间轴显示。地图不绘制日本历史政权边界。日本殖民统治朝鲜半岛的条目归入“朝鲜半岛”层，不计入这里的“日本侵略”统计。日本侵华与东南亚侵略的许多日期、死亡人数和战时称谓存在史料争议，条目保留“约”、说明和不同来源，而不以单一数字给出虚假精确。</p>
    <h3>东南亚各国与中东南亚关系</h3>
    <p>本轮新增东南亚国家史与中东南亚关系事件 <b>39</b> 条；连同既有日本侵略东南亚 12 条和郑和 2 条，带“东南亚”标签的事件共 <b>${s.southeastAsia.total}</b> 条。其中“中国—东南亚”关系条目 <b>${s.southeastAsia.chinaRelations}</b> 条，“日本侵略东南亚”条目 <b>${s.southeastAsia.japanAggression}</b> 条；越南、老挝、泰国、柬埔寨、菲律宾、缅甸、马来西亚、新加坡、印度尼西亚、文莱、东帝汶 <b>${s.southeastAsia.countryCount}</b> 国均有记录。右栏“东南亚”显示全部东南亚标签事件，“东南亚关系”只显示中国与东南亚之间的使节、朝贡、战争、贸易、华人社会与殖民冲突条目。</p>
    <div class="stat-grid">
      ${statCard(s.southeastAsia.total, '东南亚相关事件')}
      ${statCard(s.southeastAsia.chinaRelations, '中国—东南亚关系', true)}
      ${statCard(s.southeastAsia.japanAggression, '日本侵略东南亚', true)}
      ${statCard(s.southeastAsia.countryCount, '覆盖国家', true)}
    </div>
    <div class="chart-block">
      <div class="chart-title">东南亚各国相关事件数（同一事件可兼属多国）</div>
      ${barChart(seaCountryItems)}
    </div>
    <p>越南部分覆盖北属时期、吴权击败南汉、元朝三次进攻安南、明朝设交趾布政使司、法属印度支那和1945年独立；老挝部分覆盖澜沧王国、1402年首次遣使明朝、法国保护国与1945年独立宣告；泰国部分覆盖素可泰、阿瑜陀耶、1371年遣使明朝、《鲍林条约》和1932年立宪革命；柬埔寨部分覆盖吴哥王朝、周达观《真腊风土记》和法国保护国。菲律宾、缅甸、马来西亚、印度尼西亚、文莱分别补入西班牙殖民与1603年马尼拉屠杀华人、蒲甘与元朝进攻、马六甲苏丹国与郑和、三佛齐与满者伯夷及1740年巴达维亚屠杀华人、1408年渤泥国王访问明朝等。新加坡与东帝汶以1819年莱佛士开埠、葡萄牙殖民和1942年日本占领等节点覆盖。</p>
    <p>“尤其与中国有关”的部分按中国与东南亚的接触类型展开：越南的郡县统治、元明战争与朝贡，老挝、泰国、柬埔寨的明朝/元朝使节，满剌加与渤泥的朝贡和郑和船队，菲律宾与印度尼西亚的华人社区和殖民暴力，缅甸的元朝战争，马来西亚的马六甲苏丹国与葡萄牙占领。在东南亚标签事件中，中国史范围纳入带“中国—东南亚”标签的接触事件，不把东南亚国家自身历史或仅在东南亚发生的日本占领条目算作中国史；同时具有“日本侵华”标签的跨区域条目仍按中国史处理。日本侵略东南亚条目虽在“东南亚”范围内，但仍由“日本侵略”范围单独统计。</p>
    <p>本层主要来源：11 个国家的 Britannica 国别条目，中国正史与《明史》《元史》《汉书》等对东南亚的记载，周达观《真腊风土记》，《学习时报》“古代历史上的中泰友好交往”，澳门记忆的1603年马尼拉屠杀华人条目，以及 Journal of Asian History 关于明朝与澜沧王国的研究；日本占领部分继续使用联合国、中共中央党校和历史机构网站来源。</p>
    <p>边界：东南亚国家史只取节点，不是各国通史全编，也没有东南亚历史政权边界；主时间轴仍止于1949年，柬埔寨完全独立（1953）、马来亚独立（1957）、新加坡独立（1965）、文莱独立（1984）、东帝汶独立（2002）等不在轴上，1945年老挝、越南独立宣告之后的法国重占与战争只作简述。国别标签可重叠，老挝、柬埔寨、泰国、缅甸等国的同一事件可能同时计入多国；日本占领条目也计入“东南亚”总数。中国—东南亚关系重点在使节、朝贡、战争、贸易、华人社会与殖民冲突，尚未逐项覆盖全部朝贡使团、商船、移民与文化交流；“朝贡”只是明朝文献的官方框架，不能替代东南亚当地视角。</p>
    <h3>人物轨迹多选与交集</h3>
    <p>人物模式已由单选改为多选：点击人物姓名会加入多人比较，当前人物保持深色，其他已选人物以各自颜色同时显示路线。地图为每个人物绘制完整路线（浅色虚线）和截至当前游标的已行路线（实线）；当前人物的当前站点有放大圆标与标签，其他人物的站点仍可点击切换当前人物。“仅显示当前人物”可回到单人比较，“查看所选行迹”会适配所有已选人物的整体范围。当前人物详情与下方行迹节点仍只展开当前人物，避免多人信息混在一起。</p>
    <p>“轨迹交集”把所选人物的站点两两比较：地点距离按球面距离计算，地点相距 100 公里以内才列入；同一对人物在相近坐标的重复组合会合并。时间差在 2 年以内标为“时空相近”，超过 2 年标为“同地异时”；面板列出前 8 条，地图最多显示 12 个交集圆标。交集只是根据人物站点坐标与日期做出的轨迹比对，不代表人物确曾见面、通信或交往；日期本身也受人物节点精度限制。当前人物库共 <b>${s.peopleTotal}</b> 位、<b>${s.stopsTotal}</b> 个节点。</p>
    <h3>显示延时与动画连贯</h3>
    <p>本版把“史料时间”和“显示时间”分开。已有明确结束时间的事件继续使用史料起止（<code>to</code>）；没有明确结束时间的点事件不补写 <code>to</code>，也不声称存在某一历史持续时间，而是由独立字段 <code>displayDelay</code> 设置展示窗口。当前可见的 <b>${s.displayDelayPoints}</b> 个点事件带有显示延时；其余 <b>${s.precision.range}</b> 个跨期条目直接采用史料起止。显示延时只影响地图圆标、右栏“本期”列表以及前后邻近事件在时间轴上的可见时段，目标是让自动巡游时不会每个事件只闪一下。</p>
    <p>显示延时按事件本身的日期精度（年、月、日）、类别和标题中的内容词推断：与战争、灾难、文化、经济、河道相关的内容通常保留更久；出生、去世、即位、签订、陷落等瞬时节点较短；“之战”“改革”“下西洋”等过程性内容较长。当前点事件的显示延时多落在年精度的1—4年、月精度的2—3个月、日精度的3—15日。这个数值由编辑规则生成，不能当作历史事件的持续时间，也不改变事件的系年、精度或“约”标记。</p>
    <p>逐条查看时，点事件详情会写出“显示延时”以及展示到哪一天；跨期条目没有这项，因为它的结束时间来自史料。显示延时字段只用于展示，不进入来源引用和史料考异；跨期事件的 <code>to</code> 与点事件的 <code>displayDelay</code> 在数据中保持区分。时间轴底部的事件密度仍按事件起始时间统计，地图和右栏则按显示窗口保留事件，二者口径不同，避免把展示延时误读成历史分期。</p>
    <h3>显示分析与取舍</h3>
    <p>下面说明这些数据如何落到地图与时间轴上。这里的取舍不是为了让画面显得“完整”，而是让读者能分辨显示的精度、层级与不确定性。</p>
    <div class="guide-grid">
      <div class="guide-block"><h4>标注的层级</h4><p>地图缩放级别低于 2.9 时只保留世界尺度的地理注记，城市、史事与政权注记暂时收起，避免把数千年的信息压成一团。达到 2.9 后逐级启用本地注记；3.2 以下只显示优先级 1 的城市，3.9 以下放开到优先级 2，3.9 以上全部显示。当前 14 座城中，优先级 1、2、3 分别为 ${D.cities.filter(c => c.priority === 1).length}、${D.cities.filter(c => c.priority === 2).length}、${D.cities.filter(c => c.priority === 3).length} 座。密集区对城市名做碰撞检测，并提供三种纵向偏移；放不下时宁可隐藏名称、保留圆点和悬浮提示，也不让文字互相覆盖。人物当前站点的长标签在贴近侧栏或屏幕边缘时会自动翻到圆点左侧，避免被面板裁切。</p></div>
      <div class="guide-block"><h4>时间窗与浏览粒度</h4><p>底部游标位置对应一个具体公历日，但“年 / 月 / 日”按钮只决定浏览和拖动精度。切换为“日”时自动把时间窗收到约 92 天，“月”收至约 1826 天（约五年），并以游标为中心；在更宽的全览状态中仍可查看从夏到1949年的全部时段。自动巡游连续推进日期，基础速度按当前时间窗和精度选择（放大后放慢），并可在工具栏的“速度”中选择 10x—0.1x 倍率（默认 1x），同时在画面上方浮出当前纪年；人物行迹则在两个站点之间缓动移动，到站后短暂停留，速度倍率同样适用于行迹巡礼。缩放、键盘移动和自动巡游都不会替史事补出它原本没有的月日。</p></div>
      <div class="guide-block"><h4>快照而非逐年边界</h4><p>地图始终显示“最近可用”的疆域快照，并在详情中写出它被沿用的时段；切换游标时不会在两张快照之间插值。前2070—前1046年没有政权疆域面，只保留代表性遗址点；1949 年 10 月以后（至1949年末）也只显示现代参考面，不冒充逐年历史边界。现代参考以虚线标出，仅作为今日位置对照，不作为任何一个历史年份的边界。</p></div>
      <div class="guide-block"><h4>图层之间的视觉先后</h4><p>底图、历史疆域、现代参考、地理注记、黄河、政权标签、人物路线、城市和史事各占独立图面层。底色降低饱和度，疆域用暖色半透明面而不遮住地理细节；本期史事只在地图上标出当前时段的事件（右栏另列前后邻近事件），避免常见的历史地图“满屏图钉”现象。</p></div>
      <div class="guide-block"><h4>小屏幕的取舍</h4><p>窗口宽度不超过 1180 像素时，右侧栏和左详情转为底部抽屉或浮层，地图操作移到画布上方；人物模式在小屏上隐藏未来站点、城市名与河道标签，只保留路线和当前站点，避免路线节点和标签在小地图上互相遮挡。详情卡片打开时会覆盖部分地图，这是为了让长文本和史料来源有足够阅读空间。</p></div>
      <div class="guide-block"><h4>局限与下一步</h4><p>目前的注记避让只做到城市名级别，尚未实现事件标签与地理注记的统一避让；地图也没有为屏幕阅读器提供逐点导航顺序。快速拖动时，详情面板以整块重绘为主，长文本滚动位置可能被重置。这些问题属于显示层，后续版本会优先处理，而不以增加预测数据来掩盖它们。</p></div>
    </div>
    <h3>已知缺口与“待补充”清单</h3>
    <p>下面这些位置在本版本中<b>有意留白</b>。它们不是被忽略，而是目前没有达到“可核对来源”门槛的数据；后续版本应优先补齐，不以推测替代。</p>
    <div class="gap-list">${gapsHtml}</div>
    <h3>原始数据与复现</h3>
    <p>页面是纯静态的 HTML / CSS / JavaScript，无构建步骤。数据以 UTF-8 JSON 与 GeoJSON 保存，可以直接查看、比对和下载；要在本地重新打开，只需在项目目录启动一个静态 HTTP 服务（例如 <code>python3 -m http.server</code>），不要用 file:// 直接打开。</p>
    <div class="data-links">${links}</div>
    <div class="credit-block"><b>引用与许可：</b>${esc(D.method.attribution)}<br><br><b>引用建议：</b>山河纪年项目：《山河纪年 · 中国与世界历史时空图谱》，数据版本 ${esc(D.method.version)}（${esc(D.method.updated)}）。引用具体史实时，请优先引用条目详情中列出的原始来源。</div>
    ${upstreamNoticeHtml()}`;
}

function renderMethod() {
  const body = $('#methodBody');
  if (!body) return;
  const tab = state.methodTab;
  if (tab === 'sources') body.innerHTML = buildSourcesHtml();
  else if (tab === 'coverage') body.innerHTML = buildCoverageHtml();
  else body.innerHTML = buildGuideHtml();
  $$('.method-tab').forEach(btn => {
    const active = btn.dataset.methodTab === tab;
    btn.classList.toggle('is-active', active);
    btn.setAttribute('aria-selected', active ? 'true' : 'false');
  });
  body.scrollTop = 0;
}

function openMethod(tab = 'guide') {
  state.methodTab = ['guide', 'sources', 'coverage'].includes(tab) ? tab : 'guide';
  refs.methodFocus = document.activeElement;
  const backdrop = $('#methodBackdrop');
  if (!backdrop) return;
  renderMethod();
  backdrop.hidden = false;
  requestAnimationFrame(() => {
    const close = $('#methodClose');
    if (close) close.focus();
  });
}

function closeMethod() {
  const backdrop = $('#methodBackdrop');
  if (!backdrop || backdrop.hidden) return;
  backdrop.hidden = true;
  if (refs.methodFocus && refs.methodFocus.focus) refs.methodFocus.focus();
  refs.methodFocus = null;
}

/* ============================================================
   UI event binding
   ============================================================ */
function onInfoClick(e) {
  const actionEl = e.target.closest('[data-action]');
  if (!actionEl) return;
  const action = actionEl.dataset.action;
  if (action === 'back') { clearSelections(); return; }
  if (action === 'close-info') {
    if (state.mode === 'macro') clearSelections();
    else { state.mobileInfoOpen = false; scheduleUpdate(); }
    return;
  }
  if (action === 'river-phase') {
    selectRiverPhase(actionEl.dataset.phaseId);
  }
}

function setHistoryScope(scope) {
  if (!HISTORY_SCOPE_LABELS[scope] || state.historyScope === scope) return;
  if (state.playing) stopPlayback();
  state.historyScope = scope;
  state.selectedEventId = null;
  state.selectedCityId = null;
  state.selectedRiverId = null;
  state.mobileInfoOpen = false;
  refs.lastEventKey = null;
  if (refs.ruler) drawTimeline();
  scheduleUpdate();
}

function onPanelClick(e) {
  const scopeBtn = e.target.closest('[data-history-scope]');
  if (scopeBtn) { setHistoryScope(scopeBtn.dataset.historyScope); return; }
  const eventBtn = e.target.closest('[data-event-id]');
  if (eventBtn) { selectEvent(eventBtn.dataset.eventId, { fly: true }); return; }
  const intersectionBtn = e.target.closest('[data-bio-intersection]');
  if (intersectionBtn) { focusBioIntersection(intersectionBtn.dataset.interPerson, Number(intersectionBtn.dataset.interStop), Number(intersectionBtn.dataset.interLat), Number(intersectionBtn.dataset.interLon)); return; }
  const soloBtn = e.target.closest('[data-action="bio-solo"]');
  if (soloBtn) { soloCurrentPerson(); return; }
  const stopBtn = e.target.closest('[data-stop-index]');
  if (stopBtn) { if (state.playing) stopPlayback(); selectStop(Number(stopBtn.dataset.stopIndex), { fly: true }); return; }
  const personBtn = e.target.closest('[data-person-id]');
  if (personBtn) { setPerson(personBtn.dataset.personId); return; }
  const bioPlay = e.target.closest('[data-action="bio-play"]');
  if (bioPlay) { togglePlayback(); return; }
  const fitRoute = e.target.closest('[data-action="fit-route"]');
  if (fitRoute) { if (state.playing) stopPlayback(); fitPersonRoutes(selectedPersons(), true); return; }
  const nav = e.target.closest('[data-bio-nav]');
  if (nav) { stepStop(nav.dataset.bioNav === 'next' ? 1 : -1); }
}

function onDocumentClick(e) {
  const pop = $('#layersPopover');
  if (pop && !pop.hidden) {
    const insidePopover = !!e.target.closest('#layersPopover');
    const layerTrigger = !!e.target.closest('#btnLayers, [data-mobile-action="layers"]');
    if (!insidePopover && !layerTrigger) closeLayerPopover();
  }
  const methodBtn = e.target.closest('[data-open-method]');
  if (methodBtn) openMethod(methodBtn.dataset.openMethod || 'guide');
}

function initDomRefs() {
  refs.stage = $('#stage');
  refs.infoCard = $('#infoCard');
  refs.rightPanel = $('#rightPanel');
  refs.panelContent = $('#panelContent');
  refs.loading = $('#loadingScreen');
  refs.timeFloat = $('#timeFloat');
  refs.timeFloatKicker = $('#timeFloatKicker');
  refs.timeFloatDate = $('#timeFloatDate');
  refs.timeFloatSub = $('#timeFloatSub');
  refs.timeFloatProgress = $('#timeFloatProgress');
}

function bindUI() {
  $$('.mode-tab').forEach(btn => btn.addEventListener('click', () => setMode(btn.dataset.mode)));
  $('#btnZoomIn').addEventListener('click', () => { if (map) map.zoomIn(0.75); });
  $('#btnZoomOut').addEventListener('click', () => { if (map) map.zoomOut(0.75); });
  $('#btnWorld').addEventListener('click', () => { if (state.playing) stopPlayback(); fitWorld(true); });
  $('#btnChina').addEventListener('click', () => { if (state.playing) stopPlayback(); fitChina(true); });
  $('#btnLayers').addEventListener('click', e => { e.stopPropagation(); toggleLayerPopover(); });
  $('#layersClose').addEventListener('click', closeLayerPopover);
  $('#btnMethod').addEventListener('click', () => openMethod('guide'));
  $('#methodClose').addEventListener('click', closeMethod);
  $('#methodBackdrop').addEventListener('click', e => { if (e.target === e.currentTarget) closeMethod(); });
  $$('.method-tab').forEach(btn => btn.addEventListener('click', () => { state.methodTab = btn.dataset.methodTab; renderMethod(); }));
  $$('.precision button').forEach(btn => btn.addEventListener('click', () => setPrecision(btn.dataset.precision)));
  $('#btnPlay').addEventListener('click', togglePlayback);
  const playSpeed = $('#playSpeed');
  if (playSpeed) playSpeed.addEventListener('change', () => setPlaybackSpeed(playSpeed.value));
  $('#layersPopover').addEventListener('change', e => {
    if (e.target && e.target.matches('[data-layer]')) setLayer(e.target.dataset.layer, e.target.checked);
  });
  $('.map-actions-mobile').addEventListener('click', e => {
    const btn = e.target.closest('[data-mobile-action]');
    if (!btn) return;
    const action = btn.dataset.mobileAction;
    if (action === 'zoom-in') { e.stopPropagation(); if (map) map.zoomIn(0.75); }
    else if (action === 'zoom-out') { e.stopPropagation(); if (map) map.zoomOut(0.75); }
    else if (action === 'world') { e.stopPropagation(); if (state.playing) stopPlayback(); fitWorld(true); }
    else if (action === 'china') { e.stopPropagation(); if (state.playing) stopPlayback(); fitChina(true); }
    else if (action === 'layers') { e.stopPropagation(); toggleLayerPopover(); }
  });
  refs.infoCard.addEventListener('click', onInfoClick);
  refs.panelContent.addEventListener('click', onPanelClick);
  document.addEventListener('click', onDocumentClick);
  document.addEventListener('keydown', onGlobalKeyDown);
}

function revealLoading() {
  if (!refs.loading) return;
  refs.loading.classList.add('is-done');
  const el = refs.loading;
  setTimeout(() => { if (el && el.parentNode) el.parentNode.removeChild(el); }, 900);
}

/* ============================================================
   Boot
   ============================================================ */
function prepareInitialViewAndFocus() {
  if (!map) return;
  if (!state.skipIntro && !isMobile() && !prefersReduced()) {
    map.setView([25, 105], 2.2, { animate: false });
    revealLoading();
    setTimeout(() => fitChina(true), 750);
    return;
  }
  if (state.mode === 'bio') fitPersonRoutes(selectedPersons(), false);
  else if (state.initialWorldView) fitWorld(false);
  else fitChina(false);
  requestAnimationFrame(() => revealLoading());
}

async function boot() {
  initDomRefs();
  loadLayerPrefs();
  const raw = await loadRaw();
  prepareData(raw);
  setInitialState(raw);
  initMap();
  initTimeline();
  bindUI();
  ready = true;
  const initialQuery = new URLSearchParams(window.location.search);
  if (initialQuery.get('precision') && (state.precision === 'day' || state.precision === 'month')) {
    applyPrecisionZoom(state.precision);
    ensureCursorVisible();
  }
  document.body.classList.toggle('mode-bio', state.mode === 'bio');
  updateModeTabs();
  updateAll();
  drawTimeline();
  prepareInitialViewAndFocus();
  window.__SHANHE__ = { state, D, C, refs, map, selectEvent, selectStop, setMode, setPrecision, setCursor, setTimelineView, updateAll, setPerson, selectedPersons, fitPersonRoutes, selectCity, selectRiverPhase, clearSelections, fitChina, fitWorld };
}

boot().catch(err => {
  console.error(err);
  const loading = document.getElementById('loadingScreen');
  if (loading) {
    const sub = loading.querySelector('#loadingSub');
    if (sub) sub.textContent = `数据加载失败：${err.message || err}。请通过本地 HTTP 服务打开本页。`;
    const bar = loading.querySelector('.loading-bar');
    if (bar) bar.style.display = 'none';
  }
});

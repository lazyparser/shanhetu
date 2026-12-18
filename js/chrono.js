// Historical date utilities for 山河纪年.
// Internally years use astronomical numbering (1 BCE = 0, 2 BCE = -1) so that
// day arithmetic is continuous. Public API converts to/from historical years
// (1 BCE = -1, 2 BCE = -2; there is no year zero in display).

const EPOCH_SHIFT = 719468;

export function isLeapAstro(y) {
  return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
}

export function daysInMonthAstro(y, m) {
  if (m === 2) return isLeapAstro(y) ? 29 : 28;
  return [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
}

// Howard Hinnant's civil-date algorithms, valid for proleptic Gregorian dates.
export function daysFromCivil(y, m, d) {
  const yy = y - (m <= 2 ? 1 : 0);
  const era = Math.floor(yy / 400);
  const yoe = yy - era * 400;
  const doy = Math.floor((153 * (m + (m > 2 ? -3 : 9)) + 2) / 5) + d - 1;
  const doe = yoe * 365 + Math.floor(yoe / 4) - Math.floor(yoe / 100) + doy;
  return era * 146097 + doe - EPOCH_SHIFT;
}

export function civilFromDays(z) {
  z += EPOCH_SHIFT;
  const era = Math.floor(z / 146097);
  const doe = z - era * 146097;
  const yoe = Math.floor((doe - Math.floor(doe / 1460) + Math.floor(doe / 36524) - Math.floor(doe / 146096)) / 365);
  const y = yoe + era * 400;
  const doy = doe - (365 * yoe + Math.floor(yoe / 4) - Math.floor(yoe / 100));
  const mp = Math.floor((5 * doy + 2) / 153);
  const d = doy - Math.floor((153 * mp + 2) / 5) + 1;
  const m = mp + (mp < 10 ? 3 : -9);
  return { y: y + (m <= 2 ? 1 : 0), m, d };
}

export function astroFromHist(hy) { return hy < 0 ? hy + 1 : hy; }
export function histFromAstro(ay) { return ay <= 0 ? ay - 1 : ay; }

// Convert a historical date {y, m, d} (m/d may be null/undefined) to a day number.
// missing='start' takes the earliest day consistent with the known precision;
// missing='end' takes the latest.
export function dayFromParts(p, missing = 'start') {
  const ay = astroFromHist(p.y);
  const m = p.m == null ? (missing === 'end' ? 12 : 1) : p.m;
  let d;
  if (p.d != null) d = p.d;
  else if (missing === 'end') d = daysInMonthAstro(ay, m);
  else d = 1;
  return daysFromCivil(ay, m, d);
}

export function partsFromDay(day) {
  const c = civilFromDays(day);
  return { y: histFromAstro(c.y), m: c.m, d: c.d };
}

export function astroPartsFromDay(day) {
  return civilFromDays(day);
}

export function formatYear(y, approx = false) {
  return `${approx ? '约' : ''}${y < 0 ? '公元前' : '公元'}${Math.abs(y)}年`;
}

export function yearTickLabel(y) {
  return y < 0 ? `前${Math.abs(y)}` : String(y);
}

export function formatDateParts(p, precision = 'year', approx = false) {
  let s = formatYear(p.y, approx);
  if (precision === 'month' && p.m != null) s += `${p.m}月`;
  if (precision === 'day' && p.m != null) s += `${p.m}月${p.d != null ? p.d + '日' : ''}`;
  return s;
}

export function addCalendarDelay(day, delay = {}) {
  const p = partsFromDay(day);
  let y = p.y + (delay.y || 0);
  let m = p.m + (delay.m || 0);
  while (m > 12) { m -= 12; y += 1; }
  while (m < 1) { m += 12; y -= 1; }
  const ay = astroFromHist(y);
  const d = Math.min(p.d, daysInMonthAstro(ay, m));
  return daysFromCivil(ay, m, d) + (delay.d || 0);
}

export function formatDelay(delay = {}) {
  const parts = [];
  if (delay.y) parts.push(`${delay.y}年`);
  if (delay.m) parts.push(`${delay.m}个月`);
  if (delay.d) parts.push(`${delay.d}日`);
  return parts.length ? parts.join('') : '0日';
}

export function formatRange(from, to, approx = false) {
  const startPrecision = from.d != null ? 'day' : (from.m != null ? 'month' : 'year');
  const endPrecision = to.d != null ? 'day' : (to.m != null ? 'month' : 'year');
  return `${formatDateParts(from, startPrecision, approx)}—${formatDateParts(to, endPrecision, approx)}`;
}

export function unitWindow(day, precision) {
  const c = civilFromDays(day);
  if (precision === 'year') {
    return { start: daysFromCivil(c.y, 1, 1), end: daysFromCivil(c.y, 12, 31) };
  }
  if (precision === 'month') {
    return { start: daysFromCivil(c.y, c.m, 1), end: daysFromCivil(c.y, c.m, daysInMonthAstro(c.y, c.m)) };
  }
  return { start: day, end: day };
}

export function snapToPrecision(day, precision) {
  return unitWindow(day, precision).start;
}

export function stepDay(day, precision, delta) {
  const c = civilFromDays(day);
  if (precision === 'year') return daysFromCivil(c.y + delta, 1, 1);
  if (precision === 'month') {
    const total = c.y * 12 + (c.m - 1) + delta;
    const ny = Math.floor(total / 12);
    const nm = total - ny * 12 + 1;
    return daysFromCivil(ny, nm, 1);
  }
  return day + delta;
}

export function cursorReadout(day, precision) {
  const p = partsFromDay(day);
  let rest = '年';
  if (precision === 'month') rest = `年 ${p.m}月`;
  else if (precision === 'day') rest = `年 ${p.m}月 ${p.d}日`;
  return { era: p.y < 0 ? '公元前' : '公元', year: String(Math.abs(p.y)), rest };
}

export const TIMELINE_START = { y: -2070, m: 1, d: 1 };
export const TIMELINE_END = { y: 1949, m: 12, d: 31 };
export const TIMELINE_START_DAY = dayFromParts(TIMELINE_START);
export const TIMELINE_END_DAY = dayFromParts(TIMELINE_END);
// Biography mode continues to the end of Deng Xiaoping's life so that the
// full itineraries of people born before 1949 can be followed. The main,
// historical event timeline still ends at 1949.
export const BIO_TIMELINE_END = { y: 1997, m: 2, d: 19 };
export const BIO_TIMELINE_END_DAY = dayFromParts(BIO_TIMELINE_END);

// Resolution day of a stop/event at a given browsing precision.
export function resolutionDay(parts, precision) {
  if (precision === 'year') return dayFromParts({ y: parts.y, m: 1, d: 1 });
  if (precision === 'month') return dayFromParts({ y: parts.y, m: parts.m ?? 1, d: 1 });
  return dayFromParts(parts);
}

export function nativePrecision(startParts) {
  if (startParts.d != null) return 'day';
  if (startParts.m != null) return 'month';
  return 'year';
}

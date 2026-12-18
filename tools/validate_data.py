#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate the JSON data shipped with 山河纪年.

This is a structural and provenance check, not a fact-check of the underlying
history. Run from any directory:

    python3 tools/validate_data.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
ERRORS = []


def load(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return json.load(f)


def err(message):
    ERRORS.append(message)


def source_ids():
    sources = load('sources.json')
    ids = set()
    for s in sources:
        sid = s.get('id')
        if not sid:
            err('source without id')
            continue
        if sid in ids:
            err(f'duplicate source id: {sid}')
        ids.add(sid)
        if not s.get('title') or not s.get('citation'):
            err(f'source missing title/citation: {sid}')
        if not s.get('kind'):
            err(f'source missing kind: {sid}')
    return sources, ids


def check_refs(owner, refs, ids):
    if not refs:
        err(f'{owner}: no sources')
        return
    for ref in refs:
        if ref.get('id') not in ids:
            err(f'{owner}: unknown source id {ref.get("id")!r}')


def check_coords(owner, lon, lat):
    if not isinstance(lon, (int, float)) or not isinstance(lat, (int, float)):
        err(f'{owner}: missing/non-numeric coordinates')
    elif not (-180 <= lon <= 180 and -90 <= lat <= 90):
        err(f'{owner}: coordinates out of range ({lon}, {lat})')


def ymd(year, month=None, day=None):
    return (year, month or 0, day or 0)


def main():
    sources, ids = source_ids()

    # ---- events ----
    events = load('events.json')['events']
    seen = set()
    categories = {'war', 'politics', 'culture', 'economy', 'river', 'science', 'city', 'disaster'}
    for ev in events:
        eid = ev.get('id')
        if not eid:
            err('event without id')
            continue
        if eid in seen:
            err(f'duplicate event id: {eid}')
        seen.add(eid)
        start = ev.get('from') or {}
        y = start.get('y')
        if not isinstance(y, int) or y == 0 or not (-5000 <= y <= 2025):
            err(f'event {eid}: year out of range/no year zero: {y!r}')
        if ev.get('precision') not in ('day', 'month', 'year', 'range'):
            err(f'event {eid}: bad precision')
        if ev.get('precision') == 'day' and (start.get('m') is None or start.get('d') is None):
            err(f'event {eid}: day precision without month/day')
        if ev.get('precision') == 'month' and start.get('m') is None:
            err(f'event {eid}: month precision without month')
        end = ev.get('to')
        if ev.get('precision') == 'range' and not end:
            err(f'event {eid}: range without end')
        if end:
            if ymd(end.get('y'), end.get('m'), end.get('d')) < ymd(y, start.get('m'), start.get('d')):
                err(f'event {eid}: end before start')
        delay = ev.get('displayDelay')
        if end:
            if delay not in (None,):
                err(f'event {eid}: range event should not carry displayDelay')
        else:
            if not isinstance(delay, dict):
                err(f'event {eid}: point event missing displayDelay')
            else:
                units = {k: v for k, v in delay.items() if isinstance(v, int) and v > 0}
                if len(units) != 1:
                    err(f'event {eid}: displayDelay must have exactly one positive unit: {delay!r}')
                else:
                    unit = next(iter(units))
                    expected = {'year': 'y', 'month': 'm', 'day': 'd'}.get(ev.get('precision'))
                    if unit != expected:
                        err(f'event {eid}: displayDelay unit {unit!r} does not match precision {ev.get("precision")!r}')
                    if any(k not in ('y', 'm', 'd', 'unit') for k in delay):
                        err(f'event {eid}: unexpected displayDelay field: {delay!r}')
        if ev.get('category') not in categories:
            err(f'event {eid}: bad category {ev.get("category")!r}')
        if ev.get('originalDate') is not None and not isinstance(ev['originalDate'], str):
            err(f'event {eid}: originalDate must be a string')
        if ev.get('historiography') is not None and not isinstance(ev['historiography'], str):
            err(f'event {eid}: historiography must be a string')
        place = ev.get('place') or {}
        if not place.get('name'):
            err(f'event {eid}: missing place name')
        check_coords(f'event {eid}', place.get('lon'), place.get('lat'))
        check_refs(f'event {eid}', ev.get('sources'), ids)

    # ---- people ----
    people = load('people.json')['people']
    person_seen = set()
    stop_seen = set()
    for person in people:
        pid = person.get('id')
        if not pid or pid in person_seen:
            err(f'person id missing/duplicate: {pid!r}')
        person_seen.add(pid)
        check_refs(f'person {pid}', person.get('sources'), ids)
        previous = None
        for stop in person.get('stops') or []:
            sid = stop.get('id')
            if not sid or sid in stop_seen:
                err(f'stop id missing/duplicate: {sid!r}')
            stop_seen.add(sid)
            precision = stop.get('precision')
            if precision not in ('day', 'month', 'year'):
                err(f'stop {sid}: bad precision')
            if precision == 'day' and (stop.get('m') is None or stop.get('d') is None):
                err(f'stop {sid}: day precision without month/day')
            if precision == 'month' and stop.get('m') is None:
                err(f'stop {sid}: month precision without month')
            key = ymd(stop.get('y'), stop.get('m'), stop.get('d'))
            if previous is not None and key < previous:
                err(f'stop {sid}: out of chronological order')
            previous = key
            check_coords(f'stop {sid}', stop.get('lon'), stop.get('lat'))
            check_refs(f'stop {sid}', stop.get('sources'), ids)
        for work in person.get('works') or []:
            if work.get('source') and work['source'] not in ids:
                err(f'person {pid}: work source unknown {work["source"]!r}')

    # ---- cities ----
    cities = load('cities.json')['cities']
    city_seen = set()
    for city in cities:
        cid = city.get('id')
        if not cid or cid in city_seen:
            err(f'city id missing/duplicate: {cid!r}')
        city_seen.add(cid)
        check_coords(f'city {cid}', *city.get('coords', [None, None]))
        check_refs(f'city {cid}', city.get('sources'), ids)
        if not city.get('records'):
            err(f'city {cid}: no name records')
        previous = None
        for record in city.get('records') or []:
            if not record.get('name'):
                err(f'city {cid}: record missing name')
            if previous and record['from'] < previous['from']:
                err(f'city {cid}: records out of order at {record["name"]}')
            if previous and previous.get('to') is not None and record['from'] < previous['to']:
                err(f'city {cid}: overlapping record {record["name"]} ({record["from"]} < {previous["to"]})')
            if record.get('to') is not None and record['to'] < record['from']:
                err(f'city {cid}: record end before start at {record["name"]}')
            previous = record
            check_refs(f'city {cid}/{record.get("name")}', record.get('sources'), ids)

    # ---- rivers ----
    rivers = load('rivers.json')['phases']
    river_ids = set()
    for phase in rivers:
        rid = phase.get('id')
        if not rid or rid in river_ids:
            err(f'river phase id missing/duplicate: {rid!r}')
        river_ids.add(rid)
        if not phase.get('lines'):
            err(f'river {rid}: no lines')
        for line in phase.get('lines') or []:
            if len(line) < 2:
                err(f'river {rid}: a line has fewer than 2 points')
        if phase.get('labelAt') is not None:
            check_coords(f'river {rid} label', *phase['labelAt'])

    # ---- snapshots ----
    snapshots = load('territories.json')['snapshots']
    previous_start = None
    snap_ids = set()
    for snap in snapshots:
        sid = snap.get('id')
        if not sid or sid in snap_ids:
            err(f'snapshot id missing/duplicate: {sid!r}')
        snap_ids.add(sid)
        start = snap.get('start')
        if previous_start is not None and start < previous_start:
            err(f'snapshot {sid}: snapshots out of order')
        previous_start = start
        if not isinstance(start, int) or start == 0:
            err(f'snapshot {sid}: bad start year')
        if not snap.get('caption'):
            err(f'snapshot {sid}: missing caption')
        features = (snap.get('features') or {}).get('features') or []
        if not features:
            err(f'snapshot {sid}: no features')
        for feature in features:
            props = feature.get('properties') or {}
            if not props.get('title'):
                err(f'snapshot {sid}: feature missing title')

    # ---- eras ----
    eras = load('dynasties.json')['eras']
    era_ids = set()
    last_from = None
    for era in eras:
        eid = era.get('id')
        if not eid or eid in era_ids:
            err(f'era id missing/duplicate: {eid!r}')
        era_ids.add(eid)
        start = era.get('from') or {}
        if last_from is not None and ymd(start.get('y'), start.get('m'), start.get('d')) < last_from:
            err(f'era {eid}: eras out of order')
        last_from = ymd(start.get('y'), start.get('m'), start.get('d'))
        end = era.get('to') or {}
        if ymd(end.get('y'), end.get('m'), end.get('d')) < last_from:
            err(f'era {eid}: end before start')
        check_refs(f'era {eid}', era.get('sources'), ids)

    # ---- method ----
    method = load('method.json')
    for key in ('version', 'updated', 'title', 'principles', 'limits', 'gaps', 'attribution', 'intro'):
        if key not in method:
            err(f'method.json missing {key}')

    # ---- summary ----
    counts = {
        'events': len(events),
        'snapshots': len(snapshots),
        'eras': len(eras),
        'cities': len(cities),
        'city_records': sum(len(c.get('records') or []) for c in cities),
        'people': len(people),
        'stops': sum(len(p.get('stops') or []) for p in people),
        'works': sum(len(p.get('works') or []) for p in people),
        'rivers': len(rivers),
        'sources': len(sources),
        'events_with_original_date': sum(1 for e in events if e.get('originalDate')),
        'events_with_historiography': sum(1 for e in events if e.get('historiography')),
        'events_with_display_delay': sum(1 for e in events if e.get('displayDelay')),
    }
    print('山河纪年 · 数据校验')
    print(json.dumps(counts, ensure_ascii=False, indent=2))
    if ERRORS:
        print(f'\n{len(ERRORS)} error(s):')
        for message in ERRORS[:80]:
            print(' - ' + message)
        return 1
    print('OK - no structural / source-reference errors.')
    return 0


if __name__ == '__main__':
    sys.exit(main())

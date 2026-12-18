#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assign editorial display delays to point events.

This module does NOT infer historical event duration. Events with an explicit
source end keep that end. Point events receive a separate display-only window
so that timeline playback can keep their markers visible long enough to read.
"""

import math

# Base display windows, expressed in the event's own date precision.
BASE_DAYS = {'day': 4, 'month': 1, 'year': 1}
CAPS = {'day': 30, 'month': 6, 'year': 8}

# Longer-lived content categories get more display time. These are editorial
# presentation settings, not historical duration estimates.
CATEGORY_FACTOR = {
    'war': 2.0,
    'politics': 1.25,
    'culture': 2.0,
    'economy': 2.25,
    'river': 2.5,
    'science': 2.0,
    'city': 1.5,
    'disaster': 2.5,
}

MOMENT_KEYWORDS = (
    '生于', '出生', '去世', '逝世', '病逝', '被杀', '自缢', '阵亡', '就义',
    '即位', '称帝', '登基', '退位', '禅位', '投降', '陷落', '攻入', '灭亡',
    '结束', '签订', '到达', '抵达', '访问', '返回', '被俘', '攻占',
)
PROCESS_KEYWORDS = (
    '下西洋', '出使', '改革', '变法', '起义', '之乱', '之战', '之役', '战争',
    '统治', '占领', '运动', '交流', '贸易', '和议', '之盟', '条约', '迁都', '设立',
    '建立', '修筑', '开凿', '殖民', '独立', '革命', '爆发', '复兴', '中兴',
    '维新', '远征', '扩张', '传入', '传播', '编纂', '编成', '营建', '经营',
    '航行', '远航', '开放', '通商', '屠杀', '惨案', '事变', '危机', '起义',
)


def unit_delay(raw, precision):
    value = max(1, math.ceil(raw))
    value = min(CAPS[precision], value)
    if precision == 'day':
        return {'y': 0, 'm': 0, 'd': value}
    if precision == 'month':
        return {'y': 0, 'm': value, 'd': 0}
    return {'y': value, 'm': 0, 'd': 0}


def display_delay_for(event):
    """Return a display-only delay for a point event, or None for a range."""
    if event.get('to') is not None:
        return None
    precision = event.get('precision')
    if precision not in BASE_DAYS:
        use_precision = 'year'
    else:
        use_precision = precision
    title = event.get('title') or ''
    factor = BASE_DAYS[use_precision] * CATEGORY_FACTOR.get(event.get('category'), 1.25)
    if event.get('featured'):
        factor *= 1.5
    if any(k in title for k in MOMENT_KEYWORDS):
        factor *= 0.6
    elif any(k in title for k in PROCESS_KEYWORDS):
        factor *= 1.25
    return unit_delay(factor, use_precision)


def apply_display_delays(events):
    for event in events:
        # Preserve any explicit editorial override, but range events must not
        # masquerade as point events with a display delay.
        if event.get('to') is not None:
            event['displayDelay'] = None
        elif not event.get('displayDelay'):
            event['displayDelay'] = display_delay_for(event)
    return events

"""12.FURNITURE 도면 세트: 가구(FU) / 디스플레이·키오스크(KS·DP) 분리.
usage: python3 make_set.py 가구배치.json set.html [logo.png]
"""
import json, sys, re, collections, os
sys.path.insert(0, sys.path[0])
from draw_common import *
import draw_common
from draw_plans import Plan
from draw_details import DETAILS, detail_sheet
from types2 import T as TYPES, parse, PRODUCT
from ready import ready_pages
import math

SRC, OUT = sys.argv[1], sys.argv[2]
if len(sys.argv) > 3 and os.path.exists(sys.argv[3]):
    draw_common.set_logo(sys.argv[3])
if len(sys.argv) > 4 and os.path.exists(sys.argv[4]):
    draw_common.set_dlogo(sys.argv[4])
d = json.load(open(SRC, encoding='utf-8'))
plan = next(o for o in d['options'] if o['name'] == 'C안_가구배치')['plan']
P = Plan(plan)

# ── JSON 집계: 종류별 수량·치수·존 ──
cnt = collections.Counter(); sizes = collections.defaultdict(collections.Counter); zones = collections.defaultdict(list)
for e in plan['entities']:
    if e['type'] != 'furniture':
        continue
    p = parse(e['name'])
    if not p or p[1] not in TYPES:
        continue
    z, k, _ = p
    cnt[k] += 1
    w, dd = sorted((round(e['w']), round(e['d'])), reverse=True)
    sizes[k][(w, dd, round(e.get('h') or 0))] += 1
    if z not in zones[k]:
        zones[k].append(z)
party_tables = sum(len(r.get('officeSeats') or []) for r in plan['entities'] if r['type'] == 'room' and r.get('name') == 'OFFICE DESK')

def size_s(k):
    if not sizes[k]:
        return '-'
    items = sizes[k].most_common()
    s = ' / '.join(f'{fmt(w)} × {fmt(dd)} × H{fmt(h)}' for (w, dd, h), _ in items[:2])
    return s + (f' 외 {len(items) - 2}종' if len(items) > 2 else '')

ROWS = []   # 일람표 행: 부모 종류만, 하위(의자·스툴)는 수량에 합산
for k, t in TYPES.items():
    if t['parent'] or t['code'].startswith('9'):
        continue
    subs = [s for s, u in TYPES.items() if u['parent'] == k]
    q = cnt[k]
    qs = '미정' if q == 0 else str(q)
    for s in subs:
        if cnt[s]:
            qs += f' (+{TYPES[s]["ko"].split()[-1]} {cnt[s]})'
    loc = ', '.join(sorted(zones[k])) if zones[k] else '위치 미정'
    ROWS.append(dict(k=k, t=t, qty=qs, loc=loc, size=size_s(k)))
ROWS.append(dict(k='_403', t=dict(cat='FU', code='403', ko='파티룸 식음 테이블', en='PARTY ROOM TABLE', src='기성',
                                   fin='화이트', note='C안 OFFICE DESK 템플릿 (테이블 700×1,600)', ref='PDF 4-3'),
                 qty=str(party_tables), loc='파티룸1~4', size='700 × 1,600 (템플릿)'))
ROWS.sort(key=lambda r: (r['t']['cat'] != 'FU', int(r['t']['code'])))

det_codes = {(c, code) for c, code, _ in DETAILS}
READY = [k for k in PRODUCT if cnt[k] > 0]
READY.sort(key=lambda k: (int(TYPES[k]['code']), TYPES[k]['parent'] is not None))
ready_sheet = {k: f'FU-R{i // 8 + 1:02d}' for i, k in enumerate(READY)}
fu_rows = [r for r in ROWS if r['t']['cat'] == 'FU']
dk_rows = [r for r in ROWS if r['t']['cat'] in ('KS', 'DP')]
n_fu = 2 + 4 + sum(1 for c, _, _ in DETAILS if c == 'FU') + math.ceil(len(READY) / 8)
n_dk = 2 + sum(1 for c, _, _ in DETAILS if c != 'FU')
pages = []

LEG_FU = [('new', '가구 (FU 태그)'), ('old', '디스플레이·키오스크 / C안 템플릿'), ('tag', '태그 = 분류 | 코드'), '이름 규칙: 존-가구종류-번호']
LEG_DK = [('new', '디스플레이·키오스크 (KS·DP)'), ('old', '가구 (FU — 가구 도면 참조)'), ('tag', 'KS 키오스크 / DP 디스플레이'), '이름 규칙: 존-가구종류-번호']

def schedule(rows, title, sub, dwg, sheet, legend):
    cols = [('CODE', 15), ('품명', 36), ('NAME', 37), ('구분', 17), ('SIZE (W × D × H, mm)', 52), ('마감', 60), ('수량', 22), ('위치 (존)', 52), ('비고', 47), ('도면', 13)]
    x0, y0 = 9, 22
    o = [text(x0, 15, title, 4.2, weight=700),
         text(x0 + 135, 15, '수량·치수·존: C안_가구배치 JSON 자동 집계  ·  이름 규칙: 존-가구종류-번호', 2.1, fill='#555')]
    rh = 7.4 if len(rows) < 30 else 6.8
    o.append(rect(x0, y0, sum(w for _, w in cols), rh, 0.25, '#111', '#333'))
    xx = x0
    for nm, w in cols:
        o.append(text(xx + 1.2, y0 + 4.8, nm, 2.0, weight=700, fill='#fff')); xx += w
    y = y0 + rh
    def tw_(s, fs):
        return sum(fs * (0.95 if '가' <= ch <= '힣' else 0.56) for ch in s)
    def wrap(s, w, fs):
        s = str(s); out = []
        while tw_(s, fs) > w and len(out) < 1:
            cut = len(s)
            while cut > 1 and tw_(s[:cut], fs) > w: cut -= 1
            sp = s.rfind(' ', 0, cut); cut = sp if sp > cut * 0.5 else cut
            out.append(s[:cut]); s = s[cut:].strip()
        if tw_(s, fs) > w:
            while tw_(s + '…', fs) > w: s = s[:-1]
            s += '…'
        out.append(s); return out
    for i, r in enumerate(rows):
        t = r['t']; tag = f"{t['cat']} {t['code']}"
        kinds = [r['k']] + [s for s, u in TYPES.items() if u['parent'] == r['k']]
        dref = f"{'DK' if t['cat'] != 'FU' else 'FU'}-{t['code']}" if (t['cat'], t['code']) in det_codes else ready_sheet.get(r['k'], '-')
        vals = [tag, t['ko'], t['en'], t['src'], r['size'], t['fin'], r['qty'], r['loc'], t['note'] or '-', dref]
        o.append(rect(x0, y, sum(w for _, w in cols), rh, 0.1, '#bbb', '#f6f6f6' if i % 2 else '#fff'))
        xx = x0
        for (nm, w), v in zip(cols, vals):
            fs = 1.75
            ls = wrap(v, w - 2, fs)
            for j, ln in enumerate(ls):
                red = ('미정' in ln or '확인' in ln) and nm in ('수량', '위치 (존)', '비고')
                o.append(text(xx + 1.2, y + (rh / 2 + 0.7 if len(ls) == 1 else rh / 2 - 0.6 + j * 2.6 - 0.7), ln, fs,
                              weight=600 if nm == 'CODE' else 400, fill='#c0392b' if red else '#111'))
            xx += w
        y += rh
    o.append(text(x0, y + 6, sub, 1.9, fill='#555'))
    return page(''.join(o) + frame([title.split('·')[0].strip(), f'({title.split("·")[1].strip()})'], dwg, sheet, 'NONE', legend=legend))

# ═════ 가구 (FU) ═════
sn = 0
def nxt(total):
    global sn
    sn += 1
    return f'{sn} / {total}'
TOTAL = n_fu + n_dk
pages.append(schedule(fu_rows, 'FURNITURE SCHEDULE · 가구 일람표',
                      '※ SIZE는 JSON 객체 치수(가로·세로 중 큰 값을 W). 제작 가구는 시공사 샵드로잉에서 실측 후 확정.  ※ 디스플레이·키오스크는 DK 도면 참조.',
                      'FU-000', nxt(TOTAL), LEG_FU))
ZONES = [
    ('FU-002', 'LOBBY & STAFF ZONE', '로비 · 락커 · 직원', (-1200, 31200, 30500, 49800), 100),
    ('FU-003', 'PLAYGROUND & SKETCHBOOK ZONE', '플레이그라운드 · 스케치북', (-1200, -1200, 23800, 36300), 150),
    ('FU-004', 'BEACH, TRAMPOLINE & WATER ZONE', '비치 · 트램폴린 · 워터', (21600, -1200, 58200, 21600), 120),
    ('FU-005', 'F&B, DISCOVERY & PARTY ZONE', 'F&B · 디스커버리 · 파티룸 · 수유실', (28600, 17600, 58200, 49800), 150),
]
clip = (-1500, -1500, 58500, 50300)
body = P.draw(clip, 200, 20, 26, tags=False, labels=True, zones_hl=[(z[3][0], z[3][1], z[3][2], z[3][3], z[0]) for z in ZONES], cats=('FU',))
body += view_title(5, TB_X, 284, 1, 'FURNITURE KEY PLAN  (전체 가구 배치 · 부분 평면 구획)', 'A3 : 1/200')
pages.append(page(body + frame(['FURNITURE KEY PLAN', '(가구 키플랜)'], 'FU-001', nxt(TOTAL), 'A3 : 1/200', legend=LEG_FU)))
for dwg, en, ko, clip, s in ZONES:
    w = (clip[2] - clip[0]) / s; h = (clip[3] - clip[1]) / s
    vx = 5 + 22 + (TB_X - 5 - 22 - w) / 2; vy = 5 + 22 + (284 - 5 - 22 - h) / 2
    body = P.draw(clip, s, vx, vy, tags=True, labels=True, cats=('FU',))
    body += view_title(5, TB_X, 284, 1, f'PARTIAL FURNITURE PLAN ({en})', f'A3 : 1/{s}')
    pages.append(page(body + frame(['PARTIAL FURNITURE PLAN', f'({ko})'], dwg, nxt(TOTAL), f'A3 : 1/{s}', legend=LEG_FU)))

def row_of(cat, code):
    return next(r for r in ROWS if r['t']['cat'] == cat and r['t']['code'] == code)
for cat, code, fn in DETAILS:
    if cat != 'FU':
        continue
    r = row_of(cat, code); T = dict(r['t'], size=r['size'], tag=f'{cat} {code}')
    svg_, s = detail_sheet(code, fn(), T, r['qty'], r['loc'])
    pages.append(page(svg_ + frame([f'FURNITURE FU {code}', f'({T["ko"]})'], f'FU-{code}', nxt(TOTAL), f'A3 : 1/{s}',
                                   legend=['단위: mm', '마감 태그 = 코드 | 번호'])))

# ── 기성 가구 입면 ──
items = [(TYPES[k]['code'], TYPES[k], PRODUCT[k], str(cnt[k]), ', '.join(sorted(zones[k]))) for k in READY]
for i, body in enumerate(ready_pages(items, None)):
    pages.append(page(body + frame(['READY-MADE FURNITURE', f'(기성 가구 입면 {i + 1})'], f'FU-R{i + 1:02d}', nxt(TOTAL), 'AS NOTED',
                                   legend=['단위: mm', '제품 치수 = 제조사 페이지 값'])))

# ═════ 디스플레이 · 키오스크 (KS / DP) ═════
pages.append(schedule(dk_rows, 'DISPLAY & KIOSK SCHEDULE · 디스플레이·키오스크 일람표',
                      '※ 키오스크·디스플레이 견적은 인테리어 업체 요청 제외(PDF 메모). 전원·데이터 선 나가는 위치는 통합해서 전달.  ※ 가구는 FU 도면 참조.',
                      'DK-000', nxt(TOTAL), LEG_DK))
clip = (-1200, 14200, 48700, 49800); s = 150
w = (clip[2] - clip[0]) / s; h = (clip[3] - clip[1]) / s
vx = 5 + 22 + (TB_X - 5 - 22 - w) / 2; vy = 5 + 22 + (284 - 5 - 22 - h) / 2
body = P.draw(clip, s, vx, vy, tags=True, labels=True, cats=('KS', 'DP'))
body += view_title(5, TB_X, 284, 1, 'DISPLAY & KIOSK PLAN (디스플레이·키오스크 배치)', f'A3 : 1/{s}')
pages.append(page(body + frame(['DISPLAY & KIOSK PLAN', '(디스플레이·키오스크 배치)'], 'DK-001', nxt(TOTAL), f'A3 : 1/{s}', legend=LEG_DK)))
for cat, code, fn in DETAILS:
    if cat == 'FU':
        continue
    r = row_of(cat, code); T = dict(r['t'], size=r['size'], tag=f'{cat} {code}')
    svg_, s = detail_sheet(code, fn(), T, r['qty'], r['loc'])
    pages.append(page(svg_ + frame([f'KIOSK {cat} {code}', f'({T["ko"]})'], f'DK-{code}', nxt(TOTAL), f'A3 : 1/{s}',
                                   legend=['단위: mm', '마감 태그 = 코드 | 번호'])))

open(OUT, 'w', encoding='utf-8').write(document(pages, '12. FURNITURE — Arte kids park SouthGlenn'))
print('pages', len(pages), 'FU', n_fu, 'DK', n_dk)

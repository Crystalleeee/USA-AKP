import json, sys, re, collections
sys.path.insert(0, sys.path[0])
from draw_common import *
from draw_plans import Plan, fu_code
from draw_details import DETAILS, detail_sheet
from spec import TYPES

SRC, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(SRC, encoding='utf-8'))
plan = next(o for o in d['options'] if o['name'] == 'C안_가구배치')['plan']
P = Plan(plan)

def room_of(e):
    best = None
    for r in plan['entities']:
        if r['type'] != 'room' or not r.get('name') or r['name'] == 'OFFICE DESK':
            continue
        if abs(e['x'] - r['x']) <= r['w'] / 2 and abs(e['y'] - r['y']) <= r['d'] / 2:
            if best is None or r['w'] * r['d'] < best['w'] * best['d']:
                best = r
    nm = (best['name'] if best else 'F&B').replace('\n', ' ')
    return re.sub(r'\s+', ' ', nm).strip()

# 수량·위치 집계
qty = collections.Counter(); locs = collections.defaultdict(list); subs = collections.Counter()
for e in plan['entities']:
    if e['type'] != 'furniture':
        continue
    code, tag = fu_code(e, P.W)
    if not code:
        continue
    if not tag:
        subs[code] += 1; continue
    qty[code] += 1
    m = re.match(r'FU \d+ .*? · (.+)$', e['name'])
    if m:
        t = re.sub(r'\s*(\d+(-\d+)?|[북서동남]\d?|레인\d*)$', '', m.group(1)).strip()
        t = re.sub(r'\s*(\d+|[북서동남]\d?|레인\d*)$', '', t).strip()
        t = re.sub(r'\s*(서측|동측|북측|남측|중앙)$', '', t).strip()
        if not t or t == '배치':
            t = room_of(e)
    elif e['name'].startswith('FU'):
        t = e['name'].split(' ', 2)[2]
    else:
        t = 'C안 기존'
    if t not in locs[code]:
        locs[code].append(t)
qty['403'] = sum(len(r.get('officeSeats') or []) for r in plan['entities'] if r['type'] == 'room' and r.get('name') == 'OFFICE DESK')
locs['403'] = ['파티룸 4실 (C안 기존 템플릿)']
def qty_s(code):
    q = qty.get(code, 0)
    if code in ('1001', '1901', '2001'):
        return '미정'
    s = f'{q}'
    if subs.get(code):
        s += f' (+{"의자" if code != "401" else "스툴"} {subs[code]})'
    return s
def loc_s(code):
    l = locs.get(code) or ['위치 미정']
    return ', '.join(l)

detail_codes = [c for c, _ in DETAILS]
pages = []
total = 2 + 4 + len(DETAILS)
sn = [0]
def nxt():
    sn[0] += 1; return f'{sn[0]} / {total}'

LEG_PLAN = [('new', '신규 배치 가구 (FU 태그)'), ('old', 'C안 기존 가구 / 템플릿'), ('tag', 'FU 태그 = 가구 코드'), '점선 = 존(벽 없음)']

# ── FU-000 가구 일람표 ──
cols = [('CODE', 14), ('품명', 34), ('NAME', 37), ('구분', 17), ('SIZE (W × D × H, mm)', 45), ('마감', 62), ('수량', 19), ('위치', 58), ('비고', 50), ('도면', 15)]
x0, y0 = 9, 22
o = [text(x0, 15, 'FURNITURE SCHEDULE  ·  가구 일람표', 4.2, weight=700),
     text(x0 + 120, 15, '출처: 261124 Interior Finishing Materials & Furniture (가구 1~20)  ·  배치: 공간계획 C안 → C안_가구배치', 2.1, fill='#555')]
rh = 7.0
xx = x0
o.append(rect(x0, y0, sum(w for _, w in cols), rh, 0.25, '#111', '#333'))
for nm, w in cols:
    o.append(text(xx + 1.2, y0 + 4.7, nm, 2.0, weight=700, fill='#fff')); xx += w
y = y0 + rh
def tw_(s, fs):
    return sum(fs * (0.95 if '\uac00' <= ch <= '\ud7a3' else 0.56) for ch in s)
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
for i, (code, T) in enumerate(sorted(TYPES.items(), key=lambda t: int(t[0]))):
    vals = [f'FU {code}', T['ko'], T['en'], T['src'], T['size'], T['fin'], qty_s(code), loc_s(code), T['note'] or '-',
            f'FU-{code}' if code in detail_codes else '-']
    o.append(rect(x0, y, sum(w for _, w in cols), rh, 0.1, '#bbb', '#f6f6f6' if i % 2 else '#fff'))
    xx = x0
    for (nm, w), v in zip(cols, vals):
        fs = 1.75
        ls = wrap(v, w - 2, fs)
        for j, ln in enumerate(ls):
            o.append(text(xx + 1.2, y + (4.6 if len(ls) == 1 else 2.9 + j * 2.6), ln, fs, weight=600 if nm == 'CODE' else 400,
                          fill='#c0392b' if ('미정' in ln or '확인' in ln) and nm in ('수량', '위치', '비고') else '#111'))
        xx += w
    y += rh
o.append(text(x0, y + 6, '※ SIZE는 제안 치수(“C안 기존”은 공간계획 JSON의 기존 객체 치수). 시공사 샵드로잉에서 현장 실측 후 확정.  ※ 수량은 C안_가구배치 JSON 기준 자동 집계.', 1.9, fill='#555'))
pages.append(page(''.join(o) + frame(['FURNITURE SCHEDULE', '(가구 일람표)'], 'FU-000', nxt(), 'NONE', legend=LEG_PLAN)))

# ── FU-001 키플랜 ──
ZONES = [
    ('FU-002', 'LOBBY & STAFF ZONE', '로비 · 락커 · 직원', (-1200, 31200, 30500, 49800), 100),
    ('FU-003', 'PLAYGROUND & SKETCHBOOK ZONE', '플레이그라운드 · 스케치북', (-1200, -1200, 23800, 36300), 150),
    ('FU-004', 'BEACH, TRAMPOLINE & WATER ZONE', '비치 · 트램폴린 · 워터', (21600, -1200, 58200, 21600), 120),
    ('FU-005', 'F&B, DISCOVERY & PARTY ZONE', 'F&B · 디스커버리 · 파티룸 · 수유실', (28600, 17600, 58200, 49800), 150),
]
clip = (-1500, -1500, 58500, 50300); s = 200
body = P.draw(clip, s, 20, 26, tags=False, labels=True, zones_hl=[(c[0], c[1], c[2], c[3], z[0]) for z in ZONES for c in [z[3]]])
body += view_title(5, TB_X, 284, 1, 'FURNITURE KEY PLAN  (전체 가구 배치 · 부분 평면 구획)', 'A3 : 1/200')
pages.append(page(body + frame(['FURNITURE KEY PLAN', '(전체 키플랜)'], 'FU-001', nxt(), 'A3 : 1/200', legend=LEG_PLAN)))

# ── 부분 평면 ──
for dwg, en, ko, clip, s in ZONES:
    w = (clip[2] - clip[0]) / s; h = (clip[3] - clip[1]) / s
    vx = 5 + 22 + (TB_X - 5 - 22 - w) / 2; vy = 5 + 22 + (284 - 5 - 22 - h) / 2
    body = P.draw(clip, s, vx, vy, tags=True, labels=True)
    body += view_title(5, TB_X, 284, 1, f'PARTIAL FURNITURE PLAN ({en})', f'A3 : 1/{s}')
    pages.append(page(body + frame(['PARTIAL FURNITURE PLAN', f'({ko})'], dwg, nxt(), f'A3 : 1/{s}', legend=LEG_PLAN)))

# ── 상세 ──
for code, fn in DETAILS:
    T = TYPES[code]
    svg_, s = detail_sheet(code, fn(), T, qty_s(code), loc_s(code))
    pages.append(page(svg_ + frame([f'FURNITURE FU {code}', f'({T["ko"]})'], f'FU-{code}', nxt(), f'A3 : 1/{s}',
                                   legend=['단위: mm', '마감 태그 = 코드 | 번호'])))

open(OUT, 'w', encoding='utf-8').write(document(pages, '12. FURNITURE — Arte kids park SouthGlenn'))
print('pages', len(pages))

"""v6: 기성 가구 = 가구 계획 문서(ver.03) 제품 치수 적용. 방향(긴 변 축)은 기존 배치 유지."""
import json, sys, re
SRC, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(SRC, encoding='utf-8'))
P = next(o for o in d['options'] if o['name'] == 'C안_가구배치')['plan']
E = [e for e in P['entities'] if e['type'] == 'furniture']
base_ids = {e['id'] for e in d['base']['entities']}
log = []
def kind(e):
    m = re.match(r'^(.+)-([^-]+)-(\d+)$', e['name']); return m.group(2) if m else None
def zone(e):
    m = re.match(r'^(.+)-([^-]+)-(\d+)$', e['name']); return m.group(1) if m else None
def setsz(e, L, S, H, long_axis=None):
    """L=긴 변, S=짧은 변. long_axis 'x'/'y' (없으면 기존 긴 변 축)."""
    old = (e['w'], e['d'], e.get('h'))
    ax = long_axis or ('x' if e['w'] >= e['d'] else 'y')
    e['w'], e['d'] = (L, S) if ax == 'x' else (S, L)
    e['h'] = H
    log.append(f"{e['name']}: {round(old[0])}×{round(old[1])}×H{old[2]} → {e['w']}×{e['d']}×H{H}")

PROD = {   # 종류: (긴 변, 짧은 변, 높이, 제품)
    '체크데스크': (1600, 800, 750, 'IKEA MITTZON desk 63×31 1/2" (H651~851 조절)'),
    '통합보관함': (457, 457, 1981, 'Hallowell U1888-1HV-A-HG 1-tier ventilated locker'),
    '바스툴': (400, 400, 457, 'Flash Furniture ET-BT3503-18 stackable stool'),
    '식음테이블': (1200, 679, 749, 'IKEA MITTZON conference table'),
    '생일자테이블': (1524, 762, 600, 'Correll Deluxe 30"×60" HPL activity table (H483~737)'),
    '수유의자': (762, 737, 1092, 'Foundations SafeRocker 4304046 glider'),
    '라이트테이블': (660, 622, 610, 'Constructive Playthings elevatED Adjustable LED Light Table (H457~610)'),
    '어린이책장': (1238, 368, 813, 'Community Playthings F645 Fixed Shelf 4\'×32"'),
    '휴게소파': (1829, 775, 787, 'Lesro Luxe Lounge "Open House" 3-seat sofa'),
    '휴게테이블': (1400, 781, 740, 'IKEA LISABO table 55 1/8×30 3/4"'),
    '오피스데스크': (1200, 600, 740, 'IKEA MITTZON desk 47 1/4×23 5/8" (H651~851 조절)'),
    '사무의자': (679, 679, 1140, 'IKEA HATTEFJÄLL office chair (max H1,140)'),
}
for e in E:
    k = kind(e)
    if e['id'] in base_ids or k is None:
        continue
    if k in PROD:
        L, S, H, _ = PROD[k]
        setsz(e, L, S, H)
    elif k in ('식음의자', '휴게의자'):
        # LÄKTARE 549(폭) × 498(깊이) × H829 — 테이블을 바라보는 방향: 테이블 쪽 축이 깊이
        old = (e['w'], e['d'], e.get('h'))
        tbl_kind = '식음테이블' if k == '식음의자' else '휴게테이블'
        t = min((t for t in E if kind(t) == tbl_kind), key=lambda t: (t['x'] - e['x']) ** 2 + (t['y'] - e['y']) ** 2)
        faces_y = abs(e['y'] - t['y']) > abs(e['x'] - t['x'])
        e['w'], e['d'] = (549, 498) if faces_y else (498, 549)
        e['h'] = 829
        log.append(f"{e['name']}: {round(old[0])}×{round(old[1])}×H{old[2]} → {e['w']}×{e['d']}×H829")

# 위치 보정
F = {e['name']: e for e in E}
# 오피스 통합보관함 4칸: 457 폭이라 직원 구역 동측 벽(16,777) 안쪽부터 서쪽으로 붙임, 남측 벽 안쪽
ol = sorted([e for e in E if e['name'].startswith('오피스-통합보관함-')], key=lambda e: e['x'])
east = 16777.5 - 122.5 - 10; south = 47770 - 122.5 - 10
for i, e in enumerate(reversed(ol)):
    e['x'] = east - 228.5 - 457 * i; e['y'] = south - 228.5
    log.append(f"{e['name']}: 위치 → ({round(e['x'])},{round(e['y'])})")
# 오피스 직원신발장 3칸: Regency 305(폭) × 381(깊이) × H1,981, 세로로 쌓인 방향 유지(폭=y), 동측 면 유지
sr = sorted([e for e in E if e['name'].startswith('오피스-직원신발장-')], key=lambda e: e['y'])
east_face = max(e['x'] + e['w'] / 2 for e in sr); y0 = sr[0]['y'] - sr[0]['d'] / 2
for i, e in enumerate(sr):
    old = (e['w'], e['d'], e.get('h'))
    e['w'], e['d'], e['h'] = 381, 305, 1981
    e['x'] = east_face - 381 / 2; e['y'] = y0 + 305 / 2 + 305 * i
    log.append(f"{e['name']}: {old[0]}×{old[1]}×H{old[2]} → 381×305×H1981 ({round(e['x'])},{round(e['y'])})")
# 토들러 책장: 북측 쿠션벽 안쪽 면 유지(깊이 350→368)
for e in E:
    if e['name'].startswith('토들러-어린이책장-'):
        e['y'] = 18000 + 600 + 75 + 368 / 2
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(OUT.replace('.json', '_log.txt'), 'w', encoding='utf-8').write('\n'.join(log))
print(len(log), 'changes')

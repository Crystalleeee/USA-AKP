"""C안_가구배치 옵션의 가구 이름만 '존-가구종류-번호'로 바꿈. 위치·크기·다른 키는 그대로."""
import json, sys, re, collections, copy
sys.path.insert(0, sys.path[0])
from types2 import kind_of, T

SRC, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(SRC, encoding='utf-8'))
opt = next(o for o in d['options'] if o['name'] == 'C안_가구배치')
P = opt['plan']; E = P['entities']; W = P['rect']['w']; D = P['rect']['d']

ROOM_KO = {
    'roof access hatch': '루프해치', 'water maker': '워터메이커', 'kitchen': '키친', 'nursing room': '수유실',
    'beach': '비치', 'colorground': '컬러그라운드', '(ball) ground - 유리벽': '볼그라운드', 'live block': '라이브블럭',
    'trampoline': '트램폴린', '가족화장실': '화장실', '화장실 · 장애인용': '화장실', 'server': '서버',
    'man locker room': '남탈의실', 'woman locker room': '여탈의실', 'ticket room': '매표', 'md storage': 'MD창고',
    'sound': '사운드', 'sketchbook': '스케치북', 'beach deck': '비치데크', 'water waiting area': '워터대기',
    'playground': '플레이그라운드', 'discovery zone': '디스커버리', 'corridor': '복도', 'toddler zone (낮은 쿠션벽)': '토들러',
    'operation party room discovery zone': '파티운영',
}
def norm(n):
    return re.sub(r'\s+', ' ', (n or '').replace('\n', ' ')).strip().lower()

rooms = []
for r in E:
    if r['type'] != 'room':
        continue
    n = norm(r.get('name'))
    if n == 'office desk':
        if r.get('officeSeats'):
            continue          # 파티룸 안 테이블 템플릿
        ko = '오피스'
    elif n.startswith('party room'):
        ko = None             # 아래에서 번호
    elif n.startswith('operation'):
        ko = '파티운영'
    elif n.startswith('server'):
        ko = '서버' if not n.startswith('server (') and not n.startswith('server ( ') else '로비'
    elif n == '':
        # 이름 없는 실: 위치로
        if abs(r['x'] - 12438) < 50: ko = '락커'
        elif abs(r['x'] - 49348) < 50: ko = '복도'
        elif abs(r['x'] - 53549) < 50: ko = '화장실'
        else: ko = '서버'
    else:
        ko = ROOM_KO.get(n)
    rooms.append([r, ko])
# 파티룸 번호: 위 2실(위→아래) 1·2, 아래 2실(왼→오) 3·4
pr = sorted([x for x in rooms if norm(x[0].get('name')).startswith('party room')], key=lambda x: (x[0]['y'] > 39000, x[0]['y'] if x[0]['y'] < 39000 else x[0]['x']))
for i, x in enumerate(pr):
    x[1] = f'파티룸{i+1}'
FALLBACK = [('F&B', 29000, 14800, 48500, 28950), ('파티룸복도', 38300, 37360, 48550, 40280), ('오피스', 8200, 44300, 16780, 47800), ('로비', 14800, 34900, 29300, 47800),
            ('오피스', 0, 35600, 17000, 47800), ('플레이그라운드', 0, 0, 29200, 35600)]

def zone_of(e, old):
    x, y = e['x'], e['y']
    if x > W + 1000 or x < -1000 or y > D + 3000:
        return '미배치'
    if old.startswith('로비 -') or old.startswith('입구 디스플레이'):
        return '로비'
    if old.startswith('매표 -'):
        return '매표'
    best = None
    for r, ko in rooms:
        if ko and abs(x - r['x']) <= r['w'] / 2 and abs(y - r['y']) <= r['d'] / 2:
            if best is None or r['w'] * r['d'] < best[0]['w'] * best[0]['d']:
                best = (r, ko)
    if best:
        return best[1]
    for nm, x1, y1, x2, y2 in FALLBACK:
        if x1 <= x <= x2 and y1 <= y <= y2:
            return nm
    return '기타'

furn = [e for e in E if e['type'] == 'furniture']
rows = []
for e in furn:
    old = e['name']
    k = kind_of(old)
    if k is None:
        raise SystemExit('unknown: ' + old)
    z = zone_of(e, old)
    if k == '락커':
        k = '통합보관함' if z == '오피스' else '보관함'
    rows.append((z, k, e, old))
groups = collections.defaultdict(list)
for z, k, e, old in rows:
    groups[(z, k)].append((e, old))
log = []
for (z, k), items in sorted(groups.items()):
    items.sort(key=lambda t: (round(t[0]['y'] / 200), t[0]['x']))
    for i, (e, old) in enumerate(items):
        e['name'] = f'{z}-{k}-{i+1:02d}'
        log.append((e['name'], old, round(e['x']), round(e['y']), e['w'], e['d'], e.get('h')))
# 현황(base) 고정 객체는 배치안에서 바꾸면 도구가 열지 않음 → 현황 값으로 되돌림
_base = {e['id']: e for e in d['base']['entities']}
for _o in d['options']:
    for _i, _e in enumerate(_o['plan']['entities']):
        if _e['id'] in _base and _e != _base[_e['id']]:
            _keep = {k: _e[k] for k in ('officeLayout', 'officeSeats', 'fixturePlacement', 'floorFinish', 'spaceColor', 'hideLabel') if k in _e}
            _o['plan']['entities'][_i] = dict(_base[_e['id']], **_keep)
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
cnt = collections.Counter(k for _, k, _, _ in rows)
print('renamed', len(log), 'types', len(cnt))
with open(OUT.replace('.json', '_rename_log.tsv'), 'w', encoding='utf-8') as f:
    f.write('새 이름\t이전 이름\tx\ty\tw\td\th\n')
    for r in log:
        f.write('\t'.join(str(v) for v in r) + '\n')

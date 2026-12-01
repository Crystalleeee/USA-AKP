"""v3 수정: 요청 사항 + 겹침 해소 (이동 위주, 크기는 사무의자 높이만)."""
import json, sys, copy
SRC, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(SRC, encoding='utf-8'))
P = next(o for o in d['options'] if o['name'] == 'C안_가구배치')['plan']
E = P['entities']; W = P['rect']['w']; D = P['rect']['d']
F = {e['name']: e for e in E if e['type'] == 'furniture'}
log = []
def mv(name, x=None, y=None, **kw):
    e = F[name]; old = (round(e['x']), round(e['y']))
    if x is not None: e['x'] = x
    if y is not None: e['y'] = y
    for k, v in kw.items(): e[k] = v
    log.append(f"{name}: ({old[0]},{old[1]}) → ({round(e['x'])},{round(e['y'])})" + (f' {kw}' if kw else ''))

# 1) 사무용 의자 높이
for n in [n for n in F if n.startswith('오피스-사무의자-')]:
    mv(n, h=1300)
# 2) 물놀이 테이블 사이 1,525 (실 안쪽 세로 중앙 정렬)
yi1, yi2 = 11445 + 122.5, 20232 - 122.5
mid = (yi1 + yi2) / 2
t1, t2 = sorted([F['워터메이커-물놀이테이블-01'], F['워터메이커-물놀이테이블-02']], key=lambda e: e['y'])
mv('워터메이커-물놀이테이블-01' if t1 is F['워터메이커-물놀이테이블-01'] else '워터메이커-물놀이테이블-02', y=mid - 762.5 - t1['d'] / 2)
mv('워터메이커-물놀이테이블-02' if t2 is F['워터메이커-물놀이테이블-02'] else '워터메이커-물놀이테이블-01', y=mid + 762.5 + t2['d'] / 2)
# 3) 수동 정리
mv('파티운영-체크데스크-01', y=F['파티운영-체크데스크-01']['y'] + 260)          # 기둥 회피
mv('비치데크-롱스툴-02', x=F['비치데크-롱스툴-02']['x'] - 1500)                # 워터 대기 출입구 앞 비움
for i, n in enumerate(sorted([n for n in F if n.startswith('토들러-어린이책장-')], key=lambda n: F[n]['x'])):
    mv(n, x=35650 + i * 1250, y=18000 + 600 + 75 + F[n]['d'] / 2)               # 쿠션벽(600) 안쪽 북측 벽 따라
for i, n in enumerate(sorted([n for n in F if n.startswith('오피스-통합보관함-')], key=lambda n: F[n]['x'])):
    mv(n, x=15586 + 300 * i)                                                     # 300 피치
ml = sorted([n for n in F if n.startswith('남탈의실-통합보관함-')], key=lambda n: F[n]['y'])
x0 = 4876 + 122.5 + 10 + 457 / 2; y0 = 44441 + 122.5 + 10 + 457 / 2
for i, n in enumerate(ml[:6]):
    mv(n, x=x0, y=y0 + 457 * i)
if len(ml) > 6:
    mv(ml[6], x=x0 + 457, y=y0 + 457 * 5)                                        # 7번째는 남측 벽 옆으로

# 토들러 서측 출입구 앞(문폭 1,800) 비움: 서측 L자 바테이블 묶음을 남쪽으로 70
for n in ['F&B-바테이블-02', 'F&B-바테이블-03', 'F&B-바스툴-07', 'F&B-바스툴-09', 'F&B-바스툴-11', 'F&B-바스툴-13', 'F&B-바스툴-15']:
    mv(n, y=F[n]['y'] + 70)
mv('F&B-바테이블-03', x=F['F&B-바테이블-03']['x'] - 60)                      # 토들러 남측 출입구 앞 비움
# 4) 벽 띠에서 밀어내기 (중심이 있는 쪽으로)
def rect(e): return (e['x'] - e['w'] / 2, e['y'] - e['d'] / 2, e['x'] + e['w'] / 2, e['y'] + e['d'] / 2)
bands = []
for r in E:
    if r['type'] == 'room' and r.get('kind') != 'zone':
        ws = r.get('wallSides') or [True] * 4
        if not any(ws): continue
        t = r.get('thickness', P['wallThickness']) / 2 + 10
        a, b, c, dd = rect(r)
        for i, s in enumerate([(a, b - t, c, b + t), (c - t, b, c + t, dd), (a, dd - t, c, dd + t), (a - t, b, a + t, dd)]):
            if ws[i]: bands.append((s, i % 2 == 0, r.get('name', '')))
    if r['type'] == 'wall':
        A, B = r['a'], r['b']; t = r.get('thickness', 150) / 2 + 10
        if abs(A['y'] - B['y']) < 1: bands.append(((min(A['x'], B['x']), A['y'] - t, max(A['x'], B['x']), A['y'] + t), True, 'wall'))
        elif abs(A['x'] - B['x']) < 1: bands.append(((A['x'] - t, min(A['y'], B['y']), A['x'] + t, max(A['y'], B['y'])), False, 'wall'))
t = P['wallThickness'] / 2 + 10
outline = [((0, -t, W, t), True, 'outline'), ((0, D - t, W, D + t), True, 'outline'), ((-t, 0, t, D), False, 'outline'), ((W - t, 0, W + t, D), False, 'outline')]
nursing = next(r for r in E if r['type'] == 'room' and (r.get('name') or '').startswith('Nursing'))
def in_room(e, r):
    return abs(e['x'] - r['x']) <= r['w'] / 2 and abs(e['y'] - r['y']) <= r['d'] / 2
SKIP = ('볼그라운드-볼펜스',)   # 출입구 가림막은 의도된 배치
for e in [e for e in E if e['type'] == 'furniture' and -500 < e['x'] < W + 500]:
    if e['name'].startswith(SKIP): continue
    bl = bands + ([] if in_room(e, nursing) else outline)
    for _ in range(6):
        moved = False
        R = rect(e)
        for s, horiz, nm in bl:
            if R[0] < s[2] - 1 and s[0] < R[2] - 1 and R[1] < s[3] - 1 and s[1] < R[3] - 1:
                old = (round(e['x']), round(e['y']))
                if horiz:
                    e['y'] += (s[3] - R[1]) if e['y'] > (s[1] + s[3]) / 2 else -(R[3] - s[1])
                else:
                    e['x'] += (s[2] - R[0]) if e['x'] > (s[0] + s[2]) / 2 else -(R[2] - s[0])
                log.append(f"{e['name']}: 벽({nm}) 밀어냄 ({old[0]},{old[1]}) → ({round(e['x'])},{round(e['y'])})")
                moved = True; break
        if not moved: break
# 5) MD창고 선반: 동측 벽 따라 2개 맞붙임 (안쪽 2,860에 1,400×2)
mv('MD창고-선반-01', y=44634 + 122.5 + 10 + 700)
mv('MD창고-선반-02', y=F['MD창고-선반-01']['y'] + 1400 + 20)
# 현황(base) 고정 객체는 배치안에서 바꾸면 도구가 열지 않음 → 현황 값으로 되돌림
_base = {e['id']: e for e in d['base']['entities']}
for _o in d['options']:
    for _i, _e in enumerate(_o['plan']['entities']):
        if _e['id'] in _base and _e != _base[_e['id']]:
            _keep = {k: _e[k] for k in ('officeLayout', 'officeSeats', 'fixturePlacement', 'floorFinish', 'spaceColor', 'hideLabel') if k in _e}
            _o['plan']['entities'][_i] = dict(_base[_e['id']], **_keep)
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(OUT.replace('.json', '_fixlog.txt'), 'w', encoding='utf-8').write('\n'.join(log))
print(len(log), 'changes')

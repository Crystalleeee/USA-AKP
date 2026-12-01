"""배치 검사: 새/이동 가구가 벽·기둥·다른 가구·문 앞과 겹치는지."""
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
p = next(o for o in d['options'] if o['name'] == 'C안_가구배치')['plan']
E = p['entities']; ids = {e['id']: e for e in E}
W = p['rect']['w']; D = p['rect']['d']

def rect(e):
    return (e['x'] - e['w'] / 2, e['y'] - e['d'] / 2, e['x'] + e['w'] / 2, e['y'] + e['d'] / 2)
def inter(a, b, tol=1):
    return a[0] < b[2] - tol and b[0] < a[2] - tol and a[1] < b[3] - tol and b[1] < a[3] - tol

fur = [e for e in E if e['type'] == 'furniture' and -500 < e['x'] < W + 500]
mine = [e for e in fur if e['name'].startswith('FU ')]
# 벽 띠: 실(kind room, 벽 있음)의 네 변
bands = []
for e in E:
    if e['type'] == 'room' and e.get('kind') != 'zone':
        ws = e.get('wallSides') or [True] * 4
        t = e.get('thickness', p['wallThickness']) / 2
        x1, y1, x2, y2 = rect(e)
        sides = [(x1, y1 - t, x2, y1 + t), (x2 - t, y1, x2 + t, y2), (x1, y2 - t, x2, y2 + t), (x1 - t, y1, x1 + t, y2)]
        for i, s in enumerate(sides):
            if ws[i]:
                bands.append((e.get('name', '').replace('\n', ' '), i, s))
    if e['type'] == 'wall':
        a, b = e['a'], e['b']; t = e.get('thickness', 150) / 2
        if abs(a['y'] - b['y']) < 1:
            bands.append(('wall', -1, (min(a['x'], b['x']), a['y'] - t, max(a['x'], b['x']), a['y'] + t)))
        elif abs(a['x'] - b['x']) < 1:
            bands.append(('wall', -1, (a['x'] - t, min(a['y'], b['y']), a['x'] + t, max(a['y'], b['y']))))
# 외곽 벽
t = p['wallThickness'] / 2
bands += [('outline', 0, (0, -t, W, t)), ('outline', 2, (0, D - t, W, D + t)), ('outline', 3, (-t, 0, t, D)), ('outline', 1, (W - t, 0, W + t, D))]
cols = [rect(e) for e in E if e['type'] == 'column']
# 문 앞 공간 (문폭 × 문폭, 양쪽)
doors = []
for e in E:
    if e['type'] != 'door' or not e['host'].startswith('room:'):
        continue
    _, rid, side = e['host'].split(':'); r = ids.get(rid)
    if not r: continue
    x1, y1, x2, y2 = rect(r); s = int(side); tt = e['t']; w = e['w']
    if s == 0: cx, cy = x1 + tt * (x2 - x1), y1
    elif s == 1: cx, cy = x2, y1 + tt * (y2 - y1)
    elif s == 2: cx, cy = x2 - tt * (x2 - x1), y2
    else: cx, cy = x1, y2 - tt * (y2 - y1)
    if s in (0, 2): z = (cx - w / 2, cy - w, cx + w / 2, cy + w)
    else: z = (cx - w, cy - w / 2, cx + w, cy + w / 2)
    doors.append(((r.get('name') or '?').replace('\n', ' '), z))
bad = 0
for e in mine:
    R = rect(e)
    for nm, i, b in bands:
        if inter(R, b):
            print(f"[벽] {e['name']} ↔ {nm} side{i}"); bad += 1
    for c in cols:
        if inter(R, c):
            print(f"[기둥] {e['name']}"); bad += 1
    for nm, z in doors:
        if inter(R, z):
            print(f"[문앞] {e['name']} ↔ {nm} 문"); bad += 1
    for o in fur:
        if o is not e and inter(R, rect(o)) and (o['name'] > e['name'] or not o['name'].startswith('FU ')):
            print(f"[가구] {e['name']} ↔ {o['name']}"); bad += 1
print('issues', bad, '/ checked', len(mine))

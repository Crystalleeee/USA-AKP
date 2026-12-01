"""C안 복사 → 'C안_가구배치' 옵션 생성 (원본 C안은 그대로 둠)."""
import json, copy, uuid, sys
sys.path.insert(0, sys.path[0])
from spec import NEW, RENAME, MOVE, fu_name

SRC, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(SRC, encoding='utf-8'))
src_opt = next(o for o in d['options'] if o['name'] == 'C안')
plan = copy.deepcopy(src_opt['plan'])
plan['name'] = '1201_레이아웃_kj_가구배치'
ents = plan['entities']

log = []
for (x, y, code, nm) in RENAME:
    e = min((e for e in ents if e['type'] == 'furniture'), key=lambda e: abs(e['x'] - x) + abs(e['y'] - y))
    assert abs(e['x'] - x) + abs(e['y'] - y) < 5, (x, y)
    log.append(f"이름 변경: '{e['name']}' ({e['x']:.0f},{e['y']:.0f}) → FU {code} {nm}")
    e['name'] = f'FU {code} {nm}'
for (old, code, nx, ny, nh) in MOVE:
    e = next(e for e in ents if e['type'] == 'furniture' and e['name'] == old)
    log.append(f"이동: '{old}' ({e['x']:.0f},{e['y']:.0f}) → ({nx},{ny}), FU {code}")
    e['x'], e['y'], e['h'] = nx, ny, nh
    e['name'] = fu_name(code, '배치')
new_ids = []
for f in NEW:
    eid = 'e-' + str(uuid.uuid4())
    ents.append({'id': eid, 'type': 'furniture', 'x': f['x'], 'y': f['y'], 'w': f['w'], 'd': f['d'],
                 'name': fu_name(f['code'], f['tail']), 'h': f['h']})
    new_ids.append(eid)
plan['objectOrder'] = list(plan.get('objectOrder', [])) + new_ids

new_opt = {'id': 'e-' + str(uuid.uuid4()), 'name': 'C안_가구배치', 'plan': plan}
d['options'].append(new_opt)
d['current'] = new_opt['id']
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('\n'.join(log))
print('added', len(new_ids), 'furniture; options:', [o['name'] for o in d['options']], 'current →', new_opt['name'])

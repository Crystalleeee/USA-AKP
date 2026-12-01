"""v5: 남탈의실 돌출 보관함 삭제, 직원 구역 신발장 종류 분리(기성), 스케치북 키오스크 = 별내 스케치북-03 모듈 치수."""
import json, sys
SRC, OUT = sys.argv[1], sys.argv[2]
d = json.load(open(SRC, encoding='utf-8'))
P = next(o for o in d['options'] if o['name'] == 'C안_가구배치')['plan']
E = P['entities']
base_ids = {e['id'] for e in d['base']['entities']}
log = []
# 1) 남탈의실 7번째(남측 벽 옆으로 튀어나온) 통합보관함 삭제
ml = [e for e in E if e['type'] == 'furniture' and e['name'].startswith('남탈의실-통합보관함-')]
x_min = min(e['x'] for e in ml)
for e in [e for e in ml if e['x'] > x_min + 1]:
    assert e['id'] not in base_ids
    E.remove(e); P['objectOrder'] = [i for i in P['objectOrder'] if i != e['id']]
    log.append(f"삭제: {e['name']} ({round(e['x'])},{round(e['y'])})")
# 2) 직원 구역(오피스) 신발장 → 직원신발장 (기성)
for e in E:
    if e['type'] == 'furniture' and e['name'].startswith('오피스-신발장-'):
        old = e['name']; e['name'] = old.replace('오피스-신발장-', '오피스-직원신발장-')
        log.append(f'이름: {old} → {e["name"]}')
# 3) 스케치북 카메라 키오스크: 별내 스케치북-03 모듈(860×400×350) + 베이스 550 = H900, 벽 쪽 뒷면 유지
for e in E:
    if e['type'] == 'furniture' and e['name'].startswith('스케치북-카메라키오스크-'):
        back = e['x'] - e['w'] / 2
        old = (e['w'], e['d'], e.get('h'))
        e['w'], e['d'], e['h'] = 400, 860, 900
        e['x'] = back + 200
        log.append(f"{e['name']}: {old[0]}×{old[1]}×H{old[2]} → 400×860×H900, x {round(back + 300)}→{round(e['x'])}")
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('\n'.join(log))

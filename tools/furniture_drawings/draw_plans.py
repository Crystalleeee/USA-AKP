"""평면 시트: 키플랜 + 존별 부분 가구 평면 (C안_가구배치 JSON 기반)."""
import math, re
from draw_common import *

GRID_X = [(0, 'X1'), (9900, 'X2'), (19600, 'X3'), (29200, 'X4'), (38900, 'X5'), (56853, 'X6')]
GRID_Y = [(0, 'Y1'), (11400, 'Y2'), (23500, 'Y3'), (35600, 'Y4'), (47770, 'Y5')]

def rr(e):
    return e['x'] - e['w'] / 2, e['y'] - e['d'] / 2, e['x'] + e['w'] / 2, e['y'] + e['d'] / 2

def clean(n):
    return (n or '').replace('\n', ' ').strip()

def fu_code(e, plan_w):
    """가구 → (FU코드, 태그대상여부). C안 기존 가구는 규칙으로 코드 부여."""
    n = e.get('name', '')
    m = re.match(r'FU (\d+)', n)
    if m:
        sub = m.group(1) in ('401', '402', '1702') and bool(re.search(r' (스툴|의자) · ', n))
        return m.group(1), not sub
    if e['x'] > plan_w + 500:
        return None, False
    if n == '락커':
        return ('303' if e['y'] > 44000 else '301'), True
    if n.startswith('신발장'):
        return '302', True
    if n == '사각 가구' and e['y'] > 47000:
        return '1801', True
    return None, False

class Plan:
    def __init__(self, plan):
        self.p = plan
        self.E = plan['entities']
        self.ids = {e['id']: e for e in self.E}
        self.W = plan['rect']['w']; self.D = plan['rect']['d']

    def draw(self, clip, scale, vx, vy, tags=True, labels=True, zones_hl=None, grid=True):
        x0, y0, x1, y1 = clip
        k = 1.0 / scale
        X = lambda x: vx + (x - x0) * k
        Y = lambda y: vy + (y - y0) * k
        o = [f'<defs><clipPath id="cp{vx:.0f}{vy:.0f}"><rect x="{vx}" y="{vy}" width="{(x1-x0)*k:.2f}" height="{(y1-y0)*k:.2f}"/></clipPath></defs>',
             f'<g clip-path="url(#cp{vx:.0f}{vy:.0f})">']
        P = self.p
        # 그리드
        if grid:
            for gx, nm in GRID_X:
                if x0 <= gx <= x1:
                    o.append(line(X(gx), Y(y0), X(gx), Y(y1), 0.1, '#9a9a9a', '3 1 0.6 1'))
            for gy, nm in GRID_Y:
                if y0 <= gy <= y1:
                    o.append(line(X(x0), Y(gy), X(x1), Y(gy), 0.1, '#9a9a9a', '3 1 0.6 1'))
        # 존 그룹 (연한 바탕)
        for e in self.E:
            if e['type'] == 'zoneGroup':
                for b in e['boxes']:
                    o.append(rect(X(b['x']), Y(b['y']), b['w'] * k, b['d'] * k, 0, 'none', '#f4f4f4'))
        # 실 바닥 (zone 은 점선)
        rooms = [e for e in self.E if e['type'] == 'room']
        for e in rooms:
            a, b, c, d = rr(e)
            if e.get('kind') == 'zone':
                o.append(rect(X(a), Y(b), (c - a) * k, (d - b) * k, 0.15, '#8a8a8a', 'none', '1.2 0.8'))
        # 실 벽 (회색 띠)
        for e in rooms:
            if e.get('kind') == 'zone':
                continue
            ws = e.get('wallSides') or [True] * 4
            if not any(ws):
                continue
            t = e.get('thickness', P['wallThickness']) / 2
            a, b, c, d = rr(e)
            bands = [(a - t, b - t, c + t, b + t), (c - t, b - t, c + t, d + t), (a - t, d - t, c + t, d + t), (a - t, b - t, a + t, d + t)]
            for i, (p1, q1, p2, q2) in enumerate(bands):
                if ws[i]:
                    o.append(rect(X(p1), Y(q1), (p2 - p1) * k, (q2 - q1) * k, 0.12, '#444', '#c8c8c8'))
        # 외곽 벽
        t = P['wallThickness'] / 2
        for (p1, q1, p2, q2) in [(-t, -t, self.W + t, t), (self.W - t, -t, self.W + t, self.D + t), (-t, self.D - t, self.W + t, self.D + t), (-t, -t, t, self.D + t)]:
            o.append(rect(X(p1), Y(q1), (p2 - p1) * k, (q2 - q1) * k, 0.2, '#222', '#9d9d9d'))
        # 단독 벽 (유리 포함)
        for e in self.E:
            if e['type'] != 'wall':
                continue
            a, b = e['a'], e['b']
            th = e.get('thickness', 150) * k
            if e.get('wallMaterial') == 'glass':
                o.append(line(X(a['x']), Y(a['y']), X(b['x']), Y(b['y']), max(th, 0.5), '#9cc3cf'))
                o.append(line(X(a['x']), Y(a['y']), X(b['x']), Y(b['y']), 0.12, '#24606f'))
            else:
                o.append(line(X(a['x']), Y(a['y']), X(b['x']), Y(b['y']), max(th, 0.4), '#555'))
        # 기둥
        for e in self.E:
            if e['type'] == 'column':
                a, b, c, d = rr(e)
                o.append(rect(X(a), Y(b), (c - a) * k, (d - b) * k, 0.1, '#000', '#000'))
        # 문·창
        o.extend(self._openings(X, Y, k))
        # 기존 오피스/파티 테이블 템플릿 좌석
        for e in rooms:
            for s in e.get('officeSeats') or []:
                rx, ry = e['x'] - e['w'] / 2, e['y'] - e['d'] / 2
                o.append(rect(X(rx + s['x']), Y(ry + s['y']), s['w'] * k, s['d'] * k, 0.15, '#777', '#efefef'))
                ch = s.get('chair')
                if ch:
                    o.append(rect(X(rx + ch['x']), Y(ry + ch['y']), ch['w'] * k, ch['d'] * k, 0.1, '#999', '#f7f7f7', rx=0.4))
        # 가구
        furn = [e for e in self.E if e['type'] == 'furniture' and -1000 < e['x'] < self.W + 1500 and e['y'] < self.D + 2500]
        fboxes = []
        for e in furn:
            code, _ = fu_code(e, self.W)
            new = e.get('name', '').startswith('FU ')
            a, b, c, d = rr(e)
            small = not _ and code is not None
            if new:
                o.append(rect(X(a), Y(b), (c - a) * k, (d - b) * k, 0.22, '#000', '#fff', rx=0.4 if small else 0))
                if not small and min(c - a, d - b) * k > 1.2:
                    o.append(line(X(a), Y(b), X(c), Y(d), 0.06, '#999'))
            else:
                o.append(rect(X(a), Y(b), (c - a) * k, (d - b) * k, 0.15, '#7a7a7a', '#ececec'))
            fboxes.append((X(a), Y(b), X(c), Y(d)))
        # 실 이름 (가구 위, 흰 테두리)
        lab_boxes = []
        if labels:
            for e in rooms:
                nm = clean(e.get('name'))
                if nm == 'OFFICE DESK' and not e.get('officeSeats'):
                    nm = 'OFFICE'
                if not nm or nm.startswith('OFFICE DESK') or nm.startswith('Operation'):
                    continue
                if not (x0 < e['x'] < x1 and y0 < e['y'] < y1):
                    continue
                zone = e.get('kind') == 'zone'
                fs = 2.0 if scale <= 120 else 1.7
                nm = nm.replace('server ( 입구 디스플레이 매립 / 점검구등)', 'server (입구 디스플레이)')
                disp = nm.upper() if not re.search('[가-힣]', nm) else nm
                wlen = len(disp) * fs * (0.62 if not re.search('[가-힣]', disp) else 0.85)
                top_i = Y(e['y'] - e['d'] / 2) + 3.4; bot_i = Y(e['y'] + e['d'] / 2) - 1.6
                cands = [Y(e['y']) + 0.7, top_i, bot_i] if e['d'] * k > 9 else [Y(e['y']) + 0.7]
                ly = cands[0]
                for c in cands:
                    bx = (X(e['x']) - wlen / 2, c - fs, X(e['x']) + wlen / 2, c + 0.5)
                    if not any(bx[0] < q[2] and q[0] < bx[2] and bx[1] < q[3] and q[1] < bx[3] for q in fboxes):
                        ly = c; break
                o.append(text(X(e['x']), ly, disp, fs, 'middle', 500, '#6a6a6a' if zone else '#333',
                              extra='stroke="#fff" stroke-width="0.6" paint-order="stroke"'))
                lab_boxes.append((X(e['x']) - wlen / 2, ly - fs, X(e['x']) + wlen / 2, ly + 0.5))
        o.append('</g>')
        # 태그
        if tags:
            o.extend(self._tags(furn, X, Y, k, clip, fboxes + lab_boxes, (vx, vy, vx + (x1 - x0) * k, vy + (y1 - y0) * k)))
        # 존 하이라이트 (키플랜)
        for (zx0, zy0, zx1, zy1, nm) in zones_hl or []:
            o.append(rect(X(zx0), Y(zy0), (zx1 - zx0) * k, (zy1 - zy0) * k, 0.45, '#d0021b', 'none', '2 1'))
            o.append(rect(X(zx0) + 1, Y(zy0) + 1, len(nm) * 1.55 + 3, 4.4, 0, 'none', '#d0021b'))
            o.append(text(X(zx0) + 2.5, Y(zy0) + 4.3, nm, 2.4, 'start', 700, '#fff'))
        # 그리드 버블 + 치수
        if grid:
            o.extend(self._grid_marks(clip, X, Y, k, vx, vy))
        return ''.join(o)

    def _openings(self, X, Y, k):
        o = []
        P = self.p
        for e in self.E:
            if e['type'] not in ('door', 'window'):
                continue
            h = e['host'].split(':')
            w = e['w']
            if h[0] == 'room':
                r = self.ids.get(h[1])
                if not r:
                    continue
                a, b, c, d = rr(r); s = int(h[2]); t = e['t']
                th = r.get('thickness', P['wallThickness'])
                if s == 0: cx, cy, ux, uy, nx, ny = a + t * (c - a), b, 1, 0, 0, 1
                elif s == 1: cx, cy, ux, uy, nx, ny = c, b + t * (d - b), 0, 1, -1, 0
                elif s == 2: cx, cy, ux, uy, nx, ny = c - t * (c - a), d, -1, 0, 0, -1
                else: cx, cy, ux, uy, nx, ny = a, d - t * (d - b), 0, -1, 1, 0
            elif h[0] == 'edge':
                s = int(h[1]); t = e['t']; th = P['wallThickness']
                Wd, Dd = self.W, self.D
                if s == 0: cx, cy, ux, uy, nx, ny = t * Wd, 0, 1, 0, 0, 1
                elif s == 1: cx, cy, ux, uy, nx, ny = Wd, t * Dd, 0, 1, -1, 0
                elif s == 2: cx, cy, ux, uy, nx, ny = Wd - t * Wd, Dd, -1, 0, 0, -1
                else: cx, cy, ux, uy, nx, ny = 0, Dd - t * Dd, 0, -1, 1, 0
            else:
                wl = self.ids.get(h[0])
                if not wl or wl['type'] != 'wall':
                    continue
                A, B = wl['a'], wl['b']; L = math.hypot(B['x'] - A['x'], B['y'] - A['y']) or 1
                ux, uy = (B['x'] - A['x']) / L, (B['y'] - A['y']) / L; nx, ny = -uy, ux
                cx, cy = A['x'] + e['t'] * (B['x'] - A['x']), A['y'] + e['t'] * (B['y'] - A['y'])
                th = wl.get('thickness', 150)
            # 벽 개구 (흰색)
            p1 = (cx - ux * w / 2, cy - uy * w / 2); p2 = (cx + ux * w / 2, cy + uy * w / 2)
            o.append(line(X(p1[0]), Y(p1[1]), X(p2[0]), Y(p2[1]), max(th * k + 0.3, 0.6), '#fff'))
            if e['type'] == 'window':
                o.append(line(X(p1[0]), Y(p1[1]), X(p2[0]), Y(p2[1]), 0.12, '#24606f'))
                for sgn in (-1, 1):
                    q = th / 2 * sgn
                    o.append(line(X(p1[0] + nx * q), Y(p1[1] + ny * q), X(p2[0] + nx * q), Y(p2[1] + ny * q), 0.1, '#333'))
                continue
            if e.get('openPassage'):
                continue
            if e.get('sliding'):
                q = th * 0.6
                o.append(line(X(p1[0] + nx * q), Y(p1[1] + ny * q), X(p2[0] + nx * q + ux * w * 0.1), Y(p2[1] + ny * q + uy * w * 0.1), 0.25))
                continue
            hinge = p2 if e.get('hingeFlip') else p1
            other = p1 if e.get('hingeFlip') else p2
            sg = -1 if e.get('flip') else 1
            leaf = (hinge[0] + nx * w * sg, hinge[1] + ny * w * sg)
            o.append(line(X(hinge[0]), Y(hinge[1]), X(leaf[0]), Y(leaf[1]), 0.25))
            r = w * k
            # 호: leaf → other
            cross = (leaf[0] - hinge[0]) * (other[1] - hinge[1]) - (leaf[1] - hinge[1]) * (other[0] - hinge[0])
            sweep = 1 if cross > 0 else 0
            o.append(path(f'M{X(leaf[0]):.2f},{Y(leaf[1]):.2f} A{r:.2f},{r:.2f} 0 0 {sweep} {X(other[0]):.2f},{Y(other[1]):.2f}', 0.1, '#333', dash='0.8 0.5'))
        return o

    def _tags(self, furn, X, Y, k, clip, occupied, vbox):
        x0, y0, x1, y1 = clip
        groups = {}
        for e in furn:
            code, tag = fu_code(e, self.W)
            if not code or not tag:
                continue
            if not (x0 <= e['x'] <= x1 and y0 <= e['y'] <= y1):
                continue
            groups.setdefault(code, []).append(e)
        placed = []
        occ = list(occupied)
        o = []
        def free(bx):
            if bx[0] < vbox[0] + 1 or bx[2] > vbox[2] - 1 or bx[1] < vbox[1] + 1 or bx[3] > vbox[3] - 1:
                return False
            for q in occ:
                if bx[0] < q[2] and q[0] < bx[2] and bx[1] < q[3] and q[1] < bx[3]:
                    return False
            return True
        for code, items in sorted(groups.items(), key=lambda t: int(t[0])):
            def base(e):
                m = re.match(r'FU \d+ .*? · (.+)$', e.get('name', ''))
                t = m.group(1) if m else ''
                t = re.sub(r'\s*(\d+(-\d+)?|[북서동남]\d?)$', '', t).strip()
                return re.sub(r'\s*(레인|\d+)$', '', t).strip()
            clusters = []
            for e in sorted(items, key=lambda e: (e['y'], e['x'])):
                for c in clusters:
                    if (base(e) and base(e) == base(c[0])) or any(math.hypot(e['x'] - f['x'], e['y'] - f['y']) < 4200 for f in c):
                        c.append(e); break
                else:
                    clusters.append([e])
            for c in clusters:
                # 대표: 클러스터 중심에 가장 가까운 가구
                mx = sum(f['x'] for f in c) / len(c); my = sum(f['y'] for f in c) / len(c)
                rep = min(c, key=lambda f: math.hypot(f['x'] - mx, f['y'] - my))
                a, b, cc, d = rr(rep)
                px, py = X(rep['x']), Y(rep['y'])
                _, tw = fu_tag(0, 0, code)
                best = None
                for dist in (4, 7, 10, 14, 18):
                    for ang in (-45, -135, 45, 135, 0, 180, -90, 90, -20, -160, 20, 160):
                        ex = X(cc) if math.cos(math.radians(ang)) > 0.1 else (X(a) if math.cos(math.radians(ang)) < -0.1 else px)
                        ey = Y(d) if math.sin(math.radians(ang)) > 0.1 else (Y(b) if math.sin(math.radians(ang)) < -0.1 else py)
                        tx = ex + dist * math.cos(math.radians(ang)); ty = ey + dist * math.sin(math.radians(ang))
                        bx = (tx - (tw if math.cos(math.radians(ang)) < -0.1 else 0) - 0.4, ty - 2.3,
                              tx + (0 if math.cos(math.radians(ang)) < -0.1 else tw) + 0.4, ty + 2.3)
                        if free(bx):
                            best = (tx, ty, bx); break
                    if best:
                        break
                if not best:
                    tx, ty = X(cc) + 3, Y(b) - 4
                    best = (tx, ty, (tx, ty - 2.3, tx + tw, ty + 2.3))
                tx, ty, bx = best
                lx = bx[0] + 0.4
                # 리더: 가구 가장자리 → 태그 가장 가까운 변
                ax = min(max(tx, X(a)), X(cc)); ay = min(max(ty, Y(b)), Y(d))
                ex = bx[0] + 0.4 if tx >= px else bx[2] - 0.4
                o.append(leader(ax, ay, ex, ty))
                g, _ = fu_tag(lx, ty, code)
                o.append(g)
                occ.append(bx)
        return o

    def _grid_marks(self, clip, X, Y, k, vx, vy):
        x0, y0, x1, y1 = clip
        o = []
        xs = [(gx, nm) for gx, nm in GRID_X if x0 <= gx <= x1]
        ys = [(gy, nm) for gy, nm in GRID_Y if y0 <= gy <= y1]
        top = vy - 4; left = vx - 4
        for gx, nm in xs:
            o.append(circle(X(gx), top - 2.2, 2.2, 0.18)); o.append(text(X(gx), top - 1.5, nm, 1.9, 'middle'))
            o.append(line(X(gx), top, X(gx), vy, 0.1, '#777'))
        for gy, nm in ys:
            o.append(circle(left - 2.2, Y(gy), 2.2, 0.18)); o.append(text(left - 2.2, Y(gy) + 0.7, nm, 1.9, 'middle'))
            o.append(line(left, Y(gy), vx, Y(gy), 0.1, '#777'))
        # 치수 (그리드 간)
        for i in range(len(xs) - 1):
            o.append(hdim(X(xs[i][0]), X(xs[i + 1][0]), top - 7, fmt(xs[i + 1][0] - xs[i][0])))
        for i in range(len(ys) - 1):
            o.append(vdim(Y(ys[i][0]), Y(ys[i + 1][0]), left - 7, fmt(ys[i + 1][0] - ys[i][0])))
        return o

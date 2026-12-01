"""제작 가구 상세도 (TOP / FRONT / SIDE + SPEC). 로컬 mm 좌표 DSL → 종이 mm."""
from draw_common import *

MAT = {
    'AM-01': 'APP. ARTIFICIAL MARBLE FIN. (그레이)', 'AM-02': 'APP. ARTIFICIAL MARBLE FIN. (화이트)',
    'AM-03': 'APP. ARTIFICIAL MARBLE FIN. (옐로)', 'LE-14': 'APP. LEATHERETTE FIN. (옐로)',
    'PT-01': 'APP. PAINT FIN. (지정색)', 'PT-02': 'APP. PAINT FIN. (블랙)', 'GL-01': 'TEMPERED GLASS 8T',
    'AC-01': 'CLEAR ACRYLIC 10T', 'ST-01': 'STEEL, POWDER COATING (지정색)', 'NT-01': 'SAFETY NET (지정색)',
    'CU-01': 'CUSHION 50T + LEATHERETTE', 'SS-01': 'STAINLESS FAUCET / FITTING',
    'ST-02': 'LIGHT BOX : THK.1.6MM STL PLATE (마그네틱 부착)',
}

DEFS = '''<defs>
<pattern id="hc" width="3.2" height="3.2" patternUnits="userSpaceOnUse"><circle cx="0.8" cy="0.8" r="0.22" fill="#777"/><circle cx="2.4" cy="2.4" r="0.22" fill="#777"/></pattern>
<pattern id="hg" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="4" stroke="#8fb4c0" stroke-width="0.15"/></pattern>
<pattern id="hn" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0,0 L3,0 M0,0 L0,3" stroke="#888" stroke-width="0.12"/></pattern>
<pattern id="hs" width="1.4" height="1.4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="1.4" stroke="#333" stroke-width="0.12"/></pattern>
<pattern id="hm" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="1.4" cy="1.9" r="0.2" fill="#aaa"/><circle cx="4.9" cy="5.1" r="0.18" fill="#bbb"/></pattern>
</defs>'''

STY = {'o': (0.3, '#000', 'none', None), 'i': (0.15, '#222', 'none', None), 'h': (0.13, '#444', 'none', '1 0.6'),
       'g': (0.15, '#24606f', 'url(#hg)', None), 'c': (0.25, '#000', 'url(#hc)', None), 'n': (0.15, '#333', 'url(#hn)', None),
       'm': (0.25, '#000', 'url(#hm)', None), 'f': (0.15, '#333', '#e9e9e9', None), 'k': (0.15, '#000', '#333', None),
       'w': (0.25, '#000', '#fff', None), 's': (0.22, '#000', 'url(#hs)', None)}

class V:
    def __init__(self, ox, oy, s, up):
        self.ox, self.oy, self.k, self.up = ox, oy, 1.0 / s, up
    def x(self, u): return self.ox + u * self.k
    def y(self, v): return self.oy - v * self.k if self.up else self.oy + v * self.k

def render(prims, v):
    o = []
    for p in prims:
        t = p[0]
        if t == 'R':
            _, u1, v1, u2, v2, kd = p[:6]
            sw, c, fill, da = STY[kd]
            X1, X2 = sorted((v.x(u1), v.x(u2))); Y1, Y2 = sorted((v.y(v1), v.y(v2)))
            rx = p[6] * v.k if len(p) > 6 else 0
            o.append(rect(X1, Y1, X2 - X1, Y2 - Y1, sw, c, fill, da, rx=rx))
        elif t == 'L':
            _, u1, v1, u2, v2, kd = p
            sw, c, _, da = STY[kd]
            o.append(line(v.x(u1), v.y(v1), v.x(u2), v.y(v2), sw, c, da))
        elif t == 'C':
            _, u, w, r, kd = p
            sw, c, fill, da = STY[kd]
            o.append(circle(v.x(u), v.y(w), r * v.k, sw, c, fill))
        elif t == 'P':
            _, pts, kd = p
            sw, c, fill, da = STY[kd]
            o.append(path('M' + ' L'.join(f'{v.x(a):.2f},{v.y(b):.2f}' for a, b in pts) + ' Z', sw, c, fill, da))
        elif t == 'T':
            _, u, w, s = p
            o.append(text(v.x(u), v.y(w), s, 1.6, 'middle', fill='#333'))
    return ''.join(o)

def dims(ds, v, ext):
    """ds: ('H', u1, u2, v_ref, lvl) 아래(+)/위(-) ; ('V', v1, v2, u_ref, lvl) 오른쪽(+)/왼쪽(-)."""
    o = []
    umin, umax, vmin, vmax = ext
    for d in ds:
        if d[0] == 'H':
            _, u1, u2, side, lvl = d
            if side == 'b':
                yb = max(v.y(vmin), v.y(vmax)); y = yb + 5 + 4.5 * lvl
            else:
                yb = min(v.y(vmin), v.y(vmax)); y = yb - 5 - 4.5 * lvl
            o.append(hdim(v.x(u1), v.x(u2), y, fmt(abs(u2 - u1)), ext_from=yb + (1 if side == 'b' else -1)))
        else:
            _, v1, v2, side, lvl = d
            if side == 'r':
                xb = v.x(umax); x = xb + 5 + 4.5 * lvl
            else:
                xb = v.x(umin); x = xb - 5 - 4.5 * lvl
            o.append(vdim(v.y(v1), v.y(v2), x, fmt(abs(v2 - v1)), ext_from=xb + (1 if side == 'r' else -1)))
    return ''.join(o)

def mats(ms, v, cell_bottom, obj_bottom=None):
    o = []
    for i, (u, w, code) in enumerate(ms):
        px, py = v.x(u), v.y(w)
        base = min((obj_bottom or cell_bottom) + 16, cell_bottom - 4 - (len(ms) - 1) * 4.2)
        ty = base + i * 4.2
        tx = px - 4
        o.append(line(px, py, px, ty, 0.12) + line(px, ty, tx + 0.6, ty, 0.12) + circle(px, py, 0.35, 0.1, '#111', '#111'))
        o.append(mat_tag(tx - 0, ty, code, MAT[code]).replace(f'x="{tx:.2f}"', f'x="{tx:.2f}"'))
    return ''.join(o)

STD = [5, 10, 15, 20, 25, 30, 40, 50, 60]

# ─────────── 가구 정의 ───────────
def counter(W, D, H, glass=0, drawers=True):
    top = 30; kick = 50
    T = [('R', 0, 0, W, D, 'm', 20), ('L', 0, 50, W, 50, 'h')]
    if glass:
        T.append(('R', W - glass, 60, W - 20, D - 60, 'g'))
    F = [('R', 0, H - top, W, H, 'm'), ('R', 0, kick, W, H - top, 'o'), ('R', 50, 0, W - 50, kick, 'f')]
    if glass:
        F += [('R', W - glass, kick + 450, W - 30, H - top - 20, 'g'), ('L', W - glass, kick, W - glass, H - top, 'i')]
    S = [('R', 0, H - top, D, H, 'm'), ('R', 0, kick, D - 50, H - top, 'o'), ('R', 50, 0, D - 100, kick, 'f'),
         ('L', 0, H - 250, D - 50, H - 250, 'h')]
    R = [('R', 0, H - top, W, H, 'm'), ('R', 0, kick, W, H - top, 'o')]
    n = max(2, int((W - 400) // 650))
    dw = (W - 400) / n
    if drawers:
        for i in range(n):
            R.append(('R', 200 + i * dw, H - top - 200, 200 + (i + 1) * dw, H - top, 'i'))
            R.append(('T', 200 + (i + 0.5) * dw, H - top - 115, 'DRAWER'))
        R += [('L', 200, kick, 200, H - top, 'i'), ('L', W - 200, kick, W - 200, H - top, 'i'),
              ('L', 200, kick, W - 200, H - top - 200, 'h'), ('L', 200, H - top - 200, W - 200, kick, 'h')]
    dimsT = [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)]
    dimsF = [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 1), ('V', 0, kick, 'r', 0), ('V', H - top, H, 'r', 0)]
    if glass:
        dimsF.append(('H', W - glass, W, 't', 0))
    dimsS = [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0)]
    dimsR = [('H', 0, W, 'b', 0)] + ([('H', 200, 200 + dw, 't', 0)] if drawers else [])
    mF = [(W * 0.3, H - 15, 'AM-01'), (W * 0.5, H * 0.5, 'PT-01')] + ([(W - glass / 2, H * 0.6, 'GL-01')] if glass else [])
    return dict(W=W, D=D, H=H, views=[('TOP VIEW', T, dimsT, [(W * 0.4, D * 0.5, 'AM-01')]),
                                      ('SIDE VIEW', S, dimsS, []),
                                      ('FRONT VIEW (고객측)', F, dimsF, mF),
                                      ('REAR VIEW (운영자측)', R, dimsR, [])])

def bench(L=2000, D=450, H=450):
    T = [('R', 0, 0, L, D, 'c', 10)]
    F = [('R', 0, 0, L, H, 'c', 10)]
    S = [('R', 0, 0, D, H, 'o', 10), ('R', 25, 25, D - 25, H - 60, 'i'), ('R', 9, H - 59, D - 9, H - 9, 'c'),
         ('T', D / 2, H / 2 - 20, '9T 합판 박스')]
    return dict(W=L, D=D, H=H, views=[('TOP VIEW', T, [('H', 0, L, 't', 0), ('V', 0, D, 'l', 0)], [(L * 0.35, D / 2, 'LE-14')]),
                                      ('SECTION VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0), ('V', H - 59, H, 'r', 1)], [(D / 2, H - 30, 'CU-01')]),
                                      ('FRONT VIEW', F, [('H', 0, L, 'b', 0), ('V', 0, H, 'r', 0)], [(L * 0.35, H / 2, 'LE-14')]), None])

def cubby(W, D, H, cols, shoe=0, hanger=True):
    cw = W / cols; plinth = 50; top_shelf = 400
    F = [('R', 0, 0, W, H, 'o'), ('R', 0, 0, W, plinth, 'f')]
    for i in range(1, cols):
        F.append(('L', i * cw, plinth, i * cw, H, 'i'))
    F.append(('L', 0, H - top_shelf, W, H - top_shelf, 'i'))
    if shoe:
        F.append(('L', 0, plinth + shoe, W, plinth + shoe, 'i'))
        for i in range(cols):
            F.append(('T', (i + 0.5) * cw, plinth + shoe / 2 - 20, 'SHOE'))
    if hanger:
        for i in range(cols):
            F.append(('L', i * cw + 60, H - top_shelf - 80, (i + 1) * cw - 60, H - top_shelf - 80, 'h'))
            F.append(('T', (i + 0.5) * cw, (H - top_shelf + plinth + shoe) / 2, 'HANGER'))
    T = [('R', 0, 0, W, D, 'o')] + [('L', i * cw, 0, i * cw, D, 'h') for i in range(1, cols)]
    S = [('R', 0, 0, D, H, 'o'), ('R', 0, 0, D, plinth, 'f'), ('L', 0, H - top_shelf, D, H - top_shelf, 'i'),
         ('C', D / 2, H - top_shelf - 80, 15, 'i')] + ([('L', 0, plinth + shoe, D, plinth + shoe, 'i')] if shoe else [])
    dF = [('H', 0, W, 'b', 0), ('H', 0, cw, 't', 0), ('V', 0, H, 'r', 1), ('V', H - top_shelf, H, 'r', 0), ('V', 0, plinth, 'r', 0)]
    if shoe:
        dF.append(('V', plinth, plinth + shoe, 'l', 0))
    return dict(W=W, D=D, H=H, views=[('TOP VIEW', T, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)], []),
                                      ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0)], []),
                                      ('FRONT VIEW', F, dF, [(cw * 0.5, H - 200, 'PT-01')]), None])

def table(L, D, H, stools=0, stool_d=380, stool_h=450):
    top = 30; leg = 60
    T = [('R', 0, 0, L, D, 'o')]
    F = [('R', 0, H - top, L, H, 'o'), ('R', 40, 0, 40 + leg, H - top, 'o'), ('R', L - 40 - leg, 0, L - 40, H - top, 'o')]
    if L > 2400:
        F.append(('R', L / 2 - leg / 2, 0, L / 2 + leg / 2, H - top, 'o'))
    S = [('R', 0, H - top, D, H, 'o'), ('R', D / 2 - leg / 2, 0, D / 2 + leg / 2, H - top, 'o')]
    if stools:
        pitch = L / stools
        for i in range(stools):
            T.append(('C', (i + 0.5) * pitch, D + 250, stool_d / 2, 'h'))
            F.append(('R', (i + 0.5) * pitch - stool_d / 2, 0, (i + 0.5) * pitch + stool_d / 2, stool_h, 'h'))
        S.append(('R', D + 60, 0, D + 60 + stool_d, stool_h, 'h'))
    dS = [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0)] + ([('V', 0, stool_h, 'l', 0)] if stools else [])
    return dict(W=L, D=D + (500 if stools else 0), H=H,
                views=[('TOP VIEW', T, [('H', 0, L, 't', 0), ('V', 0, D, 'l', 0)], [(L * 0.3, D / 2, 'AM-02')]),
                       ('SIDE VIEW', S, dS, []),
                       ('FRONT VIEW', F, [('H', 0, L, 'b', 0), ('V', 0, H, 'r', 0)], [(70, H * 0.4, 'ST-01')]), None])

def fence_cushion(L=2000, T_=150, H=900):
    T = [('R', 0, 0, L, T_, 'c', 20)]
    F = [('R', 0, 0, L, H, 'c', 40)]
    S = [('R', 0, 0, T_, H, 'o', 30), ('R', 30, 0, T_ - 30, H - 40, 'i'), ('T', T_ / 2, H / 2, 'CORE')]
    return dict(W=L, D=T_, H=H, views=[('TOP VIEW', T, [('H', 0, L, 't', 0), ('V', 0, T_, 'l', 0)], []),
                                       ('SECTION VIEW', S, [('H', 0, T_, 'b', 0), ('V', 0, H, 'r', 0)], [(T_ / 2, H * 0.7, 'CU-01')]),
                                       ('FRONT VIEW (1 모듈)', F, [('H', 0, L, 'b', 0), ('V', 0, H, 'r', 0)], [(L * 0.4, H / 2, 'LE-14')]), None])

def fence_steel(L=2400, H=1200, net=True):
    p = 50
    F = [('R', 0, 0, p, H, 'w'), ('R', L - p, 0, L, H, 'w'), ('R', 0, H - 40, L, H, 'o'), ('R', 0, 80, L, 120, 'o'),
         ('R', 0, H, p, H + 30, 'k'), ('R', L - p, H, L, H + 30, 'k')]
    if net:
        F.append(('R', p + 30, 150, L - p - 30, H - 70, 'n'))
    T = [('C', p / 2, 30, p / 2, 'o'), ('C', L - p / 2, 30, p / 2, 'o'), ('L', p, 30, L - p, 30, 'o')]
    S = [('R', 0, 0, p, H, 'w'), ('R', -10, H, p + 10, H + 30, 'k'), ('R', -20, 0, p + 20, 10, 'f')]
    return dict(W=L, D=60, H=H + 30, views=[('TOP VIEW', T, [('H', 0, L, 't', 0)], []),
                                            ('SIDE VIEW', S, [('V', 0, H + 30, 'r', 0)], []),
                                            ('FRONT VIEW (1 모듈)', F, [('H', 0, L, 'b', 0), ('V', 0, H + 30, 'r', 0), ('V', 80, 120, 'l', 0)],
                                             [(L * 0.5, H * 0.5, 'NT-01'), (p / 2, H * 0.3, 'ST-01'), (L - p / 2, H + 15, 'CU-01')]), None])

def trough(W, D, H, taps=3, kind='sink'):
    kick = 80; top = 50
    T = [('R', 0, 0, W, D, 'm', 30), ('R', 120, 150, W - 120, D - 200, 'o', 60)]
    for i in range(taps):
        T.append(('C', W * (i + 0.5) / taps, 90, 30, 'k'))
    F = [('R', 0, H - top, W, H, 'm'), ('R', 0, kick, W, H - top, 'o'), ('R', 50, 0, W - 50, kick, 'f'),
         ('L', 120, H - top - 150, W - 120, H - top - 150, 'h')]
    for i in range(1, taps):
        F.append(('L', W * i / taps, kick, W * i / taps, H - top - 160, 'i'))
    for i in range(taps):
        cx = W * (i + 0.5) / taps
        F += [('R', cx - 15, H, cx + 15, H + 180, 'o'), ('R', cx - 15, H + 150, cx + 120, H + 180, 'o')]
    S = [('R', 0, H - top, D, H, 'm'), ('R', 0, kick, D, H - top, 'o'), ('R', 50, 0, D - 50, kick, 'f'),
         ('R', 150, H - 200, D - 200, H, 'h'), ('R', 75, H, 105, H + 180, 'o')]
    mc = 'AM-03' if kind == 'sink' else 'PT-02'
    return dict(W=W, D=D, H=H + 180, views=[('TOP VIEW', T, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)], [(W * 0.25, D * 0.5, mc), (W / taps / 2, 90, 'SS-01')]),
                                            ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0)], []),
                                            ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 0), ('V', 0, kick, 'l', 0)], [(W * 0.4, H * 0.5, mc)]), None])

def airgun(W, D, H, guns=4, back=1250):
    kick = 80
    T = [('R', 0, 0, W, D, 'o'), ('R', 0, 0, W, 60, 'f')]
    F = [('R', 0, kick, W, H, 'o'), ('R', 50, 0, W - 50, kick, 'f'), ('R', 0, H, W, back, 'o')]
    for i in range(guns):
        cx = W * (i + 0.5) / guns
        T.append(('C', cx, 200, 60, 'i'))
        F += [('R', cx - 60, back - 300, cx + 60, back - 180, 'k'), ('L', cx, back - 300, cx, H + 120, 'i'),
              ('R', cx - 40, H + 40, cx + 40, H + 160, 'o')]
        F.append(('L', cx - W / guns / 2 + 30, kick + 20, cx - W / guns / 2 + 30, H - 20, 'i') if i else ('L', 0, 0, 0, 0, 'i'))
    S = [('R', 0, kick, D, H, 'o'), ('R', 50, 0, D - 50, kick, 'f'), ('R', 0, H, 60, back, 'o'), ('R', 60, back - 300, 180, back - 180, 'k')]
    return dict(W=W, D=D, H=back, views=[('TOP VIEW', T, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)], []),
                                         ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0), ('V', H, back, 'r', 0)], []),
                                         ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 0), ('V', 0, back, 'r', 1)],
                                          [(W * 0.2, H * 0.5, 'PT-02'), (W * 0.62, back - 240, 'SS-01')]), None])

def diaper(W, D, H):
    kick = 80; rail = 100
    T = [('R', 0, 0, W, D, 'o'), ('R', 40, 40, W - 40, D - 40, 'c', 40), ('R', 0, 0, W, 30, 'f'), ('R', 0, 0, 30, D, 'f'), ('R', W - 30, 0, W, D, 'f')]
    F = [('R', 0, kick, W, H, 'o'), ('R', 50, 0, W - 50, kick, 'f'), ('R', 0, H, 30, H + rail, 'o'), ('R', W - 30, H, W, H + rail, 'o'),
         ('R', 30, H, W - 30, H + 60, 'c'), ('L', W / 2, kick + 20, W / 2, H - 50, 'i'), ('R', 30, kick + 20, W - 30, H - 50, 'i')]
    S = [('R', 0, kick, D, H, 'o'), ('R', 50, 0, D - 50, kick, 'f'), ('R', 0, H, 30, H + rail, 'o'), ('R', 30, H, D, H + 60, 'c')]
    return dict(W=W, D=D, H=H + rail, views=[('TOP VIEW', T, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)], [(W * 0.5, D * 0.5, 'CU-01')]),
                                             ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0), ('V', H, H + rail, 'r', 1)], []),
                                             ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 0)], [(W * 0.25, H * 0.5, 'AM-02')]), None])

def vanity(W, D, H):
    kick = 80; top = 30
    T = [('R', 0, 0, W, D, 'm', 20), ('R', 100, 120, 600, D - 120, 'o', 120), ('C', 350, 70, 25, 'k'), ('C', W - 300, D / 2, 100, 'o')]
    F = [('R', 0, H - top, W, H, 'm'), ('R', 0, kick, W, H - top, 'o'), ('R', 50, 0, W - 50, kick, 'f'),
         ('L', 700, kick, 700, H - top, 'i'), ('L', 700 + (W - 700) / 2, kick, 700 + (W - 700) / 2, H - top, 'i'),
         ('R', 100, H - top - 180, 600, H - top, 'h'), ('R', 340, H, 360, H + 200, 'o')]
    S = [('R', 0, H - top, D, H, 'm'), ('R', 0, kick, D, H - top, 'o'), ('R', 50, 0, D - 50, kick, 'f'), ('R', 120, H - 200, D - 120, H, 'h')]
    return dict(W=W, D=D, H=H + 200, views=[('TOP VIEW', T, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0), ('H', 100, 600, 'b', 0)], [(W - 300, D / 2, 'PT-01')]),
                                            ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0)], []),
                                            ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 0)], [(W * 0.15, H - 15, 'AM-02'), (W * 0.7, H * 0.5, 'PT-01')]), None])

def drawing_table(W, D, H):
    top = 30; apron = 140; leg = 50
    T = [('R', 0, 0, W, D, 'o'), ('R', 150, D / 2 - 160, W - 150, D / 2 + 160, 'f'), ('T', W / 2, D / 2 + 30, 'LIGHT BOX')]
    F = [('R', 0, H - top, W, H, 'o'), ('R', 0, H - top - apron, W, H - top, 'o')]
    n = 6
    for i in range(n):
        F.append(('R', 60 + i * (W - 120) / n + 10, H - top - apron + 15, 60 + (i + 1) * (W - 120) / n - 10, H - top - 15, 'i'))
    F += [('R', 20, 0, 20 + leg, H - top - apron, 'o'), ('R', W - 20 - leg, 0, W - 20, H - top - apron, 'o'),
          ('R', W / 2 - 300, 120, W / 2 + 300, 380, 'o'), ('T', W / 2, 230, 'TOOL BOX'), ('T', W / 2, H - top - 60, '6칸 종이보관함')]
    S = [('R', 0, H - top, D, H, 'o'), ('R', 0, H - top - apron, D, H - top, 'o'), ('R', 20, 0, 20 + leg, H - top - apron, 'o'),
         ('R', D - 20 - leg, 0, D - 20, H - top - apron, 'o'), ('R', D / 2 - 160, H - top - 60, D / 2 + 160, H - top, 'h')]
    return dict(W=W, D=D, H=H, views=[('TOP VIEW', T, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)], [(W * 0.2, D * 0.3, 'PT-01')]),
                                      ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0), ('V', H - top - apron, H, 'r', 1)], []),
                                      ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 0)], [(35, 200, 'ST-01')]), None])

def kiosk(W, D, H):
    F = [('R', 0, 0, W, H, 'o'), ('R', 0, 0, W, 60, 'f'), ('R', W / 2 - 300, 900, W / 2 + 300, 1260, 'k'), ('T', W / 2, 1060, 'DISPLAY'),
         ('C', W / 2, 1380, 20, 'k'), ('T', W / 2, 1440, 'CAMERA'), ('R', 60, 460, W - 60, 760, 'i'), ('T', W / 2, 600, '도안 보관함'),
         ('R', 60, 100, W - 60, 420, 'i'), ('T', W / 2, 250, 'PC 보관함 (통풍구)')]
    for i in range(6):
        F.append(('L', 120 + i * 40, 140, 120 + i * 40, 200, 'i'))
    T = [('R', 0, 0, W, D, 'o'), ('L', 0, D - 40, W, D - 40, 'h')]
    S = [('R', 0, 0, D, H, 'o'), ('R', 0, 0, D, 60, 'f'), ('R', D - 40, 900, D, 1260, 'k')]
    return dict(W=W, D=D, H=H, views=[('TOP VIEW', T, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)], []),
                                      ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0), ('V', 900, 1260, 'l', 0)], []),
                                      ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 0), ('V', 0, 900, 'l', 0)], [(80, 300, 'ST-01')]), None])

def stand(W, D, H):
    p = 50; base = 250
    F = [('R', 0, 0, p, H, 'o'), ('R', W - p, 0, W, H, 'o'), ('R', 0, H - p, W, H, 'o'), ('R', p, 0, W - p, base, 'o'),
         ('R', p, base, W - p, H - p, 'g'), ('T', W / 2, base / 2, 'TOOL BOX')]
    T = [('R', 0, 0, W, D, 'o', 30), ('R', 0, D / 2 - 15, W, D / 2 + 15, 'g')]
    S = [('R', 0, 0, D, base, 'o'), ('R', D / 2 - 25, base, D / 2 + 25, H, 'o'), ('R', D / 2 - 5, base, D / 2 + 5, H - p, 'g')]
    return dict(W=W, D=D, H=H, views=[('TOP VIEW', T, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)], []),
                                      ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0), ('V', 0, base, 'r', 1)], [(D / 2, H * 0.6, 'AC-01')]),
                                      ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 0)], [(25, H * 0.5, 'ST-01'), (W * 0.6, H * 0.6, 'AC-01')]), None])

def kiosk22(W, D, H):
    front_h = H - 220
    S = [('R', 0, 0, D, 60, 'f'), ('L', 0, 60, 0, H, 'o'), ('L', D, 60, D, front_h, 'o'), ('L', 0, H, D, front_h, 'o'),
         ('L', 0, 60, D, 60, 'o'), ('L', 60, H - 15, D - 60, front_h + 15, 'k'), ('R', 40, 120, D - 40, 520, 'i'), ('T', D / 2, 300, 'PC 보관함')]
    F = [('R', 0, 0, W, 60, 'f'), ('R', 0, 60, W, front_h, 'o'), ('R', 0, front_h, W, H, 'o'),
         ('R', (W - 476) / 2, front_h + 15, (W + 476) / 2, H - 15, 'k'), ('T', W / 2, front_h + 90, '22" DISPLAY (경사)'),
         ('R', 40, 120, W - 40, 520, 'i'), ('C', W / 2, 650, 15, 'o')]
    T_ = [('R', 0, 0, W, D, 'o'), ('R', (W - 476) / 2, 60, (W + 476) / 2, D - 60, 'k'), ('T', W / 2, D / 2 + 20, 'DISPLAY')]
    return dict(W=W, D=D, H=H, views=[('TOP VIEW', T_, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0)], []),
                                      ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'l', 0), ('V', 0, front_h, 'r', 0)], []),
                                      ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 0)], [(60, 300, 'PT-01')]), None])

def kiosk55(W, D, H):
    """55\" 세로형 스탠딩 키오스크: 화면 약 685 × 1,218 (16:9 세로)."""
    sw, sh = 685, 1218
    top = H - 80; bot = top - sh
    F = [('R', 0, 0, W, 60, 'f'), ('R', 0, 60, W, H, 'o'), ('R', (W - sw) / 2, bot, (W + sw) / 2, top, 'k'),
         ('T', W / 2, (bot + top) / 2, '55" DISPLAY (세로)'), ('R', 120, 80, W - 120, bot - 30, 'i'), ('T', W / 2, (80 + bot) / 2 - 10, 'SPEAKER')]
    S = [('R', 0, 0, D, 60, 'f'), ('R', 0, 60, D, H, 'o'), ('R', D - 40, bot, D, top, 'k'),
         ('R', 40, 300, 160, 1300, 'h'), ('T', 100, 1340, '후면 점검구'), ('T', 100, 250, '(PC·전원)')]
    R_ = [('R', 0, 0, W, 60, 'f'), ('R', 0, 60, W, H, 'o'), ('R', 100, 300, W - 100, 1300, 'i'), ('T', W / 2, 800, 'REAR ACCESS PANEL (PC·전원)'),
          ('C', W - 160, 800, 15, 'o')]
    for i in range(6):
        R_.append(('L', 200 + i * 40, 1180, 200 + i * 40, 1260, 'i'))
    T_ = [('R', 0, 0, W, D, 'o'), ('R', (W - sw) / 2, D - 40, (W + sw) / 2, D, 'k')]
    return dict(W=W, D=D, H=H, views=[('TOP VIEW', T_, [('H', 0, W, 't', 0), ('V', 0, D, 'l', 0), ('H', (W - sw) / 2, (W + sw) / 2, 'b', 0)], []),
                                      ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 0)], []),
                                      ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('H', (W - sw) / 2, (W + sw) / 2, 't', 0), ('V', 0, H, 'r', 1), ('V', bot, top, 'r', 0), ('V', 0, bot, 'l', 0)],
                                       [(60, 300, 'PT-01')]),
                                      ('REAR VIEW', R_, [('H', 0, W, 'b', 0), ('V', 300, 1300, 'r', 0)], [])])

def sketch_table(L, D=800, H=700, cab=250):
    """별내 스케치북-01(라이트박스 양면 테이블) + 끝단 스케치북-02(6칸 종이보관함 800×250×600)."""
    lb0, lb1 = D / 2 - 80, D / 2 + 80          # 라이트박스 160
    edge, top_c, th = 350, 400, 30              # 경사 상판: 바깥 350 → 중앙 400
    T = [('R', 0, 0, L, D, 'o'), ('R', 0, 0, cab, D, 'f'), ('T', cab / 2, D / 2, '종이보관함'),
         ('R', cab + 50, lb0, L - 50, lb1, 'f'), ('T', (cab + L) / 2, D / 2 + 25, 'LIGHT BOX (CRAYON BOX 매입)'),
         ('R', L - 50, 0, L, D, 'i'), ('L', cab, 0, cab, D, 'i')]
    F = [('R', 0, 0, cab, 600, 'o'), ('R', L - 50, 0, L, H, 'o'), ('R', cab, edge, L - 50, edge + 50, 'o'),
         ('R', cab + 50, edge + 50, L - 50, H - 50, 'i'), ('R', cab + 30, H - 50, L - 30, H, 'o'),
         ('L', cab, 0, L - 50, edge, 'h'), ('L', cab, edge, L - 50, 0, 'h'), ('T', (cab + L) / 2, H - 160, 'LIGHT BOX')]
    S = [('R', 0, 0, D, 600, 'o'), ('R', 0, 0, D, 120, 'f')]
    for r in range(3):
        y0 = 120 + r * 160
        S += [('R', 50, y0, 50 + 330, y0 + 120, 'i'), ('R', 420, y0, 750, y0 + 120, 'i')]
    S += [('R', lb0, 600, lb1, H - 50, 'o'), ('R', lb0 - 20, H - 50, lb1 + 20, H, 'o'), ('T', D / 2, 60, '6칸 종이보관함')]
    X = [('P', [(0, edge), (lb0, top_c), (lb0, top_c - th), (0, edge - th)], 's'),
         ('P', [(D, edge), (lb1, top_c), (lb1, top_c - th), (D, edge - th)], 's'),
         ('R', lb0, edge, lb1, H - 50, 'o'), ('R', lb0 - 20, H - 50, lb1 + 20, H, 's'), ('R', lb0 + 15, H - 45, lb1 - 15, H - 10, 'i'),
         ('R', lb0 + 10, edge + 10, lb1 - 10, edge + 80, 'i'), ('T', D / 2, edge + 50, 'CRAYON'), ('T', D / 2, H - 140, 'LED'),
         ('R', 0, 0, 40, edge - th, 'h'), ('R', D - 40, 0, D, edge - th, 'h'), ('C', 8, edge - 3, 6, 'k'), ('C', D - 8, edge - 3, 6, 'k')]
    return dict(W=L, D=D, H=H, views=[
        ('TOP VIEW', T, [('H', 0, L, 't', 0), ('H', 0, cab, 't', 1), ('V', 0, D, 'l', 0), ('V', lb0, lb1, 'r', 0)], [(L * 0.6, D / 2, 'ST-02'), (L * 0.3, 120, 'PT-01')]),
        ('SIDE VIEW (종이보관함면)', S, [('H', 0, D, 'b', 0), ('H', 50, 380, 't', 0), ('V', 0, 600, 'l', 0), ('V', 0, H, 'r', 1), ('V', 120, 240, 'r', 0)], [(200, 300, 'PT-01')]),
        ('FRONT VIEW', F, [('H', 0, L, 'b', 0), ('V', 0, H, 'r', 1), ('V', 0, edge, 'r', 0), ('V', 0, 600, 'l', 0)], [(L * 0.55, H - 25, 'ST-02'), (L - 25, 300, 'PT-01')]),
        ('SECTION / LIGHTING BOX SECTION', X, [('H', 0, D, 'b', 0), ('H', lb0, lb1, 't', 0), ('H', lb0 - 20, lb1 + 20, 't', 1), ('V', 0, edge, 'l', 0), ('V', 0, H, 'r', 1), ('V', H - 50, H, 'r', 0)],
         [(D / 2, H - 25, 'ST-02'), (150, edge - 10, 'PT-01')])])

def sketch_kiosk(W=860, D=400, Hm=350, base=550):
    """별내 스케치북-03 모듈(터치모니터 + 스캐너, 860×400×350) + 하부 도안 보관함 베이스."""
    H = base + Hm; m = base
    T = [('R', 0, 0, W, D, 'o'), ('L', 33, 35, 33, D - 35, 'i'), ('L', W - 33, 35, W - 33, D - 35, 'i'),
         ('L', 33, 35, W - 33, 35, 'i'), ('L', 33, D - 35, W - 33, D - 35, 'i'), ('L', 515, 35, 515, D - 35, 'i'),
         ('R', 45, 50, 505, 95, 'i'), ('R', 120, 170, 420, 300, 'i'), ('L', 120, 170, 420, 300, 'i'), ('L', 120, 300, 420, 170, 'i'),
         ('T', 270, 245, 'TOUCH MONITOR'), ('R', 525, 45, 815, 95, 'i'), ('R', 530, 110, 812, 355, 'g'), ('T', 671, 225, 'SCANNER'), ('T', 671, 260, '297×210 종이 위치')]
    F = [('R', 30, 0, W - 30, 50, 'f'), ('R', 0, 50, W, base, 'o'), ('R', 60, 120, W - 60, base - 60, 'g'), ('T', W / 2, 300, '도안 보관함 (조명)'),
         ('R', 0, m, W, H, 'o'), ('L', 33, H - 40, W - 33, H - 40, 'i'),
         ('R', 50, m + 70, 410, m + 260, 'i'), ('L', 50, m + 70, 410, m + 260, 'i'), ('L', 50, m + 260, 410, m + 70, 'i'),
         ('R', 450, m + 70, 810, m + 260, 'i'), ('C', 470, m + 165, 8, 'o')]
    for r in range(3):
        for c in range(12):
            F.append(('R', 495 + c * 25, m + 95 + r * 55, 505 + c * 25, m + 135 + r * 55, 'i'))
    S = [('R', 20, 0, D - 20, 50, 'f'), ('R', 0, 50, D, base, 'o'), ('R', 0, m, D, H, 'o'), ('R', 30, H - 25, D - 30, H, 'i')]
    X = [('R', 0, m, D, H, 'o'), ('R', 0, m + 260, D, H, 's'), ('R', 35, m + 280, D - 35, H - 20, 'w'),
         ('R', 0, m + 70, 35, m + 260, 's'), ('R', D - 35, m + 70, D, m + 260, 's'), ('R', 0, m, D, m + 70, 'h'),
         ('R', 140, m + 8, 260, m + 55, 'i'), ('T', 200, m + 38, 'SMPS'), ('R', 150, m + 90, 250, m + 150, 'i'), ('T', 200, m + 125, '미니PC'),
         ('R', 0, 50, D, m, 'h')]
    return dict(W=W, D=D, H=H, views=[
        ('TOP VIEW', T, [('H', 0, W, 't', 0), ('H', 33, W - 33, 't', 1), ('V', 0, D, 'l', 0)], [(80, 120, 'PT-02')]),
        ('SIDE VIEW', S, [('H', 0, D, 'b', 0), ('V', 0, H, 'r', 1), ('V', m, H, 'r', 0), ('V', 0, base, 'l', 0)], [(D / 2, 300, 'PT-02')]),
        ('FRONT VIEW', F, [('H', 0, W, 'b', 0), ('V', 0, H, 'r', 1), ('V', m, H, 'r', 0), ('V', m + 70, m + 260, 'l', 0)], [(W / 2, 300, 'GL-01'), (30, m + 300, 'PT-02')]),
        ('SECTION VIEW (모듈)', X, [('H', 0, D, 'b', 0), ('H', 35, D - 35, 't', 0), ('V', m, m + 70, 'l', 0), ('V', m + 70, m + 260, 'l', 1), ('V', m + 260, H, 'l', 2), ('V', m, H, 'r', 0)], [])])

DETAILS = [   # (분류, 코드, 빌더) — 치수는 C안_가구배치 JSON 기준
    ('FU', '101', lambda: counter(3000, 700, 1100)),
    ('FU', '102', lambda: counter(4500, 700, 1100, glass=1500)),
    ('FU', '201', lambda: bench()),
    ('FU', '301', lambda: cubby(2100, 620, 2200, 7)),
    ('FU', '401', lambda: table(4457, 600, 700, stools=6)),
    ('FU', '501', lambda: fence_cushion()),
    ('FU', '502', lambda: fence_steel()),
    ('FU', '601', lambda: trough(3000, 1046, 600, 3)),
    ('FU', '701', lambda: airgun(2400, 480, 750, 4, back=1480)),
    ('FU', '801', lambda: diaper(1200, 700, 900)),
    ('FU', '802', lambda: vanity(1700, 600, 850)),
    ('FU', '1101', lambda: sketch_table(3400, 800, 700)),
    ('FU', '1501', lambda: stand(2300, 600, 1200)),
    ('KS', '1102', lambda: sketch_kiosk()),
    ('KS', '1201', lambda: kiosk22(500, 600, 1200)),
    ('KS', '1202', lambda: kiosk55(900, 550, 1500)),
]

CELLS = [(5, 5, 186.5, 148.5), (186.5, 5, 368, 148.5), (5, 148.5, 186.5, 292), (186.5, 148.5, 368, 292)]

def detail_sheet(code, spec, T, qty, locs):
    o = [DEFS]
    W, D, H = spec['W'], spec['D'], spec['H']
    s = next(s for s in STD if W / s <= 140 and max(D, H) / s <= 88 and D / s <= 120)
    for i, (x1, y1, x2, y2) in enumerate(CELLS):
        o.append(rect(x1, y1, x2 - x1, y2 - y1, 0.3))
    for i, vw in enumerate(spec['views']):
        x1, y1, x2, y2 = CELLS[i]
        if vw is None:
            continue
        name, prims, ds, ms = vw
        us = [p for p in prims if p[0] in 'RL']
        umin = min(min(p[1], p[3]) for p in us); umax = max(max(p[1], p[3]) for p in us)
        vmin = min(min(p[2], p[4]) for p in us); vmax = max(max(p[2], p[4]) for p in us)
        k = 1 / s
        top_view = name.startswith('TOP')
        cx = (x1 + x2) / 2 - (umin + umax) / 2 * k
        ch = y2 - 8 - y1
        if top_view:
            oy = y1 + ch / 2 - (vmin + vmax) / 2 * k - 4
            v = V(cx, oy, s, False)
        else:
            oy = y1 + ch / 2 + (vmin + vmax) / 2 * k + 2
            v = V(cx, oy, s, True)
        o.append(render(prims, v))
        o.append(dims(ds, v, (umin, umax, vmin, vmax)))
        if not top_view:
            o.append(line(v.x(umin) - 12, v.y(0), v.x(umax) + 12, v.y(0), 0.35))
        o.append(mats(ms, v, y2 - 9, max(v.y(vmin), v.y(vmax))))
        o.append(view_title(x1, x2, y2 - 8, i + 1, name, f'A3 : 1/{s}'))
    # 4번째 칸: SPEC
    x1, y1, x2, y2 = CELLS[3]
    if spec['views'][3] is None:
        rows = [('CODE', T.get('tag', f'FU {code}')), ('품명', T['ko']), ('NAME', T['en']), ('구분', T['src']), ('SIZE (W×D×H)', T['size']),
                ('마감', T['fin']), ('수량', qty), ('위치', locs), ('참조', T['ref'] + (' (261124 마감재·가구 PDF)' if T['ref'].startswith('PDF') else '')), ('비고', T['note'] or '-')]
        yy = y1 + 12
        o.append(text(x1 + 8, y1 + 9, 'SPECIFICATION', 3.0, weight=700))
        for k_, v_ in rows:
            o.append(line(x1 + 8, yy + 2.5, x2 - 8, yy + 2.5, 0.12, '#999'))
            o.append(text(x1 + 9, yy + 8.5, k_, 2.1, fill='#555'))
            # 긴 값 줄바꿈
            val = str(v_); lines_ = []
            while len(val) > 44:
                cut = val.rfind(' ', 0, 44); cut = cut if cut > 10 else 44
                lines_.append(val[:cut]); val = val[cut:].strip()
            lines_.append(val)
            for j, ln in enumerate(lines_):
                o.append(text(x1 + 40, yy + 8.5 + j * 3.6, ln, 2.3, weight=500 if k_ in ('CODE', '품명') else 400))
            yy += 9 + 3.6 * (len(lines_) - 1)
        o.append(text(x1 + 9, y2 - 14, '※ 제안 치수 — 시공사 샵드로잉에서 현장 실측 후 확정', 2.0, fill='#c0392b'))
        o.append(view_title(x1, x2, y2 - 8, 4, 'SPEC / NOTE', '-'))
    return ''.join(o), s

"""기성 가구 입면 시트: 제품 치수로 FRONT / SIDE 입면 (셀 4×2)."""
from draw_common import *

def shapes(form, W, D, H):
    """(front, side) 각 [(kind, x1, y1, x2, y2)] — 로컬 mm, y 위로. kind: o 외곽, i 내부, f 채움."""
    def table(Wd, top=30, leg=50):
        return [('o', 0, H - top, Wd, H), ('o', 30, 0, 30 + leg, H - top), ('o', Wd - 30 - leg, 0, Wd - 30, H - top)]
    if form in ('table', 'desk'):
        f = table(W); s = table(D)
        if form == 'desk':
            f.append(('i', 30 + 50, H - 130, W - 80, H - 30))
        return f, s
    if form == 'chair':
        sh = 451
        f = [('o', 30, sh - 40, W - 30, sh), ('o', 60, 0, 90, sh - 40), ('o', W - 90, 0, W - 60, sh - 40), ('o', 50, sh + 150, W - 50, H)]
        s = [('o', 0, sh - 40, D - 40, sh), ('o', 30, 0, 60, sh - 40), ('o', D - 100, 0, D - 70, sh - 40), ('o', 0, sh, 40, H)]
        return f, s
    if form == 'officechair':
        f = [('o', W / 2 - 300, 0, W / 2 + 300, 40), ('o', W / 2 - 20, 40, W / 2 + 20, 450), ('o', 60, 450, W - 60, 520),
             ('o', 100, 600, W - 100, H), ('o', 0, 520, 50, 700), ('o', W - 50, 520, W, 700)]
        s = [('o', D / 2 - 300, 0, D / 2 + 300, 40), ('o', D / 2 - 20, 40, D / 2 + 20, 450), ('o', 40, 450, D - 40, 520), ('o', 40, 520, 110, H)]
        return f, s
    if form == 'stool':
        f = [('o', 0, H - 40, W, H), ('o', 20, 0, 50, H - 40), ('o', W - 50, 0, W - 20, H - 40), ('i', 40, 150, W - 40, 170)]
        return f, [('o', 0, H - 40, D, H), ('o', 20, 0, 50, H - 40), ('o', D - 50, 0, D - 20, H - 40), ('i', 40, 150, D - 40, 170)]
    if form in ('locker', 'locker6'):
        n = 6 if form == 'locker6' else 1
        f = [('o', 0, 0, W, H), ('f', 0, 0, W, 100)]
        for i in range(n):
            y0 = 100 + i * (H - 100) / n
            f.append(('i', 25, y0 + 10, W - 25, y0 + (H - 100) / n - 10))
        f += [('i', W / 2 - 60, H - 140, W / 2 + 60, H - 120)]
        return f, [('o', 0, 0, D, H), ('f', 0, 0, D, 100)]
    if form in ('shelf', 'bookshelf'):
        n = 5 if form == 'shelf' else 2
        post = 30
        f = [('o', 0, 0, post, H), ('o', W - post, 0, W, H)]
        if form == 'shelf':
            f.append(('o', W / 2 - post / 2, 0, W / 2 + post / 2, H))
        for i in range(n):
            y = 80 + i * (H - 110) / (n - 1)
            f.append(('o', post, y, W - post, y + 25))
        s = [('o', 0, 0, D, H)] if form == 'bookshelf' else [('o', 0, 0, post, H), ('o', D - post, 0, D, H)] + [('i', post, 80 + i * (H - 110) / (n - 1), D - post, 105 + i * (H - 110) / (n - 1)) for i in range(n)]
        if form == 'bookshelf':
            f = [('o', 0, 0, W, H), ('i', 25, 60, W - 25, H / 2 - 10), ('i', 25, H / 2 + 10, W - 25, H - 25)]
        return f, s
    if form == 'sofa':
        f = [('o', 0, 80, W, 470), ('o', 0, 80, 150, 600), ('o', W - 150, 80, W, 600), ('o', 150, 470, W - 150, H), ('o', 40, 0, 80, 80), ('o', W - 80, 0, W - 40, 80)]
        for i in (1, 2):
            f.append(('i', 150 + i * (W - 300) / 3, 300, 150 + i * (W - 300) / 3 + 1, 470))
        s = [('o', 0, 80, D, 470), ('o', 0, 470, 200, H), ('o', 40, 0, 80, 80), ('o', D - 80, 0, D - 40, 80)]
        return f, s
    if form == 'bench':
        return [('o', 0, 0, W, H), ('i', 40, 40, W / 2 - 20, H - 80), ('i', W / 2 + 20, 40, W - 40, H - 80), ('f', 0, H - 40, W, H)], \
               [('o', 0, 0, D, H), ('f', 0, H - 40, D, H)]
    if form == 'rocker':
        return [('o', 60, 380, W - 60, 470), ('o', 120, 470, W - 120, H), ('o', 0, 380, 90, 650), ('o', W - 90, 380, W, 650), ('o', 40, 0, 110, 380), ('o', W - 110, 0, W - 40, 380)], \
               [('o', 0, 380, D - 60, 470), ('o', D - 200, 470, D - 60, H), ('o', 0, 0, D, 60), ('o', 60, 60, 120, 380), ('o', D - 160, 60, D - 100, 380)]
    return [('o', 0, 0, W, H)], [('o', 0, 0, D, H)]

def cell(x1, y1, x2, y2, code, t, prod, qty, loc):
    cat, pname, (W, D, H), form = prod
    o = [rect(x1, y1, x2 - x1, y2 - y1, 0.3)]
    o.append(rect(x1, y1, x2 - x1, 15, 0.2, '#111', '#f4f2ee'))
    o.append(text(x1 + 3, y1 + 5.2, f'FU {code}  {t["ko"]}', 2.6, weight=700))
    o.append(text(x1 + 3, y1 + 9.4, pname, 1.75, fill='#333'))
    o.append(text(x1 + 3, y1 + 13, f'{cat} · {fmt(W)} × {fmt(D)} × H{fmt(H)} · 수량 {qty}', 1.65, fill='#555'))
    f, s = shapes(form, W, D, H)
    avail_w = (x2 - x1) - 40; avail_h = (y2 - y1) - 15 - 34
    sc = next(sc for sc in (10, 15, 20, 25, 30, 40, 50, 60, 80) if (W + D) / sc <= avail_w and H / sc <= avail_h)
    k = 1 / sc
    gx = x1 + ((x2 - x1) - (W + D) * k - 14) / 2
    gy = y2 - 18      # 바닥선
    for (ox, items, ww, lab) in ((gx, f, W, 'FRONT'), (gx + W * k + 14, s, D, 'SIDE')):
        for kd, a, b, c, dd in items:
            sw, col, fill = {'o': (0.25, '#000', '#fff'), 'i': (0.12, '#333', 'none'), 'f': (0.15, '#333', '#e7e7e7')}[kd]
            o.append(rect(ox + a * k, gy - dd * k, (c - a) * k, (dd - b) * k, sw, col, fill))
        o.append(line(ox - 4, gy, ox + ww * k + 4, gy, 0.3))
        o.append(hdim(ox, ox + ww * k, gy + 5, fmt(ww), ext_from=gy + 1))
        o.append(text(ox + ww * k / 2, gy + 11, lab, 1.7, 'middle', 600, '#555'))
    o.append(vdim(gy - H * k, gy, gx + (W + D) * k + 14 + 6, fmt(H), ext_from=gx + (W + D) * k + 14 + 1))
    o.append(text(x2 - 3, y2 - 2.5, f'1/{sc}', 1.7, 'end', fill='#777'))
    return ''.join(o)

def ready_pages(items, frame_fn):
    """items: [(code, T, prod, qty, loc)] → [svg body]."""
    pages = []
    per = 8
    cw = (TB_X - 5) / 4; ch = (PH - 10 - 10) / 2
    for p in range(0, len(items), per):
        body = []
        for i, it in enumerate(items[p:p + per]):
            r, c = divmod(i, 4)
            x1 = 5 + c * cw; y1 = 5 + r * ch
            body.append(cell(x1, y1, x1 + cw, y1 + ch, *it))
        body.append(rect(5, PH - 15, TB_X - 5, 10, 0.3))
        body.append(text(9, PH - 8.5, '※ 기성 가구 — 제품 페이지 치수 (2026-12-01 조회, 261201 Interior Furniture Plan ver.03). 형태는 외곽 기준 개략 입면, 발주 전 제조사 도면으로 재확인.', 2.0, fill='#333'))
        pages.append(''.join(body))
    return pages

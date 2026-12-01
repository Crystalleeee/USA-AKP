"""A3 도면 시트 공통: 프레임, 타이틀블록, 치수, 태그 (단위: 종이 mm)."""
import html as _h

PW, PH = 420, 297
TB_X = 368          # 타이틀블록 시작 x
FONT = "NSKR,'WenQuanYi Zen Hei',sans-serif"

def esc(s):
    return _h.escape(str(s))

def text(x, y, s, size=2.2, anchor='start', weight=400, fill='#111', rot=0, extra=''):
    tr = f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else ''
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" '
            f'fill="{fill}"{tr} {extra}>{esc(s)}</text>')

def line(x1, y1, x2, y2, w=0.18, c='#111', dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{w}"{da}/>'

def rect(x, y, w, h, sw=0.18, c='#111', fill='none', dash=None, rx=0, extra=''):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    r = f' rx="{rx}"' if rx else ''
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w,0):.2f}" height="{max(h,0):.2f}" stroke="{c}" '
            f'stroke-width="{sw}" fill="{fill}"{da}{r} {extra}/>')

def circle(cx, cy, r, sw=0.18, c='#111', fill='none'):
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" stroke="{c}" stroke-width="{sw}" fill="{fill}"/>'

def path(d, sw=0.18, c='#111', fill='none', dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" stroke="{c}" stroke-width="{sw}" fill="{fill}"{da}/>'

def fmt(n):
    return f'{int(round(n)):,}'

# ── 치수선 (종이 좌표) ──
def hdim(x1, x2, y, label=None, ext_from=None, size=1.9):
    """수평 치수: y 위치에 선, ext_from=물체 쪽 y(보조선 시작)."""
    out = [line(x1, y, x2, y, 0.13)]
    for x in (x1, x2):
        if ext_from is not None:
            out.append(line(x, ext_from, x, y + (0.8 if y > ext_from else -0.8), 0.1, '#333'))
        out.append(line(x - 0.6, y + 0.6, x + 0.6, y - 0.6, 0.22))
    out.append(text((x1 + x2) / 2, y - 0.7, label, size, 'middle'))
    return ''.join(out)

def vdim(y1, y2, x, label=None, ext_from=None, size=1.9):
    out = [line(x, y1, x, y2, 0.13)]
    for y in (y1, y2):
        if ext_from is not None:
            out.append(line(ext_from, y, x + (0.8 if x > ext_from else -0.8), y, 0.1, '#333'))
        out.append(line(x - 0.6, y + 0.6, x + 0.6, y - 0.6, 0.22))
    out.append(text(x - 0.7, (y1 + y2) / 2, label, size, 'middle', rot=-90))
    return ''.join(out)

def fu_tag(x, y, code, size=1.9, prefix='FU'):
    """FU | 101 태그 (x,y = 왼쪽 중앙). prefix: FU / KS / DP."""
    w2 = 2.4 + 1.15 * len(code)
    out = [rect(x, y - 1.9, 4.6 + w2, 3.8, 0.2, '#111', '#fff', rx=1.9),
           line(x + 4.6, y - 1.9, x + 4.6, y + 1.9, 0.2),
           text(x + 2.4, y + 0.7, prefix, size, 'middle', 500),
           text(x + 4.6 + w2 / 2, y + 0.7, code, size, 'middle', 500)]
    return ''.join(out), 4.6 + w2

def mat_tag(x, y, code, desc, size=1.8):
    """마감 태그: [AM | 01] APP. ... (x,y = 왼쪽 중앙)."""
    a, b = (code.split('-') + [''])[:2]
    wa = 1.6 + 1.1 * len(a); wb = 1.6 + 1.1 * len(b)
    return ''.join([rect(x, y - 1.6, wa, 3.2, 0.18, '#111', '#fff'), rect(x + wa, y - 1.6, wb, 3.2, 0.18, '#111', '#fff'),
                    text(x + wa / 2, y + 0.65, a, size, 'middle'), text(x + wa + wb / 2, y + 0.65, b, size, 'middle'),
                    text(x + wa + wb + 1.2, y + 0.65, desc, size)])

def leader(x1, y1, x2, y2):
    return line(x1, y1, x2, y2, 0.13) + circle(x1, y1, 0.35, 0.1, '#111', '#111')

# ── 프레임 & 타이틀블록 ──
LOGO = None   # (data-uri, 세로/가로 비율)
DLOGO = None  # d'strict 로고
def set_dlogo(path):
    import base64, struct
    global DLOGO
    b = open(path, 'rb').read()
    w, h = struct.unpack('>II', b[16:24])
    DLOGO = ('data:image/png;base64,' + base64.b64encode(b).decode(), h / w)
def set_logo(path):
    import base64, struct
    global LOGO
    b = open(path, 'rb').read()
    w, h = struct.unpack('>II', b[16:24])
    LOGO = ('data:image/png;base64,' + base64.b64encode(b).decode(), h / w)

NOTES_DEFAULT = [
    '1. 치수는 제안 치수입니다.',
    '   시공사 샵드로잉에서 현장 실측 후 확정.',
    '2. 배치 기준: 공간계획 C안',
    '   (1201_레이아웃_SJ) → C안_가구배치.',
    '3. 마감 코드 AM·LE는 마감재 리스트(PDF)',
    '   기준, PT·ST·GL·NT·AC는 가칭.',
    '4. 놀이공간 가구 = 프리미엄,',
    '   운영자 공간 가구 = 이코노미.',
    '5. 모든 모서리 R10 이상 라운드 처리',
    '   (어린이 안전).',
]

def frame(title_lines, dwg_no, sheet_no, scale, legend=None, notes=None):
    o = [rect(5, 5, PW - 10, PH - 10, 0.5), line(TB_X, 5, TB_X, PH - 5, 0.35)]
    X = TB_X; W = PW - 5 - X
    def cell(y1, y2, label):
        o.append(line(X, y2, X + W, y2, 0.25))
        o.append(text(X + 1, y1 + 2.2, label, 1.4, fill='#555'))
    cell(5, 30, 'PROJECT')
    if LOGO:
        lw = 36; lh = lw * LOGO[1]
        o.append(f'<image href="{LOGO[0]}" x="{X + (W - lw) / 2:.2f}" y="{17.5 - lh:.2f}" width="{lw}" height="{lh:.2f}"/>')
    else:
        o.append(text(X + W / 2, 18, 'Arte kids park', 4.0, 'middle', 700))
    o.append(text(X + W / 2, 24, 'SOUTHGLENN', 2.2, 'middle'))
    cell(30, 52, 'DESIGN')
    if DLOGO:
        lw = 30; lh = lw * DLOGO[1]
        o.append(f'<image href="{DLOGO[0]}" x="{X + (W - lw) / 2:.2f}" y="{43 - lh:.2f}" width="{lw}" height="{lh:.2f}"/>')
    else:
        o.append(text(X + W / 2, 45, "d'strict", 7.0, 'middle', 700))
    cell(52, 80, 'LEGEND')
    for i, s in enumerate(legend or []):
        if isinstance(s, tuple):
            kind, s = s
            if kind == 'new':
                o.append(rect(X + 2, 58 + i * 4.2 - 1.6, 4, 2.4, 0.25, '#111', '#fff'))
            elif kind == 'old':
                o.append(rect(X + 2, 58 + i * 4.2 - 1.6, 4, 2.4, 0.18, '#888', '#eee'))
            elif kind == 'tag':
                o.append(rect(X + 1.5, 58 + i * 4.2 - 1.7, 5, 2.6, 0.2, '#111', '#fff', rx=1.3))
            o.append(text(X + 7.5, 58 + i * 4.2 + 0.5, s, 1.6))
        else:
            o.append(text(X + 2, 58 + i * 4.2, s, 1.6))
    cell(80, 150, 'NOTE')
    for i, s in enumerate(notes if notes is not None else NOTES_DEFAULT):
        o.append(text(X + 1.5, 86 + i * 3.3, s, 1.55))
    # revision
    y0 = 152
    o.append(rect(X, y0, W, 4, 0.2)); o.append(text(X + 1, y0 + 2.8, 'No.', 1.4)); o.append(text(X + 15, y0 + 2.8, 'Revision Description', 1.4))
    o.append(text(X + W - 6, y0 + 2.8, 'Date', 1.4))
    for i in range(10):
        yy = y0 + 4 + i * 4
        o.append(rect(X, yy, W, 4, 0.12))
        o.append(path(f'M{X+1.2},{yy+3.3} L{X+2.7},{yy+0.7} L{X+4.2},{yy+3.3} Z', 0.12))
        o.append(line(X + 6, yy, X + 6, yy + 4, 0.12)); o.append(line(X + W - 8, yy, X + W - 8, yy + 4, 0.12))
    o.append(text(X + 7, y0 + 4 + 2.9, 'ISSUE FOR REVIEW', 1.4)); o.append(text(X + W - 7.5, y0 + 4 + 2.9, '26.12', 1.4))
    y = y0 + 44
    for lab in ('ARCHITECT', 'APPROVED BY', 'CHECKED BY', 'DRAWING BY'):
        o.append(line(X, y + 6, X + W, y + 6, 0.2)); o.append(text(X + 1, y + 2, lab, 1.3, fill='#555')); y += 6
    o.append(text(X + 1, y + 2.2, 'DRAWING TITLE', 1.3, fill='#555'))
    for i, s in enumerate(title_lines):
        o.append(text(X + W / 2, y + 9 + i * 3.6, s, 2.5 if i == 0 else 2.2, 'middle', 500 if i == 0 else 400))
    y += 22; o.append(line(X, y, X + W, y, 0.25))
    for lab, val in (('SCALE', scale), ('DATE', '2026. 12'), ('DRAWING NO.', dwg_no), ('SHEET NO.', sheet_no)):
        o.append(text(X + 1, y + 2, lab, 1.3, fill='#555')); o.append(text(X + W - 3, y + 5.6, val, 2.0, 'end'))
        y += 8; o.append(line(X, y, X + W, y, 0.2))
    return ''.join(o)

def view_title(x1, x2, y, num, title, scale):
    """뷰 하단 제목 띠 (y = 띠 상단)."""
    o = [line(x1, y, x2, y, 0.3), line(x1, y + 8, x2, y + 8, 0.3), line(x1 + 8, y, x1 + 8, y + 8, 0.2),
         text(x1 + 4, y + 5.6, str(num), 3.2, 'middle'), text(x1 + 11, y + 5.7, title, 3.0),
         line(x2 - 26, y, x2 - 26, y + 8, 0.2), line(x2 - 26, y + 4, x2, y + 4, 0.15),
         text(x2 - 13, y + 3, 'SCALE', 1.6, 'middle'), text(x2 - 13, y + 7, scale, 1.8, 'middle')]
    return ''.join(o)

def page(svg_body):
    return (f'<section class="pg"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}" '
            f'width="{PW}mm" height="{PH}mm" font-family="{FONT}">{svg_body}</svg></section>')

def document(pages, title):
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{esc(title)}</title>
<style>
@font-face {{ font-family:'NSKR'; font-weight:400; src:url('../fonts/nskr-400.ttf') format('truetype') }}
@font-face {{ font-family:'NSKR'; font-weight:500; src:url('../fonts/nskr-500.ttf') format('truetype') }}
@font-face {{ font-family:'NSKR'; font-weight:600 700; src:url('../fonts/nskr-700.ttf') format('truetype') }}
</style>
<style>@page {{ size: 420mm 297mm; margin: 0 }} html,body {{ margin:0; padding:0; background:#fff }}
.pg {{ width:420mm; height:297mm; page-break-after: always; overflow:hidden }} .pg:last-child {{ page-break-after: auto }}
svg {{ display:block }}</style></head><body>{''.join(pages)}</body></html>'''

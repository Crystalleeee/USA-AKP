"""SJ deck v3: p7-10 rebuilt in the concise layout (2-line subtitle, numbered rows, gray summary panel)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import Slide, C1, C3, C6, C7, C2, INK, SUB, LINE, GRAY, WHITE, pt
from xml.sax.saxutils import escape

BASE = os.path.dirname(os.path.abspath(__file__))
U = os.path.join(BASE, 'u')

XL, XR = 736600, 11455400            # content edges
LW = 6330000                          # left column width
PX = 7250000                          # right panel x
PW = XR - PX                          # right panel width
TOP = 2230000                         # first content line
BOT = 6230000                         # content bottom
SRC_Y = 6400000
PANEL_FILL = 'F2F2F2'


def header(s, title, sub1, sub2):
    s.text(736600, 317500, 1600000, 200000, 'operation', sz=10, color='050503', name='Section label')
    s.text(XL, 1028700, 10731500, 523220, title, sz=28, bold=True, color='000000', name='Title')
    s.text(XL, 1540000, 10700000, 520000, [sub1, sub2], sz=12, color=SUB, name='Subtitle', line_spc=110000)


def rule(s, x, y, w, color=LINE):
    s.shape(x, y, w, 9525, fill=color, name='Rule')


def section(s, x, y, en, ko, w=LW):
    s.text(x, y, w, 220000, [(en + '   ', {'bold': True, 'color': C1}), (ko, {'color': SUB})], sz=10,
           name='Section', wrap=False)


def source(s, text):
    s.text(XL, SRC_Y, XR - XL, 260000, text, sz=10, color=SUB, name='Source')


def bullets(s, x, y, w, items, sz=10, gap=None, color=INK):
    gap = gap or pt(sz + 6)
    for it in items:
        s.shape(x, y + pt(sz * 0.5), pt(3.5), pt(3.5), fill=SUB, geom='ellipse', name='Dot')
        s.text(x + pt(9), y, w - pt(9), gap, it, sz=sz, color=color, name='Bullet')
        y += gap
    return y


def panel(s, title, y=TOP - 80000, h=None):
    h = h or (BOT - y)
    s.shape(PX, y, PW, h, fill=PANEL_FILL, line=LINE, name='Panel')
    s.text(PX + 250000, y + 200000, PW - 500000, 220000, title, sz=10, bold=True, color=C1, name='Panel title')
    rule(s, PX + 250000, y + 470000, PW - 500000, color='BFBFBF')
    return y + 470000


def prow(s, y, label, value, h, vsz=10.5, vbold=False, bottom_rule=True):
    """label / value row inside the panel"""
    s.text(PX + 250000, y + 120000, 1050000, h - 120000, label, sz=10, color=SUB, name='Panel label')
    s.text(PX + 1350000, y + 110000, PW - 1600000, h - 110000, value, sz=vsz, bold=vbold, color=INK,
           name='Panel value', line_spc=105000)
    if bottom_rule:
        rule(s, PX + 250000, y + h, PW - 500000, color='BFBFBF')
    return y + h


def pic(s, rid, x, y, w, h, descr, crop=25000):
    sid = s._id()
    s.parts.append(
        f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="Picture {sid}" descr="{escape(descr)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
        f'<p:blipFill><a:blip r:embed="{rid}"/><a:srcRect l="{crop}" r="{crop}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
        f'<p:spPr><a:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(w)}" cy="{int(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')


from build import C5

TAGS = {'결정': (C1, WHITE, None), '확인': (WHITE, INK, LINE), '권장': (C1, WHITE, None),
        '조건부': (C2, INK, None), '재검토': (WHITE, INK, LINE), '불가': (C3, WHITE, None)}


def tag2(s, x, y, kind, w=640000):
    fill, col, line = TAGS[kind]
    s.shape(x, y, w, pt(19), fill=fill, line=line, geom='roundRect', radius=20000, text=kind, sz=10,
            color=col, bold=True, align='ctr', anchor='ctr', name='Tag')


def kpis(s, x, y, w, items, vsz=24):
    kw = w // len(items)
    for k, (lab, val, unit) in enumerate(items):
        xx = x + k * kw
        s.text(xx, y, kw - 80000, 220000, lab, sz=10, color=SUB, name='KPI label')
        s.text(xx, y + 230000, kw - 80000, 480000, [(val, {}), (' ' + unit, {'sz': 12, 'color': INK})],
               sz=vsz, bold=True, color=C1, name='KPI')


SRC_PARTY = '파티룸 운영안 v1.2 (2026.11.26, 내부)'


# ---------------------------------------------------------------- 1. Summary
def p_summary():
    s = Slide()
    header(s, 'Party Room Operations',
           '팀당 방 120분 + 정리 30분, 방마다 30분 간격으로 시작하면 주말 하루 14건을 파티 담당 2명으로 운영',
           '대기는 F&B, 음식은 주방, 물품은 MD storage — 파티 전용 대기실 · 팬트리를 따로 만들지 않는다')
    section(s, XL, TOP, 'SUMMARY', '핵심 결론')
    rule(s, XL, TOP + 300000, LW)
    kpis(s, XL, TOP + 400000, LW, [('주말 최대 파티', '14', '건'), ('주말 파티 담당', '2', '명'),
                                    ('파사드 간격', '30', '분+'), ('주중', '1명 · 5', '건')])
    y = TOP + 1150000
    rule(s, XL, y, LW)
    rows = [
        ('01', '타임라인', '주말 30분 간격 · 방당 150분 주기 → 14건', '주중 90분 간격 5건 · 15분 간격(15건)은 2명으로 불가'),
        ('02', '인원', '주말 2명 · PT 없이 식사 교대까지', 'A 390분 · B 380분 파티 업무 (근무 510분의 약 75%)'),
        ('03', '대기 · 보관', '사람 F&B · 음식 주방 · 물품 MD storage', '유사 시설 5곳도 전용 대기실 언급 없음 · 입실은 15–30분 전'),
        ('04', '파사드 큐', '당일 체크인 때 촬영 · 업로드가 기본', '사전 제출자는 전날 세팅 · 촬영 → 상영 약 75분 여유'),
        ('05', '입실 맞이', '파티 담당은 입구에 나가지 않음', 'F&B 호출 화면으로 안내 · 맞이까지 맡으면 하루 12건으로 감소'),
    ]
    rh = 560000
    for n, name, main, sub in rows:
        s.text(XL, y + 130000, 450000, 240000, n, sz=11, bold=True, color=C1, name='No')
        s.text(XL + 480000, y + 120000, 1300000, 260000, name, sz=13, bold=True, name='Name')
        s.text(XL + 1800000, y + 80000, LW - 1800000, 240000, main, sz=11, bold=True, name='Main')
        s.text(XL + 1800000, y + 300000, LW - 1800000, 220000, sub, sz=10, color=SUB, name='Sub')
        y += rh
        rule(s, XL, y, LW)

    py = panel(s, 'DECISIONS · 정해야 할 것')
    dec = [
        ('결정', '파티 담당 근무', 'A 10:00–19:00 · B 11:30–20:30'),
        ('결정', '식사 시간', 'A 14:00–14:30 · B 15:05–15:35'),
        ('결정', 'F&B 대기 좌석', '파티 1팀분 우선 좌석 · 호출 화면'),
        ('결정', '주방 · MD storage 공유', '케이크 냉장 칸 · 소모품 선반 규칙'),
        ('결정', '파사드 촬영 위치', '매표 옆 촬영 포인트 · 태블릿 · 동의'),
        ('확인', '파사드 이동 시간', '파티룸에서 걸어서 5분 이내인지'),
        ('확인', '마지막 정리', '18:00 파티 정리 20:00–20:30'),
    ]
    y = py + 20000
    for kind, t, d in dec:
        tag2(s, PX + 250000, y + 150000, kind, w=560000)
        s.text(PX + 900000, y + 110000, PW - 1150000, 240000, t, sz=11, bold=True, name='Dec')
        s.text(PX + 900000, y + 330000, PW - 1150000, 220000, d, sz=10, color=SUB, name='Dec desc')
        y += 505000
    source(s, 'Source: ' + SRC_PARTY + ' · PM팀 운영공간 검토안(261117) · 도면(2026.11.26, 공간 계획 진행 중) · 근무 · 수치는 검토용 제안값')
    return s


# ---------------------------------------------------------------- 2. Weekend timeline
T0, T1 = 600, 1230                     # 10:00 - 20:30


def hm(t):
    return f'{t // 60}:{t % 60:02d}'


def gantt(s, top, rows, staff, facade):
    gx0, gx1 = XL + 1050000, XR
    X = lambda t: gx0 + (t - T0) * (gx1 - gx0) / (T1 - T0)
    for hh in range(10, 21):
        s.text(X(hh * 60) - 300000, top, 600000, 220000, f'{hh}:00', sz=10, color=SUB, align='ctr', name='Hour')
    top += 260000
    rh, bh = 330000, 230000
    nrows = len(rows) + 1 + len(staff)
    for hh in range(10, 21):
        s.shape(X(hh * 60), top, 6350, rh * nrows + 60000, fill='E6E6E6', name='Grid')
    y = top
    for name, st in rows:
        s.text(XL, y + 50000, 1000000, 240000, name, sz=11, bold=True, name='Room')
        for t in st:
            s.shape(X(t), y + 50000, X(t + 60) - X(t) - 12000, bh, fill=C1, text=hm(t), sz=10, color=WHITE, bold=True,
                    align='ctr', anchor='ctr', name='Party room')
            s.shape(X(t + 60), y + 50000, X(t + 120) - X(t + 60) - 12000, bh, fill='CFE6F7', text='플레이', sz=10,
                    color=INK, align='ctr', anchor='ctr', name='Play')
            s.shape(X(t + 120), y + 50000, X(t + 150) - X(t + 120) - 12000, bh, fill='BFBFBF', name='Cleanup')
        y += rh
    s.text(XL, y + 50000, 1000000, 240000, '파사드', sz=11, bold=True, name='Room')
    for f in facade:
        s.shape(X(f) - 60000, y + 80000, 120000, 170000, fill=C5, geom='ellipse', name='Facade')
    y += rh
    for name, a, b, m0, m1 in staff:
        s.text(XL, y + 50000, 1000000, 240000, name, sz=11, bold=True, name='Staff')
        s.shape(X(a), y + 50000, X(b) - X(a), bh, fill='F2F2F2', line=LINE,
                text=f'{hm(a)}–{hm(b)}', sz=10, color=INK, align='l', anchor='ctr', inset=(60000, 0, 0, 0), name='Shift')
        s.shape(X(m0), y + 50000, X(m1) - X(m0), bh, fill=C6, name='Meal')
        y += rh
    ly, lx = y + 90000, gx0
    for fill, lab, geom in [(C1, '파티룸 60분', 'rect'), ('CFE6F7', '플레이 60분 (방 보유)', 'rect'), ('BFBFBF', '정리 30분', 'rect'),
                            (C5, '파사드 (시작 +60분)', 'ellipse'), (C6, '식사 30분', 'rect')]:
        s.shape(lx, ly + 50000, 150000, 130000, fill=fill, geom=geom, name='Legend key')
        s.text(lx + 210000, ly, 1700000, 220000, lab, sz=10, color=SUB, name='Legend', wrap=False)
        lx += 1900000


def kpi3(s, y, items):
    cw = (XR - XL) // 3
    rule(s, XL, y, XR - XL)
    for k, (lab, val, unit, note) in enumerate(items):
        x = XL + k * cw
        s.text(x, y + 110000, cw - 200000, 220000, lab, sz=10, color=SUB, name='KPI label')
        s.text(x, y + 330000, 1700000, 480000, [(val, {}), (' ' + unit, {'sz': 13, 'color': INK})], sz=26, bold=True,
               color=C1, name='KPI', wrap=False)
        s.text(x + 1750000, y + 400000, cw - 1950000, 420000, note, sz=10, color=SUB, name='KPI note', line_spc=105000)
    rule(s, XL, y + 880000, XR - XL)


def p_timeline():
    s = Slide()
    header(s, 'Weekend Timeline',
           '주말은 방마다 30분씩 늦게 시작 → 각 방은 120분 보유 + 정리 30분 후 다음 팀 (방당 150분 주기)',
           '파사드는 시작 +60분, 30분 이상 간격으로 14회 · 겹침 0건 — 15분 간격(15건)은 쇼 · 인솔이 겹쳐 2명으로 불가')
    kpi3(s, TOP - 60000, [('하루 회전 (방당)', '3–4', '회', ['S1 · S2 4회', 'S3 · L 3회']),
                          ('최대 예약', '14', '건', ['4실 × 30분 간격', '10:00–18:00 시작']),
                          ('운영자', '2', '명', ['A 10:00–19:00', 'B 11:30–20:30 · PT 없음'])])
    rows = [('소형 S1', [600, 750, 900, 1050]), ('소형 S2', [630, 780, 930, 1080]),
            ('소형 S3', [660, 810, 960]), ('대형 L', [690, 840, 990])]
    starts = sorted(t for _, st in rows for t in st)
    gantt(s, TOP + 900000, rows, [('담당 A', 600, 1140, 840, 870), ('담당 B', 690, 1230, 905, 935)],
          [t + 60 for t in starts])
    source(s, 'Source: ' + SRC_PARTY + ' · 타임라인 계산 tools/akp_party_timeline.py(방 120분 보유 + 정리 30분, assert 검증) · 파사드 시각 = 시작 +60분(계산) · 파티 업무 A 390분 · B 380분')
    return s


def p_weekday():
    s = Slide()
    header(s, 'Weekday Timeline',
           '주중은 90분 간격으로 시작 → 하루 최대 5건을 파티 담당 1명(B조)이 운영',
           '방이 남으므로 정리는 다음 사용 전까지 여유 · 오전 단체 · Field Trip이 있는 날은 파티 시작을 11:00 이후로')
    kpi3(s, TOP - 60000, [('하루 회전 (방당)', '1–2', '회', ['S1 2회', 'S2 · S3 · L 1회']),
                          ('최대 예약', '5', '건', ['90분 간격', '11:00–17:00 시작']),
                          ('운영자', '1', '명', ['B조 11:00–20:30', '파티 업무 275분'])])
    rows = [('소형 S1', [660, 1020]), ('소형 S2', [750]), ('소형 S3', [840]), ('대형 L', [930])]
    starts = sorted(t for _, st in rows for t in st)
    gantt(s, TOP + 900000, rows, [('담당 1명', 660, 1230, 840, 870)], [t + 60 for t in starts])
    source(s, 'Source: ' + SRC_PARTY + ' · 파사드 시각 = 시작 +60분(계산) · 근무 510분 중 파티 업무 275분')
    return s


# ---------------------------------------------------------------- 3. Waiting / storage / facade
def p_wait():
    s = Slide()
    header(s, 'Waiting · Storage · Facade',
           '사람은 F&B, 음식은 주방, 물품은 MD storage에서 대기 · 보관 — 방을 120분 보유하므로 선물 · 코트는 방 안에',
           '파사드 큐는 당일 체크인 때 촬영 · 업로드가 기본이고, 사전 제출자는 전날 큐를 확정해 당일 작업을 줄인다')
    section(s, XL, TOP, 'WAITING · STORAGE', '대기 · 보관 방식')
    rule(s, XL, TOP + 300000, LW)
    rows = [
        ('01', '사람 → F&B 대기', '권장', '대기 시간이 F&B 매출로 · 별도 대기실 집기 불필요', '주말 피크 1팀분(20–30명) 우선 좌석 · 호출 화면'),
        ('02', '음식 → 주방 보관', '권장', '대형 L · 소형 1실 구역은 주방 바로 옆', '소형 2실까지 운반 경로 · 케이크 라벨 · 냉장 칸 규칙'),
        ('03', '물품 → MD storage', '조건부', '기존 창고 활용 · 신설 면적 없음', '2.4평에 MD 재고 + 하루 14건분 소모품 · 방별 벽 수납 보완'),
        ('04', 'Waiting Room 5.45평', '재검토', '대기실로 쓰지 않으면 용도 전환', '파사드 촬영 포인트 · 포토존 · 짐 보관 후보'),
    ]
    y, rh = TOP + 300000, 760000
    for n, name, kind, plus, chk in rows:
        s.text(XL, y + 160000, 450000, 240000, n, sz=11, bold=True, color=C1, name='No')
        s.text(XL + 480000, y + 140000, 2300000, 280000, name, sz=14, bold=True, name='Name')
        tag2(s, XL + 480000, y + 450000, kind, w=640000)
        s.text(XL + 2850000, y + 140000, LW - 2850000, 260000, plus, sz=11, bold=True, name='Plus')
        s.text(XL + 2850000, y + 420000, LW - 2850000, 260000, chk, sz=10, color=SUB, name='Check')
        y += rh
        rule(s, XL, y, LW)
    s.text(XL, y + 110000, LW, 220000,
           '사례: 입실은 시작 15–30분 전부터 (HMNS 30분 · Urban Air 15분 · Sky Zone 10–15분 · Chuck E. Cheese 15분)',
           sz=10, color=SUB, name='Cases')

    py = panel(s, 'FACADE CUE · 당일 흐름')
    steps = [('−15분', '매표 · 촬영 포인트', '체크인 · 생일자 촬영 · 이름 · 메시지 · 보호자 동의'),
             ('−10분', '시스템', '템플릿 자동 렌더 → 파사드 큐에 시각 등록'),
             ('0–35분', '진행 태블릿', '큐 확인 · 오류 시 이름만 나오는 기본 그래픽'),
             ('+60분', '파사드', '파티 담당이 그룹 인솔 · 상영 5분')]
    y = py + 80000
    for t, where, d in steps:
        s.shape(PX + 250000, y + 120000, 820000, pt(22), fill=C1, geom='roundRect', radius=20000, text=t, sz=10.5,
                color=WHITE, bold=True, align='ctr', anchor='ctr', name='Step time')
        s.text(PX + 1200000, y + 100000, PW - 1450000, 240000, where, sz=11, bold=True, name='Step where')
        s.text(PX + 1200000, y + 340000, PW - 1450000, 240000, d, sz=10, color=SUB, name='Step desc')
        y += 600000
    rule(s, PX + 250000, y + 30000, PW - 500000, color='BFBFBF')
    s.text(PX + 250000, y + 120000, PW - 500000, 220000, '사전 제출 (선택)', sz=11, bold=True, name='Pre title')
    s.text(PX + 250000, y + 360000, PW - 500000, 480000,
           ['예약 링크로 사진 업로드 → 전날 검수 · 큐 확정', '당일은 촬영 생략 · 마감은 전날 정오 등 단순하게'],
           sz=10, color=SUB, name='Pre desc', line_spc=105000)
    source(s, 'Source: help.hmns.org · urbanair.com · skyzone.com/canton · chuckecheese.com · lifeandscience.org (파티 FAQ · 당일 안내) · ' + SRC_PARTY + ' · 촬영 → 상영 약 75분')
    return s


# ---------------------------------------------------------------- 4. Staffing
def p_staff():
    s = Slide()
    header(s, 'Party Staffing',
           '파티만 하는 팀 없이 상시 운영 인원 중 2명이 시간대별로 역할을 나눈다 — 파티 1건당 담당 업무 55분',
           '체크인 · 촬영은 매표, 대기는 F&B가 기존 인원으로 지원 · 전담 호스트 대신 핵심 순간만 맡는 공용 호스트')
    section(s, XL, TOP, 'SHIFTS', '근무 편성')
    rule(s, XL, TOP + 300000, LW)
    s.text(XL + 1300000, TOP + 380000, 1900000, 220000, '근무', sz=10, color=SUB, name='Col')
    s.text(XL + 3200000, TOP + 380000, 1500000, 220000, '식사', sz=10, color=SUB, name='Col')
    s.text(XL + 4750000, TOP + 380000, 1580000, 220000, '파티 업무', sz=10, color=SUB, name='Col')
    y = TOP + 640000
    rule(s, XL, y, LW)
    for who, sub, work, meal, load in [('주말 A', '오전 쇼 · 오후 정리', '10:00–19:00', '14:00–14:30', '390분'),
                                       ('주말 B', '오후 쇼 · 마감 정리', '11:30–20:30', '15:05–15:35', '380분'),
                                       ('주중 1명', '남는 시간 라운딩', '11:00–20:30', '14:00–14:30', '275분')]:
        s.text(XL, y + 90000, 1250000, 260000, who, sz=13, bold=True, name='Who')
        s.text(XL, y + 360000, 1250000, 220000, sub, sz=10, color=SUB, name='Who sub')
        s.text(XL + 1300000, y + 150000, 1900000, 260000, work, sz=13, bold=True, color=C1, name='Work')
        s.text(XL + 3200000, y + 160000, 1500000, 260000, meal, sz=11, name='Meal')
        s.text(XL + 4750000, y + 150000, 1580000, 260000, load, sz=13, bold=True, name='Load')
        y += 620000
        rule(s, XL, y, LW)
    s.text(XL, y + 90000, LW, 220000, '콜로라도: 5시간 초과 근무 시 30분 식사 · 4시간마다 유급 휴식 10분 (쇼 사이 빈 시간)',
           sz=10, color=SUB, name='Law')
    y += 450000
    section(s, XL, y, 'PER PARTY', '파티 1건 업무 분담')
    rule(s, XL, y + 300000, LW)
    tasks = [('체크인 · 촬영', '−15분 · 3–5분', '매표'), ('케이크 · 미디어 쇼', '+35–50분 · 15분', '파티 담당'),
             ('파사드 인솔 · 상영', '+55–65분 · 10분', '파티 담당'), ('정리 · 다음 세팅', '+120분 이후 · 30분', '파티 담당')]
    cw = LW // 4
    for k, (t, when, who) in enumerate(tasks):
        x = XL + k * cw
        s.text(x, y + 380000, cw - 80000, 260000, t, sz=11, bold=True, name='Task')
        s.text(x, y + 640000, cw - 80000, 220000, when, sz=10, color=SUB, name='When')
        s.text(x, y + 860000, cw - 80000, 220000, who, sz=10, bold=True, color=C1, name='Who')

    py = panel(s, 'PM안 대비 · 바뀐 것')
    cmp_rows = [('파티룸 인원', '주말 2 + PT', '주말 2 (PT 없이)'),
                ('파티 팬트리', '7㎡ / 45㎡ 신설', ['주방 · MD storage', '공유']),
                ('파티 대기', '면적 산정 제외', 'F&B 대기 · 호출 화면'),
                ('체크인', '언급 없음', '매표 + 파사드 촬영'),
                ('근무 시간', ['A 09:00–18:00', 'B 11:00–20:00'], ['A 10:00–19:00', 'B 11:30–20:30']),
                ('휴게', '1인 1시간', '식사 30분 + 휴식 10분')]
    s.text(PX + 1450000, py + 100000, 1100000, 220000, 'PM안', sz=10, color=SUB, name='Col')
    s.text(PX + 2550000, py + 100000, 1300000, 220000, '이번 안', sz=10, color=SUB, name='Col')
    y = py + 360000
    for k, (item, pm, now) in enumerate(cmp_rows):
        s.text(PX + 250000, y + 100000, 1150000, 420000, item, sz=10.5, bold=True, name='Item')
        s.text(PX + 1450000, y + 100000, 1050000, 420000, pm, sz=10, color=SUB, name='PM', line_spc=105000)
        s.text(PX + 2550000, y + 100000, PW - 2800000, 420000, now, sz=10.5, bold=True, color=C1, name='Now', line_spc=105000)
        y += 520000
        if k < len(cmp_rows) - 1:
            rule(s, PX + 250000, y, PW - 500000, color='BFBFBF')
    source(s, 'Source: PM팀 운영공간 검토안(261117) · cdle.colorado.gov (INFO #4 식사 · 휴식, 검색 요약만 확인) · skyzone.com/joliet · urbanair.com · career.com(CircusTrix 호스트 공고) · ' + SRC_PARTY)
    return s


# ---------------------------------------------------------------- 5. Equipment
def p_equip():
    s = Slide()
    header(s, 'Ops Equipment',
           '대기실 · 팬트리를 새로 만들지 않는 대신, 기존 공간을 파티용으로 쓰기 위한 집기 위주로 준비',
           '수량은 주말(하루 14건) 기준 제안값 · Waiting Room을 촬영 포인트로 바꾸면 태블릿 · 배경은 그곳에 둔다')
    groups = [
        ('01', '체크인 · 촬영', '매표', [('촬영 태블릿 + 거치대', '1'), ('촬영 배경 · 포토 스팟', '1'), ('파티 손목밴드 (색 구분)', '파티당')]),
        ('02', 'F&B 대기', 'F&B', [('파티 우선 좌석 사인', '1팀분'), ('입실 호출 화면 · 진동벨', '1')]),
        ('03', '주방 · MD storage', '보관', [('파티 전용 냉장 칸 · 케이크 라벨', '1칸'), ('소모품 선반 · 테마별 보관함', '1세트'), ('방별 벽 수납장', '4')]),
        ('04', '이동 · 정리', '파티 담당', [('서비스 카트', '1'), ('정리 카트 · 무선 청소기 · 소독제', '1세트'), ('케이크 포장 박스 · 선물 백', '파티당')]),
        ('05', '진행 · 커뮤니케이션', '파티 담당', [('무전기 · 이어피스', '4'), ('진행 태블릿', '2'), ('방 문 앞 디지털 사인', '4')]),
        ('06', '파사드 · 안전', '공통', [('스포트라이트 존 바닥 표시 · 차단봉', '1 · 4–6'), ('구급함 · 알레르기 카드', '1 · 방별'), ('인원 확인 카운터', '2')]),
    ]
    cw = (XR - XL) // 3
    rh = 1950000
    for k, (n, title, who, items) in enumerate(groups):
        col, row = k % 3, k // 3
        x = XL + col * cw
        y = TOP + row * rh
        rule(s, x, y, cw - 250000)
        s.text(x, y + 110000, cw - 250000, 280000, [(n + '  ', {'color': C1}), (title, {})], sz=14, bold=True, name='Group')
        s.text(x, y + 420000, cw - 250000, 220000, who, sz=10, color=SUB, name='Who')
        iy = y + 720000
        for it, q in items:
            s.text(x, iy, cw - 1150000, 260000, it, sz=11, name='Item')
            s.text(x + cw - 1150000, iy, 880000, 260000, q, sz=11, bold=True, color=C1, align='r', name='Qty')
            iy += 330000
    source(s, 'Source: ' + SRC_PARTY + ' · 운영 집기 수량은 주말 기준 검토용 제안값 (가정)')
    return s


SLIDES = {7: p_summary, 9: p_timeline, 14: p_weekday, 10: p_wait, 12: p_staff, 13: p_equip}

if __name__ == '__main__':
    for n, fn in SLIDES.items():
        open(os.path.join(U, 'ppt', 'slides', f'slide{n}.xml'), 'w', encoding='utf-8').write(fn().xml())
    d = os.path.join(U, 'ppt', 'slides', 'slide2.xml')
    x = open(d, encoding='utf-8').read()
    assert '<a:t>Operation </a:t>' in x or '<a:t>Party Room</a:t>' in x
    open(d, 'w', encoding='utf-8').write(x.replace('<a:t>Operation </a:t>', '<a:t>Party Room</a:t>'))
    print('written')

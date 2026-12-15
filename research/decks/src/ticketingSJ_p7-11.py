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


# ---------------------------------------------------------------- p8  시간 표시: 인쇄 밴드 · 시간 스티커 (자동화 밴드는 참고)
def picx(s, rid, x, y, w, h, descr, l=0, r=0, t=0, b=0):
    sid = s._id()
    s.parts.append(
        f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="Picture {sid}" descr="{escape(descr)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
        f'<p:blipFill><a:blip r:embed="{rid}"/><a:srcRect l="{l}" t="{t}" r="{r}" b="{b}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
        f'<p:spPr><a:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(w)}" cy="{int(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
        f'<a:ln w="9525"><a:solidFill><a:srgbClr val="{LINE}"/></a:solidFill></a:ln></p:spPr></p:pic>')


BAND_SQ = dict(l=33500, r=33500)                 # 1824x600 canvas -> centre square
CARDS = [
    ('01', '인쇄 밴드', 'Printed Wristband', [
        ('rIdImg1', '색 종이 밴드', 'wristbands.com', BAND_SQ),
        ('rIdImg2', '시각 인쇄 밴드', 'wristbands.com', BAND_SQ),
    ], ['입장 시간대별 색 구분 · 종료 시각 인쇄', 'POS · 키오스크 프린터로 현장 출력', '사례: Peppa Pig World of Play Chicago (색 밴드)']),
    ('02', '시간 스티커', 'Time Sticker', [
        ('rIdImg5', 'Sky Zone', '제공 자료', dict(t=10400, b=22900)),
        ('rIdImg6', 'Bounce! Trampoline', 'outandaboutmom.com', dict(t=14000, b=11000)),
    ], ['종료 시각을 적어 옷(가슴 · 등)에 부착', '직원이 멀리서 눈으로 확인 · 별도 장비 없음', '사례: 미국 트램펄린 파크 (Sky Zone · Bounce!)']),
]


def slide8():
    s = Slide()
    header(s, 'Time Band References',
           'AKP 입장 시간 표시는 운영이 쉽고 소모품 부담이 적은 인쇄 밴드 · 시간 스티커로 운영 (검토안)',
           '미국 트램펄린 파크는 종료 시각을 적은 스티커를 옷에 붙여 관리 — LED · 스마트 밴드는 장비 · 시스템이 필요해 참고만')
    mx = 8650000                                   # main area right edge
    section(s, XL, TOP, 'ARTE KIDS PARK PROPOSAL', '입장 시간 표시 (검토안)', w=mx - XL)
    rule(s, XL, TOP + 300000, mx - XL)
    cgap = 300000
    cw = (mx - XL - cgap) // 2
    tile, tgap = 1650000, 150000
    for k, (n, name, en, imgs, pts) in enumerate(CARDS):
        x = XL + k * (cw + cgap)
        y = TOP + 400000
        s.text(x, y, cw, 300000, [(n + '  ', {'color': C1}), (name, {})], sz=15, bold=True, name='Card title')
        s.text(x, y + 320000, cw, 220000, en, sz=10, color=SUB, name='English')
        iy = y + 640000
        for j, (rid, cap, src, crop) in enumerate(imgs):
            ix = x + j * (tile + tgap)
            picx(s, rid, ix, iy, tile, tile, cap, **crop)
            s.text(ix, iy + tile + 70000, tile, 230000, cap, sz=10.5, bold=True, name='Caption')
            s.text(ix, iy + tile + 300000, tile, 220000, src, sz=10, color=C1, name='Image source')
        by = iy + tile + 600000
        bullets(s, x, by, cw, pts, sz=10.5, gap=pt(16))

    # reference panel (small)
    rx = mx + 250000
    rw = XR - rx
    py = TOP - 80000
    s.shape(rx, py, rw, BOT - py, fill=PANEL_FILL, line=LINE, name='Panel')
    s.text(rx + 200000, py + 200000, rw - 400000, 220000, 'REFERENCE ONLY', sz=10, bold=True, color=C1, name='Panel title')
    s.text(rx + 200000, py + 420000, rw - 400000, 220000, '자동화 밴드 · 참고용', sz=10, color=SUB, name='Panel sub')
    rule(s, rx + 200000, py + 690000, rw - 400000, color='BFBFBF')
    refs = [('rIdImg3', 'LED 타이머 밴드', ['초록 → 노랑 → 빨강', 'sacoacard.com']),
            ('rIdImg4', '스마트 밴드', ['자동 시작 · 문자 연장', 'intelliplay.io'])]
    ty = py + 820000
    small = 720000
    for rid, name, d in refs:
        picx(s, rid, rx + 200000, ty, small, small, name, **BAND_SQ)
        s.text(rx + 200000 + small + 120000, ty + 40000, rw - 520000 - small, 260000, name, sz=10.5, bold=True, name='Ref name')
        s.text(rx + 200000 + small + 120000, ty + 330000, rw - 520000 - small, 520000, d, sz=10, color=SUB,
               name='Ref desc', line_spc=105000)
        ty += small + 260000
    rule(s, rx + 200000, ty, rw - 400000, color='BFBFBF')
    s.text(rx + 200000, ty + 120000, rw - 400000, 700000,
           ['출입문 리더 · 운영 시스템 연동이', '필요해 초기 구축 부담이 크다'], sz=10, color=SUB, name='Ref note', line_spc=105000)
    source(s, 'Source: wristbands.com · Peppa Pig World of Play Chicago FAQ · outandaboutmom.com(Bounce! 사진) · Sky Zone 사진: 제공 자료(원본 링크 미확인) · 자동화 밴드 이미지: sacoacard.com/access-control · intelliplay.io')
    return s


# ---------------------------------------------------------------- p9  권종 구성안 (구성안 중심)
def tagx(s, x, y, kind):
    fill, col, line = {'필수': (C1, WHITE, None), '선택': (WHITE, INK, LINE), '검토': (C2, INK, None)}[kind]
    s.shape(x, y, 560000, pt(19), fill=fill, line=line, geom='roundRect', radius=20000, text=kind, sz=10,
            color=col, bold=True, align='ctr', anchor='ctr', name='Tag')


def market_bars(s, y, items, of=12):
    bx, bw = PX + 1650000, PW - 1650000 - 750000
    for name, n in items:
        s.text(PX + 250000, y, 1400000, 240000, name, sz=10, color=INK, name='Bar label')
        s.shape(bx, y + 60000, bw, 120000, fill='E3E3E3', name='Bar track')
        s.shape(bx, y + 60000, int(bw * n / of), 120000, fill=C7, name='Bar')
        s.text(bx + bw + 80000, y, 600000, 240000, f'{n}곳', sz=10, bold=True, color=C1, name='Bar value')
        y += 330000
    return y


# ---------------------------------------------------------------- p7  운영 3안 (가격 없음)
def slide7():
    s = Slide()
    header(s, 'Operating Options',
           '평일 운영 방식 3안 비교 — 주말 · 공휴일 2시간권은 세 안이 같고, 평일 입장권과 퇴장 처리만 다르다',
           '주말 2시간권의 개인별 시간 관리 방식과 출구 처리 속도는 세 안 모두 아직 정해지지 않았다')
    section(s, XL, TOP, 'OPERATING OPTIONS', '평일 운영 3안 · 리스크')
    rule(s, XL, TOP + 300000, LW)
    rows = [
        ('기존안', '2시간 정산형', 'Timed Pass + Exit Pay', ['평일 · 주말 2시간권'], '퇴장 시 키오스크에서 띠지 스캔 · 초과 시간 정산',
         ['띠지 스캔 정산 오류', '영수증 분실', '동시 인원 관리 장치 없음']),
        ('Alt A', '세션형', 'Weekday Sessions', ['1부 12:00–15:30', '2부 16:30–20:00'], '세션별 일괄 입 · 퇴장 · 사이 30–60분 정리',
         ['콜로라도 선례 없음', '2부(방과 후) 쏠림', '중간 입장 시 시간 손해']),
        ('Alt B', '요일별 차등형', 'Weekday / Weekend', ['평일 종일권', '주말 2시간권'], '평일 체류 유도 · 주말 회전율 관리 (Kids Wonder 구조)',
         ['평일 장시간 체류 · 혼잡', '평일 동시 인원 집계 필요']),
    ]
    y, rh = TOP + 300000, 1180000
    for code, name, en, spec, desc, risks in rows:
        s.text(XL, y + 200000, 700000, 240000, code, sz=11, bold=True, color=C1, name='Code')
        s.text(XL + 760000, y + 170000, 1650000, 300000, name, sz=15, bold=True, name='Name')
        s.text(XL + 760000, y + 500000, 1650000, 240000, en, sz=10, color=SUB, name='English')
        s.text(XL + 2450000, y + 190000, 1950000, 400000, spec, sz=11, bold=True, name='Spec', line_spc=105000)
        s.text(XL + 2450000, y + 190000 + pt(11 * 1.3) * len(spec) + 60000, 1950000, 420000, desc, sz=10, color=SUB,
               name='Desc', line_spc=105000)
        s.text(XL + 4550000, y + 170000, 1780000, 220000, '리스크', sz=10, bold=True, color=C3, name='Risk label')
        bullets(s, XL + 4550000, y + 420000, 1780000, risks, sz=10, gap=pt(15))
        y += rh
        rule(s, XL, y, LW)

    py = panel(s, 'DECISION CHECK · 판단 기준')
    crit = [
        ('01', '평일 방문객', ['예상 방문객이 쾌적 수용', '520–560명을 넘는지']),
        ('02', '평일 체류 시간', ['종일권 체류 데이터 없음', 'Alt B 혼잡 · 회전율 판단 근거']),
        ('03', '출구 처리 속도', ['주말 30분마다 130–140명 퇴장 (계산)', '키오스크 · 데스크 처리량 미검증']),
        ('04', '고객 안내', ['입장 · 퇴장 규칙이 한 문장으로', '설명되는지']),
    ]
    y, ch = py + 120000, 880000
    for k, (n, t, d) in enumerate(crit):
        s.text(PX + 250000, y + 90000, 400000, 240000, n, sz=11, bold=True, color=C1, name='No')
        s.text(PX + 700000, y + 80000, PW - 950000, 260000, t, sz=12, bold=True, name='Criterion')
        s.text(PX + 700000, y + 360000, PW - 950000, 480000, d, sz=10, color=SUB, name='Criterion desc', line_spc=105000)
        y += ch
        if k < len(crit) - 1:
            rule(s, PX + 250000, y, PW - 500000, color='BFBFBF')
    source(s, 'Source: 내부 기존 운영안 · Alt A 세션 시각(2026.12) · 261211 Operation(수용 인원) · kidswonder.net (2026.12.14 확인) · 출구 처리 = 쾌적 수용 ÷ 2시간 회전 (계산)')
    return s


# ---------------------------------------------------------------- p9  권종 구성안 (가격 없음)
def slide9():
    s = Slide()
    header(s, 'Ticket & Membership Types',
           'AKP 권종은 필수 3종(생일 파티 · 기프트카드 · 단체권)과 선택 2종(회차권 또는 월 회원권 · 연간회원권)으로 구성',
           '콜로라도 경쟁시설 12곳이 많이 운영하는 상품을 기준으로 정한 검토안 — 상품별 가격 · 할인 폭은 Pricing 페이지')
    section(s, XL, TOP, 'ARTE KIDS PARK PROPOSAL', '권종 · 멤버십 구성 (검토안)')
    rule(s, XL, TOP + 300000, LW)
    rows = [
        ('01', '생일 파티', 'Birthday Party', '필수', '패키지 판매 · 사전 예약'),
        ('02', '기프트카드', 'Gift Card', '필수', '액면 금액권 · 온라인 eGift'),
        ('03', '단체권', 'Group / Field Trip', '필수', '평일 낮 · 10명 이상 · 필드트립 · 캠프'),
        ('04', '회차권 또는 월 회원권', 'Punch Pass / Monthly', '선택', '둘 중 하나 · 재방문 유도'),
        ('05', '연간회원권', 'Annual Pass', '선택', '1년 이용 · 고빈도 가족 대상'),
        ('06', '영아 무료 · 형제 할인', 'Infant / Sibling', '검토', '유료 형제 동반 시 영아 무료 우선'),
    ]
    y, rh = TOP + 300000, 610000
    for n, name, en, kind, rule_txt in rows:
        s.text(XL, y + 180000, 450000, 240000, n, sz=11, bold=True, color=C1, name='No')
        s.text(XL + 480000, y + 100000, 2550000, 280000, name, sz=14, bold=True, name='Name')
        s.text(XL + 480000, y + 360000, 2550000, 220000, en, sz=10, color=SUB, name='English')
        tagx(s, XL + 3080000, y + 175000, kind)
        s.text(XL + 3750000, y + 180000, 2580000, 280000, rule_txt, sz=11, bold=True, name='Rule')
        y += rh
        rule(s, XL, y, LW)

    py = panel(s, 'MARKET PATTERN · 콜로라도 12곳')
    s.text(PX + 250000, py + 130000, PW - 500000, 220000, '운영 시설 수', sz=10, color=SUB, name='Label')
    y = market_bars(s, py + 420000, [('생일 파티', 12), ('기프트카드', 10), ('영아 무료', 7), ('단체 · 필드트립', 7),
                                     ('월 멤버십', 7), ('다회권', 6), ('연간권', 3), ('형제 할인', 3)])
    rule(s, PX + 250000, y + 40000, PW - 500000, color='BFBFBF')
    s.text(PX + 250000, y + 140000, PW - 500000, 520000,
           ['형제 할인은 상위 6가지 밖 · 대신 "유료 형제 동반 시', '영아 무료" 운영이 많음 (Kids Empire · Bloom 등 4곳)'],
           sz=10, color=SUB, name='Panel note', line_spc=105000)
    source(s, 'Source: kidswonder.net · tumblehaus.com · bloomplaylab.com · thekidsdig.com · lavaisland.com · kidsempire.com · skyzone.com/arvada · urbanair.com · thebounceplace.com · aircity360.com · wowchildrensmuseum.org · thesandplace.com (2026.12.14 확인)')
    return s


# ---------------------------------------------------------------- p10  멤버십 · 기프트카드 구성안 (가격 없음)
def slide10():
    s = Slide()
    header(s, 'Membership & Gift Card',
           'AKP 멤버십은 월 회원권 · 연간회원권 · 기프트카드 3종으로 구성하고, 회원 혜택은 생일 파티 할인으로 묶는다',
           '회원이 유리한 시설일수록 피크 시간 · 방문 횟수를 막아 둔다 → AKP 회원권도 주말 예약 · 피크 제한을 함께 둔다')
    section(s, XL, TOP, 'ARTE KIDS PARK PROPOSAL', '멤버십 · 기프트카드 구성 (검토안)')
    rule(s, XL, TOP + 300000, LW)
    s.text(XL + 2350000, TOP + 380000, 2300000, 220000, '운영 조건', sz=10, color=SUB, name='Col head')
    s.text(XL + 4650000, TOP + 380000, 1680000, 220000, '콜로라도 사례', sz=10, color=SUB, name='Col head')
    rows = [
        ('01', '월 회원권', 'Monthly', ['주말 예약제', '피크 시간 제한'], ['7곳', 'Kids Wonder · Bloom', 'Sand Place 등']),
        ('02', '연간회원권', 'Annual Pass', ['1년 이용', '피크 제한 함께 검토'], ['3곳', 'Sky Zone · WOW', 'Kids Empire']),
        ('03', '회원 혜택', 'Member Perks', ['생일 파티 할인'], ['3곳', 'Sky Zone · Bloom', 'Sand Place']),
        ('04', '기프트카드', 'Gift Card', ['액면 금액권', '온라인 eGift'], ['10곳', '할인 없이 판매']),
    ]
    y, rh = TOP + 620000, 900000
    rule(s, XL, y, LW)
    for n, name, en, cond, mk in rows:
        s.text(XL, y + 200000, 450000, 240000, n, sz=11, bold=True, color=C1, name='No')
        s.text(XL + 480000, y + 150000, 1800000, 300000, name, sz=15, bold=True, name='Name')
        s.text(XL + 480000, y + 470000, 1800000, 220000, en, sz=10, color=SUB, name='English')
        s.text(XL + 2350000, y + 170000, 2250000, 600000, cond, sz=12, bold=True, name='Cond', line_spc=110000)
        s.text(XL + 4650000, y + 160000, 1680000, 300000, mk[0], sz=14, bold=True, color=C1, name='Count')
        s.text(XL + 4650000, y + 450000, 1680000, 420000, mk[1:], sz=10, color=SUB, name='Cases', line_spc=105000)
        y += rh
        rule(s, XL, y, LW)

    py = panel(s, 'USAGE RULES · 회원 이용 제한 (다른 주)')
    cases = [
        ('PlayWell', '뉴욕', ['하루 3시간 · 주말 오전만']),
        ("M & EM's", '뉴저지', ['평일 전용 · 월 6회']),
        ('Terra', '플로리다', ['평일 하루 1회 (Family)']),
        ('Third Space', '메릴랜드', ['수용 여유 있을 때만']),
        ('Space Club', '뉴욕', ['제한 문구 없음', '고빈도 · 프리미엄형']),
    ]
    y = py + 80000
    for k, (name, st, rl) in enumerate(cases):
        h = 640000 if len(rl) == 1 else 800000
        s.text(PX + 250000, y + 120000, 1550000, 260000, name, sz=12, bold=True, name='Case')
        s.text(PX + 250000, y + 370000, 1550000, 220000, st, sz=10, color=SUB, name='State')
        s.text(PX + 1850000, y + 130000, PW - 2100000, h - 130000, rl, sz=11, color=INK, name='Rule', line_spc=105000)
        y += h
        if k < len(cases) - 1:
            rule(s, PX + 250000, y, PW - 500000, color='BFBFBF')
    source(s, 'Source: kidswonder.net · bloomplaylab.com · thesandplace.com · skyzone.com/arvada · wowchildrensmuseum.org · kidsempire.com · playwellbrooklyn.com · mandemsimagination.com · terraplaycenter.com · thirdspaceforkids.com · spaceclub.com (2026.12.14 확인)')
    return s


# ---------------------------------------------------------------- p11  Pricing (가격 한 장)
def slide_price():
    s = Slide()
    header(s, 'Pricing',
           'AKP 가격 검토안 — 2시간권 $24–30을 기준으로 평일 입장권 · 할인 상품 · 멤버십 가격을 업계 평균에서 계산',
           '모두 시장 평균에서 계산한 범위이며 확정 가격이 아니다 · 멤버십 계산의 1회권 $30은 내부 검토안 값')
    section(s, XL, TOP, 'ARTE KIDS PARK PRICE', '권종별 가격 (계산 · 검토안)')
    groups = [
        ('입장권', [
            ('2시간권', '기존안 평일 · 3안 공통 주말', '$24–30', '내부 기존 값'),
            ('평일 세션권', 'Alt A · 3시간 30분', '$28–35', '2시간권과 종일권의 평균 (추정)'),
            ('평일 종일권', 'Alt B', '$33–41', '2시간권 × 1.38 (업계 평균)'),
        ]),
        ('할인 상품', [
            ('단체권', '평일 낮 · 10명 이상', '−30–55%', '콜로라도 7곳'),
            ('회차권', '5 · 10회', '−10–25%', 'Bloom −25% · Bounce −10%'),
            ('형제 할인 (검토)', '둘째 이상', '−10–60%', '3곳만 운영 · tumble HAUS −60%'),
        ]),
        ('멤버십', [
            ('월 회원권', '주말 예약 · 피크 제한', '$60–70', '월 2–2.3회 오면 이득 (÷ $30)'),
            ('연간회원권', '1년', '$150–450', '1회권 $30 × 5–15회 (계산)'),
            ('회원 파티 할인', '생일 파티', '10–20%', 'Sky Zone 20% · Bloom 10%'),
        ]),
    ]
    cx = [XL, XL + 1000000, XL + 3050000, XL + 4250000]   # group / item / price / basis
    y = TOP + 300000
    rule(s, XL, y, LW)
    rh = 400000
    for g, items in groups:
        s.text(cx[0], y + 110000, 950000, 240000, g, sz=11, bold=True, color=C1, name='Group')
        for k, (item, cond, price, basis) in enumerate(items):
            s.text(cx[1], y + 60000, 2000000, 220000, item, sz=11, bold=True, name='Item')
            s.text(cx[1], y + 250000, 2000000, 200000, cond, sz=10, color=SUB, name='Cond')
            s.text(cx[2], y + 90000, 1150000, 280000, price, sz=15, bold=True, color=C1, name='Price')
            s.text(cx[3], y + 110000, XL + LW - cx[3], 400000, basis, sz=10, color=SUB, name='Basis', line_spc=105000)
            y += rh
            if k < len(items) - 1:
                rule(s, cx[1], y, XL + LW - cx[1])
        rule(s, XL, y, LW)
        y += 0

    py = panel(s, 'MARKET BENCHMARK')
    # A. 종일권 vs 시간권
    s.text(PX + 250000, py + 120000, PW - 500000, 220000, '종일권 vs 가장 짧은 시간권 · 미국 6곳', sz=10, color=SUB, name='Label')
    s.text(PX + 250000, py + 330000, 1500000, 480000, '+38%', sz=28, bold=True, color=C1, name='KPI')
    s.text(PX + 1750000, py + 370000, PW - 2000000, 460000,
           ['범위 +33–43% · Lava · Bounce Place', 'Air City · Big Air'], sz=10, color=SUB, name='KPI note', line_spc=105000)
    s.text(PX + 250000, py + 860000, PW - 500000, 460000,
           ['2시간권 대비는 +13–25% (Big Air) → $27–38', '같은 가격 사례: Kids Wonder 평일 종일 = 주말 2시간 $18'],
           sz=10, color=INK, name='Note', line_spc=105000)
    y = py + 1400000
    rule(s, PX + 250000, y, PW - 500000, color='BFBFBF')
    # B. 월 회원권 할인율
    s.text(PX + 250000, y + 120000, PW - 500000, 220000, '월 회원권 · 월 4회 방문 시 1회당 할인율', sz=10, color=SUB, name='Label')
    bench = [('Kids Wonder', '$69', '−4%'), ('Bloom Play Lab', '$60', '−6%'), ('The Sand Place', '$60', '−25%'),
             ('Sky Zone Arvada', '$24.99', '−79%'), ('Urban Air Aurora', '$19.99', '−83%')]
    y += 400000
    for name, price, disc in bench:
        s.text(PX + 250000, y, 1900000, 240000, name, sz=10, name='Bench name')
        s.text(PX + 2200000, y, 900000, 240000, price, sz=10, color=SUB, name='Bench price')
        s.text(PX + 3200000, y, 700000, 240000, disc, sz=10.5, bold=True, color=C1, name='Bench disc')
        y += 262000
    rule(s, PX + 250000, y + 30000, PW - 500000, color='BFBFBF')
    s.text(PX + 250000, y + 110000, PW - 500000, 460000,
           ['놀이시설은 월 $60–69 (월 3–4회에 이득)', '트램펄린 체인은 월 $20–25 (1회만 와도 이득)'],
           sz=10, color=SUB, name='Panel note', line_spc=105000)
    source(s, 'Source: lavaisland.com · thebounceplace.com · aircity360.com(리서치 시트) · bigairusa.com · kidswonder.net · bloomplaylab.com · thesandplace.com · tumblehaus.com · skyzone.com/arvada · urbanair.com · kidsempire.com (2026.12.14 확인) · 2시간권 $24–30 · 1회권 $30: 내부 검토안')
    return s


SLIDES = {7: slide7, 8: slide8, 9: slide9, 10: slide10, 12: slide_price}

if __name__ == '__main__':
    for n, fn in SLIDES.items():
        open(os.path.join(U, 'ppt', 'slides', f'slide{n}.xml'), 'w', encoding='utf-8').write(fn().xml())
    print('written')

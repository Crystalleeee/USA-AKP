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


# ---------------------------------------------------------------- p7  운영 3안 + 종일권 가격 차이
def slide7():
    s = Slide()
    header(s, 'Operating Options',
           '평일 운영 방식 3안 비교 — 주말 · 공휴일 2시간권은 세 안이 같고, 평일 입장권과 퇴장 처리만 다르다',
           '업계는 종일권을 가장 짧은 시간권보다 평균 38% 높게 책정 → 2시간권 $24–30 기준 종일권은 $33–41')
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

    py = panel(s, 'ALL-DAY PASS PRICE GAP')
    s.text(PX + 250000, py + 150000, 1700000, 200000, '업계 평균 (미국 6곳)', sz=10, color=SUB, name='KPI label')
    s.text(PX + 250000, py + 360000, 1800000, 520000, '+38%', sz=32, bold=True, color=C1, name='KPI')
    s.text(PX + 2150000, py + 150000, 1800000, 200000, 'AKP 종일권 (계산)', sz=10, color=SUB, name='KPI label')
    s.text(PX + 2150000, py + 360000, 1900000, 520000, '$33–41', sz=32, bold=True, color=C1, name='KPI')
    s.text(PX + 250000, py + 900000, PW - 500000, 220000, '종일권 = 가장 짧은 시간권 대비 · AKP = 2시간권 $24–30 × 1.38', sz=10,
           color=SUB, name='KPI note')
    y = py + 1200000
    rule(s, PX + 250000, y, PW - 500000, color='BFBFBF')
    y = prow(s, y, '범위', '+33–43% · 평균 +$7.7', 420000)
    y = prow(s, y, '사례', ['Lava $18 → $24 · Bounce $15 → $20', 'Air City $20.99 → $29.99', 'Big Air $25 → $35'], 760000)
    y = prow(s, y, '2시간권 대비', 'Big Air 2곳 +13–25% → $27–38', 420000)
    prow(s, y, '반대 사례', 'Kids Wonder 평일 종일 = 주말 2시간 $18', 420000, bottom_rule=False)
    source(s, 'Source: lavaisland.com · thebounceplace.com · aircity360.com(리서치 시트) · bigairusa.com · kidswonder.net (2026.12.14 확인) · 기존안 · Alt A 시각: 내부 운영안')
    return s


# ---------------------------------------------------------------- p8  시간 표시 수단 이미지
IMGS = [  # rid, name, line1, line2, source
    ('rIdImg1', '색 종이 밴드', '입장 시간대별 색 · 개당 약 $0.07', '사례: Peppa Pig Chicago', 'wristbands.com'),
    ('rIdImg2', '시각 인쇄 밴드', '입장 · 종료 시각 인쇄 · 약 $0.16', 'POS · 키오스크 프린터 출력', 'wristbands.com'),
    ('rIdImg3', 'LED 타이머 밴드', '초록 → 노랑 → 빨강 색 변화', '사례: Sacoa · Altitude', 'sacoacard.com'),
    ('rIdImg4', '스마트 밴드', '시간 자동 시작 · 문자 연장', '사례: Intelliplay', 'intelliplay.io'),
    ('rIdImg5', '자동 만료 스티커', '시간 경과 시 VOID 표시 · 옷 부착', '24시간 제품 · 놀이시설 사례 미확인', 'webstaurantstore.com'),
]


def slide8():
    s = Slide()
    header(s, 'Time Band References',
           '입장 시간대 표시 수단 — 종이 밴드(색 · 시각 인쇄) → LED → 스마트 밴드 순으로 자동화되고 비용도 커진다',
           '옷에 붙이는 시간 스티커는 미국 놀이시설 사례를 찾지 못해, 자동 만료 스티커 제품을 참고로 넣었다')
    section(s, XL, TOP, 'REFERENCES', '시간대 밴드 · 스티커', w=XR - XL)
    gap = 150000
    tw = (XR - XL - gap * 4) // 5
    ih = int(tw / 1.52)
    y0 = TOP + 330000
    for k, (rid, name, l1, l2, src) in enumerate(IMGS):
        x = XL + k * (tw + gap)
        pic(s, rid, x, y0, tw, ih, name)
        ty = y0 + ih + 110000
        s.text(x, ty, tw, 260000, name, sz=12, bold=True, name='Name')
        s.text(x, ty + 290000, tw, 500000, [l1, l2], sz=10, color=SUB, name='Desc', line_spc=105000)
        s.text(x, ty + 760000, tw, 220000, '이미지: ' + src, sz=10, color=C1, name='Image source')

    y = 5120000
    section(s, XL, y, 'COST LEVEL', 'AKP 조합 예시', w=XR - XL)
    rule(s, XL, y + 300000, XR - XL)
    cols = [
        ('01', '저비용', ['시간대 색 밴드 · 스티커 + 30분 자동 방송', '밴드 개당 약 $0.07 · Peppa Pig Chicago 방식']),
        ('02', '시각 인쇄', ['종료 시각 인쇄 밴드 · 스티커 (Boca 프린터)', '개당 약 $0.16 + 프린터(가격 비공개)']),
        ('03', '자동화', ['LED · 스마트 밴드 + 출입문 리더 + 보호자 문자', '초기 $32,425+ · 월 $378+ (Intelliplay 기준)']),
    ]
    cw = (XR - XL) // 3
    for k, (n, t, d) in enumerate(cols):
        x = XL + k * cw
        s.text(x, y + 400000, cw - 200000, 260000, [(n + '  ', {'color': C1}), (t, {})], sz=12, bold=True, name='Col title')
        s.text(x, y + 680000, cw - 200000, 480000, d, sz=10, color=SUB, name='Col desc', line_spc=105000)
    source(s, 'Source: wristbands.com · sacoacard.com/access-control · intelliplay.io · webstaurantstore.com (C-Line Time\'s Up) · Peppa Pig World of Play Chicago FAQ (2026.12.14 확인)')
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


def slide9():
    s = Slide()
    header(s, 'Ticket & Membership Types',
           'AKP 권종은 필수 3종(생일 파티 · 기프트카드 · 단체권)과 선택 2종(회차권 또는 월 회원권 · 연간회원권)으로 구성',
           '콜로라도 경쟁시설 12곳이 많이 운영하는 상품과 할인 폭을 기준으로 정한 검토안')
    section(s, XL, TOP, 'ARTE KIDS PARK PROPOSAL', '권종 · 멤버십 구성 (검토안)')
    rule(s, XL, TOP + 300000, LW)
    rows = [
        ('01', '생일 파티', 'Birthday Party', '필수', '패키지 판매 · 할인 상품 아님'),
        ('02', '기프트카드', 'Gift Card', '필수', '액면 금액권 · 온라인 eGift'),
        ('03', '단체권', 'Group / Field Trip', '필수', '평일 낮 · 10명 이상 · −30–55%'),
        ('04', '회차권 또는 월 회원권', 'Punch Pass / Monthly', '선택', '회차권 −10–25% · 월 $60–70'),
        ('05', '연간회원권', 'Annual Pass', '선택', '1회권 5–15회 가격'),
        ('06', '영아 무료 · 형제 할인', 'Infant / Sibling', '검토', '영아 무료(형제 동반) 우선 · 형제 할인 여부'),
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
           ['할인 폭: 단체 −30–55% · 다회권 −10–25%', '형제 −10–60%(3곳) · 연간권 1회권 5–15회'], sz=10, color=SUB,
           name='Panel note', line_spc=105000)
    source(s, 'Source: kidswonder.net · tumblehaus.com · bloomplaylab.com · thekidsdig.com · lavaisland.com · kidsempire.com · skyzone.com/arvada · urbanair.com · thebounceplace.com · aircity360.com · wowchildrensmuseum.org · thesandplace.com (2026.12.14 확인)')
    return s


# ---------------------------------------------------------------- p10  멤버십 · 기프트카드 구성안
def slide10():
    s = Slide()
    header(s, 'Membership & Gift Card',
           'AKP 멤버십은 월 회원권 $60–70 · 연간회원권 · 기프트카드로 구성하고, 회원 혜택은 파티 할인 중심',
           '월 회원권은 1회권 $30 기준 월 2–2.3회에 손익분기 → 주말 예약 · 피크 제한 조건을 함께 둔다')
    section(s, XL, TOP, 'ARTE KIDS PARK PROPOSAL', '멤버십 · 기프트카드 구성 (검토안)')
    # KPI band
    ky = TOP + 330000
    kpis = [('월 회원권', '$60–70'), ('손익분기 (1회권 $30)', '월 2–2.3회'), ('연간회원권', '1회권 5–15회')]
    kw = LW // 3
    for k, (lab, val) in enumerate(kpis):
        x = XL + k * kw
        s.text(x, ky, kw - 100000, 220000, lab, sz=10, color=SUB, name='KPI label')
        s.text(x, ky + 230000, kw - 100000, 480000, val, sz=24, bold=True, color=C1, name='KPI')
    rule(s, XL, ky + 800000, LW)
    rows = [
        ('01', '월 회원권', 'Monthly', '주말 예약 · 피크 시간 제한', '월 $60–70 · 콜로라도 놀이시설 $60–69와 같은 수준'),
        ('02', '연간회원권', 'Annual Pass', '$150–450 (계산)', '1회권 $30 × 5–15회 · 가격 미정'),
        ('03', '회원 혜택', 'Member Perks', '파티 할인 10–20%', '업계: Sky Zone 20% · Bloom 10%'),
        ('04', '기프트카드', 'Gift Card', '할인 없는 금액권', '온라인 eGift · 선물 수요 (12곳 중 10곳)'),
    ]
    y, rh = ky + 800000, 700000
    for n, name, en, main, cond in rows:
        s.text(XL, y + 190000, 450000, 240000, n, sz=11, bold=True, color=C1, name='No')
        s.text(XL + 480000, y + 120000, 1800000, 280000, name, sz=14, bold=True, name='Name')
        s.text(XL + 480000, y + 390000, 1800000, 220000, en, sz=10, color=SUB, name='English')
        s.text(XL + 2350000, y + 120000, 3980000, 280000, main, sz=13, bold=True, color=C1, name='Main')
        s.text(XL + 2350000, y + 400000, 3980000, 240000, cond, sz=10, color=SUB, name='Cond')
        y += rh
        rule(s, XL, y, LW)

    py = panel(s, 'MARKET BENCHMARK · 월 4회 방문 시 할인율')
    bench = [('Kids Wonder', '$69', '−4%'), ('Bloom Play Lab', '$60', '−6%'), ('The Sand Place', '$60', '−25%'),
             ('Sky Zone Arvada', '$24.99', '−79%'), ('Urban Air Aurora', '$19.99', '−83%')]
    y = py + 120000
    for name, price, disc in bench:
        s.text(PX + 250000, y, 1900000, 240000, name, sz=10, name='Bench name')
        s.text(PX + 2200000, y, 900000, 240000, price, sz=10, color=SUB, name='Bench price')
        s.text(PX + 3200000, y, 700000, 240000, disc, sz=10.5, bold=True, color=C1, name='Bench disc')
        y += 300000
    rule(s, PX + 250000, y + 40000, PW - 500000, color='BFBFBF')
    y = prow(s, y + 40000, '연간권', 'Sky Zone 5.3회 · WOW 11.3회 · Kids Empire 14.6회 가격', 600000)
    prow(s, y, '피크 제한', ['PlayWell 주말 오전만', 'M&EM\'s 평일만 · Terra 하루 1회'], 600000, bottom_rule=False)
    source(s, 'Source: kidswonder.net · bloomplaylab.com · thesandplace.com · skyzone.com/arvada · urbanair.com · wowchildrensmuseum.org · kidsempire.com · playwellbrooklyn.com · mandemsimagination.com · terraplaycenter.com (2026.12.14 확인) · 1회권 $30 = AKP 검토안')
    return s


SLIDES = {7: slide7, 8: slide8, 9: slide9, 10: slide10}

if __name__ == '__main__':
    for n, fn in SLIDES.items():
        open(os.path.join(U, 'ppt', 'slides', f'slide{n}.xml'), 'w', encoding='utf-8').write(fn().xml())
    print('written')

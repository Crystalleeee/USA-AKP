"""SJ deck v2: rebuild p7 (기존 운영안 · Alt A · Alt B + 가격 차이), p8 (밴드 · 스티커 이미지), p9 (권종 · 멤버십 유형), p10 (멤버십 · 할인율)."""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import Slide, X0, X1, W, C1, C2, C3, C4, C5, C6, C7, C8, INK, SUB, LINE, GRAY, WHITE, pt
from xml.sax.saxutils import escape

BASE = os.path.dirname(os.path.abspath(__file__))
U = os.path.join(BASE, 'u')
IMG = os.path.join(BASE, 'img')
SUBY = 1524000


def header(s, title, sub):
    s.text(736600, 317500, 1600000, 200000, 'operation', sz=10, color='050503', name='Section label')
    s.text(736600, 1028700, 10731500, 523220, title, sz=28, bold=True, color='000000', name='Title')
    s.text(736600, SUBY, 10200000, 420000, sub, sz=12, color=SUB, name='Subtitle')


def pic(s, rid, x, y, w, h, descr):
    sid = s._id()
    s.parts.append(
        f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="Picture {sid}" descr="{escape(descr)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
        f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
        f'<p:spPr><a:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(w)}" cy="{int(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')


def bullets(s, x, y, w, items, sz=10.5, gap=None, color=INK):
    gap = gap or pt(sz + 7)
    for it in items:
        s.shape(x, y + pt(sz * 0.45), pt(4), pt(4), fill=SUB, geom='ellipse', name='Dot')
        s.text(x + pt(10), y, w - pt(10), gap, it, sz=sz, color=color, name='Bullet')
        y += gap
    return y


# ---------------------------------------------------------------- p7
def slide7():
    s = Slide()
    header(s, 'Ticketing System',
           '평일 운영 방식 3안 비교 — 기존 운영안은 평일 · 주말 모두 2시간권 + 퇴장 정산, Alt A · B는 평일만 다르고 주말 2시간권은 같다')
    s.label(X0, 1880000, 'OPERATING TYPE · 리스크')
    gap = 160000
    cw = (W - 2 * gap) / 3
    cy, ch = 2110000, 2500000
    cards = [
        ('기존 운영안', SUB, WHITE, '평일 · 주말 2시간권 + 퇴장 정산',
         [('2시간', [(1.0, C7, '입장 시각부터 개인별 2시간')])],
         [('2시간', [(1.0, C7, '입장 시각부터 개인별 2시간')])],
         '퇴장 시 키오스크에서 띠지 스캔 · 초과 시간 정산',
         ['띠지 스캔 정산 오류', '영수증 분실', '동시 인원 관리 장치 없음']),
        ('ALT A', C1, WHITE, '평일 1부 · 2부 세션 + 주말 2시간권',
         [('세션', [(0.47, C1, '1부 12:00–15:30'), (0.06, None, ''), (0.47, C1, '2부 16:30–20:00')])],
         [('2시간', [(1.0, C7, '입장 시각부터 개인별 2시간')])],
         '세션별 일괄 입장 · 퇴장 · 세션 사이 30–60분 정리',
         ['콜로라도 선례 없음 (다른 주 소형 시설만)', '2부(방과 후) 세션 쏠림', '세션 중간 입장 시 시간 손해 · 고객 안내 부담']),
        ('ALT B', C2, INK, '평일 무제한 + 주말 2시간권',
         [('무제한', [(1.0, C2, '입장 후 마감까지')])],
         [('2시간', [(1.0, C7, '입장 시각부터 개인별 2시간')])],
         '평일 마감까지 이용 · Kids Wonder와 같은 구조',
         ['평일 장시간 체류로 혼잡 · 회전율 저하', '평일 동시 인원 관리 장치 필요 (입 · 퇴장 집계)']),
    ]
    for i, (tag, tfill, tcol, title, wk, we, desc, risks) in enumerate(cards):
        x = X0 + i * (cw + gap)
        s.shape(x, cy, cw, ch, fill=GRAY, name='Card')
        px, iw = x + 160000, cw - 320000
        s.tag(px, cy + 110000, tag, tfill, tcol, sz=10, w=pt(78) if tag == '기존 운영안' else pt(46))
        s.text(px, cy + 110000 + pt(22), iw, pt(20), title, sz=13, bold=True, name='Card title')
        ty = cy + 110000 + pt(46)
        for lab, rows in (('평일', wk), ('주말', we)):
            s.text(px, ty, pt(30), pt(18), lab, sz=10, bold=True, anchor='ctr', name='Row label')
            bx, bw = px + pt(34), iw - pt(34)
            s.shape(bx, ty, bw, pt(18), fill=WHITE, line=LINE, name='Track')
            cx = bx + pt(3)
            for frac, col, txt in rows[0][1]:
                ww = (bw - pt(6)) * frac
                if col:
                    s.shape(cx, ty + pt(3), ww, pt(12), fill=col, text=txt, sz=10, bold=True,
                            color=WHITE if col in (C1,) else INK, align='ctr', anchor='ctr', name='Seg')
                cx += ww
            ty += pt(22)
        s.text(px, ty, iw, pt(16), desc, sz=10.5, color=SUB, name='Desc')
        ry = ty + pt(21)
        s.tag(px, ry, '리스크', C3, WHITE, sz=10, w=pt(46))
        bullets(s, px, ry + pt(21), iw, risks, sz=10.5, gap=pt(15.5))
    s.text(X0, cy + ch + 50000, W, pt(16),
           [('공통  ', {'bold': True, 'color': C1}), ('주말 2시간권은 세 안 모두 자율 입퇴장 → 개인별 시간 관리 방식 필요 (6p)', {})],
           sz=10.5, color=INK, name='Common')
    # price gap
    py = 4960000
    s.label(X0, py, 'ALL DAY PASS vs 시간권 · 미국 6곳 공식 요금 (아동 1인)')
    ky = py + 250000
    s.shape(X0, ky, 2300000, 900000, fill=GRAY, name='KPI')
    s.text(X0 + 140000, ky + 50000, 2100000, pt(30), '+38%', sz=26, bold=True, color=C1, name='KPI num')
    s.text(X0 + 140000, ky + 50000 + pt(32), 2100000, pt(28),
           ['종일권 = 가장 짧은 시간권 대비 평균', '평균 +$7.7 · 범위 +33–43%'], sz=10, color=SUB, name='KPI desc')
    colw = [1250000] + [1040000] * 6
    tx = X0 + 2300000 + 160000
    rows = [['', 'Lava (CO)', 'Lava (AZ)', 'Bounce Place (CO)', 'Air City 360 (CO)', 'Big Air (TN)', 'Big Air (WA)'],
            [[('시간권', {'bold': True})], '1시간 $18', '1시간 $16', '1시간 $15', '90분 $20.99', '90분 $25', '90분 $25'],
            [[('종일권', {'bold': True})], '$24', '$22', '$20', '$29.99', '$35', '$35'],
            [[('차이', {'bold': True, 'color': C1})], [('+$6 · +33%', {'color': C1, 'bold': True})], [('+$6 · +38%', {'color': C1, 'bold': True})],
             [('+$5 · +33%', {'color': C1, 'bold': True})], [('+$9 · +43%', {'color': C1, 'bold': True})],
             [('+$10 · +40%', {'color': C1, 'bold': True})], [('+$10 · +40%', {'color': C1, 'bold': True})]]]
    s.table(tx, ky, [900000] + [(X1 - tx - 900000) / 6] * 6, rows, [330000, 225000, 225000, 225000], sz=10)
    s.source('2시간권 대비 종일권은 Big Air 2곳 +13–25%(2시간 $28 · $31 → $35). Source: lavaisland.com · thebounceplace.com · aircity360.com · bigairusa.com (2026.12.14 확인)')
    return s


# ---------------------------------------------------------------- p8
IMGS = [('akp_band_tyvek.jpg', '색 종이 밴드 (Tyvek)', '입장 시간대마다 색 지정 · 개당 약 $0.07',
         '사례: Peppa Pig Chicago 세션별 색 밴드', 'wristbands.com (PDC)'),
        ('akp_band_thermal.jpg', '시각 인쇄 밴드 (열전사)', '입장 · 종료 시각을 밴드에 인쇄 · 개당 약 $0.16',
         'POS · 키오스크 프린터로 출력 (Boca · PDC)', 'wristbands.com (PDC)'),
        ('akp_band_led.jpg', 'LED 타이머 밴드', '밴드 안 타이머 · 남은 시간에 따라 초록 → 노랑 → 빨강',
         '사례: Sacoa Time Tracker · Altitude Trampoline', 'sacoacard.com'),
        ('akp_band_smart.jpg', '스마트 밴드 (BLE · RFID)', '예약에 배정하면 시간 시작 · 문자로 연장 · 출입문 경보',
         '사례: Intelliplay (Altitude · Slick City 등)', 'intelliplay.io'),
        ('akp_sticker_expire.jpg', '자동 만료 스티커 (옷 부착)', '시간이 지나면 VOID 표시 · 옷에 붙이는 방문자 스티커',
         '24시간 만료 제품 · 2시간용 · 놀이시설 사례 미확인', 'C-Line Time\'s Up (webstaurantstore.com)')]


def slide8():
    s = Slide()
    header(s, 'Ticketing System',
           ['입장 시간대별 팔찌 · 스티커 레퍼런스 — 종이 밴드(색 · 시각 인쇄) → LED · 스마트 밴드 순으로 자동화',
            '옷에 붙이는 시간 스티커는 미국 놀이시설 사례를 찾지 못해 제품과 AKP 적용 예시로 대신함'])
    s.label(X0, 2070000, 'WRISTBAND & STICKER REFERENCES')
    gap = 160000
    tw = (W - 2 * gap) / 3
    ih = 1250000
    rh = 2010000
    for k in range(6):
        r, c = divmod(k, 3)
        x = X0 + c * (tw + gap)
        y = 2300000 + r * (rh + 110000)
        if k < 5:
            f, t, d, ex, src = IMGS[k]
            pic(s, f'rIdImg{k + 1}', x, y, tw, ih, t)
        else:
            t, d, ex, src = 'AKP 적용 예시 (목업)', '입장 시간대 색 + 종료 시각 스티커를 보호자 · 아동 옷에 부착', '색만 보고 퇴장 안내 · 아이가 떼거나 잃어버릴 수 있음(추정)', '자체 목업'
            s.shape(x, y, tw, ih, fill=GRAY, name='Mock bg')
            cols = [(C7, '12:00', '~14:00'), (C2, '12:30', '~14:30'), (C6, '13:00', '~15:00')]
            dd = 760000
            sx = x + (tw - 3 * dd - 2 * 120000) / 2
            for j, (col, a, b) in enumerate(cols):
                s.shape(sx + j * (dd + 120000), y + (ih - dd) / 2, dd, dd, fill=col, geom='ellipse',
                        text=[[(a, {'bold': True, 'sz': 11})], [(b, {'sz': 10})]], color=INK, align='ctr', anchor='ctr', name='Sticker')
        cy = y + ih + 60000
        s.text(x, cy, tw, pt(16), t, sz=11.5, bold=True, name='Tile title')
        s.text(x, cy + pt(17), tw, pt(14), d, sz=10, color=INK, name='Tile desc')
        s.text(x, cy + pt(31), tw, pt(14), ex, sz=10, color=SUB, name='Tile ex')
        s.text(x, cy + pt(45), tw, pt(14), '이미지: ' + src, sz=10, color=C1, name='Tile src')
    return s




# ---------------------------------------------------------------- p9
TYPES = [
    ('생일 파티 패키지', 12, '할인 상품 아님 · 시작가 $149–399', 'Kids Wonder $149 · Bloom $399 · Lava $350'),
    ('기프트카드 · eGift', 10, '할인 없음 · 액면 금액권', 'Urban Air · Kids Wonder · Lava · WOW 등'),
    ('영아 무료 · 보호자 포함', 7, '영아 100% 무료 · 보호자 1–2명 무료', 'Kids Empire 보호자 2명 · Sand Place 2명'),
    ('단체 · 필드트립', 7, '−30–55% (평일 낮 · 10명 이상)', 'Kids Empire $14 · Lava $15 · Bounce Place $9–12'),
    ('월 멤버십', 7, '월 4회 방문 기준 −4–83%', 'Kids Wonder $69 · Sky Zone $24.99 · Urban Air $19.99'),
    ('다회권 · 펀치패스', 6, '−10–25%', 'Bloom 10회 −25% · Bounce Place 5회 −10% · 10회 −15%'),
]


def slide9():
    s = Slide()
    header(s, 'Ticket & Membership Types',
           ['콜로라도 경쟁시설 12곳 공식 페이지 기준, 가장 많이 운영하는 권종 · 멤버십 6가지와 일반 입장권 대비 할인율',
            '파티 · 기프트카드는 거의 모든 곳이 운영하고, 멤버십 · 단체권 · 다회권은 절반 정도가 운영'])
    s.label(X0, 2120000, 'MOST COMMON PRODUCT TYPES · 12 FACILITIES')
    lw = 7000000
    cols = [1750000, 1950000, 1700000, lw - 1750000 - 1950000 - 1700000]
    hy = 2370000
    s.shape(X0, hy, lw, 300000, fill=C1, name='Head')
    xs = [X0]
    for c in cols[:-1]:
        xs.append(xs[-1] + c)
    for x, h in zip(xs, ['권종 · 멤버십', '운영 시설 (12곳 중)', '일반가 대비', '예시']):
        s.text(x + 80000, hy, 1900000, 300000, h, sz=10, bold=True, color=WHITE, anchor='ctr', name='Head text')
    rh = 520000
    y = hy + 300000
    for name, n, disc, ex in TYPES:
        s.text(xs[0] + 80000, y, cols[0] - 100000, rh, name, sz=11, bold=True, anchor='ctr', name='Type')
        bw = cols[1] - 650000
        s.shape(xs[1] + 80000, y + rh / 2 - pt(6), bw, pt(12), fill=GRAY, name='Track')
        s.shape(xs[1] + 80000, y + rh / 2 - pt(6), bw * n / 12, pt(12), fill=C7, name='Bar')
        s.text(xs[1] + 80000 + bw + 70000, y, 520000, rh, f'{n}곳', sz=11, bold=True, color=C1, anchor='ctr', name='Count')
        s.text(xs[2] + 80000, y, cols[2] - 100000, rh, disc, sz=10, color=INK, anchor='ctr', name='Disc', line_spc=105000)
        s.text(xs[3] + 80000, y, cols[3] - 100000, rh, ex, sz=10, color=SUB, anchor='ctr', name='Ex', line_spc=105000)
        s.shape(X0, y + rh - 6350, lw, 12700, fill=LINE, name='Row line')
        y += rh
    s.text(X0, y + 50000, lw, pt(30),
           ['연간권 3곳(Sky Zone · WOW · Kids Empire) · 형제 할인 3곳(−10–60%) · 오프피크 할인 2곳 · 포인트 적립 1곳(Lava)',
            '일반가 = 같은 시설의 아동 1회 기본권. 할인율은 1회당 환산 가격 기준'], sz=10, color=SUB, name='Note')
    # right: AKP
    rx = X0 + lw + 250000
    rw = X1 - rx
    s.shape(rx, 2370000, rw, 3800000, fill=GRAY, name='AKP box')
    s.tag(rx + 150000, 2370000 + 140000, 'AKP 구성 (안)', C1, WHITE, sz=10, w=pt(82))
    s.tag(rx + 150000 + pt(88), 2370000 + 140000, '검토', C5, INK, sz=10, w=pt(36))
    items = [('단체권', '필드트립 · 캠프 · Preschool', '업계 −30–55%'),
             ('회차권 또는 월 회원권', '회차권 −10–25% / 월 회원권은 3–4회 방문에 손익분기 (놀이시설)', ''),
             ('연간회원권', '연 5–15회 가격 (Sky Zone 5.3회 · Kids Empire 14.6회)', ''),
             ('기프트카드', '12곳 중 10곳 · 온라인 eGift · 선물 수요', '')]
    yy = 2370000 + 140000 + pt(30)
    for t, d, k in items:
        s.text(rx + 150000, yy, rw - 300000, pt(16), [(t, {'bold': True}), ('  ' + k, {'color': C1, 'bold': True})] if k else t,
               sz=11.5, bold=True, name='Item title')
        s.text(rx + 150000, yy + pt(17), rw - 300000, pt(30), d, sz=10, color=SUB, name='Item desc', line_spc=105000)
        yy += 760000
    s.source('Source: kidswonder.net · tumblehaus.com · bloomplaylab.com · thekidsdig.com · lavaisland.com · kidsempire.com · skyzone.com/arvada · urbanair.com · thebounceplace.com · '
             'aircity360.com · wowchildrensmuseum.org · thesandplace.com (2026.12.14 확인) · 가격이 공개되지 않은 상품도 운영 수에 포함')
    return s


# ---------------------------------------------------------------- p10
def slide10():
    s = Slide()
    header(s, 'Membership & Gift Card',
           ['월 멤버십은 놀이시설 월 $60–69(월 3–4회 방문해야 이득), 트램펄린 체인 월 $20–25(1회만 와도 이득).',
            '연간권은 1회권 5–15회 가격. 기프트카드는 할인 없는 금액권으로 판매'])
    s.label(X0, 2120000, 'MEMBERSHIP PRICE vs SINGLE ADMISSION')
    colw = [650000, 1700000, 1750000, 950000, 850000, 900000]
    rows = [['구분', '시설', '가격', '일반 1회권', '손익분기', '월 4회 시']]
    G = lambda t: [(t, {'bold': True, 'color': C1})]
    data = [('월', 'Kids Wonder', '$69/월', '$18', '3.8회', '−4%'),
            ('', 'Bloom Play Lab', '$60/월 (1자녀)', '$16', '3.8회', '−6%'),
            ('', 'The Sand Place', '$60/월 (1자녀)', '$20', '3.0회', '−25%'),
            ('', 'Sky Zone Arvada', '$24.99/월 (+가입 $10.99)', '$29.99', '0.8회', '−79%'),
            ('', 'Urban Air Aurora', '$19.99/월 (+가입 $10.99)', '$29.99', '0.7회', '−83%'),
            ('연간', 'Sky Zone Arvada', '$159.99', '$29.99', '5.3회', '—'),
            ('', 'WOW! Children\'s', '$169 (가족)', '$15 (아동)', '11.3회*', '—'),
            ('', 'Kids Empire', '$290', '$19.90', '14.6회', '—')]
    for g, f, p, one, be, d in data:
        rows.append([G(g), [(f, {'bold': True})], p, one, [(be, {'bold': True})], [(d, {'bold': True, 'color': C1})] if d != '—' else d])
    s.table(X0, 2370000, colw, rows, [300000] + [330000] * 8, sz=10.5)
    rx = X0 + sum(colw) + 250000
    rw = X1 - rx
    boxes = [('기프트카드', '10 / 12곳', '액면 금액권 · 온라인 eGift · 할인 없음'),
             ('멤버 추가 혜택', '파티 할인', 'Sky Zone 20% · Bloom 10% · Sand Place $25–50'),
             ('AKP 내부안', '월 $60–70', '콜로라도 놀이시설 월 멤버십(Kids Wonder · Bloom · Sand Place)과 같은 수준')]
    yy = 2370000
    for t, big, d in boxes:
        s.shape(rx, yy, rw, 1030000, fill=GRAY, name='Side box')
        s.text(rx + 140000, yy + 90000, rw - 280000, pt(14), t, sz=10, bold=True, color=SUB, name='Side title')
        s.text(rx + 140000, yy + 90000 + pt(15), rw - 280000, pt(24), big, sz=17, bold=True, color=C1, name='Side big')
        s.text(rx + 140000, yy + 90000 + pt(41), rw - 280000, pt(28), d, sz=10, color=INK, name='Side desc', line_spc=105000)
        yy += 1110000
    s.source(['손익분기 = 멤버십 가격 ÷ 일반 1회권 · 월 4회 시 = 4번 방문할 때 1회당 할인율 · * WOW는 아동 기준(보호자 2명 포함 시 약 5회)',
              'Source: kidswonder.net · bloomplaylab.com · thesandplace.com · skyzone.com/arvada · urbanair.com · wowchildrensmuseum.org · kidsempire.com (2026.12.14 확인)'])
    return s


SLIDES = {7: slide7, 8: slide8, 9: slide9, 10: slide10}


def attach_images():
    os.makedirs(os.path.join(U, 'ppt', 'media'), exist_ok=True)
    rels = os.path.join(U, 'ppt', 'slides', '_rels', 'slide8.xml.rels')
    s = open(rels).read()
    for k, (f, *_rest) in enumerate(IMGS):
        shutil.copy(os.path.join(IMG, f), os.path.join(U, 'ppt', 'media', f))
        rid = f'rIdImg{k + 1}'
        if rid not in s:
            s = s.replace('</Relationships>', f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{f}"/></Relationships>')
    open(rels, 'w').write(s)
    ct = os.path.join(U, '[Content_Types].xml'); c = open(ct).read()
    if 'Extension="jpg"' not in c:
        c = c.replace('<Default ', '<Default Extension="jpg" ContentType="image/jpeg"/><Default ', 1)
    open(ct, 'w').write(c)


if __name__ == '__main__':
    attach_images()
    for n, fn in SLIDES.items():
        open(os.path.join(U, 'ppt', 'slides', f'slide{n}.xml'), 'w', encoding='utf-8').write(fn().xml())
    print('written')

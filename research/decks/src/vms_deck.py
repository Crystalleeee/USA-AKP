"""AKP USA Venue Management System deck: conclusion-first main section + separate vendor research appendix.
Usage: python3 vms_deck.py <unpacked dir>   (unpacked from the party room deck; structure prepared by the caller)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import Slide, C1, C2, C3, C4, C5, INK, SUB, LINE, WHITE, pt
import partyroom_deck as P
from partyroom_deck import header, rule, section, source, panel, XL, XR, LW, PX, PW, TOP, BOT, PANEL_FILL

P.TAGS.update({'권장': (C1, WHITE, None), '일반': (C1, WHITE, None), '비교': (WHITE, INK, LINE),
               '병행': (WHITE, INK, LINE), '기본': (C4, WHITE, None), '선택': (WHITE, INK, LINE),
               '1순위': (C1, WHITE, None), '2순위': (C1, WHITE, None), '3순위': (WHITE, INK, LINE),
               '참고': (WHITE, INK, LINE), 'HW': (WHITE, INK, LINE)})
tag2 = P.tag2
FW = XR - XL


def rows_block(s, y, rows, rh=560000, w=LW, namew=1300000):
    """numbered rows: (no, name, main, sub)"""
    rule(s, XL, y, w)
    for n, name, main, sub in rows:
        s.text(XL, y + 130000, 450000, 240000, n, sz=11, bold=True, color=C1, name='No')
        s.text(XL + 480000, y + 120000, namew, 260000, name, sz=13, bold=True, name='Name')
        mx = XL + 480000 + namew + 20000
        s.text(mx, y + 80000, w - (mx - XL), 240000, main, sz=11, bold=True, name='Main')
        s.text(mx, y + 300000, w - (mx - XL), 220000, sub, sz=10, color=SUB, name='Sub')
        y += rh
        rule(s, XL, y, w)
    return y


# ---------------------------------------------------------------- A. Summary
def p_summary():
    s = Slide()
    header(s, 'Venue Management System',
           '미국 FEC는 운영 시스템(VMS) 하나에 예약 · 웨이버 · 입장 · 멤버십 · 파티 · POS를 묶고, 티켓사 · OTA는 판매 채널로 연결',
           'AKP도 운영 시스템은 직접 계약하고 Fever는 판매 채널로 둔다 — 티켓사에 운영 전체를 맡긴 미국 키즈 시설 사례는 확인 못함')
    section(s, XL, TOP, 'SUMMARY', '핵심 결론')
    rows = [
        ('01', '운영 구조', '운영 시스템이 예약 · 입장 데이터의 기준', '판매 채널(Fever · OTA)은 연동 · 재고는 한 곳에서 관리'),
        ('02', '티켓사 역할', 'Fever = 판매 · 마케팅 채널 (기본안)', 'Fever 현장 운영 포함안은 시간제 키즈 사례 확인 후 비교'),
        ('03', '구축안', '02안 티켓사 + FEC 운영 시스템 권장', '01 Fever 통합 · 03 자체 BMS는 비교안으로 유지'),
        ('04', '시간 관리', '시각 스티커 · 세션 밴드 + 방송이 기본', 'QR 체크인으로 입장 시각을 기록하는 것이 전제'),
        ('05', '데이터 권한', '예약 · 입장 · 매출 원본 데이터 AKP 보유', '계약 종료 · 티켓사 변경 시 이전 조건 명시'),
    ]
    rows_block(s, TOP + 300000, rows, rh=700000)

    py = panel(s, 'DECISIONS · 정해야 할 것')
    dec = [('결정', '운영 시스템 계약 주체', 'AKP 직접 계약'),
           ('결정', 'Fever 역할 범위', '판매 채널 / 현장 운영 포함'),
           ('확인', 'Fever ↔ 운영 시스템 연동', '예약 · 취소 · 검표 실시간 반영'),
           ('확인', '입장 시각 기록', '스티커 출력 · 현재 인원 화면의 전제'),
           ('확인', '견적 조건 통일', '기기 수 · 거래 건수 같은 기준'),
           ('결정', '우선 미팅', 'Fever → ROLLER → Semnox')]
    y = py + 40000
    for kind, t, d in dec:
        tag2(s, PX + 250000, y + 150000, kind, w=560000)
        s.text(PX + 900000, y + 110000, PW - 1150000, 240000, t, sz=11, bold=True, name='Dec')
        s.text(PX + 900000, y + 330000, PW - 1150000, 220000, d, sz=10, color=SUB, name='Dec desc')
        y += 560000
    source(s, 'Source: roller.software (channel management · company facts) · business.feverup.com (amusement · museum) · centeredgesoftware.com · parafait.com · 상세 근거는 Appendix · HTML 리서치')
    return s


# ---------------------------------------------------------------- B. Operating flow
def p_flow():
    s = Slide()
    header(s, 'Operating Flow',
           '판매 → 웨이버 → 체크인 → 식별 → 이용 → 퇴장, 6단계를 운영 시스템 하나가 기록하고 판매 채널은 앞단에 연결',
           '체크인 = 입장 시각 기록 — 시간 관리 · 현재 인원 · 정산이 모두 이 시점의 데이터에서 출발')
    section(s, XL, TOP - 80000, 'FLOW', '미국 FEC 일반 흐름 (상용 시스템 문서 · 사례 종합)', w=FW)
    steps = [('판매', ['자사 예약 페이지', 'Fever · OTA · 키오스크'], '판매 채널'),
             ('웨이버', ['예약 중 온라인 서명', '현장 태블릿 · 키오스크'], '운영 시스템'),
             ('체크인', ['QR 스캔 = 티켓 사용', '입장 시각 기록'], '운영 시스템'),
             ('식별', ['세션 색 밴드', '종료 시각 스티커'], '현장 장비'),
             ('이용', ['F&B · 파티룸 · 추가 결제', '종료 안내 (방송)'], '현장 운영'),
             ('퇴장', ['대부분 별도 확인 없음', '초과 시 정산'], '현장 운영')]
    gap = 120000
    bw = (FW - gap * 5) // 6
    y0 = TOP + 240000
    for k, (t, d, who) in enumerate(steps):
        x = XL + k * (bw + gap)
        hi = k == 2
        s.shape(x, y0, bw, 1250000, fill=(C1 if hi else PANEL_FILL), geom='roundRect', radius=6000, name='Step')
        col = WHITE if hi else INK
        s.text(x + 150000, y0 + 120000, bw - 300000, 240000, f'0{k + 1}', sz=10, bold=True, color=(WHITE if hi else C1), name='Step no')
        s.text(x + 150000, y0 + 360000, bw - 300000, 280000, t, sz=14, bold=True, color=col, name='Step title')
        s.text(x + 150000, y0 + 680000, bw - 300000, 420000, d, sz=10, color=(WHITE if hi else SUB), name='Step desc', line_spc=110000)
        s.text(x, y0 + 1300000, bw, 220000, who, sz=10, bold=True, color=C1, align='ctr', name='Owner')

    y = y0 + 1700000
    section(s, XL, y, 'SYSTEM LAYERS', '누가 맡고, AKP는 무엇을 쥐는가', w=FW)
    y += 300000
    cols = [XL, XL + 1700000, XL + 6200000, XL + 8350000]
    for x, h in zip(cols, ['레이어', '구성', '담당', 'AKP 권한']):
        s.text(x, y + 30000, 2000000, 220000, h, sz=10, color=SUB, name='Col')
    y += 280000
    rule(s, XL, y, FW)
    layers = [('판매 채널', '자사 예약 페이지 · Fever · OTA (Viator · GYG · Klook · Tiqets)', '티켓사 · OTA', '가격 · 재고 배분'),
              ('운영 시스템', '예약 · 웨이버 · 체크인 · 멤버십 · 파티 · POS · 리포트', 'VMS 업체', '원본 데이터 · 권한 설정'),
              ('현장 장비', '키오스크 · QR 스캐너 · 스티커 프린터 · POS 단말', '하드웨어 업체', '대수 · 유지보수 조건'),
              ('고객 안내', '예약 확인 이메일 · 장내 방송 · (선택) 문자 알림', '운영 시스템 · 외부', '문구 · 발송 기준')]
    for k, (a, b, c, d) in enumerate(layers):
        hi = k == 1
        s.text(cols[0], y + 90000, 1650000, 240000, a, sz=12, bold=True, color=(C1 if hi else INK), name='Layer')
        s.text(cols[1], y + 100000, 4400000, 240000, b, sz=10.5, name='Parts')
        s.text(cols[2], y + 100000, 2100000, 240000, c, sz=10.5, color=SUB, name='Owner')
        s.text(cols[3], y + 100000, XR - cols[3], 240000, d, sz=10.5, bold=True, color=(C1 if hi else INK), name='Right')
        y += 400000
        rule(s, XL, y, FW)
    source(s, 'Source: mysupport.roller.software (check-in · attendance) · roller.software (wristbands · We Rock the Spectrum) · parafait.com (time tracking) · business.feverup.com · 모든 시설이 같은 절차를 쓰지는 않음')
    return s


# ---------------------------------------------------------------- C. Ticketing partner role
def p_ticket():
    s = Slide()
    header(s, 'Ticketing Partner Role',
           '미국에서는 운영 시스템이 재고 · 예약의 기준이고, OTA · 티켓 플랫폼은 수수료를 받는 판매 채널로 붙는 구조가 가장 많이 보임',
           'Fever는 현장 매표 · 키오스크 · 검표까지 제공한다고 공개 — 시간제 키즈 시설 적용 사례는 Fever에 직접 확인 필요')
    cards = [
        ('A', 'VMS 직판 + OTA 채널', '일반',
         '운영 시스템이 재고 · 예약 기준, OTA는 연동 채널로 수수료 지급',
         'ROLLER 채널 연동: Viator · GYG · Klook · Tiqets · Groupon (Fever 미포함)',
         '조사 사례에서 가장 많이 보이는 구조'),
        ('B', '티켓 플랫폼 통합', '비교',
         '티켓사가 판매 · 현장 매표 · 키오스크 · 검표 · 대시보드까지 담당',
         'Fever 공개 기능: 박스오피스 · 키오스크 · QR · NFC · 실시간 점유 · 시즌패스',
         '운영 전체를 맡긴 미국 키즈 시설은 확인 못함'),
        ('C', '병행', '병행',
         '일상 입장은 자체 시스템, 이벤트 · 특별 상품만 티켓사',
         'Bounce Empire(콜로라도) Fever 판매 = 테마 · 칼리지 나이트 · 기금 행사 위주',
         'Fever를 신규 고객 · 이벤트 채널로 활용'),
    ]
    gap = 250000
    cw = (FW - gap * 2) // 3
    y0 = TOP - 60000
    ch = 3000000
    for k, (n, title, kind, struct, case, imp) in enumerate(cards):
        x = XL + k * (cw + gap)
        s.shape(x, y0, cw, ch, fill=WHITE, line=LINE, geom='roundRect', radius=3000, name='Card')
        ix, iw = x + 220000, cw - 440000
        s.text(ix, y0 + 200000, 500000, 320000, n, sz=20, bold=True, color=C1, name='Model')
        tag2(s, x + cw - 220000 - 600000, y0 + 250000, kind, w=600000)
        s.text(ix, y0 + 600000, iw, 280000, title, sz=14, bold=True, name='Title')
        yy = y0 + 1000000
        for lab, txt in [('구조', struct), ('확인 근거', case), ('AKP 시사점', imp)]:
            rule(s, ix, yy, iw)
            s.text(ix, yy + 70000, iw, 200000, lab, sz=10, color=SUB, name='Label')
            s.text(ix, yy + 280000, iw, 420000, txt, sz=10.5, bold=(lab == 'AKP 시사점'),
                   color=(C1 if lab == 'AKP 시사점' else INK), name='Body', line_spc=105000)
            yy += 640000
    y = y0 + ch + 200000
    rule(s, XL, y, FW)
    facts = [('OTA 수수료', 'GetYourGuide 20–30%', '공급사 페이지 공식 범위'),
             ('Fever 수수료', '비공개', '3자 추정 15–30% · 근거 미확인'),
             ('AKP 기본안', 'A 구조 + Fever 채널', 'B는 조건 확인 후 비교')]
    fw = FW // 3
    for k, (lab, val, note) in enumerate(facts):
        x = XL + k * fw
        s.text(x, y + 100000, fw - 150000, 200000, lab, sz=10, color=SUB, name='Fact label')
        s.text(x, y + 320000, fw - 150000, 300000, val, sz=15, bold=True, color=C1, name='Fact')
        s.text(x, y + 640000, fw - 150000, 200000, note, sz=10, color=SUB, name='Fact note')
    source(s, 'Source: roller.software/features/channel-management · getyourguide.supply (commission) · business.feverup.com (amusement · museum) · feverup.com (Bounce Empire) · sharetribe.com (3자 추정)')
    return s


# ---------------------------------------------------------------- D. Build options
def p_options():
    s = Slide()
    header(s, 'Build Options',
           '01 Fever 통합 · 02 티켓사 + FEC 운영 시스템 · 03 자체 BMS 중 02안을 기본으로 업체 견적 비교',
           '02안은 키즈 · 파티 · 멤버십 기능이 검증된 시스템을 쓰고, 티켓사가 바뀌어도 판매 채널만 교체하면 된다')
    opts = [
        ('01', 'Fever 통합', None, [('판매', 'Fever'), ('운영', 'Fever (FeverZone)'), ('장비', 'Fever 키오스크 · 검표')],
         ['연동 개발 최소 · 창구 하나'], ['시간제 키즈 운영 사례 미확인', '티켓사 변경 시 전체 교체']),
        ('02', '티켓사 + 운영 시스템', '권장', [('판매', 'Fever · OTA · 자사'), ('운영', 'ROLLER · Semnox · CenterEdge'), ('장비', '운영 시스템 지원 HW')],
         ['키즈 · 파티 · 멤버십 사례 다수', '티켓사 교체 = 채널만 교체'], ['Fever 연동 방식 미확인', '구독 + 수수료 이중 비용']),
        ('03', 'AKP 자체 BMS', None, [('판매', 'Fever · OTA'), ('운영', '국내 BMS 확장'), ('장비', 'POSBANK 키오스크')],
         ['2시간권 · 스티커 맞춤 구현', '키오스크 디자인 자율'], ['결제 · 환불 · 멤버십 직접 구현', '미국 현지 장애 대응 체계']),
    ]
    gap = 250000
    cw = (FW - gap * 2) // 3
    y0 = TOP - 60000
    ch = 3120000
    for k, (n, title, kind, stack, pros, cons) in enumerate(opts):
        x = XL + k * (cw + gap)
        rec = kind == '권장'
        s.shape(x, y0, cw, ch, fill=(PANEL_FILL if rec else WHITE), line=LINE, geom='roundRect', radius=3000, name='Card')
        ix, iw = x + 220000, cw - 440000
        s.text(ix, y0 + 180000, iw, 300000, [(n + '  ', {'color': C1}), (title, {})], sz=14, bold=True, name='Option')
        if rec:
            tag2(s, x + cw - 220000 - 600000, y0 + 200000, '권장', w=600000)
        yy = y0 + 600000
        for lab, v in stack:
            s.shape(ix, yy, 560000, 250000, fill=(C1 if lab == '운영' else WHITE), line=(None if lab == '운영' else LINE),
                    geom='roundRect', radius=20000, text=lab, sz=10, bold=True, color=(WHITE if lab == '운영' else INK),
                    align='ctr', anchor='ctr', name='Layer tag')
            s.text(ix + 650000, yy + 10000, iw - 650000, 240000, v, sz=10.5, bold=(lab == '운영'), name='Layer val')
            yy += 300000
        yy = y0 + 1560000
        rule(s, ix, yy, iw)
        s.text(ix, yy + 50000, iw, 200000, '장점', sz=10, bold=True, color=C4, name='Pros label')
        yy += 260000
        for p in pros:
            s.text(ix, yy, iw, 230000, p, sz=10.5, name='Pro')
            yy += 240000
        yy = y0 + 2340000
        s.text(ix, yy, iw, 200000, '리스크', sz=10, bold=True, color=C3, name='Cons label')
        yy += 220000
        for c in cons:
            s.text(ix, yy, iw, 230000, c, sz=10.5, color=SUB, name='Con')
            yy += 240000
    # comparison strip
    y = y0 + ch + 120000
    rule(s, XL, y, FW)
    hx = XL + 1700000
    colw = (FW - 1700000) // 3
    cmp_rows = [('맞춤 개발', ['낮음', '중간 (Fever 연동)', '높음']),
                ('티켓사 변경', ['전체 영향', '채널만 교체', '채널만 교체']),
                ('현지 유지보수', ['Fever 협의', '미국 법인 (ROLLER · Semnox TX)', '별도 체계 필요'])]
    for lab, vals in cmp_rows:
        s.text(XL, y + 50000, 1650000, 220000, lab, sz=10.5, bold=True, name='Cmp label')
        for k, v in enumerate(vals):
            s.text(hx + k * (colw + 0), y + 50000, cw, 220000, v, sz=10.5, bold=(k == 1), color=(C1 if k == 1 else INK), name='Cmp')
        y += 270000
        rule(s, XL, y, FW)
    source(s, 'Source: business.feverup.com · roller.software · parafait.com · semnox.com/contact-us · posbank.com · 정성 비교 (견적 · 개발 일정 미반영)')
    return s


# ---------------------------------------------------------------- E. Ops requirements
def p_require():
    s = Slide()
    header(s, 'Ops Requirements',
           '어느 안을 택하든 AKP 운영팀이 직접 확인 · 통제해야 할 항목을 업체 공통 요구사항(RFP)으로 고정',
           '핵심은 입장 시각 기록 · Fever 연동 · 데이터 권한 — 견적은 같은 조건(기기 수 · 거래 건수)으로 받아 비교')
    section(s, XL, TOP, 'REQUIREMENTS', '운영 필요 항목')
    groups = [('판매 · 예약', '자사 예약 페이지 · Fever · OTA 재고 실시간 연동'),
              ('웨이버 · 체크인', '온라인 · 키오스크 서명 · QR 체크인 = 입장 시각'),
              ('식별 · 시간', '종료 시각 스티커 · 세션 밴드 · 연장 · 초과 정산'),
              ('현장 컨트롤', '예약 · 누적 입장 · 현재 인원 구분 · 판매 중지'),
              ('상품 · 매출', '멤버십 · 파티룸 · F&B · MD POS · 결제'),
              ('고객 관리', '예약 확인 이메일 · 리뷰 · (선택) 종료 알림 문자'),
              ('데이터 · 정산', '채널별 리포트 · OTA 정산 대사 · 데이터 이전'),
              ('장비 · 유지보수', '키오스크 · 스캐너 · 프린터 · 주말 지원 · 오프라인')]
    y = TOP + 300000
    rule(s, XL, y, LW)
    half = LW // 2
    rh = 640000
    for k, (t, d) in enumerate(groups):
        col, row = k % 2, k // 2
        x = XL + col * half
        yy = y + row * rh
        s.text(x, yy + 90000, half - 150000, 240000, [(f'{k + 1:02d}  ', {'color': C1}), (t, {})], sz=12, bold=True, name='Group')
        s.text(x, yy + 350000, half - 150000, 240000, d, sz=10, color=SUB, name='Group desc')
        if col == 1:
            rule(s, XL, yy + rh, LW)
    yy = y + 4 * rh + 250000
    s.shape(XL, yy, LW, 900000, fill=PANEL_FILL, geom='roundRect', radius=6000, name='Must box')
    s.text(XL + 250000, yy + 130000, LW - 500000, 220000, 'MUST · 어느 안이든 반드시 확보', sz=10, bold=True, color=C1, name='Must title')
    mw = (LW - 500000) // 3
    for k, (t, d) in enumerate([('입장 시각 기록', '스티커 · 현재 인원의 전제'), ('Fever 실시간 연동', '예약 · 취소 · 검표'), ('원본 데이터 권한', '내보내기 · 계약 종료 시 이전')]):
        s.text(XL + 250000 + k * mw, yy + 400000, mw - 100000, 260000, t, sz=12, bold=True, name='Must')
        s.text(XL + 250000 + k * mw, yy + 640000, mw - 100000, 220000, d, sz=10, color=SUB, name='Must desc')

    py = panel(s, 'NEXT STEPS · 업체 미팅 순서')
    meet = [('1', 'Fever', '현장 운영 범위 · 키즈 사례 · 타 시스템 연동 · 수수료'),
            ('2', 'ROLLER', 'Fever 연동 · 체크인 시각 전달 · 스티커 출력'),
            ('3', 'Semnox', '게이트 없이 시간 측정 · 미국 설치 · A/S'),
            ('4', 'CenterEdge', '키오스크 체크인 · 수용 인원 관리'),
            ('5', 'POSBANK', '03안 검토 시 하드웨어 · 미국 납기')]
    y = py + 60000
    for n, who, d in meet:
        s.shape(PX + 250000, y + 140000, pt(20), pt(20), fill=(C1 if n != '5' else WHITE), line=(None if n != '5' else SUB),
                geom='ellipse', text=n, sz=10, bold=True, color=(WHITE if n != '5' else INK), align='ctr', anchor='ctr', name='Badge')
        s.text(PX + 650000, y + 110000, PW - 900000, 240000, who, sz=11.5, bold=True, name='Vendor')
        s.text(PX + 650000, y + 350000, PW - 900000, 220000, d, sz=10, color=SUB, name='Agenda')
        y += 640000
    source(s, 'Source: 업체 공통 RFP 질의 (HTML 리서치 · 운영 필요 항목 체크리스트) · C.R.S. 13-22-107 (콜로라도 보호자 웨이버) · 문자 알림은 동의 수집(TCPA) 전제의 선택 옵션')
    return s


# ---------------------------------------------------------------- Appendix: vendors
def p_vendors():
    s = Slide()
    header(s, 'Vendor Overview',
           'FEC 운영 시스템 후보는 ROLLER · Semnox · CenterEdge, 비교 대상은 Fever, 참고는 Aluvii · 하드웨어 POSBANK',
           '규모는 업체 발표 기준 · 구독료와 수수료는 6곳 모두 비공개라 견적이 필요')
    cols = [XL, XL + 1650000, XL + 3500000, XL + 5600000, XL + 8600000]
    heads = ['업체', '성격', '규모', 'AKP 관점 강점', '확인 필요']
    y = TOP - 60000
    for x, h in zip(cols, heads):
        s.text(x, y, 2000000, 220000, h, sz=10, color=SUB, name='Col')
    y += 270000
    rule(s, XL, y, FW)
    rows = [('ROLLER', '1순위', '클라우드 VMS', ['3,500+ 시설', '본사 Austin, TX'], ['세션별 밴드 색 자동', '키즈 사례 최다 · CO 2곳'], ['Fever 연동', '퇴장 집계']),
            ('Semnox', '2순위', 'VMS + RFID · 키오스크', ['3,000+ 사이트', '미국 사무소 TX'], ['입장 시각 타이머', '초과 요금 자동 부과'], ['게이트 없는 운영', '미국 A/S']),
            ('CenterEdge', '3순위', '미국 FEC 전문', ['약 1,000 시설', 'Roxboro, NC'], ['키오스크 체크인 · 본인 확인', '수용 인원 · 시간제 입장'], ['고객 알림은 파트너', '키즈 사례']),
            ('Fever', '비교', '티켓 유통 + 현장 운영', ['글로벌 티켓 플랫폼'], ['판매 · 키오스크 · 검표', '실시간 점유 현황'], ['키즈 시설 사례', '수수료 비공개']),
            ('Aluvii', '참고', '웹 기반 VMS', ['CO: Bounce Place'], ['사전 구매 티켓 키오스크 출력'], ['SMS 기능 표기 불일치']),
            ('POSBANK', 'HW', '키오스크 · POS 제조', ['본사 서울 · 80개국'], ['키오스크 디자인 자율'], ['미국 거점 · CO A/S'])]
    rh = 590000
    for name, kind, kindtxt, scale, pros, chk in rows:
        s.text(cols[0], y + 90000, 1500000, 260000, name, sz=13, bold=True, name='Vendor')
        tag2(s, cols[0], y + 350000, kind, w=600000)
        s.text(cols[1], y + 100000, 1800000, 420000, kindtxt, sz=10.5, name='Kind')
        s.text(cols[2], y + 100000, 2000000, 420000, scale, sz=10.5, color=SUB, name='Scale', line_spc=105000)
        s.text(cols[3], y + 100000, 2950000, 420000, pros, sz=10.5, bold=True, name='Pros', line_spc=105000)
        s.text(cols[4], y + 100000, XR - cols[4], 420000, chk, sz=10.5, color=SUB, name='Check', line_spc=105000)
        y += rh
        rule(s, XL, y, FW)
    source(s, 'Source: roller.software (company facts · wristbands) · parafait.com · semnox.com · centeredgesoftware.com (kiosk · admissions · product guide) · business.feverup.com · aluvii.com · posbank.com')
    return s


def p_matrix():
    s = Slide()
    header(s, 'Feature Matrix',
           '키오스크 · 웨이버 · 수용 인원은 모두 지원, 차이는 입장 시각 기준 시간 측정 · 퇴장 반영 · Fever 연동에서 갈림',
           '○ 공식 확인 · △ 일부 확인 또는 연동 필요 · — 공개 자료 없음 (기능이 없다는 뜻은 아님)')
    vend = ['ROLLER', 'Semnox', 'CenterEdge', 'Aluvii', 'Fever']
    feats = [('셀프 키오스크 (현장 구매)', ['○', '○', '○', '○', '○']),
             ('사전 예약 키오스크 체크인', ['△', '○', '○', '○', '○']),
             ('전자 웨이버', ['○', '○', '○', '○', '—']),
             ('시간대 · 수용 인원 관리', ['○', '○', '○', '○', '○']),
             ('세션별 밴드 · 스티커 구분', ['○', '○', '△', '△', '△']),
             ('입장 시각 기준 시간 측정 · 초과 과금', ['—', '○', '△', '—', '—']),
             ('현재 인원 (퇴장 반영)', ['△', '○', '—', '—', '○']),
             ('OTA · 채널 연동', ['○', '△', '△', '△', '○']),
             ('Fever 연동', ['—', '—', '—', '—', '자체']),
             ('멤버십 · 패스', ['○', '○', '△', '○', '○']),
             ('파티 예약', ['○', '○', '△', '○', '—'])]
    lw = 3600000
    vw = (FW - lw) // 5
    y = TOP - 80000
    s.shape(XL, y, FW, 330000, fill=C1, name='Head')
    s.text(XL + 100000, y + 60000, lw, 220000, '기능', sz=10.5, bold=True, color=WHITE, name='Head txt')
    for k, v in enumerate(vend):
        s.text(XL + lw + k * vw, y + 60000, vw, 220000, v, sz=10.5, bold=True, color=WHITE, align='ctr', name='Head txt')
    y += 330000
    rh = 335000
    colr = {'○': C4, '△': C5, '—': SUB, '자체': INK}
    for f, vals in feats:
        hi = f.startswith('입장 시각') or f.startswith('Fever') or f.startswith('현재 인원')
        s.text(XL + 100000, y + 60000, lw, 220000, f, sz=10.5, bold=hi, color=(C1 if hi else INK), name='Feat')
        for k, v in enumerate(vals):
            s.text(XL + lw + k * vw, y + 40000, vw, 260000, v, sz=(13 if v in '○△—' else 10.5), bold=True,
                   color=colr[v], align='ctr', name='Mark')
        y += rh
        rule(s, XL, y, FW)
    source(s, 'Source: 업체 공식 페이지 · 지원 문서 (roller.software · mysupport.roller.software · parafait.com · centeredgesoftware.com · support.aluvii.com · business.feverup.com) · 2026.12 확인')
    return s


def p_refs():
    s = Slide()
    header(s, 'Reference Facilities',
           'ROLLER는 키즈 · 플레이 프랜차이즈, Semnox는 대형 체인 RFID와 시간 관리, Fever는 이벤트 판매에서 사례가 확인됨',
           '미국 시설만 · 수치는 업체 사례 · 기사 기준 (발행 시점이 오래된 사례는 연도 표기)')
    cols = [XL, XL + 1500000, XL + 4300000, XL + 9200000]
    y = TOP - 60000
    for x, h in zip(cols, ['업체', '시설', '내용', '출처']):
        s.text(x, y, 2000000, 220000, h, sz=10, color=SUB, name='Col')
    y += 270000
    rule(s, XL, y, FW)
    rows = [('ROLLER', 'We Rock the Spectrum', '34개 주 약 200지점 · 120+ 지점 6개월 내 전환 · 온라인 예약 3% → 40%+', 'roller.software'),
            ('ROLLER', 'Slick City Action Park', '미국 40+ 지점 실내 슬라이드 파크 프랜차이즈', 'roller.software'),
            ('ROLLER', 'Amp Up Action Park (MO)', '50,000 sf · 온라인 파티 예약 30% → 75% · 수용 인원 관리', 'roller.software'),
            ('Semnox', 'Chuck E. Cheese', 'RFID Play Pass 미국 직영 500+ 매장 (2020)', 'replaymag.com'),
            ('Semnox', 'Splash Shack (TX)', 'RFID 밴드 · 수용 인원 모듈로 체크인 · 체크아웃', 'inparkmagazine.com'),
            ('CenterEdge', 'Sky Zone', '위키백과 고객 목록 (2차 출처) · Arvada 웨이버는 현재 ROLLER', 'wikipedia.org'),
            ('Fever', 'Bounce Empire (CO)', '50,000 sf · Fever 판매는 테마 · 이벤트 나이트 위주', 'feverup.com'),
            ('Appetize', 'Urban Air', '북미 100+ 지점 주문 · 결제 POS (2020)', 'vendingtimes.com'),
            ('Altru', "Qubein Children's Museum", '개관 시 도입 · 다른 어린이 박물관 추천', 'blackbaud.com')]
    rh = 425000
    for v, f, d, src in rows:
        s.text(cols[0], y + 90000, 1450000, 240000, v, sz=10.5, bold=True, color=C1, name='Vendor')
        s.text(cols[1], y + 90000, 2750000, 240000, f, sz=11, bold=True, name='Facility')
        s.text(cols[2], y + 90000, 4850000, 240000, d, sz=10.5, name='Desc')
        s.text(cols[3], y + 90000, XR - cols[3], 240000, src, sz=10, color=SUB, name='Src')
        y += rh
        rule(s, XL, y, FW)
    source(s, 'Source: roller.software/blog (we-rock-the-spectrum · scaling-success-slick-city-webinar · case-study-amp-up-action-park) · replaymag.com/?p=13272 · inparkmagazine.com/semnox-splash-shack · en.wikipedia.org/wiki/CenterEdge_Software · feverup.com/m/271881 · vendingtimes.com · blackbaud.com')
    return s


def p_colorado():
    s = Slide()
    header(s, 'Colorado Usage',
           '콜로라도 14곳의 예약 · 웨이버 링크를 확인한 결과 외부 시스템 7종 + 자체 구축으로 나뉘어 우세한 플랫폼은 없음',
           '고객이 익숙한 것은 플랫폼 이름보다 시설 브랜드 + 모바일 QR · 온라인 웨이버 경험 — ROLLER만 2곳에서 확인')
    section(s, XL, TOP, 'FACILITIES', '시설별 예약 · 웨이버 시스템 (2026.12.17 확인)')
    rows = [('Air City 360', 'ROLLER', 'ROLLER'), ('Sky Zone Arvada', '자체', 'ROLLER'),
            ('The Bounce Place', 'Aluvii', '자체 페이지'), ('The Kids Dig', 'Party Center Software', 'PCS'),
            ('tumble HAUS', 'WellnessLiving', '—'), ('Lava Island Centennial', '미확인', 'WaiverFile'),
            ('The Sand Place', 'Omni-Play (POS)', '—'), ("Pikes Peak Children's Museum", 'Zeffy', '—'),
            ('Meow Wolf · Main Event', '자체', '—'), ('Activate 외 3곳 (사이트 응답 없음 등)', '미확인', '—')]
    y = TOP + 300000
    s.text(XL + 3300000, y + 20000, 1700000, 200000, '예약 · 티켓', sz=10, color=SUB, name='Col')
    s.text(XL + 5100000, y + 20000, 1200000, 200000, '웨이버', sz=10, color=SUB, name='Col')
    y += 250000
    rule(s, XL, y, LW)
    rh = 330000
    for f, t, w in rows:
        s.text(XL, y + 60000, 3250000, 230000, f, sz=10.5, bold=True, name='Facility')
        s.text(XL + 3300000, y + 60000, 1750000, 230000, t, sz=10.5, bold=(t == 'ROLLER'), color=(C1 if t == 'ROLLER' else INK), name='Ticket')
        s.text(XL + 5100000, y + 60000, LW - 5100000, 230000, w, sz=10.5, bold=(w == 'ROLLER'), color=(C1 if w == 'ROLLER' else INK), name='Waiver')
        y += rh
        rule(s, XL, y, LW)

    py = panel(s, 'COUNT · 시설 수 (14곳)')
    cnt = [('ROLLER', 2), ('Aluvii', 1), ('Party Center Software', 1), ('WellnessLiving', 1), ('WaiverFile', 1),
           ('Omni-Play', 1), ('Zeffy', 1), ('자체 구축', 3), ('미확인', 4)]
    y = py + 120000
    bx = PX + 2050000
    bwmax = PW - 2050000 - 550000
    for name, n in cnt:
        s.text(PX + 250000, y + 20000, 1750000, 230000, name, sz=10.5, bold=(name == 'ROLLER'), name='Name')
        fill = C1 if name == 'ROLLER' else ('BFBFBF' if name in ('자체 구축', '미확인') else 'CFE6F7')
        s.shape(bx, y + 50000, int(bwmax * n / 4), 170000, fill=fill, name='Bar')
        s.text(bx + int(bwmax * n / 4) + 60000, y + 20000, 400000, 230000, str(n), sz=10.5, bold=True, name='Val')
        y += 320000
    rule(s, PX + 250000, y + 20000, PW - 500000, color='BFBFBF')
    s.text(PX + 250000, y + 90000, PW - 500000, 440000, ['표본 14곳 · 시장 점유율로 읽지 않음', 'Sky Zone은 티켓 자체 · 웨이버 ROLLER'],
           sz=10, color=SUB, name='Note', line_spc=105000)
    source(s, 'Source: 각 시설 홈페이지 예약 · 웨이버 링크 도메인 (ecom.roller.app · waiver.roller.app · aluvii.com · pcsparty.com · wellnessliving.com · waiverfile.com · zeffy.com) · 2026.12.17 확인')
    return s


MAIN = [p_summary, p_flow, p_ticket, p_options, p_require]
APPX = [p_vendors, p_matrix, p_refs, p_colorado]

if __name__ == '__main__':
    U = sys.argv[1]
    import json
    files = json.loads(sys.argv[2])   # {"main":[...], "appx":[...], "div1":..., "div2":...}
    for fn, f in zip(MAIN, files['main']):
        open(os.path.join(U, 'ppt', 'slides', f), 'w', encoding='utf-8').write(fn().xml())
    for fn, f in zip(APPX, files['appx']):
        open(os.path.join(U, 'ppt', 'slides', f), 'w', encoding='utf-8').write(fn().xml())
    for f, label in [(files['div1'], 'Venue Management System'), (files['div2'], 'Appendix · Vendor Research')]:
        d = os.path.join(U, 'ppt', 'slides', f)
        x = open(d, encoding='utf-8').read()
        assert '<a:t>Party Room</a:t>' in x or f'<a:t>{label}</a:t>' in x
        open(d, 'w', encoding='utf-8').write(x.replace('<a:t>Party Room</a:t>', f'<a:t>{label}</a:t>'))
    print('written')

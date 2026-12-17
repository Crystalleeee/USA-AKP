"""Rebuild slides 5-7 of the SJ ticketing deck in the AKP design system (#26)."""
import sys, os, shutil, re
from xml.sax.saxutils import escape

BASE = os.path.dirname(os.path.abspath(__file__))
U = os.path.join(BASE, 'u')

C1, C2, C3, C4, C5, C6, C7, C8 = '0065B2', 'FFDF00', 'E41E2E', '00913B', 'FF8000', 'ED92B9', '62B5E5', '00A7B5'
INK, SUB, LINE, GRAY, WHITE = '111111', '353535', 'D6D6D6', 'F5F5F5', 'FFFFFF'
REG, BOLD = 'LINE Seed Sans KR Regular', 'LINE Seed Sans KR Bold'
X0, X1 = 842963, 10728000
W = X1 - X0
EMU = 12700  # per pt


class Slide:
    def __init__(self):
        self.parts = []
        self.nid = 2

    def _id(self):
        self.nid += 1
        return self.nid

    @staticmethod
    def _runs(text, sz, color, bold):
        """text: str or list of (str, {opts}) ; '\n' splits paragraphs handled by caller"""
        if isinstance(text, str):
            text = [(text, {})]
        out = []
        for t, o in text:
            if t == '':
                continue
            b = o.get('bold', bold)
            face = BOLD if b else REG
            col = o.get('color', color)
            s = o.get('sz', sz)
            out.append(f'<a:r><a:rPr lang="ko-KR" altLang="en-US" sz="{int(s*100)}" dirty="0">'
                       f'<a:solidFill><a:srgbClr val="{col}"/></a:solidFill>'
                       f'<a:latin typeface="{face}"/><a:ea typeface="{face}"/><a:cs typeface="{face}"/></a:rPr>'
                       f'<a:t>{escape(t)}</a:t></a:r>')
        return ''.join(out)

    def _paras(self, paras, sz, color, bold, align, spc_after=0, line=None):
        if not isinstance(paras, list) or (paras and isinstance(paras[0], tuple)):
            paras = [paras]
        xs = []
        for p in paras:
            ln = f'<a:lnSpc><a:spcPct val="{line}"/></a:lnSpc>' if line else ''
            sa = f'<a:spcAft><a:spcPts val="{int(spc_after*100)}"/></a:spcAft>' if spc_after else ''
            xs.append(f'<a:p><a:pPr algn="{align}">{ln}{sa}<a:buNone/></a:pPr>{self._runs(p, sz, color, bold)}'
                      f'<a:endParaRPr lang="ko-KR" sz="{int(sz*100)}"/></a:p>')
        return ''.join(xs)

    def shape(self, x, y, w, h, fill=None, line=None, geom='rect', radius=None, text=None, sz=10,
              color=INK, bold=False, align='l', anchor='t', inset=(0, 0, 0, 0), name='Shape', spc_after=0,
              line_spc=None, wrap=True):
        sid = self._id()
        geomx = (f'<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val {radius}"/></a:avLst></a:prstGeom>'
                 if geom == 'roundRect' else f'<a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>')
        fillx = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else '<a:noFill/>'
        linex = (f'<a:ln w="12700"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>' if line
                 else '<a:ln><a:noFill/></a:ln>')
        txbox = ' txBox="1"' if (text is not None and not fill and not line) else ''
        l, t, r, b = inset
        body = (f'<p:txBody><a:bodyPr wrap="{"square" if wrap else "none"}" lIns="{l}" tIns="{t}" rIns="{r}" bIns="{b}" '
                f'rtlCol="0" anchor="{anchor}"><a:noAutofit/></a:bodyPr><a:lstStyle/>'
                + (self._paras(text, sz, color, bold, align, spc_after, line_spc) if text is not None
                   else '<a:p><a:endParaRPr lang="ko-KR" sz="1000"/></a:p>') + '</p:txBody>')
        self.parts.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{escape(name)} {sid}"/><p:cNvSpPr{txbox}/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(w)}" cy="{int(h)}"/></a:xfrm>{geomx}{fillx}{linex}</p:spPr>'
            f'{body}</p:sp>')

    def text(self, x, y, w, h, text, **kw):
        kw.setdefault('name', 'Text')
        self.shape(x, y, w, h, text=text, **kw)

    def tag(self, x, y, label, fill, color=WHITE, sz=10, w=None):
        w = w or int((len(label) * 0.62 * sz + 14) * EMU) if not any(ord(c) > 0x1100 for c in label) else w or int((len(label) * 0.98 * sz + 14) * EMU)
        h = int((sz + 9) * EMU)
        self.shape(x, y, w, h, fill=fill, geom='roundRect', radius=20000, text=label, sz=sz, color=color, bold=True,
                   align='ctr', anchor='ctr', name='Tag', line=(LINE if fill == WHITE else None))
        return w

    def table(self, x, y, colw, rows, row_h, header_fill=C1, sz=10, name='Table'):
        sid = self._id()
        grid = ''.join(f'<a:gridCol w="{int(c)}"/>' for c in colw)

        def cell(content, header, fill):
            col = WHITE if header else INK
            bold = header
            paras = content if (isinstance(content, list) and not (content and isinstance(content[0], tuple))) else [content]
            ps = ''.join(f'<a:p><a:pPr algn="l"><a:buNone/></a:pPr>{self._runs(p, sz, col, bold)}'
                         f'<a:endParaRPr lang="ko-KR" sz="{int(sz*100)}"/></a:p>' for p in paras)
            bnone = '<a:ln{} w="0"><a:noFill/></a:ln{}>'
            bl = '<a:lnB w="12700"><a:solidFill><a:srgbClr val="' + LINE + '"/></a:solidFill></a:lnB>'
            return (f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>{ps}</a:txBody>'
                    f'<a:tcPr marL="72000" marR="54000" marT="45720" marB="45720" anchor="ctr">'
                    f'<a:lnL w="0"><a:noFill/></a:lnL><a:lnR w="0"><a:noFill/></a:lnR><a:lnT w="0"><a:noFill/></a:lnT>'
                    f'{bl if not header else "<a:lnB w=\"0\"><a:noFill/></a:lnB>"}'
                    f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill></a:tcPr></a:tc>')
        trs = []
        for i, r in enumerate(rows):
            hdr = i == 0
            fill = header_fill if hdr else WHITE
            h = row_h[i] if isinstance(row_h, list) else row_h
            trs.append(f'<a:tr h="{int(h)}">' + ''.join(cell(c, hdr, fill) for c in r) + '</a:tr>')
        total_h = sum(row_h) if isinstance(row_h, list) else row_h * len(rows)
        self.parts.append(
            f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{sid}" name="{name} {sid}"/>'
            f'<p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr>'
            f'<p:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(sum(colw))}" cy="{int(total_h)}"/></p:xfrm>'
            f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table">'
            f'<a:tbl><a:tblPr firstRow="1"/><a:tblGrid>{grid}</a:tblGrid>{"".join(trs)}</a:tbl></a:graphicData></a:graphic>'
            f'</p:graphicFrame>')

    def header(self, title, sub):
        self.text(736600, 317500, 1600000, 200000, 'operation', sz=10, color='050503', name='Section label')
        self.text(736600, 1028700, 10731500, 523220, title, sz=28, bold=True, color='000000', name='Title', anchor='t')
        self.text(736600, 1560000, 10000000, 420000, sub, sz=12, color=SUB, name='Subtitle', line_spc=None)

    def label(self, x, y, text, w=6000000):
        self.text(x, y, w, 200000, text, sz=10, bold=True, color=C1, name='Section', wrap=False)

    def source(self, text):
        self.text(X0, 6440000, W, 300000, text, sz=10, color=SUB, name='Source')

    def xml(self):
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
                'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree>'
                '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
                '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
                + ''.join(self.parts) +
                '</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>')


def pt(v):
    return int(v * EMU)


# ---------------------------------------------------------------- slide 5
def slide5():
    s = Slide()
    s.header('Ticketing Options · Alt A / B',
             ['주말 · 공휴일은 두 안 모두 2시간권(자율 입퇴장)으로 같고, 평일 운영 방식만 다르다.',
              '두 안은 확정하지 않고 평일 수요 · 체류 시간 · 선례를 기준으로 비교 검토'])
    s.label(X0, 2330000, 'ALT A / ALT B  ·  평일 운영 비교')
    gap = 254000
    cw = (W - gap) / 2
    y0, ch = 2620000, 3230000
    cards = [
        dict(tag='ALT A', fill=C1, tcol=WHITE, title='평일 오전 · 오후 세션 + 주말 2시간권',
             desc='평일 운영시간을 2개 세션으로 나눠 일괄 입장 · 퇴장. 세션 사이 30–60분 정리 (예: 10:00–14:30 / 15:30–20:00)',
             week=[(0, .45, '오전 세션', C1, WHITE), (.55, .45, '오후 세션', C1, WHITE)],
             pros=['평일 정원 상한이 명확 (세션당 쾌적 520–560명)', '세션 사이 전면 정리 · 소독 시간 확보'],
             cons=['콜로라도 선례 없음 (다른 주 소형 시설만) · 고객 안내 부담', '오후 세션 쏠림 · 세션 중간 입장 시 시간 손해']),
        dict(tag='ALT B', fill=C2, tcol=INK, title='평일 무제한 + 주말 2시간권',
             desc='평일은 시간 제한 없이 마감까지 이용. 시간 기록 · 연장 · 초과 정산 없음. 인근 Kids Wonder(Centennial)가 같은 구조',
             week=[(0, 1, '입장 후 마감까지', C2, INK)],
             pros=['평일 운영이 가장 단순 · 경쟁사 종일권과 같은 조건', '콜로라도 선례 (Kids Wonder: 평일 무제한 · 주말 2시간)'],
             cons=['평일 장시간 체류로 혼잡 · 회전율 저하', '평일 동시 인원 관리 장치 필요 (입 · 퇴장 집계)']),
    ]
    for i, c in enumerate(cards):
        x = X0 + i * (cw + gap)
        s.shape(x, y0, cw, ch, fill=GRAY, name='Card')
        px = x + 200000
        iw = cw - 400000
        s.tag(px, y0 + 190000, c['tag'], c['fill'], c['tcol'], sz=10, w=pt(52))
        s.text(px, y0 + 470000, iw, 300000, c['title'], sz=16, bold=True, name='Card title')
        # mini timeline
        lw = pt(34)
        tx = px + lw + pt(6)
        tw = iw - lw - pt(6)
        for r, (lab, segs) in enumerate([('평일', c['week']),
                                         ('주말', [(0, 1, '입장 시각부터 개인별 2시간 · 자율 입퇴장', C7, INK)])]):
            yy = y0 + 900000 + r * pt(28)
            s.text(px, yy, lw, pt(22), lab, sz=10, bold=True, color=SUB, anchor='ctr', name='Row label')
            s.shape(tx, yy, tw, pt(22), fill=WHITE, line=LINE, name='Track')
            for (o, ww, t, f, tc) in segs:
                s.shape(tx + pt(3) + o * (tw - pt(6)), yy + pt(3), ww * (tw - pt(6)), pt(16), fill=f,
                        text=t, sz=10, bold=True, color=tc, align='ctr', anchor='ctr', name='Segment')
        s.text(px, y0 + 1640000, iw, 420000, c['desc'], sz=11, color=SUB, name='Desc', line_spc=110000)
        yy = y0 + 2160000
        for lab, fill, items in [('장점', C4, c['pros']), ('리스크', C3, c['cons'])]:
            s.tag(px, yy, lab, fill, WHITE, sz=10, w=pt(46))
            s.text(px + pt(54), yy - pt(1), iw - pt(54), 460000, items, sz=11, color=INK, name=lab, spc_after=2)
            yy += 520000
    # comparison point box
    by = 5990000
    s.shape(X0, by, W, 380000, fill=WHITE, line=LINE, name='Compare box')
    s.tag(X0 + 160000, by + 95000, '비교 포인트', WHITE, INK, sz=10, w=pt(64))
    s.text(X0 + 160000 + pt(72), by, W - 400000 - pt(72), 380000,
           '① 평일 예상 방문객이 쾌적 수용 520–560명을 넘는가   ② 평일 무제한일 때 체류 시간   ③ 콜로라도 선례 (Alt B = Kids Wonder · Alt A = 없음)',
           sz=11, color=INK, anchor='ctr', name='Compare text')
    s.source('Source: Kids Wonder 공식 사이트(kidswonder.net, 2026.12.11) · 미국 오전 · 오후 세션 사례(Saratoga NY · Luumi WA 등) · 내부 261211 Operation(수용 인원)')
    return s


# ---------------------------------------------------------------- slide 6
def meter(s, x, y, n, of=3):
    d = pt(9)
    for i in range(of):
        s.shape(x + i * (d + pt(4)), y, d, d, fill=(C1 if i < n else LINE), geom='ellipse', name='Meter')


def slide6():
    s = Slide()
    s.header('2-Hour Pass · Time Management',
             ['세션 없이 자율 입퇴장하는 2시간권 — 미국 대형 시설은 퇴장 정산 대신',
              '입장 시간대 · 색 표시 · 방송 · LED 밴드로 퇴장을 유도한다. 직원이 개인별 시간을 계산하지 않는 방식 4가지'])
    s.label(X0, 2290000, 'HOW US VENUES MANAGE SELF-PACED TIME PASSES')
    gap = 180000
    n = 4
    cw = (W - gap * (n - 1)) / n
    y0, ch = 2560000, 3340000
    opts = [
        dict(k='A', title='시간대 입장 + 2시간 권장', tag=('밴드 없음', WHITE, INK),
             how='30분 단위 입장 시간대 예매로 동시 인원 관리. 2시간은 안내 기준, 혼잡할 때만 퇴장 안내',
             eq='티켓 시스템 (시간대 정원)', staff=1, cost=1,
             ref='ARTECHOUSE · Meow Wolf Denver · LEGOLAND'),
        dict(k='B', title='시간대별 색 + 자동 방송', tag=('스티커 · 띠지', WHITE, INK),
             how='입장 시간대마다 스티커 · 띠지 색 지정. 30분마다 "○색 이용 종료" 자동 방송, 출구에서 색만 확인',
             eq='색 스티커 · 띠지, 색 자동 배정 (ROLLER), 방송 자동화', staff=2, cost=1,
             ref='Peppa Pig World of Play Chicago (색 밴드) · Launch · Altitude'),
        dict(k='C', title='LED 스마트 밴드', tag=('밴드 필요', WHITE, INK),
             how='초록 → 노랑(10분 전 · 보호자 문자) → 빨강. 출입문 리더로 입 · 퇴장 자동 기록',
             eq='LED 밴드 (충전 · 회수), 출입문 RFID 리더', staff=1, cost=3,
             ref='Altitude (Mason, OH · Richardson, TX) · Sacoa Time Tracker'),
        dict(k='D', title='퇴장 QR 키오스크 정산', tag=('미국 대형 사례 없음', C3, WHITE),
             how='입 · 퇴장 QR 스캔으로 경과 시간 계산, 초과분을 출구에서 결제',
             eq='출구 키오스크 · 결제 단말', staff=2, cost=2,
             ref='소규모 데스크 정산만 확인 (Space Club, Brooklyn)'),
    ]
    for i, o in enumerate(opts):
        x = X0 + i * (cw + gap)
        s.shape(x, y0, cw, ch, fill=GRAY, name='Option card')
        px, iw = x + 160000, cw - 320000
        bd = pt(26)
        s.shape(px, y0 + 170000, bd, bd, fill=(C1 if o['k'] != 'D' else SUB), geom='ellipse', text=o['k'], sz=12,
                bold=True, color=WHITE, align='ctr', anchor='ctr', name='Badge')
        s.text(px + bd + pt(8), y0 + 170000, iw - bd - pt(8), bd, o['title'], sz=13, bold=True, anchor='ctr',
               name='Option title')
        t, f, tc = o['tag']
        tw = pt(len(t) * 10.3 + 14) if f != C3 else pt(118)
        s.tag(px, y0 + 600000, t, f, tc, sz=10, w=min(tw, iw))
        yy = y0 + 900000
        for lab, val, hgt in [('작동', o['how'], 600000), ('장비', o['eq'], 380000)]:
            s.text(px, yy, iw, 200000, lab, sz=10, bold=True, color=C1, name='Row label')
            s.text(px, yy + 200000, iw, hgt, val, sz=10.5, color=INK, name='Row value', line_spc=105000)
            yy += 200000 + hgt
        for lab, v in [('직원 부담', o['staff']), ('장비 비용', o['cost'])]:
            s.text(px, yy, pt(60), pt(14), lab, sz=10, bold=True, color=C1, anchor='ctr', name='Meter label')
            meter(s, px + pt(64), yy + pt(2.5), v)
            yy += pt(16)
        yy += 40000
        s.text(px, yy, iw, 180000, '미국 사례', sz=10, bold=True, color=C1, name='Row label')
        s.text(px, yy + 180000, iw, 400000, o['ref'], sz=10, color=SUB, name='Ref', line_spc=105000)
    by = 5990000
    s.shape(X0, by, W, 400000, fill=WHITE, line=LINE, name='Summary box')
    s.tag(X0 + 160000, by + 105000, '정리', C1, WHITE, sz=10, w=pt(40))
    s.text(X0 + 160000 + pt(48), by, W - 400000 - pt(48), 400000,
           '밴드 미사용 → A · B(스티커) / 밴드 허용 → B(띠지) · C. 초과 시간은 출구 정산 대신 연장 사전 · 현장 구매(30분 $5–6)로 받는 편이 부담이 작다(추정)',
           sz=10.5, color=INK, anchor='ctr', name='Summary text')
    s.source('Source: ARTECHOUSE · Meow Wolf Denver · LEGOLAND DFW · Peppa Pig Chicago FAQ · RFID Journal(Altitude) · Launch · Sacoa · ROLLER · Space Club '
             '(2026.12.14 확인). 비용 점수는 상대 추정, 장비 가격 비공개')
    return s


# ---------------------------------------------------------------- slide 7
def slide7():
    s = Slide()
    s.header('Membership & Gift Card',
             ['콜로라도 경쟁시설은 월 구독 멤버십과 연간권을 함께 운영하고, 회원도 주말은 2시간 등으로 제한한다.',
              '기프트 카드는 대부분 온라인 eGift로 판매'])
    s.label(X0, 2330000, 'COLORADO COMPETITOR MEMBERSHIP')
    colw = [1500000, 2050000, 2350000, 900000]
    rows = [
        ['시설', '상품 · 가격', '이용 조건', '기프트 카드'],
        [[('Sky Zone', {'bold': True})], 'Elite $27.99/월 · Basic $22.99/월 · 연간권 $139.99–149.99',
         'Elite 평일 무제한 · 주말 120분 / Basic 매일 120분 · 월 단위 약정', '표기 없음'],
        [[('Urban Air', {'bold': True})], 'Unlimited Play $19.99/월 (가입 수수료 $10.99)',
         '6 · 12개월 약정 후 월 단위 · 가입 지점 전용 · 블랙아웃 없음', '판매'],
        [[('Kids Wonder', {'bold': True})], '월 $69부터 · 펀치 패스', '매일 입장 · 가입 · 해지 수수료 없음', 'eGift'],
        [[('Kids Empire', {'bold': True})], '연간권 $290 (일시불)', '1개 지점 무제한 · 보호자 2명 무료 · 선물용 판매', '연간권 선물'],
        [[('Air City 360', {'bold': True})], 'Freedom Unlimited Club (가격 이미지 · 미확인)', '매일 무제한 · 매주 아케이드 $10', '판매'],
        [[('Lava Island', {'bold': True})], '멤버십 상품 없음', '—', '디지털 판매'],
    ]
    ty = 2600000
    s.table(X0, ty, colw, rows, [300000, 400000, 400000, 320000, 400000, 400000, 320000], sz=10)
    # right: patterns
    rx = X0 + sum(colw) + 300000
    rw = X1 - rx
    s.label(rx, 2330000, 'COMMON PATTERN')
    pats = [('월 구독 + 연간권 병행', '월 자동결제 3곳 · 연간권 일시불 2곳 (Sky Zone · Kids Empire)'),
            ('회원도 피크는 제한', 'Sky Zone Elite = 평일 무제한 · 주말 120분 (Alt B와 같은 구조)'),
            ('혜택은 파티 · F&B · 동반', '파티 · F&B 20% 할인(Sky Zone) · 친구 입장 50%(Urban Air) · 회원 이벤트'),
            ('기프트 카드는 온라인', 'Urban Air · Kids Wonder · Air City · Lava Island eGift 판매')]
    yy = 2600000
    for i, (h, d) in enumerate(pats):
        s.shape(rx, yy, pt(22), pt(22), fill=C1, geom='ellipse', text=str(i + 1), sz=10, bold=True, color=WHITE,
                align='ctr', anchor='ctr', name='Num')
        s.text(rx + pt(30), yy - pt(1), rw - pt(30), pt(16), h, sz=12, bold=True, name='Pattern title')
        s.text(rx + pt(30), yy + pt(16), rw - pt(30), 420000, d, sz=10, color=SUB, name='Pattern desc', line_spc=105000)
        yy += 640000
    # AKP proposal
    by = 5290000
    s.shape(X0, by, W, 900000, fill=GRAY, name='AKP box')
    s.tag(X0 + 160000, by + 130000, 'AKP 구성 (안)', C1, WHITE, sz=10, w=pt(82))
    s.tag(X0 + 160000 + pt(88), by + 130000, '검토', C5, INK, sz=10, w=pt(36))
    chips = [('월 멤버십', '자동결제 · 이용 조건은 권종과 동일 (Alt A / B) · 1일 1회'),
             ('연간권', '일시불 · 선물용 판매 (Kids Empire · Sky Zone)'),
             ('eGift 카드', '금액권 · 온라인 판매 · 파티 · 입장권 결제')]
    cwid = (W - 320000 - 2 * 160000) / 3
    for i, (h, d) in enumerate(chips):
        cx = X0 + 160000 + i * (cwid + 160000)
        s.shape(cx, by + 400000, cwid, 420000, fill=WHITE, line=LINE, name='Chip')
        s.text(cx + 100000, by + 400000, cwid - 200000, 420000,
               [[(h + '  ', {'bold': True}), (d, {'color': SUB, 'sz': 10})]], sz=11, anchor='ctr', name='Chip text')
    s.text(X0 + 160000 + pt(132), by + 110000, W - 320000 - pt(132), pt(20),
           '가격: 내부 월 $60–70 vs 콜로라도 경쟁사 월 $19.99–69 → 혜택 · 이용 조건과 함께 재검토',
           sz=10.5, color=INK, anchor='ctr', name='Price note')
    s.source('Source: Sky Zone Colorado Springs (tickets · annual pass) · Urban Air Aurora (membership · agreement) · kidswonder.net · Kids Empire Colorado Springs · '
             'aircity360.com · Lava Island Aurora pricing (2026.12.14 확인) · 내부 261211 Operation')
    return s


if __name__ == '__main__':
    for n, fn in [(5, slide5), (6, slide6), (7, slide7)]:
        open(os.path.join(U, 'ppt', 'slides', f'slide{n}.xml'), 'w', encoding='utf-8').write(fn().xml())
    print('written')

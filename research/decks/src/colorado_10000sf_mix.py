"""One slide: operating-type mix of Colorado venues 10,000 sf+ (native 100% stacked bar chart)."""
import os, sys, re, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import Slide, X0, X1, W, C1, C2, C5, C7, C8, INK, SUB, LINE, GRAY, WHITE, REG, BOLD, pt
from xml.sax.saxutils import escape
import openpyxl

U = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'u')
CATS = ['10,000sf 이상 전체 (12곳)', '10,000–30,000sf (6곳)', '30,000sf 이상 (6곳)', '참고 · 10,000sf 미만 (7곳)']
SER = [('시간제', C7, [2, 2, 0, 5]), ('종일제', C2, [4, 2, 2, 2]), ('혼합', C8, [4, 2, 2, 0]), ('종량제', C5, [2, 0, 2, 0])]
TOT = [12, 6, 6, 7]


def rpr(sz, bold=False, col=INK):
    f = BOLD if bold else REG
    return (f'<a:defRPr sz="{int(sz*100)}" b="{1 if bold else 0}"><a:solidFill><a:srgbClr val="{col}"/></a:solidFill>'
            f'<a:latin typeface="{f}"/><a:ea typeface="{f}"/><a:cs typeface="{f}"/></a:defRPr>')


def txpr(sz, bold=False, col=INK):
    return f'<c:txPr><a:bodyPr/><a:lstStyle/><a:p><a:pPr>{rpr(sz, bold, col)}</a:pPr><a:endParaRPr lang="ko-KR"/></a:p></c:txPr>'


def chart_xml():
    cols = 'BCDE'
    sers = []
    for i, (name, col, vals) in enumerate(SER):
        lbls = []
        for j, v in enumerate(vals):
            if v == 0:
                lbls.append(f'<c:dLbl><c:idx val="{j}"/><c:delete val="1"/></c:dLbl>')
            else:
                t = f'{v}곳 · {round(v / TOT[j] * 100)}%'
                lbls.append(f'<c:dLbl><c:idx val="{j}"/><c:tx><c:rich><a:bodyPr/><a:lstStyle/><a:p><a:pPr>{rpr(11, True)}</a:pPr>'
                            f'<a:r><a:rPr lang="ko-KR" sz="1100" b="1"><a:solidFill><a:srgbClr val="{INK}"/></a:solidFill>'
                            f'<a:latin typeface="{BOLD}"/><a:ea typeface="{BOLD}"/></a:rPr><a:t>{escape(t)}</a:t></a:r></a:p></c:rich></c:tx>'
                            f'<c:dLblPos val="ctr"/><c:showLegendKey val="0"/><c:showVal val="1"/><c:showCatName val="0"/>'
                            f'<c:showSerName val="0"/><c:showPercent val="0"/><c:showBubbleSize val="0"/></c:dLbl>')
        cat = ''.join(f'<c:pt idx="{k}"><c:v>{escape(c)}</c:v></c:pt>' for k, c in enumerate(CATS))
        val = ''.join(f'<c:pt idx="{k}"><c:v>{v}</c:v></c:pt>' for k, v in enumerate(vals))
        sers.append(
            f'<c:ser><c:idx val="{i}"/><c:order val="{i}"/><c:tx><c:strRef><c:f>Sheet1!${cols[i]}$1</c:f><c:strCache><c:ptCount val="1"/>'
            f'<c:pt idx="0"><c:v>{name}</c:v></c:pt></c:strCache></c:strRef></c:tx>'
            f'<c:spPr><a:solidFill><a:srgbClr val="{col}"/></a:solidFill><a:ln w="19050"><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill></a:ln></c:spPr>'
            f'<c:invertIfNegative val="0"/><c:dLbls>{"".join(lbls)}<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>{txpr(11, True)}'
            f'<c:dLblPos val="ctr"/><c:showLegendKey val="0"/><c:showVal val="1"/><c:showCatName val="0"/><c:showSerName val="0"/>'
            f'<c:showPercent val="0"/><c:showBubbleSize val="0"/></c:dLbls>'
            f'<c:cat><c:strRef><c:f>Sheet1!$A$2:$A$5</c:f><c:strCache><c:ptCount val="4"/>{cat}</c:strCache></c:strRef></c:cat>'
            f'<c:val><c:numRef><c:f>Sheet1!${cols[i]}$2:${cols[i]}$5</c:f><c:numCache><c:formatCode>General</c:formatCode>'
            f'<c:ptCount val="4"/>{val}</c:numCache></c:numRef></c:val></c:ser>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<c:chartSpace xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" '
            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<c:date1904 val="0"/><c:lang val="ko-KR"/><c:roundedCorners val="0"/>'
            '<c:chart><c:autoTitleDeleted val="1"/><c:plotArea><c:layout/>'
            '<c:barChart><c:barDir val="bar"/><c:grouping val="percentStacked"/><c:varyColors val="0"/>'
            + ''.join(sers) +
            '<c:gapWidth val="45"/><c:overlap val="100"/><c:axId val="111"/><c:axId val="222"/></c:barChart>'
            '<c:catAx><c:axId val="111"/><c:scaling><c:orientation val="maxMin"/></c:scaling><c:delete val="0"/>'
            '<c:axPos val="l"/><c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/>'
            '<c:tickLblPos val="nextTo"/><c:spPr><a:ln><a:noFill/></a:ln></c:spPr>' + txpr(11, True) +
            '<c:crossAx val="222"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/><c:noMultiLvlLbl val="0"/></c:catAx>'
            '<c:valAx><c:axId val="222"/><c:scaling><c:orientation val="minMax"/><c:max val="1"/><c:min val="0"/></c:scaling><c:delete val="1"/>'
            '<c:axPos val="t"/><c:numFmt formatCode="0%" sourceLinked="0"/><c:majorTickMark val="none"/><c:minorTickMark val="none"/>'
            '<c:tickLblPos val="nextTo"/><c:crossAx val="111"/><c:crosses val="max"/><c:crossBetween val="between"/></c:valAx>'
            '<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr></c:plotArea>'
            '<c:legend><c:legendPos val="t"/><c:overlay val="0"/>' + txpr(11) + '</c:legend>'
            '<c:plotVisOnly val="1"/><c:dispBlanksAs val="gap"/></c:chart>'
            '<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr>' + txpr(11) +
            '<c:externalData r:id="rId1"><c:autoUpdate val="0"/></c:externalData></c:chartSpace>')


def write_parts():
    os.makedirs(os.path.join(U, 'ppt', 'charts', '_rels'), exist_ok=True)
    os.makedirs(os.path.join(U, 'ppt', 'embeddings'), exist_ok=True)
    open(os.path.join(U, 'ppt', 'charts', 'chart1.xml'), 'w', encoding='utf-8').write(chart_xml())
    open(os.path.join(U, 'ppt', 'charts', '_rels', 'chart1.xml.rels'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/package" '
        'Target="../embeddings/Microsoft_Excel_Worksheet1.xlsx"/></Relationships>')
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Sheet1'
    ws.append([''] + [s[0] for s in SER])
    for j, c in enumerate(CATS):
        ws.append([c] + [s[2][j] for s in SER])
    wb.save(os.path.join(U, 'ppt', 'embeddings', 'Microsoft_Excel_Worksheet1.xlsx'))
    ct = os.path.join(U, '[Content_Types].xml'); s = open(ct).read()
    if 'chart1.xml' not in s:
        s = s.replace('</Types>', '<Override PartName="/ppt/charts/chart1.xml" '
                      'ContentType="application/vnd.openxmlformats-officedocument.drawingml.chart+xml"/></Types>')
    if 'Extension="xlsx"' not in s:
        s = s.replace('<Default ', '<Default Extension="xlsx" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"/><Default ', 1)
    open(ct, 'w').write(s)
    sr = os.path.join(U, 'ppt', 'slides', '_rels', 'slide7.xml.rels'); s = open(sr).read()
    if 'chart1.xml' not in s:
        s = s.replace('</Relationships>', '<Relationship Id="rId9" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/chart" '
                      'Target="../charts/chart1.xml"/></Relationships>')
    open(sr, 'w').write(s)


def slide():
    s = Slide()
    s.header('Venues 10,000sf+ · Operating Type Mix',
             '콜로라도 10,000sf 이상 12곳 중 시간제만 운영하는 곳은 2곳(17%) — 둘 다 트램펄린 · 게임 체인. 종일제 · 혼합이 2/3')
    s.label(X0, 2000000, 'OPERATING TYPE BY SIZE · COLORADO')
    cw, ch, cy = 6300000, 3700000, 2250000
    sid = s._id()
    s.parts.append(
        f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{sid}" name="Chart {sid}" descr="면적 구간별 운영 유형 비율 100% 누적 막대 차트"/>'
        f'<p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr>'
        f'<p:xfrm><a:off x="{X0}" y="{cy}"/><a:ext cx="{cw}" cy="{ch}"/></p:xfrm>'
        f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/chart">'
        f'<c:chart xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" r:id="rId9"/></a:graphicData></a:graphic></p:graphicFrame>')
    # right: facility list
    rx = X0 + cw + 250000
    rw = X1 - rx
    s.label(rx, 2000000, 'FACILITIES 10,000sf+ (12)')
    groups = [('시간제 2', C7, 'Sky Zone 약 20,000 · Activate 12,985'),
              ('종일제 4', C2, "Kids Empire 15,000 · SweetPlay 약 16,000 · Bounce Empire 50,000 · Children's Museum of Denver 약 47,000"),
              ('혼합 4', C8, 'The Bounce Place 약 10,000 · Kids Wonder 13,000 · Air City 360 30,000–31,000 · Lava Island 36,896'),
              ('종량제 2', C5, "Main Event 49,885 · Malibu Jack's 120,000")]
    yy = 2280000
    hs = [500000, 700000, 700000, 500000]
    for (g, col, names), h in zip(groups, hs):
        s.tag(rx, yy, g, col, INK, sz=10, w=pt(58))
        s.text(rx + pt(66), yy - 20000, rw - pt(66), h, names, sz=10, color=INK, name='Names', line_spc=105000)
        yy += h
    # insight box
    by = yy + 60000
    s.shape(rx, by, rw, 5950000 - by, fill=GRAY, name='AKP box')
    s.tag(rx + 120000, by + 110000, 'AKP 30,512sf', C1, WHITE, sz=10, w=pt(80))
    s.text(rx + 120000, by + 110000 + pt(24), rw - 240000, 5950000 - by - 110000 - pt(24) - 60000,
           ['같은 30,000sf 이상 구간 6곳: 시간제 0 · 종일제 2 · 혼합 2 · 종량제 2',
            '시간 제한은 혼합형으로만 둔다 (Lava 1시간 / Air City 90분 + 종일권)'],
           sz=10.5, color=INK, name='AKP text', spc_after=4, line_spc=105000)
    s.source(["Urban Air Aurora(종일제)는 매장 면적 미공개로 제외 · 참고 행은 면적 수치가 있는 10,000sf 미만 7곳 · Children's Museum of Denver 유형 · 가격은 내부 확인",
              'Source: 각 시설 공식 사이트 · 리서치 시트(2026.08) · 면적은 공식 · 보도 · 디렉터리 · 내부 확인 값 혼재 (2026.12.14 확인)'])
    return s


if __name__ == '__main__':
    write_parts()
    open(os.path.join(U, 'ppt', 'slides', 'slide7.xml'), 'w', encoding='utf-8').write(slide().xml())
    print('written')

"""One-slide summary: Colorado competitor type distribution, size and price (AKP design #26)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import Slide, X0, X1, W, C1, C2, C5, C7, C8, INK, SUB, LINE, GRAY, WHITE, pt

U = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'u')

# (facility, region, type, ticket · price, area sf (평), >=10,000 sf)
F = [
    ('Kids Dig', 'Littleton', '시간제', '2시간 $30', '미공개', 0),
    ('Bloom Play Lab', 'Loveland', '시간제', '90분 $16', '소규모', 0),
    ('tumble HAUS', 'Denver', '시간제', '90분 $25', '소규모', 0),
    ('Play Street Museum', 'CO Springs', '시간제', '90분 $18.50*', '3,039 (85)', 0),
    ('Sky Zone', 'Arvada', '시간제', '120분 $26.99', '약 20,000 (562)', 1),
    ('Activate', 'Aurora', '시간제', '게임 세션', '12,985 (365)', 1),
    ('Immersive Gamebox', 'Denver', '시간제', '30–60분 룸', '소규모', 0),
    ("Pikes Peak Children's Museum", 'CO Springs', '시간제', '시간 지정 입장', '소규모', 0),
    ('Urban Air', 'Aurora', '종일제', '종일 $29.99', '미공개**', 0),
    ('Kids Empire', 'CO Springs', '종일제', '종일 $19.90–24.90', '15,000 (422)', 1),
    ('The Sand Place', 'Aurora', '종일제', '종일 $20', '1,800 (51)', 0),
    ('Spark the Senses', 'Centennial', '종일제', '종일 $18', '미공개', 0),
    ('SweetPlay', 'Greenwood Vil.', '종일제', '종일 $26', '약 16,000 (450)', 1),
    ('Bounce Empire', 'Lafayette', '종일제', '종일 $36', '50,000 (1,405)', 1),
    ("WOW! Children's Museum", 'Lafayette', '종일제', '종일 $15', '8,000 (225)', 0),
    ("Children's Museum of Denver", 'Denver', '종일제', '종일 $19.75***', '약 47,000 (1,321)', 1),
    ('Lava Island', 'Englewood', '혼합', '1시간 $18 / 종일 $24', '36,896 (1,037)', 1),
    ('Air City 360', 'CO Springs', '혼합', '90분 $20.99 / 종일 $29.99', '30,000–31,000 (843–871)', 1),
    ('Kids Wonder', 'Centennial', '혼합', '평일 무제한 · 주말 2시간 $18', '13,000 (365)', 1),
    ('The Bounce Place', 'Lakewood', '혼합', '1시간 $15 / 종일 $20', '약 10,000 (281)', 1),
    ('Main Event', 'Highlands Ranch', '종량제', '게임 · 놀이별', '49,885 (1,402)', 1),
    ("Malibu Jack's", 'Thornton', '종량제', '놀이기구별', '120,000 (3,372)', 1),
]


def slide():
    s = Slide()
    s.header('Colorado Competitors · Type · Size · Price',
             '콜로라도 놀이형 어린이 시설 22곳 · 작은 시설은 시간제, 큰 시설은 종일 · 혼합 · 종량제. 30,000sf 이상에서 시간제만 운영하는 곳은 없다')
    # distribution bar
    s.label(X0, 1950000, 'OPERATING TYPE · 22 FACILITIES')
    dist = [('시간제', 8, C7), ('종일제', 8, C2), ('혼합', 4, C8), ('종량제', 2, C5)]
    bx, by, bh = X0, 2180000, 300000
    for name, n, col in dist:
        w = W * n / 22
        lab = f'{name} {n} · {round(n / 22 * 100)}%' if n > 1 else f'{name} {n}'
        s.shape(bx, by, w - 30000, bh, fill=col, text=lab, sz=10.5 if n > 1 else 10, bold=True, color=INK,
                align='ctr', anchor='ctr', name='Dist')
        bx += w
    s.text(X0, by + bh + 50000, W, pt(16),
           [('오전 · 오후권 운영 0곳 · Alt B형(평일 무제한 + 주말 2시간) 1곳 = Kids Wonder', {}),
            ('        파란 글씨 = 운영 면적 10,000sf 이상 (12곳)', {'color': C1, 'bold': True})],
           sz=10, color=SUB, name='Dist note')
    # tables
    colw = [1400000, 500000, 1360000, 940000, 700000]
    gap = W - 2 * sum(colw)
    hdr = ['시설', '유형', '기본 권종 · 가격', '면적 sf', '평']
    ty = 2800000
    for k, chunk in enumerate([F[:11], F[11:]]):
        rows = [hdr]
        for f, reg, typ, tick, area, big in chunk:
            c = C1 if big else INK
            sf, py = (area.split(' (') + [''])[:2]
            py = py.rstrip(')') or '—'
            rows.append([[(f, {'bold': True, 'color': c})], [(typ, {'color': c})],
                         [(tick, {'color': c})], [(sf, {'color': c})], [(py, {'color': c})]])
        s.table(X0 + k * (sum(colw) + gap), ty, colw, rows, 262000, sz=10)
    s.source(['* Play Street는 Lowry 지점 가격 · ** Urban Air Aurora 매장 면적 미공개(콜로라도 다른 지점 37,000–43,793). *** 내부 확인 값. 가격 = 아동 1인 기본권, 세금 별도. 1평 = 35.58sf',
              'Source: 각 시설 공식 사이트 · 리서치 시트(2026.08) · 면적은 공식 · 보도 · 디렉터리 · 내부 확인 값 혼재 (2026.12.11 확인)'])
    return s


if __name__ == '__main__':
    open(os.path.join(U, 'ppt', 'slides', 'slide7.xml'), 'w', encoding='utf-8').write(slide().xml())
    print('written')

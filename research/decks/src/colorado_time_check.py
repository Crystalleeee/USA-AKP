"""One-slide summary: how Colorado time-based venues check play time (AKP design #26)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import Slide, X0, X1, W, C1, C3, C4, C7, INK, SUB, LINE, GRAY, WHITE, pt

U = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'u')

ROWS = [
    ('회차 단위', 'Play Street Museum', '90분 세션 · 예약', '회차 시작 · 종료 시각이 같음 (확인 방법 미표기)', '초과 · 연장 규정 미표기'),
    ('', "Pikes Peak Children's", '시간 지정 입장', '시간 지정 입장권 · 이용 시간 길이 미표기', '미표기'),
    ('', 'Immersive Gamebox', '60분 게임 · 예약', '게임이 끝나면 종료 · 10분 전 체크인', '미표기'),
    ('', 'Activate', '게임 단위', "방마다 'start'를 눌러 게임 시작 · 이용 시간 미표기", '미표기'),
    ('개인별 시간권', 'Kids Dig', '30분 단위 $17–30', '미표기 · 예약 없이 입장', '미표기'),
    ('', 'tumble HAUS', '90분 drop-in $25', '미표기', '미표기'),
    ('', 'Bloom Play Lab', 'drop-in 1회 $16', '미표기 · 공식 페이지에 이용 시간 없음', '미표기'),
    ('', 'Sky Zone Arvada', '120분 $26.99', '미표기 (점프 양말 필수)', '현장에서 시간 추가 구매 가능'),
    ('', 'Lava Island', '1시간 $18 / 종일 $24', '전원 손목밴드 · 밴드 만료 = 시간 종료', '만료 시 퇴장 · 여유 있으면 추가 구매'),
    ('', 'The Bounce Place', '1시간 $15 / 종일 $20', '1시간권 미표기 · 종일권은 스탬프', '종일권만 스탬프로 재입장'),
    ('', 'Air City 360', '90분 $20.99 / 종일', '미표기', '미표기'),
    ('', 'Kids Wonder', '주말 2시간 (평일 무제한)', '미표기 · 입장 체크인 때 결제', '미표기'),
]
KNOWN = {'Lava Island', 'The Bounce Place', 'Sky Zone Arvada'}


def slide():
    s = Slide()
    s.header('Time-Based Venues · How Time Is Checked',
             '콜로라도 시간제 · 혼합 시설 12곳의 공식 페이지를 확인했다. 시간을 어떻게 확인하는지 공개한 곳은 Lava Island(손목밴드 만료) 1곳뿐')
    # KPI cards
    kpis = [('1 / 12', '시간 확인 방법 공개', 'Lava Island 손목밴드 만료'),
            ('0 / 12', '초과요금 명시', '초과 요금을 적은 곳 없음'),
            ('2 / 12', '시간 추가 구매 명시', 'Sky Zone · Lava Island')]
    ky, kh, gap = 1980000, 560000, 160000
    kw = (W - 2 * gap) / 3
    for i, (num, lab, desc) in enumerate(kpis):
        kx = X0 + i * (kw + gap)
        s.shape(kx, ky, kw, kh, fill=GRAY, name='KPI')
        s.text(kx + 140000, ky, 1000000, kh, num, sz=20, bold=True, color=C1, anchor='ctr', name='KPI num', wrap=False)
        s.text(kx + 1150000, ky + 70000, kw - 1250000, pt(16), lab, sz=11, bold=True, name='KPI label')
        s.text(kx + 1150000, ky + 70000 + pt(17), kw - 1250000, pt(28), desc, sz=10, color=SUB, name='KPI desc')
    colw = [950000, 1600000, 1550000, 2900000, W - 950000 - 1600000 - 1550000 - 2900000]
    rows = [['구분', '시설', '판매 시간', '시간 확인 방법 (공식 페이지)', '시간 종료 · 초과 · 재입장']]
    for g, f, t, how, end in ROWS:
        hl = f in KNOWN
        rows.append([[(g, {'bold': True, 'color': C1})], [(f, {'bold': True})], t,
                     [(how, {'color': INK if hl or how.startswith(('회차', '게임', '시간 지정', "방마다")) else SUB})],
                     [(end, {'color': INK if end != '미표기' else SUB})]])
    s.table(X0, 2680000, colw, rows, 245000, sz=10)
    s.text(X0, 5960000, W, pt(18),
           [('다음 단계  ', {'bold': True, 'color': C1}),
            ('Kids Wonder · Lava Island · Air City 360 · Sky Zone 현장 · 전화 확인: 밴드 색 / 시각 인쇄 / 체크인 스캔 / 종료 방송 / 초과 시 처리', {})],
           sz=10.5, color=INK, name='Next')
    s.source(['미표기 = 공식 페이지에 적혀 있지 않음(운영하지 않는다는 뜻은 아님). Sky Zone · Activate · Immersive Gamebox는 체인 공통 페이지 기준',
              'Source: 각 시설 공식 사이트 FAQ · 요금 · 정책 페이지 12곳 (2026.12.14 확인) · 링크 목록은 통합본 HTML 출처'])
    return s


if __name__ == '__main__':
    open(os.path.join(U, 'ppt', 'slides', 'slide7.xml'), 'w', encoding='utf-8').write(slide().xml())
    print('written')

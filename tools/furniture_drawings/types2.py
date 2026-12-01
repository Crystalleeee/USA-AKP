"""v2 가구/키오스크/디스플레이 타입. 이름 규칙: '존-가구종류-번호' (예: 로비-결제키오스크-01).
종류 이름 → (분류, 코드). 분류: FU 가구 / KS 키오스크 / DP 디스플레이.
"""
import re

T = {}  # 종류 → dict
def t(kind, cat, code, ko, en, src, fin, ref, note='', parent=None):
    T[kind] = dict(kind=kind, cat=cat, code=code, ko=ko, en=en, src=src, fin=fin, ref=ref, note=note, parent=parent)

t('티켓데스크', 'FU', '101', '티켓 데스크', 'TICKET DESK', '제작', 'AM 인조대리석 상판 / PT 도장 몸체', 'PDF 1-1', '운영자 출입 공간 확보')
t('판매카운터', 'FU', '102', '식음료 판매 데스크', 'F&B COUNTER', '제작', 'AM 상판 / PT 도장 / GL 유리 진열부', 'PDF 1-2', '계산대 + 유리 진열대')
t('체크데스크', 'FU', '103', '체크 데스크', 'CHECK DESK', '기성', '모서리 최소화 어린이 안전 제품', 'PDF 1-3', 'MD용 1대는 MD 판매 위치 미정')
t('롱스툴', 'FU', '201', '롱 스툴', 'LONG STOOL', '제작', 'LE 레자 (옐로 LE-14) / 50T 스펀지 / 9T 합판', 'PDF 2', '길이는 배치별 (2,000 모듈)')
t('보관함', 'FU', '301', '옷·가방 보관함', 'CLOTHES & BAG CUBBY', '제작', 'PT 도장 / 행거 + 수납칸', 'PDF 3-1', '고객용')
t('신발장', 'FU', '302', '신발장', 'SHOE CUBBY', '제작', 'PT 도장 / 칸막이형', 'PDF 3-2')
t('통합보관함', 'FU', '303', '옷·가방·신발 통합 보관함', 'COMBINED LOCKER', '기성', '기성 스틸 락커 (행거·수납·신발칸 일체형)', 'PDF 3-3', '직원용 (탈의실·오피스) — 기성')
t('직원신발장', 'FU', '304', '직원 신발장', 'STAFF SHOE RACK', '기성', '기성', 'C안 기존', '오피스 — 기성')
t('바테이블', 'FU', '401', '토들러존 바라보는 테이블', 'TODDLER-VIEW COUNTER', '기성/제작', '화이트 + 컬러 포인트', 'PDF 4-1', '길이는 배치별')
t('바스툴', 'FU', '401', '바 스툴', 'BAR STOOL', '기성', '화이트 + 컬러 포인트', 'PDF 4-1', parent='바테이블')
t('식음테이블', 'FU', '402', 'F&B 테이블', 'F&B TABLE', '기성', '화이트 + 컬러 포인트 / 유아의자 포함', 'PDF 4-2')
t('식음의자', 'FU', '402', 'F&B 의자', 'F&B CHAIR', '기성', '화이트 + 컬러 포인트', 'PDF 4-2', parent='식음테이블')
t('생일자테이블', 'FU', '404', '생일자 테이블', 'BIRTHDAY TABLE', '기성', '화이트', 'PDF 4-3', '파티 테이블(403)과 같은 모델, 높이만 어린이용')
t('수납벤치', 'FU', '405', '파티룸 수납 벤치', 'TOY STORAGE BENCH', '기성', 'IKEA SMÅSTAD 수납 벤치 (화이트)', '참고 링크', 'IKEA 90×52×48 cm')
t('쿠션펜스', 'FU', '501', '쿠션 안전펜스', 'CUSHION FENCE', '제작', 'LE 레자 지정색', 'PDF 5-1', '토들러존 쿠션벽은 C안 실 경계로 표현')
t('철제펜스', 'FU', '502', '철제 안전펜스', 'STEEL SAFETY FENCE', '기성+추가마감', '쿠션 + 졸탑 / 중앙 그물 (지정색)', 'PDF 5-2')
t('볼펜스', 'FU', '503', '공놀이 공간 펜스', 'BALL PIT FENCE', '기성', '기성', 'PDF 5-3', '볼그라운드 출입구 안쪽 가림막')
t('어린이수전', 'FU', '601', '어린이 수전', 'KIDS HANDWASHING STATION', '제작', 'AM-03 옐로 인조대리석', 'PDF 6')
t('에어건', 'FU', '701', '모래 제거 에어건', 'SAND REMOVAL AIR GUN', '제작', 'PT 블랙 도장', 'PDF 7')
t('기저귀갈이대', 'FU', '801', '기저귀 갈이대', 'DIAPER CHANGING TABLE', '제작', 'AM 상판 / 쿠션 매트', 'PDF 8-1')
t('세면대가구', 'FU', '802', '세면대·휴지통 가구', 'VANITY & BIN CABINET', '제작', 'AM-02 인조대리석', 'PDF 8-2')
t('수유의자', 'FU', '803', '수유 의자', 'NURSING CHAIR', '기성', '원목 + 쿠션', 'PDF 8-3')
t('쓰레기통', 'FU', '901', '대형 쓰레기통', 'WASTE BIN', '기성', '블랙', 'PDF 9')
t('MD진열장', 'FU', '1001', 'MD 테이블형 진열장', 'MD DISPLAY TABLE', '기성', '기성', 'PDF 10', '위치 미정 — MD 판매 존 미배치')
t('선반', 'FU', '1002', '철제 선반', 'STEEL SHELVING', '기성', 'IKEA OMAR 2섹션 (아연도금)', '참고 링크', 'IKEA 140×36×181 cm. MD창고·키친(파티용)')
t('드로잉테이블', 'FU', '1101', '드로잉 테이블', 'DRAWING TABLE', '제작(철제)', '철제 PT / 중앙 라이트박스(1.6T, 마그네틱) + 크레용박스 매입 / 끝단 6칸 종이보관함', 'PDF 11-1', '별내 스케치북-01·02 기준, L=3,400')
t('라이트테이블', 'FU', '1401', '라이트 테이블 체험가구', 'LIGHT TABLE', '기성', '기성', 'PDF 14-1')
t('물놀이테이블', 'FU', '1402', '물놀이 체험가구', 'WATER PLAY TABLE', '제작', '제작 (급배수 연결)', 'PDF 14-2', 'ADA 높이 785 이하')
t('드로잉스탠드', 'FU', '1501', '투명 아크릴 드로잉 스탠드', 'ACRYLIC DRAWING STAND', '제작', '프레임 PT / 중앙 투명 아크릴 / 하부 도구함', 'PDF 15')
t('어린이책장', 'FU', '1601', '어린이 책장', 'KIDS BOOKSHELF', '기성', '기성', 'PDF 16')
t('휴게소파', 'FU', '1701', '휴게 소파', 'STAFF SOFA', '기성', '기성', 'PDF 17-1')
t('휴게테이블', 'FU', '1702', '휴게 테이블', 'STAFF TABLE', '기성', '기성', 'PDF 17-2')
t('휴게의자', 'FU', '1702', '휴게 의자', 'STAFF CHAIR', '기성', '기성', 'PDF 17-2', parent='휴게테이블')
t('오피스데스크', 'FU', '1801', '오피스 데스크', 'OFFICE DESK', '기성', '기성 (이코노미)', 'PDF 18')
t('사무의자', 'FU', '1802', '사무용 의자', 'OFFICE CHAIR', '기성', '기성 (이코노미)', 'PDF 18')
t('기저귀교환대', 'FU', '1901', '기저귀 교환대 (화장실)', 'DIAPER STATION', '기성', '벽부형', 'PDF 19', '위치 미정 — PDF 위치도 비어 있음')
t('핸드드라이어', 'FU', '2001', '핸드 드라이어', 'HAND DRYER', '기성', '벽부형', 'PDF 20', '위치 미정 — PDF 위치도 비어 있음')
t('사다리', 'FU', '9001', '사다리 (루프 해치)', 'ROOF HATCH LADDER', '기성', '-', 'C안 기존', '건축 설비 — 가구 아님, 참고')
t('카운터', 'FU', '9002', '카운터 (대기)', 'COUNTER (PARKED)', '-', '-', 'C안 기존', '도면 밖 대기 객체')
# 키오스크 / 디스플레이
t('카메라키오스크', 'KS', '1102', '디스플레이 + 카메라 키오스크', 'DISPLAY & CAMERA KIOSK', '제작(철제)', 'PT 블랙 / 터치모니터 + 스캐너 모듈 / 하부 도안 보관함(조명)', 'PDF 11-2', '별내 스케치북-03 모듈 860×400×350 + 베이스 550')
t('22인치키오스크', 'KS', '1201', '22" 디스플레이 키오스크 (경사형)', '22" SLOPED KIOSK', '제작', 'PT 도장', 'PDF 12-1', '어린이 키 기준 경사형')
t('55인치키오스크', 'KS', '1202', '55" 디스플레이 키오스크 (세로형 스탠딩)', '55" PORTRAIT STANDING KIOSK', '제작', 'PT 도장', 'PDF 12-2', '세로형 — 화면 약 685 × 1,218, 후면 점검구')
t('결제키오스크', 'KS', '1301', '결제 키오스크', 'PAYMENT KIOSK', '기성', '기성 (성인 키 기준)', 'PDF 13')
t('디스플레이', 'DP', '2101', '43" 디스플레이', '43" DISPLAY', '기성', '벽부형', 'C안 신규', '입구 2 · 체험 안내 1 · 가격 안내 1')

def kind_of(old):
    """기존 이름 → 종류."""
    n = old
    rules = [
        (r'^FU 101', '티켓데스크'), (r'^FU 102', '판매카운터'), (r'^FU 103', '체크데스크'), (r'^FU 201', '롱스툴'),
        (r'^FU 301', '보관함'), (r'^FU 303', '통합보관함'), (r'^FU 401 .*스툴', '바스툴'), (r'^FU 401', '바테이블'),
        (r'^FU 402 .*의자', '식음의자'), (r'^FU 402', '식음테이블'), (r'^FU 501', '쿠션펜스'), (r'^FU 502', '철제펜스'),
        (r'^FU 503', '볼펜스'), (r'^FU 601', '어린이수전'), (r'^FU 701', '에어건'), (r'^FU 801', '기저귀갈이대'),
        (r'^FU 802', '세면대가구'), (r'^FU 803', '수유의자'), (r'^FU 901', '쓰레기통'), (r'^FU 1101', '드로잉테이블'),
        (r'^FU 1102', '카메라키오스크'), (r'^FU 1201', '22인치키오스크'), (r'^FU 1202', '55인치키오스크'),
        (r'^FU 1301', '결제키오스크'), (r'^FU 1401', '라이트테이블'), (r'^FU 1402', '물놀이테이블'), (r'^FU 1501', '드로잉스탠드'),
        (r'^FU 1601', '어린이책장'), (r'^FU 1701', '휴게소파'), (r'^FU 1702 사무용 의자', '사무의자'),
        (r'^FU 1702 휴게 테이블 의자', '휴게의자'), (r'^FU 1702', '휴게테이블'), (r'^오피스 데스크', '오피스데스크'),
        (r'디스플레이 43', '디스플레이'), (r'선반', '선반'), (r'^파티룸 수납 의자', '수납벤치'), (r'^생일자 테이블', '생일자테이블'),
        (r'^신발장', '신발장'), (r'^락커', '락커'), (r'^사다리', '사다리'), (r'^counter', '카운터'),
    ]
    for pat, k in rules:
        if re.search(pat, n):
            return k
    return None

NAME_RE = re.compile(r'^(.+)-([^-]+)-(\d+)$')

def parse(name):
    """'존-종류-번호' → (존, 종류, 번호) or None."""
    m = NAME_RE.match(name or '')
    return m.groups() if m else None

def info(name):
    p = parse(name)
    if not p or p[1] not in T:
        return None
    return T[p[1]]


# 기성 가구 제품 기준 — 261201 Interior Furniture Plan ver.03 (제품 페이지 2026-12-01 조회값)
PRODUCT = {   # 종류: (구분, 제품, (W, D, H), 형태)
    '체크데스크': ('IKEA · Contract', 'IKEA MITTZON desk 63×31 1/2" (H651~851)', (1600, 800, 750), 'desk'),
    '통합보관함': ('상업용 전문 브랜드', 'Hallowell U1888-1HV-A-HG 1-tier locker', (457, 457, 1981), 'locker'),
    '직원신발장': ('상업용 전문 브랜드', 'Regency 12"×15"×78" 6-tier locker', (305, 381, 1981), 'locker6'),
    '바스툴': ('상업용 전문 브랜드', 'Flash Furniture ET-BT3503-18 stool', (400, 400, 457), 'stool'),
    '식음테이블': ('IKEA · Contract', 'IKEA MITTZON conference table', (1200, 679, 749), 'table'),
    '식음의자': ('IKEA · Contract', 'IKEA LÄKTARE conference chair', (549, 498, 829), 'chair'),
    '생일자테이블': ('상업용 전문 브랜드', 'Correll Deluxe 30"×60" activity table (H483~737)', (1524, 762, 600), 'table'),
    '수납벤치': ('IKEA · 지정 제품', 'IKEA SMÅSTAD bench with toy storage', (900, 520, 480), 'bench'),
    '수유의자': ('상업용 전문 브랜드', 'Foundations SafeRocker 4304046 glider', (762, 737, 1092), 'rocker'),
    '선반': ('IKEA · 지정 제품', 'IKEA OMAR 2 shelf sections 140×36×181', (1400, 360, 1810), 'shelf'),
    '라이트테이블': ('상업용 전문 브랜드', 'Constructive Playthings elevatED LED Light Table (H457~610)', (660, 622, 610), 'table'),
    '어린이책장': ('상업용 전문 브랜드', 'Community Playthings F645 Fixed Shelf', (1238, 368, 813), 'bookshelf'),
    '휴게소파': ('상업용 전문 브랜드', 'Lesro Luxe Lounge "Open House" 3-seat sofa', (1829, 775, 787), 'sofa'),
    '휴게테이블': ('IKEA · Contract', 'IKEA LISABO table 55 1/8×30 3/4"', (1400, 781, 740), 'table'),
    '휴게의자': ('IKEA · Contract', 'IKEA LÄKTARE conference chair', (549, 498, 829), 'chair'),
    '오피스데스크': ('IKEA · Contract', 'IKEA MITTZON desk 47 1/4×23 5/8" (H651~851)', (1200, 600, 740), 'desk'),
    '사무의자': ('IKEA · Contract', 'IKEA HATTEFJÄLL office chair', (679, 679, 1140), 'officechair'),
    '기저귀교환대': ('상업용 전문 브랜드', 'Koala Kare KB300-01 (벽부형)', (913, 102, 527), 'wallbox'),
    '핸드드라이어': ('상업용 전문 브랜드', 'Excel Dryer XLERATOR XL-W (벽부형)', (298, 170, 322), 'wallbox'),
}
for _k, (_src, _p, _sz, _f) in PRODUCT.items():
    if _k in T:
        T[_k]['src'] = _src; T[_k]['fin'] = _p

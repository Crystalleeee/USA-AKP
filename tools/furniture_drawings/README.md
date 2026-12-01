# 가구 배치 JSON · 12.FURNITURE 도면 생성기

공간계획 JSON의 `C안_가구배치` 옵션에서 가구 이름을 정리하고, 같은 데이터로 12.FURNITURE 도면 PDF를 만듭니다.

이름 규칙: `존-가구종류-번호` (예: `로비-결제키오스크-01`). 존은 가구 중심점이 놓인 실/구역, 번호는 존·종류 안에서 위→아래, 왼→오 순서.

- `types2.py`: 가구종류 → 분류(FU 가구 / KS 키오스크 / DP 디스플레이)·코드·품명·마감
- `rename.py 입력.json 출력.json`: 이름만 바꿈 (위치·크기·다른 옵션 그대로). `출력_rename_log.tsv`에 이전 이름 대조표
- `check.py 출력.json`: 벽·기둥·문 앞·가구끼리 겹침 검사 (보고용)
- `make_set.py 출력.json set.html logo_artekidspark.png logo_dstrict.png` → `node topdf.js set.html set.pdf`
  - FU-000 가구 일람표 · FU-001 키플랜 · FU-002~005 부분 평면 · FU-xxx 제작가구 상세
  - DK-000 디스플레이·키오스크 일람표 · DK-001 배치 · DK-xxxx 제작 키오스크 상세
  - 수량·치수·존은 JSON에서 자동 집계

폰트: Noto Sans KR 고정 굵기 TTF(400/500/700)를 `../fonts/nskr-<굵기>.ttf`에 둡니다 (Google Fonts).
`topdf.js`는 Playwright(Chromium)가 필요합니다.
주의: 현황(base)에 있는 고정 객체(예: 루프해치 사다리)는 배치안에서 이름·위치를 바꾸면 공간 도면 시뮬레이터가 "이 도구에서 저장한 평면 JSON 파일을 선택해 주세요"로 거부합니다 (invalid fixed geometry). rename.py·fix.py는 이 객체를 현황 값으로 되돌립니다.

새 가구종류를 쓰면 `types2.py`의 `t(...)`와 `kind_of` 규칙에 추가하세요.

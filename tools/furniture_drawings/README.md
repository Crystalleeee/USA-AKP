# 가구 배치 JSON · 12.FURNITURE 도면 생성기

공간계획 JSON(C안)에 가구를 넣고, 같은 데이터로 12.FURNITURE 도면 PDF를 만듭니다.

- `spec.py`: 가구 타입(일람표)과 배치 좌표 (mm, 중심점 기준, w=X, d=Y)
- `build_json.py 원본.json 출력.json`: C안을 복사해 `C안_가구배치` 옵션을 만들고 가구를 추가 (원본 C안은 그대로)
- `check.py 출력.json`: 벽·기둥·문 앞·가구끼리 겹침 검사
- `make_set.py 출력.json set.html` → `node topdf.js set.html set.pdf`: 도면 PDF 생성

폰트: Noto Sans KR 고정 굵기 TTF(400/500/700)를 `../fonts/nskr-<굵기>.ttf`에 둡니다 (Google Fonts).
`topdf.js`는 Playwright(Chromium)가 필요합니다.

JSON에서 가구를 옮긴 뒤 `make_set.py`만 다시 실행하면 도면이 갱신됩니다.

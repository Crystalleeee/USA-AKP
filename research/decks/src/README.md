# AKP 덱 생성 스크립트

pptxgenjs로 두 덱을 만든다. 디자인 시스템 #26(Arte kids park), LINE Seed Sans KR, 컬러 라인 없음, 글자 10.5pt(14px) 이상.

```bash
npm install pptxgenjs
PPTX_SKILL=<pptx 스킬 경로> NODE_PATH=$PWD/node_modules node deck1.js akp-ticketing-alt.pptx
PPTX_SKILL=<pptx 스킬 경로> NODE_PATH=$PWD/node_modules node deck2.js akp-party-room-v1.3.pptx
```

`PPTX_SKILL`은 테마 색을 덱에 써 넣는 `scripts/apply_theme.js`가 있는 폴더다.

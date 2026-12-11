// Deck 2 — Arte Kids Park USA 파티룸 운영안 v1.3 (권종 Alt · Operation 12/11 반영)
const L = require("./lib");
const { K, FONT, W, MX, CW, MIN, t, label, tag, status, card, badge, kpi, table, source } = L;
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

const OPS = (p) => `내부: 261211 Operation ${p}`;
const V12 = "내부: 파티룸 운영안 v1.2 (2026-11-26)";
const PM = "내부: PM팀 운영공간 검토안 (2026.11.17)";
const U = {
  skyJoliet: ["Sky Zone Joliet 파티 안내", "https://www.skyzone.com/joliet/parties/party-day-details/"],
  skyCanton: ["Sky Zone Canton 파티 안내", "https://www.skyzone.com/canton/parties/party-day-details/"],
  skyLaf: ["Sky Zone Lafayette 도착·웨이버", "https://www.skyzone.com/lafayette/parties/party-day-details/"],
  cec: ["Chuck E. Cheese 파티 FAQ", "https://www.chuckecheese.com/faq/birthday-party-faqs/"],
  circus: ["CircusTrix 파티 호스트 공고", "https://www.career.com/job/circustrix-parks/party-host-trampoline-park/j202305102008231182204"],
  mls: ["Museum of Life and Science FAQ", "https://www.lifeandscience.org/parties-rentals/parties-rentals-general-info-faqs/"],
  uaHost: ["Urban Air 공용·전담 호스트", "https://www.urbanair.com/?p=342349"],
  uaParty: ["Urban Air 파티 FAQ", "https://www.urbanair.com/new-jersey-parsippany/kids-birthday-parties/"],
  ibc: ["IBC 점유 하중 계수", "https://idighardware.com/2025/04/decoded-calculating-the-occupant-load-2/"],
  cdle: ["콜로라도 CDLE INFO #4 식사·휴식", "https://cdle.colorado.gov/sites/cdle/files/info_%234_meal_and_rest_periods_09.15.25.pdf"],
  hmns: ["Houston Museum of Natural Science", "https://help.hmns.org/support/solutions/articles/151000042187-party-day-logistics"],
};

const pres = L.makePres({
  eyebrow: "party room",
  footer: "Arte Kids Park USA · Denver SouthGlenn · 파티룸 운영안 v1.3 · 2026-12-11",
  title: "Arte Kids Park USA 파티룸 운영안 v1.3",
});

const hm = (h) => { const hh = Math.floor(h), mm = Math.round((h - hh) * 60); return `${hh}:${String(mm).padStart(2, "0")}`; };

// generic timeline (bars per row)
function tl(s, { x, y, w, h0, h1, rowH = 0.4, labW = 1.6, rows, axisStep = 1 }) {
  const gx = x + labW, gw = w - labW, ph = gw / (h1 - h0);
  for (let hr = h0; hr <= h1; hr += axisStep) {
    t(s, `${hr}:00`, { x: gx + (hr - h0) * ph - 0.35, y, w: 0.7, h: 0.25, fontSize: MIN, color: K.mute, align: "center" });
  }
  const top = y + 0.3;
  for (let hr = h0; hr <= h1; hr += 0.5) {
    s.addShape("rect", { x: gx + (hr - h0) * ph, y: top, w: 0.01, h: rows.length * rowH, fill: { color: Number.isInteger(hr) ? "E0E0E0" : "F0F0F0" }, line: { type: "none" } });
  }
  rows.forEach((r, i) => {
    const ry = top + i * rowH;
    t(s, r.label, { x, y: ry, w: labW - 0.1, h: rowH, fontSize: 12, bold: true, valign: "middle", color: r.labelColor || K.ink });
    (r.bars || []).forEach((b) => {
      const bx = gx + (b.s - h0) * ph, bw = (b.e - b.s) * ph;
      const dark = [K.c1, K.c3, K.c4].includes(b.c);
      s.addText(b.t || "", { shape: "rect", x: bx + 0.015, y: ry + 0.06, w: Math.max(0.04, bw - 0.03), h: rowH - 0.12, fill: { color: b.c }, line: b.outline ? { color: K.line, width: 1 } : { type: "none" }, fontFace: FONT, fontSize: MIN, bold: true, color: dark ? K.white : K.ink, align: "center", valign: "middle", margin: 0 });
    });
  });
  return top + rows.length * rowH;
}
function legend(s, x, y, items) {
  let cx = x;
  items.forEach(([c, txt, outline]) => {
    s.addShape("rect", { x: cx, y: y + 0.06, w: 0.22, h: 0.18, fill: { color: c }, line: outline ? { color: K.line, width: 1 } : { type: "none" } });
    t(s, txt, { x: cx + 0.28, y, w: 2.2, h: 0.3, fontSize: MIN, color: K.sub, valign: "middle" });
    cx += 0.4 + txt.length * 0.12;
  });
}
function partyBars(starts) {
  const out = [];
  starts.forEach((st) => {
    out.push({ s: st, e: st + 1, c: K.c1, t: hm(st) });
    out.push({ s: st + 1, e: st + 2, c: K.c7, t: "플레이" });
    out.push({ s: st + 2, e: st + 2.5, c: K.line, t: "정리" });
  });
  return out;
}

// ===== 1. Cover =====
{
  const s = L.slide(pres, "COVER", "표지");
  s.addText("파티룸 운영안 v1.3", { placeholder: "title", align: "left" });
  s.addText("v1.2(2026-11-26)에 Operation(2026.12.11) 운영시간 · 권종 Alt A·B·C · 손목밴드 미사용을 반영한 업데이트", { placeholder: "body", align: "left" });
  t(s, "Arte Kids Park USA · Denver SouthGlenn  |  2026-12-11  |  검토용 초안", { x: MX, y: 6.7, w: CW, h: 0.35, fontSize: 13, color: K.mute });
}

// ===== 2. Summary =====
{
  const s = L.content(pres, "요약", "요약 — 틀은 v1.2 유지, 시간·인원 경계만 바꿈",
    "방 120분 보유 + 정리 30분, 방마다 30분 간격 시작, 주말 2명 구조는 그대로. Operation 운영시간과 권종에 맞춰 마지막 시작 · 평일 시작 · 게스트 구분을 조정");
  const kw = (CW - 0.6) / 4, y = 2.3;
  kpi(s, MX, y, kw, "주말 최대 파티", "13", "건", "v1.2 14건 · 마지막 시작 17:30");
  kpi(s, MX + (kw + 0.2), y, kw, "주말 파티 담당", "2", "명", "A 10:00–19:00 · B 11:30–20:00");
  kpi(s, MX + 2 * (kw + 0.2), y, kw, "학기 중 화–목", "4", "건", "12:00 개장에 맞춰 1명 · 90분 간격");
  kpi(s, MX + 3 * (kw + 0.2), y, kw, "주말 최대 매출", "$4,350", "", "v1.2 $4,650 · Operation $5,400");
  label(s, "바뀐 것", MX, 3.9);
  const items = [
    ["마지막 시작 18:00 → 17:30", "Operation '마지막 예약 17:30'에 맞춤. 정리가 20:00에 끝나 B 근무 30분 단축", "결정 필요", "warn"],
    ["학기 중 화–목 11:00 → 12:00 시작", "Operation 화–목 12–20시 Trial. v1.2 첫 파티 11:00은 개장 전", "결정 필요", "warn"],
    ["파티 손목밴드 → 이름 스티커", "일반 입장에 손목밴드를 쓰지 않는 방침과 맞춤", "결정 필요", "warn"],
    ["권종 Alt별 파티 게스트 규칙 신설", "세션제(A·C-2 피크)는 정원에서 파티 몫 최대 25명 차감 · 종일(B)은 파티 후 계속 플레이", "신규", "info"],
  ];
  items.forEach((it, i) => {
    const yy = 4.25 + i * 0.52;
    tag(s, it[2], MX, yy + 0.04, it[3], 0.95);
    t(s, it[0], { x: MX + 1.1, y: yy, w: 4.0, h: 0.4, fontSize: 14, bold: true, valign: "middle" });
    t(s, it[1], { x: MX + 5.2, y: yy, w: CW - 5.2, h: 0.4, fontSize: 13, color: K.sub, valign: "middle" });
  });
  source(s, [OPS("p.3·9·10"), V12], 6.45);
}

// ===== 3. Change table =====
{
  const s = L.content(pres, "요약", "Operation(12/11) · v1.2(11/26) 대조 — 다른 곳 7개",
    "두 자료가 2주 차이로 따로 만들어져 숫자가 어긋남. v1.3 제안은 v1.2 계산 틀을 유지하고 Operation 운영시간을 따름");
  const rows = [
    ["항목", "Operation 12/11", "파티룸 v1.2 11/26", "v1.3 제안", "상태"],
    ["2시간 구성 순서", "플레이 60 → 파티룸 60", "파티룸 60 → 플레이 60 (방 120분 보유)", "v1.2 유지 · Operation 문구 정정", ""],
    ["방 시작 방식", "4실 동시 10:00 · 12:30 · 15:00 · 17:30", "방마다 30분 간격 (쇼·파사드 겹침 방지)", "v1.2 유지", ""],
    ["주말 하루 건수", "16건", "14건", "13건", ""],
    ["마지막 시작", "17:30", "18:00 (S2)", "17:30", ""],
    ["학기 중 평일", "화–목 12–20시 · 월·금 10–20시", "11:00–17:00 시작 5건 (요일 구분 없음)", "화–목 12:00부터 4건 · 월·금 5건", ""],
    ["방학 · 연휴 평일", "10–20시 (성수기)", "평일 1명 5건", "주말 편성 적용 (2명 13건)", ""],
    ["파티 게스트 구분", "—", "파티 손목밴드 (색상 구분)", "이름 스티커 (생일자 이름 · 방 번호)", ""],
  ];
  table(s, rows, { x: MX, y: 2.2, w: CW, colW: [1.9, 2.85, 3.1, 2.9, CW - 10.75], fontSize: 12.5, rowH: 0.48 });
  const st = [["결정 필요", K.c5], ["유지", K.c4], ["결정 필요", K.c5], ["결정 필요", K.c5], ["결정 필요", K.c5], ["제안", K.c1], ["결정 필요", K.c5]];
  st.forEach((v, i) => status(s, v[0], MX + 10.85, 2.2 + 0.48 * (i + 1) + 0.09, v[1]));
  source(s, [OPS("p.3·4·9·10"), V12], 6.45);
}

// ===== 4. Package =====
{
  const s = L.content(pres, "패키지", "파티 패키지 — 소형 $300 · 대형 $450, 아동 1인 $30",
    "1실 정원 기준 단일가 · 보호자 별도. 아동 1인 환산 $30은 일반권 정가와 같고 목표 실구매가($24–27)보다 $3–6 높음");
  const rows = [
    ["구분", "대형 파티룸 · 1실", "소형 파티룸 · 3실"],
    ["크기", "W4.8 × D3.0m · 14.4㎡", "W4.0 × D2.5m · 10㎡"],
    ["기본 인원", "아이 최대 15명 (주인공 포함)", "아이 최대 10명 (주인공 포함)"],
    ["기본 패키지", { text: "$450", options: { bold: true, color: K.c1, fontSize: 14 } }, { text: "$300", options: { bold: true, color: K.c1, fontSize: 14 } }],
    ["경쟁 평균 대비", "$350 대비 +$100", "$250 대비 +$50"],
    ["게시 정원 (현재 도면)", "29명 (보호자 포함)", "21명 (보호자 포함)"],
  ];
  table(s, rows, { x: MX, y: 2.2, w: 7.0, colW: [2.0, 2.5, 2.5], fontSize: 13, rowH: 0.45 });
  label(s, "선택 옵션 (Operation)", MX, 5.1);
  t(s, "맞춤 생일 영상 · 광장 인터랙션 연출 · 생일 축하곡 제작 · 굿디백·보물찾기(인당) · 케이터링·디저트 (기본 패키지와 분리 판매)",
    { x: MX, y: 5.42, w: 7.0, h: 0.75, fontSize: 13, color: K.sub, lineSpacingMultiple: 1.15 });
  const x2 = MX + 7.4, w2 = CW - 7.4, kw = (w2 - 0.2) / 2;
  label(s, "덴버권 경쟁 파티 벤치마크", x2, 2.2);
  kpi(s, x2, 2.55, kw, "기본 패키지 평균", "~$344", "", "비교 가능 9곳");
  kpi(s, x2 + kw + 0.2, 2.55, kw, "주요 가격대", "$350–400", "", "일반 파티 패키지");
  kpi(s, x2, 4.05, kw, "기본 수용 인원", "10–20", "명", "기본 포함 인원");
  kpi(s, x2 + kw + 0.2, 4.05, kw, "추가 인원", "~$30", "/ 인", "추가 아동 평균");
  t(s, "Sky Zone EPIC $350 (10명 · 점프 60분 + 파티공간 120분) · Urban Air Ultimate $299 / Platinum $399 (2시간 예약 + 종일 플레이)",
    { x: x2, y: 5.55, w: w2, h: 0.65, fontSize: 12, color: K.sub, lineSpacingMultiple: 1.1 });
  source(s, [OPS("p.8·9·17·22·25"), V12], 6.45);
}

// ===== 5. Weekend timeline =====
{
  const s = L.content(pres, "타임라인", "주말 타임라인 v1.3 — 13건, 마지막 시작 17:30",
    "방마다 30분씩 늦게 시작 · 방 120분 보유 후 정리 30분. 파사드는 각 파티 +60분에 5분 상영, 30분 이상 간격. 맨 위 줄은 Alt A-1 일반 세션");
  const end = tl(s, {
    x: MX, y: 2.2, w: CW, h0: 10, h1: 20, rowH: 0.46, labW: 1.6,
    rows: [
      { label: "일반 세션", labelColor: K.mute, bars: [{ s: 10, e: 12, c: K.fill, t: "세션 1", outline: true }, { s: 12.5, e: 14.5, c: K.fill, t: "세션 2", outline: true }, { s: 15, e: 17, c: K.fill, t: "세션 3", outline: true }, { s: 17.5, e: 19.5, c: K.fill, t: "세션 4", outline: true }] },
      { label: "소형 S1", bars: partyBars([10, 12.5, 15, 17.5]) },
      { label: "소형 S2", bars: partyBars([10.5, 13, 15.5]) },
      { label: "소형 S3", bars: partyBars([11, 13.5, 16]) },
      { label: "대형 L", bars: partyBars([11.5, 14, 16.5]) },
      { label: "파사드", bars: [10, 12.5, 15, 17.5, 10.5, 13, 15.5, 11, 13.5, 16, 11.5, 14, 16.5].map((st) => ({ s: st + 1, e: st + 1 + 1 / 6, c: K.c5 })) },
    ],
  });
  legend(s, MX + 1.6, end + 0.12, [[K.c1, "파티룸 60분"], [K.c7, "플레이 60분 (방 보유)"], [K.line, "정리 30분"], [K.c5, "파사드 10분 (인솔+상영)"], [K.fill, "A-1 일반 세션", true]]);
  card(s, MX, 5.75, CW, 0.62, true);
  t(s, [{ text: "v1.2 대비  ", options: { bold: true } }, { text: "S2 18:00 파티 1건 제외 → 마지막 정리 19:30–20:00 (S1). 파사드 13회, 최소 간격 30분 유지. S1 시작 시각이 일반 세션 시각과 같음", options: { color: K.sub } }],
    { x: MX + 0.2, y: 5.81, w: CW - 0.4, h: 0.5, fontSize: 13, valign: "middle" });
  source(s, [V12, OPS("p.10")], 6.45);
}

// ===== 6. Weekday timeline =====
{
  const s = L.content(pres, "타임라인", "평일 타임라인 — 요일별 운영시간에 맞춰 나눔",
    "학기 중 화–목은 12:00 개장이라 첫 파티를 12:00으로. 월·금은 10–20시라 v1.2 그대로. 방학·연휴 평일은 주말 편성");
  t(s, "학기 중 화–목 · 12–20시 · 1명 · 4건", { x: MX, y: 2.15, w: 6, h: 0.3, fontSize: 14, bold: true });
  const e1 = tl(s, {
    x: MX, y: 2.5, w: CW, h0: 10, h1: 20, rowH: 0.42, labW: 1.6,
    rows: [
      { label: "파티룸", bars: [[12, "S1"], [13.5, "S2"], [15, "S3"], [16.5, "L"]].map(([st, r]) => ({ s: st, e: st + 1, c: K.c1, t: `${r} ${hm(st)}` })) },
      { label: "플레이 · 방 보유", bars: [12, 13.5, 15, 16.5].map((st) => ({ s: st + 1, e: st + 2, c: K.c7, t: "플레이" })) },
      { label: "담당 1명", bars: [{ s: 11.5, e: 20, c: K.fill, t: "11:30–20:00 (제안) · 파티 외 시간은 라운딩 지원", outline: true }] },
    ],
  });
  t(s, "월 · 금 (학기 중) · 10–20시 · 1명 · 5건 (v1.2 유지)", { x: MX, y: e1 + 0.2, w: 6, h: 0.3, fontSize: 14, bold: true });
  const e2 = tl(s, {
    x: MX, y: e1 + 0.55, w: CW, h0: 10, h1: 20, rowH: 0.42, labW: 1.6,
    rows: [
      { label: "파티룸", bars: [[11, "S1"], [12.5, "S2"], [14, "S3"], [15.5, "L"], [17, "S1"]].map(([st, r]) => ({ s: st, e: st + 1, c: K.c1, t: `${r} ${hm(st)}` })) },
      { label: "플레이 · 방 보유", bars: [11, 12.5, 14, 15.5, 17].map((st) => ({ s: st + 1, e: st + 2, c: K.c7, t: "플레이" })) },
      { label: "담당 1명", bars: [{ s: 11, e: 20.5 > 20 ? 20 : 20.5, c: K.fill, t: "B조 11:00–20:30 (v1.2) · 파티 업무 275분", outline: true }] },
    ],
  });
  t(s, "90분 간격이라 방이 남아 정리는 다음 사용 전까지 여유 있게 · 오전 단체·Field Trip이 있는 날은 첫 파티를 그 뒤로 · 화–목 근무 시각은 추론, 타임라인 스크립트로 재검증 필요",
    { x: MX, y: e2 + 0.12, w: CW, h: 0.5, fontSize: 12, color: K.mute });
  source(s, [OPS("p.3·4"), V12], 6.45);
}

// ===== 7. Party x ticket Alt =====
{
  const s = L.content(pres, "권종 연동", "권종 Alt별 파티 게스트 규칙 — 쟁점은 세션 경계",
    "파티는 30분 간격으로 시작해 플레이 60분이 일반 세션 사이 정리 30분에 걸림. 파티 게스트는 세션 입장과 따로 관리");
  const end = tl(s, {
    x: MX, y: 2.15, w: 7.2, h0: 10, h1: 14, rowH: 0.4, labW: 1.5,
    rows: [
      { label: "일반 세션", labelColor: K.mute, bars: [{ s: 10, e: 12, c: K.fill, t: "세션 1", outline: true }, { s: 12.5, e: 14, c: K.fill, t: "세션 2", outline: true }] },
      { label: "S1 플레이", bars: [{ s: 11, e: 12, c: K.c7, t: "11:00" }] },
      { label: "S2 플레이", bars: [{ s: 11.5, e: 12.5, c: K.c7, t: "11:30" }] },
      { label: "S3 플레이", bars: [{ s: 12, e: 13, c: K.c7, t: "12:00" }] },
      { label: "L 플레이", bars: [{ s: 12.5, e: 13.5, c: K.c7, t: "12:30" }] },
    ],
  });
  t(s, "세션 사이 12:00–12:30에도 S2 · S3 파티 아이들은 플로어에 있음. 동시에 플레이하는 파티는 최대 2팀 → 아이 최대 25명 (10 + 15, 계산)",
    { x: MX, y: end + 0.1, w: 7.2, h: 0.6, fontSize: 12, color: K.sub });
  const x2 = MX + 7.5, w2 = CW - 7.5;
  const rows = [
    ["", "A · C-2 피크 (세션)", "B · C-2 비피크 (무제한)"],
    ["입장", "파티 예약으로 입장 · 세션 티켓 불필요", "파티 예약으로 입장"],
    ["정원", "세션 정원에서 파티 몫 25명 미리 차감", "615명 상한에 포함"],
    ["퇴장", "파티 종료(방 120분) 때 퇴장 · 세션 일괄 퇴장과 무관", "방 종료 후 마감까지 계속 플레이 가능"],
    ["연장", "다음 세션 잔여석 연장권 ($5–6)", "필요 없음"],
    ["구분", "이름 스티커 + 호스트 인솔", "이름 스티커"],
  ];
  table(s, rows, { x: x2, y: 2.15, w: w2, colW: [0.8, (w2 - 0.8) / 2, (w2 - 0.8) / 2], fontSize: 12 });
  card(s, MX, 5.35, CW, 0.95, true);
  tag(s, "검토", MX + 0.2, 5.5, "line", 0.7);
  t(s, "B(종일) 상황에서 '파티 후 계속 놀기'는 Urban Air 상위 패키지(2시간 예약 + 종일 플레이)와 같은 가치. A 상황에서는 같은 혜택을 '파티 게스트 다음 세션 할인'으로 대신할 수 있음 (제안)",
    { x: MX + 1.05, y: 5.45, w: CW - 1.25, h: 0.8, fontSize: 13, color: K.sub, lineSpacingMultiple: 1.15 });
  source(s, [V12, OPS("p.7·9·10·23"), U.uaParty], 6.45);
}

// ===== 8. Staffing =====
{
  const s = L.content(pres, "인원", "인원 — 주말 2명 구조 유지, B 근무 30분 단축",
    "파티만 하는 팀 없이 상시 운영 인원 2명이 시간대별로 역할을 나눔. 체크인·촬영은 매표, 대기는 F&B, 음식 수량은 F&B가 지원");
  const rows = [
    ["담당", "근무", "식사", "파티 업무", "v1.2 대비"],
    ["주말 A", "10:00–19:00", "14:00–14:30", "오전 쇼·파사드, 오후 정리 · 390분", "같음"],
    ["주말 B", "11:30–20:00", "15:05–15:35", "오후 쇼·파사드, 마감 정리 · 약 325분", "−30분 · 18:00 파티 업무 55분 제외"],
    ["화–목 1명", "11:30–20:00", "14:00–14:30 근처", "4건 · 220분", "신규 (추론)"],
    ["월·금 1명", "11:00–20:30", "14:00–14:30", "5건 · 275분", "같음"],
  ];
  table(s, rows, { x: MX, y: 2.2, w: CW, colW: [1.5, 1.7, 1.9, 4.4, CW - 9.5], fontSize: 12.5, rowH: 0.44 });
  label(s, "파티 1건 업무 분담 (v1.2 그대로)", MX, 4.55);
  const steps = [["체크인 · 파사드 촬영", "시작 15분 전 · 3–5분 · 매표"], ["대기 · 입실 호출", "시작 전 · F&B 호출 화면"], ["케이크 · 미디어 쇼", "+35–50분 · 15분 · 파티 담당"], ["파사드 인솔 · 상영", "+55–65분 · 10분 · 파티 담당"], ["정리 · 다음 세팅", "+120분 이후 · 30분 · 파티 담당"]];
  const sw = (CW - 0.8) / 5;
  steps.forEach((st, i) => {
    const x = MX + i * (sw + 0.2);
    card(s, x, 4.9, sw, 1.2, false);
    badge(s, i + 1, x + 0.15, 5.02);
    t(s, st[0], { x: x + 0.58, y: 5.02, w: sw - 0.7, h: 0.35, fontSize: 13, bold: true, valign: "middle" });
    t(s, st[1], { x: x + 0.15, y: 5.48, w: sw - 0.3, h: 0.55, fontSize: 12, color: K.sub });
  });
  source(s, [V12, PM, U.cdle], 6.45);
}

// ===== 9. Waiting / facade / equipment =====
{
  const s = L.content(pres, "운영", "대기 · 파사드 · 집기 — v1.2 결론 유지, 손목밴드만 교체",
    "사람은 F&B에서 대기, 음식은 주방, 물품은 MD storage. 파사드는 당일 체크인 때 촬영 · 업로드가 기본");
  const cw = (CW - 0.4) / 3;
  const cs = [
    ["대기 · 보관", "권장", "success", "F&B 파티 우선 좌석(1팀분) + 입실 호출 화면. 확인한 유사 시설 5곳 모두 전용 대기실 언급 없음 · 입실은 시작 15–30분 전부터. MD storage 2.4평 수용은 조건부"],
    ["파사드 큐", "권장", "success", "시작 15분 전 매표에서 촬영 · 이름 입력 · 보호자 동의 → 템플릿 자동 렌더 → +60분 상영. 사전 제출자는 전날 큐 확정. 실패 시 이름만 나오는 기본 그래픽"],
    ["파티 게스트 구분", "결정 필요", "warn", "v1.2 '파티 손목밴드(색상 구분)'를 이름 스티커(생일자 이름 · 방 번호)로. 파사드 이동 전후 인원 확인 카운터 2개는 유지"],
  ];
  cs.forEach((c, i) => {
    const x = MX + i * (cw + 0.2);
    card(s, x, 2.2, cw, 2.3, false);
    t(s, c[0], { x: x + 0.25, y: 2.38, w: cw - 1.6, h: 0.35, fontSize: 16, bold: true });
    tag(s, c[1], x + cw - 1.2, 2.38, c[2], 0.95);
    t(s, c[3], { x: x + 0.25, y: 2.85, w: cw - 0.5, h: 1.55, fontSize: 13, color: K.sub, lineSpacingMultiple: 1.15 });
  });
  label(s, "집기 변경분", MX, 4.65);
  const rows = [
    ["구역", "v1.2", "v1.3"],
    ["체크인 · 촬영 (매표)", "파티 손목밴드 (색상 구분) · 파티당", "이름 스티커 (생일자 이름 · 방 번호) · 파티당 · 일반 입장과 겹치지 않는 디자인"],
    ["그 외 (태블릿 · 호출 화면 · 냉장 칸 · 카트 · 무전기 · 디지털 사인 등)", "v1.2 목록", "변경 없음"],
  ];
  table(s, rows, { x: MX, y: 4.98, w: CW, colW: [4.4, 3.2, CW - 7.6], fontSize: 12 });
  source(s, [V12, U.hmns, U.mls, U.uaParty, U.skyCanton, U.cec], 6.5);
}

// ===== 10. Revenue =====
{
  const s = L.content(pres, "매출", "파티 최대 매출 — 주말 하루 $4,350, 학기 중 1주 $16,050",
    "100% 예약 · 기본 패키지만 가정. 애드온 · 보호자 입장 · F&B 제외. 실제 예약률 데이터는 없음");
  s.addChart(pres.charts.BAR, [{ name: "일 최대 매출($)", labels: ["Operation 16건", "v1.2 14건", "v1.3 13건", "월·금 5건", "화–목 4건"], values: [5400, 4650, 4350, 1650, 1350] }], {
    x: MX, y: 2.2, w: 6.6, h: 3.9, barDir: "col", chartColors: [K.line, K.line, K.c1, K.c7, K.c7],
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 12, dataLabelColor: K.ink, dataLabelFontFace: "+mn-lt", dataLabelFormatCode: "$#,##0",
    catAxisLabelFontSize: 11, catAxisLabelColor: K.ink, catAxisLabelFontFace: "+mn-lt",
    valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 60,
    showTitle: true, title: "하루 최대 파티 매출 (기본 패키지)", titleFontSize: 13, titleColor: K.ink, titleFontFace: "+mn-lt",
  });
  const x2 = MX + 6.9, w2 = CW - 6.9;
  const rows = [
    ["구분", "계산", "금액"],
    ["v1.3 주말", "소형 10 × $300 + 대형 3 × $450", "$4,350"],
    ["월 · 금", "소형 4 × $300 + 대형 1 × $450", "$1,650"],
    ["화 – 목", "소형 3 × $300 + 대형 1 × $450", "$1,350"],
    ["학기 중 1주", "주말 2일 + 월·금 2일 + 화–목 3일", "$16,050"],
  ];
  table(s, rows, { x: x2, y: 2.3, w: w2, colW: [1.3, w2 - 2.3, 1.0], fontSize: 12, rowH: 0.48 });
  card(s, x2, 4.95, w2, 1.15, true);
  t(s, "v1.2 → v1.3에서 주말 하루 −$300(18:00 슬롯). 수요가 확인되면 18:00 슬롯을 다시 열어 $4,650으로 복귀 가능 (B 근무 20:30까지 필요)",
    { x: x2 + 0.2, y: 5.05, w: w2 - 0.4, h: 0.95, fontSize: 12.5, color: K.sub, lineSpacingMultiple: 1.15 });
  source(s, [OPS("p.9·10"), V12], 6.45, "자료");
}

// ===== 11. Decisions =====
{
  const s = L.content(pres, "결정", "결정 필요 · 확인 필요",
    "v1.2 결정 항목에 이번 업데이트 항목을 더함. 근무·식사 시각은 타임라인 스크립트 재검증 후 확정");
  const rows = [
    ["항목", "제안", "상태"],
    ["2시간 구성 순서", "파티룸 60 → 플레이 60 (v1.2) · Operation 문구 맞춤", ""],
    ["마지막 시작 · 주말 건수", "17:30 · 13건 (수요 확인 후 18:00 개방)", ""],
    ["학기 중 화–목 파티", "12:00부터 90분 간격 4건 · 담당 11:30–20:00", ""],
    ["방학 · 연휴 평일", "주말 편성 (2명 · 13건)", ""],
    ["파티 게스트 구분", "이름 스티커 (생일자 이름 · 방 번호)", ""],
    ["세션제에서 파티 몫", "세션 정원에서 25명 차감 · 세션 일괄 퇴장 대상 아님", ""],
    ["근무 · 식사 (v1.2)", "A 10:00–19:00 · B 11:30–20:00 · 식사 A 14:00 / B 15:05", ""],
    ["파사드 위치 · 이동 시간", "파티룸에서 걸어서 5분 이내인지 (도면 확인 안 됨)", ""],
    ["게시 정원 · 외부 케이크 · 촛불", "관할 당국 원문 · 알레르기 고지", ""],
  ];
  table(s, rows, { x: MX, y: 2.2, w: CW, colW: [3.0, 7.3, CW - 10.3], fontSize: 12.5, rowH: 0.4 });
  const st = [["결정 필요", K.c5], ["결정 필요", K.c5], ["결정 필요", K.c5], ["결정 필요", K.c5], ["결정 필요", K.c5], ["결정 필요", K.c5], ["확인 필요", K.c1], ["확인 필요", K.c1], ["확인 필요", K.c1]];
  st.forEach((v, i) => status(s, v[0], MX + 10.45, 2.2 + 0.4 * (i + 1) + 0.05, v[1]));
  source(s, [V12, OPS("p.3·10"), U.ibc], 6.45);
}

// ===== 12. Sources =====
{
  const s = L.content(pres, "출처", "출처 · 작성 범위",
    "v1.2의 공개 자료를 그대로 이어받음. 이번 업데이트 수치는 Operation(12/11)과 v1.2 값으로 계산");
  const groups = [
    ["내부", ["261211 Operation (첨부 PDF) p.3·4·7·8·9·10·17·22–25", "파티룸 운영안 v1.2 (2026-11-26) · tools/akp_party_timeline.py", "PM팀 운영공간 검토안 (2026.11.17)"]],
    ["파티 운영 사례", [U.skyJoliet, U.skyCanton, U.skyLaf, U.cec, U.circus, U.mls, U.uaHost, U.uaParty, U.hmns]],
    ["법규 · 기준", [U.ibc, U.cdle]],
  ];
  let y = 2.25;
  groups.forEach((g) => {
    const runs = [];
    g[1].forEach((it, i) => {
      if (i) runs.push({ text: " · ", options: { color: K.mute } });
      if (Array.isArray(it)) runs.push({ text: it[0], options: { color: K.c1, hyperlink: { url: it[1] } } });
      else runs.push({ text: it, options: { color: K.sub } });
    });
    t(s, g[0], { x: MX, y, w: 1.9, h: 0.6, fontSize: 13, bold: true });
    t(s, runs, { x: MX + 2.0, y, w: CW - 2.0, h: 0.75, fontSize: 12.5 });
    y += 0.9;
  });
  card(s, MX, 5.1, CW, 1.15, true);
  tag(s, "한계", MX + 0.2, 5.25, "line", 0.7);
  t(s, "v1.3의 근무 시각 · 업무 시간(B 약 325분, 화–목 220분)은 v1.2 업무 단위(파티 1건 55분)로 다시 계산한 추론값이며 타임라인 스크립트로 재검증하지 않음. 예약률 · 파사드 위치 · 실제 수요 데이터 없음",
    { x: MX + 1.05, y: 5.2, w: CW - 1.25, h: 0.95, fontSize: 13, color: K.sub, lineSpacingMultiple: 1.15 });
}

(async () => {
  const out = process.argv[2] || "akp-party-room-v1.3.pptx";
  await pres.writeFile({ fileName: out });
  await applyTheme(out, L.THEME);
  console.log("wrote", out);
})();

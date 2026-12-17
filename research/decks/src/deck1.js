// Deck 1 — Arte Kids Park USA 권종 운영 기획안 Alt A·B·C
const path = require("path");
const L = require("./lib");
const { K, FONT, W, MX, CW, MIN, t, label, tag, status, card, badge, kpi, table, source } = L;
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

const SHEET = ["리서치 시트(2026.08)", "https://docs.google.com/spreadsheets/d/1S6wb0m6wcdxxZuyLiR8cEs4vURpU_Ukw-qAse_EzQHc/edit?usp=sharing"];
const OPS = (p) => `내부: 261211 Operation ${p}`;
const U = {
  kidsdig: ["Kids Dig", "https://thekidsdig.com/pricing/"],
  lava: ["Lava Island Pricing", "https://lavaisland.com/englewood/pricing/"],
  lavaPol: ["Lava Island Policies", "https://lavaisland.com/englewood/policies/"],
  uaAurora: ["Urban Air Aurora", "https://www.urbanair.com/colorado-aurora/"],
  uaFaq: ["Urban Air FAQ", "https://www.urbanair.com/faq/"],
  kidsEmpire: ["Kids Empire", "https://www.kidsempire.com/general-admission"],
  skyFaq: ["Sky Zone FAQ", "https://skyzone.com/faq"],
  skyArvada: ["Sky Zone Arvada", "https://www.skyzone.com/arvada/"],
  aircity: ["Air City 360 FAQ", "https://aircity360.com/faq/"],
  sand: ["The Sand Place", "https://thesandplace.com/prices/"],
  bloom: ["Bloom Play Lab", "https://www.bloomplaylab.com/pricing"],
  tumble: ["tumble HAUS", "https://www.tumblehaus.com/"],
  spark: ["Spark the Senses", "https://www.sparkthesenses.com/play-options"],
  mainevent: ["Main Event FAQ", "https://www.mainevent.com/content/mainevent/us/en/our-story/faqs"],
  meow: ["Meow Wolf Denver", "https://meowwolf.com/visit/denver"],
  cec: ["Chuck E. Cheese Kid Check", "https://www.chuckecheese.com/kid-check/"],
  cecArc: ["Chuck E. Cheese Arcade", "https://www.chuckecheese.com/arcade"],
  spaceclub: ["Space Club Single Pass", "https://spaceclub.com/pages/new-single-pass"],
  playstreet: ["Play Street Museum (Mommy Poppins)", "https://mommypoppins.com/new-york-city-kids/indoor-activities/play-street-museum-manhattan-play-space-open"],
  lattes: ["Lattes and Littles", "https://lattesandlittles.com/openplay"],
  squirrel: ["Flying Squirrel FAQ", "https://flyingsquirrelsports.ca/ottawa-ontario/?p=26"],
  rfid: ["RFID Journal", "https://www.rfidjournal.com/?p=222013"],
  franch: ["Franchising.com", "https://www.franchising.com/news/20240925_altitude_trampoline_park_announces_partnership_with_intelliplay.html"],
  kidsAve: ["Kids Avenue", "https://kidsavenueplayground.com/indoor-playground-timed-sessions/"],
  enchanted: ["Enchanted", "https://www.enchantedindoorplayground.com/partyfaq"],
  acac: ["ACAC", "https://acac.com/?p=3762"],
  desert: ["Desert Bloom", "https://www.desertbloomplaycafe.com/memberships"],
  kidtopia: ["KidTopia (Wanderlog)", "https://wanderlog.com/place/details/4977698/kidtopia-indoor-play-center"],
  roller: ["ROLLER 세션 패스", "https://mysupport.roller.software/docs/create-your-session-pass-products"],
  semnox: ["Blooloop (Semnox)", "https://blooloop.com/technology/news/semnox-provides-cashless-debit-card-system-3-mario-land-fecs-thailand/"],
  hb: ["Colorado HB25-1090", "https://leg.colorado.gov/bills/HB25-1090"],
  clark: ["Clark Hill 해설", "https://www.clarkhill.com/news-events/news/what-is-colorados-junk-fee-ban-compliance-checklist-for-hotels-restaurants-hospitality-businesses-hb-25-1090/"],
};

const pres = L.makePres({
  eyebrow: "ticketing",
  footer: "Arte Kids Park USA · Denver SouthGlenn · 권종 운영 기획안 Alt A·B·C · 2026-12-11",
  title: "Arte Kids Park USA 권종 운영 기획안 Alt A·B·C",
});

// ---------- timeline helper ----------
function timeline(s, { x, y, w, h0 = 10, h1 = 20, rowH = 0.42, labW = 1.9, rows, axis = true }) {
  const gx = x + labW, gw = w - labW, pxh = gw / (h1 - h0);
  if (axis) {
    for (let hr = h0; hr <= h1; hr += 2) {
      t(s, `${hr}시`, { x: gx + (hr - h0) * pxh - 0.3, y, w: 0.6, h: 0.25, fontSize: MIN, color: K.mute, align: "center" });
    }
  }
  const top = y + (axis ? 0.32 : 0);
  // light grid columns
  for (let hr = h0; hr <= h1; hr += 1) {
    s.addShape("rect", { x: gx + (hr - h0) * pxh, y: top, w: 0.01, h: rows.length * rowH, fill: { color: "E6E6E6" }, line: { type: "none" } });
  }
  rows.forEach((r, i) => {
    const ry = top + i * rowH;
    t(s, r.label, { x, y: ry, w: labW - 0.1, h: rowH, fontSize: 12, bold: true, valign: "middle" });
    r.bars.forEach((b) => {
      const bx = gx + (b.s - h0) * pxh, bw = (b.e - b.s) * pxh;
      const dark = [K.c1, K.c3, K.c4].includes(b.c);
      s.addText(b.t || "", { shape: "rect", x: bx + 0.02, y: ry + 0.07, w: bw - 0.04, h: rowH - 0.14, fill: { color: b.c }, line: { type: "none" }, fontFace: FONT, fontSize: MIN, bold: true, color: dark ? K.white : K.ink, align: "center", valign: "middle", margin: 0 });
    });
  });
  return top + rows.length * rowH;
}

// ===== 1. Cover =====
{
  const s = L.slide(pres, "COVER", "표지");
  s.addText("권종 운영 기획안 — Alt A · B · C", { placeholder: "title", align: "left" });
  s.addText("2시간권 · 종일권 · 혼합 운영 비교  |  전제: 손목밴드 미사용 · Operation(2026.12.11) 운영 기준 반영", { placeholder: "body", align: "left" });
  t(s, "Arte Kids Park USA · Denver SouthGlenn  |  2026-12-11  |  검토용 초안", { x: MX, y: 6.7, w: CW, h: 0.35, fontSize: 13, color: K.mute });
}

// ===== 2. Summary =====
{
  const s = L.content(pres, "요약", "결론 — 1순위 C-2, 2순위 A-1",
    "피크(주말·방학·연휴)는 2시간 고정 세션으로 통제하고, 학기 중 평일은 시간 무제한으로 운영. 밴드 없이 운영할 수 있는 조합");
  const cw = (CW - 0.4) / 3, y = 2.3, h = 2.85;
  const cards = [
    ["Alt A", "2시간권 (시간제)", "검토", "line", "회전율과 세션당 인원 관리가 가장 쉬움. 밴드 없이 하려면 고정 세션(A-1)이 전제. 경쟁사 종일권과 같은 가격대라 가치 비교에서 불리"],
    ["Alt B", "종일권", "검토", "line", "시간 확인·연장·초과 정산이 모두 없음. 대형 액티브 경쟁사 5곳 중 4곳이 종일권. 615명 상한에서 주말 회전율이 떨어지는 게 리스크"],
    ["Alt C", "혼합 운영", "권고", "info", "C-2: 피크는 2시간 세션, 학기 중 평일은 시간 무제한, 단일가. Operation의 시즌별 운영시간과 바로 맞물림. 퇴장 키오스크 불필요"],
  ];
  cards.forEach((c, i) => {
    const x = MX + i * (cw + 0.2);
    card(s, x, y, cw, h, false);
    t(s, c[0], { x: x + 0.25, y: y + 0.22, w: 1.5, h: 0.3, fontSize: 13, bold: true, color: K.c1 });
    tag(s, c[2], x + cw - 0.95, y + 0.22, c[3], 0.7);
    t(s, c[1], { x: x + 0.25, y: y + 0.58, w: cw - 0.5, h: 0.45, fontSize: 20, bold: true });
    t(s, c[4], { x: x + 0.25, y: y + 1.15, w: cw - 0.5, h: 1.6, fontSize: 14, color: K.sub, lineSpacingMultiple: 1.2 });
  });
  card(s, MX, 5.35, CW, 1.0, true);
  tag(s, "리스크", MX + 0.25, 5.5, "danger", 0.8);
  t(s, "퇴장 때 쓴 시간만큼 정산하는 미국 사례는 소규모 시설(Space Club, 데스크 정산)뿐이고 퇴장 정산 키오스크는 찾지 못함. 520–560명 규모의 후불 정산(A-2)은 게이트·결제 단말·출구 인력이 들고, 콜로라도 가격표시법(HB25-1090) 검토 필요",
    { x: MX + 1.25, y: 5.47, w: CW - 1.5, h: 0.8, fontSize: 13, color: K.sub, lineSpacingMultiple: 1.15 });
  source(s, [OPS("p.3·5·7"), SHEET, U.spaceclub, U.lavaPol, U.uaFaq, U.hb], 6.45);
}

// ===== 3. Premise (Operation PDF) =====
{
  const s = L.content(pres, "요약", "전제 — Operation(12/11) 운영 기준",
    "권종 설계에 쓰는 숫자는 Operation 자료 값을 그대로 씀. 세션 정원과 일 입장 상한은 이 값에서 계산");
  const kw = (CW - 0.6) / 4, y = 2.3;
  kpi(s, MX, y, kw, "운영시간 (주말·방학·연휴)", "10–20", "시", "학기 중 화–목 12–20시 Trial · 월·금 10–20시");
  kpi(s, MX + (kw + 0.2), y, kw, "쾌적 운영 인원", "520–560", "명", "최대 615명 · 피크 허용 660명");
  kpi(s, MX + 2 * (kw + 0.2), y, kw, "정가", "$30 / $15", "", "Child / Adult");
  kpi(s, MX + 3 * (kw + 0.2), y, kw, "목표 실구매가", "$24–27", "", "Child · 사전예매·패키지 할인 반영");
  label(s, "권종 설계에 주는 의미", MX, 3.95);
  const rows = [
    ["Operation 값", "권종 설계에 쓰는 방법"],
    ["수요 집중: 주말·방학·연휴 (제주 주말/평일 4.9배)", "피크 일자만 세션·예약으로 통제하고, 비피크는 단순하게 운영 → Alt C-2의 근거"],
    ["학기 중 화–목 12–20시 Trial", "비피크 평일은 시간 제한 없이 팔아도 정원 615명에 닿을 가능성이 낮음 (추론)"],
    ["쾌적 인원 520–560명", "고정 세션 1회 정원으로 사용 → 주말 4세션이면 일 입장 2,080–2,240명 (계산)"],
    ["정가 $30 + 할인 10–20% → $24–27", "기존 계획 '2시간권 $24–30'과 같은 범위. 권종이 2시간이든 종일이든 정가 구조는 유지"],
  ];
  table(s, rows, { x: MX, y: 4.3, w: CW, colW: [4.6, CW - 4.6], fontSize: 12 });
  source(s, [OPS("p.3 Operating Calendar · p.5 Ticket Pricing · p.7 Capacity")], 6.55, "자료");
}

// ===== Divider: 시장 근거 =====
{
  const s = L.slide(pres, "DIVIDER", "시장 근거");
  s.addText("Market Evidence", { placeholder: "title" });
  s.addText("권종 구조 · 시간 관리 · 퇴장 처리", { placeholder: "body" });
}

// ===== 4. Ticket formats =====
{
  const s = L.content(pres, "시장 근거", "콜로라도 놀이시설 22곳 — 오전·오후권 0곳",
    "시간제 36.4% · 종일제 31.8% · 혼합 18.2% · 종량제 9.1% · 미확인 4.5%. 오전·오후권은 다른 주 소형 시설에만 있음");
  s.addChart(pres.charts.BAR, [{ name: "시설 수", labels: ["시간제 36.4%", "종일제 31.8%", "혼합 18.2%", "종량제 9.1%", "미확인 4.5%", "오전·오후권 0%"], values: [8, 7, 4, 2, 1, 0] }], {
    x: MX, y: 2.25, w: 5.6, h: 3.4, barDir: "bar", chartColors: [K.c1], invertedColors: [K.c1],
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 13, dataLabelColor: K.ink, dataLabelFontFace: "+mn-lt",
    catAxisLabelFontSize: 13, catAxisLabelColor: K.ink, catAxisLabelFontFace: "+mn-lt", catAxisOrientation: "maxMin",
    valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 60,
    showTitle: true, title: "기본 권종 형태별 시설 수", titleFontSize: 13, titleColor: K.ink, titleFontFace: "+mn-lt",
  });
  const x2 = MX + 6.0, w2 = CW - 6.0;
  const rows = [
    ["형태", "시설"],
    ["시간제", "Kids Dig · Bloom Play Lab · tumble HAUS · Play Street · Sky Zone · Activate · Immersive Gamebox · Pikes Peak 어린이박물관"],
    ["종일제", "Urban Air · Kids Empire · The Sand Place · Spark the Senses · SweetPlay · Bounce Empire · WOW! 어린이박물관"],
    ["혼합", "Lava Island · Air City 360 · The Bounce Place (병행) · Kids Wonder (평일 무제한·주말 2시간)"],
    ["종량제", "Main Event · Malibu Jack's"],
    ["미확인", "Children's Museum of Denver"],
  ];
  table(s, rows, { x: x2, y: 2.3, w: w2, colW: [1.0, w2 - 1.0], fontSize: 12 });
  card(s, x2, 5.05, w2, 0.95, true);
  t(s, [{ text: "시간대 상품은 권종이 아니라 할인 창·이벤트로 운영  ", options: { bold: true } }, { text: "토들러 타임(Sky Zone Little Leapers) · 늦은 오후 할인(Kids Wonder 16–17시 50%) · 야간 GLOW(Sky Zone 금·토 20–22시 $33.99)", options: { color: K.sub } }],
    { x: x2 + 0.2, y: 5.15, w: w2 - 0.4, h: 0.8, fontSize: 12, lineSpacingMultiple: 1.15 });
  source(s, [SHEET, U.lava, U.aircity, U.skyFaq, U.sand, U.bloom, U.tumble, U.kidsdig, ["Kids Wonder", "https://www.kidswonder.net/"], ["WOW!", "https://wowchildrensmuseum.org/visit/hours-prices-directions.html"], ["The Bounce Place", "https://www.thebounceplace.com/"]], 6.45);
}

// ===== 5. Time tracking / exit =====
{
  const s = L.content(pres, "시장 근거", "시간 관리는 5가지 — 퇴장 정산 키오스크 사례는 없음",
    "밴드 없이 운영할 수 있는 방식은 '시간 무제한'·'고정 세션'·'데스크 체크아웃 정산'. 데스크 정산은 소규모 시설 사례만 확인");
  const rows = [
    ["방식", "시간 확인", "만료를 아는 방법", "퇴장 처리", "밴드 없이"],
    ["시간 무제한", "안 함", "해당 없음", "자유 퇴장. 출구 확인은 아동 안전용 (Chuck E. Cheese UV 도장)", "가능"],
    ["고정 세션", "직원, 전체 일괄", "종료 시각이 모두 같음 · 장내 방송", "세션 단위 일괄 퇴장 (Play Street 90분, Lattes and Littles 2시간)", "가능"],
    ["색깔 종이 밴드", "플로어 직원 육안", "직원이 알려 줌 (Flying Squirrel 'Court Monitors')", "정산 없음 · 직원 순찰", "불가"],
    ["스마트 밴드", "시스템", "10분 전 LED 노랑 + 보호자 문자", "문 RFID 리더가 이탈 감지 · 문자로 연장 결제 (Altitude 2024 시범)", "불가"],
    ["데스크 체크아웃 정산", "데스크 체크인·아웃 시각", "보호자가 관리 · 시간 제한 없음", "일행 전원 데스크 체크아웃 후 등록 카드 결제 · 2시간 $39, 이후 시간당 $15 (Space Club)", "가능"],
  ];
  table(s, rows, { x: MX, y: 2.2, w: CW, colW: [1.6, 1.7, 3.0, 4.9, CW - 11.2], fontSize: 12, rowH: 0.4 });
  const yy = 5.0, cw = (CW - 0.4) / 3;
  const notes = [
    ["시간 무제한", "Urban Air \"There are no time limits once admitted.\""],
    ["만료 시 퇴장 + 연장 선구매", "Lava Island \"…leave at the end of the purchased time, when the wristband expires. Additional time may be purchased as capacity allows.\""],
    ["초과요금 명시는 파티·대관만", "Play Street 파티 30분 연장 $50/$75 · Enchanted 15분당 $50 · ACAC 30분 $75"],
  ];
  notes.forEach((n, i) => {
    const x = MX + i * (cw + 0.2);
    card(s, x, yy, cw, 1.3, true);
    t(s, n[0], { x: x + 0.2, y: yy + 0.15, w: cw - 0.4, h: 0.3, fontSize: 13, bold: true });
    t(s, n[1], { x: x + 0.2, y: yy + 0.45, w: cw - 0.4, h: 0.8, fontSize: 12, color: K.sub, lineSpacingMultiple: 1.05 });
  });
  source(s, [U.cec, U.playstreet, U.spaceclub, U.lattes, U.squirrel, U.rfid, U.franch, U.uaFaq, U.lavaPol, U.enchanted, U.acac], 6.45);
}

// ===== Divider: Alt =====
{
  const s = L.slide(pres, "DIVIDER", "Alt A·B·C");
  s.addText("Alt A · B · C", { placeholder: "title" });
  s.addText("2시간권 · 종일권 · 혼합 운영", { placeholder: "body" });
}

// ===== 6. Comparison =====
{
  const s = L.content(pres, "Alt A·B·C", "Alt 비교 — 같은 항목으로 본 세 안",
    "가격은 Operation 정가 구조(Child $30, 실구매 $24–27)와 시장 근거에서 나온 범위. 확정안이 아님");
  const rows = [
    ["항목", "Alt A 2시간권", "Alt B 종일권", "Alt C 혼합 (C-2 기준)"],
    ["기본 권종", "2시간 고정 세션 (A-1)", "종일권", "피크 2시간 세션 · 비피크 평일 시간 무제한 · 단일가"],
    ["정가 / 실구매", "$30 / $24–27", "$30 / $24–27", "$30 / $24–27"],
    ["시간 관리", "세션 일괄 (직원·방송)", "불필요", "피크만 세션 일괄"],
    ["퇴장 처리", "세션 단위 일괄 퇴장", "자유 퇴장 · 출구 아동 확인(선택)", "피크 일괄 · 비피크 자유"],
    ["연장", "다음 세션 잔여석 연장권 $5–6", "해당 없음", "피크만 다음 세션 연장권"],
    ["퇴장 키오스크", "불필요 (A-2는 필요)", "불필요", "불필요"],
    ["일 입장 상한 (주말)", "2,080–2,240명 (4세션 × 520–560)", "체류 시간에 따라 변동 (다음 장)", "주말은 A와 같음"],
    ["미국 선례", "Play Street · Lattes and Littles", "Urban Air · Kids Empire", "Kids Wonder (평일 무제한·주말 2시간)"],
    ["주요 리스크", "종일권 경쟁사 대비 가치 열세 · 지각 고객 손해", "주말 과밀 · 회전율 저하", "평일 장시간 체류 · 주말 지각 고객 손해"],
  ];
  table(s, rows, { x: MX, y: 2.2, w: CW, colW: [2.1, 3.25, 3.0, CW - 8.35], fontSize: 13, rowH: 0.4 });
  source(s, [OPS("p.5·7"), SHEET, U.playstreet, U.lattes, U.uaAurora, U.kidsEmpire], 6.45);
}

// ===== 7. Alt A =====
{
  const s = L.content(pres, "Alt A·B·C", "Alt A · 2시간권 — 고정 세션(A-1)이 전제",
    "밴드가 없으면 개인별 입장 시각을 플로어에서 확인할 수 없음. 모두 같은 시각에 시작·종료하는 세션제로 운영");
  label(s, "권종 구성 (제안)", MX, 2.2);
  const rows = [
    ["권종", "가격", "근거"],
    ["2시간권 Child", "$30 정가 · 실구매 $24–27", "Sky Zone 120분 $26.99 · Kids Dig 2시간 $30"],
    ["Adult", "$15", "유료 보호자 시장 $0–12, 평균 $11.3"],
    ["다음 세션 연장", "$5–6", "시장 구간 차액 $4–6 (Kids Dig +$5 · Lava +$6)"],
    ["사전예매 · 오프피크", "10–20% 할인", "Operation 할인 구조"],
  ];
  table(s, rows, { x: MX, y: 2.55, w: 6.6, colW: [1.7, 2.3, 2.6], fontSize: 12 });
  // A-1 / A-2 cards
  const x2 = MX + 6.9, w2 = CW - 6.9;
  card(s, x2, 2.2, w2, 1.95, false);
  t(s, "A-1 고정 세션제", { x: x2 + 0.2, y: 2.35, w: 3, h: 0.3, fontSize: 15, bold: true });
  tag(s, "권장", x2 + w2 - 0.9, 2.35, "info", 0.7);
  t(s, "세션 시각 지정 QR 티켓 → 입구 스캔 → 종료 15·5분 전 방송·플로어 안내 → 세션 일괄 퇴장. 늦게 와도 종료 시각은 같음",
    { x: x2 + 0.2, y: 2.75, w: w2 - 0.4, h: 1.3, fontSize: 12.5, color: K.sub, lineSpacingMultiple: 1.15 });
  card(s, x2, 4.3, w2, 1.95, false);
  t(s, "A-2 자유 입장 + 퇴장 QR 정산", { x: x2 + 0.2, y: 4.45, w: 4, h: 0.3, fontSize: 15, bold: true });
  tag(s, "검토", x2 + w2 - 0.9, 4.45, "line", 0.7);
  t(s, "입장 시각 QR 기록 → 퇴장 때 재스캔해 30분 단위 초과 결제. 미국 선례는 소규모 데스크 정산뿐(Space Club). 퇴장 게이트·결제 단말·피크 출구 인력 필요. 티켓 시스템 지원 여부 미확인",
    { x: x2 + 0.2, y: 4.85, w: w2 - 0.4, h: 1.3, fontSize: 12.5, color: K.sub, lineSpacingMultiple: 1.15 });
  card(s, MX, 4.75, 6.6, 1.5, true);
  t(s, [{ text: "장점  ", options: { bold: true, color: K.ink } }, { text: "회전율 높음 · 세션 정원 관리 쉬움 · 파티 2시간 상품과 시간 단위가 같음", options: { color: K.sub } }],
    { x: MX + 0.2, y: 4.88, w: 6.2, h: 0.55, fontSize: 12.5 });
  t(s, [{ text: "리스크  ", options: { bold: true, color: K.c3 } }, { text: "2시간 $24–30이 Urban Air 종일 $29.99 · Lava 종일 $24와 같은 가격대 · 지각 고객 시간 손해 (KidTopia 후기)", options: { color: K.sub } }],
    { x: MX + 0.2, y: 5.45, w: 6.2, h: 0.75, fontSize: 12.5 });
  source(s, [SHEET, U.kidsdig, U.lava, U.uaAurora, U.kidtopia, OPS("p.5·15"), U.roller, U.spaceclub], 6.45);
}

// ===== 8. Alt A-1 timeline =====
{
  const s = L.content(pres, "Alt A·B·C", "A-1 세션 시각 — 매일 같은 시각, 평일은 첫 세션만 빠짐",
    "세션 2시간 + 퇴장·정리·입장 30분. Operation 운영시간에 맞추면 주말 4회 · 학기 중 화–목 3회. 세션 시각은 예시이며 미정");
  const end = timeline(s, {
    x: MX, y: 2.2, w: CW, rowH: 0.5, labW: 2.4,
    rows: [
      { label: "주말 · 방학 · 연휴", bars: [{ s: 10, e: 12, c: K.c1, t: "10:00–12:00" }, { s: 12.5, e: 14.5, c: K.c1, t: "12:30–14:30" }, { s: 15, e: 17, c: K.c1, t: "15:00–17:00" }, { s: 17.5, e: 19.5, c: K.c1, t: "17:30–19:30" }] },
      { label: "월 · 금 (학기 중)", bars: [{ s: 10, e: 12, c: K.c1, t: "10:00" }, { s: 12.5, e: 14.5, c: K.c1, t: "12:30" }, { s: 15, e: 17, c: K.c1, t: "15:00" }, { s: 17.5, e: 19.5, c: K.c1, t: "17:30" }] },
      { label: "화–목 (학기 중)", bars: [{ s: 12.5, e: 14.5, c: K.c7, t: "12:30" }, { s: 15, e: 17, c: K.c7, t: "15:00" }, { s: 17.5, e: 19.5, c: K.c7, t: "17:30" }] },
    ],
  });
  t(s, "빈 칸 = 세션 사이 30분(퇴장·정리·다음 입장) · 19:30–20:00 마감 정리 · 화–목 12:00 개장 후 첫 세션 12:30 (추론)", { x: MX, y: end + 0.08, w: CW, h: 0.3, fontSize: MIN, color: K.mute });
  // flow
  label(s, "세션 하루 흐름", MX, 4.35);
  const steps = [
    ["예매", "세션 시각 지정 QR (모바일·종이)"],
    ["입장", "입구 QR 스캔으로 세션 확인"],
    ["종료 알림", "15·5분 전 방송 + 플로어 직원"],
    ["퇴장", "세션 단위 일괄 · 출구 아동 확인(선택)"],
    ["연장", "다음 세션 잔여석 있을 때만 판매"],
  ];
  const sw = (CW - 0.8) / 5;
  steps.forEach((st, i) => {
    const x = MX + i * (sw + 0.2);
    card(s, x, 4.7, sw, 1.45, false);
    badge(s, i < 4 ? i + 1 : "+", x + 0.2, 4.85);
    t(s, st[0], { x: x + 0.65, y: 4.87, w: sw - 0.8, h: 0.3, fontSize: 14, bold: true });
    t(s, st[1], { x: x + 0.2, y: 5.3, w: sw - 0.4, h: 0.8, fontSize: 12, color: K.sub, lineSpacingMultiple: 1.1 });
  });
  source(s, [OPS("p.3·4"), U.playstreet, U.lattes, U.roller], 6.45);
}

// ===== 9. Alt B =====
{
  const s = L.content(pres, "Alt A·B·C", "Alt B · 종일권 — 운영은 가장 단순, 상한은 체류 시간이 결정",
    "한 번 입장하면 마감까지. 시간 확인·연장·초과 정산이 없음. 대신 615명 상한 안에서 하루에 받을 수 있는 인원이 평균 체류 시간에 묶임");
  s.addChart(pres.charts.BAR, [{ name: "일 입장 상한(명)", labels: ["A-1 4세션", "B 체류 2시간", "B 체류 3시간", "B 체류 4시간"], values: [2240, 3075, 2050, 1538] }], {
    x: MX, y: 2.2, w: 6.3, h: 3.6, barDir: "col", chartColors: [K.c1, K.c7, K.c7, K.c7],
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 12, dataLabelColor: K.ink, dataLabelFontFace: "+mn-lt", dataLabelFormatCode: "#,##0",
    catAxisLabelFontSize: 12, catAxisLabelColor: K.ink, catAxisLabelFontFace: "+mn-lt",
    valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 70,
    showTitle: true, title: "주말 일 입장 상한 — 단순 계산", titleFontSize: 13, titleColor: K.ink, titleFontFace: "+mn-lt",
  });
  t(s, "A-1 = 560명 × 4세션. B = 615명 × 10시간 ÷ 평균 체류 시간. 입장이 특정 시간대에 몰리는 효과는 빼서 실제 상한은 더 낮음 (추론)", { x: MX, y: 5.85, w: 6.3, h: 0.5, fontSize: MIN, color: K.mute });
  const x2 = MX + 6.6, w2 = CW - 6.6;
  const rows = [
    ["단계", "운영"],
    ["예매", "주말은 입장 시간대 지정 예매로 동시 입장 분산 (Bounce Empire 방식)"],
    ["입장", "QR 스캔. 시간 기록 불필요"],
    ["재입장", "결정 필요 — Kids Empire 식사용 재입장 허용 · Urban Air 당일 재입장 불가"],
    ["퇴장", "자유 퇴장. 출구 아동 확인은 안전 목적 (Chuck E. Cheese Kid Check)"],
  ];
  table(s, rows, { x: x2, y: 2.25, w: w2, colW: [1.0, w2 - 1.0], fontSize: 12 });
  card(s, x2, 4.75, w2, 1.5, true);
  tag(s, "모름", x2 + 0.2, 4.9, "line", 0.7);
  t(s, "미디어아트 존의 평균 체류 시간과 시간대별 입장 분포 데이터가 없음. 제주·별내 실측 체류 시간이 있으면 위 계산을 바로 바꿀 수 있음",
    { x: x2 + 1.05, y: 4.88, w: w2 - 1.25, h: 1.3, fontSize: 12.5, color: K.sub, lineSpacingMultiple: 1.15 });
  source(s, [OPS("p.7 Capacity"), U.kidsEmpire, U.uaFaq, U.cec, SHEET], 6.45);
}

// ===== 10. Alt C =====
{
  const s = L.content(pres, "Alt A·B·C", "Alt C · 혼합 — C-2를 Operation 시즌 캘린더에 그대로 얹음",
    "운영시간을 늘리는 날(주말·방학·연휴)은 세션, 단축 운영하는 학기 중 평일은 시간 무제한. 가격은 하나");
  const cw = (CW - 0.3) / 2;
  // C-2
  card(s, MX, 2.2, cw, 3.95, false);
  t(s, "C-2 피크 세션 · 비피크 무제한", { x: MX + 0.25, y: 2.38, w: cw - 1.4, h: 0.35, fontSize: 16, bold: true });
  tag(s, "권고", MX + cw - 0.95, 2.38, "info", 0.7);
  const rows = [
    ["구분", "운영일 (Operation 기준)", "권종 운영"],
    ["피크", "주말 · 여름/겨울/봄방학 · 연휴 (10–20시)", "2시간 고정 세션 4회 · 일괄 퇴장"],
    ["비피크", "학기 중 월–금 (화–목 12–20시 Trial)", "시간 무제한 · 자유 퇴장"],
    ["가격", "단일가 정가 $30 · 실구매 $24–27", "피크 다음 세션 연장 $5–6"],
  ];
  table(s, rows, { x: MX + 0.25, y: 2.9, w: cw - 0.5, colW: [0.85, 2.6, cw - 0.5 - 3.45], fontSize: 12 });
  t(s, "선례: Kids Wonder '평일 무제한 · 주말 2시간' · Sky Zone 멤버십 '평일 무제한 · 주말 2시간'. Kids Wonder 공식 도메인은 현재 접속 불가(시트 값)",
    { x: MX + 0.25, y: 5.2, w: cw - 0.5, h: 0.85, fontSize: 12, color: K.sub, lineSpacingMultiple: 1.1 });
  // C-1
  const x2 = MX + cw + 0.3;
  card(s, x2, 2.2, cw, 3.95, false);
  t(s, "C-1 2시간권 + 종일권 병행", { x: x2 + 0.25, y: 2.38, w: cw - 1.4, h: 0.35, fontSize: 16, bold: true });
  tag(s, "검토", x2 + cw - 0.95, 2.38, "line", 0.7);
  t(s, [
    { text: "같은 날 두 권종을 판매. 종일 = 2시간 × 1.2–1.33", options: { bullet: true, breakLine: true } },
    { text: "Lava Island 1h $18 / 종일 $24 (1.33배) · Air City 90분 $20.99 / Unlimited $24.99 (1.19배)", options: { bullet: true, breakLine: true } },
    { text: "2시간권 고객만 출구 QR 스캔, 초과 시 종일권 차액으로 업그레이드 (제안)", options: { bullet: true, breakLine: true } },
    { text: "약점: 플로어에서 두 권종 고객이 섞여 밴드 없이 구분 불가. 퇴장 스캔 장비·인력이 A-2만큼 필요", options: { bullet: true, color: K.c3 } },
  ], { x: x2 + 0.25, y: 2.9, w: cw - 0.5, h: 3.1, fontSize: 13, color: K.sub, paraSpaceAfter: 8 });
  source(s, [OPS("p.3·4"), SHEET, U.lava, U.aircity, U.skyFaq], 6.45);
}

// ===== 11. Pricing by Alt =====
{
  const s = L.content(pres, "Alt A·B·C", "권종 구성 — Operation 가격 구조를 Alt별로 적용",
    "정가·할인·멤버십 값은 Operation 자료 그대로. Alt에 따라 달라지는 것은 '이용 조건'");
  const rows = [
    ["권종", "가격 (Operation)", "Alt A 2시간권", "Alt B 종일권", "Alt C-2 혼합"],
    ["일반 Child / Adult", "$30 / $15", "2시간 세션", "마감까지", "피크 2시간 세션 · 비피크 무제한"],
    ["사전예매 · 오프피크", "10–20% 할인", "세션별 동적가 가능", "요일·시간대 할인", "비피크 할인 = 평일 무제한가"],
    ["가족 · 패키지", "10–15% 할인", "동일", "동일", "동일"],
    ["평일 · 오프피크", "$19.2–24", "평일 세션", "평일 종일", "학기 중 평일 무제한"],
    ["월 멤버십", "$60–70", "방문당 2시간", "방문당 무제한", "평일 무제한 · 주말 세션 예약"],
    ["연 멤버십", "$599", "방문당 2시간", "방문당 무제한", "평일 무제한 · 주말 세션 예약"],
    ["회차권 10회", "$192–240", "세션 10회", "10일", "10회 (피크는 세션 예약)"],
    ["연장", "—", "다음 세션 $5–6", "없음", "피크만 다음 세션 $5–6"],
  ];
  table(s, rows, { x: MX, y: 2.2, w: CW, colW: [2.2, 1.9, 2.35, 2.2, CW - 8.65], fontSize: 13, rowH: 0.4 });
  t(s, "멤버십 '평일 무제한 · 주말 2시간' 조건은 Sky Zone 멤버십 선례. Operation의 연 $599는 연 20–25회 방문 기준 재무 모델값", { x: MX, y: 6.0, w: CW, h: 0.35, fontSize: 12, color: K.mute });
  source(s, [OPS("p.5·6·16"), U.skyFaq, SHEET], 6.45);
}

// ===== 12. Add-on revenue =====
{
  const s = L.content(pres, "Alt A·B·C", "부가 매출 — 어느 안이든 공통, 체류가 길면 F&B 비중이 커짐",
    "Operation의 Ancillary 5종에 시장 관행을 더함. Alt에 따라 달라지는 것만 표시");
  const rows = [
    ["항목", "시장 관행 / Operation", "Alt별 차이"],
    ["그립 양말", "필수 착용 $3.50–4.99 · 제주 양말 구매 전환율 약 27.7%", "공통. 필수 품목이면 총액 표시 대상인지 법무 확인 (HB25-1090)"],
    ["F&B", "대형 시설은 외부 음식 금지 + 자체 카페", "B · C-2 비피크는 체류가 길어 비중 커짐 · 재입장 정책과 연동"],
    ["소비형 (가챠 · 문방구)", "Operation Ancillary 01–02", "공통 · 퇴장 동선에 배치"],
    ["체험형 (네일 · 페이스 페인팅 · 클래스)", "Operation Ancillary 03–05", "A 세션은 2시간 안에 체험 시간이 들어가야 함 · B는 제약 적음"],
    ["보호자", "아동당 1–2명 무료 ~ $3–14.99", "Operation 성인 $15 · B는 체류가 길어 유료 근거가 더 분명"],
    ["시간 연장", "Sky Zone · Lava 현장 추가 구매", "A · C-2 다음 세션 연장권 · B 없음"],
    ["온라인 수수료", "Urban Air 주문당 $1.99", "공통 · 총액 표시 대상 (HB25-1090)"],
  ];
  table(s, rows, { x: MX, y: 2.2, w: CW, colW: [3.0, 4.4, CW - 7.4], fontSize: 13, rowH: 0.48 });
  source(s, [OPS("p.13 Ancillary Revenue"), U.uaAurora, U.lavaPol, U.skyFaq, U.kidsEmpire, U.hb, U.clark], 6.45);
}

// ===== 13. Party link =====
{
  const s = L.content(pres, "Alt A·B·C", "파티룸과의 연결 — 파티 2시간 상품은 Alt A 세션과 같은 단위",
    "파티룸 운영안 v1.3(별도 덱)에 반영. 파티 게스트의 플레이 시간이 일반 세션 경계를 넘는 것이 핵심 쟁점");
  const cw = (CW - 0.4) / 3;
  const cs = [
    ["Alt A · C-2 피크", "세션과 겹침 관리", "방 30분 간격 시작이라 파티 플레이 60분이 세션 경계(정리 30분)에 걸림 → 파티 게스트는 별도 입장으로 보고, 세션 정원에서 파티 몫(최대 25명)을 미리 차감 (계산)"],
    ["Alt B · C-2 비피크", "파티 후 계속 놀기", "방 120분이 끝나도 게스트는 마감까지 플레이. Urban Air 파티는 2시간 예약 + 종일 플레이를 포함 — 상위 패키지 가치로 쓸 수 있음"],
    ["공통", "밴드 없이 파티 게스트 구분", "v1.2 집기 목록의 '파티 손목밴드'를 이름 스티커(생일자 이름 · 방 번호)로 바꾸는 안 — 결정 필요"],
  ];
  cs.forEach((c, i) => {
    const x = MX + i * (cw + 0.2);
    card(s, x, 2.25, cw, 2.9, false);
    t(s, c[0], { x: x + 0.25, y: 2.42, w: cw - 0.5, h: 0.3, fontSize: 13, bold: true, color: K.c1 });
    t(s, c[1], { x: x + 0.25, y: 2.78, w: cw - 0.5, h: 0.4, fontSize: 18, bold: true });
    t(s, c[2], { x: x + 0.25, y: 3.35, w: cw - 0.5, h: 1.7, fontSize: 14, color: K.sub, lineSpacingMultiple: 1.2 });
  });
  source(s, [OPS("p.9·10"), "내부: 파티룸 운영안 v1.2 (2026-11-26)", ["Urban Air 파티", "https://www.urbanair.com/new-jersey-parsippany/kids-birthday-parties/"]], 6.45);
}

// ===== 14. Decisions =====
{
  const s = L.content(pres, "결정", "결정 필요 · 다음 단계",
    "Operation으로 세션 정원(520–560명)은 정해짐. 남은 것은 운영 정책과 시스템 확인");
  const rows = [
    ["항목", "제안", "상태"],
    ["권종 구조", "C-2 (피크 세션 · 비피크 무제한) 1순위, A-1 2순위", ""],
    ["세션 시각", "10:00 · 12:30 · 15:00 · 17:30 (화–목은 12:30부터)", ""],
    ["재입장 · 외부 음식", "B · C-2 비피크 F&B 정책과 함께 결정", ""],
    ["출구 아동 확인", "스탬프 · 스티커 · QR 중 선택", ""],
    ["티켓 시스템 기능", "세션 판매 · 잔여석 연장 판매 · 시간대 지정 예약 (ROLLER 등)", ""],
    ["경쟁시설 현장 확인", "Lava Island · Kids Dig · Sky Zone CO의 만료 안내·연장 결제 위치", ""],
    ["법무 검토", "HB25-1090: 필수 양말 · 온라인 수수료 · 연장요금 표시", ""],
    ["체류 시간 데이터", "제주 · 별내 실측 → Alt B 상한 재계산", ""],
  ];
  table(s, rows, { x: MX, y: 2.2, w: CW, colW: [2.6, 7.6, CW - 10.2], fontSize: 12, rowH: 0.42 });
  const st = [["결정 필요", K.c5], ["결정 필요", K.c5], ["결정 필요", K.c5], ["결정 필요", K.c5], ["확인 필요", K.c1], ["확인 필요", K.c1], ["확인 필요", K.c1], ["확인 필요", K.c1]];
  st.forEach((v, i) => status(s, v[0], MX + 10.35, 2.2 + 0.42 * (i + 1) + 0.06, v[1]));
  source(s, [OPS("p.3·7"), U.roller, U.hb], 6.45);
}

// ===== 15. Limits & Sources =====
{
  const s = L.content(pres, "출처", "한계 · 출처",
    "가격 범위 · 세션 시각 · 운영 흐름은 아래 근거로 만든 제안. 수요 데이터 없이 작성");
  t(s, [
    { text: "모름: Lava Island가 밴드 만료를 어떻게 알리는지 공식 페이지에 없음. Desert Bloom · Kids Dig 연장 결제 시점도 없음", options: { bullet: true, breakLine: true } },
    { text: "모름: 퇴장 스캔 초과 계산 · 종료 전 문자를 미국 티켓 시스템이 지원하는지. ROLLER는 세션 판매 · 정원 관리까지만 확인", options: { bullet: true, breakLine: true } },
    { text: "모름: 미국 부모의 2시간권 vs 종일권 가치 인식, 후불 정산 수용도 → 설문 · FGI 필요", options: { bullet: true, breakLine: true } },
    { text: "Lava Island 가격이 시트(1h $16 / 종일 $22)보다 오름(1h $18 / 종일 $24). Kids Wonder 도메인 접속 불가", options: { bullet: true } },
  ], { x: MX, y: 2.15, w: CW, h: 1.6, fontSize: 12.5, color: K.sub, paraSpaceAfter: 4 });
  const groups = [
    ["내부", [OPS("p.3–16 (첨부 PDF)"), SHEET]],
    ["콜로라도 시설", [U.kidsdig, U.lava, U.lavaPol, U.uaAurora, U.uaFaq, U.skyArvada, U.aircity, U.sand, U.spark, U.bloom, U.tumble, U.mainevent, U.meow]],
    ["전국 체인 · 기타", [U.skyFaq, U.kidsEmpire, U.cec, U.cecArc, U.kidsAve, U.enchanted, U.acac, U.desert, U.lattes, U.playstreet, U.kidtopia, U.squirrel]],
    ["기술 · 법규", [U.rfid, U.franch, U.roller, U.semnox, U.hb, U.clark]],
  ];
  let y = 3.85;
  groups.forEach((g) => {
    const runs = [];
    g[1].forEach((it, i) => {
      if (i) runs.push({ text: " · ", options: { color: K.mute } });
      if (Array.isArray(it)) runs.push({ text: it[0], options: { color: K.c1, hyperlink: { url: it[1] } } });
      else runs.push({ text: it, options: { color: K.sub } });
    });
    t(s, g[0], { x: MX, y, w: 1.8, h: 0.6, fontSize: 12, bold: true });
    t(s, runs, { x: MX + 1.9, y, w: CW - 1.9, h: 0.65, fontSize: 11 });
    y += 0.68;
  });
}

(async () => {
  const out = process.argv[2] || "akp-ticketing-alt.pptx";
  await pres.writeFile({ fileName: out });
  await applyTheme(out, L.THEME);
  console.log("wrote", out);
})();

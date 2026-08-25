---
version: alpha
name: Money Swagger Remix — Frame (video / frame layer)
description: >
  머니스웨거(Money Swagger) 레퍼런스에서 추출한 커스텀 스타일. cobalt-grid 프리셋의 뼈대
  (영구 모눈 그리드, 헤어라인 규율, 화면당 1요소)를 유지하되 색·타이포·세계관을 재정의했다.
  두 개의 세계를 오간다 — 본체인 "차콜 그리드 세계"(설명·정의·데이터)와 서브월드인
  "크림 종이 세계"(인물·기록·통찰). 강조색은 골드(돈·가치·자막)와 레드(챕터·경고) 단 둘.
  Composition, frame scale, aspect-ratio behavior는 프레임 기준. Motion은 스코프 밖.
unit: the frame — 1920×1080 primary
principle: atoms are sacred · composition is free · numbers come from the script

colors:
  charcoal: "#161616"        # 본체 세계의 바닥. 완전한 검정이 아니라 따뜻한 차콜
  charcoal-2: "#1B1A18"      # 차콜 위 미묘한 비네트/보조면
  chalk: "#F0EDE6"           # 차콜 위 기본 잉크 (오프화이트)
  chalk-faint: "rgba(240,237,230,0.16)"  # 흐린 구분선
  grid: "rgba(240,237,230,0.07)"         # 영구 모눈 그리드 (차콜 위)
  gold: "#F2C94C"            # 자막 · 돈/가치/시간 강조. 희소하게
  red: "#C1272D"             # 챕터 액센트(작은 사각/밑줄) · 경고. 극도로 희소하게
  paper: "#EDE6D8"           # 크림 종이 세계의 바닥
  paper-2: "#E0D6C2"         # 종이 가장자리/그림자면
  ink: "#1A1817"             # 종이 위 잉크
  ink-soft: "#6B655B"        # 종이 위 보조 텍스트

typography:
  # — reading ramp (차콜 세계: Noto Sans KR) —
  body:        { fontFamily: "Noto Sans KR", cqw: 1.5, weight: 400, lineHeight: 1.6, color: "chalk" }
  label:       { fontFamily: "Noto Sans KR", cqw: 0.9, weight: 500, tracking: "0.14em", color: "chalk-faint" }
  kicker:      { fontFamily: "Noto Sans KR", cqw: 1.0, weight: 700, tracking: "0.2em", color: "red" }
  # — display ramp (차콜 세계: 고딕 볼드. 크기가 위계, 굵기는 700 고정) —
  chapter-head:{ fontFamily: "Noto Sans KR", cqw: 4.5, weight: 700, lineHeight: 1.2, color: "chalk" }  # v1.1: 2.4→4.5 (실제 제작 피드백 "너무 작아")
  headline:    { fontFamily: "Noto Sans KR", cqw: 4.2, weight: 700, lineHeight: 1.25, color: "chalk" }
  display:     { fontFamily: "Noto Sans KR", cqw: 6.5, weight: 700, lineHeight: 1.15, color: "chalk" }
  vbig-word:   { fontFamily: "Noto Sans KR", cqw: 10.0, weight: 800, lineHeight: 1.0, color: "chalk" }
  # — paper ramp (종이 세계: 명조. 공식 기록의 목소리) —
  paper-display:{ fontFamily: "Noto Serif KR", cqw: 7.0, weight: 700, lineHeight: 1.15, color: "ink" }
  paper-caption:{ fontFamily: "Noto Sans KR", cqw: 0.95, weight: 400, tracking: "0.12em", color: "ink-soft" }
  # — caption (자막: 두 세계 공통) —
  caption:     { fontFamily: "Noto Sans KR", cqw: 2.1, weight: 500, color: "gold", stroke: "rgba(0,0,0,0.85)" }

spacing:
  edge: "4cqw"
  pad-top: "6cqw"
  pad-bottom: "9cqw"    # 자막 keep-out 포함
  gap-md: "2cqw"

components:
  graph-grid:
    backgroundImage: "linear-gradient 모눈, ~4.5cqw 셀, {colors.grid} 1px 선"
    placement: "차콜 세계의 모든 프레임 바닥"
    description: "영구 모눈 그리드. 차콜 세계의 캔버스 톤 — 끄지 않는다. 종이 세계에는 없다."
  chapter-mark:
    layout: "좌상단 {spacing.edge} 지점: {colors.red} 사각형(0.6cqw) 또는 2.4cqw 폭 밑줄 + {typography.chapter-head}"
    description: "새 챕터/개념 선언의 표식. 머니스웨거 문법: 헤더는 항상 좌상단, 레드 액센트 동반."
  icon-stage:
    layout: "화면 중앙(또는 중앙에서 약간 위), 단 하나의 플랫 벡터 아이콘, 12–22cqw 크기"
    style: "면 채움 최소, {colors.chalk} 1.5–2px 윤곽선 위주. 의미상 필요할 때만 {colors.gold}/{colors.red} 면"
    description: "차콜 세계의 본체 화법 — 말의 비유를 아이콘 하나로. 화면당 1개."
  paper-sheet:
    backgroundColor: "{colors.paper}"
    texture: "미묘한 종이 그레인 + 가장자리 {colors.paper-2} 비네트"
    description: "크림 종이 세계 전체화면 그라운드. 인물·기록·공식 문서·통찰의 레지스터."
  breathing-frame:
    layout: "그리드 + 자막만. 다른 요소 0"
    description: "숨 쉬는 화면. 말이 이어지는 동안 비워두는 것 자체가 스타일."

motion-notes:  # frame.md는 컴포지션 스펙이지만, 이 스타일의 움직임 성질을 기록해둔다
  enter: "요소는 스르륵 떠오른다 — opacity 0→1 + 미세한 scale(0.96→1) 또는 y(+2cqw→0), power2.out, 18–24프레임"
  emphasis: "대형 타이포는 등장 후 정지. 흔들거나 회전하지 않는다"
  sequence: "나열은 하나씩 차례로, 요소당 8–12프레임 간격"
  camera: "긴 프레임은 아주 느린 push-in(scale 1→1.03, 전체 지속)"
  cut: "세계 전환(차콜↔종이)은 하드컷. 장식 트랜지션 없음"
---

# Money Swagger Remix — Frame

## Overview

이 스타일은 **다큐 내레이션용 페이스리스 그래픽**이다. 두 세계를 오간다:

1. **차콜 그리드 세계 (본체, 화면의 60% 이상)** — #161616 차콜 위에 희미한 모눈 그리드.
   그 위에 화면당 **딱 하나의 요소**: 플랫 벡터 아이콘, 대형 고딕 타이포, 또는 챕터 헤더.
   아무것도 없이 그리드+자막만 있는 "숨 쉬는 화면"이 자주 나온다 — 비움이 스타일이다.
2. **크림 종이 세계 (서브월드)** — 발화가 '기록·인물·공식 문서·통찰'의 레지스터로 바뀔 때만
   전체 화면이 크림 종이로 하드컷 전환된다. 여기서는 명조(Noto Serif KR) 대형 타이포와
   종이 오브젝트(문서, 봉투, 메모)가 화법이다.

**색 규율이 정체성이다.** 차콜+초크 2색이 기본. 골드는 자막과 '가치' 강조에만,
레드는 챕터 표식과 경고에만. 그 외의 색은 존재하지 않는다.

## Frame Craft Bar

- **Squint** — 한 요소가 이웃의 3–6배 크기로 지배한다. 위계는 크기다 (굵기는 700 고정).
- **Silence** — 모든 프레임이 55–75% 비어 있다. 이 스타일에 dense 프레임은 없다.
- **Restraint** — 화면당 요소 1개(+자막). 나열도 최대 4개까지 순차 등장 후 정리.
- **Reference** — 머니스웨거 경제 다큐. 실패는 "알록달록한 인포그래픽 대시보드"처럼 보이는 것.

- **Primary:** 1920×1080. display는 `cqw` 단위 (`px ÷ 1920 × 100`).
- **Safe area:** edge 4cqw. 하단 9cqw는 자막 keep-out.

**The container law.** 모든 프레임 그라운드는 `container-type: size` + (차콜 세계일 때)
모눈 `background-image`를 가진다. 단위는 `cqw`/`cqh`만.

## Frame Treatments

> 그리드는 차콜 프레임마다 존재한다. 종이 프레임에는 그리드가 없다.

### 1 · Chapter Opener (챕터 선언 · 좌상단)
**Ground** charcoal + grid. **Focal** 좌상단 chapter-mark(레드 사각 + chapter-head 고딕 볼드).
나머지는 비움. **Silence** ~75%. 발동조건: 화자가 새 주제를 선언할 때.

### 2 · Definition Card (정의 · 중앙)
**Ground** charcoal + grid. **Focal** 중앙 `display`~`vbig-word` 타이포 — "단어 = 뜻" 구조.
등호나 보조어는 chalk-faint. **Silence** ~60%. 발동조건: 화자가 개념을 정의하는 순간.

### 3 · Icon Stage (비유/예시 · 중앙)
**Ground** charcoal + grid. **Focal** icon-stage 아이콘 1개 + 그 아래 label.
나열이면 아이콘이 하나씩 차례로 등장(최대 4개, 가로 배열). **Silence** ~65%.
발동조건: 화자가 구체적 사물/사례를 입에 올릴 때.

### 4 · Breathing Frame (숨)
**Ground** charcoal + grid만. 자막이 화면을 끌고 간다. 발동조건: 말이 이어지며
새 시각 정보가 없을 때. 억지로 채우지 않는다.

### 5 · Paper Insight (통찰/기록 · 종이 세계)
**Ground** paper-sheet (그리드 없음). **Focal** 중앙 `paper-display` 명조 타이포
(핵심 통찰 한 구절) + 아래 `paper-caption` 보조행. **Silence** ~65%.
발동조건: 화자가 결론성 팁·인용·기록을 말할 때. 하드컷으로 진입.

## Composition Rules

### Do
- 차콜 프레임엔 모눈 그리드를 항상 깐다 (그리드 그라운드는 `class="clip"` 전체화면 레이어로 —
  container law의 주체는 이 clip 레이어다). 종이 프레임엔 절대 깔지 않는다.
- 고딕(Noto Sans KR 700)은 차콜 세계, 명조(Noto Serif KR)는 종이 세계 — 섞지 않는다.
- 아이콘은 윤곽선 위주 플랫 벡터. 순차 등장 간격 8–12프레임.
- 골드·레드는 의미가 있을 때만. 한 프레임에 강조색 1종까지.
- 자막은 골드, 하단 고정, 호흡 단위로 끊는다.

### Don't
- **장식용** 사진·실사 텍스처 금지 — 단, 발화가 구체 사례를 언급하는 순간의 실사 인서트
  (인용 컷: 쇼츠·사진·증거 그리드)는 이 스타일의 정식 문법이며 예외다.
- 회전, 바운스, 오버슈트 금지 — 요소는 떠오르고 정지한다.
- 라운드 코너, 드롭섀도, 그라디언트 금지 (종이 비네트 예외).
- 화면에 요소 2개 이상 동시 신규 등장 금지.
- 골드+레드를 같은 요소에 쓰지 않는다.

## Numerals & Claims (hard rule)
수치·연도·고유명사는 대본에서만 가져온다. 대본에 없는 숫자는 만들지 않는다.

## Pre-Render Self-Audit
- 화면당 신규 요소 1개인가. 비움이 55% 이상인가.
- 차콜 프레임에 그리드가 있는가. 종이 프레임에 그리드가 없는가.
- 강조색이 프레임당 1종 이하인가.
- 모든 텍스트가 자막 keep-out(하단 9cqw)을 피하는가.
- 고딕/명조가 세계에 맞게 쓰였는가.

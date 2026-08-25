---
name: 머니스웨거영상
description: 강의 음성(mp3 또는 컷편집 mp4)을 머니스웨거 스타일 페이스리스 설명 영상으로 만든다. "이 mp3로 머니스웨거 스타일 영상 만들어줘", "스웨거영상 뽑아줘", 강의 챕터를 다크 그리드+골드 자막 그래픽 영상으로 변환 요청 시 사용. HyperFrames 기반.
---

# 머니스웨거영상 — 강의 음성 → 페이스리스 설명 영상

강의 녹음 한 토막을 넣으면, 머니스웨거(Money Swagger) 채널의 질감 — 차콜 모눈 그리드
세계 + 크림 종이 서브월드 + 골드 자막 + 등식 문법 — 으로 만든 16:9 영상 두 벌
(얼굴 PIP판 / 그래픽 온리판)이 나온다.

> 이 스킬은 실제 제작 1회(2026-08, "템플릿과 카테고리" 26.6초, v1→v4 피드백 반복)에서
> 추출한 규칙서다. 규칙마다 "왜"가 붙어 있으니, 새 상황에서는 이유에 맞게 응용하라.

---

## 준비물 (없으면 여기부터 설치)

| 도구 | 확인 | 설치 |
| --- | --- | --- |
| HyperFrames CLI + 스킬 | `npx hyperframes --version` | `npx hyperframes@latest` 첫 실행 시 자동. 코어 스킬은 `hyperframes init`이 자동 설치 |
| hyperframes 스킬 9종 | `~/.claude/skills/hyperframes-core` 존재 | `npx hyperframes init`이 GitHub에서 설치해 줌 |
| ffmpeg / ffprobe | `ffmpeg -version` | Windows: `winget install Gyan.FFmpeg` |
| yt-dlp (인서트 쇼츠 다운로드용) | `yt-dlp --version` | `pip install yt-dlp` |
| faster-whisper (한국어 단어 타임스탬프) | `python -c "import faster_whisper"` | `python -m pip install faster-whisper`. **주의: PATH의 `python`이 다른 앱의 venv일 수 있다** — Windows는 `py -0p`로 시스템 파이썬 전체 경로를 찾아 그걸로 설치·실행하라 |
| Noto Sans KR / Noto Serif KR 가변 TTF | 프로젝트 `assets/fonts/`에 스테이징 | `github.com/google/fonts` → `ofl/notosanskr/NotoSansKR[wght].ttf`, `ofl/notoserifkr/NotoSerifKR[wght].ttf` |

이 스킬 폴더의 동봉물:
- `references/frame.md` — 스타일 규칙서(팔레트·타이포·프레임 유형·모션 성질). **프로젝트에 복사해 그대로 쓴다.**
- `references/caption-skin.html` — 골드+검정 스크림 자막 스킨. **프로젝트 `.hyperframes/caption-skin.html`로 복사** (파일명이 다르면 에러 없이 기본 스킨으로 조용히 폴백되니 이름을 정확히).
- `scripts/transcribe_ko.py` — faster-whisper 단어 타임스탬프 추출기. **프로젝트 `scripts/`로 복사해서 쓴다.**

**정본 규칙:** 이 SKILL.md와 frame.md가 수치·규칙에서 충돌하면 **SKILL.md가 우선**이다
(frame.md는 스타일 정본이지만, 운영 규칙과 최신 수치는 여기가 정본).

## 시작 트리거

사용자가 준다: **음성 파일(mp3) 또는 컷편집된 영상(mp4)** + "머니스웨거 스타일로 영상 만들어줘".

## 입력 체크리스트 — 부족하면 만들지 말고 물어라

| 입력 | 필수? | 없으면 |
| --- | --- | --- |
| 음성(mp3) 또는 컷편집 영상(mp4) | 필수 | 진행 불가 — 요청 |
| 도메인 용어 대조용 소스(PPT·강의 화면·기존 SRT) | 강한 권장 | 전사에서 낯선 고유 용어가 나오면 **표로 사용자 확인**. 확정 전 최종 렌더 금지 |
| 실사 인서트 소스(쇼츠 링크+구간, 사진) | 선택 | 무료 스톡(Pexels/Wikimedia)으로 대체하고 교체 가능함을 알림. 실명 인물 보도사진은 사용자 제공분만 |
| 얼굴 영상 | 선택 | 없으면 그래픽 온리판만. **음성과 같은 타임라인의 편집본이어야 립싱크가 자동** — 다른 테이크는 받지 않는다 |

컷편집본이 도중에 새로 오면: **그것이 정본이다.** 재전사 → 경계 재산출 → 모든 큐 재타이밍.
이전 타이밍에 맞춰 우기지 않는다.

## 작업 순서 (순서 바꾸면 타이밍이 전부 틀어진다)

### 0. 프로젝트 생성 — 반드시 ASCII 경로에서
```
cd [ASCII 전용 작업 폴더]     # 예: C:\Dev\my-videos  — 한글 경로에서 init이 크래시한다
npx hyperframes init "videos/<프로젝트명>" --non-interactive --example=blank --skill=faceless-explainer
```
프로젝트명은 임시 ASCII명이어도 된다(주제는 전사 후에야 아니까 — 이름은 나중에 안 바꿔도 무방).
init은 최소 파일만 만드니 **하위 폴더를 직접 생성**: `public/audio`, `assets/fonts`,
`assets/voice`, `assets/img`, `compositions/frames`, `.hyperframes`, `renders`, `scripts`.
그리고 복사 목록:
- `references/frame.md` → 프로젝트 루트 `frame.md`
- `references/caption-skin.html` → `.hyperframes/caption-skin.html` (이름 정확히)
- `scripts/transcribe_ko.py` → `scripts/`
- 가변 TTF 2종 → `assets/fonts/Noto_Sans_KR_Variable.ttf`, `assets/fonts/Noto_Serif_KR_Variable.ttf` (이 파일명 그대로)
BRIEF.md 작성(autonomous, 1920x1080, music: none).

### 1. 전사 — 단어 타임스탬프가 모든 것의 근거
```
ffmpeg -i [음성원본] -vn -ac 1 -ar 16000 public/audio/src_16k.wav
[시스템 파이썬 전체경로] scripts/transcribe_ko.py public/audio/src_16k.wav public/audio/words.json
```
(faster-whisper, model small, language ko, word_timestamps. whisper-cpp 불필요.
파이썬은 준비물 표의 주의대로 시스템 인터프리터 전체 경로로.)
words.json은 **절대초 플랫 배열**이다. 길이 0인 단어(start==end)가 가끔 나오니 +0.15초로 보정.
전사에서 **낯선 고유 용어를 전부 추려 소스 자료와 대조** — 못 맞추면 사용자에게 표로 확인.
**대조 소스도 없고 사용자에게 물을 수도 없는 상황이면**: 들리는 대로 표기하되, 미확정 용어
목록을 결과 보고에 반드시 첨부하고 진행한다 (영구 정지하지 말 것).

### 2. 프레임 경계 — 초가 아니라 의미 경계에서
전사를 읽고 발화를 비트로 나눈다: **선언 → 정의 → 예시 나열 → 결론성 팁**이 기본 골격
(짧은 클립엔 이 중 일부만 있어도 된다 — 없는 비트를 억지로 만들지 말 것).
경계는 무음 구간의 중간에 둔다. 무음이 프레임 수보다 부족하면 발화의 주제 전환점에서 나눈다.
프레임 수 가이드: 10~20초 = 2~3개 · 20~40초 = 3~5개.
마지막 프레임은 **마지막 단어의 end 시각** + **1.0~1.5초 홀드**를 더한 길이로 (엔딩이 숨을
쉬어야 한다 — 이 때문에 `audio sync-durations`는 돌리지 않고 duration을 수동 관리한다).

### 3. 음성 분할 + audio_meta.json 직접 작성
faceless-explainer의 `audio.mjs`는 TTS 전용이라 **쓰지 않는다.** ffmpeg로 경계마다
`assets/voice/NN.mp3` 분할 후 손으로 작성:
```json
{ "bgm": null, "bgm_pending": false, "sfx": [],
  "voices": [ { "frame": 1, "path": "assets/voice/01.mp3", "duration_s": 2.1,
                "words": [ {"id":"w0","text":"...","start":0.0,"end":0.62} ] } ] }
```
words의 start/end는 **프레임 상대 초**: `상대 = words.json의 절대초 − 그 프레임의 시작 절대초`.
(예: 프레임2가 절대 4.7s에 시작하면, 절대 6.38s 단어는 상대 1.68s.) 텍스트는 용어 교정본으로.

### 4. 스토리보드 — frame.md의 발동조건 문법대로
`STORYBOARD.md` 문법(파서가 까다롭다 — 틀리면 음성·자막이 **조용히** 안 붙는다):
- 프레임 헤딩은 `## Frame N — 제목` (H2/H3, `Frame` 단어 + **정수 번호** 필수)
- 메타는 `- key: value` 불릿: `src`(아래 6번의 경로), `duration`(예 `4.7s`), `transition_in: cut`,
  `status: animated`, `voiceover`, `poster`
- 프론트매터: `format: 1920x1080`, `mode: autonomous`, `music: none`, `duration`
발동조건 → 프레임 유형 매핑:

| 발화 상태 | 프레임 |
| --- | --- |
| 새 주제 선언 | Chapter Opener — 좌상단 레드 사각 + 고딕 볼드 타이틀 (4.5cqw 이상. 작으면 비움이 아니라 허전함) |
| 개념 정의 | Definition Card — 중앙 "A = B" 등식. **정의 비트가 있을 때마다** 등식 문법을 반복해 구조를 만든다 (정의 비트가 없는 짧은 클립은 등식 0개여도 된다) |
| 예시 나열 | 소스 자료에 예시 이미지 있음 → 9:16 썸네일 카드 스태거 / 없음 → 아웃라인 칩. VO 큐마다 하나씩 |
| 구체 사례(사람·작품) 언급 | 실사 인서트 1~3초. 세로 쇼츠 = 원본 비율 유지 + 차콜 그리드 배경(인용은 인용답게) / 가로 사진 = 풀블리드 + 딤 그라디언트 |
| 결론성 팁·통찰 | 크림 종이 세계 하드컷 — 증거 이미지(위) + 명조 등식(아래) 한 화면 |
| 말이 이어지는데 새 시각정보 없음 | Breathing Frame — 그리드+자막만. 억지로 채우지 않는다 |

모션: 등장은 opacity+미세 y/scale power3, VO가 그 단어를 말하는 순간에만 새 요소,
회전·바운스 금지, 홀드는 완전 정지(허용된 생명감은 느린 push-in 뿐).

### 5. 소재 수집
- PPT/강의 화면에서 예시 썸네일 크롭 (강의 영상의 해당 슬라이드 프레임을 ffmpeg로 뜨면 PPT 원본과 동일)
- 쇼츠 인서트: `yt-dlp` → ffmpeg로 지정 구간 트림(-an, h264, 세로 원본 유지)
- 지난 프로젝트 소재는 **이번 대본에 그 대상이 언급될 때만 재사용** — 스타일은 무조건 재사용, 소재는 조건부

### 6. 프레임 HTML 제작
**파일 계약 (이걸 모르면 아무것도 안 붙는다):**
- 위치·이름: `compositions/frames/NN-이름.html`. 이 **basename이 곧** `data-composition-id`
  = `window.__timelines`의 키 = STORYBOARD의 `src` — 셋이 정확히 일치해야 한다
- 파일 전체가 **단일 `<template>…</template>` 조각**이다 (doctype/html/head/body 금지).
  안에 `<div id="root" data-composition-id data-start="0" data-duration data-width="1920"
  data-height="1080">` + `<style>` + GSAP `paused` 타임라인을 `window.__timelines["NN-이름"]`에
  등록하는 `<script>`. 상세 계약은 설치된 `hyperframes-core` 스킬의
  `references/sub-compositions.md` 참조
- 프레임 그라운드(차콜+모눈)는 `class="clip"` 전체화면 레이어로 — 이 clip 레이어가
  frame.md container law의 주체다. `#root`에 배경을 직접 칠하지 말 것
- 모든 모션은 paused GSAP 타임라인 안에서 `fromTo` (CSS transition/@keyframes·무한루프·랜덤 금지)

프레임당 서브에이전트 1명 병렬 디스패치하거나 직접 작성. 반드시 준수:
한글 문자열 원문 유지 / **폰트는 `assets/fonts/`의 가변 TTF 파일명 그대로
`@font-face { src: url(...) format("truetype-variations"); font-weight: 100 900 }`**
(글자-한정 인라인 서브셋 금지 — 카피 수정 시 조용히 깨진다) / font-family 스택에 OS 폰트
폴백(예: Malgun Gothic)을 넣으면 **그 이름도 `@font-face { src: local("...") }`로 선언해야
lint를 통과**한다(안 하면 error로 죽음 — 실측) / 자막 keep-out 하단 17%(1080 기준 y≥896 금지,
배경 레이어는 예외) / CSS 클래스·id는 숫자로 시작 금지(`f01-` 식 접두사).
`<video>` 인서트: 타임드 부모에 넣지 말고 자체 `data-start/duration/data-media-start` +
`muted playsinline id` 필수.

### 7. 자막 + 조립
`[faceless-explainer]`는 faceless-explainer 스킬의 설치 경로다. 찾는 법: 홈 디렉토리에서
`faceless-explainer/scripts/captions.mjs`를 검색 (예: `~/.claude/skills/faceless-explainer/`,
또는 hyperframes 설치본 안). **경로에 CLI 버전 숫자가 박혀 있을 수 있으니 하드코딩하지 말고
매 프로젝트 시작 때 다시 찾아라.**
```
node [faceless-explainer]/scripts/captions.mjs build --storyboard ./STORYBOARD.md --audio-meta ./audio_meta.json --hyperframes .
node [faceless-explainer]/scripts/assemble-index.mjs --storyboard ./STORYBOARD.md --hyperframes .
```
captions 출력에 `skin: preset skin`이 찍히는지 확인 — 안 찍히면 `.hyperframes/caption-skin.html`
파일명이 틀려 기본 스킨으로 조용히 폴백된 것.
조립 직후 **index.html `#root` background를 `#161616`으로 수정** (조립기가 밝은 색을
고르는 버그 — 재조립할 때마다 반복). 자막 스킨을 고쳤으면 captions.mjs 재실행.

### 8. 얼굴 PIP (편집본 영상이 있을 때)
편집본에서 웹캠 영역 크롭 → `assets/video/facecam.mp4` (2배 업스케일 lanczos).
index.html에 root 직속으로:
```html
<video id="pip-cam" src="assets/video/facecam.mp4" data-start="0" data-duration="[음성길이-0.1]"
  data-track-index="3" muted playsinline
  style="position:absolute; right:0; bottom:0; width:300px; height:200px; object-fit:cover;
         border-top:2px solid rgba(240,237,230,0.25); border-left:2px solid rgba(240,237,230,0.25);
         background:#161616;"></video>
```
우하단 코너 밀착, 위·좌 경계선만. 음성 끝나기 직전에 아웃(엔딩 홀드는 그래픽만).

### 9. 검증 → 렌더 (두 벌)
```
npx hyperframes lint && npx hyperframes check
npx hyperframes snapshot --at [프레임 중간점들]   # 컨택트시트 눈검수 필수
npx hyperframes render --skill=faceless-explainer --quality high --output renders/video-pip.mp4
# PIP data-duration을 0.001로 바꿔 한 번 더 렌더 → video-nopip.mp4 → 되돌리기
```
**얼굴 영상이 있으면 두 벌(PIP판+그래픽판), 없으면 그래픽판 1벌만** — 단독일 땐 파일명
`renders/video.mp4`. check 결과 중 통과시켜도 되는 것: contrast 경고 중 흐림 처리된
단어(의도된 디밍), push-in 스케일에 의한 `container_overflow` **info** (frame.md 카메라
규칙의 의도된 현상). 렌더 후 사용자 폴더로 복사 + 전달. 용어 미확정으로 진행했다면
미확정 목록을 반드시 함께 보고.

### 10. 피드백 라운드
수정 요청은 프레임 단위로 국소 수정 → 해당 프레임만 재검증 → 두 벌 재렌더 (26초 기준
렌더 ~35초라 부담 없음). 오디오가 다시 오면 1번부터 재실행.

## 자주 틀리는 지점 (실제로 겪은 함정들)

1. **한글 경로에서 `hyperframes init` 크래시** (exit 0xC0000409) — 프로젝트는 ASCII 경로에.
2. **`audio.mjs generate`를 돌리면 TTS를 시도한다** — 제공 음성 파이프라인은 audio_meta.json 수기 작성이 정답.
3. **words 타임스탬프를 절대초로 넣는 실수** — voices[].words는 프레임 상대초다.
4. **글자-한정 폰트 서브셋** — 워커가 만들면 카피 수정 때 새 글자만 조용히 대체 폰트로 떨어진다. 가변 TTF 스테이징으로 강제.
5. **재조립하면 #root 배경이 되돌아간다** — 조립 후 #161616 재수정을 체크리스트에.
6. **`sync-durations`가 마지막 프레임 홀드를 지워버린다** — 돌리지 말고 duration 수동 관리.
7. **STT는 도메인 용어를 못 알아듣는다** (인사형→인스타형, 커밋살형→커뮤썰형 실사례) — 소스 자료 대조 없이 렌더하면 오타 영상이 나온다.
8. **세로 쇼츠를 풀블리드 크롭하면 안 된다** — 인용물은 원본 비율. 액자는 차콜 그리드가 대신한다.
9. **CSS 클래스가 숫자로 시작하면 무효** — 프레임 id 접두사는 `f02-` 식으로.
10. **`filter: blur` 사용 시 fast-capture가 screenshot 경로로 폴백** — 렌더가 느려질 뿐 문제는 아님. 스피드가 중요하면 blur 회피.
11. **PATH의 `python`이 다른 앱 venv인 PC가 있다** — `py -0p`로 시스템 파이썬 전체 경로를 찾아 그걸로.
12. **STORYBOARD 프레임 헤딩에 정수 번호가 없으면** 음성·자막이 에러 없이 조용히 안 붙는다.
13. **자막 스킨 파일명이 틀리면** 에러가 아니라 기본 스킨으로 조용히 폴백 — captions 출력의 `skin:` 줄로 확인.
14. **STT가 뱉는 길이 0 단어**(start==end)는 +0.15초로 보정하지 않으면 자막 타이밍이 어긋난다.

## 스타일 진리표

팔레트·타이포·프레임 유형·모션의 정본은 동봉된 `references/frame.md`다.
새 프로젝트마다 복사해 쓰고, 스타일 자체를 바꾸고 싶을 때만 수정한다.

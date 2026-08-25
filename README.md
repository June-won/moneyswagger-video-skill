# 머니스웨거영상 — 강의 음성 → 페이스리스 설명 영상 스킬

강의 녹음(mp3) 또는 컷편집한 영상(mp4)을 넣으면, [머니스웨거(Money Swagger)](https://www.youtube.com/@moneyswagger) 채널 스타일 —
**차콜 모눈 그리드 + 크림 종이 서브월드 + 골드 자막 + "A = B" 등식 문법** — 의 16:9 설명 영상을
자동으로 만들어 주는 [Claude Code](https://claude.com/claude-code) 스킬입니다.
얼굴 영상을 함께 주면 우측하단 PIP판 / 그래픽 온리판 두 벌이 나옵니다.

## 언제 쓰나

- 강의·해설 녹음 한 토막을 그래픽 영상으로 바꾸고 싶을 때
- "이 mp3로 머니스웨거 스타일 영상 만들어줘" / "스웨거영상 뽑아줘"

## 설치 (한 줄)

```bash
npx skills add June-won/moneyswagger-video-skill -g
```

또는 수동 설치:

```bash
git clone https://github.com/June-won/moneyswagger-video-skill "~/.claude/skills/머니스웨거영상"
```

(Windows는 `C:\Users\<계정>\.claude\skills\머니스웨거영상`에 클론.) 설치 후 **Claude Code를 새 세션으로** 열면 스킬이 잡힙니다.

## 사용법

```
이 mp3로 머니스웨거 스타일 영상 만들어줘 "<음성 파일 경로>"
```

- 강의 PPT·화면 캡처를 같이 주면 용어 교정과 예시 썸네일이 훨씬 정확해집니다
- 얼굴 PIP를 원하면 **음성과 같은 타임라인으로 컷편집한 영상 파일째** 주세요 (립싱크 자동)
- 필요한 도구(HyperFrames, ffmpeg, yt-dlp, faster-whisper, Noto 폰트)는 `SKILL.md` 맨 앞
  **준비물** 표에 설치법까지 정리되어 있고, 첫 실행 때 Claude가 보고 안내합니다

## 구성

| 파일 | 역할 |
| --- | --- |
| `SKILL.md` | 설명서 본체 — 트리거·입력 체크리스트·작업 순서 0~10·자주 틀리는 함정 10개 |
| `references/frame.md` | 스타일 정본 (팔레트·타이포·프레임 유형·모션 성질) |
| `references/caption-skin.html` | 골드+검정 스크림 자막 스킨 |
| `scripts/transcribe_ko.py` | faster-whisper 한국어 단어 타임스탬프 추출기 |

## 라이선스·출처

- 이 저장소: [Apache-2.0](LICENSE)
- `references/caption-skin.html`은 [HeyGen HyperFrames](https://github.com/heygen-com/hyperframes)(Apache-2.0)의
  cobalt-grid 캡션 스킨을 개작한 것입니다
- 스타일 레퍼런스: 머니스웨거 채널의 시각 문법을 분석해 재구성한 것으로, 해당 채널의 자료를 포함하지 않습니다
- 실사 인서트 소재는 스킬 사용자가 직접 준비합니다 — 저작권 소스는 이 저장소에 포함되어 있지 않습니다

# Stage 03: 스킬 - 나만의 명령어 만들기

> **목표**: 내장 스킬을 사용하고, 게임 전용 커스텀 스킬을 만듭니다.

## 스킬이란?

스킬은 `/명령어` 형태로 호출하는 **재사용 가능한 작업 템플릿**입니다.

```
/commit          → 변경사항을 분석하고 커밋 메시지 자동 생성
/simplify        → 방금 수정한 코드의 품질 개선
/game-review     → (우리가 만들 커스텀 스킬) 게임 코드 리뷰
```

## Part 1: 내장 스킬 사용해보기

### /commit 스킬

Stage 01에서 수정한 게임 코드를 커밋해봅시다.

```bash
cd /Users/jonguk/project/game

# git 초기화 (아직 안 했다면)
git init
git add stages/01-basics/game_bugs.py

# Claude Code에서 커밋 스킬 사용
claude
```

Claude Code에서:
```
/commit
```

Claude가 변경사항을 분석하고 적절한 커밋 메시지를 제안합니다!

### /simplify 스킬

코드를 수정한 후 품질 검토를 요청합니다:

```
game_bugs.py에 heal 함수를 추가했어:
def heal_full(self):
    self.hp = self.hp + self.max_hp

/simplify
```

Claude가 코드 품질 문제를 발견하고 개선안을 제시합니다.

---

## Part 2: 커스텀 스킬 만들기

### 스킬 파일 구조

스킬은 `.claude/skills/` 폴더에 마크다운 파일로 저장합니다:

```
.claude/
  skills/
    game-review.md    # 게임 코드 리뷰 스킬
    add-room.md       # 새 방 추가 스킬
```

### 미션: game-review 스킬 만들기

```bash
mkdir -p .claude/skills
```

Claude Code에서:
```
.claude/skills/game-review.md 파일을 만들어줘.
이 스킬은 /game-review 로 호출하면:
1. 게임 코드의 버그 가능성 체크
2. 플레이어 경험 관점에서 피드백
3. 코드 구조 개선 제안
을 해주는 스킬이야.
```

### 만들어진 스킬 파일 예시

```markdown
---
name: game-review
description: 게임 코드를 게임 디자인과 코드 품질 두 관점에서 리뷰합니다
---

project/game.py 파일을 읽고 다음 관점에서 리뷰하세요:

## 1. 버그 체크
- HP 관련 엣지 케이스 (음수, 초과)
- 아이템 중복 획득 가능성
- 이동 불가 상태 (막힌 방)

## 2. 게임 경험 피드백
- 난이도 밸런스 (데미지 vs HP)
- 방 연결 구조의 흥미도
- 승리 조건의 명확성

## 3. 코드 구조
- 클래스 분리 적절성
- 함수 크기 (20줄 초과 여부)
- 반복 코드 제거 가능성

각 항목에 대해 구체적인 개선 제안을 해주세요.
```

### 스킬 사용해보기

```
/game-review
```

---

## Part 3: add-room 스킬 만들기 (실습)

직접 만들어보세요! 이 스킬은 새로운 던전 방을 추가합니다.

Claude Code에서:
```
.claude/skills/add-room.md 스킬을 만들어줘.
/add-room [방이름] [설명] 형태로 호출하면
ROOMS 딕셔너리에 자동으로 새 방을 추가해주는 스킬이야.
기존 방들과 연결도 제안해줘.
```

만든 후 테스트:
```
/add-room 마법도서관 "수많은 마법서가 가득한 도서관. 지식의 힘이 느껴진다."
```

---

## 스킬 vs CLAUDE.md 차이

| | CLAUDE.md | 스킬 |
|---|---|---|
| **언제 실행** | 항상 (자동) | `/명령어` 호출 시 |
| **용도** | 프로젝트 규칙, 컨텍스트 | 반복 작업 자동화 |
| **예시** | "Python 사용, 한국어 변수명" | "/deploy로 배포 자동화" |

---

## 체크리스트

- [ ] /commit 스킬로 코드 커밋
- [ ] /simplify 스킬로 코드 품질 개선
- [ ] game-review 커스텀 스킬 생성
- [ ] add-room 커스텀 스킬 직접 만들기

---

**완료했으면 다음으로** → `stages/04-hooks/README.md`

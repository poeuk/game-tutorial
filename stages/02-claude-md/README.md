# Stage 02: CLAUDE.md - 프로젝트 전용 기억 만들기

> **목표**: Claude Code가 매 대화마다 프로젝트 컨텍스트를 자동으로 기억하게 설정합니다.

## CLAUDE.md란?

Claude Code를 시작할 때 **자동으로 읽히는 파일**입니다.

```
Claude Code 시작
    ↓
CLAUDE.md 자동 로드
    ↓
"이 프로젝트는 Python 게임이고, 이런 규칙을 따른다는 걸 알았습니다"
    ↓
대화 시작
```

매번 "이 프로젝트는..." 하고 설명할 필요가 없어집니다.

## 없을 때 vs 있을 때

**CLAUDE.md 없을 때:**
```
나: "게임에 새 방을 추가해줘"
Claude: "어떤 방식으로 만들까요? 타입스크립트인가요? 클래스를 쓸까요?"
나: "Python이고, 기존 ROOMS 딕셔너리 방식으로..."
```

**CLAUDE.md 있을 때:**
```
나: "게임에 새 방을 추가해줘"
Claude: "Python ROOMS 딕셔너리에 새 방을 추가하겠습니다..."
```

## 미션: 이 프로젝트의 CLAUDE.md 만들기

### Step 1: 프로젝트 루트로 이동

```bash
cd /Users/jonguk/project/game
claude
```

### Step 2: Claude에게 CLAUDE.md 생성 요청

```
이 프로젝트 구조를 분석하고 적절한 CLAUDE.md 파일을 만들어줘.
다음 내용이 포함되어야 해:
- 프로젝트 설명
- 기술 스택
- 코딩 규칙
- 파일 구조
```

### Step 3: 생성된 CLAUDE.md 확인 및 수정

Claude가 만든 내용을 보고 추가하고 싶은 내용을 직접 넣어보세요.

```
게임 코딩 규칙을 추가해줘:
- 모든 함수에는 한국어 docstring
- 에러 메시지는 이모지 포함
- 방 이름은 한국어 사용
```

### Step 4: 효과 확인

Claude Code를 재시작하고 컨텍스트 없이 물어보세요:

```bash
# 새 Claude 세션 시작
claude

# 아무 설명 없이 바로 질문
"게임에 '마법 도서관' 방을 추가해줘"
```

이제 Claude가 프로젝트 구조를 이미 알고 적절하게 응답합니다!

---

## CLAUDE.md 작성 팁

### 좋은 예시

```markdown
# 던전 탈출 게임

## 기술 스택
- Python 3.10+
- 외부 라이브러리 없음

## 프로젝트 구조
- `project/game.py`: 메인 게임 파일
- `stages/`: 튜토리얼 단계별 폴더

## 코딩 규칙
- 함수명: snake_case
- 클래스명: PascalCase
- 방 데이터: ROOMS 딕셔너리에 추가
- 한국어 메시지 사용

## 자주 사용하는 명령어
- 게임 실행: `python project/game.py`
- 테스트: `python -m pytest`
```

### 나쁜 예시 (너무 길고 코드가 많음)

```markdown
# 프로젝트
여기에 전체 소스코드를 붙여넣음...
```

> **팁**: CLAUDE.md는 500줄 이하로 유지하세요. 코드 예시는 최소화하고 규칙 위주로 작성하세요.

---

## `.claude/rules/` 폴더 활용 (고급)

규칙이 많아지면 파일별로 나눌 수 있습니다:

```
.claude/
  rules/
    python.md       # Python 코딩 규칙
    game-design.md  # 게임 디자인 원칙
    testing.md      # 테스트 규칙
```

각 파일은 특정 경로에만 적용되도록 설정 가능합니다.

---

## 체크리스트

- [ ] 프로젝트 루트에 CLAUDE.md 생성
- [ ] 프로젝트 설명, 규칙 포함
- [ ] Claude Code 재시작 후 컨텍스트 없이 테스트

---

**완료했으면 다음으로** → `stages/03-skills/README.md`

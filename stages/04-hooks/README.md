# Stage 04: Hooks - 자동 실행 설정하기

> **목표**: 파일 수정, 세션 시작 등 특정 이벤트에 자동으로 실행되는 작업을 설정합니다.

## Hooks란?

Hooks는 **AI 없이** 특정 이벤트에 자동 실행되는 스크립트입니다.

```
Claude가 파일을 수정함 (PostToolUse 이벤트)
        ↓
Hook 자동 실행: "python -m py_compile 파일명"  ← AI 개입 없음
        ↓
문법 오류 있으면 Claude에게 알림
```

### Hooks가 유용한 이유

- 코드 저장 시 **자동 문법 체크**
- 세션 시작 시 **현재 git 상태 표시**
- 특정 파일 수정 시 **자동 테스트 실행**
- 외부 서비스에 **자동 알림** 전송

## 주요 이벤트 종류

| 이벤트 | 언제 실행 |
|--------|-----------|
| `SessionStart` | Claude Code 시작할 때 |
| `PreToolUse` | Claude가 도구 실행하기 직전 |
| `PostToolUse` | Claude가 도구 실행한 직후 |
| `Stop` | Claude Code 종료할 때 |
| `UserPromptSubmit` | 내가 메시지 보낼 때 |

## 미션 1: Python 문법 체크 Hook 설정

### Step 1: settings.json 열기

```bash
claude
```

Claude Code에서:
```
/update-config
```

또는 직접:
```bash
# settings 파일 위치
~/.claude/settings.json  # 전역 설정
.claude/settings.json    # 프로젝트 설정
```

### Step 2: Hook 추가 요청

Claude Code에서:
```
Python 파일을 수정할 때마다 자동으로 문법 체크를 해주는 hook을 설정해줘.
PostToolUse 이벤트에서 Edit 도구 사용 후에 python -m py_compile로 체크하고
오류가 있으면 알려줘.
/update-config 스킬을 사용해서 설정해줘.
```

### Step 3: 생성된 Hook 확인

`.claude/settings.json`에 이런 내용이 추가됩니다:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python -m py_compile \"$CLAUDE_TOOL_INPUT_PATH\" 2>&1 && echo '✅ 문법 OK' || echo '❌ 문법 오류 발견'"
          }
        ]
      }
    ]
  }
}
```

### Step 4: 테스트 - 일부러 버그 만들기

Claude Code에서:
```
game.py에 문법 오류가 있는 코드를 추가해줘 (테스트용)
```

Hook이 자동으로 실행되면서 오류를 감지합니다!

---

## 미션 2: 세션 시작 시 상태 표시 Hook

```
세션이 시작될 때 현재 git 상태와 수정된 파일 목록을 보여주는 hook을 추가해줘.
```

결과 예시:
```
🚀 Claude Code 시작됨
📁 현재 브랜치: main
📝 수정된 파일: 2개
  - project/game.py
  - stages/03-skills/README.md
```

---

## 미션 3: 자동 백업 Hook (직접 만들어보기)

요구사항:
- `game.py`가 수정될 때마다 `.backup/` 폴더에 타임스탬프 붙여서 백업
- 백업 파일은 최대 5개만 유지

```
위 요구사항대로 자동 백업 hook을 만들어줘.
백업 스크립트는 .claude/scripts/backup.sh에 저장해줘.
```

---

## Hook 작동 방식 이해

```
나: "game.py에 새 함수를 추가해줘"
         ↓
Claude: Edit 도구로 game.py 수정 시작
         ↓
  [PreToolUse Hook 실행] ← 수정 전 백업
         ↓
Claude: 파일 수정 완료
         ↓
  [PostToolUse Hook 실행] ← 문법 체크, 알림
         ↓
Claude: "수정 완료했습니다"
```

---

## 체크리스트

- [ ] Python 문법 체크 Hook 설정
- [ ] Hook이 실제로 작동하는지 테스트
- [ ] 세션 시작 상태 표시 Hook 추가
- [ ] 자동 백업 Hook 직접 만들기

---

**완료했으면 다음으로** → `stages/05-mcp/README.md`

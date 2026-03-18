# Stage 07: 플러그인 생태계 - superpowers & oh-my-claudecode

> **목표**: 커뮤니티 플러그인을 활용해 Claude Code를 강력하게 업그레이드합니다.

## 커뮤니티 플러그인이란?

Claude Code의 기본 기능을 넘어서 **커뮤니티가 만든 스킬/에이전트 패키지**입니다.

```
기본 Claude Code
    + superpowers 플러그인    → TDD, 체계적 디버깅, 브레인스토밍
    + oh-my-claudecode        → 19개 전문 에이전트, 멀티모델
    = 슈퍼파워 Claude Code 🚀
```

---

## Plugin 1: superpowers

**GitHub**: https://github.com/obra/superpowers
**공식 마켓플레이스에 등록된 오픈소스 플러그인**

### 무엇을 해주나?

Claude Code가 **더 체계적으로 코드를 작성**하도록 강제합니다:

- **TDD 강제**: 테스트를 먼저 작성하고 코드 작성
- **체계적 디버깅**: 증상만 수정하는 게 아니라 근본 원인 파악
- **브레인스토밍**: 코드 작성 전에 요구사항과 설계 먼저 논의
- **코드 리뷰 포함 구현**: 작성 후 자동 리뷰

### 설치하기

```bash
# 방법 1: 마켓플레이스에서 설치
claude
```

```
superpowers 플러그인을 설치해줘
```

```bash
# 방법 2: 직접 설치
git clone https://github.com/obra/superpowers .claude/plugins/superpowers
```

### superpowers 스킬 사용해보기

#### /brainstorming - 코드 작성 전 설계 먼저

```
/brainstorming 게임에 세이브/로드 기능을 추가하고 싶어
```

Claude가 바로 코드 작성에 들어가지 않고, **요구사항을 먼저 구체화**합니다:
```
세이브/로드 기능에 대해 몇 가지 질문이 있습니다:
1. 어디에 저장할까요? (파일/메모리)
2. 어떤 데이터를 저장할까요? (위치, HP, 인벤토리?)
3. 저장 슬롯이 몇 개나 필요할까요?
...
```

#### /tdd - 테스트 주도 개발

```
/tdd 플레이어 레벨업 시스템을 추가해줘
```

순서:
1. 실패하는 테스트 먼저 작성
2. 테스트 통과하는 최소 코드 작성
3. 코드 리팩토링

#### /debug - 체계적 디버깅

버그가 있을 때:
```
/debug 함정방에서 데미지를 받아도 게임이 안 끝나는 버그가 있어
```

Claude가 **증상이 아닌 근본 원인**을 찾습니다:
```
디버깅 4단계 진행:
1. 재현 조건 파악
2. 로그/상태 확인
3. 근본 원인 분석
4. 수정 및 검증
```

---

## Plugin 2: oh-my-claudecode

**GitHub**: https://github.com/Yeachan-Heo/oh-my-claudecode
**19개 전문 에이전트 + 28개 스킬 + 멀티모델 지원**

### 특징

- **멀티모델**: Claude Opus(복잡한 작업), Sonnet(일반), Haiku(빠른 작업) 자동 선택
- **19개 전문 에이전트**: 보안, 성능, 테스트, 문서화 등 전문화된 에이전트
- **실시간 토큰 사용량**: 비용 모니터링
- **팀 모드**: 여러 에이전트가 토론하며 작업

### 설치하기

```bash
# npm 패키지로 설치
npm install -g oh-my-claudecode

# 또는 마켓플레이스에서
claude
```

```
oh-my-claudecode 플러그인을 설치해줘
```

### 주요 에이전트 사용해보기

#### Autopilot (완전 자율 모드)

```
/autopilot 게임에 다음 기능들을 모두 추가해줘:
- 세이브/로드
- 레벨업 시스템
- 5개 추가 방
- 테스트 코드
```

에이전트가 알아서 계획하고, 분석하고, 구현합니다.

#### Security Agent

```
/security-review
```

게임 코드에서 보안 취약점(파일 시스템 접근, 입력 검증 등)을 분석합니다.

---

## 두 플러그인 비교

| | superpowers | oh-my-claudecode |
|---|---|---|
| **강점** | 개발 방법론 강화 | 멀티 에이전트 오케스트레이션 |
| **TDD** | ✅ | ❌ |
| **멀티모델** | ❌ | ✅ (Opus/Sonnet/Haiku) |
| **에이전트 수** | 적음 | 19개 전문 에이전트 |
| **사용 목적** | 코드 품질 향상 | 대규모 자동화 |

**추천**: superpowers + oh-my-claudecode 같이 사용 🔥

---

## 플러그인 마켓플레이스

더 많은 플러그인 찾기:
- **공식 마켓플레이스**: Claude Code 내에서 `/plugins`
- **커뮤니티 목록**: https://composio.dev/content/top-claude-code-plugins
- **GitHub 검색**: `github.com/topics/claude-code`

---

## 직접 플러그인 만들기

```
.claude/plugins/ 폴더에 'game-tools' 플러그인을 만들어줘.
다음을 포함해:
- /balance-check 스킬: 게임 밸런스 분석
- /story-expand 스킬: 방 설명과 스토리 풍성하게
- game-narrator 에이전트: 게임 이벤트를 드라마틱하게 묘사
```

---

## 체크리스트

- [ ] superpowers 플러그인 설치
- [ ] /brainstorming으로 새 기능 설계 경험
- [ ] /tdd로 테스트 주도 개발 경험
- [ ] oh-my-claudecode 설치 및 에이전트 사용
- [ ] (선택) 나만의 플러그인 만들기

---

**튜토리얼 완료! 🎉** → `project/` 폴더에서 완성된 게임을 만들어보세요!

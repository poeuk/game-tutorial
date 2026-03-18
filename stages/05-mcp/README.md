# Stage 05: MCP 서버 - 외부 도구 연결하기

> **목표**: MCP(Model Context Protocol) 서버로 Claude Code에 새로운 능력을 추가합니다.

## MCP란?

MCP는 Claude Code가 **외부 서비스/도구와 통신하는 표준 방식**입니다.

```
Claude Code ←→ MCP 서버 ←→ 외부 서비스
                              - 파일시스템
                              - GitHub
                              - 데이터베이스
                              - Slack
                              - 브라우저
                              - 등등...
```

MCP 없이는 Claude가 터미널 명령어만 쓸 수 있지만, MCP를 연결하면 외부 서비스를 **네이티브 도구**처럼 사용할 수 있습니다.

## 미션 1: GitHub MCP 연결 (추천)

게임 프로젝트를 GitHub에 올리고 MCP로 관리합니다.

### Step 1: GitHub MCP 설치

```bash
# Claude Code에서
claude
```

```
GitHub MCP 서버를 설치하고 연결해줘.
/mcp 스킬을 사용해서 설정해줘.
```

또는 직접 설정:
```bash
# .claude/mcp.json 또는 ~/.claude/mcp.json
```

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "your_token_here"
      }
    }
  }
}
```

### Step 2: GitHub 토큰 발급

1. GitHub → Settings → Developer settings → Personal access tokens
2. `repo`, `issues`, `pull_requests` 권한 선택
3. 토큰 복사

### Step 3: MCP 연결 확인

```
/mcp
```

연결된 MCP 서버 목록이 보입니다.

### Step 4: GitHub MCP 사용해보기

```
GitHub에 'dungeon-game' 레포지토리를 만들고 현재 코드를 올려줘
```

```
현재 프로젝트의 이슈를 만들어줘:
제목: "Stage 02 CLAUDE.md 개선"
내용: "방 설명을 더 자세하게 만들기"
```

---

## 미션 2: Filesystem MCP (파일 시스템 확장)

더 강력한 파일 작업을 위한 MCP입니다.

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "/Users/jonguk/project"
      ]
    }
  }
}
```

활용 예시:
```
project 폴더 전체에서 'take_damage'가 사용된 모든 파일을 찾아줘
```

---

## 미션 3: 직접 MCP 서버 만들기 (고급)

게임 전용 MCP 서버를 만들어봅시다.

### 아이디어: 게임 데이터 MCP

```
게임의 방 데이터를 관리하는 간단한 MCP 서버를 만들어줘.
다음 도구들이 있어야 해:
- list_rooms: 모든 방 목록 반환
- get_room: 특정 방 정보 반환
- add_room: 새 방 추가
- connect_rooms: 두 방을 연결
```

Claude Code가 `mcp_server/game_mcp.py` 파일을 만들고 설정해줍니다.

---

## MCP 서버 목록 (유용한 것들)

| MCP | 용도 | 설치 |
|-----|------|------|
| `@modelcontextprotocol/server-github` | GitHub 연동 | npx |
| `@modelcontextprotocol/server-filesystem` | 파일 시스템 | npx |
| `@modelcontextprotocol/server-postgres` | PostgreSQL DB | npx |
| `@modelcontextprotocol/server-brave-search` | 웹 검색 | npx |
| `@modelcontextprotocol/server-puppeteer` | 브라우저 자동화 | npx |

전체 목록: https://github.com/modelcontextprotocol/servers

---

## MCP 연결 확인 방법

```
현재 연결된 MCP 서버와 사용 가능한 도구들을 알려줘
```

또는:
```
/mcp
```

---

## 체크리스트

- [ ] GitHub MCP 연결 (토큰 발급 포함)
- [ ] Claude Code로 GitHub 이슈 생성
- [ ] Filesystem MCP 연결 및 사용
- [ ] (선택) 게임 데이터 MCP 서버 직접 만들기

---

**완료했으면 다음으로** → `stages/06-subagents/README.md`

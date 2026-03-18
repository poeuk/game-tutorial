# 🐱 냥코 테트리스 (Nyanko Tetris)

## 프로젝트 개요

고양이 모양 테트로미노를 활용한 웹 기반 테트리스 게임.
1인 플레이와 2인 대전 모드를 지원합니다.

## 기술 스택

- **Frontend**: HTML5 Canvas + Vanilla JavaScript
- **Styling**: CSS3
- **배포**: 정적 호스팅 (서버 불필요)

## 핵심 기능

- 고양이 테마 전반: 배경, 블록 스킨, UI 모두 고양이 컨셉
- 테트로미노: 고양이 얼굴, 발바닥, 꼬리 등 고양이 모양 블록
- 1인 플레이 모드
- 2인 로컬 대전 모드 (한 화면, 키보드 분리)
  - 플레이어 1: `W A S D` (이동/회전/낙하)
  - 플레이어 2: `I J K L` (이동/회전/낙하)
- 점수 시스템 & 레벨업
- 고양이 효과음 & 애니메이션

## 코딩 규칙

- 클래스: PascalCase
- 함수/변수: camelCase
- UI 텍스트: 한국어 + 이모지
- 테트로미노 관련 상수: UPPER_SNAKE_CASE

## 파일 구조

```
project/
├── index.html
├── style.css
├── game.js        ← 메인 게임 로직
├── tetromino.js   ← 테트로미노 정의 (고양이 모양)
└── CLAUDE.md
```

#!/bin/bash

PROGRESS_FILE="$(dirname "$0")/../progress.json"
STAGE=$(python3 -c "import json; d=json.load(open('$PROGRESS_FILE')); print(d['current_stage'])")
COMPLETED=$(python3 -c "import json; d=json.load(open('$PROGRESS_FILE')); print(len(d['completed_stages']))")

clear

echo ""
echo "╔══════════════════════════════════════════════════════╗"
echo "║        🏰  Claude Code 던전 마스터 튜토리얼  🏰        ║"
echo "╚══════════════════════════════════════════════════════╝"
echo ""

# 진행도 바
TOTAL=7
BAR=""
for i in $(seq 1 $TOTAL); do
  if [ $i -le $COMPLETED ]; then
    BAR="${BAR}█"
  elif [ $i -eq $STAGE ]; then
    BAR="${BAR}▶"
  else
    BAR="${BAR}░"
  fi
done
echo "  진행도: [$BAR] $COMPLETED/$TOTAL 완료"
echo ""

case $STAGE in
  1)
    echo "  📍 현재 스테이지: Stage 01 - 기초 탐험"
    echo ""
    echo "  🎯 미션: game_bugs.py에 숨어있는 버그를 모두 찾아라!"
    echo ""
    echo "  💬 Claude에게 이렇게 말해보세요:"
    echo "     \"stages/01-basics/game_bugs.py 파일을 분석해줘\""
    echo ""
    echo "  📖 힌트: 버그가 총 5개 숨어있습니다"
    ;;
  2)
    echo "  📍 현재 스테이지: Stage 02 - CLAUDE.md"
    echo ""
    echo "  🎯 미션: Claude가 이 프로젝트를 기억하게 만들어라!"
    echo ""
    echo "  💬 Claude에게 이렇게 말해보세요:"
    echo "     \"이 프로젝트에 맞는 CLAUDE.md를 만들어줘\""
    ;;
  3)
    echo "  📍 현재 스테이지: Stage 03 - 스킬"
    echo ""
    echo "  🎯 미션: /commit 스킬을 사용하고 나만의 스킬을 만들어라!"
    echo ""
    echo "  💬 Claude에게 이렇게 말해보세요:"
    echo "     \"/commit\""
    ;;
  4)
    echo "  📍 현재 스테이지: Stage 04 - Hooks"
    echo ""
    echo "  🎯 미션: 파일 저장 시 자동으로 실행되는 훅을 설정하라!"
    echo ""
    echo "  💬 Claude에게 이렇게 말해보세요:"
    echo "     \"Python 파일 수정할 때마다 문법 체크하는 훅 만들어줘\""
    ;;
  5)
    echo "  📍 현재 스테이지: Stage 05 - MCP"
    echo ""
    echo "  🎯 미션: 외부 도구를 Claude에 연결하라!"
    echo ""
    echo "  💬 Claude에게 이렇게 말해보세요:"
    echo "     \"GitHub MCP 서버 연결하는 방법 알려줘\""
    ;;
  6)
    echo "  📍 현재 스테이지: Stage 06 - 서브에이전트"
    echo ""
    echo "  🎯 미션: 전문 에이전트에게 작업을 위임하라!"
    echo ""
    echo "  💬 Claude에게 이렇게 말해보세요:"
    echo "     \"/explore 게임 코드 전체를 분석해줘\""
    ;;
  7)
    echo "  📍 현재 스테이지: Stage 07 - 플러그인"
    echo ""
    echo "  🎯 미션: superpowers 플러그인을 설치하라!"
    echo ""
    echo "  💬 Claude에게 이렇게 말해보세요:"
    echo "     \"superpowers 플러그인 설치해줘\""
    ;;
  *)
    echo "  🎉 모든 스테이지 완료! 던전 마스터가 되셨습니다!"
    ;;
esac

echo ""
echo "  ────────────────────────────────────────────────────"
echo "  💡 다음 스테이지로: \"다음 스테이지로 넘어갈게\" 라고 말하세요"
echo "  📚 상세 가이드:     \"이 스테이지 자세히 설명해줘\" 라고 말하세요"
echo "══════════════════════════════════════════════════════"
echo ""

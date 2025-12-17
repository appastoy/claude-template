# Claude Code Template

Claude Code의 Skill과 Subagent를 쉽게 생성할 수 있는 템플릿 저장소입니다.

## 개요

이 템플릿은 Claude Code를 확장하기 위한 두 가지 핵심 도구를 제공합니다:

| 도구 | 설명 |
|------|------|
| **skill-creator** | Claude Code 스킬 생성 도구 |
| **subagent-creator** | Claude Code 서브에이전트 생성 도구 |

## 사용 방법

### 1. 템플릿 복제

```bash
git clone https://github.com/appastoy/claude-template.git
cd claude-template
```

### 2. 스킬 생성하기

Claude Code에서 다음과 같이 요청하면 `skill-creator`가 자동으로 호출됩니다:

```
새로운 스킬을 만들어줘: Git 커밋 메시지 작성을 도와주는 스킬
```

또는 직접 스킬을 참조하여 요청할 수 있습니다:

```
skill-creator를 사용해서 JSON을 TypeScript 타입으로 변환하는 스킬을 만들어줘
```

### 3. 서브에이전트 생성하기

Claude Code에서 다음과 같이 요청합니다:

```
코드 리뷰를 전문으로 하는 서브에이전트를 만들어줘
```

## 스킬 vs 서브에이전트

| 특성 | Skill | Subagent |
|------|-------|----------|
| **목적** | 전문 지식을 기능으로 패키징 | 특정 작업을 처리하는 AI 어시스턴트 |
| **컨텍스트** | 메인 대화와 공유 | 별도의 컨텍스트 윈도우 |
| **구조** | `SKILL.md` + 지원 파일 | 단일 `.md` 파일 |
| **저장 위치** | `.claude/skills/` | `.claude/agents/` |
| **사용 사례** | PDF 처리, 데이터 변환, 코드 생성 | 코드 리뷰어, 디버거, 데이터 분석가 |

## 기능

### skill-creator

- SKILL.md 템플릿 자동 생성
- 영어/한국어 이중 언어 지원
- 유효성 검사 스크립트 제공
- allowed-tools 설정 지원

### subagent-creator

- Subagent 템플릿 자동 생성
- YAML frontmatter 구성 지원
- 모델 선택 (sonnet, opus, haiku)
- 도구 접근 권한 설정
- 유효성 검사 스크립트 제공

## 참고 문서

- [Claude Code Skills 공식 문서](https://code.claude.com/docs/en/skills)
- [Claude Code Subagents 공식 문서](https://code.claude.com/docs/en/sub-agents)

## 라이선스

MIT License - 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

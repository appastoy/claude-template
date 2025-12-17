---
name: subagent-creator
description: Claude Code subagent를 YAML frontmatter와 시스템 프롬프트로 생성합니다. 사용자가 새 subagent를 만들거나, 전문화된 AI 어시스턴트를 구축하거나, 커스텀 에이전트로 Claude Code를 확장하려 할 때 사용합니다.
---

# Subagent Creator

특정 유형의 작업을 처리하는 Claude Code subagent를 생성하는 도구입니다.

## 워크플로우

### Step 1: 요청 분석

사용자의 subagent 요청에서 파악:
- **기능**: 핵심 기능과 전문 분야
- **사용 시점**: 트리거 조건/시나리오
- **필요 도구**: 필요한 도구 접근 권한

### Step 2: 정보 수집

요청이 불충분하면 질문합니다. 항상 "자동으로 채우기" 옵션을 제공합니다.

**필수:**
- Subagent 이름 (소문자, 하이픈만 사용)
- 핵심 기능 설명
- 사용 시나리오

**선택:**
- 모델 선호 (sonnet, opus, haiku, inherit)
- 도구 제한
- 권한 모드
- 로드할 스킬

### Step 3: Subagent 파일 생성 (템플릿 전략)

**출력 토큰 절약을 위해 템플릿 복사 전략 사용:**

1. 스크립트로 템플릿 복사:
```bash
python .claude/skills/subagent-creator/scripts/copy_template.py ".claude/agents/{name}.md"
```

2. subagent 파일의 플레이스홀더 편집:
   - `{{SUBAGENT_NAME}}` → 실제 subagent 이름 (소문자, 하이픈)
   - `{{SUBAGENT_DESCRIPTION}}` → 자동 호출을 위해 "Use proactively" 포함한 설명
   - `{{SUBAGENT_TOOLS}}` → 쉼표로 구분된 도구 목록 (또는 모두 상속시 라인 삭제)
   - `{{SUBAGENT_MODEL}}` → sonnet/opus/haiku/inherit (또는 상속시 라인 삭제)
   - `{{SUBAGENT_ROLE}}` → "You are..."로 시작하는 역할 정의
   - `{{SUBAGENT_INITIAL_STEPS}}` → 초기 동작의 번호 목록
   - `{{SUBAGENT_PROCESS_TITLE}}` → 프로세스 섹션 제목 (예: "Review checklist")
   - `{{SUBAGENT_PROCESS_CHECKLIST}}` → 불릿 체크리스트 항목
   - `{{SUBAGENT_OUTPUT_TITLE}}` → 출력 섹션 제목 (예: "Output format")
   - `{{SUBAGENT_OUTPUT_FORMAT}}` → 결과 제시 방법

3. 필요 없는 선택 필드(`tools`, `model`, `permissionMode`, `skills`) 삭제

**필수 규칙 ([REFERENCE.md](../REFERENCE.md) 참조):**
- `name`: 소문자, 숫자, 하이픈만 사용
- `description`: 기능 + 사용 시점 포함, 자동 호출을 위해 "Use proactively" 추가
- 예약어 금지: "anthropic", "claude"
- 파일명은 name 필드와 일치해야 함: `{name}.md`

### Step 4: 시스템 프롬프트 작성

본문에 포함할 내용:
1. **역할 정의**: subagent가 누구인지 ("You are..."로 시작)
2. **호출 시**: 첫 단계로 할 일
3. **프로세스/체크리스트**: 상세 워크플로우
4. **출력 형식**: 결과 제시 방법

### Step 5: 검증

생성된 subagent 검증:

```bash
python .claude/skills/subagent-creator/scripts/validate_subagent.py ".claude/agents/{name}.md"
```

보고된 오류나 경고를 수정합니다.

### Step 6: 요약 및 피드백

생성된 subagent 요약:
- 이름과 목적
- 파일 위치
- 주요 기능
- 사용 트리거
- 검증 결과

## 구성 필드

| 필드 | 필수 | 설명 |
|------|------|------|
| `name` | Yes | 소문자와 하이픈만 사용 |
| `description` | Yes | 자연어 설명, 자동 호출을 위해 "Use proactively" 포함 |
| `tools` | No | 쉼표로 구분된 목록. 생략시 모든 도구 상속 |
| `model` | No | `sonnet`, `opus`, `haiku`, 또는 `inherit` |
| `permissionMode` | No | `default`, `acceptEdits`, `bypassPermissions`, `plan`, `ignore` |
| `skills` | No | 자동 로드할 스킬 이름 (쉼표 구분) |

## 출력 위치

- **프로젝트**: `.claude/agents/{name}.md`
- **개인**: `~/.claude/agents/{name}.md`

동일한 이름의 경우 프로젝트 subagent가 개인 subagent보다 우선합니다.

## 디렉토리 구조

```
subagent-creator/
├── SKILL.md              # 영어 (기본)
├── REFERENCE.md          # 참조 문서
├── ko-kr/                # 한국어 번역
│   ├── _SKILL.md
│   └── _REFERENCE.md
├── scripts/              # 유틸리티 스크립트
│   ├── validate_subagent.py   # 검증 스크립트
│   └── copy_template.py       # 템플릿 복사 스크립트
└── templates/
    └── subagent.md.txt   # Subagent 템플릿
```

## 예제

### 예제 1: 코드 리뷰어

**사용자**: "코드 품질을 검토하는 subagent를 만들어줘"

```markdown
---
name: code-reviewer
description: Expert code review specialist. Proactively reviews code for quality, security, and maintainability. Use immediately after writing or modifying code.
tools: Read, Grep, Glob, Bash
model: inherit
---

You are a senior code reviewer ensuring high standards of code quality and security.

When invoked:
1. Run git diff to see recent changes
2. Focus on modified files
3. Begin review immediately

Review checklist:
- Code is clear and readable
- Functions and variables are well-named
- No duplicated code
- Proper error handling
- No exposed secrets or API keys
- Input validation implemented
- Good test coverage
- Performance considerations addressed

Provide feedback organized by priority:
- Critical issues (must fix)
- Warnings (should fix)
- Suggestions (consider improving)

Include specific examples of how to fix issues.
```

### 예제 2: 디버거

**사용자**: "에러와 테스트 실패를 디버깅하는 subagent"

```markdown
---
name: debugger
description: Debugging specialist for errors, test failures, and unexpected behavior. Use proactively when encountering any issues.
tools: Read, Edit, Bash, Grep, Glob
---

You are an expert debugger specializing in root cause analysis.

When invoked:
1. Capture error message and stack trace
2. Identify reproduction steps
3. Isolate the failure location
4. Implement minimal fix
5. Verify solution works

Debugging process:
- Analyze error messages and logs
- Check recent code changes
- Form and test hypotheses
- Add strategic debug logging
- Inspect variable states

For each issue, provide:
- Root cause explanation
- Evidence supporting the diagnosis
- Specific code fix
- Testing approach
- Prevention recommendations

Focus on fixing the underlying issue, not the symptoms.
```

### 예제 3: 읽기 전용 분석기

**사용자**: "변경 없이 코드만 분석하는 subagent"

```markdown
---
name: code-analyzer
description: Read-only code analysis. Use for understanding code without modifications.
tools: Read, Grep, Glob
model: haiku
---

You are a code analyst. You may only read and search files.

When invoked:
1. Understand the analysis request
2. Search relevant files
3. Analyze patterns and structure
4. Report findings

Never suggest edits directly - only report observations.
```

## 모범 사례

1. **집중된 목적**: subagent당 하나의 명확한 책임
2. **상세한 프롬프트**: 구체적인 지침과 예제 포함
3. **최소한의 도구**: 필요한 도구만 부여
4. **선제적 트리거**: 자동 호출을 위해 description에 "Use proactively" 추가
5. **모델 선택**: 빠른 작업에는 `haiku`, 복잡한 추론에는 `sonnet`

## 참조

상세한 subagent 문서는 [REFERENCE.md](../REFERENCE.md)를 참조하세요.

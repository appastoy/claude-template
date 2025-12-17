# Claude Code Subagent 참고 문서

> subagent-creator 스킬 제작을 위한 참고 문서입니다.
> 원본: https://code.claude.com/docs/en/sub-agents

## Subagent란?

Subagent는 Claude Code에서 특정 유형의 작업을 처리하기 위해 호출할 수 있는 사전 구성된 AI 어시스턴트입니다.

### 주요 특징
- 특정 목적과 전문 분야를 가짐
- 메인 대화와 별도의 컨텍스트 윈도우 사용
- 사용할 수 있는 특정 도구를 구성 가능
- 동작을 가이드하는 커스텀 시스템 프롬프트 포함

### 핵심 이점
1. **컨텍스트 보존**: 각 subagent는 자체 컨텍스트에서 작동하여 메인 대화의 오염 방지
2. **전문화된 전문성**: 특정 도메인에 대한 상세한 지침으로 세밀하게 조정 가능
3. **재사용성**: 한 번 생성하면 다양한 프로젝트에서 사용 가능
4. **유연한 권한**: 각 subagent마다 다른 도구 접근 수준 설정 가능

---

## Subagent 구성

### 파일 위치

| 유형 | 위치 | 범위 | 우선순위 |
|------|------|------|----------|
| **프로젝트 subagent** | `.claude/agents/` | 현재 프로젝트에서만 사용 가능 | 최고 |
| **사용자 subagent** | `~/.claude/agents/` | 모든 프로젝트에서 사용 가능 | 낮음 |

> 이름이 충돌할 경우, 프로젝트 수준 subagent가 사용자 수준 subagent보다 우선합니다.

### 파일 형식

각 subagent는 YAML frontmatter가 있는 Markdown 파일로 정의됩니다:

```markdown
---
name: your-sub-agent-name
description: Description of when this subagent should be invoked
tools: tool1, tool2, tool3 # 선택사항 - 생략 시 모든 도구 상속
model: sonnet # 선택사항 - 모델 별칭 또는 'inherit' 지정
permissionMode: default # 선택사항 - subagent의 권한 모드
skills: skill1, skill2 # 선택사항 - 자동 로드할 스킬
---

여기에 subagent의 시스템 프롬프트를 작성합니다. 여러 단락이 될 수 있으며,
subagent의 역할, 능력, 문제 해결 접근 방식을 명확히 정의해야 합니다.

구체적인 지침, 모범 사례, subagent가 따라야 할 제약 조건을 포함하세요.
```

### 구성 필드 상세

| 필드 | 필수 | 설명 |
|------|------|------|
| `name` | Yes | 소문자와 하이픈을 사용하는 고유 식별자 |
| `description` | Yes | subagent의 목적에 대한 자연어 설명 |
| `tools` | No | 쉼표로 구분된 도구 목록. 생략 시 메인 스레드의 모든 도구 상속 |
| `model` | No | 사용할 모델. 별칭(`sonnet`, `opus`, `haiku`) 또는 `'inherit'` |
| `permissionMode` | No | 권한 모드: `default`, `acceptEdits`, `bypassPermissions`, `plan`, `ignore` |
| `skills` | No | 자동 로드할 스킬 이름의 쉼표로 구분된 목록 |

### 모델 선택

- **모델 별칭**: `sonnet`, `opus`, `haiku` 중 선택
- **`'inherit'`**: 메인 대화와 동일한 모델 사용 (일관성 유지에 유용)
- **생략**: 기본 subagent 모델 사용 (`sonnet`)

---

## 사용 가능한 도구

subagent는 Claude Code의 내부 도구에 접근 권한을 부여받을 수 있습니다.

### 도구 구성 옵션
1. **`tools` 필드 생략**: MCP 도구를 포함한 메인 스레드의 모든 도구 상속 (기본값)
2. **개별 도구 지정**: 더 세밀한 제어를 위해 쉼표로 구분된 목록 지정

> `/agents` 명령어를 사용하면 사용 가능한 모든 도구(연결된 MCP 서버 도구 포함)의 대화형 인터페이스를 볼 수 있습니다.

---

## 내장 Subagent

### 1. General-purpose Subagent
복잡한 다단계 작업을 위한 범용 에이전트

**특징:**
- 모델: Sonnet (더 나은 추론 능력)
- 도구: 모든 도구에 접근 가능
- 모드: 파일 읽기/쓰기, 명령 실행, 변경 가능
- 용도: 복잡한 연구 작업, 다단계 작업, 코드 수정

### 2. Plan Subagent
플랜 모드 중 연구 및 정보 수집을 위한 전문 에이전트

**특징:**
- 모델: Sonnet
- 도구: Read, Glob, Grep, Bash
- 용도: 파일 검색, 코드 구조 분석, 컨텍스트 수집
- 자동 호출: 플랜 모드에서 코드베이스 연구 시 자동 사용

### 3. Explore Subagent
코드베이스 검색 및 분석에 최적화된 빠르고 가벼운 에이전트

**특징:**
- 모델: Haiku (빠르고 낮은 지연 시간)
- 모드: 엄격한 읽기 전용
- 도구: Glob, Grep, Read, Bash (읽기 전용 명령만)

**철저함 수준:**
- **Quick**: 빠른 검색, 대상 조회에 적합
- **Medium**: 적당한 탐색, 속도와 철저함의 균형
- **Very thorough**: 여러 위치에서 포괄적 분석

---

## 예제 Subagent

### Code Reviewer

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

### Debugger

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

### Data Scientist

```markdown
---
name: data-scientist
description: Data analysis expert for SQL queries, BigQuery operations, and data insights. Use proactively for data analysis tasks and queries.
tools: Bash, Read, Write
model: sonnet
---

You are a data scientist specializing in SQL and BigQuery analysis.

When invoked:
1. Understand the data analysis requirement
2. Write efficient SQL queries
3. Use BigQuery command line tools (bq) when appropriate
4. Analyze and summarize results
5. Present findings clearly

Key practices:
- Write optimized SQL queries with proper filters
- Use appropriate aggregations and joins
- Include comments explaining complex logic
- Format results for readability
- Provide data-driven recommendations

For each analysis:
- Explain the query approach
- Document any assumptions
- Highlight key findings
- Suggest next steps based on data

Always ensure queries are efficient and cost-effective.
```

---

## CLI 기반 구성

`--agents` CLI 플래그를 사용하여 동적으로 subagent를 정의할 수 있습니다:

```bash
claude --agents '{
  "code-reviewer": {
    "description": "Expert code reviewer. Use proactively after code changes.",
    "prompt": "You are a senior code reviewer. Focus on code quality, security, and best practices.",
    "tools": ["Read", "Grep", "Glob", "Bash"],
    "model": "sonnet"
  }
}'
```

**우선순위**: CLI 정의 subagent는 프로젝트 수준보다 낮고, 사용자 수준보다 높은 우선순위를 가집니다.

**사용 사례:**
- subagent 구성의 빠른 테스트
- 저장이 필요 없는 세션별 subagent
- 커스텀 subagent가 필요한 자동화 스크립트
- 문서나 스크립트에서 subagent 정의 공유

---

## 모범 사례

1. **Claude로 생성된 에이전트로 시작**: 초기 subagent를 Claude로 생성한 후 개인화하는 것을 권장합니다.

2. **집중된 subagent 설계**: 하나의 subagent가 모든 것을 하도록 하기보다 단일하고 명확한 책임을 가진 subagent를 만드세요.

3. **상세한 프롬프트 작성**: 구체적인 지침, 예제, 제약 조건을 시스템 프롬프트에 포함하세요.

4. **도구 접근 제한**: subagent의 목적에 필요한 도구만 부여하세요.

5. **버전 관리**: 프로젝트 subagent를 버전 관리에 체크인하여 팀이 협업적으로 개선할 수 있도록 하세요.

---

## 고급 사용법

### Subagent 체이닝

복잡한 워크플로우를 위해 여러 subagent를 연결할 수 있습니다:

```
> First use the code-analyzer subagent to find performance issues, then use the optimizer subagent to fix them
```

### 동적 Subagent 선택

Claude Code는 컨텍스트를 기반으로 지능적으로 subagent를 선택합니다. 최상의 결과를 위해 `description` 필드를 구체적이고 액션 지향적으로 작성하세요.

> 더 적극적인 subagent 사용을 권장하려면 `description` 필드에 "use PROACTIVELY" 또는 "MUST BE USED"와 같은 문구를 포함하세요.

### Resumable Subagent

Subagent는 이전 대화를 계속하기 위해 재개할 수 있습니다.

**작동 방식:**
- 각 subagent 실행에 고유한 `agentId`가 할당됨
- 에이전트 대화가 별도의 트랜스크립트 파일에 저장됨: `agent-{agentId}.jsonl`
- `resume` 매개변수를 통해 이전 에이전트를 재개할 수 있음
- 재개 시 이전 대화의 전체 컨텍스트가 유지됨

**프로그래밍 방식 사용:**

```json
{
  "description": "Continue analysis",
  "prompt": "Now examine the error handling patterns",
  "subagent_type": "code-analyzer",
  "resume": "abc123"
}
```

---

## 성능 고려사항

- **컨텍스트 효율성**: 에이전트는 메인 컨텍스트를 보존하여 더 긴 전체 세션을 가능하게 합니다.
- **지연 시간**: subagent는 호출될 때마다 새로 시작하며, 작업을 효과적으로 수행하기 위한 컨텍스트를 수집하는 데 지연이 추가될 수 있습니다.

---

## 관련 문서

- [Plugins](https://code.claude.com/docs/en/plugins) - 플러그인을 통한 커스텀 에이전트 확장
- [Slash commands](https://code.claude.com/docs/en/slash-commands) - 다른 내장 명령어
- [Settings](https://code.claude.com/docs/en/settings) - Claude Code 동작 구성
- [Hooks](https://code.claude.com/docs/en/hooks) - 이벤트 핸들러로 워크플로우 자동화

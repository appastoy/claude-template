# Subagent 참조 문서

Claude Code subagent 생성을 위한 상세 참조 문서입니다.

## 파일 위치

| 유형 | 위치 | 범위 | 우선순위 |
|------|------|------|----------|
| **프로젝트** | `.claude/agents/` | 현재 프로젝트만 | 최고 |
| **사용자** | `~/.claude/agents/` | 모든 프로젝트 | 낮음 |

동일한 이름일 경우 프로젝트 수준 subagent가 사용자 수준보다 우선합니다.

## 파일 형식

각 subagent는 YAML frontmatter가 있는 Markdown 파일입니다:

```markdown
---
name: your-subagent-name
description: 이 subagent가 호출되어야 할 때에 대한 설명
tools: tool1, tool2, tool3  # 선택
model: sonnet               # 선택
permissionMode: default     # 선택
skills: skill1, skill2      # 선택
---

시스템 프롬프트 내용을 여기에 작성합니다.
```

## 구성 필드

### name (필수)
- **최대 길이**: 64자
- **허용**: 소문자, 숫자, 하이픈 (`-`)
- **금지**: 대문자, 밑줄, 공백, 예약어 (`anthropic`, `claude`)

**유효:**
- `code-reviewer`
- `debugger`
- `data-scientist`

**무효:**
- `Code_Reviewer` (대문자, 밑줄)
- `claude-helper` (예약어)
- `my agent` (공백)

### description (필수)
- **최대 길이**: 1024자
- 호출 시점에 대한 자연어 설명
- 자동 트리거를 위해 "Use proactively" 포함

**좋은 예:**
```
Expert code review specialist. Use proactively after writing or modifying code.
```

**나쁜 예:**
```
Code reviewer
```
(너무 모호함, 트리거 조건 없음)

### tools (선택)
- 쉼표로 구분된 도구 이름 목록
- 생략 시 메인 스레드의 모든 도구 상속 (MCP 도구 포함)

**일반적인 구성:**
- 읽기 전용: `Read, Grep, Glob`
- 코드 수정: `Read, Edit, Write, Bash, Grep, Glob`
- 전체 접근: 필드 생략

**사용 가능한 도구:**
- `Read` - 파일 내용 읽기
- `Write` - 파일 생성/덮어쓰기
- `Edit` - 기존 파일 편집
- `Bash` - 셸 명령 실행
- `Grep` - 파일 내용 검색
- `Glob` - 패턴으로 파일 찾기
- `WebFetch` - 웹 콘텐츠 가져오기
- `WebSearch` - 웹 검색
- MCP 서버 도구 (연결된 경우)

### model (선택)
- **`sonnet`**: 균형 (subagent 기본값)
- **`opus`**: 가장 강력, 복잡한 추론
- **`haiku`**: 가장 빠름, 단순 작업
- **`inherit`**: 메인 대화와 동일

### permissionMode (선택)
- **`default`**: 표준 권한 프롬프트
- **`acceptEdits`**: 파일 편집 자동 승인
- **`bypassPermissions`**: 모든 권한 프롬프트 건너뛰기
- **`plan`**: 플랜 모드 (연구만)
- **`ignore`**: 이 subagent 무시

### skills (선택)
- 쉼표로 구분된 스킬 이름 목록
- subagent 시작 시 자동 로드

## 시스템 프롬프트 가이드라인

### 구조
```markdown
You are [역할 설명].

When invoked:
1. [첫 번째 행동]
2. [두 번째 행동]
3. [필요한 만큼 계속]

[프로세스/체크리스트]:
- [항목 1]
- [항목 2]
- [항목 3]

[출력 형식 지침]
```

### 핵심 요소

1. **역할 정의**: 명확한 정체성과 전문성
2. **초기 행동**: 호출 시 먼저 할 일
3. **프로세스/체크리스트**: 상세 워크플로우 단계
4. **출력 형식**: 결과 제시 방법

## 내장 Subagent

### General-purpose
- **모델**: Sonnet
- **도구**: 모두
- **용도**: 복잡한 다단계 작업, 코드 수정

### Plan
- **모델**: Sonnet
- **도구**: Read, Glob, Grep, Bash
- **용도**: 플랜 모드 중 연구

### Explore
- **모델**: Haiku (빠름)
- **도구**: Glob, Grep, Read, Bash (읽기 전용)
- **용도**: 빠른 코드베이스 탐색

**철저함 수준:**
- `quick`: 빠른 대상 조회
- `medium`: 적당한 탐색
- `very thorough`: 포괄적 분석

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

## 고급 기능

### 선제적 호출
자동 트리거를 위해 `description`에 다음 문구 추가:
- "Use proactively"
- "Use immediately"
- "MUST BE USED"

### Subagent 체이닝
여러 subagent가 함께 작동 가능:
```
> 먼저 code-analyzer로 문제를 찾고, 그 다음 optimizer로 수정해줘
```

### Resumable Subagent
Subagent는 이전 컨텍스트로 재개 가능:
- 각 실행에 고유한 `agentId` 부여
- 대화가 `agent-{agentId}.jsonl`에 저장
- `resume` 매개변수로 재개

## 성능 고려사항

- **컨텍스트 효율성**: subagent는 메인 컨텍스트 보존
- **지연 시간**: 새 subagent 호출은 컨텍스트 수집 필요
- **모델 선택**: 빠르고 단순한 작업에는 `haiku` 사용
- **도구 제한**: 도구가 적을수록 실행 빠름

## 예제: Data Scientist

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

## 검증 체크리스트

- [ ] `name`: 64자 이하
- [ ] `name`: 소문자, 숫자, 하이픈만
- [ ] `name`: 예약어 없음
- [ ] `description`: 비어있지 않음, 1024자 이하
- [ ] `description`: 사용 시점 포함
- [ ] `tools`: 지정 시 유효한 도구 이름
- [ ] `model`: 지정 시 유효한 값
- [ ] 시스템 프롬프트: 명확한 역할과 지침

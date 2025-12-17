# Agent Skills - Claude Code 공식 문서

> 이 문서는 skill-creator 스킬 개발을 위한 참고 자료입니다.

> 출처: https://code.claude.com/docs/en/skills

---

## 1. 스킬 개요

Agent Skills는 전문 지식을 발견 가능한 기능으로 패키징합니다. 각 Skill은 `SKILL.md` 파일과 선택적 지원 파일로 구성됩니다.

### 호출 방식

- **모델 호출(model-invoked)**: Claude가 요청과 설명을 기반으로 자율적으로 사용 시점 결정
- 사용자가 명시적으로 `/command`를 입력하는 슬래시 명령과 다름

---

## 2. 스킬 저장 위치

| 유형 | 경로 | 용도 |
|------|------|------|
| **Personal** | `~/.claude/skills/skill-name/` | 개인 워크플로우, 실험적 스킬 |
| **Project** | `.claude/skills/skill-name/` | 팀 공유, 프로젝트별 전문 지식 |
| **Plugin** | 플러그인에 번들됨 | 플러그인 설치 시 자동 제공 |

---

## 3. SKILL.md 작성 규칙

### 기본 구조

```markdown
---
name: your-skill-name
description: Brief description of what this Skill does and when to use it
---

# Your Skill Name

## Instructions
Provide clear, step-by-step guidance for Claude.

## Examples
Show concrete examples of using this Skill.
```

### 필드 요구사항

| 필드 | 규칙 | 제한 |
|------|------|------|
| `name` | 소문자, 숫자, 하이픈만 사용 | 최대 64자 |
| `description` | 기능과 사용 시점 설명 | 최대 1024자 |
| `allowed-tools` | (선택) 사용 가능 도구 제한 | Read, Grep, Glob 등 |

### description 작성 가이드

**좋은 예:**
```yaml
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

**나쁜 예:**
```yaml
description: Helps with documents
```

---

## 4. 디렉토리 구조

### 단순 스킬 (단일 파일)

```
skill-name/
└── SKILL.md
```

### 복합 스킬 (다중 파일)

```
skill-name/
├── SKILL.md          # 필수
├── reference.md      # 선택적 문서
├── examples.md       # 선택적 예제
├── scripts/
│   └── helper.py     # 선택적 유틸리티
└── templates/
    └── template.txt  # 선택적 템플릿
```

---

## 5. allowed-tools 설정

도구 접근을 제한할 때 사용:

```markdown
---
name: safe-file-reader
description: Read files without making changes. Use when you need read-only file access.
allowed-tools: Read, Grep, Glob
---
```

- 지정 시: 해당 도구만 권한 요청 없이 사용 가능
- 미지정 시: 표준 권한 모델에 따라 도구 사용 권한 요청

---

## 6. 예제 템플릿

### Simple Skill

```markdown
---
name: generating-commit-messages
description: Generates clear commit messages from git diffs. Use when writing commit messages or reviewing staged changes.
---

# Generating Commit Messages

## Instructions
1. Run `git diff --staged` to see changes
2. I'll suggest a commit message with:
   - Summary under 50 characters
   - Detailed description
   - Affected components

## Best practices
- Use present tense
- Explain what and why, not how
```

### Skill with Tool Permissions

```markdown
---
name: code-reviewer
description: Review code for best practices and potential issues. Use when reviewing code, checking PRs, or analyzing code quality.
allowed-tools: Read, Grep, Glob
---

# Code Reviewer

## Review checklist
1. Code organization and structure
2. Error handling
3. Performance considerations
4. Security concerns
5. Test coverage

## Instructions
1. Read the target files using Read tool
2. Search for patterns using Grep
3. Find related files using Glob
4. Provide detailed feedback on code quality
```

### Multi-file Skill

**SKILL.md:**
```markdown
---
name: pdf-processing
description: Extract text, fill forms, merge PDFs. Use when working with PDF files, forms, or document extraction. Requires pypdf and pdfplumber packages.
---

# PDF Processing

## Quick start

Extract text:
```python
import pdfplumber
with pdfplumber.open("doc.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```

For form filling, see [FORMS.md](FORMS.md).
For detailed API reference, see [REFERENCE.md](REFERENCE.md).

## Requirements

Packages must be installed in your environment:
```bash
pip install pypdf pdfplumber
```
```

---

## 7. 검증 체크리스트

### YAML 검증
- [ ] 1행에 `---` 시작
- [ ] Markdown 콘텐츠 전에 `---` 종료
- [ ] 탭 사용 금지, 올바른 들여쓰기
- [ ] 특수 문자가 포함된 문자열은 인용

### 파일 경로
- [ ] 슬래시(Unix 스타일) 사용: `scripts/helper.py`
- [ ] Windows 스타일 금지: `scripts\helper.py`

### 스크립트
- [ ] 실행 권한 설정: `chmod +x scripts/*.py`

---

## 8. Best Practices

### 스킬 집중화
- **좋음**: PDF 양식 채우기, Excel 데이터 분석, Git 커밋 메시지
- **너무 광범위**: 문서 처리 (별도 스킬로 분리)

### description 명확화
```yaml
# 명확함
description: Analyze Excel spreadsheets, create pivot tables, and generate charts. Use when working with Excel files, spreadsheets, or analyzing tabular data in .xlsx format.

# 모호함
description: For files
```

### 충돌 방지
고유한 트리거 용어 사용:
```yaml
# Skill 1
description: Analyze sales data in Excel files and CRM exports. Use for sales reports, pipeline analysis, and revenue tracking.

# Skill 2
description: Analyze log files and system metrics data. Use for performance monitoring, debugging, and system diagnostics.
```

---

## 9. 트러블슈팅

| 문제 | 확인 사항 |
|------|-----------|
| 스킬이 사용되지 않음 | description 구체성, YAML 유효성, 파일 위치 |
| 스킬 오류 | 의존성 설치, 스크립트 권한, 파일 경로 |
| 스킬 충돌 | description에 고유 트리거 용어 사용 |

### 디버그 모드
```bash
claude --debug
```

---

## 10. 참고 링크

- [Authoring best practices](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
- [Agent Skills overview](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
- [Use Skills in the Agent SDK](https://docs.claude.com/en/docs/agent-sdk/skills)
- [Get started with Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/quickstart)

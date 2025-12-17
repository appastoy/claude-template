---
name: skill-creator
description: Claude Code 스킬을 생성합니다. SKILL.md 구조, 검증, Python 스크립트를 지원합니다. 사용자가 새 스킬을 만들거나, 워크플로우를 자동화하거나, 커스텀 기능을 구축하거나, Claude 기능을 확장하려 할 때 사용하세요.
---

# Skill Creator

Claude Code 스킬을 생성하는 도구입니다.

## Workflow

### Step 1: 요청 분석

사용자의 스킬 생성 요청에서 다음을 파악합니다:
- **무엇을 하는지**: 스킬의 핵심 기능
- **언제 사용해야 하는지**: 트리거 조건/상황

### Step 2: 정보 수집

요청이 불충분하면 사용자에게 질문합니다. 반드시 "적당히 채워주세요" 옵션도 제공합니다.

**필수 정보:**
- 스킬 이름 (소문자, 숫자, 하이픈만)
- 핵심 기능 설명
- 사용 시나리오

**선택 정보:**
- 추가 문서 필요 여부
- 스크립트 필요 여부
- 특수 요구사항

### Step 3: SKILL.md 생성 (템플릿 전략)

**출력 토큰 절약을 위한 템플릿 복사 전략 사용:**

1. 스크립트로 템플릿 복사:
```bash
python .claude/skills/skill-creator/scripts/copy_template.py ".claude/skills/{skill-name}"
```

2. 영어 `SKILL.md` 먼저 수정:
   - `{{SKILL_NAME}}` → 실제 스킬 이름
   - `{{SKILL_DESCRIPTION}}` → 영어 설명
   - `{{SKILL_TITLE}}` → 스킬 제목
   - `{{SKILL_INTRODUCTION}}` → 소개 텍스트
   - `{{SKILL_INSTRUCTIONS}}` → 단계별 지침
   - `{{SKILL_EXAMPLES}}` → 사용 예시

3. 그 다음 한국어 버전 `ko-kr/_SKILL.md` 생성:
   - 동일한 placeholder, 내용은 한국어로
   - `{{SKILL_DESCRIPTION}}`은 반드시 한국어로 작성

4. 필요시 `allowed-tools` 필드 추가 (description 줄 다음에)

**필수 규칙 ([REFERENCE.md](REFERENCE.md) 참조):**
- `name`: 64자 이하, 소문자/숫자/하이픈만
- `description`: 1024자 이하, 기능 + 사용 시점 포함
- 본문: 5k 토큰 미만 권장
- 예약어 금지: "anthropic", "claude"
- XML 태그 금지

**allowed-tools 고려:**
- 스킬 요청을 분석하여 실행 시 필요한 도구 파악
- 읽기 전용 또는 제한된 스킬에는 `allowed-tools` 필드 추가
- 예시: 분석용 `Read, Grep, Glob`, 수정용 `Read, Edit, Write, Glob`

**이중 언어 참고:**
- 영어: 루트에 `SKILL.md`, 한국어: `ko-kr/_SKILL.md`
- 한국어 `description`은 반드시 한국어로 작성
- `scripts/` 폴더는 공유 (복제하지 않음)

### Step 4: 스크립트 고려

다음 경우 Python 스크립트 작성을 우선 고려합니다:
- 반복적인 파일 처리
- 외부 도구 호출
- 복잡한 데이터 변환
- 검증/유효성 검사

스크립트는 `scripts/` 디렉토리에 저장합니다.

### Step 5: 요약 및 피드백

생성된 스킬을 요약하여 설명합니다:
- 스킬 이름과 목적
- 생성된 파일 목록
- 주요 기능/지침 요약
- 사용 예시

피드백을 요청하고 수정사항을 반영합니다.

### Step 6: 완료

피드백이 없으면 스킬 생성을 종료합니다.

## 생성 위치

- **프로젝트용**: `.claude/skills/{skill-name}/`
- **개인용**: `~/.claude/skills/{skill-name}/`

## 디렉토리 구조 템플릿

```
{skill-name}/
├── SKILL.md              # 필수: 영어 (기본)
├── [REFERENCE.md]        # 선택: 영어 참조 문서
├── [ADVANCED.md]         # 선택: 고급 사용법
├── ko-kr/                # 한국어 번역 폴더 (_ prefix 사용)
│   ├── _SKILL.md         # 필수: 한국어 버전
│   └── [_REFERENCE.md]   # 선택: 한국어 참조 문서
├── scripts/              # 공유 유틸리티 스크립트
│   └── [script].py
└── templates/            # SKILL.md 템플릿 (skill-creator 전용)
    └── SKILL.md.txt      # 템플릿 파일
```

## 검증

스킬 생성 후 `scripts/validate_skill.py`로 검증합니다:

```bash
python scripts/validate_skill.py ".claude/skills/{skill-name}"
```

## Examples

### 예시 1: 간단한 스킬 요청

**사용자**: "Git 커밋 메시지 작성을 도와주는 스킬 만들어줘"

**응답**: 스킬 정보를 확인합니다.
- 이름: `git-commit-helper`
- 기능: Git 커밋 메시지 작성 지원
- 사용 시점: git commit 시, 변경사항 요약 필요 시

추가로 필요한 정보가 있나요? (없으면 적당히 채워드립니다)

### 예시 2: 상세한 스킬 요청

**사용자**: "API 응답을 파싱해서 TypeScript 타입으로 변환하는 스킬. JSON 응답을 붙여넣으면 자동으로 타입 생성"

**응답**: 충분한 정보입니다. 다음과 같이 생성합니다:
- 이름: `json-to-typescript`
- 기능: JSON을 TypeScript 타입/인터페이스로 변환
- 스크립트: `convert.py` (JSON 파싱 및 타입 생성)

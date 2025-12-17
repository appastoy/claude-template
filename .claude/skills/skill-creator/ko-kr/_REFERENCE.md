# Skill 작성 참조 문서

## 필수 필드 규칙

### name 필드
- **최대 길이**: 64자
- **허용 문자**: 소문자, 숫자, 하이픈(`-`)만
- **금지 사항**:
  - XML 태그 불가
  - 예약어 사용 불가: `anthropic`, `claude`
  - 대문자, 언더스코어, 공백 불가

**올바른 예시:**
- `git-commit-helper`
- `json-parser`
- `api-docs-generator`

**잘못된 예시:**
- `Git_Commit_Helper` (대문자, 언더스코어)
- `claude-helper` (예약어 포함)
- `my skill` (공백 포함)

### description 필드
- **최대 길이**: 1024자
- **필수 포함 내용**:
  1. 스킬이 하는 일 (What)
  2. 언제 사용해야 하는지 (When)
- **금지 사항**: XML 태그 불가

**좋은 예시:**
```
Extract text and tables from PDF files, fill forms, merge documents.
Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

**나쁜 예시:**
```
PDF 처리 도구
```
(언제 사용하는지 누락)

### allowed-tools 필드 (선택)
- **목적**: 스킬이 사용할 수 있는 도구 제한
- **형식**: 쉼표로 구분된 도구 이름 목록
- **사용 가능 도구**: Read, Grep, Glob, Edit, Write, Bash 등

**지정 시:**
- 나열된 도구만 추가 권한 요청 없이 사용 가능
- 샌드박스 실행 환경 제공

**미지정 시:**
- 표준 권한 모델 적용
- 도구별로 필요시 권한 요청

**예시:**
```yaml
---
name: safe-file-reader
description: Read files without making changes. Use when you need read-only file access.
allowed-tools: Read, Grep, Glob
---
```

**일반적인 사용 사례:**
- 읽기 전용 스킬: `allowed-tools: Read, Grep, Glob`
- 코드 리뷰 스킬: `allowed-tools: Read, Grep, Glob`
- 파일 수정 스킬: `allowed-tools: Read, Edit, Write, Glob`

## Progressive Disclosure 구조

### Level 1: 메타데이터 (~100 토큰)
- YAML frontmatter의 `name`과 `description`
- 항상 로드됨 → 간결하게 유지

### Level 2: 지침 (<5k 토큰)
- SKILL.md 본문
- 스킬 트리거 시 로드
- 핵심 지침만 포함

### Level 3+: 리소스 (무제한)
- 추가 마크다운 파일
- 스크립트, 템플릿
- 필요시에만 로드

## SKILL.md 템플릿

```yaml
---
name: {skill-name}
description: {기능 설명}. Use when {사용 시점/조건}.
---

# {Skill Name}

{간단한 소개}

## Instructions

{단계별 지침}

## Examples

{사용 예시}
```

## 파일 구조 권장사항

```
{skill-name}/
├── SKILL.md              # 필수: 영어 (5k 토큰 미만)
├── REFERENCE.md          # 선택: 영어 API 문서, 상세 규칙
├── ADVANCED.md           # 선택: 고급 기능
├── TROUBLESHOOTING.md    # 선택: 문제 해결
├── ko-kr/                # 한국어 번역 폴더 (_ prefix 사용)
│   ├── _SKILL.md         # 필수: 한국어 버전 (언더바 prefix)
│   ├── _REFERENCE.md     # 선택: 한국어 참조 문서
│   ├── _ADVANCED.md      # 선택: 한국어 고급 문서
│   └── _TROUBLESHOOTING.md # 선택: 한국어 문제 해결
├── examples/             # 선택: 예제 파일
│   ├── basic.md
│   └── advanced.md
└── scripts/              # 공유 유틸리티 (복제하지 않음)
    └── {script}.py
```

## 이중 언어 파일 규칙

- **기본**: 영어 버전은 루트 폴더에 위치
- **한국어**: `ko-kr/` 하위 폴더에 언더바(`_`) prefix로 저장
  - 예: `SKILL.md` → `ko-kr/_SKILL.md`
  - 언더바 prefix는 agent가 스킬 검색 시 중복 결과를 방지합니다
- `scripts/` 폴더는 공유, 복제하지 않음
- 두 버전은 동일한 구조 유지
- YAML frontmatter:
  - `name`: 영어 유지 (동일)
  - `description`: 한국어 버전은 한국어로 작성
- 본문 내용은 해당 언어로 번역

## 스크립트 활용 가이드

### 스크립트가 효율적인 경우
- 반복적인 파일 처리 (일괄 변환, 검색)
- 외부 CLI 도구 호출
- 복잡한 데이터 변환/파싱
- 유효성 검사/검증
- 시스템 정보 수집

### 스크립트 작성 규칙
- Python 스크립트 사용 (`.py`)
- `scripts/` 디렉토리에 저장
- argparse로 명확한 파라미터 정의
- 에러 핸들링 포함 (try/except)
- 출력은 구조화된 형식 (JSON 권장)

## 검증 체크리스트

- [ ] `name`: 64자 이하
- [ ] `name`: 소문자/숫자/하이픈만
- [ ] `name`: 예약어 미포함
- [ ] `description`: 비어있지 않음
- [ ] `description`: 1024자 이하
- [ ] `description`: 기능 + 사용 시점 포함
- [ ] `allowed-tools`: (선택) 지정 시 유효한 도구 이름
- [ ] SKILL.md 본문: 5k 토큰 미만
- [ ] XML 태그 미포함
- [ ] 파일 경로: 슬래시(Unix 스타일) 사용
- [ ] 스크립트: 실행 권한 설정 (`chmod +x scripts/*.py`)
- [ ] 이중 언어 파일: `SKILL.md`와 `ko-kr/_SKILL.md` 모두 존재
- [ ] 이중 언어 파일: ko-kr 파일에 언더바(`_`) prefix 사용
- [ ] 이중 언어 파일: 한국어 버전의 `description`은 한국어로 작성
- [ ] 이중 언어 파일: 두 버전의 구조 동일

# 튜토리얼: Manuscript Harness Kit 사용법

이 문서는 이 패키지를 처음 쓰는 사람이 처음부터 끝까지 따라갈 수 있도록 만든 **한글 단계별 가이드**입니다.

다루는 내용:

1. 패키지 구조 이해
2. 기본 설정
3. 프로젝트 시작
4. 문헌조사
5. 통계분석과 결과물 정리
6. 논문 초안 작성
7. 레퍼런스 점검과 팩트체크
8. 리뷰어 관점 점검
9. 저널 맞춤 제출 준비
10. Zotero / RIS 연동

## 1. 이 패키지는 무엇을 위한 것인가

이 패키지는 논문 하나를 그때그때 임시로 만드는 방식이 아니라,  
**재사용 가능한 논문작성 워크플로**를 만들기 위한 것입니다.

잘 맞는 상황:

- 임상연구 논문
- 후향적 코호트 연구
- 레지스트리 기반 연구
- 예측모델 논문
- 저널별 제출 형식까지 같이 맞춰야 하는 프로젝트

## 2. 최상위 폴더 구조

루트에는 대략 이런 구조가 있습니다.

```text
manuscript-harness-kit/
├── .agents/
├── plugins/
├── config/
├── scripts/
├── templates/
├── examples/
├── README.md
├── TUTORIAL.md
├── TUTORIAL_KO.md
└── PUBLISH_CHECKLIST.md
```

가장 중요한 폴더는 다음입니다.

- `.agents/skills/`
  - 단계별 스킬 모음
- `config/`
  - 프로젝트 설정, 저널 프로필
- `scripts/`
  - 프로젝트 초기화, 검증, 제출 체크리스트 생성
- `templates/`
  - 원고, 표, 분석계획 등의 시작 템플릿

## 3. 먼저 필요한 패키지 설치

패키지 루트에서 다음을 실행합니다.

```bash
python3 -m pip install -r requirements.txt
```

이 패키지는 현재 가벼운 YAML 의존성만 필요합니다.

## 4. 프로젝트 설정 파일 고르기

기본 시작점은:

- `config/project.example.yaml`

이 파일에서 먼저 수정할 항목:

- `project.slug`
- `project.title`
- `project.topic`
- `project.study_question`
- `data.primary_dataset`
- `data.dictionary`
- `data.metadata`
- `analysis.primary_outcome`
- `journal.profile`

실제 스타일 예시는 아래를 보면 됩니다.

- `examples/pneumonia_kqips.project.yaml`

## 5. 저널 프로필 선택

현재 예시로 들어 있는 프로필:

- `config/journals/ijs.yaml`
- `config/journals/generic-original-research.yaml`

### IJS로 진행할 때

`project.example.yaml`에서 저널 프로필을 그대로:

```yaml
journal:
  profile: "config/journals/ijs.yaml"
```

### 다른 저널로 바꾸고 싶을 때

1. `generic-original-research.yaml`를 복사
2. 새 파일명으로 저장
3. 아래를 수정
   - abstract 제한
   - 본문 제한
   - title page 필요 여부
   - highlights 필요 여부
   - figure/table 업로드 방식
   - citation style
4. 프로젝트 설정 파일에서 새 저널 프로필을 가리키도록 변경

즉, 특정 저널 하나에 하드코딩된 구조가 아니라  
**YAML 기반으로 저널을 교체**하도록 만들어 둔 패키지입니다.

직접 값만 넣어서 새 저널 프로필 골격을 만들 수도 있습니다.

```bash
python3 scripts/create_journal_profile.py "My Target Journal" \
  --double-blind \
  --highlights-required \
  --title-page-required \
  --figure-legends-separate \
  --figures-separate \
  --tables-separate
```

중요한 점:

- 이 스크립트는 사용자가 넣어준 값으로 저널 프로필 초안을 만드는 도구입니다
- 아직 저자 가이드라인을 웹에서 자동 수집해 완성하는 기능은 아닙니다

## 6. 새 논문 프로젝트 시작하기

패키지 루트에서:

```bash
python3 scripts/init_project.py config/project.example.yaml
```

그러면 아래 위치에 새 프로젝트가 만들어집니다.

```text
projects/<your-project-slug>/
```

생성되는 폴더:

- `analysis/`
- `manuscript/`
- `submission/`
- `references/`
- `reports/`
- `review/`
- `figures/`
- `tables/`
- `config/`

자동으로 들어가는 시작 파일:

- `manuscript/manuscript.md`
- `tables/tables.md`
- `analysis/analysis_plan.md`
- `review/review_log_ko.md`
- `submission/journal_notes.md`
- `project.snapshot.yaml`

## 7. 권장 작업 순서

이 패키지는 다음 순서를 권장합니다.

1. `literature-scout`
2. `stats-analysis`
3. `manuscript-drafting`
4. `reference-factcheck`
5. `reviewer-gap-audit`
6. `submission-formatting`

이 순서를 따르는 이유는:

- 먼저 기존 연구와 gap을 정리하고
- 그 다음 분석 결과를 만들고
- 그 결과를 바탕으로 원고를 쓰고
- 마지막에 레퍼런스, 리뷰, 제출형식 점검을 붙이는 것이 가장 덜 꼬이기 때문입니다.

## 8. 문헌조사 단계

이 단계에서는 다음을 만듭니다.

- 기존 연구 맵
- 검색전략 기록
- novelty claim의 근거
- introduction / discussion에 들어갈 핵심 논문 목록

권장 산출물:

- `references/research_landscape.md`
- `references/evidence_table.tsv`
- `reports/search_log.md`
- `reports/novelty_claims.md`

이 단계의 핵심 원칙:

- 강한 주장은 1차 출처로 확인
- systematic review가 있으면 우선 구조 파악에 활용
- “to our knowledge” 같은 표현은 search log 없이 쓰지 않기

## 9. 통계분석 단계

이 단계에서는 다음을 명확히 고정해야 합니다.

- cohort 정의
- outcome 정의
- predictor 목록
- 모델 종류
- validation 전략
- calibration 전략

권장 산출물:

- `analysis/final_test.csv`
- `analysis/calibration.csv`
- `analysis/subgroups.csv`
- `analysis/operating_points.csv`
- `figures/*.png`
- `reports/<날짜>_analysis_report.md`

핵심 원칙:

- 결과 숫자는 항상 저장된 산출물 기준으로 사용
- outcome이 바뀌면 버전과 문구를 같이 바꾸기
- exploratory와 confirmatory를 섞어서 쓰지 않기

## 10. 원고 작성 단계

이 단계에서는 저장된 결과를 근거로 실제 원고를 작성합니다.

주요 파일:

- `manuscript/manuscript.md`
- `tables/tables.md`

작성 시 중요한 점:

- 제목, 초록, Methods, Results, Figures, Tables에서 outcome 명칭을 일치시킬 것
- abstract 숫자는 본문과 완전히 같아야 함
- 표와 그림 번호가 본문 인용 순서와 맞아야 함
- 내부 버전명이나 분석 코드 변수명을 논문 문장에 그대로 쓰지 않기

## 11. 레퍼런스와 팩트체크 단계

이 단계에서는 다음을 확인합니다.

- 각 주장과 citation이 실제로 맞는가
- reference가 실제 논문인가
- numbering이 첫 등장 순서대로 되어 있는가
- 본문과 reference list가 정확히 일치하는가

레퍼런스 순서 점검:

```bash
python3 scripts/check_reference_order.py projects/<slug>/manuscript/manuscript.md
```

이 스크립트는 다음을 확인합니다.

- 본문 첫 등장 순서
- reference list 순번 연속성
- 인용된 문헌과 reference list 일치 여부

## 12. 리뷰어 관점 점검 단계

이 단계에서는 “내가 저자”가 아니라  
“리뷰어 / 에디터” 시선으로 보아야 합니다.

중점 점검 항목:

- text와 table 숫자가 다른가
- text와 figure 설명이 다른가
- Methods에 쓴 검증법이 실제 코드와 다른가
- 외부검증이 없는데 과한 일반화 주장을 하는가
- subgroup 결과를 과하게 해석하는가
- calibration 문제를 숨기고 있지 않은가

권장 산출물:

- `review/review_log_ko.md`
- `reports/<날짜>_editorial_review.md`

## 13. 제출 형식 점검 단계

원고가 안정된 뒤 마지막에 진행합니다.

먼저 consistency check:

```bash
python3 scripts/check_consistency.py \
  projects/<slug>/manuscript/manuscript.md \
  --journal-profile config/journals/ijs.yaml
```

이 스크립트는 예를 들어 다음을 봅니다.

- abstract 단어 수 제한
- figure asset 존재 여부
- placeholder 남아 있는지 여부

그 다음 제출 체크리스트 생성:

```bash
python3 scripts/build_submission_manifest.py \
  projects/<slug>/project.snapshot.yaml \
  config/journals/ijs.yaml
```

이 결과로:

- 업로드 순서
- 필요한 파일 유형
- 저널별 필수 구성요소

를 한 번에 확인할 수 있습니다.

## 14. 실제 한 편의 논문을 진행하는 추천 흐름

실제로는 다음처럼 쓰는 것이 가장 편합니다.

1. project config 수정
2. 프로젝트 초기화
3. literature scout로 관련 논문 정리
4. 통계분석과 figure/table 산출물 생성
5. manuscript 초안 작성
6. reference order와 consistency 점검
7. reviewer-gap-audit로 약점 찾기
8. 수정
9. journal profile 기준 submission 패키지 준비

## 15. 꼭 바꿔야 하는 사용자 맞춤 항목

최소한 아래는 사용자 프로젝트에 맞게 바꿔야 합니다.

- 데이터 경로
- 변수 사전 경로
- 주제
- 연구 질문
- primary outcome
- target journal
- output root

GitHub에 공개 배포하려면 추가로:

- `plugins/manuscript-harness/.codex-plugin/plugin.json`
  - author
  - repository
  - homepage
  - developerName

이 부분도 채워야 합니다.

관련 문서:

- `PUBLISH_CHECKLIST.md`

## 16. 자주 하는 실수

- outcome이 바뀌었는데 제목과 본문이 예전 것을 유지하는 경우
- 표는 새로 돌렸는데 abstract 숫자는 옛날 값인 경우
- grouped validation을 external validation처럼 과하게 쓰는 경우
- citation 순서가 뒤섞인 경우
- title page placeholder를 그대로 제출하는 경우
- 저널 하나 기준 형식을 다른 저널에도 그대로 적용하는 경우

## 17. 최소 실행 명령 요약

```bash
python3 -m pip install -r requirements.txt
python3 scripts/init_project.py config/project.example.yaml
python3 scripts/check_reference_order.py projects/<slug>/manuscript/manuscript.md
python3 scripts/check_consistency.py projects/<slug>/manuscript/manuscript.md --journal-profile config/journals/ijs.yaml
python3 scripts/build_submission_manifest.py projects/<slug>/project.snapshot.yaml config/journals/ijs.yaml
```

## 18. 앞으로 확장할 수 있는 방향

이 패키지는 이후 다음 기능으로 더 확장할 수 있습니다.

- 추가 저널 YAML 프로필
- DOCX 자동 생성
- PDF 자동 검토
- 슬라이드 생성
- 대시보드/계산기 배포
- 표와 그림 consistency 자동 점검 강화

즉, 이 패키지의 목표는  
**주제, 데이터, 저널이 바뀌어도 다시 쓸 수 있는 정교한 논문작성 하네스**를 만드는 것입니다.

## 19. Zotero / RIS 연동은 어디까지 구현되어 있나

현재 패키지에는 다음이 구현되어 있습니다.

- 로컬 Zotero 설치 확인
- 로컬 Zotero sqlite 검색
- 선택 Zotero item의 RIS export
- manuscript reference list 기반 seed RIS 생성 (훑어보기용 초안. Zotero에는 가져오지 않고 PMID·DOI로 추가한다)

관련 파일:

- `scripts/check_zotero_setup.py`
- `scripts/zotero_search.py`
- `scripts/zotero_export_ris.py`
- `scripts/reference_seed_ris.py`
- `ZOTERO_WORKFLOW_KO.md`

예를 들어:

```bash
python3 scripts/check_zotero_setup.py
python3 scripts/zotero_search.py "postoperative pneumonia"
python3 scripts/reference_seed_ris.py projects/<slug>/manuscript/manuscript.md --output projects/<slug>/references/seed_refs.ris
```

다만 중요한 구분이 있습니다.

- `RIS 생성`과 `Zotero import 준비`는 구현됨
- `Word 문서 안에 live Zotero citation field 삽입`은 보통 사용자의 Zotero Word plugin 단계가 별도로 필요

즉, 현재 패키지는 **Zotero 연동 전단계와 RIS 브리지까지는 구현되어 있고**,  
Word live citation 최종 삽입은 사용자 환경에서 마무리하는 구조입니다.

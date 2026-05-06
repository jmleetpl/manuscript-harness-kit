# Zotero / RIS 연동 안내

이 패키지에서 구현된 Zotero 관련 기능은 다음 두 가지입니다.

1. **RIS 파일 생성 및 내보내기**
2. **로컬 Zotero 라이브러리 검색 / 선택 항목 RIS export**

반면 아래 기능은 **완전 자동 구현 대상이 아닙니다**.

3. **Word 안에 live Zotero citation field 삽입**

이 마지막 단계는 일반적으로 사용자의 Zotero 앱과 Word용 Zotero 플러그인이 실제로 설치된 상태에서 마무리해야 합니다.

## 1. 현재 구현된 기능

패키지에 포함된 스크립트:

- `scripts/check_zotero_setup.py`
- `scripts/zotero_search.py`
- `scripts/zotero_export_ris.py`
- `scripts/reference_seed_ris.py`

### 1A. Zotero 설치 확인

```bash
python3 scripts/check_zotero_setup.py
```

이 스크립트는:

- `zotero.sqlite` 존재 여부
- `profiles.ini` 존재 여부
- RIS export/search 가능 여부

를 확인합니다.

### 1B. 로컬 Zotero 라이브러리 검색

```bash
python3 scripts/zotero_search.py "postoperative pneumonia"
```

또는 DB 경로를 직접 지정:

```bash
python3 scripts/zotero_search.py "postoperative pneumonia" --db /path/to/zotero.sqlite
```

### 1C. Zotero 항목을 RIS로 내보내기

예를 들어 itemID가 `123`, `456`이면:

```bash
python3 scripts/zotero_export_ris.py \
  --item-id 123 \
  --item-id 456 \
  --output references/exported_refs.ris
```

### 1D. manuscript reference list에서 seed RIS 만들기

원고의 reference block 기준으로 초안 RIS를 만들려면:

```bash
python3 scripts/reference_seed_ris.py \
  projects/<slug>/manuscript/manuscript.md \
  --output projects/<slug>/references/seed_refs.ris
```

이 방식은:

- reference list가 이미 있을 때
- Zotero 라이브러리에 아직 안 넣은 상태일 때
- seed RIS를 만들어 import하고 싶은 경우

유용합니다.

## 2. 구현되지 않은 부분: Word live citation 자동 삽입

이 패키지는 **RIS까지는 자동으로 준비**하지만,  
Word 문서 안에 Zotero field citation을 실제로 심는 단계는 일반적으로 다음 조건이 필요합니다.

- Zotero 데스크톱 앱 설치
- Zotero Word 플러그인 설치
- 사용자가 해당 Word 문서를 열어서 Zotero 메뉴 사용 가능

즉 현재 패키지 기준으로는:

- `RIS 생성` 가능
- `Zotero import 준비` 가능
- `라이브 citation 삽입용 사전준비` 가능
- `Word field citation 자동 생성`은 별도 수동/반자동 단계

## 3. 실제 권장 워크플로

가장 안전한 순서는 이렇습니다.

1. 원고 reference list 정리
2. `reference_seed_ris.py` 또는 `zotero_export_ris.py`로 RIS 생성
3. Zotero에 RIS import
4. Word 문서 열기
5. Zotero Word plugin으로 citation 삽입 또는 bibliography 갱신

## 4. 설정 파일

예시:

- `config/reference_manager.example.yaml`

여기에서:

- Zotero DB 경로
- profiles.ini 경로
- 기본 RIS 출력 경로

를 관리할 수 있습니다.

## 5. 결론

현재 패키지는 **Zotero/RIS 브리지까지는 구현되어 있다**고 볼 수 있습니다.  
하지만 **Word 안의 live Zotero field까지 완전 자동으로 넣는 단계는 아직 별도 사용자 환경 의존 단계**입니다.

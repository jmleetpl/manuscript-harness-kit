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

### 1D. Zotero에 새 문헌 넣기: RIS를 직접 만들지 않는다

**원고의 참고문헌 목록이나 에이전트가 조립한 서지로 RIS·BibTeX를 만들어 Zotero에 가져오지 않는다.** 직접 만든 파일은 서지가 원본과 달라진다. 실제로 저자 접미사(`Jr`)가 빠진 채 참고문헌 목록에 찍혀 심사에서 지적받은 사례가 있었다.

넣는 순서:

1. **식별자로 추가(우선)**: PMID·DOI 목록만 준비하고, Zotero의 "식별자로 항목 추가"(요술봉)에 붙여 Zotero가 직접 받아 오게 한다.
2. **무인으로 넣어야 할 때**: PubMed가 내주는 `.nbib`(efetch `rettype=medline`)나 출판사·CrossRef가 내주는 RIS/BibTeX를 **가공 없이 그대로** 가져온다.
3. 둘 다 안 되면 Zotero 등록을 건너뛰고 그 사실을 보고한다.

넣은 뒤에는 접미사(Jr, III), 가운데 이니셜이 셋 이상인 저자, 단체 저자를 PubMed 인용 표기와 대조한다.

`scripts/reference_seed_ris.py`는 원고 목록을 훑어보는 초안용으로만 남아 있다. 그 출력은 Zotero에 가져오지 않는다. Zotero에 이미 있는 항목을 내보내는 `zotero_export_ris.py`(1C)는 Zotero가 만든 파일이므로 해당하지 않는다.

## 2. 구현되지 않은 부분: Word live citation 자동 삽입

이 패키지는 **RIS까지는 자동으로 준비**하지만,  
Word 문서 안에 Zotero field citation을 실제로 심는 단계는 일반적으로 다음 조건이 필요합니다.

- Zotero 데스크톱 앱 설치
- Zotero Word 플러그인 설치
- 사용자가 해당 Word 문서를 열어서 Zotero 메뉴 사용 가능

즉 현재 패키지 기준으로는:

- Zotero 항목의 `RIS 내보내기` 가능
- `Zotero import 준비` 가능
- `라이브 citation 삽입용 사전준비` 가능
- `Word field citation 자동 생성`은 별도 수동/반자동 단계

## 3. 실제 권장 워크플로

가장 안전한 순서는 이렇습니다.

1. 원고 reference list 정리
2. PMID·DOI 목록으로 Zotero에 "식별자로 항목 추가" (RIS를 직접 만들지 않는다, 1D 참고)
3. Zotero 저장값의 저자 표기 확인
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

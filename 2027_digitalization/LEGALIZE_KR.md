# Legalize-KR 조사

## 비정형 원문 처리

Legalize-KR은 법령과 판례를 같은 방식으로 분석하지 않습니다. 법령은 국가법령정보센터 API의 구조화된 XML을 이용합니다. 판례는 API가 나눠 준 항목 안에서 본문 HTML을 정리합니다. 두 경우 모두 최종 결과는 Markdown이지만, 문서 구조를 결정할 때 쓰는 정보가 다릅니다.

| 대상 | 원천 구조 | 일반 양식을 벗어난 경우 |
| --- | --- | --- |
| 법령 | API가 조문단위, 조문번호와 가지번호, 항, 호, 목을 제공합니다. 변환기가 번호, 제목, 본문과 부칙을 Markdown으로 조립합니다. | `목`이 `호` 내부에 들어가거나 형제로 나타나는 두 XML 모양을 문서 순서대로 순회해 직전 호에 연결합니다. 본문에 원천 필드의 번호가 반복되면 해당 접두부를 정리합니다. 구조를 문장에 보이는 숫자만으로 다시 추측하지 않습니다. |
| 판례 | 판시사항, 판결요지, 참조조문, 참조판례, 판례내용이 별도 XML 필드입니다. 값이 있는 필드에만 Markdown 제목을 붙입니다. | 각 필드의 `<br>`을 개행으로 바꾸고, 나머지 HTML 태그를 제거한 뒤 엔티티와 공백을 정리합니다. 선고일이 없거나 센티널 값이면 날짜를 임의로 만들지 않습니다. 파일명이 충돌하면 판례일련번호를 붙입니다. 판결문 안의 모든 항목을 조항처럼 계층화하는 방식은 확인되지 않았습니다. |

- 법령: [API 파서](https://github.com/legalize-kr/legalize-pipeline/blob/821e881533b1eb3c6c56484455bf4122bcf9dc3b/laws/api_client.py#L155), [Markdown 변환기](https://github.com/legalize-kr/legalize-pipeline/blob/821e881533b1eb3c6c56484455bf4122bcf9dc3b/laws/converter.py#L293).
- 판례: [XML과 Markdown 변환기](https://github.com/legalize-kr/legalize-pipeline/blob/821e881533b1eb3c6c56484455bf4122bcf9dc3b/precedents/converter.py#L248), [오류 응답과 원본 캐시 처리](https://github.com/legalize-kr/legalize-pipeline/blob/821e881533b1eb3c6c56484455bf4122bcf9dc3b/precedents/api_client.py#L95).
- 확인된 법령 예외: 본문이 비어도 되는 자료는 이름 전체나 정규식으로 허용하지 않습니다. `MST`별로 이유, 추적 이슈, 만료일을 등록하고 유효 기간 안에서만 예외로 인정합니다. 상세 조회 실패와 연혁이 비는 경우도 별도로 관리합니다. [본문 없음 예외 목록](https://github.com/legalize-kr/legalize-pipeline/blob/821e881533b1eb3c6c56484455bf4122bcf9dc3b/laws/empty_body_allowlist.py).

## GitHub 반영 방식

- **일상 갱신:** 수집 파이프라인, 원천 캐시, Markdown 결과 저장소를 분리합니다. 법령과 판례에 별도 일일 GitHub Actions가 있고, 수집 코드와 결과 저장소를 self-hosted runner에 받아 갱신합니다. 법령 작업은 최근 14일을 다시 보고, 캐시에서 빠진 이력을 보완한 다음 캐시/결과 및 연혁/Git 누락을 검사합니다. 판례 작업은 최근 기간 조회 외에 일련번호 범위를 겹쳐 검사합니다. 수집과 점검 후 원격에 없는 커밋이 있을 때 push합니다. [법령 일일 워크플로](https://github.com/legalize-kr/legalize-pipeline/blob/821e881533b1eb3c6c56484455bf4122bcf9dc3b/.github/workflows/daily-laws-update.yml), [판례 일일 워크플로](https://github.com/legalize-kr/legalize-pipeline/blob/821e881533b1eb3c6c56484455bf4122bcf9dc3b/.github/workflows/daily-precedent-update.yml).
- **이력 재구성:** 별도 Rust 컴파일러는 캐시에서 bare Git 저장소까지 다시 생성할 수 있습니다. 공개 저장소에서는 공포일이나 선고일을 커밋 날짜로 남깁니다. 파서 개선 후 전체 이력을 재생성해 force-push할 수 있다고 안내하므로, 장기 참조에는 커밋 해시보다 원천 ID와 날짜를 사용하는 편이 적합합니다. [컴파일러](https://github.com/legalize-kr/compiler/blob/b2d101822bbae221457cf10b0b45c2896fc6d6d5/README.md), [프로젝트 운영 안내](https://github.com/legalize-kr).

## 건설기준에 적용한 부분

KCSC에서 확인한 개정 목록은 원천 식별자와 날짜를 주지만, 이 프로젝트의 기존 수집 경로에서 조항 본문은 뷰어에 렌더링된 HTML로 받습니다. 따라서 법령 XML 파서를 옮기는 대신 DOM의 `depth`, `istitle`, 블록 ID를 원문과 함께 남깁니다. `istitle`은 근거 중 하나입니다. 번호가 이어지는데 제목 표시가 빠진 것으로 보이면 원문을 다시 확인하기 전까지 발행하지 않습니다.

예외는 법령 `MST`에 대응하는 책자 코드, `doc_info_seq`, 개정일로 좁혔습니다. 실제 책자에서 공백이 없는 제목은 공백만 보정하고, 부록 구분이나 번호 코딩은 기존 추출 규칙을 재사용합니다. 원본과 보정 결과를 모두 남기되, Git에는 검증한 Markdown과 개정 인덱스만 올립니다.

Legalize-KR과 달리 시범 단계에서는 판본별 Markdown을 명시적으로 보관하고 과거 커밋을 다시 만들지 않습니다. 갱신일에 평범한 커밋을 추가하므로 팀에서 수정한 기존 이력을 덮어쓰지 않습니다. 구현과 운영 절차는 [README](README.md)에 있습니다.

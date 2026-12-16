# 국가건설기준 KDS·KCS 아카이브

[국가건설기준센터(KCSC) API](https://kcsc.re.kr/support/api)에서 수집한 설계기준(KDS)과 표준시방서(KCS)를 판본별로 보관합니다. 본문은 Markdown으로 읽을 수 있고, 표는 HTML 표로 보존합니다. 그림·수식에 쓰인 원본 이미지와 절별 색인어, 절·식·표·그림 참조관계도 제공합니다.

## 자료 찾기

| 자료 | 바로가기 |
| --- | --- |
| KDS 설계기준 | [책자 목록](data/KDS) · [KDS 41 30 30 예시](data/KDS/KDS413030/latest.md) |
| KCS 표준시방서 | [책자 목록](data/KCS) · [KCS 11 20 15 예시](data/KCS/KCS112015/latest.md) |
| 책자별 수집 상태 | [API 목록](data/_inventory/books.json) · [보관·보류 상태](data/_inventory/api_tracking.json) |
| CLI·MCP 조회 | [PyPI 패키지](https://pypi.org/project/kcsc-tools/) · [설치 및 사용법](https://github.com/Construction-Standards-KR/KCSC-tools) |

터미널에서 조회하려면 `python -m pip install kcsc-tools`로 설치합니다.

## 파일 구조

책자 코드는 공백을 빼서 폴더 이름으로 씁니다. 예를 들어 `KDS 41 30 30`의 파일은 [`data/KDS/KDS413030/`](data/KDS/KDS413030)에 있습니다.

| 경로 | 내용 |
| --- | --- |
| `latest.md` | 보관된 판본 중 가장 최근 본문 |
| `index.json` | 보관 판본의 개정일, 적용 시작일, 원문 링크와 파일 해시 |
| `revisions/<개정일>-<원천ID>.md` | 개별 판본의 본문. 변환된 수식과 일반 텍스트를 표시 |
| `revisions/<개정일>-<원천ID>.source.md` | LaTeX를 반영한 판본의 원본 이미지가 들어 있는 본문 |
| `revisions/*.keywords.json` | 룰유닛 코드별 색인어 |
| `revisions/*.catalogue.json` | 절·식·표·그림의 번호와 소속 룰유닛 코드 |
| `revisions/*.references.json` | 인용 표현, 연결된 대상과 미해결 사유 |
| [`data/assets/`](data/assets) | SHA-256으로 중복을 제거한 원본 이미지 |
| `data/formulas/<SHA-256>.json` | 같은 해시의 수식 이미지에 대응하는 원천 수식 또는 OCR 기록 |

## 판본과 참조관계

- 수식의 변환 기록은 여러 판본에서 재사용합니다. `source: gemini`와 `reviewed: false`로 표시된 LaTeX와 텍스트는 검수 전 결과입니다. `kind: image`와 `kind: uncertain`에는 옮긴 문자열이 없습니다. LaTeX 또는 일반 텍스트로 변환할 수 없는 이미지는 본문에 그대로 표시합니다. 변환 결과를 반영한 판본의 원본 이미지는 `*.source.md`에서 확인할 수 있습니다. HTML 표 안의 LaTeX는 복사할 수 있는 코드로 표시합니다.
- 새 판본은 `revisions/`에 추가하고 `latest.md`는 가장 최근 보관판을 보여줍니다. 수식 표시가 갱신되면 해당 판본의 Markdown과 `index.json`에 기록된 해시를 함께 갱신합니다. 최초 수집 전에 지나갔거나 API가 제공하지 않는 판본은 개정 정보만 남을 수 있습니다.
- 책자 번호만 언급된 경우는 참조로 연결하지 않습니다. 명시된 절·식·표·그림을 판본별 목록에서 찾고, 대상이 없거나 모호하면 미해결로 표시합니다.
- 이 저장소는 KCSC 공식 발행처가 아닙니다. 실제 설계·시공에 적용할 때는 각 판본의 `source_url`이 가리키는 공식 원문과 적용일을 확인하세요.

자동 수집·발행은 [KCSC-pipeline](https://github.com/Construction-Standards-KR/KCSC-pipeline), API 응답 변환은 [KCSC-compiler](https://github.com/Construction-Standards-KR/KCSC-compiler)에서 관리합니다.

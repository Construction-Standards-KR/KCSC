# 국가건설기준 KDS · KCS 판본 보관소

[국가건설기준센터 API](https://kcsc.re.kr/support/api)에서 가져온 현행판과 이후 개정판을 보관합니다. 본문은 Markdown으로 변환하고, 그림과 식에 포함된 이미지는 원본 파일로 함께 보관합니다. 공식 원문과 개정 정보는 각 Markdown 상단의 출처에서 확인할 수 있습니다.

| 경로 | 내용 |
| --- | --- |
| `data/KDS/<책자코드>/latest.md`, `data/KCS/<책자코드>/latest.md` | 보관된 판본 중 최신 본문 |
| `data/<구분>/<책자코드>/revisions/` | 개정일과 원천 ID별 본문, 색인어, 참조관계, 절·표·그림·식 목록 |
| `data/assets/` | SHA-256으로 중복을 제거한 원본 이미지 |
| `data/_inventory/` | API 책자 목록 및 책자별 보관·검토 상태 |

자동 수집은 [KCSC-pipeline](https://github.com/Hajiie/KCSC-pipeline), 오프라인 변환은 [KCSC-compiler](https://github.com/Hajiie/KCSC-compiler)에서 관리합니다. 두 저장소는 비공개입니다.

API가 과거 판본의 본문을 제공하지 않으므로, 최초 수집 전에 지나간 판본은 개정 정보만 기록합니다. 본문이 없거나 변환 검증을 통과하지 못한 책자는 목록에만 남습니다. 참조관계에는 번호까지 확인되는 절·표·그림·식만 연결하며, 아직 수집하지 않은 대상과 모호한 참조는 별도로 표시합니다.

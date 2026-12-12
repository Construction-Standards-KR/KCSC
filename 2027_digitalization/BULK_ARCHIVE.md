# KDS/KCS 전체 판본 보관

KCSC [공식 CodeList](https://kcsc.re.kr/support/api)에서 KDS와 KCS만 골라, 책자별 연혁에서 온라인으로 열 수 있는 판본을 수집합니다. 전문시방서 코드와 기관별 시방서는 제외합니다. 공식 목록에 한 번도 나타나지 않는 폐지 책자나 웹 본문을 열 수 없는 종이판까지 모두 확보했다고 보지는 않습니다.

## 최초 수집

프로젝트 루트에서 Python 3.10 이상과 Chrome을 사용합니다. KCSC 키는 루트 `.env`의 `kcsc_api_key` 또는 환경변수 `KCSC_API_KEY`로 읽습니다. 값은 파일로 내보내거나 로그에 적지 않습니다.

```powershell
python -m pip install -r 2027_digitalization/requirements.txt
python -B 2027_digitalization/bulk_sync.py --write --discover-limit 36 --capture-limit 12
```

한 번에 최대 36개 책자의 연혁과 12개 판본을 처리합니다. 다음 실행은 이미 보관한 판본을 건너뜁니다. `--mode latest`로 현행판만 먼저 수집할 수 있고, 기본값 `all`은 확인한 과거 판본까지 이어서 수집합니다. 최초 수집을 빠르게 진행하려면 배치 수를 조절해 여러 번 실행하되, KCSC 접속 제한과 서버 부하를 고려합니다.

`.work/bulk/coverage.json`에서 목록 책자 수, 연혁 확인을 마친 책자 수, 발견했지만 아직 수집하지 않은 판본, 검토로 보류된 판본을 구분합니다. 같은 날짜에 여러 원천 ID가 있어 뷰어 URL만으로 판본을 구분할 수 없으면 그 날짜만 보류합니다. 페이지 형식 오류는 해당 판본의 `audit.json`에서 확인하고, 예외를 검토한 다음 `--retry-blocked`로 다시 시도합니다. 시간 초과 등 일시 오류는 다음 묶음에서 재시도합니다. 목록에서 없어진 책자의 보관본을 자동으로 지우지 않습니다.

## 보관 결과

- `data/KDS/KDS143110/latest.md`: 현재 보관된 최신판. `revisions/<개정일>-<원천 ID>.md`: 해당 판본 원문.
- 같은 판본의 `catalogue.json`, `references.json`, `keywords.json`: 참조 대상 목록, 참조관계, 절별 색인어. 번호 범위는 원문을 고치지 않고 참조 파일에서만 해석합니다.
- `data/assets/`: 원본 이미지 바이트. 같은 이미지는 해시 이름으로 한 번 저장하고, Markdown과 HTML 표에서 상대 경로로 연결합니다. 열거나 확인할 수 없는 이미지가 있으면 그 판본을 조용히 발행하지 않습니다.
- `data/_inventory/`: 공식 책자 목록과 수집 진행 상태. 개정판별 인덱스에는 Markdown 및 참조·색인 파일의 해시를 저장합니다. 새 판본을 추가할 뿐 정상 발행된 과거 파일은 덮어쓰지 않습니다.

## GitHub 연결

대상 저장소는 [Hajiie/KCSC](https://github.com/Hajiie/KCSC)입니다. 워크플로 파일은 저장소 루트의 `.github/workflows/kcsc-sync.yml`에 두고, 저장소 **Settings → Secrets and variables → Actions**에서 Secret `KCSC_API_KEY`에 발급 키를 등록합니다. `.env`는 올리지 않습니다.

변수 `KCSC_PUBLISH_ENABLED`가 없으면 공식 책자 목록만 갱신합니다. **원문과 이미지의 공개 재배포 범위를 확인한 후에만** 이 변수를 `true`로 설정합니다. 그러면 매일 04:23 KST에 새 목록을 받고, 달라진 책자 연혁과 순환 점검 대상으로 선정된 연혁을 다시 확인합니다. 한 번에 최대 32개 판본을 저장하며, Git 변경이 있을 때만 커밋합니다. 이전 이력을 다시 쓰거나 force-push하지 않습니다. GitHub 예약 실행은 [기본 브랜치에 워크플로가 있어야 합니다](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).

KCSC 공개 목록에 접근할 수 있다는 사실과 전체 원문을 공개 저장소에 재배포할 수 있다는 사실은 다릅니다. [공공데이터포털의 건설기준코드 본문 JSON](https://www.data.go.kr/data/15148151/fileData.do)은 이용허락 범위가 표시된 별도 데이터입니다. 그 표시를 현재 뷰어의 모든 판본, 그림과 첨부파일에 일괄 적용하지 않습니다. 저장소의 소프트웨어 라이선스도 원문에 대한 라이선스가 아닙니다.

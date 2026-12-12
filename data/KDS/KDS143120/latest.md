---
code: "KDS 14 31 20"
source_id: 5308
revision_date: "2024-05-03"
effective_date: "2024-05-03"
source_url: "https://www.kcsc.re.kr/standardCode/viewer/KDS%2014%2031%2020:2024-05-03"
name: "강구조 피로 및 파단 설계기준 (하중저항계수설계법)"
captured_blocks_sha256: "f6545b126d4d0ee0e7a919d223e636cecd332daff05a824b75b817e89186088d"
---

# KDS 14 31 20 강구조 피로 및 파단 설계기준 (하중저항계수설계법)

## 1. 일반사항

### 1.1 목적

(1) 이 기준은 하중저항계수설계법에 따라 강구조물의 피로 및 파단에 대한 안전성 검토를 목적으로 한다.

### 1.2 적용 범위

(1) 이 기준의 규정은 강구조물의 피로 및 파단 설계에 적용한다.

### 1.3 참고 기준

(1) KDS 14 31 05(1.3)에 따른다.

### 1.4 용어의 정의

(1) KDS 14 31 05(1.4)에 따른다.

### 1.5 기호의 정의

(1) KDS 14 31 05(1.5)에 따른다.

## 2. 조사 및 계획

내용 없음

## 3. 재료

(1) KDS 14 31 05(3)에 따른다.

## 4. 설계

### 4.1 피로

#### 4.1.1 일반규정

(1) 피로는 하중유발피로와 변형유발피로로 분류된다.

#### 4.1.2 하중유발피로

##### 4.1.2.1 적용

(1) 강구조물 구조상세에 대한 피로설계 시 고려해야 할 응력은 활하중에 의해 발생된 응력범위이다.

(2) 잔류응력은 피로설계 시 고려하지 않는 것으로 한다. 이 규정은 순인장응력을 받는 상세에만 적용된다. 하중계수를 적용하지 않은 고정하중이 압축응력을 발생시키는 부분의 경우, 이 압축응력이 피로한계상태조합에 따른 최대 활하중 인장응력의 2배보다 작은 경우에만 피로문제를 고려한다.

##### 4.1.2.2 설계기준

(1) 하중유발피로를 고려하는 경우, 각 구조상세는 다음 조건을 만족해야 한다.

<img src="../../assets/d0f2f2b9e16b09bfa968fba33101a57ed8787110005ef185343e6be4318e8842.gif" alt="KCSC image">                      (4.1-1)

여기서, <img src="../../assets/c149b960e57464e28fec91e4d564a409c033bde09a6da4671920fc6ea9a0d1e8.gif" alt="KCSC image"> : 하중조합 규정에 명시된 하중계수

(<img src="../../assets/b027e8e4841420a3ed6afa199cc33ba0974ec0f4fdfd6aa76652d1e2dbe8508d.gif" alt="KCSC image">) :하중효과, 즉 피로설계하중 통과 시 발생되는 활하중 응력범위(MPa)

<img src="../../assets/e192ffb1aefed041292b5c6c3314f8f5715b3ecc63aa7e8f66e58e897e244c50.gif" alt="KCSC image"> 4.1.2.5에 규정된 공칭피로강도(MPa)

##### 4.1.2.3 상세범주

(1) 부재와 이음부의 상세는 표 4.1-1에 요약되어 있는 각 상세범주의 요구조건을 만족하도록 설계해야 한다. 표에 볼트구멍으로 그려진 부분은 강구조시방서 규정에 따라 볼트체결이 이루어진 것을 나타낸다.

(2) 붕괴유발부재와 같이 특별히 규정된 경우를 제외하고, 설계수명동안 피로설계 대상 부재가 받을 응력반복횟수를 산정할 수 있고, 이 반복횟수가 표 4.1-3에 있는 무한수명에 해당하는 응력범위 반복횟수보다 적다면 유한수명을 고려하여 해당 반복횟수에 상응하는 피로강도를 계산하여 피로설계에 적용하고, 그렇지 않은 경우 무한수명을 고려하여 피로설계를 수행한다.

(3) 강바닥판 부재 및 상세 또한 표 4.1-1의 강바닥판 상세범주 요구조건을 만족하도록 설계한다.

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 1 - 용접의 영향을 받지 않는 부재 </td></tr><tr> <td> 1.1 압연면 또는 부착물이 없는 깨끗한 표면을 갖는 모재부(가스절단부의 경우 0.025 mm 이하의 조도를 가지며, 다른 부재와의 연결을 위한 가공된 모서리가 없어야 함) </td> <td> A </td> <td> 165.0 </td> <td> 82.5 </td> <td> 모든 용접부 및 연결부에서떨어진곳 </td> <td rowspan="2"> <img src="../../assets/0aa4e812883ed378360f2449da81c898fd97b136ace975b940c5c61402172346.png" alt="KCSC image"> </td></tr><tr> <td> 1.2 무도장 내후성 강재(가스절단부의 경우 0.025 mm 이하의 조도를 가지며, 다른 부재와의 연결을 위한 가공된 모서리가 없어야 함) </td> <td> B </td> <td> 110.0 </td> <td> 55.0 </td> <td> 모든 용접부 및 연결부에서 떨어진 곳 </td></tr><tr> <td> 1.3 다른 부재와의 연결을 위한 가공된 모서리가 있는 경우 또는 강구조 시방서에 따라 제작된 기하하적 불연속부(용접작업구 제외) </td> <td> C </td> <td> 69.0 </td> <td> 34.5 </td> <td> 모서리부 모든 곳 </td> <td> <img src="../../assets/4a3789b5df682815cbf465cca78392c78af1eb1077d551a48b338d23a793f286.png" alt="KCSC image"> </td></tr><tr> <td> 1.4 용접작업구가 있는 압연단면 </td> <td> C </td> <td> 69.0 </td> <td> 34.5 </td> <td> 부재조립을 위한 용접작업구의 모재부 </td> <td> <img src="../../assets/4efa187eae9665e7fbc449e3afc75ec794e6032ec2877b8d3e20350b5110d986.png" alt="KCSC image"> </td></tr><tr> <td> 1.5 부재의 개구부 </td> <td> D </td> <td> 48.3 </td> <td> 24.2 </td> <td> 구멍주변의 순단면 부위 </td> <td> <img src="../../assets/e13a5111beae07c9e958c43e99cbf4a4b17d82ee1d98f06dc1dc984e93da0899.png" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 1 - 용접의 영향을 받지 않는 부재 </td></tr><tr> <td> 1.6 구멍의 폭이 판 폭의 0.3배 이상(A≥0.3W)인 맨홀 또는 손구멍의 순단면 적용 모재부. 구멍의 형상은 다음과 같다. a. 원형 b. 모서리의 반지름이 판 폭의 0.1배 이상(R≥0.1W)인 정사각형 c. 응력의 방향과 평행 방향으로 길게 배치된 타원형 (B&gt;A) d. 모서리의 반지름이 판 폭의 0.1배 이상(R≥0.1W)이고 응력의 방향과 평행 방향으로 길게 배치된 직사각형 (B&gt;A)   모든 구멍은 판의 중앙에 위치해야 하고, 응력은 순단면에 대해 계산한다.   (주의: 조건 1.5는 작은 개구부 또는 순단면의 가장 큰 구멍에 논프리텐션 볼트가 적용된 경우의 단면 내 모든 구멍에 대해 적용해야하고, 구멍 중심에서 피접합재의 연단까지의 최소거리는 KDS 14 31 25의 4.1.1.10을 만족해야한다.) </td> <td> C </td> <td> 69.0 </td> <td> 34.5 </td> <td> 구멍의 측면 </td> <td> <img src="../../assets/b032a4c8a83424898534d52ae7bfb75dd75f41efc0b41c8ad0e8729e43cb409f.png" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 2 - 볼트 연결부 </td></tr><tr> <td> 2.1 고장력볼트를 적용한 마찰이음부 전단면 적용 모재부(볼트구멍을 드릴로 뚫거나, 펀칭 후 리밍하여 가공한 경우) </td> <td> B </td> <td> 110.0 </td> <td> 55.0 </td> <td> 볼트구멍 주변  </td> <td> <img src="../../assets/ee13c862229b0917694bacb5523f85fb5164cac1f92459f476dc1c93cb7b44cd.png" alt="KCSC image"> </td></tr><tr> <td> 2.2 마찰이음 요구조건에 맞춰 고장력볼트로 체결되었으나 지압이음으로 설계된 순단면 적용 모재부(볼트구멍을 드릴로 뚫거나, 펀칭 후 리밍하여 가공한 경우) </td> <td> B </td> <td> 110.0 </td> <td> 55.0 </td> <td> 볼트구멍 주변 </td> <td> <img src="../../assets/5d0d5ee66e020b7d6a415d2d66a808640a32ace684414762eb78009434ee5c5f.png" alt="KCSC image"> </td></tr><tr> <td> 2.3  · 용융아연도금한 모든 볼트연결부의 순단면 적용 모재부 · 2.1 및 2.2의 조건과 같으나, 펀칭으로만 전체구멍을 뚫은 경우 · 볼트를 제외한 다른 연결재를 적용한 순단면 적용 모재부(아이바와 핀연결판 제외) </td> <td> D </td> <td> 48.3 </td> <td> 24.2 </td> <td> 볼트구멍 주변 또는 구멍과 가까운 모재부 </td> <td> <img src="../../assets/28e77f053414a10c3429204be3115d62f32201dce4da21e49a866029fbd29067.png" alt="KCSC image"> </td></tr><tr> <td> 2.4 아이바의 머리부분과 핀연결판의 순단면 적용 모재부 </td> <td> E </td> <td> 31.0 </td> <td> 15.5 </td> <td> 구멍 주변 </td> <td> <img src="../../assets/e1287825952b1e835c1747e0e749a998457e34a71c430acfe183b5a282dc6699.png" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td colspan="2"> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="7"> 유형 2 - 볼트 연결부 </td></tr><tr> <td> 2.5 거셋이나 연결판에 고장력볼트를 적용한 마찰이음으로 연결된 L형강 또는 T형강의 모재부. 피로응력범위는 부재의 유효순단면적(Ae)을 적용하여 계산한다. 유효순단면적은 다음과 같이 산정한다. Ae = U․Ag U = (1-x/L) Ag : 부재의 총단면적 x : 부재의 도심에서 거셋 혹은 연결판 표면까지의 거리 L : 힘의 방향과 평행한 연결부거리 응력범위를 계산할 때 연결의 편심으로 인한 모멘트효과는 무시한다.  피로범주는 상세 2.1에서의 규정에 따른다. 다른 유형들의 볼트 연결부에 대해서는 위의 식들을 적용한 유효순단면적 계산 시 Ag을 An으로 대체하고, 상세 2.2 또는 2.3에 명시된 연결유형에서 해당되는 피로범주를 사용한다.   </td> <td> 표 4.1-1의 상세 2.1~2.4 에서 적용되는 범주를 따른다. </td> <td> 표 4.1-1의 상세 2.1~2.4 에서 적용되는 범주를 따른다. </td> <td> 표 4.1-1의 상세 2.1~2.4 에서 적용되는 범주를 따른다. </td> <td> 볼트구명 측면(side)에서 시작하여 구멍에 가까운 전단면 또는 순단면으로 진전 </td> <td colspan="2"> <img src="../../assets/5f78a8f9f741fb52bc90372dc9c122dbb4a59aa993dbde9af4df8ba86614c8ea.png" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 3 - 조립부재의 용접 연결부 </td></tr><tr> <td> 3.1 종방향으로 연속된 완전용입 그루브용접 또는 응력 작용방향과 평행한 연속된 필릿용접에 의해 연결된 부착물이 없는 형강 또는 조립 부재의 모재부와 용접금속부 </td> <td> B </td> <td> 110.0 </td> <td> 55.0 </td> <td> 용접표면 또는 용접내부의 결함 등 불연속부 </td> <td> <img src="../../assets/9c2659dc36ff55431b76bf36f88a1c96af93dacf28056858be8ba5469c7fd2d4.gif" alt="KCSC image"> </td></tr><tr> <td> 3.2 3.1의 상세에서 받침봉을 제거하지 않은 완전용입 그루브용접이 적용된 곳과 응력 작용방향과 평행한 연속 부분용입 그루브용접이 적용된 경우 </td> <td> B’ </td> <td> 82.7 </td> <td> 41.4 </td> <td> 용접표면 또는 용접내부의 불연속부(받침봉을 붙이기 위한 용접부 포함) </td> <td> <img src="../../assets/eb8e51fc0ccaf75fa99d8327c25e5a558b54b47f1685e02ea3aca18f036c14d5.png" alt="KCSC image"> </td></tr><tr> <td> 3.3 용접작업구의 종방향 용접 끝나는 부분의 용접금속 및 모재부(플랜지의 맞대기이음부는 포함하지 않음.) </td> <td> D </td> <td> 48.3 </td> <td> 24.2 </td> <td> 웨브 또는 플랜지의 용접이 끝나는 부분 </td> <td> <img src="../../assets/c5e2f15e55112cf22d0d3eb4c7319f166391080a65388a62ce92cb6823f6399c.png" alt="KCSC image"> </td></tr><tr> <td> 3.4 응력 작용방향과 평행한 필릿용접에 의해 연결된 덮개판의 용접금속 및 모재부 </td> <td> B </td> <td> 110.0 </td> <td> 55.0 </td> <td> 용접단부에서 어느 정도 떨어진 용접표면 또는 용접내부의 불연속부 </td> <td> <img src="../../assets/072026791b7eebb4f0e873ab89176e83b06a55d377cf2fb2f98a0fee4ed97f8a.png" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td colspan="2"> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td colspan="2"> 그림(예) </td></tr><tr> <td colspan="8"> 유형 3 - 조립부재의 용접 연결부 </td></tr><tr> <td> 3.5 끝부분 돌림용접 적용여부와 관계없고 사각형 또는 경사진 단면의 덮개판 폭이 플랜지보다 좁은 경우 또는 끝부분 용접이 있는 플랜지 폭이 플랜지보다 큰 경우 용접연결부의 용접금속부 또는 모재부     - 플랜지 두께 ≤ 20 mm   - 플랜지 두께 ≥ 20 mm </td> <td>                     E   E’ </td> <td colspan="2">                     31.0 17.9 </td> <td>                     15.5 9.0 </td> <td colspan="2"> 돌림용접 지단부의 플랜지, 종방향 용접이 끝나는 부분의 플랜지, 덮개판 폭이 플랜지보다 큰 경우 용접된 플랜지모서리 </td> <td> <img src="../../assets/40d8e7612663787ba797ae97f5f641c7da667ea285acfdab7237d36969df0347.gif" alt="KCSC image"> </td></tr><tr> <td> 3.6 플랜지와 접합된 끝부분은 마찰이음 고장력볼트로 접합되고, 나머지 부분은 용접연결된 덮개판의 용접단부의 모재부 </td> <td> B </td> <td colspan="2"> 110.0 </td> <td> 55.0 </td> <td colspan="2"> 종방향용접이 끝나는 부분의 플랜지 </td> <td> <img src="../../assets/a138a73aac8a2a71d001eb7704fe9beffab651b0e64711efc28306d094e41e7e.png" alt="KCSC image"> </td></tr><tr> <td> 3.7 끝부분 용접이 없고 플랜지보다 폭이 넓은 덮개판의 종방향 용접이 끝나는 부분의 모재부 </td> <td> E’ </td> <td colspan="2"> 17.9 </td> <td> 9.0 </td> <td colspan="2"> 덮개판 용접 끝부분의 플랜지 모서리 </td> <td> <img src="../../assets/afff5ddaf8b76ef80c053e3ee9c2abe8cdb17e486a440deec3aa2fafcedc41bb.gif" alt="KCSC image"> </td></tr><tr> <td> 3.8 종방향 단속(intermittent) 필릿용접 끝나는 부분의 모재부 </td> <td> E </td> <td colspan="2"> 31.0 </td> <td> 15.5 </td> <td colspan="2"> 용접금속(weld deposit)의 시작과 끝에 연결되어 있는 재료 </td> <td> <img src="../../assets/ebdf3bd3813359f75841a49df044b304c1065b527bc8fd794754fb8d4ee45d22.png" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 4 - 보강재 용접 연결부 </td></tr><tr> <td> 4.1 수직보강재와 플랜지 및 수직보강재와 웨브의 필릿용접 지단부의 모재부(주: 지압보강재와 연결판 등의 유사 용접부 포함) </td> <td> C’ </td> <td> 82.7 </td> <td> 41.4 </td> <td> 필릿용접지단의 기하학적 불연속부 </td> <td> <img src="../../assets/4bb966f5ff1383a78c84587747ac4f5e6cbf0ce27144c0918d08747faf69217c.png" alt="KCSC image"> </td></tr><tr> <td> 4.2 응력 작용방향과 평행하게 연속적으로 웨브 또는 플랜지에 필릿용접된 수평보강재 용접부의 용접금속 및 모재부 </td> <td> B </td> <td> 110.0 </td> <td> 55.0 </td> <td> 용접단부로부터 일정거리 떨어진 부분의 용접표면 및 내부의 불연속부 </td> <td> <img src="../../assets/f5be2b30d26def99a51e4919ece1d76a95a15ef52656c54eefd09355f74df037.png" alt="KCSC image"> </td></tr><tr> <td rowspan="2"> 4.3 웨브 또는 플랜지에 부착된 수평보강재 용접단부의 모재부.   · 변화부 반경을 두지 않는 필릿용접 보강재의 경우 - 보강재두께 &lt; 25 mm - 보강재두께 ≥ 25 mm   · 변화부 반경을 갖고 용접 끝부분을 매끈하게 연마한 경우 - R ≥ 600 mm  - 600 mm &gt; R ≥ 150 mm - 150 mm &gt; R ≥ 50 mm - 50 mm &gt; R </td> <td rowspan="2">               E  E’         B C D E </td> <td rowspan="2">               31.0 17.9         110.0 69.0 48.3 31.0 </td> <td rowspan="2">               15.5 9.0         55.0 34.5 24.2 15.5 </td> <td rowspan="2"> 용접이 끝나는 부분 용접지단에 접한 주부재 (플랜지 또는 웨브)   변화부 반경 끝부분의 주부재 (플랜지 또는 웨브) </td> <td> <img src="../../assets/66bc02a6ed6708f19029abb7c9b9c91b1d7ecc6fc84455f242337caffe3dc05c.gif" alt="KCSC image"> </td></tr><tr> <td> <img src="../../assets/865d3abb6867f5ea90537e87d85c1aed64f8952445d5cd33e9c979ed4476a222.gif" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td colspan="2"> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="7"> 유형 5 - 응력 작용 방향에 수직한 방향으로 용접된 접합부 </td></tr><tr> <td> 5.1 용접의 건정성이 비파괴시험을 통해 입증되고, 용접부가 응력 작용방향으로 연마되어 있는 완전용입 그루브용접부의 용접금속 및 모재부(폭이나 두께방향 변화부 기울기가 1:2.5 이하) </td> <td colspan="2"> B     </td> <td> 110.0   </td> <td> 55.0   </td> <td> 용접내부 불연속부(결함부) 또는, 폭 또는 두께가 변화하는 시점 </td> <td> <img src="../../assets/93e8a0bb8730ef960b3dd9eac257598ef4abca76d4b14da4ab9409c26a8c933f.gif" alt="KCSC image"> </td></tr><tr> <td> 5.2 다른 조건은 5.1의 경우와 같고, 그루브용접 단부의 접선점에서 시작한 폭변화부 반경이 600 mm 이상인 경우 </td> <td colspan="2"> B </td> <td> 110.0 </td> <td> 55.0 </td> <td> 용융부 주변의 불연속부 또는 용접내부의 불연속부 </td> <td> <img src="../../assets/c0230c2ae88ceda4c84b217e6c635646704fa9c4ce89dfb3dd27cd9cd3146d34.gif" alt="KCSC image"> </td></tr><tr> <td> 5.3 완전용입그루브용접된 T형 또는 모서리 접합부 주변 또는 용접된 부분의 용접금속 및 모재부 또는 두께변화가 없거나 1:2.5 이하의 두께변화가 있는 경우로 용접덧살이 제거되지 않은 완전용입 그루브용접 맞대기이음부의 용접금속 및 모재부 </td> <td colspan="2"> C </td> <td> 69.0 </td> <td> 34.5 </td> <td> 용융부 주변 또는 용접지단의 불연속부 표면 </td> <td> <img src="../../assets/76a1d03daf34e6055592180894c1811418a961ccc7ea056db7d63a8bcfcea08b.gif" alt="KCSC image"> </td></tr><tr> <td> 5.4 하중전달형 불연속 판요소가 양면 필릿용접에 의해 부착된 상세의 용접금속 또는 모재부, 또는 응력 작용방향에 수직한 판의 양면에 부분용입 그루브용접 접합된 상세의 용접금속 및 모재부(식 4.1-5에 의해 조정된 C상세 적용) </td> <td colspan="2"> C </td> <td> 69.0 </td> <td> 34.5 </td> <td> 모재에 접한 용접지단의 기하학적 불연속부 또는 인장을 받는 용접루트 </td> <td> <img src="../../assets/95ad3fb10fb9e8c94a8128ecf134396b9affd6c49208fcbb1416b57e5136eea5.png" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 6 - 횡방향으로 응력을 받는 용접 부착물 </td></tr><tr> <td> 6.1 주응력 방향과 평행한 방향의 용접에 의해 부착되고 용접단을 매끈하게 연마하였으며 변화부의 반경이 R인 횡방향으로 응력을 받는 상세(예를 들어, 측면 연결판) 위치에서 종방향으로 응력을 받는 부재의 모재부   - R≥ 600 mm   - 600 mm &gt; R ≥150 mm   - 150 mm &gt; R ≥50 mm   - 50 mm &gt; R       용접단을 매끈하게 연마하지 않은 모든 변화부 반경에 대해서     (주의: 적용가능하다면, 조건 6.2, 6.3 또는 6.4 또한 검토해야 한다.) </td> <td>                     B C D E   E </td> <td>                     110 69.0 48.3 31.0   31.0 </td> <td>                     55.0 34.5 24.2 15.5   15.5 </td> <td> 종방향으로 응력을 받는 부재모서리 또는 용접단이 매끈하게 연마되지 않은 경우 용접지단부와 변화부 반경과의 접촉점 근처   </td> <td> <img src="../../assets/40628ce54dcd6001f37c5aa0c0e46129ce0cc4834f4e3934fad49101e564b80e.gif" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 6 - 횡방향으로 응력을 받는 용접 부착물 </td></tr><tr> <td> 6.2 종방향으로 응력을 받는 동일한 두께의 부재에 주응력과 평행한 방향으로 완전용입 그루브용접으로 부착되고 변화부 반경 R을 포함하는 횡방향으로 응력을 받는 상세(예를 들면, 측면연결판)의 모재에서 용접 건전도가 비파괴시험으로 입증되고 용접단이 매끈하게 연마된 경우 :       용접덧살이 제거되었을 때 :   - R≥600 mm   - 600 mm &gt; R ≥150 mm    - 150 mm &gt; R ≥50 mm   - 50 mm &gt; R      용접덧살이 제거되지 않았을 때 :   - R≥600 mm   - 600 mm&gt;R≥150 mm   - 150 mm&gt;R≥50 mm   - 50 mm&gt;R      (주의 : 조건 6.1 또한 검토해야 한다.) </td> <td>                           B C D E       C C D E </td> <td>                           110.0 69.0 48.3 31.0       69.0 69.0 48.3 31.0 </td> <td>                           55.0 34.5 24.2 15.5       34.5 34.5 24.2 15.5 </td> <td> 변화부 반경의 접촉점 근처나 용접내부 또는 종방향으로 응력을 받는 부재나 횡방향으로 응력을 받는 부착물의 융해 경계       종방향으로 응력을 받는 부재나 횡방향으로 응력을 받는 부착물의 모서리를 따라 생긴 용접지단부 </td> <td> <img src="../../assets/077a152e0943b4b7aac1022c4cc550336482655eb5a7e16873d537ac0838faca.gif" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td colspan="2"> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td colspan="2"> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="8"> 유형 6 - 횡방향으로 응력을 받는 용접 부착물 </td></tr><tr> <td> 6.3 종방향으로 응력을 받는 두께가 다른 부재에 주응력과 평행한 방향으로 완전용입 그루브용접으로 부착되고 용접변화부 반경 R을 포함하는 횡방향으로 응력을 받는 상세(예를 들면, 측면 연결판)의 모재에서 용접 건전도가 비파괴시험으로 입증되고 용접단이 매끈하게 연마된 경우:       용접덧살이 제거되었을 때:     - R≥50 mm   - R&lt;50 mm      용접덧살이 제거되지 않았을 때:    (주의: 조건 6.1 또한 검토해야 한다.) </td> <td>                           D E   E </td> <td>                           48.3 31.0   31.0 </td> <td colspan="2">                           24.2 15.5   15.5 </td> <td colspan="2"> 두께가 더 얇은 판의 모서리를 따라 생긴 용접지부    용접변화부 반경이 작은 용접단    두께가 더 얇은 판의 모서리를 따라 생긴 용접지단부  </td> <td> <img src="../../assets/a3d92900a80feb9ee7d1440a035e18edfd5fa69bf0ce87525c8fd0418d0d2d44.gif" alt="KCSC image"> </td></tr><tr> <td> 6.4 종방향으로 응력을 받는 부재에 주응력과 평행한 방향으로 필릿용접이나 부분용입 그루브용접으로 부착된 횡방향으로 응력을 받는 상세(예를 들면, 측면 연결판)의 모재부      (주의:조건 6.1 또한 검토해야 한다.) </td> <td> 조건 5.4 참조 </td> <td>   </td> <td colspan="2">   </td> <td colspan="2">   </td> <td> <img src="../../assets/4ccff04378e983874a1c0c7ba962c735cf667582b5400a45389460874959c6f1.gif" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 7 - 종방향으로 응력을 받는 용접 부착물 </td></tr><tr> <td> 7.1 변화부 반경을 포함하지 않는 이음부가 주응력 방향과 평행 또는 수직한 방향으로 각각 길이가 L이고 두께가 t로 그루브용접 또는 필릿용접으로 부착된 종방향으로 응력을 받는 부재의 모재부     - L&lt;50 mm   - 50 mm≤L≤12 t 또는 100 mm   - L&gt;12 t 또는 100 mm   - t&lt;25 mm   - t≥25 mm </td> <td>                 C D   E  E' </td> <td>                 69.0 48.3   31.0 17.9 </td> <td>                 34.5 24.2   15.5 9.0 </td> <td> 용접 지단부에서의 주부재   </td> <td> <img src="../../assets/dacf305e411ccb15d640586604d965ef87072794dadf9ae301aeac43583f9326.gif" alt="KCSC image"> </td></tr><tr> <td> 7.2 부재단면 연결부의 양측을 따라서 거셋이나 연결판에 종방향 필릿용접으로 연결되는 L형강 또는 T형강의 모재부. 피로응력범위는 부재의 유효순단면적(Ae)을 적용하여 계산한다. 유효순단면적은 다음과 같이 산정한다. Ae = U․Ag U = (1-x/L) Ag : 부재의 총단면적 x : 부재의 도심에서 거셋 혹은 연결판 표면까지의 거리 L : 종방향 용접의 최대길이 응력범위를 계산할 때 연결의 편심으로 인한 모멘트효과는 무시한다.  </td> <td> E </td> <td> 31.0 </td> <td> 15.5 </td> <td> 연결부재의 필릿용접 지단부 </td> <td> <img src="../../assets/70b4e0bb3604b3b4fdb9b973c807246568e923478ac1398b83e247c13a99f627.png" alt="KCSC image"> </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 7 - 종방향으로 응력을 받는 용접 부착물 </td></tr><tr> <td> 7.3 축력을 받는 부재의 종방향용접이 끝나는 부분의 모재부. 용접부의 응력을 균형화 시키기 위해 용접은 부재축의 각각의 면에 위치한다.   - t≤12 mm   - t&gt;12 mm </td> <td>             E  E' </td> <td>             31.0 17.9 </td> <td>             15.5 9.0 </td> <td> 용접 끝단부에서 시작되어 모재부로 진전 </td> <td> <img src="../../assets/379e09df5f971c017f338b3ce7d354e1c7ca990fed128973f76bc1bd8c25b3f5.png" alt="KCSC image"> </td></tr><tr> <td> 7.4 필릿용접이나 부분용입 그루브용접으로 부착되고 용접단을 매끈하게 연마하였으며 변화부의 반경이 R인 종방향 응력을 받는 모재부 (상세에 작용하는 횡방향 하중의 유무와는 관계없음)    - R&gt;50 mm   - R≤50 mm </td> <td>                 D E </td> <td>                 48.3 31.0 </td> <td>                 24.2 15.5 </td> <td> 용접 끝단부에서 시작되어 모재부로 진전 </td> <td> <img src="../../assets/e2c83b4ea704f0fae75645cff1ba4a55924dc12f630af2995d97cf536020d124.png" alt="KCSC image"> </td></tr><tr> <td colspan="6"> 유형 8 - 기타 </td></tr><tr> <td> 8.1 리브와 바닥판간 용접 - 용접이전에 용접루트 간격이 0.5 mm 이하인 단일면 80%(최소 70% 이상) 용입 용접부 </td> <td> C       </td> <td> 69.0 </td> <td> 34.5 </td> <td> 그림 참조       </td> <td> <img src="../../assets/0483ecad3632156c217f4003b44f84fed90afffaa34540d14b8f4a23c6a5b665.gif" alt="KCSC image"> </td></tr><tr> <td> 8.2 리브용접 이음부 - 용접간격이 리브의 두께보다 크고 영구받침봉이 그대로 남아있는 맞대기 일면 그루브용접부 </td> <td> D   </td> <td> 48.3 </td> <td> 24.2 </td> <td> 그림 참조   </td> <td> <img src="../../assets/e4a3e2a1df9f42137f281ffe5b1b419807cf664a161f54aa21fce6d1e64f3e67.gif" alt="KCSC image"> </td></tr><tr> <td> 8.3 볼트가 적용된 리브이음부 - 고장력 마찰접합된 전단면 적용 모재부   </td> <td> B   </td> <td> 110.0 </td> <td> 55.0 </td> <td> 그림 참조   </td> <td> <img src="../../assets/097d2ecf4fa4cae05ea137b61f1501f9e7d96f5e2b93c7aba3c76cec76e9abad.gif" alt="KCSC image"> </td></tr></tbody></table>

<table><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 8 - 기타 </td></tr><tr> <td> 8.4 바닥판이음부 - 영구받침봉이 그대로 남아있는 횡방향 또는 종방향 맞대기 일면 그루브용접부   </td> <td> D     </td> <td> 48.3 </td> <td> 24.2 </td> <td> 그림 참조   </td> <td> <img src="../../assets/9e99c44cfbbd592d65d7fba59ade72344f6be6f65796aed482de6d108b4bf440.gif" alt="KCSC image"> </td></tr><tr> <td> 8.5 리브의 횡리브 또는 가로보 용접부-횡리브 또는 가로보에 필릿 또는 완전용입용접된 리브용접부   </td> <td> C   </td> <td> 69.0 </td> <td> 34.5 </td> <td> 그림 참조   </td> <td> <img src="../../assets/c8653ba2cd0c9122d224648d2709cc38c665100e8e8d341bfeeebfa4bb06667e.gif" alt="KCSC image"> </td></tr><tr> <td> 8.6 리브와 용접된 횡리브 또는 가로보의 웨브 - 리브와 필릿, 부분용입 또는 완전용입용접된 횡리브 또는 가로보의 웨브 용접부 </td> <td> C     </td> <td> 69.0 </td> <td> 34.5 </td> <td> 그림 참조 </td> <td> <img src="../../assets/334174e6dba4be85f727a2176438c139b87f54fdf0884c900174a8916113c00f.gif" alt="KCSC image"> </td></tr><tr> <td> 8.7 횡리브 또는 가로보 절곡부 - 끝단이 강구조시방서에 따라 “매끈하게” 가스절단된 모재     (벌크헤드플레이트 절곡부) </td> <td> B     </td> <td> 110.0 </td> <td> 55.0 </td> <td> 그림 참조     </td> <td> <img src="../../assets/80f2b30b86e2c798cb5d0301fc2245602a83141c00d1878af983f04672dca745.gif" alt="KCSC image"> </td></tr><tr> <td> 8.8 절곡부에서의 리브판 - 횡리브 또는 가로보와 필릿, 부분용입 또는 완전용입용접된 지점의 리브판    (벌크헤드플레이트와 횡리브 또는 가로보와 필릿, 부분용입 또는 완전용입용접된 지점의 벌크페드플레이트) </td> <td> C     </td> <td> 69.0 </td> <td> 34.5 </td> <td> 그림 참조   </td> <td> <img src="../../assets/e9fcb170398214a493d1a29a183e551d48aca7dcbea422a9771fdb6b99bb46fc.gif" alt="KCSC image"> </td></tr><tr> <td> 8.9 횡리브 또는 가로보, 바닥판과 리브의 교차점 </td> <td> E   </td> <td> 31.0 </td> <td> 15.5 </td> <td> 그림 참조   </td> <td> <img src="../../assets/0eb1c6e3dc69058dea68d4cbb14f3842ff6f1e4750e778db68ced725e8a11044.gif" alt="KCSC image"> </td></tr><tr> <td colspan="6"> 주의 1) 필릿이나 부분 용입용접부에서 응력이 면내성분에 의해 지배되는 경우에는 식 (4.1-5)가 고려되어야 한다. 이러한 경우, <img src="../../assets/cfce8193fa72739b0c25f45ea185d51323cc0d5b91bf85c038e925e71493d993.gif" alt="KCSC image">는 두께의 중심에서 계산되어야 한다. </td></tr></tbody></table>

<table><caption>표 4.1-1 하중유발피로에 대한 상세범주(계속)</caption><tbody><tr> <td> 상세설명 </td> <td> 범주 </td> <td> 일정 진폭 피로한계 값((ΔF)TH) (MPa) </td> <td> 무한수명 피로한계 값((ΔF)CL) (MPa) </td> <td> 균열발생 가능위치 </td> <td> 그림(예) </td></tr><tr> <td colspan="6"> 유형 9 - 기타 </td></tr><tr> <td> 9.1 필릿이나 자동 스터드 용접에 의해 부착된 스터드형태의 전단연결재 부근의 모재부 </td> <td> C       </td> <td> 69.0 </td> <td> 34.5 </td> <td> 모재의 용접단부     </td> <td> <img src="../../assets/55680812a76eb40c94925530601d43d4952fd5c6ad7f7f1b6274804570b5bd55.png" alt="KCSC image"> </td></tr><tr> <td> 9.2 축방향 인장을 받는 F8T 볼트      축방향 인장을 받는 F10T(S10T) 볼트      축방향 인장을 받는 F13T(S13T) 볼트 </td> <td>   </td> <td> 100   110     80 </td> <td> 50   55     40 </td> <td> 그림참조     </td> <td> <img src="../../assets/9f5d314ee9d550d68b226f7623bd88a3cce4386d5b3e57f5407eb1bd525ff254.png" alt="KCSC image"> </td></tr><tr> <td> 9.3 플러그 또는 슬롯용접에서의 모재부 </td> <td> E </td> <td> 31.0 </td> <td> 15.5 </td> <td> 플러그 및 슬롯용접 끝부분의 모재부에서 시작되어 모재부로 진전 </td> <td> <img src="../../assets/a42682e014b1f2f88b90b4814e1070945f8e81feddb13ace76a96e2c753631ea.png" alt="KCSC image"> </td></tr></tbody></table>

##### 4.1.2.4 구속을 줄이기 위한 상세

(1) 용접 구조물은 구속-유발파단을 일으킬 수 있는 심한 구속에 의해 응력이 발생 될 수 있는 상세 및 균열과도 같은 기하학적 불연속부를 갖지 않도록 상세를 설계해야 한다.

(2) 작용 응력방향과 평행한 수평보강재 용접부와 수직보강재 용접부 교차부에는 용접지단 사이의 간격이 최소 25 mm 이상 되도록 설계한다.

##### 4.1.2.5 피로강도

(1) 일정진폭응력에 대한 각 상세별 공칭피로강도는 다음과 같다.

<img src="../../assets/fee8281bb0fa6b5665cddf3b01a645173475ef45c1ab70a507e69c8dc61dd489.gif" alt="KCSC image">           (4.1-2)

(2) 다양한 진폭응력에 대한 각 상세별 공칭피로강도는 다음과 같다.

<img src="../../assets/fee8281bb0fa6b5665cddf3b01a645173475ef45c1ab70a507e69c8dc61dd489.gif" alt="KCSC image">           (4.1-3)

<img src="../../assets/514695a4781ca97cc352f1cf706b15869acfd611b966ca48e3b9470a112a8e98.gif" alt="KCSC image">   (4.1-4)

여기서, <img src="../../assets/9694ed6b020083d475b5bf3011a9ac2e915739bba59a4a15f2f1d5f6371a1cbc.gif" alt="KCSC image"> : 대상 구조상세가 설계수명 동안 받을 것으로 예상되는 활하중에 의한 응력범위 반        복횟수

<img src="../../assets/e3e2f499f41e2d20580c88a3939a2a968a1623afc57cf44a991688f05f1493cf.gif" alt="KCSC image">  :  표 4.1-2에 주어진 일정진폭 피로한계값 (MPa)

<img src="../../assets/cff48c56e05eb83fb35781bdf2a95e09902dde0625ee4f68f0ccf03c4cc04550.gif" alt="KCSC image">  :  표 4.1-3에 주어진 무한수명 공칭피로강도 (MPa)

<img src="../../assets/c6e125069461dce2f2b8179ccbd3753df1626a666dc6e8efd27ce0b9c0346c97.gif" alt="KCSC image"> : 일정진폭 피로한계값(<img src="../../assets/e3e2f499f41e2d20580c88a3939a2a968a1623afc57cf44a991688f05f1493cf.gif" alt="KCSC image">)에 해당하는 응력범위 반복횟수 (표 4.1-2)

<img src="../../assets/b4896532b81b700a7a260d38d48a75e3f7abacdd67ea69b9f47246511a4e4426.gif" alt="KCSC image"> : 무한수명 응력범위(cut-off limit)에 해당하는 응력범위 반복횟수 (표 4.1-3)

(3) 그림 4.1-1은 범주 A에서 E'까지의 공칭피로강도를 나타낸 그래프이다.

<img src="../../assets/1d4330d415cd13021f0b234f41487e55ed9903f7f69f662cd9052a456a36254b.png" alt="KCSC image">

그림 4.1-1 피로강도곡선

(4) <img src="../../assets/8f025028ecc279a1c20851828ac269f37484a7befbb3115bcb58eef1e07ccffd.gif" alt="KCSC image">이 <img src="../../assets/bb4b061fbe6eaa3838705c46581aa03a9fd1a2133cbcd2a42ba7143385ccf50e.gif" alt="KCSC image">을 초과하거나 트럭 교통량을 명확히 규정할 수 없는 경우는 표 4.1-3에 주어진 무한수명에 해당하는 공칭 피로강도 <img src="../../assets/37839d4d1d5d086e175c6c07c3787f6e2f692ad24bba0857ffe732cd8d2a6247.gif" alt="KCSC image">를 적용할 수 있다.

(5) 불연속된 판에 의해 하중을 받고 응력방향과 수직한 방향으로 필릿용접 또는 부분용입 그루브용접 연결된 상세부 모재에 대한 공칭피로강도는 다음과 같다.

<img src="../../assets/ecb0206ae4ece20f8049458010566d36e7279c6068b27afaa5407bb7b16b0ec2.gif" alt="KCSC image">     (4.1-5)

여기서, <img src="../../assets/372110b8e76544821c8b4ae50d39da6fe6e431f61aa51d9262587f9d29ea88a3.gif" alt="KCSC image"> : 상세범주 C에 대한 공칭피로강도 (MPa)

<img src="../../assets/58b01515138ff6a7f4b1b7077e1a81b32f7d7795280fbd4db30cfb01533112d3.gif" alt="KCSC image"> : 하중 전달판의 두께방향으로의 용접루트 사이 간격 (mm)

(필릿용접의 경우 (<img src="../../assets/5befdaa6ee5dec07a2aae0104bc4300b99bc1e33a71cd482dde518cdd0e7c9a2.gif" alt="KCSC image">)는 1.0임.)

<img src="../../assets/8f476a049fddbeb64288994bda56868b80be7e25fdb399a04e6985880f05a969.gif" alt="KCSC image"> : 하중을 받는 판의 두께 (mm)

<img src="../../assets/9098977a2c25177475c532d59eb5e7f13c24d8659c25b340c9698aac29d06dbe.gif" alt="KCSC image"> : 하중 전달판 두께방향의 필릿용접의 각장 (mm)

<table><caption>표 4.1-2 일정진폭 피로한계값(<img src="../../assets/927bf52214eb045a854c780b5f213809f4dbb6c7104eb85487a3eb0465a0e5a4.gif" alt="KCSC image">) 및 반복횟수(<img src="../../assets/e82aa6a5443f027200d3340d70222b3ea3617be3a4c30103467fe4ce6bf90cc2.gif" alt="KCSC image">)</caption><tbody><tr> <td> 상세범주 </td> <td> <img src="../../assets/927bf52214eb045a854c780b5f213809f4dbb6c7104eb85487a3eb0465a0e5a4.gif" alt="KCSC image">(MPa) </td> <td> <img src="../../assets/e82aa6a5443f027200d3340d70222b3ea3617be3a4c30103467fe4ce6bf90cc2.gif" alt="KCSC image">(×106) </td></tr><tr> <td> A </td> <td> 165.0 </td> <td> 1.83 </td></tr><tr> <td> B </td> <td> 110.0 </td> <td> 2.95 </td></tr><tr> <td> B' </td> <td> 82.7 </td> <td> 3.54 </td></tr><tr> <td> C </td> <td> 69.0 </td> <td> 4.38 </td></tr><tr> <td> C' </td> <td> 82.7 </td> <td> 2.55 </td></tr><tr> <td> D </td> <td> 48.3 </td> <td> 6.40 </td></tr><tr> <td> E </td> <td> 31.0 </td> <td> 12.12 </td></tr><tr> <td> E' </td> <td> 17.9 </td> <td> 22.32 </td></tr><tr> <td> 축방향인장을 받는 F8T 볼트 </td> <td> 100.0 </td> <td> 0.84 </td></tr><tr> <td> 축방향인장을 받는 F10T(S10T) 볼트 </td> <td> 110.0 </td> <td> 0.77 </td></tr><tr> <td> 축방향인장을 받는 F13T(S13T) 볼트 </td> <td> 80.0 </td> <td> 0.84 </td></tr></tbody></table>

<table><caption>표 4.1-3 무한수명 공칭피로강도(<img src="../../assets/5833adb675d9d96d441cff4a5d9f38db2a51cd115fc9ddda11d29ac23461319f.gif" alt="KCSC image">) 및 반복횟수(<img src="../../assets/803353e394a8277f11245489ddbd907e8eca1921bad666d4714656fb4419264a.gif" alt="KCSC image">)</caption><tbody><tr> <td> 상세범주 </td> <td> <img src="../../assets/5833adb675d9d96d441cff4a5d9f38db2a51cd115fc9ddda11d29ac23461319f.gif" alt="KCSC image"> (MPa) </td> <td> <img src="../../assets/803353e394a8277f11245489ddbd907e8eca1921bad666d4714656fb4419264a.gif" alt="KCSC image">(×106) </td></tr><tr> <td> A </td> <td> 82.5 </td> <td> 58.41 </td></tr><tr> <td> B </td> <td> 55.0 </td> <td> 94.49 </td></tr><tr> <td> B' </td> <td> 41.4 </td> <td> 113.11 </td></tr><tr> <td> C </td> <td> 34.5 </td> <td> 140.27 </td></tr><tr> <td> C' </td> <td> 41.4 </td> <td> 81.47 </td></tr><tr> <td> D </td> <td> 24.2 </td> <td> 204.76 </td></tr><tr> <td> E </td> <td> 15.5 </td> <td> 387.77 </td></tr><tr> <td> E' </td> <td> 9.0 </td> <td> 714.17 </td></tr><tr> <td> 축방향인장을 받는 F8T 볼트 </td> <td> 50.0 </td> <td> 6.75 </td></tr><tr> <td> 축방향인장을 받는 F10T(S10T) 볼트 </td> <td> 55.0 </td> <td> 6.13 </td></tr><tr> <td> 축방향인장을 받는 F13T(S13T) 볼트 </td> <td> 40.0 </td> <td> 6.75 </td></tr></tbody></table>

#### 4.1.3 변형유발피로

(1) 모든 횡방향 부재를 종방향 부재의 단면을 포함하는 적절한 구조요소에 연결하여, 예상하였거나 예상치 못한 하중을 전달하기에 충분한 하중경로를 제공해 주어야 한다. 이러한 하중경로는 여러 구조요소를 용접 또는 볼트로 연결하여 확보할 수 있다.

(2) 웨브의 좌굴과 면외 변형을 제어하기 위해 KDS 14 31 10(4.3.3.1.5.3)의 규정을 만족해야 한다.

##### 4.1.3.1 수직연결판

(1) 연결판은 다음과 같은 단면의 압축 및 인장플랜지 모두에 대해 용접 또는 볼트를 이용해 연결되어야 한다.

① 내·외부 다이아프램이나 가새는 횡방향 연결판 또는 연결판으로서의 기능을 갖는 수직보강재에 부착해야 한다.

② 가로보는 횡방향 연결판 또는 연결판으로서의 기능을 갖는 수직보강재에 부착해야 한다.

③ 특별한 조건이 주어지지 않는 한, 용접 및 볼트연결은 직선교의 경우 90,000 N의 횡하중에 저항하도록 설계되어야 한다.

##### 4.1.3.2 수평연결판

(1) 플랜지에 수평연결판을 붙이는 것이 곤란할 경우에는, 보강된 웨브에 부착되는 수평연결판은 플랜지에서 플랜지폭의 1/2 이상 떨어져야 한다. 비보강 웨브에 부착된 수평연결판은 플랜지에서 150 mm 이상 및 플랜지 폭의 1/2 이상 떨어져야 한다.

(2) 수평연결판으로 연결된 수평 가새 부재의 끝은 웨브 및 수직보강재로부터 최소 100 mm의 거리를 유지해야만 한다.

(3) 보강재가 사용된 웨브의 수평연결판은 보강재가 웨브와 같은 면에 있는 경우든 없는 경우든 모두, 보강재의 중심선에 맞추어 설치되어야 한다. 수평연결판과 보강재가 웨브의 같은 면에 위치한 경우에는 수평연결판을 보강재에 부착해야 한다. 이 경우에 수직보강재는 압축플랜지로부터 인장플랜지까지 연속되어 있어야 하며, 양쪽 플랜지 모두에 부착되어야 한다.

##### 4.1.3.3 강바닥판

(1) 강바닥판에 대한 구조상세는 강바닥판 조항의 규정을 만족해야 한다.

### 4.2 인성요구조건

(1) 국내의 지역별 온도구역은 표 4.2-1에 따르며, 인장 또는 교번응력을 받는 주부재의 사용강재는 표 4.2-2에 따라서 샤르피흡수에너지로 나타내는 저온인성규격을 만족해야 한다.

(2) 인장 또는 교번응력을 받는 주부재의 최대 허용판두께는 교량이 건설되는 지역의 온도구역에 따라 표 4.2-2에 규정한 값으로 한다.

(3) 인장 또는 교번응력을 받는 주부재는 도면과 공사시방서 등에 명시해야 한다.

<table><caption>표 4.2-1 국내 지역별 최저 공용온도에 따른 온도구역 구분</caption><tbody><tr> <td> 구분 </td> <td> 최저 공용온도(T)2) </td> <td> 대상지역1) </td></tr><tr> <td rowspan="5"> 온도구역 Ⅰ </td> <td rowspan="5"> -15 ℃≤T </td> <td> 부산, 울산, 광주 전체지역 </td></tr><tr> <td> 전라남도 전체지역 </td></tr><tr> <td> 경상남도 전체지역 </td></tr><tr> <td> 경상북도 전체지역(온도구역II 지역 제외) </td></tr><tr> <td> 제주도 전체지역 </td></tr><tr> <td rowspan="6"> 온도구역 Ⅱ </td> <td rowspan="6"> -25 ℃≤T&lt;-15 ℃ </td> <td> 서울, 인천, 대구, 대전 전체지역 </td></tr><tr> <td> 경기도 동부를 제외한 지역 </td></tr><tr> <td> 충청남도 전체지역 </td></tr><tr> <td> 전라북도 전체지역 </td></tr><tr> <td> 경상북도 내륙지역 </td></tr><tr> <td> 강원도 해안지역 </td></tr><tr> <td rowspan="3"> 온도구역 Ⅲ </td> <td rowspan="3"> -35 ℃≤T&lt;-25 ℃ </td> <td> 경기도 동부지역(동두천, 이천, 양평 등) </td></tr><tr> <td> 강원도 내륙지역 </td></tr><tr> <td> 충청북도 전체지역 </td></tr><tr> <td colspan="3"> 주 1) 교량이 건설되는 지역의 온도구역 구분이 명확하지 않은 경우에는, 대상지역의 기상청 관측자료를 기준으로 최근 30년 내 최저기온에 따라 온도구역을 구분한다.    2) 최저 공용온도(T)라 함은 교량이 건설되는 지역의 최근 30년 내 최저기온(100년 재현주기 최저 기온과 유사)을 말한다. </td></tr></tbody></table>

<table><caption>표 4.2-2 인장 또는 교번응력을 받는 주부재의 강종별 인성규격과 온도구역 별 최대 허용판두께</caption><tbody><tr> <td colspan="4"> 온도구역 및 강종 </td> <td> 온도구역 Ⅰ (-15℃)1) </td> <td> 온도구역 Ⅱ (-25℃)1) </td> <td> 온도구역 Ⅲ (-35℃)1) </td></tr><tr> <td rowspan="2"> 구분 </td> <td rowspan="2"> 기호 </td> <td colspan="2"> 충격시험3) </td> <td colspan="3" rowspan="2"> 최대 허용판두께2) (mm) </td></tr><tr> <td> 시험온도 </td> <td> 샤르피 흡수에너지 </td></tr><tr> <td rowspan="4"> 용접 구조용 압연 강재 </td> <td> SM275A SM275B SM275C SM275D </td> <td> 20℃ 0℃ -20℃ -40℃ </td> <td> 27J 이상 27J 이상 27J 이상 27J 이상 </td> <td> 40 40 100 100 </td> <td> 40 40 100 100 </td> <td> 40 40 90 100 </td></tr><tr> <td> SM355A SM355B SM355C SM355D </td> <td> 20℃ 0℃ -20℃ -40℃ </td> <td> 27J 이상 27J 이상 27J 이상 27J 이상 </td> <td> 40 40 100 100 </td> <td> 40 40 80 100 </td> <td> 35 40 70 100 </td></tr><tr> <td> SM420A SM420B SM420C SM420D </td> <td> 20℃ 0℃ -20℃ -40℃ </td> <td> 27J 이상 27J 이상 27J 이상 27J 이상 </td> <td> 40 40 80 100 </td> <td> 35 40 65 100 </td> <td> 30 40 55 80 </td></tr><tr> <td> SM460B SM460C </td> <td> 0℃ -20℃ </td> <td> 47J 이상 27J 이상 </td> <td> 65 75 </td> <td> 55 60 </td> <td> 45 50 </td></tr><tr> <td rowspan="3"> 용접 구조용 내후성 열간 압연 강재 </td> <td> SMA275B SMA275C </td> <td> 0℃ -20℃ </td> <td> 27J 이상 27J 이상 </td> <td> 40 100 </td> <td> 40 100 </td> <td> 40 90 </td></tr><tr> <td> SMA355B SMA355C </td> <td> 0℃ -20℃ </td> <td> 27J 이상 27J 이상 </td> <td> 40 100 </td> <td> 40 80 </td> <td> 40 70 </td></tr><tr> <td> SMA460 </td> <td> 0℃ </td> <td> 47J 이상 </td> <td> 65 </td> <td> 55 </td> <td> 45 </td></tr><tr> <td rowspan="3"> 교량 구조용 압연 강재 </td> <td> HSB380 HSB380L HSB380W </td> <td> -5℃ -20℃ -5℃ </td> <td> 47J 이상 47J 이상 47J 이상 </td> <td> 85 100 85 </td> <td> 70 95 70 </td> <td> 60 80 60 </td></tr><tr> <td> HSB460 HSB460L HSB460W </td> <td> -5℃ -20℃ -5℃ </td> <td> 47J 이상 47J 이상 47J 이상 </td> <td> 70 95 70 </td> <td> 60 80 60 </td> <td> 50 65 50 </td></tr><tr> <td> HSB690 HSB690L HSB690W </td> <td> -20℃ -40℃ -20℃ </td> <td> 47J 이상 47J 이상 47J 이상 </td> <td> 55 80 55 </td> <td> 45 70 45 </td> <td> 40 60 40 </td></tr><tr> <td colspan="7"> 주1) 선형보간법에 따라 최대 허용판두께를 산정할 때 사용되는 각 구역별 기준 공용온도. 주2) 교량이 건설되는 지역의 최근 30년 내 최저기온(T)를 알고 있는 경우, 주 1의 기준공용온도에 따른 선형보간법을 적용하여 최대 허용판두께를 산정해도 좋다. 예를 들어 SM355C의 경우, 어느 지역의 최저기온(T)이 -20℃라면 구역 Ⅰ의 -15℃와 구역 Ⅱ의 -25℃를 기준으로 하여 최대 허용판 두께는 90 mm가 된다. 단, 최저기온의 범위가 -35℃≤T<img src="../../assets/871fb977d25f72fee93a17c99e46635f74c1d210efbbba2838206204c31efabc.gif" alt="KCSC image">-15℃일 때만 선형 보간을 적용할 수 있다. 주3) KS B 0810 “금속 재료 충격 시험 방법”에 따라 측정하며 강재의 인성을 충격에 대한 에너지흡수능력으로 표현하는 값임. (Fs=0.5Fy) </td></tr></tbody></table>

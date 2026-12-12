---
code: "KDS 31 40 10"
source_id: 5913
revision_date: "2026-02-23"
effective_date: "2026-02-23"
source_url: "https://www.kcsc.re.kr/standardCode/viewer/KDS%2031%2040%2010:2026-02-23"
name: "냉동냉장 부하계산"
captured_blocks_sha256: "94ddeb11bc9afa7519b7efe77b6564854ebf98c0ab7f9584cb3e662f9d1550d5"
---

# KDS 31 40 10 냉동냉장 부하계산

## 1. 일반사항

### 1.1 목적

이 기준은 냉동냉장 등의 부하계산 설계를 규정한다.

### 1.2 적용 범위

(1) 이 기준은 냉동냉장 식품 및 기타 저온저장과 관련된 건축물의 부하계산에 적용된다. 동결, 제빙 및 저빙, 프리져 등의 부하계산은 이 기준을 응용한다.

(2) 이 기준은 “1.1 목적” 및 “1.2 적용 범위 (1)”을 원칙으로 하나 초저온 및 의약품 보관, 풀필먼트(Fulfillment) 등의 유통형 창고 등 특수시설 건축물 부하계산은 설계자가 별도 기준을 적용할 수 있다.

### 1.3 고려사항

(1) 이 기준에 나타나 있지 않는 것은 KDS 31 40 05 냉동냉장설비 일반 규정에 따른다.

(2) 냉동냉장고는 냉장실 단위면적당 적재용량이 용도에 따라 다양하게 변화되므로 공칭 냉동톤과 실수용 톤과는 용어를 구별해서 사용한다.

(3) 공칭 냉동톤은 냉장실 유효용적 2.5 ㎥당 1톤으로 계산한다.

(4) 유효용적은 벽 등의 구획 중심선에서 측정한 바닥 면적에 바닥 표면에서 천정보의 하단 또는 덕트 하단까지의 높이 중 낮은 쪽의 높이를 곱하고 여기에 기둥이나 방열재 두께 등에서 오는 손실을 고려하여 0.9를 곱하고 위의 (3)을 이용하여 아래와 같이 계산한다.

공칭 냉동톤 = 냉장고의 바닥면적, ㎡ × 유효 높이, m × 0.9 × 0.4             (1.3-1)

(5) 냉장실 실수용 톤의 계산은 보관 상품의 종류에 따라 다르므로 실제 냉동창고에 적재되는 최대 파레트의 수량을 계산하고 파레트당 적재하중을 곱하여 계산하는 방법이 일반적이다.

(6) 부하계산은 에너지를 효율적으로 절약할 수 있는 방법으로 하되 냉장실 외벽 표면에 이슬이 발생하지 않아야 한다.

## 2. 조사 및 계획

내용 없음.

## 3. 재료

내용 없음.

## 4. 냉장부하계산

냉장부하 계산을 고려하는 요소로는 외부침입열, 냉각열, 발생열, 환기열, 기타 등으로 나눌 수 있으며 환기열과 기타열량은 대략적으로 침입열, 냉각열, 발생열 등의 합계 값의 35%로 계산할 수 있다.

### 4.1 외부침입열

천정, 외벽, 내벽, 바닥 등 단열면의 크기, 위치에 따라 다르게 나타나며 각 단열면의 열부하는 면적에 비례하여 크게 나타나고, 각 단열면의 일사량에 의한 실내외의 온도 차이에 따라 다르게 산출된다. 외기온도는 기상자료를 참고하여 각 지역의 최고온도 평균치를 사용하되 특수한 용도에 따라서는 최고온도를 기준으로 할 수 있다.

(1) 벽면의 침입열

 벽면에서의 침입열은 외기에 면한 벽면의 면적에 비례하며, 구조체에서 총괄열전달계수와 면적, 외기와의 온도차의 곱으로써 식(4.1-1)로 계산한다.

<img src="../../assets/b49d7d36e8fcf0b0337b432225a9c3a28fa27b3796d2a3e8e9fe2ada079e4802.gif" alt="KCSC image">                       (4.1-1)

여기서 <img src="../../assets/62ea9553f0410fca38deda91951fde477175fdac284eaa66d0541077079d1809.gif" alt="KCSC image"> : 구조체 총괄열전달계수 kW/(㎡․K)
<img src="../../assets/a80502dc241922dca1d0006c1c7cfc092c4868a4519d57e6b9469b9d6ad140cf.gif" alt="KCSC image"> : 외기와 접한 벽체 면적 ㎡
<img src="../../assets/ba1215e90fdd82d5e0be31f477ade9e8ad27665ef5b9b9e480ab1cfcf7351eb0.gif" alt="KCSC image"> : 외기(<img src="../../assets/3c69a8e3d744efd12050b3dce0f559db8772c84d4a27d9c0e7a2b04f590eaded.gif" alt="KCSC image">)와 냉동고(<img src="../../assets/2080a6a6e549e48c2fa09ebedee62d93bd64e47c4bb144fb75c82c2118287d56.gif" alt="KCSC image">)와의 온도차 K

(2) 외기온도의 보정

 천정, 바닥의 모든 경우에 해당되며, 이들 면에서는 복사열 및 지반에의 접지상황 등을 고려하여 실제의 외기온도로 계산하지 않고 아래의 ① 및 ②와 같이 보정값으로 계산하는 것을 원칙으로 한다. 우리나라의 경우 기상청 자료를 참고하며, 기상청 자료가 없는 지역에서의 평균온도는 통상적으로 33 ℃ 기준을 원칙으로 한다. 또한 외벽방위에 따른 온도차 등을 고려하여 벽면온도를 8월의 월 평균온도에 1～4.5 ℃를 더하여 계산하여야 하나 총부하에 미치는 영향이 크지 않으므로 전술한 바와 같은 벽면에서의 온도 보정값은 사용하지 않을 수 있다.

① 천정의 경우：직천정의 경우와 2중천정의 경우로 대별되어질 수 있으며 일반적으로는 40 ℃로 계산한다. 또한 천정면의 복사열을 고려하여 직천정은 외기온도에 5∼10 ℃, 2중 천정에서는 7∼12 ℃를 더하여 보정값으로 한다.

② 바닥의 경우：저장고의 주요구조에 따라 단열장치의 바닥면이 지면과 접지되어 있는 경우와 지면으로부터 접지하여 있지 않은 경우로 나누어 외기온도에 대한 기준을 정한다. 단열장치가 지면에 접지해 있는 경우에는 15 ℃, 단열장치가 지면과 접지하여 있지 않은 경우에는 25 ℃를 표준으로 한다.

### 4.2 냉각열

(1) 1회 입고량과 입고품의 온도차, 비열 및 냉각율 등에 비례하여 다르게 나타나며, 입고량을 정확하게 계산할 수 있을 때는 계산에 의하여 냉각열량을 구한다. 입고품은 24시간 이내에 냉장실 설계온도에 도달해야 하며, 일반적으로 저온저장시설의 운영실정을 파악하여 결정한다.

 냉장품 보관 온도까지 냉각하기 위한 냉각 열량은 아래의 식(4.2-1)로 계산할 수 있다.

<img src="../../assets/f6d677b19a45ea2a977882136a5203d1b3b0ba2ff65c8feee8e239647953af89.gif" alt="KCSC image">                                           (4.2-1)

여기서,  <img src="../../assets/49b6c223cb3cb9be878a23d46833feba3813ac57e2634d6e4c778ac2721c61dd.gif" alt="KCSC image"> : 1일중 입고되는 냉장품의 중량 kg
<img src="../../assets/1508649ef75e05435b818b935fcf24ebd7f09d366c710d8d9022dc2143bc48a7.gif" alt="KCSC image"> : 냉장품의 비열 J/(kg․K)
<img src="../../assets/980f2b6012c647c39dc752e135a2f6b1817e4b37d96e174b0a978f538c34a0e0.gif" alt="KCSC image"> : 입고 냉장품의 온도  K
<img src="../../assets/07b3c401cd81309b4ec765670fa75ec37069158b89edafc5d5a540824f122ad2.gif" alt="KCSC image"> : 냉장실의 온도  K

(2) 위 식에서 1회 입고량은,

① 공칭수용능력 4000톤 이상：수용능력의 2%

② 공칭수용능력 4000톤 이하 2000톤 이상：수용능력의 2.5%

③ 공칭수용능력 2000톤 이하 1000톤 이상：수용능력의 3%

④ 공칭수용능력 1000톤 이하：수용능력의 4%

로 하며, 소비지형 저장고를 기준으로 하고 입고품의 입고온도는 저장고에 따라  -15℃, -5℃, +10℃, +15℃ 등으로 한다.

 냉장품의 비열은 입고품의 온도가 -15℃ 및 -5℃이면 1.656 kJ/(kg․K), 입고품의 온도가 +10℃ 및 +15℃일 때는 3.348 kJ/(kg․K)로 하며, 만약 별도의 규정이 있으면 그것으로 대체할 수 있다.

### 4.3 발생열

식품을 보관하는 저온저장고내에 발생하는 열량은 유닛쿨러를 사용할 경우에는 송풍기가 저장고 내에서 열을 발생시키고 또한 작업시간 내에는 하역기계, 조명기구, 작업자의 발열 등으로 구별할 수 있다. 이러한 고내 발생열은 각 기기들의 수량 및 용량, 단위 발생량 등에 의하여 구해질 수 있으며 각 기기와 인체의 발열량을 각각 계산한 후 그 합계로서 저장고내의 총 발생열을 구할 수 있다.

(1) 전동 송풍기에 의한 발생열

 전동 송풍기의 총 동력은 아래 식 (4.3-1)로 계산한다. 전동 송풍기의 자동운전에 의한 사용 시간을 1일 16시간으로 하고 정지시간은 1일 8시간으로 적용한다.

<img src="../../assets/5f06460cb0a14302251f395acf6bc0ee9f8a4825304aa99a0c48db36643c4a66.gif" alt="KCSC image">                  (4.3-1)

여기서 <img src="../../assets/4d2de0670aadf36d71a5cb9b08d480e41184ebfb2a4b511d207c9eca657f369f.gif" alt="KCSC image"> : 전동 송풍기 총 동력 kW
<img src="../../assets/7263c1ff882d7de34bd3ec98a4f1be0ad5fff8741bf9192e3f5195d94140cb29.gif" alt="KCSC image"> : 전동 송풍기 수량
<img src="../../assets/b0623a1164da2833727f5370a5cb437e0330bdfe88b805ad0aafae0799bbb62e.gif" alt="KCSC image"> : 1일 동안의 전동 송풍기 사용 시간 h

(2) 하역기계(fork-lift)에 의한 발생열

 하역기계 사용에 의한 발생열은 식(4.3-2)와 같이 계산하며, 하역기계의 주행동력(MP)과 승강동력(EP) 합의 1/2에 단위 발생열을 곱하여 구한다. 또한 저장고 내의 하역기계의 사용은 일반적으로 공칭수용능력 1000톤당 1대를 기준으로 하며, 저장고내의 사용 시간은 1일당 3시간을 기준으로 한다. 표 4.3-1은 하역기계의 적재하중별 동력을 나타낸 것이다.

<img src="../../assets/b98a98ab4fef06b6b7c2cad2feaffa228e081109b63e6cafb302b7f1e2d95122.gif" alt="KCSC image">                  (4.3-2)

여기서 <img src="../../assets/4d2de0670aadf36d71a5cb9b08d480e41184ebfb2a4b511d207c9eca657f369f.gif" alt="KCSC image"> : 하역기기 총 동력 kW
<img src="../../assets/7263c1ff882d7de34bd3ec98a4f1be0ad5fff8741bf9192e3f5195d94140cb29.gif" alt="KCSC image"> : 하역기기의 대수
<img src="../../assets/b0623a1164da2833727f5370a5cb437e0330bdfe88b805ad0aafae0799bbb62e.gif" alt="KCSC image"> : 1일 동안의 하역기기 사용시간 h

<table>
<caption>
표 4.3-1 하역기계의 적재하중별 동력
(단위 : kW)
</caption>
<tbody>
<tr>
<td>
적재하중,
kg</td>
<td>
800</td>
<td>
1000～ 1200</td>
<td>
1500～ 1800</td>
<td>
2000</td>
</tr>
<tr>
<td>
주행동력,
MP</td>
<td>
1.2</td>
<td>
1.6</td>
<td>
2.0</td>
<td>
2.2</td>
</tr>
<tr>
<td>
승강동력,
MP</td>
<td>
3.7</td>
<td>
3.7</td>
<td>
3.7</td>
<td>
7.5</td>
</tr>
<tr>
<td>
합  계
동  력</td>
<td>
4.9</td>
<td>
5.3</td>
<td>
5.7</td>
<td>
9.7</td>
</tr>
</tbody>
</table>

(3) 작업원의 발생열

제품의 입․출고시 하역작업 및 하역기계의 작동을 위한 작업원에 의한 발생열로서, 작업시간에 따른 작업인원의 수, 인체의 단위 발생열량 등으로 계산한다. 일반적으로는 1일당 3시간을 작업 기준으로 하며 작업시간이 명확한 경우에는 실제 시간을 적용한다. 공칭냉동톤 500톤당 1인을 표준으로 하고 아래의 식(4.3-3)과 같이 계산한다. 표 4.3-2는 저온저장고의 온도에 따른 작업원의 단위발열량을 나타낸 것이다.

<img src="../../assets/288cbedc54190ac70361123a38e209cf1e83b5ec60064a8a407d12a04bed5f44.gif" alt="KCSC image">                  (4.3-3)

여기서 <img src="../../assets/4d2de0670aadf36d71a5cb9b08d480e41184ebfb2a4b511d207c9eca657f369f.gif" alt="KCSC image"> : 인체에서 발생하는 열량 kW
<img src="../../assets/7263c1ff882d7de34bd3ec98a4f1be0ad5fff8741bf9192e3f5195d94140cb29.gif" alt="KCSC image"> : 냉장실에서 작업하는 인원수
<img src="../../assets/b0623a1164da2833727f5370a5cb437e0330bdfe88b805ad0aafae0799bbb62e.gif" alt="KCSC image"> : 1일 동안 작업시간 h

<table>
<caption>
표 4.3-2 저장고 온도에 대한 작업원 단위발열량
</caption>
<tbody>
<tr>
<td>
      온도, ℃
작업원</td>
<td>
5</td>
<td>
0</td>
<td>
-5</td>
<td>
-10</td>
<td>
-15</td>
<td>
-20</td>
<td>
-25</td>
<td>
-30</td>
<td>
-40</td>
</tr>
<tr>
<td>
발열량, kW</td>
<td>
0.24</td>
<td>
0.27</td>
<td>
0.30</td>
<td>
0.33</td>
<td>
0.36</td>
<td>
0.39</td>
<td>
0.41</td>
<td>
0.44</td>
<td>
0.50</td>
</tr>
</tbody>
</table>

(4) 전등에 의한 발생열

 제품의 입․출고시 작업을 용이하게 하기 위한 저장고내에 조명기구로써 각 기구의 용량 및 수량, 단위 발생열 및 냉각시간으로 계산하며 식(4.3-4)와 같이 구한다.

<img src="../../assets/362180e8a938e44eee20d24ad239e856d3d4b7dd82e77d362d15c58940e80cfa.gif" alt="KCSC image">                  (4.3-4)

여기서 <img src="../../assets/4d2de0670aadf36d71a5cb9b08d480e41184ebfb2a4b511d207c9eca657f369f.gif" alt="KCSC image"> : 전등 총 동력 kW
<img src="../../assets/7263c1ff882d7de34bd3ec98a4f1be0ad5fff8741bf9192e3f5195d94140cb29.gif" alt="KCSC image"> : 전등 대수
<img src="../../assets/b0623a1164da2833727f5370a5cb437e0330bdfe88b805ad0aafae0799bbb62e.gif" alt="KCSC image"> : 1일 동안의 전등 사용시간 h

이상에서 저장고 내의 총 발생열 <img src="../../assets/35613aa714b14250b0e6b34dec3f374a9098e23a8bb4ae3c3939fbcb65ff4bbb.gif" alt="KCSC image">는 아래의 식(4.3-5)로 나타낼 수 있다.

<img src="../../assets/bab2861c311fe23e4fc687828a4298ff4273fec0ea55b216ac3095e096833ba3.gif" alt="KCSC image">                       (4.3-5)

### 4.4 환기열

(1) 환기열은 입․출고를 위한 문의 개방과 주야 및 계절에 의한 차이를 고려하여 검토한다. 또한 환기열은 기타의 열손실과 함께 침입열, 발생열, 냉각열에 의한 열부하의 35%로 약산할 수 있으나 좀 더 정확하고 근거 있는 계산을 위해서 식(4.4-1)과 같은 방법으로 계산한다. 환기량이 없는 야간과 환기가 이루어지는 주간의 발생열량 부하의 대비는 약 1 : 2 정도로 고려할 수 있다.

<img src="../../assets/c9341c7eb1f9f1d92862b38f89fb9eb45b855b5e7291f5ae151cfc29e545373b.gif" alt="KCSC image">               (4.4-1)

여기서 <img src="../../assets/d503b38b3a3a20e37c7df3229aacfdd401c114544b639b5e9714100d76493d51.gif" alt="KCSC image"> : 냉장실의 유효 내용적 ㎥/h
<img src="../../assets/fe49b307e5864e83c2606aa624f93ad0ae6617a8fa4ff7fa3e3bacde57aef2e3.gif" alt="KCSC image"> : 외부 공기의 엔탈피 KJ/kg
<img src="../../assets/9b31650f125bd87b6b3a5f22f6ae63ac2a5d475c0e5f7a595fb28dd3e147dd35.gif" alt="KCSC image"> : 내부 공기의 엔탈피 KJ/kg
<img src="../../assets/b0623a1164da2833727f5370a5cb437e0330bdfe88b805ad0aafae0799bbb62e.gif" alt="KCSC image"> : 1일 동안 환기 회수

(2) 유효 내용적은 외형 용적에 90%에 해당하는 용적으로 아래의 식(4.4-2)로 구한다.

<img src="../../assets/079d6fc8e18576f92346bb0ffa76a28edf73cdb88c6c3947b81dfddf97a686c0.gif" alt="KCSC image">                  (4.4-2)

여기서 <img src="../../assets/d503b38b3a3a20e37c7df3229aacfdd401c114544b639b5e9714100d76493d51.gif" alt="KCSC image"> : 유효 내용적 ㎥
<img src="../../assets/acea6dcc9087f14d8b9dd5e2e26ceb0fda8d6bdc80fd9bc59e2e70f84a33ded8.gif" alt="KCSC image"> : 건물의 길이(벽 중심선으로 부터) m
<img src="../../assets/4d2de0670aadf36d71a5cb9b08d480e41184ebfb2a4b511d207c9eca657f369f.gif" alt="KCSC image"> : 건물의 폭(벽 중심선으로 부터) m
<img src="../../assets/107cb6989bcdf8281d982543d65b442e06f138642a09843482385d678d6cafeb.gif" alt="KCSC image"> : 건물의 유효높이(보나 덕트의 하단) m

단위 체적당 환기열량과, 내용적과 온도차에 따른 환기횟수는 냉장고 부하계산 설계에 따르며 4.4-1 및 표 4.4-2와 같다.

<table>
<caption>
표 4.4-1 단위체적(1㎥) 당 환기열량, kJ/m3
</caption>
<tbody>
<tr>
<td>
          실내온도

외기온도</td>
<td>
10℃</td>
<td>
0℃</td>
<td>
-10℃</td>
<td>
-20℃</td>
<td>
-30℃</td>
<td>
-40℃</td>
<td>
-50℃</td>
<td>
-60℃</td>
</tr>
<tr>
<td>
-5 ℃</td>
<td>
0</td>
<td>
0</td>
<td>
7.2</td>
<td>
21.6</td>
<td>
43.2</td>
<td>
57.6</td>
<td>
75.6</td>
<td>
93.6</td>
</tr>
<tr>
<td>
0 ℃</td>
<td>
0</td>
<td>
0</td>
<td>
18.0</td>
<td>
32.4</td>
<td>
50.4</td>
<td>
72.0</td>
<td>
86.4</td>
<td>
104.4</td>
</tr>
<tr>
<td>
5 ℃</td>
<td>
0</td>
<td>
7.2</td>
<td>
25.2</td>
<td>
43.2</td>
<td>
61.2</td>
<td>
79.2</td>
<td>
97.2</td>
<td>
118.8</td>
</tr>
<tr>
<td>
10 ℃</td>
<td>
0</td>
<td>
18.0</td>
<td>
32.4</td>
<td>
57.6</td>
<td>
75.6</td>
<td>
97.2</td>
<td>
100.8</td>
<td>
136.8</td>
</tr>
<tr>
<td>
15 ℃</td>
<td>
7.2</td>
<td>
32.4</td>
<td>
50.4</td>
<td>
68.4</td>
<td>
86.4</td>
<td>
108.0</td>
<td>
129.6</td>
<td>
147.6</td>
</tr>
<tr>
<td>
20 ℃</td>
<td>
18.0</td>
<td>
36.0</td>
<td>
61.2</td>
<td>
79.2</td>
<td>
104.4</td>
<td>
126.0</td>
<td>
147.8</td>
<td>
169.2</td>
</tr>
<tr>
<td>
25 ℃</td>
<td>
32.4</td>
<td>
57.6</td>
<td>
75.6</td>
<td>
104.4</td>
<td>
126.0</td>
<td>
147.6</td>
<td>
172.8</td>
<td>
194.4</td>
</tr>
<tr>
<td>
30 ℃</td>
<td>
57.6</td>
<td>
75.6</td>
<td>
104.4</td>
<td>
122.4</td>
<td>
147.6</td>
<td>
172.8</td>
<td>
194.4</td>
<td>
216.0</td>
</tr>
<tr>
<td>
35 ℃</td>
<td>
75.6</td>
<td>
100.8</td>
<td>
126.0</td>
<td>
151.2</td>
<td>
172.8</td>
<td>
201.6</td>
<td>
230.4</td>
<td>
248.4</td>
</tr>
</tbody>
</table>

<table>
<caption>
표 4.4-2 유효내용적과 온도차에 따른 환기횟수(회)
</caption>
<tbody>
<tr>
<td>
        내용적, ㎥
<img src="../../assets/33e5aa10cf3ee8f31c08261a34b5296ea138d9782a41b45c1fbcc85f7492d580.gif" alt="KCSC image"></td>
<td>
200</td>
<td>
300</td>
<td>
500</td>
<td>
1000</td>
<td>
2000</td>
</tr>
<tr>
<td>
70 ℃</td>
<td>
7</td>
<td>
5.5</td>
<td>
4</td>
<td>
2.5</td>
<td>
1.4</td>
</tr>
<tr>
<td>
60 ℃</td>
<td>
6.5</td>
<td>
5</td>
<td>
3.8</td>
<td>
2.3</td>
<td>
1.3</td>
</tr>
<tr>
<td>
35 ℃</td>
<td>
4.5</td>
<td>
3.8</td>
<td>
2.8</td>
<td>
1.7</td>
<td>
1</td>
</tr>
</tbody>
</table>

<img src="../../assets/c28dde9a70c2438c0020d8c73fb3f0cb60c452e63423feba2f5cfe4339c55032.gif" alt="KCSC image">:저장고 내외 온도차.

㈜ 상기 표는 보관형 냉동냉장창고에 적용한다. 저온유통형 물류창고는 운영방식에 따라 환기 회수가 커짐으로 별도로 정하여 적용한다.

### 4.5 기타 발생열/냉동냉장고 저장 산물의 호흡열 등

청과류는 수확 후에도 호흡작용으로 인해 내부에너지를 소모하여 이산화탄소, 수증기 및 열을 방출하며 그 열량은 식 (4.5-1)과 같이 계산할 수 있다. 온도조건, 환경가스 조건 등을 고려하지 않고, 또한 적당한 환기를 하지 않으면 기능장애를 일으키게 되어 일종의 냉장병을 발생시킬 수 있다. 또 입고할 때는 소정의 온도까지 빨리 도달할 수 있도록 예냉조작이 필요하다.

<img src="../../assets/7ad4c3c270aa67f95307d403ef4a0458e623ba7fcf57667a6cc1a7e3691b60ae.gif" alt="KCSC image">                    (4.5-1)

여기서 <img src="../../assets/49b6c223cb3cb9be878a23d46833feba3813ac57e2634d6e4c778ac2721c61dd.gif" alt="KCSC image"> : 1회 입고량 kg
<img src="../../assets/b0623a1164da2833727f5370a5cb437e0330bdfe88b805ad0aafae0799bbb62e.gif" alt="KCSC image"> : 입고 횟수
<img src="../../assets/cdefaa0bbc070035901b1955601a4732909159b15f65209b44ab6c59ea84aba1.gif" alt="KCSC image"> : 호흡열 kW/kg

### 4.6 안전율을 고려한 총부하

일반적으로 안전율을 10%로 할 때, 안전율을 고려한 부하 <img src="../../assets/f7ca176878ee7a4e30209a3259728335c42cbab24bfb4e12318bae7d57a2a506.gif" alt="KCSC image">는 다음의 식(4.6-1)으로 계산할 수 있다.

<img src="../../assets/e7e4f761a2a8d9495c2d104ce898139cf8e1138d68ac45b85c0d73ab6e5be5d2.gif" alt="KCSC image">, kW               (4.6-1)

따라서 저장고내 총 열부하 <img src="../../assets/737a4bb47332b98af3931bf5eff0ce8474654963054db3e0dfc7e0f31833918e.gif" alt="KCSC image">, kW는 아래 식(4.6-2)와 같이 계산된다.

<img src="../../assets/b9a92bfde5e9d0502d7042c83a33e1c944edfcd3fb28d8c0aabf4b64c9721ed7.gif" alt="KCSC image">, kW                    (4.6-2)

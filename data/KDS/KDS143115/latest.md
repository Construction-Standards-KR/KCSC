---
code: "KDS 14 31 15"
source_id: 5307
revision_date: "2024-05-03"
effective_date: "2024-05-03"
source_url: "https://www.kcsc.re.kr/standardCode/viewer/KDS%2014%2031%2015:2024-05-03"
name: "강구조 골조의 안정성 설계기준 (하중저항계수설계법)"
captured_blocks_sha256: "aba617817b5f0f87f7107be0d47efdb5321534bdd6cac17e5c4dd26dc158ba66"
---

# KDS 14 31 15 강구조 골조의 안정성 설계기준 (하중저항계수설계법)

## 1. 일반사항

### 1.1 목적

(1) 이 기준은 강구조 골조의 안정성 확보를 위한 해석 및 설계방법과 최소한의 요구조건을 규정한다.

### 1.2 적용 범위

(1) 이 기준의 규정은 강구조 골조의 안정성 설계에 적용한다.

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

(1) 이 장에서는 안정성에 대한 구조물의 설계를 위해 직접해석법과 대체 설계법에 대한 안정 요구조건, 소요강도 및 설계강도를 계산한다.

① 직접해석법

직접해석법에 의한 설계는 4.2에 따라 소요강도와 설계강도를 계산하며, 모든 구조물에 대하여 사용할 수 있다.

② 대체 해석법

4.3에서 설명한 유효길이법과 4.4에서 설명한 1차해석법은 각 절에서 규정한 제한조건을 만족하는 구조물에 대하여 소요강도와 설계강도를 계산할 수 있으며, 직접해석법의 대체 설계방법으로 사용할 수 있다.

### 4.1 일반적 안정 요구조건

(1) 안정성은 구조물의 전체 및 각 요소에 대하여 만족해야 하며, 구조물과 그 요소들의 안정성에 대해 다음 모든 사항들을 고려하여야 한다.

① 휨, 전단 및 축부재의 변형과 전체구조물의 변위에 영향을 미치는 모든 다른 변형

②  2차효과 (<img src="../../assets/6fb2b822df39316eabb0e40226e12673bee434752ccce8409fcb3481b1b0e027.gif" alt="KCSC image">와 <img src="../../assets/bdd90864e8eea87acda5e7e2ba4fe19e53ab92eb993c60d31067348a6b5245c2.gif" alt="KCSC image">효과)

③ 기하학적 불완전성

④ 비탄성으로 인한 강성저하

⑤ 강성과 강도의 불확실성

(2) 위의 항목에 기술된 효과를 모두 고려하는 안정성에 대한 합리적인 설계방법을 사용할 수 있다. 이러한 설계방법은 4.2, 4.3, 4.4에서 확인되는 설계방법을 포함한다.

### 4.2 직접해석법

(1) 직접해석법에 의한 설계는 4.2.1에 따라 소요강도를 계산하여야 하고 4.2.2에 따라 설계강도를 계산하여야 하며, 모든 구조물에 대하여 사용할 수 있다.

#### 4.2.1 소요강도

(1) 직접해석법 설계에서 구조물을 구성하는 요소들의 소요강도는 4.2.1.1을 만족하는 해석으로부터 결정하여야 한다. 이 해석은 4.2.1.2에 따라 초기 불완전성을 고려하여야 하고 4.2.1.3에 따라 강성을 조정하여야 한다.

##### 4.2.1.1 일반적 해석 요구조건

구조물의 해석은 다음과 같은 조건을 만족하여야 한다.

(1) 이 해석은 휨, 전단 및 축부재의 변형과 구조물의 변위에 영향을 유발하는 모든 구성요소 및 접합부의 변형을 고려하여야 한다. 4.2.1.3의 규정에 따라 구조물의 안정성에 영향을 미치는 모든 강성을 저감시킨다.

(2) 이 해석은 <img src="../../assets/5fe6546fa625c8af50529e98bf81bad554ff70be43c5369d87bf6451d5431c90.gif" alt="KCSC image">와 <img src="../../assets/90dd9285b2914f2a606a1698fe3535d66ed5936782c38a2c15a018bb9f023fd8.gif" alt="KCSC image">효과를 모두 고려하는 2차해석이며, 다음 조건을 만족할 시 구조물의 응답에 <img src="../../assets/90dd9285b2914f2a606a1698fe3535d66ed5936782c38a2c15a018bb9f023fd8.gif" alt="KCSC image">효과를 무시할 수 있다. 압축과 휨을 받는 개별부재의 평가 시 모든 경우에 대하여 <img src="../../assets/90dd9285b2914f2a606a1698fe3535d66ed5936782c38a2c15a018bb9f023fd8.gif" alt="KCSC image">효과를 고려하여야 한다.

①  중력하중들을 주로 수직기둥, 벽 또는 골조를 통해 지지하는 구조물

②  모든 층에서 최대 1차횡변위에 대한 최대 2차횡변위의 비율(4.2.1.3에 규정한 대로 조정된 강성을 사용함)이 1.7 이하

③  고려하는 변위의 방향으로의 모멘트저항골조의 기둥이 구조물에 작용하는 전체중력하중의 1/3 이하를 받을 경우 4.5에 기술된 근사2차해석법은 엄격한 2차해석 대신 사용할 수 있다.

(3) 이 해석은 구조물의 안정성에 영향을 주는 모든 중력과 외력을 고려하여야 한다.

(4) 2차해석은 하중조합을 사용하여 수행하여야 한다.

##### 4.2.1.2 초기 불완전성

구조물의 안정성에 대한 초기 불완전성의 영향은 (1)에 따른 초기 불완전성 직접모델링해석 또는 (2)에서 정의된 가상하중을 적용하여 고려하여야 한다.

(1) 불완전성 직접모델링

구조물은 절점의 공칭위치로부터 발생된 변위를 이용하여 해석한다. 초기변위는 설계에서 고려되는 최댓값이며, 초기변위의 경향은 가장 큰 불안정효과를 제공하는 것이다. 중력하중은 주로 수직기둥, 벽 또는 골조로 지지하면서 최대 1차횡변위에 대한 최대 2차횡변위의 비율이 1.7 이하인 구조물의 해석은 중력하중만 포함된 하중조합에 대해서만 초기 불완전성을 포함하여 해석해야만 한다. 횡하중을 포함하는 하중조합에 대한 구조물의 해석은 초기 불완전성을 포함하지 않는다.

(2) 불완전성의 효과를 나타내는 가상하중의 사용

주로 수직기둥, 벽 또는 골조가 중력하중을 지지하는 구조물에 대하여, 초기 불완전성의 효과를 반영하기 위해 이 기준의 요구조건을 만족하는 가상하중을 사용할 수 있다. 가상하중은 구조물의 공칭 기하학적 형상을 기초로 한 구조물의 모델에 적용하여야 한다.

① 가상하중은 모든 층에 횡하중처럼 작용한다. 아래 ④의 경우를 제외하고 가상하중은 다른 횡하중에 추가되어야 하고 모든 하중조합에 적용되어야 한다. 가상하중의 크기는 다음과 같다.

<img src="../../assets/282b2382202d8c2842bec9cca017b703ded9d4a05f4e6860c34f5d066eec512c.gif" alt="KCSC image">                         (4.2-1)

여기서, <img src="../../assets/3e6bb4eeee92fde0750ad0fc1dde1855b29d4daabcf6850533d5bb4b8d352fd2.gif" alt="KCSC image"> : <img src="../../assets/797e5ec9a17099ad1d268d34677559707211f092b2f081984b7318711b6482af.gif" alt="KCSC image">층에 적용되는 가상하중 (<img src="../../assets/ce3563f5867150e14fd12b021343574d79996bb14af1ff54914df9f5f645ee1f.gif" alt="KCSC image">)

<img src="../../assets/b3d7fca1e7c7cd23112cc64f032ebdf84571c736ad3f90e5d9cea1b5a2588350.gif" alt="KCSC image"> : 하중조합에 의해 <img src="../../assets/797e5ec9a17099ad1d268d34677559707211f092b2f081984b7318711b6482af.gif" alt="KCSC image">층에 적용되는 중력하중 (<img src="../../assets/ce3563f5867150e14fd12b021343574d79996bb14af1ff54914df9f5f645ee1f.gif" alt="KCSC image">)

② 임의의 층에서 가상하중 <img src="../../assets/3e6bb4eeee92fde0750ad0fc1dde1855b29d4daabcf6850533d5bb4b8d352fd2.gif" alt="KCSC image">는 중력하중과 같은 방식으로 분포되어야 한다. 가상하중은 가장 큰 불안정화 효과를 주는 방향으로 적용하여야 한다.

③ 식 (4.2-1)에서 가상하중계수 0.002는 초기의 층수직도 오차 1/500으로부터 얻어진 값이다. 이와 다른 최대 층수직도 오차를 사용하는 것에 대한 타당성이 입증된다면, 가상하중계수는 비례적으로 조정할 수 있다.

④ 최대 2차횡변위에 대한 최대 1차횡변위의 비율(하중조합과 4.2.1.3에서 규정된 조정된 강성으로 결정되는)이 모든 층에 대하여 1.7 이하인 구조물의 경우, 중력하중만 포함된 하중조합에 대한 해석에서만 초기 불완전성을 포함하여야 한다. 횡하중을 포함하는 하중조합에 대한 구조물의 해석은 초기 불완전성을 포함하지 않는다.

##### 4.2.1.3 강성 조정

구성요소의 소요강도를 계산하기 위한 구조물 해석은 다음과 같은 저감된 강성을 사용하여야 한다.

(1) 계수 0.8은 구조물의 안정성에 영향을 미치는 모든 강성에 적용하여야 한다.

(2) 추가적인 계수 <img src="../../assets/cd58bb530756b71d8498b6223af6544e4af99f3ba06bc6ff40b2de01da8df7db.gif" alt="KCSC image">는 구조물의 안정성에 영향을 미치는 모든 부재의 휨강성에 적용하여야 한다.

① <img src="../../assets/b6f45016b483914047154c672f28655de02940cd31a0b8aa7e069cdfb6d67cfa.gif" alt="KCSC image"> 인 경우

<img src="../../assets/1475aa2773c0aad09cca319c93bb925745cef6fc92042a8993dde40f645ed85a.gif" alt="KCSC image">                          (4.2-2)

② <img src="../../assets/1d23c07396bdb11fcdcff2df8885d83de8b414940b9370834f6264f5f77dd7bf.gif" alt="KCSC image"> 인 경우

<img src="../../assets/884e682a5d0907ce2c19bb5a1594e6ca15d2b0c2336bdde19408328a07f2a172.gif" alt="KCSC image">                  (4.2-3)

여기서, <img src="../../assets/8769058cd1eb2d2f63f1acc53c28fe58b9d3163e6dd2810e601ec3bfe785e4fd.gif" alt="KCSC image"> : 하중조합으로 구해진 소요축압축강도 (<img src="../../assets/109b50e2c255027abfb89e5da8d01e4c873dbeace6cbc24075dfdcac8fb303bf.gif" alt="KCSC image">)

<img src="../../assets/af566520ca51897e80e5715befee5ffd3a3a6eb26483f96a9c7200876ec33574.gif" alt="KCSC image"> : 축항복강도(<img src="../../assets/470919dd58ab6ebc76269f6b623fdf95652a922a5f7239b63a7584c8ca8b73ed.gif" alt="KCSC image">) (<img src="../../assets/ce3563f5867150e14fd12b021343574d79996bb14af1ff54914df9f5f645ee1f.gif" alt="KCSC image">)

강구조 부재 구조해석에서 <img src="../../assets/17965555c3fec15c836b87519c8ee676a6197f3d95fb01113538c1c1f02b7edc.gif" alt="KCSC image">에 <img src="../../assets/cd58bb530756b71d8498b6223af6544e4af99f3ba06bc6ff40b2de01da8df7db.gif" alt="KCSC image">배, <img src="../../assets/cafe9f00cfd143b9773661bab064556e23bda2c7a17936d19ecce81362e33ee3.gif" alt="KCSC image">에 0.8배를 하여 계산한다.

(3) 4.2.1.2(2)가 적용되는 구조물에서 가상하중 <img src="../../assets/a1591e1f28ae2ae825d3bf5c914ccd4689088b112f7e43cb9bdd2fc92230c1f9.gif" alt="KCSC image">(<img src="../../assets/b3d7fca1e7c7cd23112cc64f032ebdf84571c736ad3f90e5d9cea1b5a2588350.gif" alt="KCSC image">는 4.2.1.2(2)①에 정의됨)가 모든 하중조합에서 모든 층에 작용되면, <img src="../../assets/1d23c07396bdb11fcdcff2df8885d83de8b414940b9370834f6264f5f77dd7bf.gif" alt="KCSC image"> 인 경우에 <img src="../../assets/4e3d32b3dd377a852cfaa611917dc856e66d2f040b0d0d5793ab47a0b9729b7a.gif" alt="KCSC image">을 사용하는 대신 <img src="../../assets/43326f93fbba0344d2d54ee9b6f091802c46af73be69d1ec5907a4d5e52ed2af.gif" alt="KCSC image">을 사용할 수 있다. 이러한 가상하중은 4.2.1.2(2)④와 상관없이 불완전성을 고려하는 가상하중에 더해진다.

(4) 구조용강을 제외한 재료로 구성된 부재들이 구조물의 안정성에 기여한다고 고려되고, 그리고 다른 재료에 대한 규준과 설계기준들이 강성에 더 큰 감소를 요구한다면, 큰 강성감소를 이러한 부재들에 적용하여야 한다.

#### 4.2.2 설계강도

(1) 직접해석법으로 설계할 경우, 부재와 연결재의 설계강도는 전체구조물의 안정성을 고려하지 않고, KDS 14 31 10(4)와 KDS 14 31 25(4)의 규정에 따라 계산한다. 모든 부재의 유효길이계수 <img src="../../assets/49d8a4e22320dcf1a3fee8f02489112f75379c24ed27d246dac6009883acf00f.gif" alt="KCSC image">는 1을 사용한다. 단, 합리적인 해석으로 1보다 작은 값을 사용할 수 있다.

(2) 개별부재의 비지지길이를 결정하는 가새는 가새절점에서의 부재이동을 제어할 수 있도록 충분한 강성과 강도를 가져야 한다.

### 4.3 유효길이법

#### 4.3.1 제한조건

(1) 유효길이법의 사용은 다음과 같은 조건을 만족하여야 한다.

① 중력하중을 주로 수직 기둥, 벽 또는 골조를 통해 지지하는 구조물

② 모든 층에서 최대 1차횡변위에 대한 최대 2차횡변위의 비율이 1.5 이하이고 임의의 층에서 1차횡변위에 대한 2차횡변위의 비율은 4.5.2.2에서 계산되는 <img src="../../assets/b0e0eca7566a7d0abc64dd0ce668759082958d298e22818027b0b8203631a732.gif" alt="KCSC image">를 취할 수 있다.

#### 4.3.2 소요강도

(1) 부재의 소요강도는 4.2.1.1 요구조건을 만족하는 해석으로부터 결정하여야 한다. 그러나 4.2.1.3에서 명시된 강성감소는 적용하여서는 안 되며 모든 구조용 강재의 공칭강성들을 사용하여야 한다. 해석할 때 가상하중은 4.2.1.2(2)에 따라 적용하여야 한다.

(2) 유효길이법을 적용할 수 있는 모든 경우가 4.2.1.2(2)의 ④조건을 만족하기 때문에 가상하중은 중력하중만 포함된 하중조합에 대한 해석에서만 적용하여야 한다.

#### 4.3.3 설계강도

(1) 부재와 연결재의 설계강도는 KDS 14 31 10 (4)와 KDS 14 31 25(4)의 규정 따라 계산하여야 한다.

(2) 압축을 받는 부재의 유효길이계수 <img src="../../assets/49d8a4e22320dcf1a3fee8f02489112f75379c24ed27d246dac6009883acf00f.gif" alt="KCSC image">는 다음과 같이 계산하여야 한다.

①  가새골조시스템, 전단벽시스템 그리고 그 외 구조시스템(횡적안정성과 횡하중에 대한 저항이 기둥의 휨강성에 의존하지 않는)의 경우, 압축을 받는 부재의 유효길이계수 <img src="../../assets/ac37ce6c9664f8e3742ac92ae98dcdefc924002e1e3993f2be77a1062706fc45.gif" alt="KCSC image">는 1.0으로 한다. 단, 합리적인 구조해석으로 확인하여 1보다 작은 값을 사용할 수 있다.

② 모멘트골조시스템과 기둥의 휨강성이 횡적 안정성과 횡하중에 대한 저항에 기여한다고 여겨지는 시스템들의 경우, 횡적 안정성과 횡하중에 대한 저항에 기여한다고 여겨지는 휨강성을 갖는 기둥의 탄성임계좌굴응력 <img src="../../assets/b8ed7aceaf94b02832396d00fab4ffcc4cc06f78579894e4a9100be88dba6329.gif" alt="KCSC image"> 또는 유효길이계수 <img src="../../assets/ac37ce6c9664f8e3742ac92ae98dcdefc924002e1e3993f2be77a1062706fc45.gif" alt="KCSC image">는 횡변위 좌굴해석으로부터 계산한다. 기둥의 휨강성이 횡적 안정성과 횡하중에 대한 저항에 기여하지 않으면, 그 기둥의 <img src="../../assets/ac37ce6c9664f8e3742ac92ae98dcdefc924002e1e3993f2be77a1062706fc45.gif" alt="KCSC image">는 1.0으로 한다.

③ 최대 1차횡변위에 대한 최대 2차횡변위의 비율이 1.1 이하이면 모든 기둥설계에서 <img src="../../assets/ca0082ca7d90e44402d7437bae2e9ac8beb1e296bfccd8b6026d7b0784c14595.gif" alt="KCSC image">을 사용할 수 있다.

(3) 개별부재의 비지지길이를 결정하는 가새는 가새절점에서의 부재이동을 제어할 수 있도록 충분한 강성과 강도를 가져야 한다.

#### 4.3.4 유효길이계수, K

(1) 회전과 병진운동에 대한 기둥의 양단 지지조건을 적절히 고려하기 위하여 유효길이계수 <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image">를 기둥의 실제 길이에 곱해야 한다. 이상화된 구속 조건이 실제 구속조건을 완전히 충족시킬 수 없기 때문에 표 4.3-1에서 주어진 바와 같이 이상화된 구속 조건에 대한 <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image">의 이론치보다 큰 값을 설계시의 <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image"> 값으로 사용하여야 한다.

<table><caption>표 4.3-1 유효길이계수, <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image"></caption><tbody><tr> <td colspan="7"> 유효길이계수, <img src="../../assets/49d8a4e22320dcf1a3fee8f02489112f75379c24ed27d246dac6009883acf00f.gif" alt="KCSC image"> </td></tr><tr> <td> 점선은 좌굴 형상 </td> <td>   (a) <img src="../../assets/d00774a0934e46a28e9095b4339f88d536731b15551e2fb737ba286b751011f3.png" alt="KCSC image"> </td> <td>   (b) <img src="../../assets/0cb57f783bbc459a1b118be6b3f7699dec9432fed04e7c91bd2e9f384f04ef1b.png" alt="KCSC image"> </td> <td>   © <img src="../../assets/31f314ec7868ea9abab503bfa55d69777b5b322d5c2d06d1ab6a7a8c80dac524.png" alt="KCSC image"> </td> <td>   (d) <img src="../../assets/93b32792032f31f7aab91a3f69fac1af0f2de7b03885120e32c47b1c702ee27d.png" alt="KCSC image"> </td> <td>   (e) <img src="../../assets/a820990a92dd8be0b93b97298b7b5d2ef36c6ab03dc173c828ff06737e0e258f.png" alt="KCSC image"> </td> <td>   (f) <img src="../../assets/2ce7bee78b144ed8cf4b65e28fcc97972fafbf52cb1914d5326a8ddba933d195.png" alt="KCSC image"> </td></tr><tr> <td> <img src="../../assets/62ea9553f0410fca38deda91951fde477175fdac284eaa66d0541077079d1809.gif" alt="KCSC image">의 이론치 </td> <td> 0.5 </td> <td> 0.7 </td> <td> 1.0 </td> <td> 1.0 </td> <td> 2.0 </td> <td> 2.0 </td></tr><tr> <td> 이상화된 지지조건이 근사적으로 성립할 경우 <img src="../../assets/62ea9553f0410fca38deda91951fde477175fdac284eaa66d0541077079d1809.gif" alt="KCSC image">의 설계치  </td> <td> 0.65 </td> <td> 0.80 </td> <td> 1.2 </td> <td> 1.0 </td> <td> 2.1 </td> <td> 2.0 </td></tr><tr> <td> 지지 조건  </td> <td> <img src="../../assets/41a5aeca162baef0b1fddb309669af4644603fcdfd13e676b4f5252e6b66cd46.png" alt="KCSC image"> <img src="../../assets/e4a97efb7e9166a0e96537c8bb777657cf90a2cc1588a5f9a16fb40e063691fc.png" alt="KCSC image"> <img src="../../assets/c17fd2307e5c6aa3f6bd99ab96152f1730b23ce49a271694b8d0d76e8a4d6bb6.png" alt="KCSC image"> <img src="../../assets/5011935e847e7edbe8838fada295388fc3914b22d560b22553da31ec4023413a.png" alt="KCSC image"> </td> <td colspan="5"> 회전 변위 구속    수평 이동 구속 회전 변위 자유    수평 이동 구속 회전 변위 구속    수평 이동 자유 회전 변위 자유    수평 이동 자유 </td></tr></tbody></table>

(2) 모든 기둥이 탄성 거동을 하고, 동시에 좌굴한다고 가정하면, 유효길이계수를 다음과 같이 구할 수 있다.

① 가새가 설치된 뼈대구조

<img src="../../assets/456d94cef5766a44eaf81097552f764a150ade686ffd6b85ac5386bb142877e9.gif" alt="KCSC image">  (4.3-1)

② 가새가 없는 뼈대구조

<img src="../../assets/91a6eba17b4670706b0284615687dcfb94772366aafdac11ed2f31cd24d16844.gif" alt="KCSC image">                   (4.3-2)

여기서, 아래첨자 <img src="../../assets/76633ef61840863ddad2ea0d4eecfe89d69782f1e45b66692c5193d0db0c0d47.gif" alt="KCSC image"> 및 <img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">는 각각 기둥의 양단을 표시하며, 사용된 기호의 정의는 다음과 같다.

<img src="../../assets/1f8ab1018223d8fda5c9bb42b13e2349cea877b2cdc8387dc13f642a2e729a9b.gif" alt="KCSC image">                    (4.3-3)

여기서, <img src="../../assets/4b1e1d0088d68200afc6765c17ecd9729d9cdda7209d8efa8b1100734ebf5de6.gif" alt="KCSC image"> : 휨이 발생하는 면내의 기둥 한쪽단에 강하게 결속된 부재의 물성치 합

<img src="../../assets/8c15781563624fa0a9db7a0c06b426bb35471d2d3d1a329fa35a9629adff3375.gif" alt="KCSC image"> : 기둥의 단면2차모멘트(mm4)

<img src="../../assets/64132ffe8a0375e9cd4f3e68522b5f6d47d04b5602efde29c57d7bf6dc2d0458.gif" alt="KCSC image"> : 기둥의 비지지길이(mm4)

<img src="../../assets/e2c0bed5608ca1cb28d3accdf50b879b4699b14b18df8e4c5a3324f87f22d575.gif" alt="KCSC image"> : 들보 혹은 다른 구속 부재의 단면2차모멘트(mm4)

<img src="../../assets/aa0d6269e560e62284aeb384f5f3132c60686d3ede3ca5a8e7834b067745ad9a.gif" alt="KCSC image"> : 들보 혹은 다른 구속 부재의 지지점 간의 거리 (mm)

<img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image"> : 기둥의 유효길이계수

(3) 식 (4.3-1)과 식 (4.3-2)에 대응하는 그림 4.3-1과 식  (4.3-2)는 <img src="../../assets/ac37ce6c9664f8e3742ac92ae98dcdefc924002e1e3993f2be77a1062706fc45.gif" alt="KCSC image">, <img src="../../assets/24430a69f7e5b65a1fa405d7b706c59b596157e5c6cf06f800c10b18f59cb660.gif" alt="KCSC image"> 그리고 <img src="../../assets/5ee27da84ffa79741b9b62d0ffac63b5e3473e271c124c7ae10d8c0f363e9038.gif" alt="KCSC image">의 관계를 나타내는 차트이며, 이 차트를 사용하여 <img src="../../assets/ac37ce6c9664f8e3742ac92ae98dcdefc924002e1e3993f2be77a1062706fc45.gif" alt="KCSC image">의 값을 직접 구할 수 있다.

(4) 식 (4.3-1)와 식 (4.3-2) 및 그림 4.3-1과 그림 4.3-2에 주어진 차트는 모두 이상화된 지지조건으로 유도된 것이다. 실제의 조건이 위에서 설명한 이상화된 조건과 현저하게 다를 경우, 그림 4.3-1과 그림 4.3-2의 차트를 사용하면 실제 상황과 맞지 않는 비현실적인 설계가 될 수 있다.

(5) 다음 사항들을 그림 4.3-1, 그림 4.3-2와 함께 고려할 수 있다.

① 기둥 지점이 기초나 지반에 의해 지지되고 있으나 완전히 강하게 결속되어 있지 않을 때, <img src="../../assets/a43ddfc530ca63f0a7ce72bdb94b15916a5ce393d7e38c4826947856220409c1.gif" alt="KCSC image">값은 이론적으로 무한히 큰 값을 가진다. 그러나 실제로 마찰없는 활절로 설계된 경우를 제외하고는 실제 설계에서는 <img src="../../assets/a43ddfc530ca63f0a7ce72bdb94b15916a5ce393d7e38c4826947856220409c1.gif" alt="KCSC image">값을 10으로 간주할 수 있다. 만약 기둥의 끝이 적절히 설계된 기초에 완전히 강하게 결속되었다면 <img src="../../assets/a43ddfc530ca63f0a7ce72bdb94b15916a5ce393d7e38c4826947856220409c1.gif" alt="KCSC image">값을 1로 간주할 수 있으며, 해석에 의해 검증된다면 이보다 더 작은 값을 사용할 수 있다.

<img src="../../assets/f85637e11fc001084e1cb271089afc0aaabb89dab56b2a8ac6bf041e96ca1f2f.gif" alt="KCSC image">

그림 4.3-1 가새가 설치된 뼈대의 유효길이계수를 계산하기 위한 차트

<img src="../../assets/654af89d1f9477fe5e4edbd010ab2ab2e4a027d40cc256d7b63cec16bf015e92.gif" alt="KCSC image">

그림 4.3-2 가새가 없는 뼈대의 유효길이계수를 계산하기 위한 차트

②  그림 4.3-1 및 4.3-2를 이용하여 <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image">를 계산할 경우, 모든 절점들은 강하게 결속되어 있다는 가정을 전제로 한다. 만약 거더의 원단(far end)에서 가정과 다른 경계조건을 갖는다면 거더길이는 표 4.3-2와 같이 수정할 필요가 있다. 즉 상대 강성비인 <img src="../../assets/a43ddfc530ca63f0a7ce72bdb94b15916a5ce393d7e38c4826947856220409c1.gif" alt="KCSC image">값 계산시, 실제 거더길이 <img src="../../assets/c0e5cec8be56dafd21b2bec7270a3a4fa7693e5ee3e2db74f7bbc9169f2ed7a2.gif" alt="KCSC image">대신에 수정 거더길이 <img src="../../assets/655e879d30037fe78d2e8042de614cd78d31829cb26c7df28c2cbeb1a616d676.gif" alt="KCSC image">을 적용하여야 한다.

<table><caption>표 4.3-2 거더의 수정길이 <img src="../../assets/d7da37229030a7c3ba649d6421fd934bf121eb72bd37cc0c46d6fed27e04b46a.gif" alt="KCSC image"></caption><tbody><tr> <td> 원단의 경계조건 </td> <td> 브레이싱이 설치된 뼈대구조 </td> <td> 브레이싱이 없는 뼈대구조 </td></tr><tr> <td> 고정단 </td> <td> <img src="../../assets/c1e54faa3334c01527a130542c363dc524cdaf8b4573799a87ae46ff8bf402e8.gif" alt="KCSC image"> </td> <td> 1.5<img src="../../assets/812fb31fca69f09f101f11325d042ff7a4f76e3ffc72efb97c0f694e187331e4.gif" alt="KCSC image"> </td></tr><tr> <td> 힌지단 </td> <td> <img src="../../assets/f3390edeb1c4522018d29281266799a888135ab529e2f042968a27bc91c9385e.gif" alt="KCSC image"> </td> <td> 2.0<img src="../../assets/812fb31fca69f09f101f11325d042ff7a4f76e3ffc72efb97c0f694e187331e4.gif" alt="KCSC image"> </td></tr></tbody></table>

③ 기초와 일체로 시공된 기둥의 유효길이계수 계산 시에는 기초의 고정성(fixity)을 적절히 평가하여야 한다. 일반적으로 다음과 같은 값을 사용할 수 있다.

조건                                                <img src="../../assets/d433e22adc8b2c2ae02ab572e616fd5fe8e36e5e7a8085d5ee6570ebe61f9f5b.gif" alt="KCSC image">

암반에 정착된 기초                               1.5

암반에 정착되지 않은 기초                         3.0

토사에 지지된 기초                               5.0

선단 지지 무리 말뚝위에 설치된 기초              1.0

④  대각 가새나 그 외의 적절한 방법으로 횡방향 안정성을 확보한 트러스 및 뼈대 구조물에서 정밀 해석을 하지 않을 경우, 압축부재의 가새 평면에서 유효길이계수 <img src="../../assets/ac37ce6c9664f8e3742ac92ae98dcdefc924002e1e3993f2be77a1062706fc45.gif" alt="KCSC image">는 다음과 같다.

가. 양단을 볼트 연결 또는 용접한 경우: <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image"> = 0.75

나. 양단을 핀연결한 경우: <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image"> = 0.875

⑤ 비렌딜(vierendeel) 트러스는 가새가 없는 뼈대 구조물로 간주한다.

보다 정확한 유효길이계수가 요구되는 경우에는 시스템 탄성좌굴해석을 이용한 다음의 계산법을 적용할 수 있다.

가. 계수하중에 대한 선형탄성해석으로부터 각 부재의 축력 <img src="../../assets/f1b04ca5334705ad93b9e959934ec2f9de0bb0c367a2a511e3e3f900c243fecc.gif" alt="KCSC image">를 계산한다.

나. 탄성강도행렬과 축력에 대한 기하학적 강도행렬을 이용하여 좌굴고유치 <img src="../../assets/420455e5fb8c13336f2817095782a431a19f99e53402ffc64b29e665247667f5.gif" alt="KCSC image">를 계산한다.

다. 개별부재의 유효길이계수를 다음 식으로 계산한다.

<img src="../../assets/ec8721dd978ce0ad20595f1c52b6471ff2aab697e03fbbd7fa35098628ed5004.gif" alt="KCSC image">                      (4.3-4)

여기서,  <img src="../../assets/53be013c2030a36c0b5b78c358ee3558de0a37184c75700a6d514dc44405d7bf.gif" alt="KCSC image">  : 개별부재의 축방향력

<img src="../../assets/5fa5de049bcd1bc88def75dce7279126af1658b8a5800701bb2579eb202130d6.gif" alt="KCSC image"> : 개별부재의 탄성 휨강성

<img src="../../assets/c880c5347429364ec24254485f56ac0dcc27a0101c6c5314d1905046ec81e7f4.gif" alt="KCSC image"> : 개별부재의 유효길이

### 4.4 1차 해석법

#### 4.4.1 제한조건

1차해석법은 다음과 같은 제한조건을 가진다.

(1) 중력하중을 주로 수직 기둥, 벽 또는 골조를 통해 지지하는 구조물

(2) 모든 층에서 최대 1차 횡변위에 대한 최대 2차 횡변위의 비율이 1.5 이하

(3) 휨강성이 구조물의 횡적안정에 기여하는 것으로 평가되는 모든 부재의 소요압축강도는 다음과 같은 제한조건은 만족하여야 한다.

<img src="../../assets/195230d2f8167c6b22088cbddcd3a0ad510702e5f0edcb5569cd764389f0a607.gif" alt="KCSC image">                         (4.4-1)

여기서, <img src="../../assets/d729429775fc5822897e9c1401c159ac9a4d2006844a551b8432c1776f753ef3.gif" alt="KCSC image"> : 하중조합으로 구해진 소요축강도 (N)

<img src="../../assets/782fd3fdf0085217cc4c58c433b1e0dd459d4c4d3a97ec615a741f873db1a18e.gif" alt="KCSC image"> : 축항복강도(<img src="../../assets/fab76788c8f64b48c3073f82b02748439f89ab4d6a89fc89556bf006dd2a091c.gif" alt="KCSC image">)(N)

#### 4.4.2 소요강도

(1) 부재의 소요강도는 다음의 추가 요구조건 ①, ②를 이용하여 1차해석으로 계산하여야 한다.

① 모든 하중조합은 각 층에서 다른 하중들과 함께 조합되는 추가적인 횡하중 <img src="../../assets/af8bed42c6af3eabea16f768f666bbe58c8b109f1efeb4000df6697986e04356.gif" alt="KCSC image">를 포함하여야 한다.

<img src="../../assets/3b604484c9b97f779ca14dd0d004f1f3b21b48ab10623f0a29a8e598f8ef3399.gif" alt="KCSC image">                (4.4-2)

여기서, <img src="../../assets/b3d7fca1e7c7cd23112cc64f032ebdf84571c736ad3f90e5d9cea1b5a2588350.gif" alt="KCSC image"> : 하중조합에 의해 <img src="../../assets/d0e08624e8ef73e8e031c45d3648210d7b8ea5bf33ccfa667f0eeb29bb411f58.gif" alt="KCSC image">층에 적용되는 중력하중 (<img src="../../assets/ce3563f5867150e14fd12b021343574d79996bb14af1ff54914df9f5f645ee1f.gif" alt="KCSC image">)

<img src="../../assets/4027f24eadd0ed0008f40a6ac1013fb249601202263bc764ac01fca4e2596fc7.gif" alt="KCSC image"> : 구조물의 모든 층에 대한 최대 <img src="../../assets/a96316ff28cb28e47d55316e5c11a7cddca7efd7f27cba67c908d05645a2e090.gif" alt="KCSC image">에 대한 <img src="../../assets/4561179c206a7f40a1cf45a572c485a88f10edbc9b45db7fff0b0c2e9b0a2dbb.gif" alt="KCSC image">의 비

<img src="../../assets/4561179c206a7f40a1cf45a572c485a88f10edbc9b45db7fff0b0c2e9b0a2dbb.gif" alt="KCSC image"> : 하중조합으로 구해진 1차층간변위(단, <img src="../../assets/4561179c206a7f40a1cf45a572c485a88f10edbc9b45db7fff0b0c2e9b0a2dbb.gif" alt="KCSC image">값은 구조물의 평면상에서 변하는 경우 중            력하중에 비례하는 평균변위로 하거나 최대변위로 한다) (mm)

<img src="../../assets/a96316ff28cb28e47d55316e5c11a7cddca7efd7f27cba67c908d05645a2e090.gif" alt="KCSC image"> : 층고(mm)

임의의 층에서 가상하중은 중력하중과 같은 방식으로 그 층에 분포하여야 한다. 추가 가상하중은 가장 큰 불안정화 효과를 주는 방향으로 적용하여야 한다.

② 횡방향으로 구속된 보-기둥모멘트의 증폭은 전체부재의 모멘트에 4.5.2.1에 규정한 증폭계수 <img src="../../assets/5f21a4df19b7a357f2ea32939021056ef16a5b3e5290fff1c9cdde755650350a.gif" alt="KCSC image">을 적용하여 고려하여야 한다.

(2) 해석은 휨, 전단, 축부재의 변위와 이 외의 구조물의 변위에 기여하는 모든 변위를 고려하여야 한다.

#### 4.4.3 설계강도

(1) 부재와 연결재의 설계강도는 KDS 14 31 10(4)와 KDS 14 31 25(4)의 규정에 따라 계산하여야 한다. 모든 부재의 유효길이계수 <img src="../../assets/ac37ce6c9664f8e3742ac92ae98dcdefc924002e1e3993f2be77a1062706fc45.gif" alt="KCSC image">는 1의 값을 사용하여야 한다. 개별부재의 비지지길이를 결정하는 가새는 가새절점에서의 부재이동을 제어할 수 있도록 충분한 강성과 강도를 가져야 한다.

### 4.5 근사2차해석

(1) 이 절은 엄격한 2차해석을 대체하기 위해 1차해석으로부터 얻어진 소요강도를 증폭하여 구조물에 대한 2차효과를 계산하는 근사2차해석의 제한조건과 계산과정을 규정한다.

#### 4.5.1 제한조건

(1) 이 방법은 주로 수직 기둥, 벽 또는 골조가 중력하중을 지지하는 구조물로 한정한다.

#### 4.5.2 근사2차해석 계산과정

(1) 모든 부재의 소요 2차휨강도 <img src="../../assets/6816f4ea098feb04611a3beadee4a773e554cf1d3bfb477c6f9ce94c6f8dbed7.gif" alt="KCSC image">와 소요 2차축강도 <img src="../../assets/95bcc2ce3093d281b9e1a82b9532698d0f8229c69c495a55bbbaf92c60d4c84a.gif" alt="KCSC image">는 다음과 같이 계산한다.

<img src="../../assets/3b642425013870b74ba320f0d5395cd0621908e8b92b84f9fd534f9c8d25a9e3.gif" alt="KCSC image">                     (4.5-1)

<img src="../../assets/5481d0f495cfba7f166c133d5937ce3b1a07d751ddf605970171a679a1338624.gif" alt="KCSC image">                      (4.5-2)

여기서, <img src="../../assets/b1d25f34bafa16e111d95b0902b19cb5a1bfbb89d14e457f6b74de008c7049f6.gif" alt="KCSC image"> : 압축과 휨을 받는 부재와 각 부재의 휨방향에 대한 <img src="../../assets/076500380d1aa4053aeb1f283477e862f5b0db2c0bf31a62a2763710cf9c57ca.gif" alt="KCSC image"> 효과를 설명하기 위한 증폭계수(단, 압축을 받지 않는 부재에 대한 <img src="../../assets/b1d25f34bafa16e111d95b0902b19cb5a1bfbb89d14e457f6b74de008c7049f6.gif" alt="KCSC image">은 1이다)

<img src="../../assets/d5e39decf3527499283f59fe0f1c53b08ec1a325792abf298a78353614e2111c.gif" alt="KCSC image"> : 구조물의 각 층의 층횡변위의 방향에 대한 <img src="../../assets/2693a85e6fd504b9e0a379fd7c87513867e3332b6a69525cfc7f9c7157ccce47.gif" alt="KCSC image"> 효과를 설명하기 위한 증폭계수

<img src="../../assets/41cc0a13c22f2d102815cabbc63ca802eac4497f60632a885bf4bf2830ff2853.gif" alt="KCSC image"> : 골조의 횡변위가 발생할 때의 하중조합으로 구해진 1차모멘트(N·mm)

<img src="../../assets/22afad9da4e9e3073fb90a64ab28edd15707fea62fc28d4fda771ca4f78ec057.gif" alt="KCSC image">: 골조의 횡변위가 발생하지 않을 때의 하중조합으로 구해진 1차모멘트(N·mm)

<img src="../../assets/6971149f92c87615de9769b70c8c3df29ab3f7d1d2cb27e7fef7bf27aa8ad961.gif" alt="KCSC image"> : 하중조합으로 구해진 소요 2차휨강도(N·mm)

<img src="../../assets/ec7a9c2a8ff7b5f082949dc12fa478c7d4d6183c842c12ec863d08df1dc31a00.gif" alt="KCSC image"> : 골조의 횡변위가 발생할 때의 하중조합으로 구해진 1차축강도(<img src="../../assets/109b50e2c255027abfb89e5da8d01e4c873dbeace6cbc24075dfdcac8fb303bf.gif" alt="KCSC image">)

<img src="../../assets/59ee7beecbe200378ebee658cf6dd244654f5cf63bfa1e845514790778a2e36d.gif" alt="KCSC image"> : 골조의 횡변위가 발생하지 않을 때의 하중으로 구해진 1차축강도(<img src="../../assets/109b50e2c255027abfb89e5da8d01e4c873dbeace6cbc24075dfdcac8fb303bf.gif" alt="KCSC image">)

<img src="../../assets/8769058cd1eb2d2f63f1acc53c28fe58b9d3163e6dd2810e601ec3bfe785e4fd.gif" alt="KCSC image"> : 하중조합으로 구해진 소요 2차축강도(<img src="../../assets/109b50e2c255027abfb89e5da8d01e4c873dbeace6cbc24075dfdcac8fb303bf.gif" alt="KCSC image">)

##### 4.5.2.1 <img src="../../assets/54f540ca34c63d2f6dfac18d710cc20f0b23bc5990e45af211a5b7dc1eb626e6.gif" alt="KCSC image">효과에 대한 증폭계수 <img src="../../assets/5f21a4df19b7a357f2ea32939021056ef16a5b3e5290fff1c9cdde755650350a.gif" alt="KCSC image">

(1) 압축을 받는 부재와 각 부재의 휨방향에 대한 증폭계수 <img src="../../assets/5f21a4df19b7a357f2ea32939021056ef16a5b3e5290fff1c9cdde755650350a.gif" alt="KCSC image">은 다음과 같이 계산한다.

<img src="../../assets/8bf5c4da76187e5748d84021539c8ebb309f6248ba9d9da46efc5b94484cba67.gif" alt="KCSC image">                    (4.5-3)

여기서,

<img src="../../assets/c76f25b3cda14c8f2b07c074287f8e2547f95c625806fc6d6234776ce4d8b18f.gif" alt="KCSC image"> : 골조의 횡변위가 발생하지 않는 것으로 가정할 때의 계수(단, 다음과 같이 계산한다)

① 휨 평면상의 지지점 사이에 횡하중이 작용하지 않는 보-기둥

<img src="../../assets/ce903be353e8f738a4aab0f6d765c5d8302a66e3e8759a436342aa0831a8923e.gif" alt="KCSC image">                   (4.5-4)

위 식에서 1차해석에서 계산된 <img src="../../assets/91a1ced159c5d26035c3c568ca1ea0ed7b3b6e8a57c56942e2e7039cadbe14f6.gif" alt="KCSC image">과 <img src="../../assets/5c612d55e2e40802b4f17699af951f87726aea6f8131f70e70d979273731f611.gif" alt="KCSC image">는 1차해석에서 계산되며, 휨평면 상에서 비지지된 부분의 양끝에서 발생하는 모멘트로서 각각 절댓값이 작은 것과 큰 것이다. <img src="../../assets/2277e676aaefc03157b9abf0eb484123026b1b15455ca02dca61399646a15997.gif" alt="KCSC image">는 부재의 휨이 복곡률이면 양(<img src="../../assets/ed3a5bb543a0b64739b685b95991e2fd3b3f8c9bda80e272be5aa63eb9521eb0.gif" alt="KCSC image">)의 값이며, 부재의 휨이 단곡률이면 음(<img src="../../assets/e04fea3a8bba9a5cc5436933ec696bee5596befd66f1a65e6553e381f71a4ce5.gif" alt="KCSC image">)의 값을 갖는다.

② 지지점 사이에 횡하중이 작용하는 보-기둥부재의 <img src="../../assets/888bc4e8f36aeb198930c1d146899ff42d740ad19326205cfa30a91438f9d174.gif" alt="KCSC image">은 해석에 의해 계산하거나 모든 경우에 있어 보수적으로 1.0으로 할 수 있다.

<img src="../../assets/c76f9c9ab0bbe36ac33d9d3d2bf18be86673ee29523b96d56371f5a1c5567f06.gif" alt="KCSC image"> : 휨평면 상에서 횡방향으로 단부가 구속된 부재의 탄성좌굴강도

<img src="../../assets/0c1bf9bcb1815e51a6b99be70e282ab100cd7a1d59185a399dfe671aa3cb501f.gif" alt="KCSC image">                        (4.5-5)

여기서, <img src="../../assets/009447cacacdeff65400f56e4dea687753af41e61e7ec292257f689f1c5456cc.gif" alt="KCSC image">: 해석에서 사용되는 휨강성(직접해석법 : <img src="../../assets/8707a3983f8f062357e1b78fbd9712ba49e61218f4fa599d1a70b7652161d4c1.gif" alt="KCSC image">, 유효길이법과 1차해석법 : <img src="../../assets/fe5fbbf14f86d783d3a8c3667f6f4359b9b8511ba00ab5cbd0f879b689e323ed.gif" alt="KCSC image">)

<img src="../../assets/223670ce68b637f172bc43f788a855b26a4c1412fff961b8f0ef3d438ff91f1f.gif" alt="KCSC image">  : 휨평면에 대한 단면2차모멘트(mm4)

<img src="../../assets/1faad62f0dd01dccfc58ea0475835c58737a8a1438e19a219479fda88194754a.gif" alt="KCSC image"> : 층고(mm)

<img src="../../assets/6e963dc977add25de7ea58fd542a75243159eb86ff8c2e1300366a4419346fee.gif" alt="KCSC image"> : 횡방향으로 구속된 골조에 대해 계산한 휨평면에 대한 유효길이계수

식 (4.5-5)의 <img src="../../assets/8769058cd1eb2d2f63f1acc53c28fe58b9d3163e6dd2810e601ec3bfe785e4fd.gif" alt="KCSC image">은 1차해석에 의한 <img src="../../assets/b13e60c2ce9041695e68409ade1998b62bccde1c752f8b2e3b43f261ee6c897b.gif" alt="KCSC image">으로 적용될 수 있다.

<table><caption>표 4.5-1 증폭계수 <img src="../../assets/8540277cf3f3eee5da23fa46f417a1970c518ec7e9fe4f6e97bfab65851e5d7f.gif" alt="KCSC image">와 <img src="../../assets/74003b1b4a141789632fe2c0010ea562606133aeb534cf3b173655f17f7c8860.gif" alt="KCSC image"></caption><tbody><tr> <td> 단부조건 및 하중상태 </td> <td> <img src="../../assets/8540277cf3f3eee5da23fa46f417a1970c518ec7e9fe4f6e97bfab65851e5d7f.gif" alt="KCSC image"> </td> <td> <img src="../../assets/74003b1b4a141789632fe2c0010ea562606133aeb534cf3b173655f17f7c8860.gif" alt="KCSC image"> </td></tr><tr> <td>  <img src="../../assets/e03c3494fdfe31bb85887ca56b662abe648bda59ce08b6d5c4a9ff12c60c336e.gif" alt="KCSC image"> </td> <td> <img src="../../assets/080e661b2676891f04cd831373a35e95f52e277406fa93dbbb2a420d36077d54.gif" alt="KCSC image"> </td> <td> <img src="../../assets/e37e04629aa8cdcf5b26b1f10d2d3f81b92f21f22e1a41c2be461eef79431e2b.gif" alt="KCSC image"> </td></tr><tr> <td> <img src="../../assets/26789a8aa7bd192928ff4bd1faae8ec6b988f1116f795b0cfc2bab90e09a448b.png" alt="KCSC image"> </td> <td> <img src="../../assets/231dddc1f7e4f99ca1a77633ae19c15ee5922760c8b15c02cf8051fc84bfdee8.gif" alt="KCSC image"> </td> <td> <img src="../../assets/04fbe603b7fc826b96adee932fbd0377b496a0c1e84c6f348605291a07e719a3.gif" alt="KCSC image"> </td></tr><tr> <td> <img src="../../assets/144f3ba07be92842a288a655a3a18989b32a826732846059db465b6cad6b66e5.png" alt="KCSC image"> </td> <td> <img src="../../assets/231dddc1f7e4f99ca1a77633ae19c15ee5922760c8b15c02cf8051fc84bfdee8.gif" alt="KCSC image"> </td> <td> <img src="../../assets/04fbe603b7fc826b96adee932fbd0377b496a0c1e84c6f348605291a07e719a3.gif" alt="KCSC image"> </td></tr><tr> <td> <img src="../../assets/882bda928318f72c5e11c09e83b827799c4bee55b4c41c49c168e3c016ea04c9.png" alt="KCSC image"> </td> <td> <img src="../../assets/9096e212318b460153346bfb487d99faca6d39520c6f484f547545ae613a2e4a.gif" alt="KCSC image"> </td> <td> <img src="../../assets/c43cf39848495de05e63dac280d5ac1a4a4ee6b56b42d0d0647ca22f340fe495.gif" alt="KCSC image"> </td></tr><tr> <td> <img src="../../assets/ec075e2f2f10fb27756df682cd54479b43788a467826c0e5f19764fe89dafddc.gif" alt="KCSC image"> </td> <td> <img src="../../assets/236f5ef8d52dba0ebf5d387c337463229f80280ea5f47be341a3187165b45d4d.gif" alt="KCSC image"> </td> <td> <img src="../../assets/c8da360412a42606f531d38a78bbbb0bc13648f50fce1d4398d339730348c604.gif" alt="KCSC image"> </td></tr><tr> <td> <img src="../../assets/dbbb6b28e61e28106575cdee567363828231252deb96430f8560d700b33dc15f.png" alt="KCSC image"> </td> <td> <img src="../../assets/9096e212318b460153346bfb487d99faca6d39520c6f484f547545ae613a2e4a.gif" alt="KCSC image"> </td> <td> <img src="../../assets/c43cf39848495de05e63dac280d5ac1a4a4ee6b56b42d0d0647ca22f340fe495.gif" alt="KCSC image"> </td></tr></tbody></table>

##### 4.5.2.2 <img src="../../assets/5fe6546fa625c8af50529e98bf81bad554ff70be43c5369d87bf6451d5431c90.gif" alt="KCSC image">에 대한 증폭계수 <img src="../../assets/b0e0eca7566a7d0abc64dd0ce668759082958d298e22818027b0b8203631a732.gif" alt="KCSC image">

(1) 각 층에 대한 증폭계수 <img src="../../assets/0e6533caa636cc9af9ad249a8f8898aa3c80b4632ab629a507582d67a34a2119.gif" alt="KCSC image">는 다음과 같이 계산한다.

<img src="../../assets/f256dce9d364ccd6ec0f8021446acdb5a689fea6ac41c4580142647e1a22a629.gif" alt="KCSC image">                    (4.5-6)

여기서, <img src="../../assets/1ce3b0f7d7f926f1e1ced48c5e56e098fc5600de1553f46fc62ceb14b9df7fcf.gif" alt="KCSC image"> : 층에 의해 지지되는 전체 수직하중(단, 이 하중은 횡하중 저항시스템이 아닌 기둥에 작용하는 하중도 포함한 하중조합이다) (N)

<img src="../../assets/0715dbd01c8788010df25305a7fa24ed7e0ebae0f4294f11f731e2f53aa1acdb.gif" alt="KCSC image"> : 고려하는 변위의 방향으로의 층에 대한 탄성좌굴강도(단, 횡변위 좌굴해석에 의해 계산하거나 다음과 같이 계산한다) (N)

<img src="../../assets/4b706e1900ca280eca79cfd9a6e98317b92ea972f72a177a4a35a4fe49283df6.gif" alt="KCSC image">                   (4.5-7)

여기서, <img src="../../assets/56c53b6107ecbd2d691f28c1f31995a215718b4409ff4b5a203b11dfdf064a66.gif" alt="KCSC image">

<img src="../../assets/1faad62f0dd01dccfc58ea0475835c58737a8a1438e19a219479fda88194754a.gif" alt="KCSC image"> : 층고 (mm)

<img src="../../assets/56e8475460c4ebe8a2e3786e5fe78f4299929015848a08a84ab4e1f4236b9b9c.gif" alt="KCSC image"> : 고려되는 변위의 방향으로의 모멘트골조가 있는 층에서 기둥에 작용하는 전체 수직하중(단, 가새골조시스템에 대해서는 영(0)이다.) (N)

<img src="../../assets/4105b4214d5c2aa87a574486515187b4f9b05050f69b0e114ce39019dfd30d79.gif" alt="KCSC image">  : 횡하중에 의한 1차 층간변위 (mm) (단, 해석에서 사용하기 위해 요구되는 강성을 이용하여 계산한다(직접해석법을 사용할 때 4.2.1.3에서 규정한 감소된 강성을 사용). 구조물의 평면상에서 <img src="../../assets/4105b4214d5c2aa87a574486515187b4f9b05050f69b0e114ce39019dfd30d79.gif" alt="KCSC image">가 변하는 경우에는 중력하중에 비례하는 평균변위로 하거나 최대변위로 한다)

<img src="../../assets/f5a2fbca94af8941c0be7010d8f79d01cac56d2d1eb7b7b15e2e268e29de4d73.gif" alt="KCSC image"> : <img src="../../assets/4105b4214d5c2aa87a574486515187b4f9b05050f69b0e114ce39019dfd30d79.gif" alt="KCSC image">를 계산하기 위해 사용된 횡하중에 의하여 고려되는 변위의 방향으로 발생하는 층전단력 (N)

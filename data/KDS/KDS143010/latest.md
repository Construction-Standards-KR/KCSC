---
code: "KDS 14 30 10"
source_id: 5292
revision_date: "2024-05-03"
effective_date: "2024-05-03"
source_url: "https://www.kcsc.re.kr/standardCode/viewer/KDS%2014%2030%2010:2024-05-03"
name: "강구조 부재 설계기준(허용응력설계법)"
captured_blocks_sha256: "3fcc36671417e17a703a11f9082f83b59011b8634325d5710597eeed273d9f7a"
---

# KDS 14 30 10 강구조 부재 설계기준(허용응력설계법)

## 1. 일반사항

### 1.1 목적

(1) 이 기준은 허용응력설계법에 따른 강구조 부재의 설계방법과 최소한의 요구조건을 규정한다.

### 1.2 적용 범위

(1) 이 기준의 규정은 인장부재, 압축부재, 휨부재, 조합력을 받는 부재, 합성부재의 설계에 적용하여야 한다.

### 1.3 참고 기준

(1) KDS 14 30 05 (1.3) 에 따른다.

### 1.4 용어의 정의

(1) KDS 14 30 05 (1.4) 에 따른다.

### 1.5 기호의 정의

(1) KDS 14 30 05 (1.5) 에 따른다.

## 2. 조사 및 계획

내용 없음

## 3. 재료

(1) KDS 14 30 05 (3)에 따른다.

## 4. 설계

### 4.1 설계 요구사항

#### 4.1.1 일반규정

(1) 4는 부재 전반에 관련된 설계 요구사항을 다룬다.

#### 4.1.2 총단면적

(1) 부재의 총단면적 <img src="../../assets/1435da75f54115b003a103e7292d5f2e3d036791fa9988c182b771119d7e5781.gif" alt="KCSC image">는 부재축에 직각방향인 각 요소의 전체폭과 두께를 곱한 값들의 합이다.

#### 4.1.3 순단면적

(1) 부재의 순단면적 <img src="../../assets/e4e0bf23c6a4c5178b11c770797498db971943aae6875bc8608ad949233f7271.gif" alt="KCSC image">은 각 요소의 순폭과 두께를 곱한 값들의 합이다. 중심인장을 받는 파스너 접합부재의 순단면적은 파스너 구멍의 영향을 고려하여 구한다.

① 정열 배치인 경우

<img src="../../assets/9c7acde392e82fd2878f406b3659223e176ff824e0bf460227965cf48e862565.gif" alt="KCSC image">                        (4.1-1)

여기서, <img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image"> : 인장력에 의한 파단선상에 있는 구멍의 수

<img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image"> : 파스너 구멍의 직경 (mm)

<img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image"> : 부재의 두께 (mm)

② 엇모배치인 경우

<img src="../../assets/7f26dbac48b17c6454a0dbf04aa0d5a41f778ab12c6b8b77515256cba14fa896.gif" alt="KCSC image">                 (4.1-2)

여기서, <img src="../../assets/03cdd80706f4bf3dd82e1082bd240b77967533c3abe5f2ea243f53d127b055df.gif" alt="KCSC image"> : 2개의 연속된 구멍의 종방향 중심간격 (피치) (mm)

<img src="../../assets/c261a246de6ccc883e6cefd9484471ec1d954bdfdf63d9454a40ecfaada60c96.gif" alt="KCSC image"> : 파스너 게이지선 사이의 횡방향 중심간격 (게이지) (mm)

#### 4.1.4 유효순단면적

(1) 하중이 연결재로부터 각 단면에 직접적으로 전달될 때 유효순단면적 <img src="../../assets/934e589c263bf9be208d1627af134fd9f72f3cff82d3ff7f58b748b59ab941c7.gif" alt="KCSC image">는 순단면적 <img src="../../assets/e4e0bf23c6a4c5178b11c770797498db971943aae6875bc8608ad949233f7271.gif" alt="KCSC image">과 같다.

(2) 파스너접합인 경우

<img src="../../assets/57df37cbbe3096e57026992e6bfc9726a21d47175360b0ed1896d5d83da9c97d.gif" alt="KCSC image">                         (4.1-3)

여기서, <img src="../../assets/35fd1633cf0a507323d21fe1ad3cf784692a629d4d3c13e06166ce52ff275576.gif" alt="KCSC image"> : 부재의 순단면적 (mm2)

<img src="../../assets/e52bc4ab03a3de409d57a66fe437557bef89f00226b5a741457cb2b2407fd345.gif" alt="KCSC image"> :감소계수

<img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image"> 값은 다음과 같다. 다만, 실험이나 다른 합리적인 방법에 의해 정할 수 있다.

① 플랜지의 폭이 높이의 ⅔이상 되는 I형강, H형강, 그리고 이러한 형강에서 절취한 구조용 T형강의 플랜지를 접합할 때, 응력 방향으로 매 열당 3개 이상의 파스너가 있는 부재

<img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image"> = 0.90

② 상기 ①의 조건에 맞지 않는 I형강, H형강, 그리고 이러한 형강에서 절취한 구조용 T형강, 조립단면을 포함한 모든 형강으로서, 응력 방향으로 매 열당 3개 이상의 파스너가 있는 부재

<img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image"> = 0.85

③ 응력의 방향으로 매 열당 2개의 파스너만 있는 모든 부재

<img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image"> = 0.75

(3) 용접접합인 경우

<img src="../../assets/99f5f3f1b57e7a8dd88fa67d82c06eb380679af4b5af20533188d00ae64a1d0a.gif" alt="KCSC image">                         (4.1-4)

여기서 <img src="../../assets/1435da75f54115b003a103e7292d5f2e3d036791fa9988c182b771119d7e5781.gif" alt="KCSC image"> : 부재의 총단면적 (mm2)

<img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image"> 값은 다음과 같다. 다만, 실험이나 다른 합리적인 방법에 의해 정할 수 있다.

① <img src="../../assets/aeaf83f30db99aef89559d630de3b95aecb357f4764c0eb2d8774c824925951a.gif" alt="KCSC image"> 인 경우                  <img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image"> = 1.00

② <img src="../../assets/d4c181a8ffc397da9c8156f8a809fd17296cfd42deb72f48c5a9d2bf643d03bd.gif" alt="KCSC image"> 인 경우          <img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image"> = 0.87

③ <img src="../../assets/3779840fd80a3b72ed1d703c50a6aa14c61ef61c77883e88c951a12c886e0d70.gif" alt="KCSC image"> 인 경우             <img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image"> = 0.75

여기서, <img src="../../assets/7143c71b94ea4a16e3385cf596ff859cae36e50a19bbe570c065df06c191af22.gif" alt="KCSC image"> : 유효용접길이 (mm)

<img src="../../assets/9098977a2c25177475c532d59eb5e7f13c24d8659c25b340c9698aac29d06dbe.gif" alt="KCSC image"> : 플레이트 폭 (용접선 사이의 거리) (mm)

가. 하중이 플레이트의 단부에서 두 연단을 따라 종방향의 용접에 의해 플레이트에 전달될 때, 용접길이는 플레이트의 폭보다 커야 한다.

나. 하중이 I형강, H형강, 또는 이러한 형강으로부터 절단한 구조용 T형강의 전체 단면이 아닌 일부 단면에 횡방향 용접에 의하여 전달될 때, <img src="../../assets/934e589c263bf9be208d1627af134fd9f72f3cff82d3ff7f58b748b59ab941c7.gif" alt="KCSC image">는 직접 연결된 요소의 단면적으로 한다.

#### 4.1.5 안정성

(1) 전체 구조물과 각 압축부재에 대하여 안정성이 확보되어야 한다.

(2) 보, 기둥, 가새, 접합, 전단벽 등에 대한 영향을 포함하여 구조물이나 수평하중저항시스템의 각 부재 변형으로 발생하는 현저한 하중의 영향을 고려해야 한다.

#### 4.1.6 국부좌굴

##### 4.1.6.1 강재 단면의 분류

(1) 강재 단면은 조밀단면, 비조밀단면, 세장요소단면으로 구분한다.

① 조밀단면: 단면의 플랜지가 복부에 연속적으로 연결되고, 그 단면의 압축요소 폭두께비 <img src="../../assets/3ece96476102ab39a2546ab694cb8d6231fb5e4c1e62d757d58cf17b5e570385.gif" alt="KCSC image">가 표 4.1-1의 <img src="../../assets/edbedb45e8b47ad6d5221563386e2f52bb85cac3c35f39184401d27343174678.gif" alt="KCSC image">를 초과하지 않는 단면(<img src="../../assets/f7e24a5942d8fdb482519876a83282ab875678e75465e17bd2d9a8dd7dc62f64.gif" alt="KCSC image"> )

② 비조밀단면: 폭두께비 <img src="../../assets/3ece96476102ab39a2546ab694cb8d6231fb5e4c1e62d757d58cf17b5e570385.gif" alt="KCSC image">가 <img src="../../assets/5cb9a24623ca1a1eea73d4f186b862ea0226a04e730fe349d6f771633940f952.gif" alt="KCSC image">를 초과하고 <img src="../../assets/2cf5628010968682eea94eb3cd8b31ea00530246b2dceb814eb7290cbe845f3e.gif" alt="KCSC image">을 초과하지 않는 요소를 하나 이상 포함한 단면(<img src="../../assets/1a7342b86995392b20b8fd0b109e8b068a56767f94c460676357e6d468c84a35.gif" alt="KCSC image"> )

③ 세장판 단면: 폭두께비가 표 4.1-1의 을 초과하는 요소를 하나 이상 포함한 단면(<img src="../../assets/baf1b343eb7424e03763a109eeea5498880578dfd70cd22a1e563207ec656c53.gif" alt="KCSC image">)

(2) 압축력 방향과 평행한 면 중에서 한쪽 면에만 지지되어 있는 비구속요소의 폭은 다음 값으로 한다.

①  I형강, H형강, T형강의 플랜지에 대한 폭 <img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">는 전체 공칭폭의 1/2이다.

② ㄱ형강, ⊏형강, Z형강의 다리에 대한 폭 <img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">는 전체 공칭치수이다.

③  플레이트 폭 <img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">는 자유단으로부터 파스너의 첫 번째 줄 또는 용접선까지의 거리이다.

④  T형강의 스템 <img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image">는 전체 공칭 높이로 한다.

(3) 압축력 방향과 평행한 양쪽 면에 지지된 구속요소의 폭은 다음 값으로 한다.

①  압연이나 성형 단면의 복부에 대하여, <img src="../../assets/aa9bc3ddcb98be59ba7beaf5d7e708eb804b3e06c9e30ee1eeecd883dabcae23.gif" alt="KCSC image">는 각 플랜지에서 필렛이나 모서리 반경을 감한 플랜지 사이의 순간격이다. <img src="../../assets/772104329c83138d370e6fdbf96c02c1e948c441fd4d7724ac1195dc8e5b5080.gif" alt="KCSC image">는 도심에서 필렛이나 모서리 반경을 감한 압축플랜지의 내측 면까지 거리의 2배이다.

②  조립단면의 복부에 대하여 <img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">는 인접한 파스너의 열간거리 또는 용접한 경우 플랜지 사이의 순간격이며, <img src="../../assets/772104329c83138d370e6fdbf96c02c1e948c441fd4d7724ac1195dc8e5b5080.gif" alt="KCSC image">는 도심으로부터 압축플랜지에서 제일 가까운 파스너열 또는 용접한 경우 압축플랜지의 내측 면까지 거리의 2배이다.

③  조립단면에서 플랜지 또는 다이아프램 플레이트에 대하여 폭 <img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">는 파스너열 또는 용접선간의 거리이다.

④  상자형 단면의 플랜지에 대하여 폭 <img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">는 각 변의 내측 모서리 반경을 감한 복부 사이의 순간격이다. 만일 모서리 반경을 알 수 없으면 단면의 외부치수 폭에서 두께의 3배를 감한 값으로 한다.

##### 4.1.6.2 세장압축요소

(1) 세장압축요소를 갖는 휨이나 압축단면은 국부좌굴을 고려하여 설계한다.

<table><caption>표 4.1-1 압축요소의 폭두께비</caption><tbody><tr> <td rowspan="2"> 요소에 대한 설명 </td> <td rowspan="2"> 폭두 께비 </td> <td colspan="2"> 한계 폭두께비 </td></tr><tr> <td> <img src="../../assets/2b05ea5c032047bd6f887a4de87104d54d5ab42f0665d20f63b5d9bb9e397104.gif" alt="KCSC image"> </td> <td> <img src="../../assets/e79a4025c52a7f9e0b9a3d5f65972f20ff03f217c7e8d38f726b3103ef11b18c.gif" alt="KCSC image"> </td></tr><tr> <td> - 압연 H형강과 ⊏형강 휨부재1)의 플랜지 </td> <td> <img src="../../assets/5be06d9360a6d6d2b6c2250eaaff047f7075ce66e7f978383f8e867e6fef41c9.gif" alt="KCSC image"> </td> <td> <img src="../../assets/b65526f6f7cd84dff786657517ce40ab6181f80552fda738d740afd661a70218.gif" alt="KCSC image"> </td> <td> <img src="../../assets/4611ed3cb7a6a99d96f70012a798eb778dc972ab12c6ca27ef5058f1831d1ebd.gif" alt="KCSC image"> </td></tr><tr> <td> - 용접 H형강 휨부재의 플랜지 </td> <td> <img src="../../assets/5be06d9360a6d6d2b6c2250eaaff047f7075ce66e7f978383f8e867e6fef41c9.gif" alt="KCSC image"> </td> <td> <img src="../../assets/b65526f6f7cd84dff786657517ce40ab6181f80552fda738d740afd661a70218.gif" alt="KCSC image"> </td> <td> <img src="../../assets/2f1e796555665499c15875a5855af54af4ed634a9f212503f182217fefb2a69f.gif" alt="KCSC image">3) </td></tr><tr> <td> - 서로 접한 쌍ㄱ형강의 내민 다리 - 압연형강의 보 또는 기둥에서 돌출된 ㄱ형강 및 플레이트 - 플레이트거더의 보강재 </td> <td> <img src="../../assets/5be06d9360a6d6d2b6c2250eaaff047f7075ce66e7f978383f8e867e6fef41c9.gif" alt="KCSC image"> </td> <td> - </td> <td> <img src="../../assets/4611ed3cb7a6a99d96f70012a798eb778dc972ab12c6ca27ef5058f1831d1ebd.gif" alt="KCSC image"> </td></tr><tr> <td> - 큰보, 조립기둥 또는 기타 압축부재에서 돌출된 ㄱ형강 또는 플레이트 - 플레이트거더의 압축 플랜지 </td> <td> <img src="../../assets/5be06d9360a6d6d2b6c2250eaaff047f7075ce66e7f978383f8e867e6fef41c9.gif" alt="KCSC image"> </td> <td> - </td> <td> <img src="../../assets/b68074e30c8108d164c16032dbccc6a65b65f8d716edaa0405befe2237088b3d.gif" alt="KCSC image"> </td></tr><tr> <td> - T 형강의 스템 </td> <td> <img src="../../assets/aa6b42ea60a0b9489880685ab20a4ea4e5460b6db1158d05e98516d53f662ecd.gif" alt="KCSC image"> </td> <td> - </td> <td> <img src="../../assets/4eef4ae1fb2a71f2fa55a9c402b135d6b7256f6b46f9f1de298f3dd0cf1e59a3.gif" alt="KCSC image"> </td></tr><tr> <td> - 단일 ㄱ형강의 다리, 서로 접하지 않는 쌍 ㄱ형강의 다리 또는 십자단면의 부재와 같이 한쪽 면으로만 단순지지된 비구속 요소 </td> <td> <img src="../../assets/5be06d9360a6d6d2b6c2250eaaff047f7075ce66e7f978383f8e867e6fef41c9.gif" alt="KCSC image"> </td> <td> - </td> <td> <img src="../../assets/3288142d275a84faf3ba852a43e14ee2fddeb436f584c5b68c67913218e546cd.gif" alt="KCSC image"> </td></tr><tr> <td> - 휨 또는 압축을 받고 단면의 두께가 일정한 각형강관의 플랜지 - 파스너열 또는 용접선 사이에 있는 플랜지 덧판과 다이아프램 플레이트 </td> <td> <img src="../../assets/5be06d9360a6d6d2b6c2250eaaff047f7075ce66e7f978383f8e867e6fef41c9.gif" alt="KCSC image"> </td> <td> <img src="../../assets/c8372e080d753ee716d34639748c44e8407ca145bb70d179dd5f9947eeb987b0.gif" alt="KCSC image"> </td> <td> <img src="../../assets/f3e605d18d283aa9395bf863bf336a69ec5c1bc9845514130d4e46498fd68b41.gif" alt="KCSC image"> </td></tr><tr> <td> - 연속적인 개구부가 있는 유공 덧판의 비지지폭2) </td> <td> <img src="../../assets/5be06d9360a6d6d2b6c2250eaaff047f7075ce66e7f978383f8e867e6fef41c9.gif" alt="KCSC image"> </td> <td>  - </td> <td> <img src="../../assets/ec927a3b7b173d768571ac4950a501d5783d425129eb6eb89ef384540689a5d0.gif" alt="KCSC image"> </td></tr><tr> <td> - 등분포 압축을 받는 다른 모든 구속 요소 </td> <td> <img src="../../assets/5be06d9360a6d6d2b6c2250eaaff047f7075ce66e7f978383f8e867e6fef41c9.gif" alt="KCSC image"> <img src="../../assets/5b36750edf93a9740baebf8936b07700a8768deeb0b647b5a19527fa13e80142.gif" alt="KCSC image"> </td> <td>  - </td> <td> <img src="../../assets/8bb1cb1fa9a8fb6e45a27b6e2c4fbb3eccd15c4ce84970f3164b9bf21e067120.gif" alt="KCSC image"> </td></tr><tr> <td rowspan="2"> - 휨압축부재에서의 복부1) </td> <td> <img src="../../assets/aa6b42ea60a0b9489880685ab20a4ea4e5460b6db1158d05e98516d53f662ecd.gif" alt="KCSC image"> </td> <td>  <img src="../../assets/134d2f2188bf5ebf6d71afc6e07fecce5265e46887257e413fe2a7b60e2d6838.gif" alt="KCSC image"> </td> <td> - </td></tr><tr> <td> <img src="../../assets/5b36750edf93a9740baebf8936b07700a8768deeb0b647b5a19527fa13e80142.gif" alt="KCSC image"> </td> <td> - </td> <td>  <img src="../../assets/22b4e27e9f103d3be90db65874644f0e204d5ab9f0a5e8e09e0e68148b7b808c.gif" alt="KCSC image"> </td></tr><tr> <td rowspan="3"> - 휨과 축압축을 함께 받는 부재의 복부 </td> <td rowspan="2"> <img src="../../assets/4b8cc9533c33fd199c308e3a5bd637a3771c6ceef004c23e983f61f3b07087b4.gif" alt="KCSC image"> </td> <td>  <img src="../../assets/7d6f0e196357926ba9ea0b2e7a23e66e70a6c4b0e0ea4e83d4a287f123f7abc7.gif" alt="KCSC image"> 인 경우 <img src="../../assets/949d5e76c620ffdfe1bd57870c88903c0664f9652808a7a8a373e023fed19d4f.gif" alt="KCSC image"> </td> <td rowspan="2"> - </td></tr><tr> <td>  <img src="../../assets/c55120bd61dafdc55f1b51926a16c29277d02cb77ddcf7eec54f0e9152d579bf.gif" alt="KCSC image"> 인 경우 <img src="../../assets/650daa7b96dd981807c946ec99cdbe64aa734f0acb5ddd22e26fd627a69a3dd7.gif" alt="KCSC image"> </td></tr><tr> <td> <img src="../../assets/5b36750edf93a9740baebf8936b07700a8768deeb0b647b5a19527fa13e80142.gif" alt="KCSC image"> </td> <td> - </td> <td>  <img src="../../assets/22b4e27e9f103d3be90db65874644f0e204d5ab9f0a5e8e09e0e68148b7b808c.gif" alt="KCSC image"> </td></tr><tr> <td> - 원형강관     ·압축부재   ·휨부재 </td> <td> <img src="../../assets/1599364ef92277ef9e6f6bb6c71d297197fe2d3d84e3ff4db498a35eb30d39ee.gif" alt="KCSC image"> </td> <td>   <img src="../../assets/e626bd19f9d9ccaf2b8b5374d8eb0f811c12f9c2a44167102cd70f3f5f8be3a7.gif" alt="KCSC image"> <img src="../../assets/e626bd19f9d9ccaf2b8b5374d8eb0f811c12f9c2a44167102cd70f3f5f8be3a7.gif" alt="KCSC image"> </td> <td>   - - </td></tr><tr> <td colspan="4"> 주 1) 하이브리드보의 경우, <img src="../../assets/6ef6891a7192bd96b5079a620a33f383ae8bbca5238eca7bc6ccdd79730353da.gif" alt="KCSC image"> 대신 플랜지의 항복강도<img src="../../assets/ba5a6a374a5ba73f58f447611eb4021ffb51a813188fdbaf75c700323af43adf.gif" alt="KCSC image">를 사용한다.   2) 가장 폭이 큰 구멍이 있는 위치에서 플레이트의 순단면적을 가정한다.   3) <img src="../../assets/d3e74af5f8d7336277b38823e3f2198b0963e43b108c8bfcf80bb9d1bc5941a2.gif" alt="KCSC image"> 인 경우 <img src="../../assets/a2c9d30531129829decd64b5e6e29075ed426d7b83c1be90c6b1f298068f781e.gif" alt="KCSC image"> , <img src="../../assets/d5183926a168d9dd8151b8d3a7a53334aabc46fad3817fb75a498125ddbcacf4.gif" alt="KCSC image"> 인 경우 <img src="../../assets/483d8a603fdf2413ca7990b80092e1c15b8f61004d74d7ca088ffa0687887e7b.gif" alt="KCSC image"> </td></tr></tbody></table>

#### 4.1.7 지지점의 비틀림 구속

(1) 보와 트러스는 지지점에서 그 재축에 대해 회전하지 않도록 하여야 한다.

#### 4.1.8 세장비 제한

(1) 압축부재의 세장비 <img src="../../assets/7998db6a35cd747e2972f52cbfb7691b1811170f38872eaad727a6d41b08f775.gif" alt="KCSC image">은 가급적 200을 넘지 않도록 한다.

(2) 인장부재의 세장비 <img src="../../assets/05996d18d60f8fdec6459a56221a1ed903aa627e4f1eb06a7174e871862dc85f.gif" alt="KCSC image">은 가급적 300을 넘지 않도록 한다. 다만, 이 제한은 인장력을 받는 강봉이나 강대 또는 매달린 부재에는 적용하지 않는다.

#### 4.1.9 단부구속

(1) 보, 트러스, 또는 이들에 접합하는 부재의 단면은 연속, 반연속, 혹은 캔틸레버 작용에 의한 단부의 완전구속(강접합) 또는 부분구속(부분강접합)을 고려할 때, 모든 하중과 함께 구속에 의해 유발된 전단력 및 모멘트를 지지하도록 설계되어야 한다.

(2) 이러한 경우 각 부재는 어떤 위치에서도 4.3~4.5에서 규정하는 허용응력을 넘지 않아야 한다.

#### 4.1.10 휨부재의 단면 산정

##### 4.1.10.1 보의 단면 산정

(1) 압연형강, 용접부재, 플레이트거더, 덧판이 있는 보는 일반적으로 총단면적의 단면2차모멘트에 의해 단면을 산정해야 한다.

①  다음 식 (4.1-5)를 만족할 경우 공장이나 현장에서 뚫은 각 플랜지의 볼트 구멍 단면적은 공제하지 않는다.

<img src="../../assets/d8cbc89742c99882acbf22af6b4aa91e15a73905007a4f326b4496b2e16cca80.gif" alt="KCSC image">                   (4.1-5)

여기서, <img src="../../assets/e3a2c66e8af92daece0c4e3f452a98ef75f9c1afa4c26a9174041410ad828f18.gif" alt="KCSC image"> :인장 플랜지의 순단면적 (mm2)

<img src="../../assets/8d0a024a9fe97ceb65091609eae9173a36249f7994b0fdc2661e5b64a698a312.gif" alt="KCSC image"> :플랜지의 총단면적 (mm2)

②  만일 <img src="../../assets/eefb3faa268b5d91d62a2c3432e06b52e7dfa75ba52833eee257dcbd39097822.gif" alt="KCSC image"> 이면 부재의 단면특성은 인장플랜지 유효단면적 <img src="../../assets/a4a95a4742c714dc161d8bd87136be2ce96c43281422e11b910a3439c4364bf6.gif" alt="KCSC image">에 근거하여 산정한다.

<img src="../../assets/dee9fff7bdf8496c08bcfac909f1f8a86709bf73d8545c7a3f8d5c59abf1cb2c.gif" alt="KCSC image">                      (4.1-6)

가. 하이브리드보가 총단면적에 0.15<img src="../../assets/9d6fdb264217140cfd4032a23ccd6a9bb60313efd4d134c2cc467b74c1b296d6.gif" alt="KCSC image">를 곱한 값보다 큰 축력에 대해 저항할 필요가 없을 경우, 하이브리드보는 총단면에 대한 단면2차모멘트에 의해 설계할 수 있으며 4.5의 해당 규정을 적용할 수 있다. 여기서 <img src="../../assets/9d6fdb264217140cfd4032a23ccd6a9bb60313efd4d134c2cc467b74c1b296d6.gif" alt="KCSC image">는 플랜지의 항복강도이다. 하이브리드보가 되기 위해서는 플랜지는 어느 단면에서나 같은 단면적을 가져야 하며, 같은 등급의 강재이어야 한다.

나. 용접된 보의 플랜지는 일련의 플레이트를 겹치거나 덧판을 사용함으로써 두께와 폭이 변화될 수 있다.

다. 파스너로 접합된 보의 덧판 단면적은 전체 플랜지 단면적의 70%를 넘지 않아야 한다.

라. 플랜지와 복부, 덧판과 플랜지를 접합하는 고장력볼트나 용접은 보의 휨모멘트에 의해 생긴 전체 수평전단력에 저항할 수 있어야 한다. 이러한 볼트 또는 단속용접의 종방향 분포는 전단력의 크기에 비례해야 한다. 그러나 종방향 간격은 4.3이나 4.4에 규정된 인장부재나 압축부재에 대한 최대 허용응력을 넘지 않도록 결정해야 한다. 플랜지에 작용하는 하중이 직접 지압에 의해 복부에 전달되는 것이 아닐 경우에는, 플랜지와 복부를 접합하는 볼트 또는 용접은 플랜지에 작용하는 모든 하중이 복부에 전달되도록 해야 한다.

마. 부분적인 덧판은 이론상의 절단점을 넘어 연장되어야 하며, 그 연장 부분은 이론상의 절단점에서 발생하는 보의 휨응력 중 덧판이 부담하는 응력을 전달할 수 있도록 마찰형 고장력볼트나 필릿용접으로 플랜지에 접합되어야 한다. 이때 고장력볼트, 필릿용접의 응력은 KDS 14 30 25의 허용응력을 넘지 않아야 한다. 용접한 덧판의 경우, 그 연장길이는 다음과 같다.

(가) 덧판 단부면의 전체폭과 길이방향으로 덧판 폭에 해당하는 길이만큼 양단연속 용접하고, 그 용접치수가 덧판 두께의 3/4이상일 때: 연장길이 = 덧판 폭

(나) 덧판 단부면의 전체폭과 길이방향으로 덧판 폭의 1.5배 만큼 양단연속 용접하고 그 용접치수가 덧판 두께의 3/4미만일 때: 연장길이 = 덧판 폭 × 1.5

(다) 덧판 단부면은 용접하지 않고 길이방향으로 덧판 폭의 2배에 해당하는 길이만큼 양단연속 용접하였을 때: 연장길이 = 덧판 폭 × 2.0

##### 4.1.10.2 크레인 주행보의 단면 산정

(1) 크레인이나 다른 이동하중을 지지하는 플레이트거더의 플랜지 단면은 이러한 하중으로 인하여 생기는 수평력에 저항할 수 있도록 설계되어야 한다.

### 4.2 골조의 안정성

#### 4.2.1 일반규정

(1) 모든 구조물은 부재의 강도와 강성에 관한 요구사항과 더불어, 부재의 변형과 전체 골조의 안정성을 고려하여 설계되어야 한다.

①  골조 설계시 전체 구조물의 안정성을 확보하기 위하여 골조에 작용하는 수직하중 및 횡방향 변위에 의한 2차효과를 고려하여야 한다.

②  골조는 조합하중에 대하여 좌굴이 일어나지 않고 횡적 안정이 유지되어야 한다.

③  안정성 해석에서는 모든 압축부재의 축방향 변형을 고려하여야 한다.

#### 4.2.2 골조의 안정성

##### 4.2.2.1 가새골조의 안정성

(1) 다음과 같은 요소에 연결되어 횡적 안정이 확보된 골조 또는 트러스에서는 좌굴길이계수를 1.0으로 할 수 있다. 또는 구조해석으로 좌굴길이계수를 구한 경우, 이는 1.0보다 작은 값으로 할 수 있다.

①  가새, 전단벽 또는 적절한 횡적 안정을 갖고 있는 인접 건축물

②  골조면에 평행하게 벽체 또는 가새구조로 보강된 슬래브 또는 지붕틀

##### 4.2.2.2 비가새골조의 안정성

(1) 강접으로 접합된 보와 기둥의 휨강성에 의하여 횡적 안정이 좌우되는 골조에서의 좌굴길이계수 <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image">는 구조해석에 의하여 구하고 그 값은 1.0 이상이어야 한다.

### 4.3 인장부재

#### 4.3.1 일반규정

(1) 이 절은 중심축 인장력을 받는 균일 단면부재에 대하여 적용되며 하중의 작용축은 단면의 도심축과 일치하여야 한다. 인장력과 휨모멘트의 조합력을 받는 부재에 대해서는 4.6에 따른다.

#### 4.3.2 허용인장응력

(1) 허용인장응력 <img src="../../assets/b54479ba120523c054df80bd8d01ea4f3b98bf65e1e90effb58c10d8119bf5d5.gif" alt="KCSC image">는 총단면적에 대해서는 <img src="../../assets/ea156359030454e5a29c0e8cda8ca1ab5cdd1391074c9a790d26d3477ac9a3ce.gif" alt="KCSC image">를, 유효순단면적에 대해서는 <img src="../../assets/89ab405546fe8c90d835a87363d6ccb4972a69fd89c13e38fec038d70e0cecf5.gif" alt="KCSC image">로 한다.

<img src="../../assets/f974e426bd3e19f9317e6114d2ac50f56bb87ce823b2b539a5e4a07dbcc55b24.gif" alt="KCSC image">

단, <img src="../../assets/dad5f22076001687c01f87a3b026e592f8674bad7a3aaad6823f5ec5333f4602.gif" alt="KCSC image">

여기서, <img src="../../assets/0b4021e97c457e4ff4524dec15ebcd315f02721a2bc33a3904e0e9c162a5a1b2.gif" alt="KCSC image">= 인장부재의 기본허용응력 (MPa)

<img src="../../assets/a220b17683dff8a369821b1ae2db527bdcd1eedc174750e0c7cb773ecc7a93d0.gif" alt="KCSC image">= 강재의 항복강도 (MPa)

<img src="../../assets/6cf55d640682add16af1c051f9086919e231058d2453c9d658eaa4b85216450d.gif" alt="KCSC image">= 강재의 인장강도 (MPa)

<img src="../../assets/6c53fd4d4fa7062343bed8a84d50a6702a9bc920e6a5ade818a25f6ec057de77.gif" alt="KCSC image">= 부재의 길이 (mm)

<img src="../../assets/36f16e85e52601a930321dc867331369d78cb3bf156eee2a06fb3170c2d551b5.gif" alt="KCSC image">= 단면의 회전반경 (mm)

(2) 인장부재 접합부 단부에서의 블록전단강도는 KDS 14 30 25의 4.5를 만족하는지 확인해야 한다.

(3) 핀접합부재의 허용인장응력은 4.3.4에 따른다.

#### 4.3.3 조립 인장부재

(1) 판재, 형강 등으로 조립인장부재를 구성하는 경우 조립재가 일체가 되도록 다음 조건에 따라 조립해야 한다.

①  하나의 판재와 형강 또는 두 개의 판재로 구성되어 연속적으로 접합되는 조립인장부재에서 재축방향 긴결간격은 최소한 다음 조건을 만족해야 한다.

가. 도장된 부재 또는 부식의 우려가 없어 도장되지 않은 부재의 경우, 얇은 판두께의 24배 이하, 또한 300 mm 이하

나. 대기 중에 노출된 도장되지 않은 내후성 강재의 경우 얇은 판두께의 14배 이하, 또한 180 mm 이하

②  두 개 이상의 판재 또는 형강을 연결하는 긴결재의 간격과 단속용접의 재축방향의 간격은 600 mm 이하로 한다.

③  낄판을 사용한 두 개 이상의 형강으로 구성된 조립인장부재에서 개재의 세장비는 300 이하로 한다.

④  띠판은 조립인장부재의 비충복면에 사용할 수 있으며 다음 조건을 만족해야 한다.

가. 띠판의 재축방향 길이는 조립부재 개재를 연결시키는 용접이나 파스너 사이 거리의 2/3 이상이어야 하고, 띠판 두께는 이 열 사이 거리의 1/50 이상이어야 한다.

나. 띠판에서의 단속용접 또는 파스너의 재축방향 간격은 150 mm 이하로 한다.

다. 띠판 간격은 조립부재 개재의 세장비가 300 이하가 되도록 한다.

#### 4.3.4 핀접합부재

##### 4.3.4.1 허용응력

(1) 핀접합부재의 순단면적에 대한 허용인장응력은 <img src="../../assets/075a5ca305c59708d63eed2b9eb9efb17e9c9b0a0f403a26c2e4436e51b45784.gif" alt="KCSC image">로 한다.

(2) 핀의 투영면적에 대한 지압응력은 KDS 14 30 25에서 규정한 응력 이하로 한다.

(3) 아이바의 허용인장응력은 총단면적에 대해서 <img src="../../assets/ea156359030454e5a29c0e8cda8ca1ab5cdd1391074c9a790d26d3477ac9a3ce.gif" alt="KCSC image">로 한다.

##### 4.3.4.2 핀접합부재

(1) 부재축과 평행한 방향으로 핀구멍 이외 부분 판재의 최소 순단면적은 핀구멍 위치의 순단면적의 2/3 이상이 되어야 한다.

(2) 핀구멍 직경은 핀직경보다 0.8 mm 이상 초과해서는 안 된다.

##### 4.3.4.3 아이바

(1) 아이바는 핀구멍 부분을 보강하지 않은 균일한 두께로 하며, 핀구멍과 동심원이 되는 원형으로 한다.

(2) 아이바의 원형 머리부분과 몸체 사이의 전이곡률반경은 머리부분의 직경 이상이어야 한다.

(3) 아이바 몸체의 폭은 아이바 두께의 8배를 초과해서는 안 된다.

(4) 외부너트가 판재와 낄판을 조여서 1차 체결된 경우, 아이바의 두께를 12 mm 이하로 할 수도 있다.

(5) 구멍 가장자리에서 외력 작용방향과 직각 방향인 판재의 가장자리까지 거리는 아이바 몸체 폭의 2/3배 이상이거나 3/4배 이하이어야 한다.

(6) 아이바의 구멍 직경은 핀직경보다 0.8 mm 이상 초과해서는 안 된다.

(7) 항복응력이 500 MPa를 초과하는 강재에서는 구멍 직경이 판재 두께의 5배 이하이어야 한다.

### 4.4 압축부재

#### 4.4.1 일반규정

(1) 이 절은 중심축 압축력을 받는 조밀 및 비조밀 균일단면부재에 적용한다. 축방향 하중의 축은 단면의 도심축과 일치하여야 한다.

(2) 세장판요소 부재에 대해서는 4.1.6을 따른다.

(3) 압축력과 휨모멘트의 조합력을 받는 부재에 대해서는 4.6을 따른다.

#### 4.4.2 좌굴길이와 세장비

(1) 좌굴길이계수 <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image">는 4.2.2를 따른다.

(2) 세장비의 한계는 4.1.8을 따른다.

#### 4.4.3 허용압축응력

(1) 허용압축응력 <img src="../../assets/fc255bc01f602326927654bf85c2f66abfa2d4a7c49c8e1cdece6af24cebc793.gif" alt="KCSC image">는 다음 식에 따라 산정한다.

① <img src="../../assets/da7078f1810484aa672d7611490f3da2cfd6106b3fad0c6a7fe4d5d8205c5c5c.gif" alt="KCSC image"> 일 때

<img src="../../assets/aa50d9bffa878240587bd0d4658b90873f708cb7e2e2ad7440ff30d730639d36.gif" alt="KCSC image">               (4.4-1)

② <img src="../../assets/f23f908f90eb04ab7acb667875901bb9916539ac820a35f4a25275a46df35d62.gif" alt="KCSC image"> 일 때

<img src="../../assets/058462079fff9e93b82e64f91ab0b5b9da8ffaf56726c1e84b688f36f246f708.gif" alt="KCSC image">                      (4.4-2)

여기서, <img src="../../assets/cf7729701c3823d51f6ad0b7c01de0ef40c5e14809e234b25a88b48d678fb9f0.gif" alt="KCSC image"> : 허용압축응력 (MPa)

<img src="../../assets/9e3caca962beacc3dc4ff370433ebd36eb38fe37a9790009d859d24687e46449.gif" alt="KCSC image"> : 한계세장비 (<img src="../../assets/ae1e73b83845e623ab5dd5b0265987e97dbb1714f8d98c5e968eb57a40428fac.gif" alt="KCSC image"> )

<img src="../../assets/f7a6d154e6f06659430e0b73cc7e1dfd42a9dbb34090a64a1fa8df07a5caa0c5.gif" alt="KCSC image">  : 좌굴길이 (mm)

<img src="../../assets/68a90efe15bbcadf0fa619f5fb3a9404f0a2b41e4f1eb06fc0bc6f175b517561.gif" alt="KCSC image"> : 단면 회전반경 (mm)

<img src="../../assets/6a0b4f9d2495f81f4c17e24ad20468360c3b110052daa944ee5ee7bb00c734cb.gif" alt="KCSC image"> : 강재의 탄성계수 (MPa)

<img src="../../assets/adac9245773b30065cba48018c9521a4d1e185239d7420a7c5a8c77712f93b79.gif" alt="KCSC image"> : 강재의 항복강도 (MPa)

#### 4.4.4 휨비틀림좌굴에 대한 허용압축응력

(1) ㄱ형강 또는 T형강과 같은 1축대칭 및 비대칭 기둥과, 매우 얇은 판으로 구성된 십자형 혹은 조립기둥과 같은 2축대칭 기둥은 휨비틀림좌굴과 비틀림좌굴에 대하여 고려해야 한다.

#### 4.4.5 조립압축부재

##### 4.4.5.1 조립압축부재의 종류

(1) 낄판, 띠판, 래티스를 사용한 조립압축부재를 대상으로 한다.

##### 4.4.5.2 구조제한

(1) 베이스플레이트 또는 절삭마감면에 접합되는 조립재 단부에서 개재 상호간의 접합은 다음과 같이 한다.

① 용접접합은 조립재의 최대폭 이상의 길이로 연속용접하여야 한다.

② 고력볼트접합은 조립재 최대폭의 1.5배 구간에서 길이방향으로 볼트직경의 4배 이하 간격으로 한다.

(2) 조립압축부재 중간의 단속용접 또는 고력볼트의 길이방향 간격은 설계응력을 전달하기에 적절해야 하며, 그 최대간격은 600 mm 이하로 한다.

(3) 덧판을 사용한 도장된 부재 또는 부식의 우려가 없어 도장되지 않은 조립압축부재의 파스너 및 단속용접 최대간격은 다음과 같이 한다.

① 정렬배치인 경우 덧판두께의 <img src="../../assets/17876d1fdcb803a056c7d55b21b94a6c719f93b9ed0531813a249c89697a49c2.gif" alt="KCSC image"> 배 또는 300 mm 이하

② 엇빗배치인 경우 덧판두께의 <img src="../../assets/4fdfd6489c8fec6e55636542290bd6217f462db0dde3dc3e7766b7e848469f9a.gif" alt="KCSC image"> 배 또는 450 mm 이하

(4) 낄판으로 분리된 두 개 이상의 조립압축부재는 긴결재 사이에서 각 개재의 세장비는 조립압축부재 세장비의 3/4배 이하로 해야 한다.

(5) 낄판, 띠판, 래티스로 나누어지는 구간 개수는 3 이상으로 한다.

##### 4.4.5.3 래티스형식의 조립압축부재

(1) 평강, ㄱ형강, ㄷ형강, 기타 형강을 래티스로 사용한다.

(2) 조립부재의 재축방향의 접합간격은 소재 세장비가 조립압축부재의 최대세장비를 초과하지 않도록 한다.

(3) 단일래티스 부재의 세장비 <img src="../../assets/8e8d1544f666f5e07104237cc0437e7474061ae460953272d87e9cdec4c51f64.gif" alt="KCSC image">은 140 이하로 하고, 복래티스의 경우에는 <img src="../../assets/8e8d1544f666f5e07104237cc0437e7474061ae460953272d87e9cdec4c51f64.gif" alt="KCSC image">를 200 이하로 하며, 그 교차점을 접합한다.

(4) 압축력을 받는 래티스의 길이는 단일래티스의 경우에는 주부재와 접합되는 비지지된 대각선의 길이이며, 복래티스의 경우에는 이 길이의 70%로 한다.

(5) 부재축에 대한 래티스 부재의 기울기는 다음과 같이 한다.

① 단일래티스의 경우, 60° 이상

② 복래티스의 경우, 45° 이상

(6) 조립부재의 개재를 연결하는 재축방향의 용접 또는 파스너열 간격이 400 mm를 초과하면, 래티스는 복래티스로 하거나 ㄱ형강으로 한다.

(7) 부재의 단부에는 띠판을 설치하여야 하며, 래티스 설치에 지장이 있는 경우에는 그 부분의 양단부와 중간부에 띠판을 설치하도록 한다. 이 때의 띠판은 다음 조건에 맞도록 설치되어야 한다.

① 부재 단부에 사용되는 띠판의 폭은 조립부재 개재를 연결하는 용접 또는 파스너열 간격 이상이어야 한다.

② 부재 중간에 사용되는 띠판의 폭은 부재 단부 띠판길이의 1/2 이상이 되어야 한다.

③ 띠판 두께는 조립부재 개재를 연결시키는 용접 또는 파스너열 간격의 1/50 이상이 되어야 한다.

④ 띠판과 조립부재의 접합은 용접의 경우에는 용접길이는 띠판길이의 1/3 이상이어야 하고, 볼트접합의 경우에는 띠판에 최소한 3개 이상의 파스너를 파스너 직경의 6배 이하 간격으로 접합해야 한다.

### 4.5 휨부재

#### 4.5.1 일반규정

(1) 이 절은 단면의 대칭축에 재하되는 경우에 적용하며 하이브리드보에도 적용할 수 있다.

(2) ㄷ형강으로서 전단중심을 통과하며 복부판에 평행한 면내에 재하되는 경우 또는 하중점과 지지점에서의 비틀림에 대하여 구속된 경우 이 장을 적용할 수 있다.

(3) 복부판의 판폭두께비가 <img src="../../assets/ab3ebbf6818a1b03fd2b2fda92531a5206c73f851b4cacc93fd8338e556b523f.gif" alt="KCSC image"> 보다 큰 경우는 4.5.6에 따른다.

(4) 건축물의 허용휨응력은 4.5.2~4.5.7에서 결정된 값을 사용한다. 건축물 이외의 일반강구조물의 허용휨응력은 4.5.2~4.5.7의 허용응력에 KDS 14 30 05의 4.2에 규정된 구조물별 허용응력 보정계수와 하중조합별 허용응력 보정계수를 곱한 값으로 한다.

#### 4.5.2 허용휨응력

(1) 휨을 받는 부재의 허용휨응력 <img src="../../assets/85703a4b50627f81c92a4424daa3d2d6e0d2dfb03d64c94cedc7df2726120e1b.gif" alt="KCSC image">는 다음과 같이 산정한다.

##### 4.5.2.1 강축휨을 받는 H형강 및 ㄷ형강

(1) 조밀단면

①  조밀단면인 경우에는 식 (4.5-1)을 적용한다. 단, 하이브리드보는 제외한다.

<img src="../../assets/083eff525bdc80c7fbeaa862cbaff1fddf510767e1f647f47f1916b43351b152.gif" alt="KCSC image">                         (4.5-1)

② 단, 휨부재 압축플랜지의 횡방향 비지지길이 <img src="../../assets/55107d58ec26414d32953fcef44e01b917a438cb985a554b5cc63c7c20e70625.gif" alt="KCSC image">는 휨부재의 한계비지지길이 <img src="../../assets/64132ffe8a0375e9cd4f3e68522b5f6d47d04b5602efde29c57d7bf6dc2d0458.gif" alt="KCSC image">보다 작아야 한다. 여기서, <img src="../../assets/64132ffe8a0375e9cd4f3e68522b5f6d47d04b5602efde29c57d7bf6dc2d0458.gif" alt="KCSC image">는 식 (4.5-2)와 식 (4.5-3) 중에서 작은 값으로 한다.

<img src="../../assets/6b0e4784af8b6560b29e7fd8341a8e7529b631a13127e9889e9140e21874c85f.gif" alt="KCSC image">                        (4.5-2)

<img src="../../assets/b8361b56f28e861f73242b898da9bf25025b4b5193987bcc628ca1bd207f22ae.gif" alt="KCSC image">                       (4.5-3)

(2) 비조밀 단면

① 플랜지는 비조밀요소이고 복부는 조밀요소인 압연형강의 경우에는 식 (4.5-4)를 적용한다. 단, 휨부재 압축플랜지의 횡방향 비지지길이 <img src="../../assets/55107d58ec26414d32953fcef44e01b917a438cb985a554b5cc63c7c20e70625.gif" alt="KCSC image">는 (1)항에서 규정한 휨부재의 한계비지지길이 <img src="../../assets/64132ffe8a0375e9cd4f3e68522b5f6d47d04b5602efde29c57d7bf6dc2d0458.gif" alt="KCSC image">보다 작아야 한다.

<img src="../../assets/b5528051d9f55c73ef43bf0218b55e599c3e3e43830b5f0c16622e345d2bf738.gif" alt="KCSC image">              (4.5-4)

② 플랜지가 비조밀요소인 조립단면인 경우에는 식 (4.5-5)를 적용한다. 단, 휨부재 압축플랜지의 횡방향 비지지길이 <img src="../../assets/55107d58ec26414d32953fcef44e01b917a438cb985a554b5cc63c7c20e70625.gif" alt="KCSC image">는 (1)항에서 규정한 휨부재의 한계비지지길이 <img src="../../assets/64132ffe8a0375e9cd4f3e68522b5f6d47d04b5602efde29c57d7bf6dc2d0458.gif" alt="KCSC image">보다 작아야 한다.

<img src="../../assets/b9ca6daf8d66d606ffbcb6c2466176aa4961433ef91c4ae3ba7bef96ab80e852.gif" alt="KCSC image">              (4.5-5)

여기서, <img src="../../assets/95ad8876206524074920dce764028b0fb233cef1ec0c148b25faab34fbb9c02a.gif" alt="KCSC image"> 인 경우, <img src="../../assets/440b32ec77ec80b2b0a11d70c140f8caef9ccccef99537f0ff8af251a293085f.gif" alt="KCSC image">

<img src="../../assets/1fe3c5f824785448f1576be261652d1260e076533d2df2b7529f6391a1df5137.gif" alt="KCSC image"> 인 경우, <img src="../../assets/3fd02dd7731d8a8a522333c35b97446dc9075a4ac1cb5f30975c581e3f43293c.gif" alt="KCSC image">

③ ①항과 ②항의 적용범위를 벗어난 비조밀단면의 휨부재로서 횡비지지길이 <img src="../../assets/55107d58ec26414d32953fcef44e01b917a438cb985a554b5cc63c7c20e70625.gif" alt="KCSC image">가 식 (4.5-2)의 한계비지지길이 <img src="../../assets/64132ffe8a0375e9cd4f3e68522b5f6d47d04b5602efde29c57d7bf6dc2d0458.gif" alt="KCSC image">보다 작은 경우에는 식 (4.5-6)을 적용한다.

<img src="../../assets/85657979cd1c4efb4a916ad934adaaef1908726095fedcc302da5ca2319c9cd2.gif" alt="KCSC image">                         (4.5-6)

④ 하이브리드 보는 ③항을 적용한다.

(3) <img src="../../assets/ad75cc6b8d6e0d8b40853e61db05094a10bb331c9002a3b21cc7e75746018627.gif" alt="KCSC image">인 조밀단면과 비조밀단면

휨부재의 단면이 조밀단면 또는 비조밀단면인 경우에 적용한다.

① 인장측 허용휨응력은 다음과 같이 산정한다.

<img src="../../assets/85657979cd1c4efb4a916ad934adaaef1908726095fedcc302da5ca2319c9cd2.gif" alt="KCSC image">                         (4.5-7)

②  H형강인 경우 압축측 허용휨응력은 다음 식 (4.5-8) 또는 식 (4.5-9)에 의해 산정한 값과 식 (4.5-10)에 의해 산정한 값 중 큰 값으로 한다. 다만, <img src="../../assets/87c9114be66e20e8f45b4b87145fc0ab880d0652f42bd6368f806060ebab107b.gif" alt="KCSC image">를 초과할 수 없다.

가. <img src="../../assets/f6a0e82a8321a58ed02f016b663ae6f5a38d0a42e16eca14f3967119ad30b2ad.gif" alt="KCSC image">    인 경우

<img src="../../assets/f05d71c5f5a44eba8d106a9637b8fa9ab9002338b11ec134859ef961871128b5.gif" alt="KCSC image">                  (4.5-8)

나. <img src="../../assets/1d55f3dab1a4e281112ed346e8eb731584d9918992a76f71b5aef0acee890752.gif" alt="KCSC image"> 인 경우

<img src="../../assets/3576d03ef59776973dc9b36ba7ce571f89717a69816fb18bfd07f0b907a265a1.gif" alt="KCSC image">                   (4.5-9)

다. 모든 <img src="../../assets/f8ab143008552905b2a5044e637057a5e4e5bc337d26c43a7f1a4461a9168f91.gif" alt="KCSC image"> 에 대하여

<img src="../../assets/8a7992a2a444db9d7dfe379de7a096a4cb9b28745b9307ee99dff91c92865596.gif" alt="KCSC image">                      (4.5-10)

여기서 <img src="../../assets/78f7a4866bcab4285a04febf618886cd15b65d3ece36164941d1ea03203e5b87.gif" alt="KCSC image"> : 보의 횡비지지길이 (mm)

<img src="../../assets/355095d9bd6679a6c3d0a8b9598710bd381fe86dbbfc1134dfb4629132abb24e.gif" alt="KCSC image"> : 압축 플랜지와 압축 복부 부분의 1/3을 합한 단면의 복부축에 대한 단면2차반경 (mm)

<img src="../../assets/3b4c678cbe289577680973c99d4c054195640b28a35c08f714244c982d9565bc.gif" alt="KCSC image"> : 압축 플랜지의 면적 (mm2)

<img src="../../assets/e7e74e43f2ab3542b9fbd49137ecfa73a3fa4a6f7577a893e70931e0e01e6c37.gif" alt="KCSC image">

<img src="../../assets/b31af7b631fb904b940be75d64a47ca4ea81b8fda7f522febc74ada0e889c1d5.gif" alt="KCSC image">, 횡지지가 안된 캔틸레버보 또는 횡지지 구간 내의 모멘트가 횡지지

단부모멘트보다 큰 보의 경우

<img src="../../assets/07f9705ec11e766afe7c72eaf316a874a59409e6731ce3670fe5b449709bf387.gif" alt="KCSC image">:보의 횡지지점 모멘트 중에서 작은 값 (N·mm)

<img src="../../assets/ab55c96117ba2a5c2515e8164e8b907ec17d37ea9395d0a3d2039c497040865d.gif" alt="KCSC image"> :보의 횡지지점 모멘트 중에서 큰 값 (N·mm)

<img src="../../assets/91923caa3e9e361936cdaedbdc29b468c6b3aa2fd5c4600f7abf3a0104b0cc9e.gif" alt="KCSC image">는 단곡률 휨의 경우 부(-), 복곡률 휨의 경우 정(+)로 한다.

③ ㄷ형강인 경우 식 (4.5-10)을 적용한다.

④ 하이브리드 단면인 경우 식 (4.5-8) 또는 식 (4.5-9)를 적용한다.

##### 4.5.2.2 약축휨을 받는 H형강, ㄷ형강 및 봉강

(1) H형강

H형강인 경우 비지지길이 <img src="../../assets/55107d58ec26414d32953fcef44e01b917a438cb985a554b5cc63c7c20e70625.gif" alt="KCSC image">에 대한 제한은 없다.

① 조밀단면인 경우

<img src="../../assets/8435b8f3c121874cb7b215949650849c9a78b9e3b93ef7c0db2a3f1f4bbf2259.gif" alt="KCSC image">                        (4.5-11)

② 플랜지가 비조밀요소인 경우

<img src="../../assets/6544f25b63c40ebe61a99a6568898b2d3f1fc749a4e4b39a692a52837c5f968e.gif" alt="KCSC image">         (4.5-12)

③ 상기 ②항의 적용범위를 벗어난 비조밀단면인 경우

<img src="../../assets/85657979cd1c4efb4a916ad934adaaef1908726095fedcc302da5ca2319c9cd2.gif" alt="KCSC image">                        (4.5-13)

(2) ㄷ형강

① ㄷ형강의 경우 식 (4.5-13)을 적용한다.

(3) 봉강

① 원형 강봉, 정사각형 봉강, 약축에 대해 휨을 받는 직사각형 봉강인 경우에 식 (4.5-11)을 적용한다.

##### 4.5.2.3 박스형 단면, 각형강관, 원형강관

(1) 조밀단면으로서 다음의 조건을 만족하는 경우 식 (4.5-14)를 적용한다.

<img src="../../assets/083eff525bdc80c7fbeaa862cbaff1fddf510767e1f647f47f1916b43351b152.gif" alt="KCSC image">                       (4.5-14)

① 단면의 높이 폭비 <img src="../../assets/52e95fce50ea5c3bc00156f0cfd15ffb98d36ebe0e7d55f2d00e1423950941a9.gif" alt="KCSC image">는 6 이하이어야 한다.

② 플랜지의 두께 <img src="../../assets/ef42e28fcc1f5901048e7a97ab7d4a8fbe4c62556a767546d44cb6f507a90b3f.gif" alt="KCSC image">는 복부의 두께<img src="../../assets/f4807a2977e75d8248cd2b1f590b4917e4c7421d41c28d8fe5a240af0a479711.gif" alt="KCSC image">의 2배 이하이어야 한다.

③ 횡지지길이 <img src="../../assets/55107d58ec26414d32953fcef44e01b917a438cb985a554b5cc63c7c20e70625.gif" alt="KCSC image">는 식 (4.5-15)와 식 (4.5-16)의 <img src="../../assets/64132ffe8a0375e9cd4f3e68522b5f6d47d04b5602efde29c57d7bf6dc2d0458.gif" alt="KCSC image"> 중 큰 값 이하이어야 한다.

<img src="../../assets/9436926f9e43da1e2e7e9e29461f87197bc99739b23f2cfdfb618035e336d027.gif" alt="KCSC image">                (4.5-15)

<img src="../../assets/db87f47ba0d2d0355c48fa2f00a22e78e8b0c268a2fa8c6f497abe32c757b78f.gif" alt="KCSC image">                      (4.5-16)

여기서,  <img src="../../assets/3a8462ff4e0b5c14f9746d0970f9478ec59dd2d563daf431efb623c4d80eee2a.gif" alt="KCSC image">의 기호는 4.5.2.1에 따른다.

(2) (1)항의 적용범위를 벗어난 조밀단면과 비조밀단면의 경우

<img src="../../assets/85657979cd1c4efb4a916ad934adaaef1908726095fedcc302da5ca2319c9cd2.gif" alt="KCSC image">                        (4.5-17)

##### 4.5.2.4 세장단면

(1) 휨부재의 단면이 세장단면인 경우, 국부좌굴을 고려하여 설계한다.

#### 4.5.3  허용전단응력

##### 4.5.3.1 형강의 복부가 전단력을 받는 경우

(1) 이 절은 형강보의 복부가 전단력을 받는 경우에 적용한다.

(2) 전단면적에 대한 허용전단응력 <img src="../../assets/6046e406d528a4ef41bb4b7347913ecd8d1d0d6e934e68f95dcd6292dbae22b5.gif" alt="KCSC image">는 다음과 같이 산정한다.

①  <img src="../../assets/c4e56112651f524f96fcb721a11d389c0036923468a9d7b2de5faedebc069ddb.gif" alt="KCSC image">인 경우

<img src="../../assets/af3b37bab1d19fce52bd7bc2988f97ae8f1de8a9b170b53be5b0e26153f85ba7.gif" alt="KCSC image">                        (4.5-18)

이 경우 전단면적은 보의 전체 높이<img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image">와 복부 두께<img src="../../assets/f4807a2977e75d8248cd2b1f590b4917e4c7421d41c28d8fe5a240af0a479711.gif" alt="KCSC image">의 곱으로 산정한다.

②  <img src="../../assets/d5c3e134a24ac1868b639626ec3d0900a0e4bca7ffa17751ac7cc49633b94f29.gif" alt="KCSC image"> 인 경우

<img src="../../assets/f5071417b9e69d5d3c62785ba53b3a320b4202ad82d1810da814e44be108b2f8.gif" alt="KCSC image">                   (4.5-19)

여기서, <img src="../../assets/33fcf855378e61b710a7ce63c9a6740cca2a46f0b7dd3a9d9583b03630878eab.gif" alt="KCSC image"> 이면 <img src="../../assets/31c9c49481ba5b98cc0e1a3a37d2967735f7b8da9e942e0b49bd86c24b392199.gif" alt="KCSC image">

<img src="../../assets/ae3c35eb260f471e4bb83ff9a6199c51453429043da4b1e5fe1828f23dc83334.gif" alt="KCSC image"> 이면 <img src="../../assets/55d8e2b50378f7ce06b290d88df09d7e19358358030bac840f4beaff766d9c73.gif" alt="KCSC image">

<img src="../../assets/1797a0d962bd8d6b37bd666afa13b87c6af535d4271bd6a1a24467bcd53347bd.gif" alt="KCSC image">이면 <img src="../../assets/1cb4abd0c125a9bc554910dd749e8040762a8fe80e37e9b51fbd896e1284fbc4.gif" alt="KCSC image">

<img src="../../assets/cb0b353ec360cfe7ec8577a98a17384f203a17cbb4a32fa544f5250246538b2e.gif" alt="KCSC image">이면 <img src="../../assets/f73b98727e6e4cc714422a6d5b6de7e3b0c6cb53dd7359766d73154f600a0eab.gif" alt="KCSC image">

<img src="../../assets/daa954b20c2888afdd64dc0895cdeea9ecc2b77a641b03af9d3bd279805534d0.gif" alt="KCSC image"> : 수직 보강재 간격

<img src="../../assets/0a33f6c705f728e2a7b818c021ef99aae6a70a9a1c1895c66d1e5df8e62b377d.gif" alt="KCSC image"> : 플랜지 사이의 순  높이

이 경우, 전단면적은 플랜지 사이의 복부 높이 <img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">와 복부 두께 <img src="../../assets/f4807a2977e75d8248cd2b1f590b4917e4c7421d41c28d8fe5a240af0a479711.gif" alt="KCSC image">의 곱으로 산정한다.

##### 4.5.3.2 형강의 플랜지가 전단력을 받는 경우

(1) 형강보의 플랜지가 전단력을 받는 경우 전단면적에 대한 허용전단응력 <img src="../../assets/6046e406d528a4ef41bb4b7347913ecd8d1d0d6e934e68f95dcd6292dbae22b5.gif" alt="KCSC image">는 식 (4.5-18)에 따른다.

#### 4.5.4 중간 보강재

(1) <img src="../../assets/18dd9f838a7b966128c94c2a816c4a3633c1a840654a1f3b3aa7f2b49ea24f05.gif" alt="KCSC image">&gt; 260이고 최대전단응력 <img src="../../assets/6046e406d528a4ef41bb4b7347913ecd8d1d0d6e934e68f95dcd6292dbae22b5.gif" alt="KCSC image">가 식 (4.5-19)보다 큰 경우 수직보강재가 필요하다.

(2) 보강재가 필요한 경우, 그 간격은 전단응력이 식 (4.5-19) 또는 식 (4.5-42)의 허용전단응력을 초과하지 않도록 하여야 하며 다음 식 (4.5-20)을 만족하여야 한다. 다만, 식 (4.5-20)의 <img src="../../assets/b4ba17ac408371877d13ac4055cfdb55320a2ce7b413316f83625eb2b60c6f2f.gif" alt="KCSC image">값은 3.0을 초과할 수 없다.

<img src="../../assets/b7cd03f3c8d0af04854ca5afdbca180da0c4c387e38ac240c7197350bbc6e078.gif" alt="KCSC image">                      (4.5-20)

#### 4.5.5 복부 변단면부재

##### 4.5.5.1 적용조건

(1) 변단면부재는 다음 제한조건을 만족할 경우에 이 규정을 적용할 수 있다.

① 부재에 휨모멘트가 작용할 경우, 휨 작용면과 직각으로 교차하는 최소 1개 이상의 대칭축을 가져야 한다.

② 플랜지는 등단면이어야 한다.

③ 변단면 부재의 높이는 다음과 같이 직선적으로 변화하여야 한다.

<img src="../../assets/fa7aeb7e54ef514541588d0b63b4f1e6484325c9e075826f7e0a2f31918c7703.gif" alt="KCSC image">                   (4.5-21)

여기서,   <img src="../../assets/8df34ef0dee5a0586ff49b8e50071729a0826374209b3b75b569d9ce89c2b968.gif" alt="KCSC image">: 변단면 부재에서 작은 단면의 높이 (mm)

<img src="../../assets/93a6685c3ee47276b7502f890570f81924e3d4b9e0bccfaf97ec32b598467e39.gif" alt="KCSC image"> : 변단면 부재에서 큰 단면의 높이 (mm)

<img src="../../assets/cd7fb330c4f302104232ce819db101bbad578f150350a784bd0f1c5828e877b8.gif" alt="KCSC image">로서 <img src="../../assets/bb0b68e9653eb1a014adb994ffeb298cf64d21dac51621622c3c197544ac08bf.gif" alt="KCSC image"> 와 6.0중 작은 값 이하

<img src="../../assets/9fd210501c0e6c1dd7d5164df5576ea7d038a88f5e114bf14db7e8dbdd6fc90a.gif" alt="KCSC image"> : 변단면 부재의 작은 단면에서부터의 거리 (mm)

<img src="../../assets/17b310bbf267e7dfe59ffcc3fc9c646038be794f88b30a91755443a355e60f14.gif" alt="KCSC image"> : 변단면 부재의 비지지길이 (mm)

##### 4.5.5.2 허용인장응력

(1) 변단면 인장부재의 허용인장응력은 4.3.2를 따른다.

##### 4.5.5.3 허용압축응력

(1) 변단면 압축부재의 허용압축응력 <img src="../../assets/05f9132cc4419b1b5def852f98d61288b7b00964e19008a1457b78fc8a5d54c4.gif" alt="KCSC image">는 유효세장비 <img src="../../assets/04ea4030a8162caab734b2c418482f68a77c45156ad0dd924c140f0395fc8795.gif" alt="KCSC image">에 따라 다음과 같이 산정한다.

① <img src="../../assets/8f33f52918ccf770407e04a16fd0de1c70ca26669d212ac2d0b44fc13d4cf3e0.gif" alt="KCSC image"> 인 경우

<img src="../../assets/34d02511f5a5bbbe647eb20be219f0b77d5c05e63c29c0b3a933406d727b5f6a.gif" alt="KCSC image">                  (4.5-22)

②  <img src="../../assets/0ff28aee4848e082ef610004b2e90388ae9ec3a6769a408f84c8d7613aa9cf32.gif" alt="KCSC image"> 인 경우

<img src="../../assets/9bec0c62f23daca809349673cccdbc5c2713f6f1a58325c7c6a6e8402c0f9141.gif" alt="KCSC image">                      (4.5-23)

여기서, <img src="../../assets/aed200e41831f527a7e103e0fce89b44d55dd8c8911fb3861306b69c127ead7e.gif" alt="KCSC image">: 약축 휨에 대해서는 <img src="../../assets/70dfee98baa16d58c542bd437e4a4a649b4ad073a31a97ddd47ec31e48314b97.gif" alt="KCSC image">이고, 강축 휨에 대해서는 <img src="../../assets/ba2cd89d1d0691be2ca50a873f100f892e19c3a839ec31d22bfdbb275def5e0e.gif" alt="KCSC image">

<img src="../../assets/95e53e8a7ea6a6b00d89117c1b192ac9543c544a9504a0df488a14a465763bc7.gif" alt="KCSC image"> : 등단면 부재의 유효길이계수

<img src="../../assets/ff8c36b4921be4083a545100860fad1c4843bf62632076b68b74dda8c0a91f8e.gif" alt="KCSC image">: 등단면 부재의 유효길이 (mm)

<img src="../../assets/5e30cd08d541db475db1b29909df741dc1eeb6501fe854d12e26dc9ca8f42519.gif" alt="KCSC image">: 이론적 해석에 의해 결정된 변단면 부재의 유효길이계수

<img src="../../assets/64d9e633842c0562023c1f60656c29c12efa42a04fb6b8717e62a103831e3649.gif" alt="KCSC image">: 변단면 부재의 작은 단면에서 강축에 대한 단면2차반경 (mm)

<img src="../../assets/598891faefcdeb68bc152b80875ad08b83bc6e21445efb7a73175058cd4680fe.gif" alt="KCSC image">: 변단면 부재의 작은 단면에서 약축에 대한 단면2차반경 (mm)

##### 4.5.5.4 허용휨응력

(1) 변단면부재의 허용휨응력 <img src="../../assets/0fec1dc3f037432a6336f92e84cc6d20ac5939c4a3160fda146c3a27b02b8b39.gif" alt="KCSC image">는 다음과 같이 산정한다.

① <img src="../../assets/3d7931196bee5b554f651e9bc49f66f84386686392f2ed62a827d932dbb313e3.gif" alt="KCSC image"> 인 경우

<img src="../../assets/228a9c0cd4393a2fbdaab60262454652dbd3d6de874124a55e0d260f8697c8d8.gif" alt="KCSC image">        (4.5-24)

②  <img src="../../assets/65266c91e91f7ce09f64f2423de7393991030b48099cdd4f71b2a1395e6b9a05.gif" alt="KCSC image"> 인 경우

<img src="../../assets/f1294ed7f10259a1304933faaf06c1a936a158c47c005e73a5a7f2a6cafa79f2.gif" alt="KCSC image">                  (4.5-25)

식 (4.5-24)와 (4.5-25)에서,

<img src="../../assets/26e0a008733c4879792a01c3cd54702d94658b79f182b1521ccfb459596db4cd.gif" alt="KCSC image">                    (4.5-26)

<img src="../../assets/9c117647de3793d2ac99a5ee976648b14e3484eb894141b636dc96ea5366dfc9.gif" alt="KCSC image">                    (4.5-27)

<img src="../../assets/ee8e708c1af8dbf8eb98be836030368445aaa5e257b63c8dbf8d33d28a9ae7d1.gif" alt="KCSC image">              (4.5-28)

<img src="../../assets/d8a2c669977f2161c59b5e0ef8e98d33dce29b93134323ce8c2be526fbd0c692.gif" alt="KCSC image">              (4.5-29)

여기서, <img src="../../assets/c1c5ceff78b6e52247bba9328eed7ab54c0a22df7e097a9f43437261f19a562c.gif" alt="KCSC image">:변단면 내 작은 단면에서 압축플랜지와 압축복부 부분의 1/3을 합한 단면의 복부 축에 대한 단면2차반경 (mm)

<img src="../../assets/c5fdbba3b0d24c9e8931df1f1e5bd1c413d2714775eb5a353bb86f7178340d4f.gif" alt="KCSC image">:압축플랜지의 단면적 (mm2)

③ 또한 <img src="../../assets/cacb53e7c7f727c7e514f088afa53e82a2fd7470032aaaaea8264e1064de80f2.gif" alt="KCSC image">는 다음과 같이 결정된다.

가. 연속 3구간으로 이루어진 부재에서 각 구간의 비지지길이가 거의 동일하고, 최대휨모멘트 <img src="../../assets/7b19eeb4cb526045a9b7313fa4dde7ccb072298de58b818c5b0624c22d3f0d65.gif" alt="KCSC image">가 가운데 구간에 존재하며 <img src="../../assets/0b53f4958e867c86914d51f07592bca98f6ca615a53685e0c1e6713baf8c8aa1.gif" alt="KCSC image">은 3구간 단부의 모멘트중 큰 모멘트일 때

<img src="../../assets/305e90ad1eae218dae698672e18293d4d77b25d812c14931fd09541505055b93.gif" alt="KCSC image">     (4.5-30)

나. 비지지길이가 거의 동일한 두 인접 구간 중 큰 단면을 갖는 구간에서 최대휨응력 <img src="../../assets/c7736636c9f8d664e1b91316fb451623999416c792bc6f84182fd4ef54a3d6ab.gif" alt="KCSC image">가 발생하고, <img src="../../assets/0f583a81c860e0a4a81593ba97d23a8682202fe345150e2f4b91cf58914641aa.gif" alt="KCSC image">은 부재의 2구간 중 작은 단부에서의 휨응력이면

<img src="../../assets/51ee8eb2b4e4df6a29fc5a0d5b54237f947b9b8230f663fb5b93884170b638c7.gif" alt="KCSC image">      (4.5-31)

다. 부재의 비지지길이가 거의 동일한 인접한 2구간 중 작은 단면의 단부에서 최대휨응력 <img src="../../assets/c7736636c9f8d664e1b91316fb451623999416c792bc6f84182fd4ef54a3d6ab.gif" alt="KCSC image">가 발생하고, <img src="../../assets/0f583a81c860e0a4a81593ba97d23a8682202fe345150e2f4b91cf58914641aa.gif" alt="KCSC image">은 부재의 2구간 중 큰 단면의 단부에서의 휨응력이면

<img src="../../assets/a1421da7e511e124ea53066ebd97a3f204ea8c7329d6937863b3256821e6deb9.gif" alt="KCSC image">      (4.5-32)

식 (4.5-30)~ (4.5-32)에서, 높이 변화율 <img src="../../assets/0e75079051b98e6941fc4bd2b2989a7b3ce6b3f0fefa0abf11b78fbcc22a6cd9.gif" alt="KCSC image">는 최대휨응력이 발생하는 비지지구간에서 산정한다. 또한 <img src="../../assets/205d5ceb8df37235ef529db0c2ed0e57c259e09aa22253fc62059e0329334a17.gif" alt="KCSC image">는 단곡률 휨의 경우 정(+)으로 하고, 복곡률 휨의 경우 <img src="../../assets/08ab3723fb8eea2b1bcc7f8d0b8ac7a8392148371dcf4801d3913fa878980f03.gif" alt="KCSC image"> 으로 한다. <img src="../../assets/52170e3ba516a489f83afcda0a632cead3669cec0ec17b5e32cc965c00beac05.gif" alt="KCSC image">은 단곡률 휨의 경우 정(+)으로 하고, 복곡률 휨의 경우 <img src="../../assets/52170e3ba516a489f83afcda0a632cead3669cec0ec17b5e32cc965c00beac05.gif" alt="KCSC image">는 부(-)로 한다. 또한 <img src="../../assets/9199470c3495dda4c9d12f5d3850d617dcbee5052a42574d325ca3ae60a03c17.gif" alt="KCSC image"> 이다.

라. 변단면부재 또는 구간의 작은 단부에 발생된 휨응력이 0일 때

<img src="../../assets/b5566917a298e31fd2fadd6e6dc0f3525ca85a16e07f7654cabbba31656788b8.gif" alt="KCSC image">                 (4.5-33)

여기서, 높이 변화율 <img src="../../assets/e9c0415e0d0060867f4f626ebebcb883e777e97f0ccc16cb35dd603c080df7db.gif" alt="KCSC image">는 휨응력이 0인 점에 인접한 구간에서 산정한다.

##### 4.5.5.5 허용전단응력

(1) 변단면부재의 허용전단응력은 4.5.3을 따른다.

##### 4.5.5.6 휨과 축력 조합

(1) 이 규정은 복부가 일정하게 변하는 변단면부재의 강축에 대하여 휨과 압축이 동시에 작용하는 경우에 적용한다.

(2) 휨과 압축이 동시에 작용하는 경우 다음 식 (4.5-34)와 식 (4.5-35)를 만족하여야 한다.

<img src="../../assets/4631b4ff22a764c16def1129f573700e796e75efef2d2de3ae143b177051cf1d.gif" alt="KCSC image">              (4.5-34)

<img src="../../assets/6a3c0f8a45fde88b5b5500de2493858717ffa672cfc8f21f6792f3678dcada24.gif" alt="KCSC image">                   (4.5-35)

(3) <img src="../../assets/8911464feca45f355101062a43d1a9fd72f97ae2983558b9ac70e834e04c6f84.gif" alt="KCSC image">인 경우에는 식 (4.5-34)와 식 (4.5-35) 대신에 다음 식 (4.5-36)을 적용할 수 있다.

<img src="../../assets/2d0858591f832265bcaf7cc438350b338e257bbc88cf37046108a828313d7378.gif" alt="KCSC image">                    (4.5-36)

여기서, <img src="../../assets/714bf7dce2303135d8d0ef2e623868fe5d06dfe6893b7e136a6aae2a444083f4.gif" alt="KCSC image"> : 휨모멘트가 없는 경우 허용압축응력 (MPa)

<img src="../../assets/cf87d79f0309c8d0fa68f3c99a68f996d94aa36cab520f26f4b28e00d9364364.gif" alt="KCSC image"> : 압축력이 없는 경우 허용휨응력 (MPa)

<img src="../../assets/7ded4960085068493cb0a20e8d15fd7444f515a07f1ee8d3e255593cfab489de.gif" alt="KCSC image">

<img src="../../assets/78f7a4866bcab4285a04febf618886cd15b65d3ece36164941d1ea03203e5b87.gif" alt="KCSC image"> : 비지지길이 (mm)

<img src="../../assets/6f7d75bbe95fc8bf297a47d00b5f5c1033d6598f6c39d516ea4d65a7e0d2d95c.gif" alt="KCSC image"> : <img src="../../assets/78f7a4866bcab4285a04febf618886cd15b65d3ece36164941d1ea03203e5b87.gif" alt="KCSC image">에 해당하는 작은 단부에서의 단면2차 반경 (mm)

<img src="../../assets/d796c91f666c1ad1aebe46bd1fea0473b8b5f778f149bd73c52d5e49fae80cb6.gif" alt="KCSC image"> : 비지지 구간에서 최소 단면에서의 압축응력  (MPa)

<img src="../../assets/32cd2276400f2cc919f45bc92e1b0e33d9fa3991cdb3f098ba218b4e5efbbf0a.gif" alt="KCSC image"> : 비지지 구간에서 최대 단면에서의 휨응력 (MPa)

① 단곡률 휨을 일으키는 양단부 모멘트가 작용하고 양단부의 휨모멘트 크기가 거의 비슷할 경우

<img src="../../assets/c1480f76a2e1906d910a19bb3a7dd490de3be87014e1a74aa8d8af29a3b9a6c7.gif" alt="KCSC image">             (4.5-37)

② 부재의 비지지 구간내 작은 단면의 단부에서 생기는 휨모멘트가 0일 경우

<img src="../../assets/a1c5940c43f9cc162f8fa91e88e412101aa985d9d06bdedd35a719480c578168.gif" alt="KCSC image">             (4.5-38)

(4) <img src="../../assets/268f1c5e1c189bd8c327af27c5c503daaa262e028de907d444f7091646fc48ea.gif" alt="KCSC image"> 이고 조합응력을 전 구간에 걸쳐 점진적으로 검토할 경우에는 식 (4.5-34)와 식 (4.5-36)에서 <img src="../../assets/7122e0b5c7b9a0b9aee8295f85be9abd6a236bd21658bfb21e55c3300b8c4173.gif" alt="KCSC image">대신에 <img src="../../assets/80b8dac66f12205aa6dbb6ab250a243d77a117cddea8f42345f3b5268db33792.gif" alt="KCSC image">, <img src="../../assets/bdc99a7c85b2cd828fcac09d1edc8f80c359a5cf4a17d984b904b998c91a9c6d.gif" alt="KCSC image"> 대신에 <img src="../../assets/603bed44c35399f5f8c661ed963344a0b2a3e793bdf96ab17d47f1bc25cef477.gif" alt="KCSC image">를 적용할 수 있다.

#### 4.5.6 플레이트 거더

##### 4.5.6.1 일반규정

(1) 플레이트 거더는 H형 단면의 보로서 <img src="../../assets/a0e2bddb2fdd1fcf854f61e240e3257c8eefb38824e4bb5eaf7900e691ef61cb.gif" alt="KCSC image"> 인 경우에 적용한다.

(2) 허용전단응력과 중간보강재 설계에 대해서는 4.5.3와 4.5.4의 해당하는 항을 적용하고, 인장역작용을 고려하는 경우 4.5.6.3과 4.5.6.4를 적용한다.

(3) 복부의 판폭두께비의 상한값은 보강재 간격 <img src="../../assets/76633ef61840863ddad2ea0d4eecfe89d69782f1e45b66692c5193d0db0c0d47.gif" alt="KCSC image">에 따라 다음과 같이 산정한다.

① 중간 보강재가 없는 경우 또는 <img src="../../assets/148248913969e3b4153ee6421c5dc3f4a93cfb0f75fa34ffa9c9bf1d11749145.gif" alt="KCSC image">  인 경우

<img src="../../assets/53db80b31268316aac04806c86fc55255ac9565159b50c9f066377919afe2df1.gif" alt="KCSC image">                  (4.5-39)

② <img src="../../assets/5ece1ac8342216847b7a58ed3e9591b3b54212d9805e00266224d67760f98ee5.gif" alt="KCSC image"> 인 경우

<img src="../../assets/f9b0a47ddccf314137e7f3d0e04d7916f548703ebc0ddee94559218e7ee635c9.gif" alt="KCSC image">                       (4.5-40)

##### 4.5.6.2 허용휨응력

(1) 복부판의 판폭두께비가 <img src="../../assets/ab3ebbf6818a1b03fd2b2fda92531a5206c73f851b4cacc93fd8338e556b523f.gif" alt="KCSC image">를 초과하는 경우에 압축플랜지의 최대허용휨응력 <img src="../../assets/0bc5c379ba0fc67e381b0a000509fcd51100773c75a1562bf64875580ea3ea84.gif" alt="KCSC image">는 다음 식 (4.5-41)의 값을 초과하지 않아야 한다.

<img src="../../assets/0ec25bc5b15b04ec0ada42247ebb203ca214e711cb0917a2126dddf480871035.gif" alt="KCSC image">                     (4.5-41)

여기서, <img src="../../assets/57e56b11cb3310a84d1796933432a485aab57dc5196500928f7d80b1579ad287.gif" alt="KCSC image">4.5.2에서 산정된 허용휨응력 (MPa)

<img src="../../assets/5bed0f39b70e379c37b2512b74b6a23fde7cd47c167c9b917a09d7a019f21847.gif" alt="KCSC image">

<img src="../../assets/a718ef55223ee87b3e113e4b2e3bf7cacfaa7509c22bbd388d28d285642b8e6c.gif" alt="KCSC image">

(하이브리드보가 아닌 경우 <img src="../../assets/b7dd51173e414b5a197f18ee1452436550bd9a681c4193e66d196b11316c212f.gif" alt="KCSC image"> 로 한다.)

<img src="../../assets/5b7baaf3f4eeb60f8edab0d3b7a1fe46afe4a10cdda57dc2134b5d78e5ffe311.gif" alt="KCSC image"> : 복부판의 단면적 (mm2)

<img src="../../assets/3b4c678cbe289577680973c99d4c054195640b28a35c08f714244c982d9565bc.gif" alt="KCSC image"> : 압축 플랜지 단면적 (mm2)

<img src="../../assets/81fb5df5dabf389dcb02a37a941b85168d4bd700fe7a57178cbcb4da2d2cee6f.gif" alt="KCSC image">

##### 4.5.6.3 인장역 작용을 이용한 허용전단응력

(1) (2)항의 경우를 제외하고 복부판의 평균전단응력 <img src="../../assets/9d4e335044064be9fbf9ffba5baff60b88e7b8e81d7277242a1b8bdcf374d486.gif" alt="KCSC image">는 식 (4.5-19)의 값을 초과할 수 없다.

(2) 하이브리드거더가 아닌 일반거더에서 중간보강재가 4.5.6.4의 규정을 만족시키고 <img src="../../assets/033bb7f7988a3969550404b74749c1a478c320cec1f3161462787e43eaf4e422.gif" alt="KCSC image">≤1.0 일 경우에는 식 (4.5-19)의 허용전단응력 대신에 인장역 작용을 고려한 다음 식 (4.5-42)를 적용할 수 있다.

<img src="../../assets/9b4c4c4eb30e0a6b1afdb81b9b7e89c08f8fe132459063f2d1f6bac5a055d857.gif" alt="KCSC image">        (4.5-42)

##### 4.5.6.4 중간 보강재

(1) 중간 보강재는 4.5.4 규정을 만족하여야 한다.

(2) 인장역 작용을 이용하여 단부 패널, 큰 구멍이 있는 패널, 큰 구멍이 있는 패널의 인접패널 등을 설계하는 경우 <img src="../../assets/9d4e335044064be9fbf9ffba5baff60b88e7b8e81d7277242a1b8bdcf374d486.gif" alt="KCSC image">의 값은 식 (4.5-19) 이하이어야 한다.

(3) 복부판와 보강재를 접합하는 볼트의 중심간격은 300 mm 이하이어야 하고, 단속 필렛용접을 할 경우에 용접부의 순거리는 복부판 두께의 16배 이하이고 250 mm 이하로 한다.

(4) 복부판 중심축에 대한 양면 보강재 또는 단일 보강재의 단면2차모멘트 <img src="../../assets/dcf16cc1bb868eb7e8aae42a3ff1e7de1b846a4317fb643931abdeeeca079dd6.gif" alt="KCSC image">는 다음의 식 (4.5-43)을 만족하여야 한다.

<img src="../../assets/4ea31f377755a1b85b740bcd3ee4511d6fed22bb9985476d74eb8e43dc0aa9f0.gif" alt="KCSC image">                        (4.5-43)

(5) 식 (4.5-42)에 의해 간격이 설계된 중간보강재의 전체 단면적(양면일 경우 총단면적) <img src="../../assets/bc1ba5954affa07dcebb58696901cc1b4f03fc50de60400fc36534106c7aee03.gif" alt="KCSC image">는 다음 식 (4.5-44)을 만족하여야 한다.

<img src="../../assets/fcd570d13ce3f07b0d05c4cb59690efe392744af1c5901342f92fd1fb464d9d8.gif" alt="KCSC image">          (4.5-44)

여기서, <img src="../../assets/770357fb95fd5051333c5a533e4496a1470cab8b4959dee94899faae5e716e17.gif" alt="KCSC image">, <img src="../../assets/daa954b20c2888afdd64dc0895cdeea9ecc2b77a641b03af9d3bd279805534d0.gif" alt="KCSC image">, <img src="../../assets/0a33f6c705f728e2a7b818c021ef99aae6a70a9a1c1895c66d1e5df8e62b377d.gif" alt="KCSC image">, <img src="../../assets/c4dcb51e46e01d4b56d5b026178db3dc22fd602be4ec63a75e41696f49a28890.gif" alt="KCSC image"> 는 4.5.3을 참조

<img src="../../assets/473315ac9a36c86a41a44317a49ab183bbdd671cbb34f7d6efdac52c07f1a019.gif" alt="KCSC image"> = 보강재의 항복강도에 대한 복부판의 항복강도의 비

<img src="../../assets/6d3803f803478921b812bb79cb571130c0cd12504b772fe98920ecf3e0485a25.gif" alt="KCSC image"> = 1.0 : 양면 보강재

1.8 : 단일 ㄱ형강 보강재

2.4 : 단일 플레이트 보강재

패널의 전단응력 <img src="../../assets/9d4e335044064be9fbf9ffba5baff60b88e7b8e81d7277242a1b8bdcf374d486.gif" alt="KCSC image">가 식 (4.5-42)의 값보다 작으면 전체 단면적 <img src="../../assets/bc1ba5954affa07dcebb58696901cc1b4f03fc50de60400fc36534106c7aee03.gif" alt="KCSC image">를 비례식으로 감소할 수 있다.

(6) 식 (4.5-42)에 의해 설계된 중간 보강재는 전체 전단력(단위길이당 전단력)을 전달하기 위해 연결되는데, 단일 또는 양면 보강재의 단위길이당 힘(N/mm)의 값이 식 (4.5-45)을 초과하여야 한다.

<img src="../../assets/09ec5cbf09b3402a25519e7b6e44d9d82aa1e3b0487228e26c80482bc42705f0.gif" alt="KCSC image">                     (4.5-45)

단, 인접패널의 최대전단응력 <img src="../../assets/9d4e335044064be9fbf9ffba5baff60b88e7b8e81d7277242a1b8bdcf374d486.gif" alt="KCSC image">가 식 (4.5-42)의 허용치보다 작도록 같은 비율로 전단전달은 감소시킬 수 있다. 그러나, 집중하중이나 반력을 복부판에 전달하기 위한 중간 보강재의 용접은 하중이나 반력 이상을 지지하여야 한다.

(7) 중간 보강재에 집중하중이나 반력이 작용하지 않아서 지압내력이 필요하지 않으면 인장플랜지와 만나는 중간 보강재는 인장플랜지에 연결하지 않아도 된다. 중간 보강재와 복부판의 용접은 복부판와 플랜지의 용접단으로부터 복부판두께 (<img src="../../assets/f4807a2977e75d8248cd2b1f590b4917e4c7421d41c28d8fe5a240af0a479711.gif" alt="KCSC image">)의 4~6배 사이에서 끝을 낸다. 단일 보강재의 경우에는 플레이트의 비틀림에 의한 들림현상을 방지하기 위해 압축플랜지와 연결한다. 횡가새가 한쪽 또는 양쪽의 보강재에 설치될 경우에는 플랜지 응력의 1％를 가새가 부담하도록 하기 위해 보강재와 플랜지를 연결한다.

##### 4.5.6.5 전단과 인장응력의 조합

(1) 인장역작용을 이용하기 위해 식 (4.5-42)에 의해 설계된 플레이트거더의 복부판에서 모멘트에 의한 휨인장응력 <img src="../../assets/9604c9569a2c0134cace6504deabd99782c4bbdf9648e365249e0376325d02ce.gif" alt="KCSC image">는 0.60<img src="../../assets/d46e59fd3beb05e8b597640a7bf1495831e2355c5cf935e1e68ebe23fd9b22be.gif" alt="KCSC image"> 이하이어야 하고 다음 식 (4.5-46)를 만족하여야 한다.

<img src="../../assets/c8ac3a61a57dc15004740b180ca60587a63375555cb168341a3d11ac0922e06b.gif" alt="KCSC image">                 (4.5-46)

여기서, <img src="../../assets/ddf1b8e0b76fc93aea5052db5e9226b9928de18f7078b9caa6a0058d69e24efa.gif" alt="KCSC image"> : 복부판 평균전단응력 (복부판 단면적으로 나눈 전단응력)

<img src="../../assets/3809c126c18c1014801de6ce56fd223332153f43d5bf8a61b7016bb3ff3adc57.gif" alt="KCSC image"> : 식 (4.5.42)에 의한 복부판 허용전단응력

#### 4.5.7 집중하중을 받는 플랜지 및 복부판

(1) H형 단면재에서 한쪽 플랜지에 수직이며 복부판에 대하여 대칭인 집중하중을 받는 경우에 플랜지 및 복부판은 플랜지의 국부휨, 복부판의 국부항복, 복부판 크립플링, 복부판 횡좌굴에 대하여 4.5.7.1, 4.5.7.2, 4.5.7.3, 4.5.7.4에 의해 설계한다.

(2) 양측의 플랜지에서 집중하중을 받는 경우에 복부판은 복부판 국부항복, 복부판 크리플링 및 복부판의 압축좌굴에 대하여 4.5.7.2, 4.5.7.3, 4.5.7.5에 의해 설계한다.

(3) 집중하중이 작용하는 점에서 복부판의 양측에 있는 1쌍의 보강재 높이가 작용면으로부터 단면높이의 1/2 이상이면 4.5.7.1 및 4.5.7.2의 검토를 하지 않아도 된다.

(4) 큰 전단력을 받는 기둥의 복부판은 4.5.7.6에 의해 설계한다.

(5) 보강재의 설계는 4.5.7.7에 따른다.

##### 4.5.7.1 플랜지의 국부휨강도

플랜지의 두께가 식 (4.5-47)보다 작을 때, 인장플랜지 반대쪽에 1쌍의 보강재를 배치한다.

<img src="../../assets/c3a01c5f38f2e7f0db86d64f673bc6aca22344ad947478c4184d9227d8a55cae.gif" alt="KCSC image">                        (4.5-47)

여기서, <img src="../../assets/3def351bfabdd24a35e7271492f282328772f72659476dffd5de7e1a7cf402af.gif" alt="KCSC image">: 기둥의 항복강도 (MPa)

<img src="../../assets/beda065300e82d0522217843cda955cae8553bb6f5cf0ac6c4becabd1fa6dd05.gif" alt="KCSC image">: 플랜지 또는 모멘트 접합판에 의하여 전달되는 힘(N)으로, 활하중과 고정하중만에 작용할 경우는 5/3을 곱하고, 활하중과 고정하중에 풍하중 또는 지진하중이 부가될 때는 4/3을 곱한다.

단, 플랜지 단면에 하중을 전달하는 부재의 폭이 플랜지 폭 <img src="../../assets/cb30c2af02cee0824c46991c9b26259257bccd251275f39290201b1d614dc73b.gif" alt="KCSC image">의 0.15배 이하이면 식 (4.5-47)의 검토는 필요하지 않다.

##### 4.5.7.2 복부판의 국부항복강도

(1) 집중하중에 의한 복부판 필렛 선단부의 압축응력이 <img src="../../assets/031b820f4233acd3f023aa25fe317fcdf86249da9411a01dfe88282dbad0cba5.gif" alt="KCSC image">를 초과하면 보강재를 배치한다.

(2) 인장 또는 압축 집중력의 작용점이 부재 단부에서 부재 높이 <img src="../../assets/83798c9cc232ff69dcaab0c1d3de1b9376e16bdb6dc2e8327d9f2de008410316.gif" alt="KCSC image">이상 떨어져 있을 때

<img src="../../assets/881fa028c5387c0e721c3bdae198286741ea404baf640fd2458026e6975ba8f1.gif" alt="KCSC image">                   (4.5-48)

(3) 상기 집중력의 작용점이 부재 단부에서 부재 높이 보다 작은 거리에 있을 때

<img src="../../assets/4749805e6544f8dbda1f83ae94000c618dbbef8a12e0cbfbcb4378e65bdd6a25.gif" alt="KCSC image">                  (4.5-49)

여기서, <img src="../../assets/8293a687aeebde99fce93c1db0a537529f3b7ca232d0a74087bfc7ea09bc9b4f.gif" alt="KCSC image"> : 집중력 또는 반력 (N)

<img src="../../assets/a996d35409fdfea58ad96eb023cd46c6a07e47f5b5ffd36ac5291a06247b5d1c.gif" alt="KCSC image"> : 플랜지 표면에서 복부판 필렛 선단까지의 거리 (mm)

<img src="../../assets/1d02effc8152e8346fa54681efd468643da8bb8992712200460af614030a1611.gif" alt="KCSC image"> : 집중력이 작용하는 폭 (단부 반력인 경우 <img src="../../assets/1df557d14ddd06dd77465ff1a204c67fe4c3c67e2a0057f1651280aace506bd2.gif" alt="KCSC image">이상의 값) (mm)

<img src="../../assets/a5084d7e6bfacf906975c9b6c0e9a204f5fbb4c0449ffc116aa5373c504d9079.gif" alt="KCSC image"> : 복부판의 두께 (mm)

##### 4.5.7.3 복부판의 크립플링강도

(1) 압축력이 다음 제한값을 초과할 때 집중력을 받는 복부판에 보강재를 배치한다.

① 집중력이 재단에서 <img src="../../assets/a646ca33aaaf7eb0bafd38034cd4b9f952ffe865caed5ec11cb68e442100de17.gif" alt="KCSC image"> 이상 떨어진 위치에서 작용할 때

<img src="../../assets/91b6aad493de5b60fa95cc1028c12331f8503e02272b8474517c2be727e458c2.gif" alt="KCSC image">            (4.5-50)

② 집중력이 재단에서 <img src="../../assets/a646ca33aaaf7eb0bafd38034cd4b9f952ffe865caed5ec11cb68e442100de17.gif" alt="KCSC image"> 미만 떨어진 위치에서 작용할 때

<img src="../../assets/bf2a398d38d4f23190b27cf7e999af299a359b4b44e04f80f91fc1850be5d490.gif" alt="KCSC image">            (4.5-51)

여기서, <img src="../../assets/bf2dd0f1c57bf87418e8165a78fd7ac728f5ad66f837c769de09182b47d97288.gif" alt="KCSC image">: 복부판의 항복강도 (MPa)

<img src="../../assets/a9b5e5b5767c12e7376c5c94f0c97e66e49022aa39af7fd6de64e8e34761804b.gif" alt="KCSC image">: H형 단면재의 전체 높이 (mm)

<img src="../../assets/e693cf1e34a980ee9bf2c192546f5f154da2a1fee97b036cecece204bab12367.gif" alt="KCSC image">: 플랜지의 두께 (mm)

(2) 보강재의 길이가 복부판 높이 1/2 이상이면, 식 (4.5-50)과 식 (4.5-51)의 검토는 필요하지 않다.

##### 4.5.7.4 복부판의 횡좌굴강도

(1) 집중 압축하중을 받는 부재가 보강재 또는 가새에 의해 플랜지의 횡방향 이동이 구속되어 있지 않고 압축력이 다음의 제한값 <img src="../../assets/430433248d8cb997e9f2d3252fa2bfe58efd661148b276bbaf301ffcd00ecf49.gif" alt="KCSC image">을 초과할 때, 복부판에 지압형 보강재를 설치한다.

① 하중을 받는 플랜지가 회전에 대해 구속되어 있고 <img src="../../assets/9c6baf11412f1b51015c5f19769ddf5f81e7eec49b197e98208d770678df67d9.gif" alt="KCSC image">가 2.3미만일 때

<img src="../../assets/76271404a32615dcaa803c02c93cea75f5a1e196b5612f0d53813bc435c495b6.gif" alt="KCSC image">               (4.5-52)

② 하중을 받는 플랜지가 회전에 대해 구속되어 있지 않고 <img src="../../assets/9c6baf11412f1b51015c5f19769ddf5f81e7eec49b197e98208d770678df67d9.gif" alt="KCSC image">가 1.7미만일 때

<img src="../../assets/8ca51b7a34c4e54ad706dbbe9bef88c83e2a773122e8bfc0b1da14390b802ea3.gif" alt="KCSC image">                (4.5-53)

여기서, <img src="../../assets/7143c71b94ea4a16e3385cf596ff859cae36e50a19bbe570c065df06c191af22.gif" alt="KCSC image">  : 하중점에서 각 플랜지의 횡방향 비지지길이 (mm)

<img src="../../assets/cb30c2af02cee0824c46991c9b26259257bccd251275f39290201b1d614dc73b.gif" alt="KCSC image"> : 플랜지의 폭 (mm)

<img src="../../assets/715d4a8c333891cef2f141b6640bb7181dd3a206a5aded954481fea57e13b51a.gif" alt="KCSC image"> : 필렛 부분을 공제한 복부판의 순 높이(mm)

(2) 다만, <img src="../../assets/9c6baf11412f1b51015c5f19769ddf5f81e7eec49b197e98208d770678df67d9.gif" alt="KCSC image">의 값이 2.3 또는 1.7을 초과하거나 복부판가 등분포하중을 받는 경우 식 (4.5-52) 또는 식 (4.5-53)의 검토는 필요하지 않다.

##### 4.5.7.5 복부판의 압축좌굴강도

(1) 필렛 반경을 감한 복부판의 순높이 <img src="../../assets/92573a3cfd1039a5bcfb3f82a8ddef9b81b35120012e17944deb0556780ac9f8.gif" alt="KCSC image">가 식 (4.5-54)보다 큰 경우, 양쪽 플랜지에 집중력을 받는 비보강 복부판에 대하여 1개 또는 1쌍의 보강재를 압축플랜지 반대편에 배치한다.

<img src="../../assets/ec1bab34be59b37bbd4af6a1a6f822a9b246e164fb092a7fb9b6297dfe41de77.gif" alt="KCSC image">                     (4.5-54)

여기서, <img src="../../assets/beda065300e82d0522217843cda955cae8553bb6f5cf0ac6c4becabd1fa6dd05.gif" alt="KCSC image"> : 접합부에서의 보 플랜지의 내력(N)

<img src="../../assets/1ccdc4f027374261b6dd5b31430b2e59935c021d50d32292e2ba1ad57bc7e0a6.gif" alt="KCSC image"> : 기둥 복부판의 두께 (mm)

<img src="../../assets/15d31da51b3e857e59e7dbec4a2cb57e85302c0672c0b3b1c701f84a0c49eaf9.gif" alt="KCSC image"> : 기둥의 항복강도 (MPa)

##### 4.5.7.6 패널영역의 전단강도

(1) 큰 전단력을 받는 패널영역의 경우, 패널영역의 허용전단응력은 4.5.3에 따라 산정한다.

(2) 패널영역의 전단응력은 다음 식에 따라 산정한다.

<img src="../../assets/7179c46a47226feb6d8967efaff4bcc7ad1f0c35d8f4fd11b09a2f3a00947fed.gif" alt="KCSC image">                (4.5-55)

여기서, <img src="../../assets/92b614d8c0da4c84589769fb574e7838dc49e0530795089bd65034e01e4dd753.gif" alt="KCSC image">

<img src="../../assets/ac12ba5b9383db58499bdf8b2183a6bdd14ef36cb4a4310e83faeaf2e3493e07.gif" alt="KCSC image"> : 기둥단면의 높이  (mm)

<img src="../../assets/221b17e92304b5071613399cfd60d2eebd77ee3671bc4f77681c75f64f782ecb.gif" alt="KCSC image"> : 기둥 단면의 복부판 두께 (mm)

<img src="../../assets/c1a10a823d4aac3727d9ca99cd2626ff1edd3220e637b94bcc4ccc8b3465134f.gif" alt="KCSC image">  : 양단보의 휨모멘트 (N·mm)

<img src="../../assets/6eb6fc2d3791892f194c7ac8f63029f51ff5b7ed519ab7ba7d3b07b166d12286.gif" alt="KCSC image"> : 보의 높이 (mm)

<img src="../../assets/c637465423ed1c02d0d1e3033542ee84e62bbc5d5915ad00182aab3684194161.gif" alt="KCSC image"> : 보 플랜지의 두께 (mm)

<img src="../../assets/16d7ec70b6b04628e572c04f7186e2909db47d7626c3aacae4d9e25eafe9f1ca.gif" alt="KCSC image"> : 기둥의 전단력 (N)

##### 4.5.7.7 집중하중이 작용하는 부분의 보강재

(1) 보 또는 기둥의 중간부에 집중력이 작용하는 점 또는 보 단부에서는 필요시 4.5.7.1~4.5.7.5에 따라 복부판의 양측에 한 쌍의 보강재를 배치한다.

(2) 4.5.7.1, 4.5.7.2 또는 식 (4.5-56)에 따라 보강재가 필요한 경우, 다음의 경우를 제외하고 보강재의 길이를 복부판 높이의 절반보다 길게 할 필요가 없다. 4.5.7.3과 4.5.7.5에 따라 보강재를 산정하는 경우, 복부판 높이 전체에 한 쌍의 보강재를 배치하고, 부재 중간(복부판 유효폭 25 <img src="../../assets/f4807a2977e75d8248cd2b1f590b4917e4c7421d41c28d8fe5a240af0a479711.gif" alt="KCSC image">) 및 단부(복부판 유효폭 12 <img src="../../assets/f4807a2977e75d8248cd2b1f590b4917e4c7421d41c28d8fe5a240af0a479711.gif" alt="KCSC image">)의 보강재는 ＋자형 단면으로서 유효좌굴길이 <img src="../../assets/463d40513c2c7d4523e2675948ebde4910d788fa036e20dca3edcae208818e55.gif" alt="KCSC image">의 압축부재로 4.4.3에 따라 설계한다.

(3) 플랜지에 수직으로 작용하는 힘이 인장력인 경우, 보강재는 집중력을 받는 플랜지에 용접한다. 플랜지에 수직으로 작용하는 힘이 압축력의 경우, 보강재는 집중력을 받는 플랜지에 밀착시키거나 용접한다.

<img src="../../assets/ba96b824ecfbef3adb8d48b6a592bbfd19293fdf9b85e80825872b5e1064e72b.gif" alt="KCSC image">               (4.5-56)

여기서, <img src="../../assets/44be33ea040629a5424bc78d48cc06f4f66e1e6771a1ae1c152ccd55ddf59601.gif" alt="KCSC image"> :   보강재 항복강도 (MPa)

<img src="../../assets/1df557d14ddd06dd77465ff1a204c67fe4c3c67e2a0057f1651280aace506bd2.gif" alt="KCSC image">   :   기둥플랜지 표면에서 복부판 필렛 선단까지의 거리 (mm)

<img src="../../assets/4928b356f493c8731887fbcc3b3cb0bcc1cbf4af5d7c6d254d2438d0493b655d.gif" alt="KCSC image">   :   집중력을 전달하는 플랜지 또는 접합판의 두께 (mm)

(4) 보 단부 접합에서 플랜지 또는 모멘트 접합판을 H형단면 기둥의 플랜지에 용접할 때, 식 (4.5-56)의 단면적<img src="../../assets/bc1ba5954affa07dcebb58696901cc1b4f03fc50de60400fc36534106c7aee03.gif" alt="KCSC image">가 양(＋)이면 그 이상의 값을 갖는 기둥의 복부판 보강재 1쌍을 배치한다.

(5) 4.5.7.1, 4.5.7.4 및 식 (4.5-56)에 의한 보강재는 다음 기준에 따른다.

① 각 보강재의 폭과 기둥 복부판 두께 1/2의 합은 집중력을 전달하는 플랜지폭 또는 판폭의 1/3 이상으로 한다.

② 보강재의 두께는 집중력을 전달하는 플랜지 또는 판 두께의 1/2 이상으로 한다.

③ 기둥 복부판에 용접된 보강재는 기둥 불균형모멘트에 의해 유발되는 힘을 전달하도록 크기를 정한다.

### 4.6 조합력을 받는 부재

#### 4.6.1 일반규정

(1) 이 절은 축력과 휨모멘트를 받는 1축 또는 2축 대칭인 단면재에 적용한다.

#### 4.6.2 축압축과 휨

(1) 축압축과 휨을 함께 받는 부재는 다음 식 (4.6-1)과 식 (4.6-2)를 만족하여야 한다.

<img src="../../assets/d875f183969d6e249bc0f8cef860b423feaf6add2b59fbbdbaa2cfddad12f781.gif" alt="KCSC image">           (4.6-1)

<img src="../../assets/ad14c4c5f7281bce818af21ec8fbf96de90eaf60f4e867fbd890307bd02fb8da.gif" alt="KCSC image">                   (4.6-2)

(2) 다만, <img src="../../assets/32e3461e2492e98c8fd40cfc3ebbb48e0538dbfa8ef4f844510d2b56eebadff8.gif" alt="KCSC image"> 일 경우 식 (4.6-1)과 식 (4.6-2) 대신에 식 (4.6-3)을 적용할 수 있다.

<img src="../../assets/21cbdb47a0280c769d92034a7c55d65ff75e024dc77af8d0de86b6823d128230.gif" alt="KCSC image">                    (4.6-3)

여기서, <img src="../../assets/cf7729701c3823d51f6ad0b7c01de0ef40c5e14809e234b25a88b48d678fb9f0.gif" alt="KCSC image"> : 압축력만이 존재할 때의 허용압축응력 (MPa)

<img src="../../assets/a076c37fc192e3150f47df9ea36060f0b465eeca31b42173cc995f771a7aa541.gif" alt="KCSC image"> : 휨모멘트만이 존재할 때의 허용휨응력 (MPa)

<img src="../../assets/25c8f235d788737947b6288dbc1035ac2766ca0628a93425a9d46180b820e6e9.gif" alt="KCSC image"> = <img src="../../assets/1f6c373fb85991eb11b66d686cc2f2cb84c3b013bc354dca9bd5251ee92f8a15.gif" alt="KCSC image"> : 안전율을 포함한 오일러 좌굴응력 (MPa)

<img src="../../assets/78f7a4866bcab4285a04febf618886cd15b65d3ece36164941d1ea03203e5b87.gif" alt="KCSC image"> : 휨부재의 비지지길이 (mm)

<img src="../../assets/613f3dfc4c093c994dafc53df4e919199baf20dca4fd6c477d790c9545b44cc7.gif" alt="KCSC image"> : <img src="../../assets/78f7a4866bcab4285a04febf618886cd15b65d3ece36164941d1ea03203e5b87.gif" alt="KCSC image">에 대응하는 단면2차반경 (mm)

<img src="../../assets/49d8a4e22320dcf1a3fee8f02489112f75379c24ed27d246dac6009883acf00f.gif" alt="KCSC image"> : 좌굴길이계수

<img src="../../assets/fb1a44f63e0cb9571b4d900dceddd4c80ba3f0181057d2d191321632d4289186.gif" alt="KCSC image"> : 축압축응력 (MPa)

<img src="../../assets/1d5fa65fd027c82841b5c1adc1a8a82223790eb36acfb5c86239406738a4f1fb.gif" alt="KCSC image"> : 휨압축응력 (MPa)

<img src="../../assets/c76f25b3cda14c8f2b07c074287f8e2547f95c625806fc6d6234776ce4d8b18f.gif" alt="KCSC image"> :  1) 휨면 내에서 절점의 이동이 구속되고, 그 지지점 사이에 수평하중을 받지 않는 골조 내에서 구속된 압축부재의 경우 : <img src="../../assets/f348ae53c4523c9407484fcb0d84f2e7c1c005619cbfae0eae3de9698f7a05c7.gif" alt="KCSC image">

여기서, <img src="../../assets/3a8462ff4e0b5c14f9746d0970f9478ec59dd2d563daf431efb623c4d80eee2a.gif" alt="KCSC image">는 휨면 내에서 구속되지 않은 부재 양단부 모멘트 중 큰 단부모멘트에 대한 작은 단부모멘트의 비율이다. 그리고<img src="../../assets/3a8462ff4e0b5c14f9746d0970f9478ec59dd2d563daf431efb623c4d80eee2a.gif" alt="KCSC image">의 부호는 부재가 단곡률 휨인 경우 부(-), 복곡률 휨인 경우 정(+)이다.

2\) 하중면 내에서 절점 이동이 구속되어 있고, 그 지지점 사이에 수평하중을 받는 골조 내의 압축부재에 대해서 <img src="../../assets/c76f25b3cda14c8f2b07c074287f8e2547f95c625806fc6d6234776ce4d8b18f.gif" alt="KCSC image">의 값은 엄밀한 해석에 의하지 않는 경우 다음 값을 따른다.

단부회전이 구속된 부재의 경우 : <img src="../../assets/c76f25b3cda14c8f2b07c074287f8e2547f95c625806fc6d6234776ce4d8b18f.gif" alt="KCSC image"> = 0.85

단부회전이 구속되지 않은 부재의 경우 : <img src="../../assets/c76f25b3cda14c8f2b07c074287f8e2547f95c625806fc6d6234776ce4d8b18f.gif" alt="KCSC image"> = 1.00

#### 4.6.3 축인장과 휨

(1) 축인장과 휨을 함께 받는 부재는 다음 식 (4.6-5)를 만족하여야 한다.

<img src="../../assets/e2d53565f2dfe2cb13ab28091468967f1f5b5642443ee225a063285a7bef28a3.gif" alt="KCSC image">                     (4.6-5)

여기서, <img src="../../assets/456c08bd03a723173937ea3336e064a2c06687bcaf30c2d3e19e169f14631c08.gif" alt="KCSC image"> : 허용인장응력 (MPa)

<img src="../../assets/432bde7f8f1d05534846bade3f0ca5b5c76380e2b2d39cd3135c48bf7b09a8be.gif" alt="KCSC image"> : 축인장응력 (MPa)

<img src="../../assets/1d5fa65fd027c82841b5c1adc1a8a82223790eb36acfb5c86239406738a4f1fb.gif" alt="KCSC image"> : 휨인장응력 (MPa)

### 4.7 합성부재

#### 4.7.1 일반규정

##### 4.7.1.1 적용범위

(1) 이 절은 압연형강, 용접형강, 조립형강이 구조용 콘크리트와 함께 거동하도록 구성된 합성기둥과 합성보에 적용한다.

##### 4.7.1.2 골조해석 기본사항

(1) 합성부재 및 접합부의 내력 산정을 위해서는 작용하중 단계마다 적용되는 유효단면을 적절히 고려하여야 한다.

(2) 합성기둥의 압축강성과 휨강성은 정확한 계산에 의하지 않을 경우, 철근 단면을 제외한 콘크리트의 전체 단면과 강재 단면만의 완전합성으로 환산하여 환산단면적과 환산단면2차모멘트를 계산할 수 있다.

(3) 연속합성보의 휨강성 산정에서 환산단면2차모멘트 값은 정모멘트 구간의 값으로 사용하며, 보의 경간 전체에 대해서 균등하다고 가정할 수 있다.

(4) 합성단면으로서의 콘크리트에 하중이 지속적으로 작용하는 경우 콘크리트 크리프에 의한 영향을 고려한다.

(5) 콘크리트 건조수축에 의한 영향을 고려한다.

#### 4.7.2 압축부재

##### 4.7.2.1 적용범위

(1) 이 규정은 철근콘크리트 단면 내에 강재 형강이 매입된 매입형 합성기둥과 강관 내부에 콘크리트를 충전한 충전형 합성기둥에 적용한다.

(2) 합성기둥의 단면형상은 2축 대칭이어야 하며, 전체 길이에 걸쳐 등단면이어야 한다.

##### 4.7.2.2 구조 제한

(1) 매입형과 충전형 합성기둥의 공통적인 구조 제한

① 합성기둥 단면에서의 강재 단면적은 총단면적의 1% 이상으로 한다.

② 콘크리트의 설계기준강도<img src="../../assets/4faf709b2cde1883bad93c743cf99a580406b80098b3bfd9243ad5b2d2603fb7.gif" alt="KCSC image">는 21 MPa 이상으로 한다.

③ 강재와 철근의 설계기준 항복강도는 650 MPa 이하로 한다. 다만, 교량의 합성기둥인 경우,  공칭압축강도 계산을 위한 강재의 길이방향 철근의 항복강도는 420 MPa 를 넘지 않도록 한다.

④ 기둥과 보의 접합부에서 합성기둥의 유효단면을 연속적으로 확보하기 위해서는 콘크리트의 불완전 충전 등 접합부위에서 단면 결손이 생겨서는 안 된다.

(2) 매입형 합성기둥의 구조 제한

① 주철근비는 0.4% 이상이며 4% 미만으로 한다. 주철근비가 0.4% 미만으로 합성될 경우, 철근 및 콘크리트 효과를 무시하고 강재단면만으로 설계할 수 있다.

② 합성기둥 내의 띠철근 배치간격은 기둥단면 최소폭의 2/3 또는 300 mm 이하로 하며 기둥 상하단에서 첫 번째 철근은 일반 띠철근 간격의 1/2 이내로 배치한다. 또한, 띠철근의 단면적비는 다음 식을 만족하여야 한다.

<img src="../../assets/67d8f48af6348707174e09607f72684d97db7c823cca35d12e6b04866a8803a0.gif" alt="KCSC image">                        (4.7-1)

여기서, <img src="../../assets/3b5fcdddcb371e937c1fe3e8bdee9a7452d378291f98896327ec33540d609750.gif" alt="KCSC image"> : 띠철근 총단면적 (mm2)

<img src="../../assets/0a33f6c705f728e2a7b818c021ef99aae6a70a9a1c1895c66d1e5df8e62b377d.gif" alt="KCSC image"> : 장변방향의 기둥 폭 (mm)

<img src="../../assets/cff66614a6f7663ad33f4d7fa326cbabc7427138f303bc7051a9b9daeb32dd23.gif" alt="KCSC image"> : 띠철근 간격 (mm)

③ 철근의 피복두께는 40 mm 이상이어야 하며, 강재와 철근과의 간격은 25 mm 이상이어야 한다.

④ 모든 주근은 띠철근의 모서리에 위치하거나 보조 띠철근으로 긴결되어 국부좌굴이 방지되도록 구속되어야 한다. 다만, 어떤 주근의 좌우 150 mm 이내에 띠철근의 모서리가 있는 경우에 이 주근도 국부좌굴에 대해 구속된 것으로 간주한다.

(3) 충전형 합성기둥의 구조 제한

① 각형강관의 판폭두께비<img src="../../assets/b94219c2a043a6d76b833345f1b6fa1965bd453d48791b701219f45ea27677ba.gif" alt="KCSC image">는 <img src="../../assets/c452626ea1f42f56297f5d3a8f0475d6d58f3bcc464003a7ec8ba31c3931cb4a.gif" alt="KCSC image">이하이며, 원형강관의 지름두께비 <img src="../../assets/515972bd8bb2fc09e87c5a6dd0a489c7152a41c5e550487448dd0dd0e52a99f6.gif" alt="KCSC image">는 <img src="../../assets/0c7a1263aa81a1f36dc63d0b0f373ff5f02d028397db5dbd81cc09ceb3b5932a.gif" alt="KCSC image">이하이어야 한다.

② 주근이 포함될 경우, 주근비는 4% 미만이어야 한다.

##### 4.7.2.3 단면성능

합성기둥 부재의 허용응력 산정에서 사용되는 단면적, 항복강도, 단면2차반경, 탄성계수는 다음과 같다.

(1) 합성단면적 <img src="../../assets/0956b4c1339eabc05525ebc13b976b20a2dcbc830d3934f047d715f5b61b541e.gif" alt="KCSC image">

합성단면적은 강재만의 단면적<img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image">를 사용한다.

<img src="../../assets/8292d9587c81b78e49841f39375fddfc61bf4ed7b5234e19c68b2042465b94e3.gif" alt="KCSC image">                         (4.7-2)

(2) 합성항복강도 <img src="../../assets/eb886e735a072e87caa15f4bc1e5b2a0b77e236b71f9f3c4f5bd5e96471233a1.gif" alt="KCSC image">

① 매입형 합성기둥

<img src="../../assets/9b8dde463f89c23ede160b4302552bcd1a3f5acf309133a3577b523c02e72c76.gif" alt="KCSC image">            (4.7-3)

② 충전형 각형강관 합성기둥

<img src="../../assets/32fab2a289c9ac92eef1211bdc600b99a12faa3c6552d37dfa797fa06b789b05.gif" alt="KCSC image">             (4.7-4)

③ 충전형 원형강관 합성기둥

<img src="../../assets/f90ed931c196921d548dea2180449e3df33df47b3e597496d203ed7bde70c288.gif" alt="KCSC image">        (4.7-5)

여기서, <img src="../../assets/14093161428f76e810cd375ff25ce6ec41e533d4c174d6e8b1ee68745a5cc34e.gif" alt="KCSC image"> :   주근 항복강도 (MPa)

<img src="../../assets/de15663eeac905a891a15a50a35413b1457770f37c90839ee0a7e27af61f0368.gif" alt="KCSC image"> : 주근 단면적 (mm2)

<img src="../../assets/13be32d9c00565ac3bffe8a3f32cb8d2e412eafd662fe756c9e118cba06d304d.gif" alt="KCSC image"> : 콘크리트 단면적 (mm2)

<img src="../../assets/50eeaf53960bb8032f80d1046549baf3401eadf7ccba1a4b0569c56ea6a5df19.gif" alt="KCSC image"> : 원형강관 두께 (mm)

<img src="../../assets/ecb559023773171722836d937143fc20858a569bf2dc9c2025384686b1eb8fd6.gif" alt="KCSC image"> : 원형강관 외경 (mm)

(3) 합성단면의 단면2차회전반경 <img src="../../assets/1247da7d74f00912e7ecebc7d3db8177a4cc6a6fe5cea40aa606e917b7253381.gif" alt="KCSC image">

<img src="../../assets/e1e9c696120bb3f215eb34cb8664408fc31310afb8fe64eefce0ea4504ed3425.gif" alt="KCSC image">                             (4.7-6)

여기서, <img src="../../assets/94dab51d56018d02f3eb1fed58befbdad3c3e615461e212b29d3a12b345c4e05.gif" alt="KCSC image">: 강재만의 단면2차회전반경 (mm).  다만, 매입형 합성기둥에서 <img src="../../assets/94dab51d56018d02f3eb1fed58befbdad3c3e615461e212b29d3a12b345c4e05.gif" alt="KCSC image">가 합성단면 폭의 0.3배 이하인 경우에는 0.3배의 값으로 한다.

(4) 합성탄성계수 <img src="../../assets/371b1c239f9f4b70faae4119ec63d85c0e089cf7ffeda4bf648da3a5b1490644.gif" alt="KCSC image">

기둥의 좌굴을 고려시에만 사용하는 합성탄성계수는 다음과 같다.

① 매입형 합성기둥

<img src="../../assets/267b36876abe63dbcaa51caec3f655bea5164c2029837fe159e4685446409811.gif" alt="KCSC image">                  (4.7-7)

② 충전형 합성기둥

<img src="../../assets/1c136185c178572cea17698e21df29277ef2729ea2cb287e61a3f313a858f2f4.gif" alt="KCSC image">                   (4.7-8)

여기서,  <img src="../../assets/cc4e018910e05a151161113641e2ee76746016cf990ed9c739280236142e934d.gif" alt="KCSC image">는 KDS 14 20 10(4.3)에 따른다.

(5) 합성단면계수 <img src="../../assets/05aa6fcf19812238cbf25025827c0e80cb83ad4d9d695d6afaa0345ae4f920c0.gif" alt="KCSC image">

① 매입형 합성기둥

<img src="../../assets/246f86e2df27c8a92376be56529ddfb9b82fddb6ae20f7097e77901d2cfe6a38.gif" alt="KCSC image">        (4.7-9)

② 충전형 합성기둥

<img src="../../assets/5189789a6031eab61f87be0861fefcdea814d5ca62d95e84f4578d5bbbfc2d46.gif" alt="KCSC image">                   (4.7-10)

여기서, <img src="../../assets/bd1b41d21fbff3d932fa243c29530192152fcf26c9c906b3948589215d897d90.gif" alt="KCSC image">: 강재의 단면계수 (mm3)

<img src="../../assets/680ebea6bf6d39fd561e3a280419e6e676ebdf12421cde15d1181ba47c8cc395.gif" alt="KCSC image">: 강재의 복부판 단면적 (mm2)

<img src="../../assets/fbe6f71e377613364075bbe8902712543033c111c47410d59615bfd97a6e04e9.gif" alt="KCSC image"> : 휨면에 대한 기둥 전체 단면의 폭 (mm)

<img src="../../assets/9f694778967ecd24eda14be5ff84a3ca0b8909e0028037db78e0fd23ee7b11b5.gif" alt="KCSC image"> : 휨면에 대한 기둥 전체 단면의 높이 (mm)

<img src="../../assets/421f03fc8dcfbf1da28b6f38b9c9efd647ece25b1dcc2dff4b05c815ea66ce10.gif" alt="KCSC image"> : 압축측 주근 중심으로부터 측정한 압축측 콘크리트 면까지의 거리와 인장측 주근 중심으로부터 측정한 인장측 콘크리트 면까지의 거리의 평균값 (mm)

##### 4.7.2.4 합성기둥의 허용응력

(1) 허용압축응력

합성기둥의 허용압축응력 <img src="../../assets/1c1596efd597218d98e9d48842cf9cbc4af5745f1dce2e513ef60f05295eed10.gif" alt="KCSC image"> 산정은 4.4의 강재 허용압축응력 산정방법과 동일하며, 다만 합성부재의 단면성능 <img src="../../assets/7c468fa45d241bd5c6351dd83f81ccc7f138d8d106a277abb30834dcbea45339.gif" alt="KCSC image">,<img src="../../assets/92fc043b1fc4cf2b466f2b3d80cd104ab8406129c78799680aa2cccda2ccbdc4.gif" alt="KCSC image">,<img src="../../assets/74dcbbd4f5a8f109129c3219a20a3272ed92105a42846831f05d00ceabc7793e.gif" alt="KCSC image">,<img src="../../assets/80581ef98e7e08e0cd7a919ae91e8832e834b7f49e82da90fcad5eeb4fb721a1.gif" alt="KCSC image">을 4.4의 압축부재 식의 <img src="../../assets/b2dcf4c16c42bd946ddc9e3280d09f68723373ea8d0caaae1c49c36b5ee30d37.gif" alt="KCSC image">,<img src="../../assets/a498db61dc2c0661202f728478773a5917aa521a4b37d8981f42b3097cd7f080.gif" alt="KCSC image">,<img src="../../assets/a4cf749ab031aea728924f782b538775e6ee04712260053d1ae2bfc6b668825c.gif" alt="KCSC image">,<img src="../../assets/996000d190839138e44f8f5e80b9e4d674260995b157fa4e90f100c52e5aabaf.gif" alt="KCSC image"> 대신에 각각 적용하여 산정한다.

(2) 허용휨응력

① 매입형 합성기둥

<img src="../../assets/0f517c0840598263455c850ba1ccf870b6fc5cb10adacf65cc4c2ed6253b5585.gif" alt="KCSC image">                      (4.7-11)

② 충전형 합성기둥

<img src="../../assets/f67493178d131524177e3fdfc11002d4bb94b1010407356461ca8435810717f6.gif" alt="KCSC image">                      (4.7-12)

(3) 허용전단응력

<img src="../../assets/4b0f2432022ac536c24a4f176a4c5cd42252bc4eb0550bdfecbdc168af1b20c3.gif" alt="KCSC image">                       (4.7-13)

##### 4.7.2.5 매입형 합성기둥에서 이음부와 주각의 축하중 전달

(1) 기둥 이음부의 축하중 전달

① 합성기둥에서 콘크리트가 부담하는 허용압축력<img src="../../assets/77fd054b970f78dc1d7636ab7f92c4cc520584856d66c3116a95ddb5b0bd6501.gif" alt="KCSC image">는 이음부 콘크리트의 지압에 의해 지지되도록 다음 식을 만족하여야 한다.

<img src="../../assets/0480070b5ee7e4d57fc11245ef2a02805d5e406e94729b9a1e11b89472a20102.gif" alt="KCSC image">                 (4.7-14)

다만, <img src="../../assets/a0678958620f96b26224ef6da30582967f1363415489a4c203f931079f291bff.gif" alt="KCSC image"> 이어야 한다.

여기서,   <img src="../../assets/6b493eed44976feeee03638e4e08f04fddd5dba21207a2199a8928535d22669b.gif" alt="KCSC image">

<img src="../../assets/fbfae8b0b44d7be5852de01b18cb13f42a19b1ac2936fc59277302861361de41.gif" alt="KCSC image">

<img src="../../assets/86d6b63300c1201286ecb3d23c87f66781a5a869754e8c0671259c284673f416.gif" alt="KCSC image"> : 이음부 상하에서 콘크리트가 직접 접촉하는 지압면의 면적 (mm2)

<img src="../../assets/c17dd20f9de3e815212df5d24d846e99754cd2ac57e9a3d7dd7c458e9824f5eb.gif" alt="KCSC image">: 이음부 상부의 재하면적으로부터 수직 1, 수평 2의 비율로 측면경사를 취하여, 지지부 내부에 완전히 포함된 가장 큰 피라미드, 원뿔 또는 경사진 쐐기 모양의 하부 면적  (mm2)

② 합성기둥의 이음부 콘크리트가 횡팽창에 대해 구속되었을 경우에는 다음 식에 따른다.

<img src="../../assets/feee26b52baee3ca829573e12f04730355e11d8f18c2d9e4bf0949f87445b0cd.gif" alt="KCSC image">                    (4.7-15)

(2) 주각부의 축하중 전달

① 베이스플레이트 밑면의 콘크리트 지압

합성기둥 주각부에 설치되는 베이스플레이트는 다음 식으로 산정한다.

<img src="../../assets/1e021c7fe9dfbcf7bc9347597de1ad0996bbdeefbb8a9c52477618fd501b1fce.gif" alt="KCSC image">                     (4.7-16)

여기서,   <img src="../../assets/b3f0c41b9f50c4f67225c525a2387526466ab3b9ae9fde30a4d6e064e533f63d.gif" alt="KCSC image">

<img src="../../assets/56d8c61e9e1e001b2aa3a22af7bb7e89cc46eea901ac1779b066a8d620b6ab0f.gif" alt="KCSC image">: 베이스플레이트의 면적 (mm2)

② 합성기둥 밑면 전체 단면에 대한 콘크리트의 지압

합성기둥 주각부 밑면의 전체 단면에 대한 콘크리트의 지압은 다음과 같이 검토한다.

<img src="../../assets/5173e8d3c0dfc7aa61ccbd73686f54dc18b4ed6c6d34007deda0bd421a7038f1.gif" alt="KCSC image">                  (4.7-17)

다만, <img src="../../assets/d62e17d19f82ce761c527be22de78178547255b2e7f6a4cf740d555452807025.gif" alt="KCSC image">이어야 한다.

여기서,  <img src="../../assets/97d4f1cbe9fff72e59a6df116120ffafe8d4fb5036a83c70f89c43fc542a900d.gif" alt="KCSC image">  : 합성기둥 주각부 밑면의 전체 단면적 (mm2)

<img src="../../assets/e372516246c240de323fbd740809b9ebc3d20aab949f93bb7091bb9d3b19ae40.gif" alt="KCSC image">: 합성기둥 상부의 재하면적으로부터 수직 1, 수평2의 비율로 측면경사를 취하여, 지지부 내부에 완전히 포함된 가장 큰 피라미드, 원뿔 또는 경사진 쐐기 모양의 하부 면적 (mm2)

③ 합성기둥에서 콘크리트가 부담하는 허용압축력<img src="../../assets/77fd054b970f78dc1d7636ab7f92c4cc520584856d66c3116a95ddb5b0bd6501.gif" alt="KCSC image">는 베이스플레이트 면적을 제외한 합성기둥 단면이 직접 접촉하는 콘크리트 지압면의 허용지압강도를 초과할 수 없다.

<img src="../../assets/518b7ac42b2c3a7748338cffde7c93ce2a9e0522c2a57886c6841b33dac8eeeb.gif" alt="KCSC image">                (4.7-18)

#### 4.7.3 휨 부재

##### 4.7.3.1 적용범위

(1) 이 규정은 압연형강 또는 용접형강이 구조용 콘크리트와 함께 거동하는 합성보에 적용한다. 강재 보의 형강은 좌우 대칭인 단면이어야 하며, 하이브리드보 단면을 사용할 수 있다.

(2) 이 규정은 노출형 합성보와 매입형 합성보 모두에 적용한다.

(3) 노출형 합성보는 강재 보와 콘크리트 슬래브가 전단연결재로 연결되어야 하며, 일정한 두께의 콘크리트 슬래브나 데크플레이트를 사용한 슬래브 모두에 해당된다.

(4) 노출형 합성보는 전단연결재의 사용 정도에 따라 완전합성보와 불완전합성보로 분류하며, 불완전합성보는 작은보에만 허용된다.

##### 4.7.3.2 구조 제한

(1) 데크플레이트와 결합된 노출형 합성보

① 동바리를 사용하지 않을 경우, 콘크리트가 설계기준강도<img src="../../assets/4faf709b2cde1883bad93c743cf99a580406b80098b3bfd9243ad5b2d2603fb7.gif" alt="KCSC image">의 75%에 도달하기 전에 작용하는 모든 시공하중을 지지할 수 있도록 강재단면을 설계하여야 한다.

② 데크플레이트의 공칭 골 깊이는 75 mm 이하이어야 하며, 골의 폭 또는 헌치의 평균 폭 <img src="../../assets/a81b4d1ef2c44e6102d4ce9644338dbe1278b6ded15607e1d7c21128431eb6f0.gif" alt="KCSC image">은 50 mm 이상이어야 한다.

③ 콘크리트 슬래브와 강재 보를 연결하는 스터드연결재는 지름이 22 mm 이하이어야 하며, 부착 후 데크플레이트 상단 위로 35 mm 이상 돌출되어야 한다.

④ 데크플레이트 상단 위의 콘크리트 두께는 50 mm 이상이어야 한다.

(2) 매입형 합성보

① 강재보의 측면과 하부는 피복두께가 50 mm 이상이어야 한다.

② 강재보의 상단은 슬래브의 상부 면에서 최소 40 mm 아래에, 슬래브 하부 면에서 최소 50 mm 위에 설치되어야 한다.

③ 콘크리트는 탈락 방지를 위하여 스터럽, 와이어메시 또는 기타 철물로 적절하게 보강되어야 한다.

##### 4.7.3.3 합성보의 유효폭

(1) 보 중심을 기준으로 좌우 각 방향에 대한 콘크리트 슬래브의 유효폭은 다음 중에서 최솟값을 택하여 결정한다.

(1) 보 스팬(지지점의 중심간)의 1/8

(2) 보 중심선에서 인접 보 중심선까지 거리의 1/2

(3) 보 중심선에서 슬래브 가장자리까지의 거리

##### 4.7.3.4 단면설계 가정

(1) 데크플레이트 골 내부의 콘크리트

① 데크플레이트의 골 방향이 강재 보와 평행인 경우에는 골 내부의 콘크리트를 단면특성 계산에 포함할 수 있고, 강재 보에 직각인 경우에는 포함할 수 없다.

② 강재보에 직각인 경우에 있어서 데크플레이트가 연속하지 않고 절단 및 격리되어 있으면, 격리된 부분에 채워진 콘크리트는 포함할 수 있다.

(2) 응력분포와 환산단면

합성부재의 각 부분 응력은 탄성응력분포로 가정하며, 인장측 콘크리트 단면은 무시하고, 압축측 콘크리트 단면은 탄성계수비로 나눈 환산단면으로 취급한다.

(3) 횡좌굴

정모멘트의 경우에는 슬래브의 구속 효과에 의해 보의 횡좌굴을 고려하지 않아도 되며, 부모멘트의 경우에는 하부 플랜지가 압축력을 받으므로 횡좌굴을 고려하여야 한다.

(4) 불완전합성보의 단면성능

① 유효단면2차모멘트

<img src="../../assets/7e4a61a781101dc9ad29c2ad8bb7711083dd6334514ecda83fb4a6e78389ca24.gif" alt="KCSC image">                (4.7-19)

여기서, <img src="../../assets/37d794d830f5b50b06d467842b0c1347bcff3a21569ab7b0876ff2750ed26bed.gif" alt="KCSC image"> : 완전합성보의 수평전단력   (N)

<img src="../../assets/d678136cef0685c2640f28b0b5eeb56052f6cdf82290298c5aedeaae582ecba6.gif" alt="KCSC image">: 불완전합성보의 수평전단력  (N)

<img src="../../assets/4054b91229dfe6954d50116a7403605b2da61b16846c6afcf816acdf2181312b.gif" alt="KCSC image"> : 합성보의 환산단면2차모멘트  (mm4)

② 인장측 유효단면계수

<img src="../../assets/c98c5eef1f8a068ed4d114a3375d68f2aa2d8e78133a93ac032fe86e8e0c7ff2.gif" alt="KCSC image">              (4.7-20)

여기서, <img src="../../assets/a08a87f281eaa0031b3cd837122243e286ddf090a686a1c435bd89f20c2c3bf5.gif" alt="KCSC image"> : 강재 보만의 인장측에 대한 환산단면계수 (mm3)

<img src="../../assets/304475d1beb76f86779b51e1fa44f0469df7183b086bd8a36414ce946fe8227d.gif" alt="KCSC image">: 합성보의 인장측에 대한 환산단면계수 (mm3)

③ 압축측 유효단면계수

<img src="../../assets/a62ff3e971250879b9278dd7676dfc353f7fbe70a74f9268a2dc07c286a13d4c.gif" alt="KCSC image">                   (4.7-21)

여기서, <img src="../../assets/5667210169e49de92267f12f0ef772118fecfb329b5bfc7e03054a7e763c8ce7.gif" alt="KCSC image">: 합성보의 압축측에 대한 환산단면계수 (mm3)

(5) 장기하중에 대한 허용휨응력

① 강재 부분

<img src="../../assets/0f517c0840598263455c850ba1ccf870b6fc5cb10adacf65cc4c2ed6253b5585.gif" alt="KCSC image">                        (4.7-22)

② 콘크리트 부분

<img src="../../assets/b2920b0bbbabd864e40a4f42dbeeae128b63e508f5231dfe02641280779a7b94.gif" alt="KCSC image">                      (4.7-23)

##### 4.7.3.5 노출형 합성보의 정모멘트에 대한 설계

(1) 시공 중에 동바리를 설치하지 않는 경우

① 시공하중을 포함하여 콘크리트 경화 이전의 하중에 대한 강재 보 단면만의 응력은 단기허용휨응력 이하이어야 한다.

② 건축물 사용시의 고정하중 및 활하중에 대한 합성단면의 강재 부분 응력은 허용휨응력 <img src="../../assets/160b222ff8f77c66c1851681db6e49befb1756d55f3d54284bb00c20b0d9c87d.gif" alt="KCSC image"> 이하이어야 한다.

③ 콘크리트 경화 이전의 하중에 대한 강재 보 단면만의 응력과 콘크리트 경화 이후의 하중에 대한 합성단면의 강재 부분 응력의 합은 <img src="../../assets/8c5d14fb8939883b57a995dc8c7a44efb7ce69e35c43bafaa81f640431c8c619.gif" alt="KCSC image"> 이하이어야 한다.

④ 콘크리트 경화 이후의 하중에 대한 합성단면의 콘크리트 부분 응력은 환산단면계수를 사용하여 검토하며 허용휨응력 <img src="../../assets/4eec52e0422af4dcb6fcf730b80896a65e5b7a2ef4de91064b7eb2895a51cd0e.gif" alt="KCSC image">이하이어야 한다.

(2) 시공중에 동바리를 설치하는 경우

① 건축물 사용 시의 고정하중 및 활하중에 대한 합성단면의 강재 부분 응력은 허용휨응력 <img src="../../assets/160b222ff8f77c66c1851681db6e49befb1756d55f3d54284bb00c20b0d9c87d.gif" alt="KCSC image"> 이하이어야 한다.

② 건축물 사용시의 고정하중 및 활하중에 대한 합성단면의 콘크리트 부분 응력은 환산단면계수를 사용하여 검토하며 허용휨응력 <img src="../../assets/4eec52e0422af4dcb6fcf730b80896a65e5b7a2ef4de91064b7eb2895a51cd0e.gif" alt="KCSC image"> 이하이어야 한다.

##### 4.7.3.6 노출형 합성보의 부모멘트에 대한 설계

다음 조건을 모두 만족하면 유효폭 슬래브 내의 종방향 철근을 합성보의 단면설계에 포함할 수 있다.

(1) 강재보가 조밀단면이며 적절히 횡지지된 경우

(2) 전단연결재가 설치된 경우

(3) 유효폭 내의 슬래브 철근이 적절히 이음 또는 정착된 경우

##### 4.7.3.7 매입형 합성보의 설계

(1) 콘크리트에 완전히 매입된 강재보는 전단연결재가 없어도 완전합성으로 간주하며, 횡좌굴을 고려하지 않아도 된다.

(2) 단면설계시 유효폭의 슬래브를 포함한 합성단면의 단면계수 또는 식 (4.7-9)의 합성단면계수<img src="../../assets/0397e482843da26fa788911c35f868c3f25ad9fa69c1d2b09fda84d54f706793.gif" alt="KCSC image">과 식 (4.7-22)의 허용휨응력 <img src="../../assets/160b222ff8f77c66c1851681db6e49befb1756d55f3d54284bb00c20b0d9c87d.gif" alt="KCSC image">를 적용한다.

##### 4.7.3.8 전단력에 대한 설계

(1) 합성보에 작용하는 전단력 전체는 강재 보의 복부판이 단독으로 부담하는 것으로 한다.

(2) 합성보 단부의 접합에서 전단력 전체가 복부판을 통하여 전달되는 것으로 한다.

##### 4.7.3.9 처짐

(1) 합성보의 처짐은 탄성이론에 의해 산정하며, 콘크리트 타설시 안전성과 건축물 사용시 사용성을 유지하여야 한다.

(2) 동바리를 사용하지 않는 경우 고정하중에 의한 처짐은 강재보만의 단면2차모멘트 <img src="../../assets/29e98b760691027a61253fdfba1c4729ab47c6f3d154545b4edda91408a1a99d.gif" alt="KCSC image">를, 활하중에 의한 처짐은 유효단면2차모멘트 <img src="../../assets/1ff40bde82f2d47adc75c4f1c2d8c95f3fb376f7849b8e41b607e2e34877c6b3.gif" alt="KCSC image">를 사용하여 계산한다.

(3) 동바리를 사용하는 경우 고정하중과 활하중에 의한 처짐 모두 유효단면2차모멘트 <img src="../../assets/1ff40bde82f2d47adc75c4f1c2d8c95f3fb376f7849b8e41b607e2e34877c6b3.gif" alt="KCSC image">를 사용하여 계산한다.

#### 4.7.4 압축과 휨의 조합

합성기둥의 대칭면 내에서 축방향 압축력과 x방향 및 y방향의 휨모멘트의 조합은 다음 식에 의한다.

<img src="../../assets/0a79c819770f8966e6f0153df77864159bf28d3a43d595706a14af32d57717aa.gif" alt="KCSC image">            (4.7-24)

여기서,

<img src="../../assets/24513d66408e97b18735597eb01d1f56c881b138a7b244916229b959ee8c3010.gif" alt="KCSC image">      (4.7-25)

<img src="../../assets/682707afdfcd460ad8fdffadcab49a4af2d1ab74cf2fb16e16738aec64cb6e9e.gif" alt="KCSC image">    (4.7-26)

<img src="../../assets/c5f13768ba9d4ec726a16a34a650498bda9478c52c2ccb08462f0b994573b90d.gif" alt="KCSC image">     (4.7-27)

또한, x방향과 y방향의 모멘트 확대계수<img src="../../assets/0b3889616082dee5a28870815598be892ba0693e127af51f253c064252b023ab.gif" alt="KCSC image">와 <img src="../../assets/c583d92f7a5fae78e6881ce0cfa82120da1436ca756b705cf67a8546230ae57c.gif" alt="KCSC image">는 각각 다음 식에 의한다.

<img src="../../assets/f864abd4a2021e51f8807301dbd98a8e7dc828e8bc89aebf88681c40b6cf4d65.gif" alt="KCSC image">                 (4.7-28)

<img src="../../assets/f7bf3fe59b79458ffb424bbafab1bfbc0eca5a46df3ab519724f92ecc8332daf.gif" alt="KCSC image">                 (4.7-29)

<img src="../../assets/ff567033b39cd409e4ca7c37965cf60d5688e176ff11037a7ad631e63f501b78.gif" alt="KCSC image">                 (4.7-30)

<img src="../../assets/0a04769eaac27bd59866620b12146d0d8732963212aec94ed436c4a208810847.gif" alt="KCSC image">                 (4.7-31)

#### 4.7.5 전단연결재

##### 4.7.5.1 구조 제한

(1) 전단연결재는 용접 후의 높이가 단면의 지름의 4배 이상이며 머리가 있는 스터드 전단연결재나 압연 ㄷ형강으로 하여야 한다.

(2) 전단연결재의 콘크리트 피복두께는 어느 방향으로나 25 mm 이상으로 한다. 다만, 데크플레이트의 골 속에 설치되는 경우 측면의 피복두께는 이 제한을 적용하지 않는다.

(3) 강재 보의 복부판 선상에 설치되는 전단연결재를 제외하고는 스터드 전단연결재의 지름은 플랜지 두께의 2.5배 이하로 한다.

(4) 스터드 전단연결재의 종방향 간격은 스터드 전단연결재 지름의 6배 이상으로, 횡방향 간격은 스터드 전단연결재 지름의 4배 이상으로 한다.

(5) 스터드 전단연결재의 최대간격은 어느 방향이든 몸체 직경의 32배로 한다.

##### 4.7.5.2 수평전단력

(1) 매입형 합성단면을 제외하고는 강재 보와 콘크리트 슬래브면 사이의 전체 수평전단력은 전단연결재에 의해서만 전달된다고 가정한다. 휨모멘트를 받는 강재 보와 콘크리트 슬래브가 합성작용하기 위해서는 총 수평전단력은 해석상의 값과 상관없이 다음과 같이 산정한다.

① 최대 정모멘트점과 영(0) 모멘트점 사이의 총 수평전단력 <img src="../../assets/aa16e3edf1117a3819d05574cc034d347ad6183c5f4017e3866a648ca40bace2.gif" alt="KCSC image">는 다음 중 작은 값으로 한다.

<img src="../../assets/55729dde57e82a532105f89c0a83e26420a8704c408d143758a73b1a3bbd7bd4.gif" alt="KCSC image">                      (4.7-32)

<img src="../../assets/3b1fa3385c5730ffb0f2c2799ead243f5afbe72492515d2f9dac0f99251e85d0.gif" alt="KCSC image">                    (4.7-33)

여기서, <img src="../../assets/cbe7c6a1c04fe8ab5f76a85a310f8551361046a251927a4116a2dad66864bca9.gif" alt="KCSC image"> : 강재보의 단면적 (mm2)

<img src="../../assets/13be32d9c00565ac3bffe8a3f32cb8d2e412eafd662fe756c9e118cba06d304d.gif" alt="KCSC image"> : 슬래브의 유효폭 내에 있는 콘크리트 단면적 (mm2)

<img src="../../assets/f494a14883c362d7424cb9e386992ab63053effdd33138662bd100952d8bc7fd.gif" alt="KCSC image"> : 콘크리트의 설계기준강도 (MPa)

다만, 작은보를 불완전합성보로 설계할 경우, 상기 수평전단력 값을 50%까지 저감할 수 있다.  즉, <img src="../../assets/efbb80cdb53b3b85aaa508897517a01350b12046e9b25953b6f2af934f880263.gif" alt="KCSC image">이어야 한다.

② 최대 부모멘트점과 0 모멘트점 사이의 총 수평전단력은 다음 값으로 한다.

<img src="../../assets/fe6428636035298d208b58d1d535197e767b01ffa5ee8b55d9a6adbcac1189f2.gif" alt="KCSC image">                      (4.7-34)

여기서, <img src="../../assets/14093161428f76e810cd375ff25ce6ec41e533d4c174d6e8b1ee68745a5cc34e.gif" alt="KCSC image">: 철근의 설계기준항복강도 (MPa)

<img src="../../assets/de15663eeac905a891a15a50a35413b1457770f37c90839ee0a7e27af61f0368.gif" alt="KCSC image"> : 슬래브의 유효폭 내에 있는 보강철근 단면적 (mm2)

다만, 기둥면에서의 정모멘트를 합성보로 설계할 경우, 다음 값과 비교하여 큰 값으로 한다.

<img src="../../assets/c0d1652c969f8acdb5c810468b8da89cb69d1985a21f7026dedfa1d896c46b0d.gif" alt="KCSC image">                    (4.7-35)

여기서, <img src="../../assets/5ac1a85ffe72bcc3d154e6816f904423dbabda35515c509e5dd7a1820eb39889.gif" alt="KCSC image"> : 기둥면과 접한 콘크리트 부분의 폭 (mm)

<img src="../../assets/5007a0af0f5ecf9775d7204d36f41eeb67566c71597f5db444d6e7403f4d5c37.gif" alt="KCSC image"> : 기둥면과 접한 콘크리트 부분의 두께 (mm)

##### 4.7.5.3 스터드연결재의 내력

(1) 스터드연결재 허용내력

콘크리트 슬래브에 매입된 스터드연결재 한 개의 허용내력<img src="../../assets/931c8dbad483f1b1d013d47cffc7d0474ed8b131b0ed86954df5f7c057f9281f.gif" alt="KCSC image"> 는 다음과 같이 산정한다.

<img src="../../assets/24e035f005e9521e30c976cdf70e7297536602fd5a76290c6dcdc805b3259400.gif" alt="KCSC image">         (4.7-36)

여기서, <img src="../../assets/9539253e85a22486ca37c5d95ddd1e6c541cf5d914f88d7e9b05cdeeac9d0b82.gif" alt="KCSC image">: 스터드연결재의 단면적 (mm2)

<img src="../../assets/6cf55d640682add16af1c051f9086919e231058d2453c9d658eaa4b85216450d.gif" alt="KCSC image"> : 스터드연결재의 인장강도 (MPa),

다만, <img src="../../assets/d1cfd60828cbc7e21b84670fdc30e7ff56d76c110bc13abae45904580a6c88ef.gif" alt="KCSC image">가 440 MPa 을 초과할 경우에는 440 MPa 로 한다.

(2) 감소계수

허용내력식에 포함된 감소계수 <img src="../../assets/3d1702fdbb48960383db0cdcc5be665ab6a9d0e094786f70fb0f748c498165f7.gif" alt="KCSC image">는 슬래브의 형태에 따라 다음과 같이 산정한다.

① 일정한 두께의 슬래브에 연결된 경우

<img src="../../assets/0bf3d046e53b92c24384ac86446928ae70ddea002dd22b9a8612a4546b10929f.gif" alt="KCSC image">                         (4.7-37)

즉, 스터드연결재의 허용내력을 100% 사용하므로 감소계수는 1.0으로 한다.

② 데크플레이트의 골 방향이 강재보에 직각인 경우

<img src="../../assets/e9a22b9deb3da0b13ffd505a250449ee41c34c0a45fea55c6d03bc13ae85f242.gif" alt="KCSC image">            (4.7-38)

여기서, <img src="../../assets/4c8bcb64ed2945919845be90822bc74b79935d6306cae1c114a513fe96920d26.gif" alt="KCSC image">: 데크플레이트 골 당 스터드연결재의 개수, 단 <img src="../../assets/9869f4aea0285f1f572a4d8b35200d255654a2aa41e5e501d805b9ed0f5197a5.gif" alt="KCSC image">

<img src="../../assets/bc9819dd2ea741e5d708b3e613358f7eafcc6c0d795f3c73efbd1d17be18297e.gif" alt="KCSC image">: 데크플레이트 골의 평균 폭 (mm)

<img src="../../assets/1d33b0293098378a24b28dafd472d5579141c484eab002432aee6ee833a629e7.gif" alt="KCSC image"> : 데크플레이트 골의 높이 (mm)

<img src="../../assets/6a7fd0d7c612ac2d4a48beda131301ce968fdbb1c3b5494c66868e5e4e5edfa4.gif" alt="KCSC image">: 스터드연결재의 높이 (mm), 단 <img src="../../assets/61a921871432ee2fa930f9228ce95f27fa4b2dd9b18e72d9648e9bda0eacf98b.gif" alt="KCSC image">

다만, 데크플레이트가 강재 보 위에서 연속하지 않고 절단 및 격리되어 보의 플랜지에 직접 용접된 경우, 격리된 거리를 <img src="../../assets/cc41c2a7d7b0a27cb91646cfe9ee40f46d6f9d9fd58312a3e1a34eb212849843.gif" alt="KCSC image">로 하여 감소계수 식 (4.7-39)를 사용할 수 있다.

③ 데크플레이트의 골 방향이 강재 보와 평행인 경우

<img src="../../assets/b4e90d5c77c5fafbff211c647defd76ea32caa60a5001ab339195e92211bdf8e.gif" alt="KCSC image">              (4.7-39)

다만, <img src="../../assets/f39c80e55f8c5668e8d6d9c0a41308c345223f74fa05c70213a4df4663ac7423.gif" alt="KCSC image">인 경우 <img src="../../assets/ebf7ad8412d43be2b1023e400d0c7cf178a41a268ca8b5038d07e903d030cb65.gif" alt="KCSC image">이다.

##### 4.7.5.4 전단연결재의 개수 산정 및 배열

(1) 최대 휨모멘트(정 또는 부)점과 인접한 영(0)모멘트 점 사이에 배열되는 전단연결재의 소요 개수는 4.7.5.2에서 산출한 수평전단력을 4.7.5.3에서 산출한 전단연결재 한 개의 허용내력으로 나누어 구한다.

(2) 일정 구간 내에 소요되는 개수의 전단연결재는 균등한 간격으로 배열한다.

(3) 집중하중을 받는 점과 영(0)모멘트 점 사이에는 다음 식에 따라 산정되는 전단연결재의 소요개수<img src="../../assets/e2bc1a8d1ea0832e269ada77e2ff318f34002350e0e252a69a3332284005e758.gif" alt="KCSC image">를 배열하여야 한다.

<img src="../../assets/1868f290a91af08e30c10d519fa6791ccd5d9569974f5aa61a951d4211f0aca8.gif" alt="KCSC image">                  (4.7-40)

여기서, <img src="../../assets/85eb3a4eb0d48079380c2dbf294067b66379a5af5683574dfe11af21edfd7ee8.gif" alt="KCSC image"> :  집중하중 점의 모멘트, 단 <img src="../../assets/a24321afac5cbd1292fcc8587b0cb4964754db0f8d0ffd96ba8a0d07ecb0b86c.gif" alt="KCSC image">

<img src="../../assets/d6bfc3e9b3cf766b4c667af636567bc52210923e2df85dc549caa25f849b4dda.gif" alt="KCSC image">: 최대 모멘트

<img src="../../assets/aea085472107de4cc5e53d53100b3c5693ef2bedc13f53977206db9c82d75115.gif" alt="KCSC image"> : 최대 모멘트점과 영(0)모멘트점 사이의 전단연결재 소요 개수

<img src="../../assets/a25ff01e4a37cf9856cf9c9b9bd9fd21bec9ff4ed3f7c45e6ad67809e88059f1.gif" alt="KCSC image"> 또는 <img src="../../assets/68065bff8458a2990bf7329e4b932a93c289e8f8ae7b265cda23d3c7d810699b.gif" alt="KCSC image">

### 4.8 일반 강구조물을 위한 추가 규정

(1) 건축물 이외의 일반 강구조물을 설계하는 경우, 4.8.1~4.8.8의 규정을 추가로 적용하여야 한다.

(1) 강관구조물 (4.8.1)

(2) 골조구조물 (4.8.2)

(3) 박판구조물 (4.8.3)

(4) 관로 및 곡면구조물(4.8.4)

(5) 철탑구조물 (4.8.5)

(6) 케이블 구조물(4.8.6)

(7) 말뚝 및 널말뚝 구조물(4.8.7)

(8) 해양구조물(4.8.8)

#### 4.8.1 강관 구조물

##### 4.8.1.1 강재

강관부재로 사용되는 강재는 다음의 규격에 적합한 것을 표준으로 한다.

(1) 기성강관을 사용하는 경우에는 표 4.8-1에 준한다.

<table><caption>표 4.8-1 기성강관의 규격과 종류</caption><tbody><tr> <td> 규격번호 및 명칭 </td> <td> 종류 </td> <td> 강종 </td></tr><tr> <td rowspan="2"> KS D 3566 </td> <td> 2종 </td> <td> SGT275 </td></tr><tr> <td> 4종 </td> <td> SGT355 </td></tr></tbody></table>

(2) 각각의 강종에 대한 인장강도는 KS D 3566의 규정을 따른다.

(3) 제작방법에 따른 강관의 종류와 그 선정방법은 표 4.8-2에 준한다.

<table><caption>표 4.8-2 강관의 선정</caption><tbody><tr> <td> 부재 </td> <td> 제조방법에 따른 분류 </td> <td> 강종 </td></tr><tr> <td rowspan="2"> 주요 부재 </td> <td> 아크용접 강관 </td> <td> SGT275, SGT355 </td></tr><tr> <td> 전기저항용접 강관 </td> <td> SGT275 </td></tr><tr> <td rowspan="4"> 2차 부재 </td> <td> 아크용접 강관 </td> <td> SGT275, SGT355 </td></tr><tr> <td> 전기저항용접 강관 </td> <td rowspan="3"> SGT275 </td></tr><tr> <td> 이음매 없는 강관 </td></tr><tr> <td> 단접 강관 </td></tr></tbody></table>

주요 부재로 사용되는 강관의 이음매 부분은 원칙적으로 KS B 0832에 규정된 표면 휨시험을 실시하여 휘어진 부분의 외측에 균열 또는 다른 뚜렷한 결함이 없다는 것이 확인되어야 한다. 그렇지만 축방향의 단면력을 받는 부재로 응력의 여유가 있는 경우에는 표면 휨시험을 생략해도 좋다.

(4) 굽힘시험에 의해 제작관에 사용하는 강판은 표 4.8-3에 준한다. 표 4.8-3은 주로 지름 300 mm 이상, 두께 6.9 mm 이상의 강관을 대상으로 한다. 강관은 강판을 롤러에 의해 원통형으로 가공한 후에 이음매 부분을 아크용접으로 제작하는 것으로 한다.

<table><caption>표 4.8-3 강관의 제작에 사용하는 강판의 종류</caption><tbody><tr> <td> 규격번호 및 명칭 </td> <td> 종류 </td> <td> 강종 </td></tr><tr> <td> KS D 3503 일반 구조용 압연 강재 </td> <td> 2종 </td> <td> SS275 </td></tr><tr> <td> KS D 3515 용접 구조용 압연 강재 </td> <td> 1종 2종 3종 4종 </td> <td> SM275A,B,C,D,-TMC SM355A,B,C,D,-TMC SM420A,B,C,D,-TMC SM460B,C,-TMC </td></tr><tr> <td> KS D 3529 용접 구조용 내후성 열간 압연 강재 </td> <td> 1종 2종 3종 </td> <td> SMA275A,B,C (W,P) SMA355A,B,C (W,P) SMA460 (W,P) </td></tr></tbody></table>

##### 4.8.1.2 허용응력

(1) 강관의 허용응력은 4.3~4.7과 KDS 14 30 25의 규정을 준한다.

##### 4.8.1.3 강관의 최소 두께

(1) 구조 내력상 중요한 부재에는 판두께 2.0 mm 이상의 강관을 사용한다.

##### 4.8.1.4 단일강관 부재

(1) 강관이 세장비가 큰 행거, 지주 또는 트러스부재 등에 사용되는 경우에는 바람에 의한 진동을 제한하기 위해 그 강관의 바깥지름은 식 (4.8-1)을 만족시켜야 한다. 단, 특별히 진동에 대한 대책을 고려한 후 그 효과를 풍동시험 등으로 확인한 경우 또는 직접 바람의 영향을 받지 않는 부재에 대해서는 예외로 한다.

<img src="../../assets/c6222a3f2764f25422f767c8f1befde7713061a55ceafe36bad5d1bf5301bf95.gif" alt="KCSC image">               (4.8-1)

여기서, <img src="../../assets/b50ed9e655e9b6d261986f9abbc0a9a02daf165f305010c74bd532ad72dfb08c.gif" alt="KCSC image">: 부재의 길이 또는 유효좌굴길이(m)

<img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image">: 강관의 바깥지름(m)

<img src="../../assets/b7ffb7b64e91d67633b76c63970204de59154c6f9f9ce6c5eef38b35f76ea309.gif" alt="KCSC image">: 강관의 판두께(mm)

(2) (1)의 규정에 따라 설계된 강관부재의 단부를 용접이음하는 경우에는 반드시 온둘레용접을 해야 하고, 그 방법은 일반적으로 필렛용접으로 한다. <img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image">가 <img src="../../assets/8d59bf4dfde2aaa64e7020e7b45868a97ef24b576dcf4066d6c1ffad2fc27913.gif" alt="KCSC image"> 이하의 경우에 대해서는 V형 용접으로 해야 한다.

(3) 부득이하게 연결판이나 리브를 붙일 경우에 그 앞부분은 피로강도가 저하되기 쉬우므로 용접부를 매끈하게 다듬질해야 한다.

##### 4.8.1.5 보강재

###### 4.8.1.5.1 보강재의 최대간격

(1) 강관부재에는 전단 및 비틀림에 의한 좌굴 또는 국부적인 변형을 방지하기 위한 링보강재 또는 다이아프램을 설치하는 것을 원칙으로 하며, 그 최대간격은 바깥지름의 3배로 한다. 단, 식 (4.8-2)의 조건을 만족하는 경우에는 보강재를 생략할 수 있다.

<img src="../../assets/82c99d7a80d6c723787bfd86f466851fc00dfcb712b94d3d4e6c726f2645fbab.gif" alt="KCSC image">                         (4.8-2)

여기서, <img src="../../assets/3008b19ff37305d406ec308a216e556620e72fd7421bc0e66f33187e48987583.gif" alt="KCSC image"> : 강관의 반지름 (mm)

<img src="../../assets/6d2606083267495bdcea23accbaa36a2fa273121d7eb77986f84571ae9baa90e.gif" alt="KCSC image"> : 강관의 판두께 (mm)

###### 4.8.1.5.2 링보강재의 강도

(1) 링보강재의 폭과 두께는 식 (4.8-3)을 만족해야 한다. 단, 집중하중이 작용하는 점에 대해서는 4.8.1.6의 규정에 따라야 한다.

<img src="../../assets/96b98a91855a443e8354184a6233f8e591ec13a2189108f90da7ec0cbf101d84.gif" alt="KCSC image">                       (4.8-3)

여기서, <img src="../../assets/e29bf3d98741683485a80ecd3c66ddbedb8ab74c727d88fbbe229c016898b4e4.gif" alt="KCSC image">: 링보강재의 폭 (mm)

<img src="../../assets/b7ffb7b64e91d67633b76c63970204de59154c6f9f9ce6c5eef38b35f76ea309.gif" alt="KCSC image">: 링보강재의 판두께 (mm)

<img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image">: 강관의 바깥지름 (mm)

##### 4.8.1.6 격점부

(1) 집중하중이 작용하는 격점부나 받침부는 국부적인 변형을 방지하기 위해 링보강재 또는 다이아프램으로 보강하는 것을 원칙으로 한다.

(2) 격점부의 변형량은 식 (4.8-4)를 만족해야 한다.

<img src="../../assets/a1106d1301026e13d076ca9c312a5eb62ad03ca176aea1e962c3b31b804c2314.gif" alt="KCSC image">                         (4.8-4)

여기서, <img src="../../assets/5c85be3273f7ba048a40b81c663758cc0dd262b5a3fb0e07fdbc24e19cff64be.gif" alt="KCSC image"> : 격점부 변형량 (mm)

<img src="../../assets/00f1f0f3a047865fe469771f02ba1ae0ae5129b9e5159210e87619948c98ccb5.gif" alt="KCSC image"> : 강관의 반지름 (mm)

(3) 단면2차모멘트가 일정한 링보강재를 사용하는 경우에는 격점부의 변형량을 식 (4.8-5)에 의해서 구해도 좋다.

① 지지재를 병용하는 경우(그림 4.8-1(a) 참조)

<img src="../../assets/cd14091a714f068e2ed5bfffa1d236a762c7c52033b520b63ad52282af5ef21e.gif" alt="KCSC image">                   (4.8-5(a))

② 링보강재만 사용하는 경우(그림 4.8-1(b) 참조)

<img src="../../assets/14df9c1f496ed5e874a9b28be7af1b6183a90956333e29c0d40998a89e90389a.gif" alt="KCSC image">                   (4.8-5(b))

여기서, <img src="../../assets/7a7b7c4ef0acf65fd561b9ab7ff0135f7d2aa8b0f4f2a5a3506b8bccb33b2b19.gif" alt="KCSC image"> : 작용하중 (N)

<img src="../../assets/e7caaddf2229e87be2de1167a14d036f70eb1dbec65ddbacb2f1cf57d048ad5d.gif" alt="KCSC image">  : 링보강재의 단면 2차 모멘트 (mm4)

<img src="../../assets/fe7dec71b3af917c992073a479944026fee629134b95cae35bafd030ef32afd8.gif" alt="KCSC image">: 탄성계수 (MPa)

<img src="../../assets/dc61981960893a2e9a4e11bd2a0083f42001de5a95664ae1a5a206873c5ba052.gif" alt="KCSC image">

그림 4.8-1 링보강재의 구조

(4) 링보강재의 단면2차모멘트를 산출할 때 강관의 유효폭은 식 (4.8-6)에 따른다.

<img src="../../assets/7ec4217e12396af2bc70e299ea4ac8334b7392ff8f0cd2f85b50e9f2ae682e6f.gif" alt="KCSC image">                     (4.8-6)

여기서,  <img src="../../assets/7b0943ad03863f0ce06e0163e44d30f30b63908e2123398d479c31fb0f67d461.gif" alt="KCSC image"> : 강관의 유효폭 (mm)

<img src="../../assets/00f1f0f3a047865fe469771f02ba1ae0ae5129b9e5159210e87619948c98ccb5.gif" alt="KCSC image"> : 강관의 반지름 (mm)

<img src="../../assets/b7ffb7b64e91d67633b76c63970204de59154c6f9f9ce6c5eef38b35f76ea309.gif" alt="KCSC image"> : 강관의 판두께 (mm)

<img src="../../assets/9dde80bcc5fbbe6acb40aa77b4478def2936b577b8c7161820362bbe34b8509a.gif" alt="KCSC image">

그림 4.8-2 강관의 유효폭

##### 4.8.1.7 굴곡관

(1) 굴곡관을 사용하여 부재를 구성하는 경우에는 굴곡부의 국부응력을 검토하여야 한다. 단, 꺽임각이 식 (4.8-7)을 만족하는 경우에는 직선부재로서 설계해도 좋다.

<img src="../../assets/bc783c93dd24a0454154c13641d6dfd324c27b95c3e8b3ab6be54c2061276afa.gif" alt="KCSC image">                       (4.8-7)

여기서, <img src="../../assets/6e70d3311b2adb2fe18603043fa12518a276a6c41329b7e320e0dd985011f41f.gif" alt="KCSC image"> : 꺽임각(radian), 원호아치의 경우 <img src="../../assets/db3bbb02a5e557e803917e55fc49ff4756699dfe91f1b3673c32594695b0898d.gif" alt="KCSC image">

<img src="../../assets/6d3803f803478921b812bb79cb571130c0cd12504b772fe98920ecf3e0485a25.gif" alt="KCSC image"> : 강관의 지름 (mm)

<img src="../../assets/a78bdd6698201323e6d89898ee85201be5f638102dab20201b90d0fb036a6e76.gif" alt="KCSC image"> : 직선부재의 길이 (mm)

<img src="../../assets/8e3583f1504e1e6b60ad0208c91eb4d288bb0bce471f37574e23db7b90aaafca.gif" alt="KCSC image"> : 아치의 곡률반경 (mm)

##### 4.8.1.8 강관의 연결

(1) 강관과 강관을 축방향으로 연결하는 경우에는 고력볼트 또는 용접에 의한 직접연결을 원칙으로 한다. 다만, 2차부재로서 부득이할 경우는 플랜지 연결로 할 수 있다.

(2) 부재축의 방향이 다른 기타 부재와 강관을 연결하는 경우에는 연결판 연결 또는 가지 연결로 한다.

#### 4.8.2 골조 구조물

##### 4.8.2.1 적용범위

(1) 4.8.2는 트러스, 라멘, 아치 등의 설계에 적용된다.

##### 4.8.2.2 트러스

###### 4.8.2.2.1 트러스의 구성

(1) 트러스 구성은 부재의 중심축과 단면의 도심이 일치하도록 하여 가급적 2차응력이 발생하지 않도록 한다.

(2) 트러스의 절점은 강결에 의한 2차응력이 가능한 한 작도록 한다.

###### 4.8.2.2.2 압축부재의 유효좌굴길이

(1) 트러스 면내

① 현재의 유효좌굴길이는 부재길이로 한다.

② 거세트플레이트에 의하여 현재에 연결된 수직재 및 사재의 유효좌굴길이는 연결고력볼트군의 중심간 거리를 사용해도 된다. 단, 부재길이의 0.8배 이상으로 한다. 또한, 수평브레이싱(수평가새)이나 수직브레이싱(수직가새) 등의 부재에서 부재의 양면에 거세트플레이트를 설치하지 않은 구조에서는 부재길이의 0.9배를 사용한다.

③ 부재의 중간점을 다른 부재가 유효하게 지지하는 경우는 그 지지점 사이를 유효좌굴길이로 사용해도 좋다.

(2) 트러스 면외에 대하여 압축부재의 트러스 면외 유효좌굴길이는 부재의 길이를 사용한다. 단, 수평브레이싱(수평가새), 수직브레이싱(수직가새), 교문브레이싱(교문가새)에 의해 지지된 주 트러스 현재 및 복부판재는 그 지지점간 길이을 유효좌굴길이로 사용해도 좋다.

(3) 축력이 다른 트러스 부재의 경우 면외 유효좌굴길이는 축력의 분포에 따라 적절히 조정할 수 있다.

그림 4.8-3에 표시한 <img src="../../assets/69435cebe0ae9fb32ecfae27882a5f1b073657d4babeb58df01f2d416a7a9d33.gif" alt="KCSC image"> 부재와 같이 <img src="../../assets/e716812edd75a6f5f9babdd1691079209204268808937b0a2a2ac88ab1647a17.gif" alt="KCSC image">, <img src="../../assets/7fa1292b28add24e2ad828e1a1b49df7ebb662611f0e18fdedb2c70c3157eac9.gif" alt="KCSC image">에 크기가 다른 압축력이 작용하고 트러스 면외에 지지재가 없는 경우, 부재 <img src="../../assets/69435cebe0ae9fb32ecfae27882a5f1b073657d4babeb58df01f2d416a7a9d33.gif" alt="KCSC image">의 트러스 면외에 대한 유효좌굴길이 <img src="../../assets/7143c71b94ea4a16e3385cf596ff859cae36e50a19bbe570c065df06c191af22.gif" alt="KCSC image">은 식 (4.8-8)에 의해 구할 수 있다.

<img src="../../assets/92bbde3e9f9f3b07a49f1940b17d5ecf345e808c2fb4855c982606c22a6c53a0.gif" alt="KCSC image">                   (4.8-8)

여기서, <img src="../../assets/d3aef4caf655844a991cceb0672b1a282d0f2a527c5b946b15f1f34e89794063.gif" alt="KCSC image">, <img src="../../assets/325da4a5322a5ed62947756eae2dca7a3aace8bd574a9bb96933e85309ce809f.gif" alt="KCSC image">는 부재 <img src="../../assets/69435cebe0ae9fb32ecfae27882a5f1b073657d4babeb58df01f2d416a7a9d33.gif" alt="KCSC image">의 각 격간 <img src="../../assets/e716812edd75a6f5f9babdd1691079209204268808937b0a2a2ac88ab1647a17.gif" alt="KCSC image">, <img src="../../assets/7fa1292b28add24e2ad828e1a1b49df7ebb662611f0e18fdedb2c70c3157eac9.gif" alt="KCSC image">에 작용하는 압축력이며, <img src="../../assets/8c23c0bc1fb8fffafb1cc1eed63d1c8cf7aa214ff5f14ffd2a2d66b3c89420c3.gif" alt="KCSC image">이다. 또한, 그림 4.8-4에 표시한 K트러스의 수직재 <img src="../../assets/69435cebe0ae9fb32ecfae27882a5f1b073657d4babeb58df01f2d416a7a9d33.gif" alt="KCSC image">와 같이 <img src="../../assets/e716812edd75a6f5f9babdd1691079209204268808937b0a2a2ac88ab1647a17.gif" alt="KCSC image">, <img src="../../assets/7fa1292b28add24e2ad828e1a1b49df7ebb662611f0e18fdedb2c70c3157eac9.gif" alt="KCSC image">에서 부호가 다른 축력이 작용하고 트러스 면외에 지지재가 없는 경우, 부재 <img src="../../assets/69435cebe0ae9fb32ecfae27882a5f1b073657d4babeb58df01f2d416a7a9d33.gif" alt="KCSC image">의 트러스 면외에 대한 유효좌굴길이 <img src="../../assets/7143c71b94ea4a16e3385cf596ff859cae36e50a19bbe570c065df06c191af22.gif" alt="KCSC image">은 식 (4.8-9)에 의해 구할 수 있다.

<img src="../../assets/457c25b3cd05ce09deffc7963bf93a5226193e639e171a0c96259acf141d30e2.gif" alt="KCSC image">            (4.8-9)

단, <img src="../../assets/d3aef4caf655844a991cceb0672b1a282d0f2a527c5b946b15f1f34e89794063.gif" alt="KCSC image">은 압축력의 절대치, <img src="../../assets/325da4a5322a5ed62947756eae2dca7a3aace8bd574a9bb96933e85309ce809f.gif" alt="KCSC image">는 인장력의 절대치로 한다.  또한, 이들 식은 부재<img src="../../assets/69435cebe0ae9fb32ecfae27882a5f1b073657d4babeb58df01f2d416a7a9d33.gif" alt="KCSC image">의 단면이 일정한 경우에 적용할 수 있다.

<table><tbody><tr> <td> <img src="../../assets/acebe2e85324b138e11f2e97d1eb7ea1eb984313f1373a8c9c3d04c3dbb3a8a8.gif" alt="KCSC image">그림 4.8-3  축력이 다른 트러스 현재의 면외 유효좌굴길이 </td> <td> <img src="../../assets/ada13f95a7194ed9081cdbf5413f40c7f88615bf52b6a0cc3a80572c008b7540.gif" alt="KCSC image">그림 4.8-4 축력이 다른 트러스 수직재의 면외 유효좌굴길이 </td></tr></tbody></table>

###### 4.8.2.2.3 직접하중을 받는 부재

(1) 절점 이외의 부위에 하중이 작용하는 경우 부재에 축력이외에 부가적인 휨모멘트가 발생하므로 이를 포함하여 조합응력으로 고려하여야 한다.

###### 4.8.2.2.4 브레이싱

(1) 수평브레이싱(수평가새), 수직브레이싱(수직가새), 교문브레이싱(교문가새)은 주 트러스와 함께 교량이 입체적인 기능을 유지할 수 있도록 충분한 강성을 가져야 하고 그 배치가 적당해야 한다.

(2) 수평브레이싱(수평가새)이나 수직브레이싱(수직가새)에서 부재를 서로 교차시킬 경우에는 부재의 교점은 연결되어야 한다.

###### 4.8.2.2.5  2차응력

(1) 트러스의 절점이 2차응력이 가능한 한 작게 되도록 설계하기 위하여 주 트러스 부재의 높이는 부재길이의 1/10보다 작도록 한다.

(2) 절점의 강접에 의한 2차응력이 무시할 수 없는 범위에 있는 경우에는 2차응력을 고려하여 부재의 응력 검토를 시행하여야 한다.

##### 4.8.2.3 라멘구조

(1) 라멘구조의 설계 시 구조물 전체의 구조 안정성을 확보하기 위하여 골조에 작용하는 연직하중 및 변위에 의한 2차효과를 고려하여야 한다.

(2) 라멘구조에서 압축부재의 유효좌굴길이는 가새골조, 비가새 골조, 단부조건에 따라 구한다. 힌지단을 가지는 가새골조의 좌굴길이계수는 0.7~1.0이며, 힌지단을 가지는 비가새골조의 좌굴길이계수는 2.0 이상으로 한다. 또한, 고정단을 가지는 가새골조는 0.5~0.7을, 고정단을 가지는 비가새골조는 1.0~2.0을 좌굴길이계수로 사용한다.

(3) 비가새골조의 경우, 최소 좌굴길이계수는 1.0이며 일반적으로 좌굴길이계수는 1.0 이상이어야 한다.

(4) 라멘구조는 휨, 축방향력, 전단력의 조합에 대한 안전성을 고려하여 설계한다.

(5) 기초구조물의 회전 및 이동이 예상되는 경우에는 골조의 설계에 그 영향을 고려한다.

##### 4.8.2.4 아치

(1) 아치부재는 축방향 압축력과 휨모멘트를 받는 부재로 설계해야 한다. 휨모멘트가 작은 경우에는 축방향 압축력을 받는 부재로 설계할 수 있다.

(2) 아치 부분의 부재축선은 골조선과 일치시키는 것을 원칙으로 한다.

##### 4.8.2.5 접합부

###### 4.8.2.5.1 트러스

(1) 일반

절점은 가급적 단순한 구조로 하여 각 부재의 연결이 용이하도록 하고, 검사 및 청소 등의 유지관리에 지장이 없도록 한다.

(2) 거세트플레이트

① 부재를 거세트플레이트로 연결하는 고력볼트의 배치는 부재의 축에 대칭으로 하며, 부재와 거세트플레이트와의 접촉면 전체에 이어지도록 한다.

② 트러스 절점에서 현재의 복부판에 거세트플레이트를 겹쳐 붙이는 구조로서 부재 양면에 거세트플레이트를 사용하는 경우, 거세트플레이트의 두께는 강재의 종류에 관계없이 식 (4.8-10)에 의하여 계산한 값을 사용한다.

<img src="../../assets/9dd65d14f2d2440ec3695a2065c4c47a30d922c7da95e178920784f59dc7f0ad.gif" alt="KCSC image">                        (4.8-10)

여기서, <img src="../../assets/6d2606083267495bdcea23accbaa36a2fa273121d7eb77986f84571ae9baa90e.gif" alt="KCSC image"> : 거세트플레이트의 두께 (mm)

<img src="../../assets/bab0c4d47eaab99c939e8c65bdae807379992d145f63bf84d411dc7281dd6162.gif" alt="KCSC image"> : 거세트플레이트로 연결되는 단주 또는 복부판재에 작용하는 최대 부재력 (kN)

<img src="../../assets/517d7a8185ad29543964f327944c936967aefb47e4ad9c9daf35d57ebe6f0716.gif" alt="KCSC image"> : 거세트플레이트로 연결되는 단주 또는 복부판재의 거세트플레이트 면에 접하는 부분의 폭 (mm)

③ 거세트플레이트의 최소두께는 9 mm를 표준으로 한다.

###### 4.8.2.5.2 라멘

(1) 우각부는 보와 기둥의 응력흐름을 원활하게 하고 국부적인 응력집중에 대해서 충분한 고려가 필요하다.

###### 4.8.2.5.3 아치

(1) 아치의 케이블재 등에 의한 접합부는 응력집중 또는 2차응력 발생에 의해 결함이 발생하지 않도록 주의가 필요하다.

##### 4.8.2.6 전체 골조구조에 대한 유의사항

###### 4.8.2.6.1 좌굴

(1) 전체 길이에 비하여 그 간격이 매우 좁은 트러스에서는 전체 좌굴에 대하여 합리적인 방법에 의하여 조사한다.

(2) 라멘구조의 경우, 일반적으로 4.8.2.3에 따라 부재를 설계하면 전체좌굴 조사는 불필요하나, 특수한 형식을 쓰는 경우에는 별도로 엄밀한 계산을 하여 조사한다.

(3) 아치의 경우, 전체 구조의 배치와 형상, 부재 단면 선정에 있어서 아치 면내에 전체 좌굴이 생기지 않도록 한다.

###### 4.8.2.6.2 변위

(1) 골조구조물의 수평 및 수직 변위는 사용목적에 따라 지장이 발생하지 않도록 해야 한다.

###### 4.8.2.6.3 솟음

(1) 필요한 경우 고정하중에 대해 솟음을 두어 제작하도록 하여 완성 형상을 확보할 수 있도록 한다.

##### 4.8.2.7 지점

(1) 각 골조구조의 설계하중이 하부구조로 원활히 전달될 수 있도록 지점부에 대해 세심한 설계가 필요하다.

#### 4.8.3 박판 구조물

##### 4.8.3.1 적용범위

(1) 4.8.3은 박판 평판요소로 구성된 구조물 설계에 적용한다.

##### 4.8.3.2 평판요소의 설계

(1) 평판요소의 설계는 각 부재의 응력상태에 따라 해당되는 요구조건을 만족시키도록 한다.

(2) 특수한 평판요소의 구조해석은 합리적인 하중조건이나 지지조건하에서 실행한다.

##### 4.8.3.3 유효폭

(1) 휨부재 또는 휨을 받는 박판구조물의 평판요소는 변형이나 전단지연 효과를 고려하여 유효폭을 산정하여야 한다. 플랜지의 한쪽 유효폭 λ는 휨모멘트 분포가 부재축에 따라 포물선 분포를 하는 경우는 식 (4.8-11)을 사용하고, 직선분포를 하는 경우는 식 (4.8-12)를 사용한다. 식 (4.8-11)과 식 (4.8-12)에서 <img src="../../assets/7143c71b94ea4a16e3385cf596ff859cae36e50a19bbe570c065df06c191af22.gif" alt="KCSC image">은 지간에 등분포하중이 재하되는 경우에 휨의 변곡점간 거리를 사용하는 것을 원칙으로 한다.

<img src="../../assets/cbe6bad14ec9d62e08235939a34ca86cc284ac325580bd5f443af7c4ba5d79c4.gif" alt="KCSC image">              (4.8-11)

<img src="../../assets/d49d6367a4d6206a89b90b35c33a7c54ebd8e2bebffb16d98459b2537b3e06b4.gif" alt="KCSC image">   (4.8-12)

여기서, λ  : 플랜지 또는 평판의 한쪽 유효폭 (mm)

b  : 복판 또는 리브간격의 1/2 또는 단부에서 플랜지 돌출폭 (mm)

l  : 등가 지간길이 (mm)

<img src="../../assets/fbe7c61d2a7783cd72f9f82b706cb579e83b6d7b8d6d193bbf5d73b6e9c19b64.gif" alt="KCSC image">

그림 4.8-5 플랜지의 유효폭

##### 4.8.3.4 평판의 보강

###### 4.8.3.4.1 면내력을 받는 평판의 보강

(1) 주로 축압축력을 받는 평판의 보강에 관해서는 압축부재 설계에 관한 규정을 따른다.

(2) 평판에 작용하는 면내력이 주로 휨과 전단인 경우에, 후좌굴강도를 어느 정도 기대할 수 있는 경우는 4.5의 복부판 설계 규정을 따른다.

###### 4.8.3.4.2 면외력 또는 면외력과 면내력을 동시에 받는 평판의 보강

(1) 면외력을 받는 평판을 보강하는 경우에는 평판의 휨과 응력이 한계치를 넘지 않도록 보강재의 배치와 강도를 정하는 동시에, 보강재에 대해서도 안전성 조사를 실시하는 것을 원칙으로 한다.

(2) 면외력과 면내력을 동시에 받는 평판을 보강하는 경우에는 각각의 작용에 대해서 안전성을 확보하는 동시에, 이러한 2가지 작용이 동시에 작용된 경우에 대해서도 안전하도록 하는 것을 원칙으로 한다.

##### 4.8.3.5 연결부

(1) 평판의 연결부 설계는 KDS 14 30 25를 따른다.

##### 4.8.3.6 우각부

(1) 라멘구조의 우각부는 보와 기둥의 응력흐름을 원활하게 전달시키는 동시에 우각부 내의 국부적인 응력집중에 대해서 충분히 고려해야 한다.

##### 4.8.3.7 집중하중에 대한 배려

(1) 박판구조물의 하중 집중점에는 수직보강재 또는 다이아프램을 설치하는 것을 원칙으로 한다. 가설과 같이 일시적인 받침부가 되는 부위에는 하중분포 길이를 증가시켜 집중하중을 분산시키도록 한다.

(2) 집중하중이 작용하는 위치의 수직보강재는 다음과 같이 국부좌굴을 고려한 단면에 대해 축방향 압축력을 받는 기둥으로 설계하는 것을 원칙으로 한다.

① 기둥으로서의 유효단면적은 보강재 단면 및 설치 위치에서 양쪽으로 각각 복부판 또는 다이아프램 두께의 12배까지로 한다. 다만, 전체 유효단면적은 보강재 단면적의 1.7배를 넘지 않는 것으로 한다.

② 강도 계산에 쓰이는 단면회전반경은 복부판 또는 다이아프램의 중심선에 대해서 구하며, 유효좌굴길이는 판형 높이의 1/2로 한다.

##### 4.8.3.8 전체구조로서 주의 사항

(1) 부(-)반력이 가능한 한 생기지 않도록 지점조건을 결정한다.

(2) 개단면 판형에는 단면 형상의 유지, 강성 확보 및 횡하중을 받침으로 원활히 전달하기 위해 거더 사이에 가새, 가로보 등을 설치하는 것을 원칙으로 한다. 가새는 2차부재로서 설계하는 것이 원칙이지만, 주하중의 하중분배를 고려하는 경우나 입체 해석에 의해 설계하는 경우에는 1차부재로서 취급해도 좋다. 또한, 지점에서는 각 거더 사이에 수직재나 가로보 설치를 원칙으로 한다.

(3) 박스형 거더에는 중간 다이아프램의 설치를 원칙으로 한다.

(4) 구조물의 완성형상을 관리하기 위해 필요에 따라서 제작변형(솟음)을 부가할 필요가 있다.

#### 4.8.4 관로 및 곡면구조물

##### 4.8.4.1 관로구조물

###### 4.8.4.1.1 적용범위

(1) 4.8.4.1은 관로구조물의 설계에 적용된다.

###### 4.8.4.1.2 적용법규 및 기준

(1) 관로구조물은 종류에 따라 각각의 관련 기준을 준수하여 설계하여야 한다.

###### 4.8.4.1.3 재료

(1) 관로구조물에 사용하는 재료는 법규 및 기준이 있는 경우에는 각각의 기준에 따라야 하며, 없는 경우에는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

###### 4.8.4.1.4 하중

(1) 관로구조물의 설계에 있어서 고려해야 할 하중의 종류와 조합은 법규 및 기준이 있는 경우에는 각각의 기준에 따라야 하며, 없는 경우에는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

###### 4.8.4.1.5 구조 일반

(1) 설계 원칙

관로구조물은 4.8.4.1.4에서 정하는 하중에 대해서 안전하고, 충분한 액밀성 및 기밀성을 가지며, 내구성이 우수하고 점검 및 보수가 용이한 구조로 설계하여야 한다.

(2) 최소 판두께

강재의 판두께는 제작, 운반, 현장시공, 부식, 마모 등을 고려하여 합리적으로 정해야 한다.

(3) 부식

강재의 판두께는 필요에 따라 부식에 대한 적절한 여유분을 고려하여 선정해야 한다.

###### 4.8.4.1.6 안전성 검토

(1) 응력

관로구조물의 응력검토는 원주방향 응력, 축방향 응력, 전단응력 및 합성응력에 대하여 검토하여야 한다.

(2) 좌굴

좌굴에 대한 검토는 합리적인 계산식에 의해 수행한다.

(3) 지진

지진시에 대해서는 구조물의 종류, 제반 특성, 용도, 규모, 입지조건, 관련구조물 및 지반의 지진피해 경험 등을 고려하여 적합한 내진설계법을 적용하여 구조물의 안전성을 검토하여야 한다.

(4) 사용성

필요에 따라 변형, 처짐 등 사용성에 대한 검토를 수행한다.

##### 4.8.4.2 수문

###### 4.8.4.2.1 적용범위

(1) 4.8.4.2는 각종 수문의 설계에 적용한다.

###### 4.8.4.2.2 적용법규 및 기준

(1) 수문의 설계는 하천설계기준, 하천공사 표준시방서 등 관련되는 법규와 기준을 준수하여야 한다.

###### 4.8.4.2.3 재료

(1) 수문에 사용하는 재료는 법규와 기준이 있는 경우에는 그것에 따라야 하며, 없는 경우에는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

###### 4.8.4.2.4 하중

(1) 문체의 설계는 자중, 정수압, 니압, 파압, 부력, 개폐력, 빙압, 지진 시 동수압, 지진시 관성력, 풍하중, 설하중, 온도변화에 의한 영향, 유수에 의한 수압의 변화 및 이로 인한 진동에 따른 하중 증가를 고려해야 한다.

###### 4.8.4.2.5 구조 일반

(1) 설계 원칙

예상되는 하중에 대해서 안전하고 충분한 수밀성이 있으며, 개폐가 용이하고 확실하여야 한다. 또한 내구성이 크고 사용에 있어서 유해한 진동이 없으며, 점검 및 보수가 용이한 구조로 설계하여야 한다.

(2) 구조해석

각 하중에 따라 수문에 발생하는 응력과 변위의 계산은 합리적인 방법으로 수행한다. 특히, 방사형 수문에 대해서는 각주의 좌굴강도를 검토하여야 한다.

(3) 주요 부재의 강성

문체의 각 부는 구조물의 형상을 일정한 수준 이상으로 유지할 수 있는 충분한 강성을 가져야 한다. 문체의 휨에 의한 변형은 허용치 이하로 해야 한다.

(4) 부식

문체에는 물과 접하는 부분 및 마모의 우려가 있는 부재에 대해서는 계산에 의한 판두께에 표 4.8-4의 값 이상을 더한 값을 적용한다. 단, 평상시 물에 접하지 않는 수문의 경우에는 한쪽 면에 대해서 표 4.8-4의 값에 0.5 mm를 감소시켜도 무방하다.

<table><caption>표 4.8-4 부식 여유분(단위 : mm)</caption><tbody><tr> <td> 장소 </td> <td colspan="2"> 스킨플레이트 </td> <td> 기타 주요부재 </td></tr><tr> <td> 접수면 또는 마모면 </td> <td> 한쪽면    </td> <td> 양쪽면 </td> <td> 양쪽면 </td></tr><tr> <td> 평상시 담수중에서 사용 평상시 해수중에서 사용 </td> <td> 1(1) 1.5 </td> <td> 2(1) 3 </td> <td> 2 2 </td></tr><tr> <td colspan="4"> 주) ( ) 안은 마모에 대한 여유두께를 표시하였다. 마모의 우려가 있는 경우는 이 값을 가산한다. </td></tr></tbody></table>

(5) 최소 판두께

문체에 사용하는 주요 부재의 최소 판두께는 부식 여유분을 포함한 강판에서는 6 mm 이상, 형강에서는 5 mm 이상으로 해야 한다.

###### 4.8.4.2.6 안전성 검토

(1) 수문에 생기는 응력의 검토는 4.8.4.2.5(2)의 규정에 의해 계산된 응력에 대한 안전성 검토를 수행한다. 지진하중을 고려할 때의 안전율은 평상시 안전율의 2/3로 감소된 값을 적용할 수 있다. 단, PS강재는 해당되지 않는다.

###### 4.8.4.2.7 구조 설계

(1) 방사형 수문

① 형상 및 구조

방사형 수문은 사용 목적에 적합한 형상이어야 하며, 안전하고 확실하게 개폐되는 구조로 하고, 부분 개방 시에도 진동이 생기지 않도록 해야 한다.

② 가구

각 가구는 원칙적으로 트라니온부를 고정으로 하고, 각주 및 주형의 중립축을 연결한 라멘구조로서 계산한다.

③ 각주 및 각주 사이의 연결트러스

각주의 수평면 내 좌굴에 대한 유효좌굴길이에 대해서는 트라니온핀 중심에서 주형의 중립축까지로 하고, 수직면내의 유효좌굴길이에 대해서는 트러스형식의 보강을 하는 경우는 연결트러스의 격점 간 거리로 한다. 각주 및 각주 사이의 연결트러스는 축력 이외에 자중 및 개폐시의 트라니온부의 마찰에 의한 휨모멘트, 개폐력에 의한 하중을 고려하여 부재단면을 결정해야 한다.

④ 각주 사이의 연결트러스의 접합부

트러스형식의 보강을 하는 경우, 각주 사이의 연결트러스의 접합부는 트러스 격점에 대한 강도를 유지할 수 있는 구조로 해야 한다.

⑤ 정착장치

정착장치는 문체의 받침부에서 전체 수압하중을 집중적으로 받는 주요 부분이므로, 이 하중을 안전하고 확실하게 콘크리트 내부로 넓게 분산시켜서 전달하는 구조로 하고 사용 목적에 부합되는 형식의 것을 선정해야 한다.

(2) 미닫이식 수문

① 형상

미닫이식 수문은 사용 목적에 따라서 확실히 개폐되고, 저부 방류 때에도 가급적 진동이 적고, 하향력 또는 상향력이 적은 형상으로 해야 한다.

② 주형

주형은 각 보가 전체 수압을 합리적으로 분담할 수 있는 일정 수준 이상의 강도 및 강성이 있는 형상으로 해야 한다.

③ 보조보

보조보는 스킨플레이트의 지지 보강 및 주형의 연결 보강, 문체 전체의 강도 등을 고려하여 배치하고, 각각에 적합한 구조 형상으로 해야 한다.

④ 단부보

단부보는 수압으로 인한 하중을 안전하게 주 롤러에 전달할 수 있는 구조로 해야 한다.

⑤ 주 롤러

주 롤러는 모든 개방단계에 있어서 수압하중, 자중 및 풍하중 등을 안전하게 문의 접촉부에 전달할 수 있도록 그 크기, 개수, 장치의 위치 등을 정해야 한다. 또한, 하중을 받은 상태에서 원활히 회전되고, 유지관리가 용이해야 한다.

⑥ 문 접촉부

문 접촉부는 문체의 받침부에서 하중을 안전하게 지지구조물에 전달하는 구조로 하고 사용 목적에 따라 적절한 형상이어야 한다.

##### 4.8.4.3 저장탱크

###### 4.8.4.3.1 적용 범위

(1) 4.8.4.3은 저장탱크의 설계에 적용한다.

###### 4.8.4.3.2 적용 법규 및 기준

(1) 저장탱크는 재해방지를 목적으로 제정된 구조상 또는 취급상 관련 법규와 기준을 준수하여 설계하여야 한다.

###### 4.8.4.3.3 재료

(1) 저장탱크의 재료는 법규 또는 기준이 있는 경우는 그것에 따라야 하며, 없는 경우는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

###### 4.8.4.3.4 하중

(1) 저장탱크의 설계에 있어서 고려해야 할 하중의 종류와 조합은 법규 또는 기준이 있는 경우에는 그것에 따라야 하며, 없는 경우에는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

###### 4.8.4.3.5 구조 일반

(1) 설계 원칙

저장탱크는 예상되는 하중에 대해서 안전하고, 충분한 액밀성 또는 기밀성을 갖추어야 한다. 또한, 내구성이 우수하며, 점검 및 보수가 용이한 구조로 설계한다.

(2) 저장 능력

저장 능력은 법규 또는 기준이 있는 경우에는 그것에 따라야 하며, 없는 경우에는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

(3) 판두께의 최솟값 및 최댓값

저장탱크에 사용하는 강재는 사용 목적에 따라 적절한 최소  및 최대 판두께를 설정하여 적용하여야 한다.

(4) 부식

부식 및 마모에 대비한 여유분은 다음의 조항에 따라야 한다.

① 부식 또는 마모가 예상되는 부분에 대해서는 부식 여유분을 추가시켜야 한다.

② 사용하는 부분에 따라서 부식의 진행 상황이 다를 것으로 예상되는 경우에는 모든 부분에 동일한 부식 여유분을 적용하지 않아도 좋다.

###### 4.8.4.3.6 안전성 검토

(1) 저장탱크에 생기는 응력은 합리적인 계산식을 사용하여 산출하고, 안전성을 검토해야 한다.

###### 4.8.4.3.7 구조 설계

(1) 저장탱크의 애뉴라판 설계에 있어서는 기초의 형식과 앵커의 유무 등을 고려하여 매우 안전하도록 설계해야 한다.

(2) 내력을 갖춘 저장탱크의 측판과 지붕판의 접합부는 너클플레이트 또는 컴프렉션링 형식으로 한다.

(3) 지붕의 설계에 있어서는 지붕형식 종류의 특성을 고려해야 한다.

(4) 노즐 및 부속품 장치부는 일반적으로 운전 중외에도 지진, 강풍, 온도변화에 의한 변위에 대해서 안전한 구조로 한다.

(5) 지지방법, 지지부재의 배치 및 본체에 대한 설치방법은 최대부하를 고려하여 결정한다.

(6) 앵커 설계 시 온도변화에 의한 측판의 변위를 고려해야 한다.

(7) 저장탱크에 단열을 하는 경우 요구 단열성능을 만족시키는 동시에 작용하중에 대해 충분한 강도를 갖추어야 한다.

###### 4.8.4.3.8 내진설계

(1) 내진설계에는 저장탱크 구조의 종류, 제반 특성, 중요도, 규모, 입지조건, 관련 구조물 및 지반의 지진피해 기록 등을 종합적으로 감안하여 적합한 내진설계 방법을 적용하여 수행하여야 한다.

###### 4.8.4.3.9 기초 설계

(1) 기초의 설계에 있어서는 저장탱크의 규모, 형상, 용도, 구조 등의 특성을 고려하여 상부구조물의 설계개념에 부합하도록 하여야 하며, 설치 지점의 지반 및 환경조건에 적합하여야 한다.

#### 4.8.5 철탑구조물

##### 4.8.5.1 일반규정

###### 4.8.5.1.1 적용범위

(1) 4.8.5에서는 조명탑·통신탑·송전탑·관람탑·광고탑 등의 철탑류, 강제 굴뚝류, 그 밖의 탑체 형상을 만드는 강구조물의 구조설계에 적용한다.

(2) 4.8.5에서 규정하는 이외의 사항에 대해서는 그 밖의 관련 기준 또는 지침에 따른다.

###### 4.8.5.1.2 녹⋅부식에 대한 고려

(1) 구조물 각부의 단면은 녹․부식을 고려하여 설계한다.

##### 4.8.5.2 재료 및 허용응력

###### 4.8.5.2.1 구조재료의 품질․형상․치수 및 정수

(1) 구조재료의 품질, 형상, 치수, 정수는 강재에 대해서 본 기준을 따르고, 그 밖의 재료에 대해서는 관련 KS표준 및 지침에 따른다.

(2) 구조용 와이어로프는 아연도금된 것을 사용하며, 품질, 형상, 치수는 설계에서 가정된 조건을 만족해야 한다. 구조용 와이어로프의 탄성계수는 실험에 기초하여 정하는 것을 원칙으로 한다.

###### 4.8.5.2.2 구조재료의 허용응력

(1) 구조재료의 허용응력은 4.3~4.7을 따르고, 그 밖의 재료에 대해서는 관련 기준 혹은 지침에 따른다.

(2) 철탑의 지지에 사용되는 지선(구조용 와이어로프) 및 정착부의 허용내하력은 절단 하중 및 정착강도의 1/3.5로 하고, 단기응력에 대한 할증은 하지 않는다.

(3) 강재굴뚝과 같이 지름-두께비가 큰 원통을 사용하는 경우에는 국부좌굴을 고려한 허용응력을 사용한다.

##### 4.8.5.3 하중 및 응력 산정

###### 4.8.5.3.1 설계하중

(1) 설계하중은 원칙적으로 KDS 14 30 05를 따르고, 세부사항은 관련 지침에 따른다.

###### 4.8.5.3.2 바람의 동적효과

(1) 진동이 발생하기 쉬운 구조물에 대해서는 바람에 의한 동적효과를 고려한다.

###### 4.8.5.3.3 지진하중

(1) 지진하중에 대한 안전성 확인이 필요한 특수한 철탑은 관련 지침에 따른다.

###### 4.8.5.3.4 빙설하중

(1) 지선 또는 전선에 착빙, 착설이 발생하는 지역 및 탑체의 구조에 다량의 적설이 예상되는 지역에서는 이들의 영향을 고려한다.

###### 4.8.5.3.5 온도 응력

(1) 온도변화에 따라 특히 큰 응력이 생기는 구조물에서는 그 영향을 고려한다.

###### 4.8.5.3.6 응력 산정

(1) 응력의 산정은 원칙적으로 탄성설계를 따른다.

###### 4.8.5.3.7 설계응력

(1) 구조물 각부의 응력 조합은 KDS 14 30 05를 따르고, 지선 또는 전선이 있는 철탑의 경우 다음의 (2)를 따른다.

(2) 지선 및 전선이 있는 구조물에 있어서는 평균온도 시 응력에 최저온도 시에 대한 지선 및 전선의 인장력에 대한 응력을 가산한다. 또한, 가섭선 및 지선에 착빙 또는 착설이 생기는 경우에는 이에 의해 풍하중을 받는 면적의 증대를 고려한다.

##### 4.8.5.4 각부 구조의 설계

###### 4.8.5.4.1 접합

(1) 접합은 KDS 14 30 25를 따른다.

(2) 철탑구조에서는 볼트 접합을 사용할 수 있다. 볼트 구멍의 직경은 볼트 직경보다 1.0 mm 큰 것을 최대로 한다.

###### 4.8.5.4.2 보, 압축부재, 인장부재

(1) 보, 압축부재 및 인장부재의 설계는 4.2~4.5를 따른다.

###### 4.8.5.4.3 폭두께비가 큰 원통의 압축․휨 및 전단

(1) 폭두께비가 큰 원통의 휨 압축측 응력은 관련 지침에 따라 검토한다.

###### 4.8.5.4.4 탑체의 단면 변형에 대한 고려

(1) 얇은 원통 혹은 다각형 평면을 갖는 트러스로 된 철탑 구조물에서는 그 횡단면 변형에 의한 지장이 생기지 않도록 한다.

###### 4.8.5.4.5 변형

(1) 변형은 사용목적에 대하여 지장이 없도록 한다.

###### 4.8.5.4.6 강재굴뚝 등의 개구부

(1) 강재굴뚝 원통에 개구부가 있는 경우에서는 원통 전체의 변형 형상의 변화를 고려하도록 하고, 개구에 따른 응력분포 변화와 우각부 응력집중을 고려하여 개구부 주위 단면을 할증하여 계산하며, 우각부에서는 적당한 곡률을 가지게 한다.

###### 4.8.5.4.7 주각 및 정착부

(1) 주각부의 설계는 관련 지침에 따른다.

(2) 건물 위에 철탑을 설치하는 경우는 철탑으로부터의 하중을 건물에 안전하게 전달할 수 있도록 설계한다.

(3) 철탑의 주구조재를 직접 콘크리트 속에 매립하는 경우에는 철탑 하중을 안전하게 기초에 전달시키도록 한다.

(4) 강재굴뚝의 주구조체 정착부는 주구조체로부터의 하중을 안전하게 전달하도록 한다. 또한 앵커볼트를 주구조체의 외측만에 배치할 때에는 편심의 영향을 고려한다.

###### 4.8.5.4.8 기초

(1) 기초설계는 원칙적으로 이 기준 또는 콘크리트구조설계기준을 따른다. 또한, 주구조재와 기초간의 부착설계 또한 콘크리트구조설계기준을 따른다.

(2) 기초부에 단기 인발력이 작용하는 경우, 직접기초에 있어서는 기초 자중 및 기초 상부 흙의 자중에 대하여 저항하도록 하고, 말뚝기초에 있어서는 말뚝에 의한 허용인발저항값을 가산한다. 인발력 이외의 모멘트를 동시에 받는 경우에는 허용인발저항값을 감소시킨다.

(3) 기초부에 단기 수평력이 작용하는 경우, 직접기초에 있어서는 기초부 저면의 마찰력이 저항하는 것으로 하고, 말뚝기초에 있어서는 말뚝의 수평저항에 의한 것으로 한다. 기초부 주변의 흙을 충분히 다짐한 경우에 한하여 측압에 따른 흙의 수평저항을 고려할 수 있다.

#### 4.8.6 케이블 구조물

##### 4.8.6.1 적용범위

(1) 4.8.6은 케이블을 기본 부재로 하는 구조물 및 케이블 부재와 케이블을 지지하거나, 또는 케이블에 의해 지지되는 구조 부재로 이루어진 구조물 등 케이블을 주요부재로 하는 구조물의 설계에 적용한다.

##### 4.8.6.2 케이블부재

###### 4.8.6.2.1 재료 종류

(1) 로프 강선의 종류 및 규격은 관련 KS를 따른다.

###### 4.8.6.2.2 재료의 정수 및 강도

(1) 로프 및 평행강선 케이블의 탄성계수, 인장강도, 안전율은 관련 KS를 따른다.

###### 4.8.6.2.3 곡선부

(1) 케이블 곡선부는 완만한 곡률의 유지를 위하여 안장, 활차 등을 배치하여 휨, 조임응력에 의한 강도저하 및 휨에 의한 2차응력을 경감시키는 것으로 한다.

###### 4.8.6.2.4 정착부

(1) 중간 정착부

케이블의 중간 정착은 금속슬리브에 의한 압축정착 및 케이블밴드, 클램프에 의한 마찰정착을 사용하는 것을 원칙으로 하고, 조임응력에 의한 강도저하 등을 충분히 배려하여 정착력, 정착길이 등을 결정한다.

(2) 단부 정착부

케이블의 단부 정착은 압축정착, 아이압축정착, 소켓정착을 원칙으로 한다. 다만, 아이압축정착은 휨과 조임응력에 의한 강도저하 등을 피할 수 있는 대책을 마련한다.

###### 4.8.6.2.5 방식과 방호

(1) 케이블의 설계에서는 방식 대책을 충분히 검토하여야 하며, 특히 주요 부재로 사용하는 케이블은 피복을 실시하는 것을 원칙으로 한다. 또한, 케이블 사용시에 손상을 받을 가능성이 있는 경우에는 특별한 방호책을 강구한다.

##### 4.8.6.3 케이블지지 구조부재

###### 4.8.6.3.1 일반

(1) 4.8.6.3은 케이블을 지지하거나, 또는 케이블에 의해 지지되는 구조부재에 관한 구조설계에 적용한다.

###### 4.8.6.3.2 유효폭

(1) 케이블 장력에 의한 전단지연현상이 발생하는 지지구조물부재는 필요하면 적절한 유효폭을 설정한다. 전단지연현상으로 인한 부가모멘트를 고려한 유효폭의 설정은 관련구조물의 규정에 준하며, 규정이 없는 경우에는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

###### 4.8.6.3.3 유효좌굴길이

(1) 케이블과 탄성 지지상태에 있는 지지구조부재는 필요하면 적절한 유효좌굴길이를 설정한다. 유효좌굴길이의 설정은 관련구조물의 규정에 준하며, 규정이 없는 경우에는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

###### 4.8.6.3.4 정착구조

(1) 케이블 정착구조는 응력집중을 충분히 고려하여 지지구조부재의 각 부분에 원활하게 힘이 전달될 수 있는 구조로 하며, 필요하면 합리적인 보강을 실시한다. 또한, 케이블의 시공성 및 절곡에 의한 2차응력도 고려하여야 한다.

###### 4.8.6.3.5 수평받침

(1) 지지구조부재의 수평받침은 소요 이동량에 대해 충분히 대처할 수 있도록 고려한다.

###### 4.8.6.3.6 고정

(1) 케이블의 고정은 중력식을 원칙으로 하고, 고정판에 대해서는 고정블록 전체에 원활하게 힘이 전달되는 구조로 한다. 또한, 시공성은 물론 유지관리의 용이성 및 미관도 고려하여야 한다.

##### 4.8.6.4 구조해석

###### 4.8.6.4.1 해석방법

(1) 케이블구조물의 구조해석은 초기형상을 고려한 유한변위이론을 사용하여 정적 탄성해석을 실시하는 것을 원칙으로 하나, 필요하다고 인정되는 경우에는 동적해석을 실시한다. 또한, 사용하는 프로그램은 적정성이 충분히 검증된 것이라야 한다.

###### 4.8.6.4.2 계산상의 가정

(1) 케이블구조물의 설계계산에서는 케이블부재 휨강성의 영향과 케이블의 신장에 의한 미소한 처짐의 영향은 무시한다. 또한, 지지구조부재에 대해서는 관련구조물의 기준 등이 정해진 경우에는 그것에 준하고, 없는 경우에는 합리적인 자료에 기초하여 판단하고 근거를 제시한다.

##### 4.8.6.5 구조설계

###### 4.8.6.5.1 일반

(1) 4.8.6.5는 케이블구조물의 구조설계 중 케이블 구조형식의 특수한 항목에 대해서 규정하나, 기타 여러 가지의 규정은 해당하는 다른 시방서, 지침, 규격 등의 규정에 근거한다.

###### 4.8.6.5.2 형상결정

(1) 케이블구조물은 완공 후에 케이블의 프리스트레스를 포함하여 설계된 장력상태이므로 구조계 전체가 설계한 형상이 되도록 사전에 형상을 결정한다.

###### 4.8.6.5.3 프리스트레스

(1) 프리스트레스를 도입하는 경우에는 지지구조부재의 단면력을 저감하고 케이블 구조물의 구조특성에 대한 장점을 살릴 수 있도록 프리스트레스 도입량을 결정하며, 이를 각 부재 설계에 반영한다. 또한, 프리스트레스의 도입방법과 관리방법에 대해서도 충분히 검토하여야 한다.

###### 4.8.6.5.4 처짐과 부반력

(1) 케이블구조물의 처짐은 구조물의 형상을 고려하여 충분히 검토하고, 구조물의 사용성을 저하시키는 일이 없도록 한다. 또한, 부반력에 대해서도 충분히 검토하여 안전성을 확인하고, 필요에 따라 상쇄질량 및 합리적인 보강을 실시한다.

###### 4.8.6.5.5 동적효과

(1) 케이블구조물의 설계에서 충격, 바람 및 지진 등에 의한 동적효과를 구조물 형상에 유의하여 충분히 검토하고, 필요한 경우 합리적인 조치를 강구한다.

###### 4.8.6.5.6 온도변화

(1) 케이블부재, 지지구조부재의 각 부분에 온도변화의 영향을 충분히 고려하고, 가설 상황에 따라 합리적인 조치를 강구한다.

###### 4.8.6.5.7 크리프와 릴랙세이션

(1) 케이블부재 설계 시 콘크리트 크리프와 강재 릴랙세이션의 영향을 고려하여 충분히 검토하고, 필요한 경우에 합리적인 조치를 강구한다.

###### 4.8.6.5.8 지점이동

(1) 각 지점의 부등침하에 의한 지점이동의 영향을 고려할 필요가 있는 경우에는 설계에 고려하여 충분한 검토를 실시한다.

###### 4.8.6.5.9 시공단계의 고려

(1) 케이블구조물에서는 필요에 따라서 시공중의 안전성을 조사하고 설계에 반영한다. 또, 가설공법의 특성, 기자재의 배치 등에 대해서도 유의하여야 한다.

###### 4.8.6.5.10 제작 및 가설 오차

(1) 케이블구조물에서 제작 및 가설 오차의 영향을 필요에 따라서 설계에 고려한다. 또한, 시공시의 관리방법에 대해서도 유의한다.

#### 4.8.7 말뚝 및 널말뚝 구조물

##### 4.8.7.1 일반규정

###### 4.8.7.1.1 적용범위

(1) 4.8.7은 강말뚝 및 강널말뚝의 설계에 적용한다.

###### 4.8.7.1.2 사용재료 및 강도

(1) 강재의 강도는 표 4.8-5의 설계강도를 표준으로 한다.

<table><caption>표 4.8-5 말뚝 강재의 설계강도</caption><tbody><tr> <td> 구분 </td> <td> 규격 </td> <td> 기호 </td> <td colspan="2"> 설계강도 (MPa) </td></tr><tr> <td rowspan="2"> 강관말뚝 </td> <td rowspan="2"> KS F 4602 </td> <td> STP275 </td> <td colspan="2"> 275 </td></tr><tr> <td> STP355 </td> <td colspan="2"> 355 </td></tr><tr> <td rowspan="3"> H형강 말뚝 </td> <td rowspan="3"> KS F 4603 </td> <td> SHP275 </td> <td> t≦16mm t&gt;16mm </td> <td> 275 265 </td></tr><tr> <td> SHP275W </td> <td> t≦16mm t&gt;16mm </td> <td> 275 265 </td></tr><tr> <td> SHP355W </td> <td> t≦16mm t&gt;16mm </td> <td> 355 345 </td></tr><tr> <td rowspan="2"> 열간압연 강널말뚝 </td> <td rowspan="2"> KS F 4604 </td> <td> SY300,W </td> <td colspan="2"> 300 </td></tr><tr> <td> SY400,W </td> <td colspan="2"> 400 </td></tr><tr> <td rowspan="2"> 강관널말뚝 </td> <td rowspan="2"> KS F 4605 </td> <td> SKY400 </td> <td colspan="2"> 235 </td></tr><tr> <td> SKY490 </td> <td colspan="2"> 315 </td></tr></tbody></table>

###### 4.8.7.1.3 설계를 위한 지반정수

(1) 강말뚝 및 강널말뚝 구조물의 설계에 사용하는 지반의 모든 정수는 지반조사 및 토질시험의 결과를 종합적으로 판단하여 결정하여야 한다.

##### 4.8.7.2 말뚝의 설계

###### 4.8.7.2.1 설계 기본사항

(1) 말뚝머리부에 발생하는 축방향력은 말뚝의 허용지지력을 초과해서는 안 된다. 또한, 말뚝의 단면력과 변위는 허용범위 이내이어야 한다.

###### 4.8.7.2.2 말뚝 제원의 가정

(1) 설계조건을 충분히 고려하여 말뚝의 재질, 지름, 길이, 개수, 배열, 말뚝머리의 고정조건 등 제원을 결정하여야 한다.

###### 4.8.7.2.3 말뚝의 허용지지력

(1) 외말뚝의 허용연직압축지지력, 허용연직인발지지력, 부주면마찰력, 허용수평지지력 및 무리말뚝의 영향에 대하여 검토하여야 한다.

###### 4.8.7.2.4 말뚝의 스프링정수

(1) 외말뚝의 축방향 스프링정수는 시험을 통해 하중-침하량 곡선으로부터 구하며, 기존의 시험에 기초한 결과를 이용하여 추정할 수도 있다.

(2) 외말뚝의 축직각방향 스프링정수는 수평방향 지반반력계수를 이용하여 탄성지반 위의 보이론을 기초로 산출하여야 한다.

###### 4.8.7.2.5 말뚝머리 반력 및 변위의 계산

(1) 말뚝반력과 변위량은 확대기초를 강체로 보고 확대기초의 변위(연직, 수평 회전 변위)를 고려한 탄성해석법(변위법)으로 계산하는 것을 원칙으로 한다.

###### 4.8.7.2.6 말뚝 본체의 설계

(1) 말뚝 단면력에 대한 검토

① 말뚝본체의 축력은 하중전이 특성을 고려하여 구하며, 축직각방향력 및 모멘트에 의한 단면력은 말뚝을 탄성지반 위의 보로 가정하여 구한다.

② 말뚝본체 각 부분은 축력, 휨모멘트 및 전단력에 대하여 안전하여야 한다. 또한, 전 길이가 땅속에 근입된 말뚝은 단주로 간주하여 설계한다.

③ 일반적인 환경에서 강관말뚝의 부식두께는 외측 2 mm로 한다.

(2) 이음

① 말뚝의 이음은 시공중 및 완공 후에 작용하는 하중에 대해 안전하여야 한다.

② 이음의 위치는 단면에 여유가 있고, 부식 등의 영향이 적은 곳으로 설정한다.

(3) 말뚝과 확대기초의 결합부

말뚝과 확대기초의 결합부는 말뚝머리 고정으로 설계하고, 결합부에 생기는 모든 응력들에 대해서 안전하도록 설계하여야 한다.

(4) 시공 시의 검토

말뚝은 시공 시와 시공오차에 따른 응력(기성말뚝의 경우 운반 및 타설 과정에서 발생될 수 있는 응력)에 대하여 안전하여야 한다.

###### 4.8.7.2.7 구조세칙

(1) 강말뚝은 KS F 4602 및 KS F 4603의 규격에 적합한 것을 표준으로 한다.

(2) 강관말뚝의 현장이음은 원칙적으로 전둘레·전두께 아크용접으로 이음한다. H형강 말뚝의 경우는 말뚝 본체 상호의 맞대기용접 혹은 덧붙임판을 사용한 필렛용접 중 어느 것을 사용해도 좋다.

##### 4.8.7.3 강널말뚝의 설계

###### 4.8.7.3.1 적용범위

(1) 이 절은 자립식, 타이로드식, 버팀대식 강널말뚝의 설계에 적용한다.

###### 4.8.7.3.2 설계의 기본

(1) 토압, 수압 등의 외력에 의해 발생하는 단면력은 강널말뚝의 강도 이하이어야 하며, 또한 허용범위의 변위를 초과하지 않도록 설계하여야 한다.

###### 4.8.7.3.3 외력산정

(1) 토압

널말뚝에 작용하는 토압은 토질, 구조물의 종류, 지반-구조물 상호작용을 고려하여 산정한다.

(2) 잔류수압

잔류수압은 전면수위와 잔류수위에 따라서 산출한다.

###### 4.8.7.3.4 자립식 널말뚝의 설계

(1) 가상 지표면

널말뚝벽 위치에 작용하는 주동토압과 잔류수압의 합이 수동토압과 같은 위치를 가상 지표면으로 한다.

(2) 단면력 산정

강널말뚝의 단면력은 4.8.7.3.3의 토압, 잔류수압 외에 필요한 하중을 고려하여 계산한다.

(3) 단면력에 대한 검토

모멘트에 의하여 말뚝에 발생하는 휨응력은 식 (4.8-13)을 만족하여야 한다.

<img src="../../assets/c561e624f158ac7ae0b0d0a852a5621952e27d3ebcb0fb9502bb81aa3d45660a.gif" alt="KCSC image">                       (4.8-13)

여기서, <img src="../../assets/ebb37ad5e15d9778b38f99a87a183d30e06ffd5611e7930ebedda3488628423f.gif" alt="KCSC image"> : 널말뚝의 허용휨응력 (MPa )

<img src="../../assets/eb59b4c06e6d41e8b1b666be0f2f641bdd5702307c83f033c1c043e7b94dd73a.gif" alt="KCSC image"> : 설계휨모멘트 ( N·mm )

<img src="../../assets/d49840344b8c2a8bdcbd2770c5a2bca35e3de573735d04157a330958a43aa39e.gif" alt="KCSC image">  : 단면계수 (mm3 )

(4) 근입장

근입장은 선단이 충분히 지중에 지지되는 길이로 한다.

(5) 변위량의 검토

변위량은 널말뚝 윗면에 대해서 구하며, 허용변위보다 작아야한다.

(6) 사면활동에 대한 검토

연약지반에 설치한 자립식 널말뚝에 대해서는 널말뚝 근입 선단깊이 이하의 사면활동면을 가정하여 사면활동에 대하여 검토한다.

###### 4.8.7.3.5 타이로드식 널말뚝의 설계

(1) 타이로드 설치 위치의 결정

타이로드의 설치 위치는 시공 난이도, 공사비 등을 고려하여 결정한다.

(2) 근입장

널말뚝의 근입장은 주동토압 및 잔류수압에 의한 타이로드 설치점에 관한 모멘트와 수동토압에 의한 타이로드 설치점에 관한 모멘트의 비가 소요 안전율 이상이 되도록 정한다.

(3) 단면력 계산법

타이로드식 널말뚝에 작용하는 최대 휨모멘트는 타이로드 설치점 및 해저면을 지점으로 가정하고, 해저면 위의 토압과 잔류수압이 하중으로 작용하는 단순보로 가정하여 구한다.

(4) 휨모멘트에 대한 검토

타이로드식 널말뚝 본체의 휨모멘트는 식 (4.8-13)을 이용하여 검토한다.

(5) 사면활동에 대한 검토

연약지반에 설치한 타이로드식 널말뚝에 대해서는 널말뚝 하단 이하를 통과하는 사면활동에 대하여 검토하여야 한다.

(6) 타이로드의 설계

타이로드에 작용하는 장력은 다음 식에 의해 산정하며, 타이로드 인장강도와의 비율과 안전율을 이용하여 검토하여야 한다.

<img src="../../assets/0ca483632ecf747fdf1a7a0f34736b2638a3c66d76a1583848b25de0a31687c9.gif" alt="KCSC image">                     (4.8-14)

여기서, <img src="../../assets/81bf417b54aab3dfc97e6494a1a439436b02d070656aad5ec48761ca927bac86.gif" alt="KCSC image"> : 타이로드의 장력 (N)

<img src="../../assets/1e562275b03e250f6fbcb08dc14ffde222c85f8ede569a8d88c2a5c6a4b6245e.gif" alt="KCSC image"> : 타이로드의 설치점 반력 (N/mm)

<img src="../../assets/2ac0986a85a3dbdcdef39891839fce1a6acd448ccb081b65f53bf19eb10344c8.gif" alt="KCSC image">  : 타이로드 설치 간격 (mm)

<img src="../../assets/6e70d3311b2adb2fe18603043fa12518a276a6c41329b7e320e0dd985011f41f.gif" alt="KCSC image"> : 수평면에 대한 타이로드 경사각 (°)

(7) 띠장의 설계

① 띠장의 최대 휨모멘트는 다음 식과 같다.

<img src="../../assets/af8b2b7bacaa6bc4c800c31da4241ce005ca9c8e131839db97f88bb32ee00242.gif" alt="KCSC image">                       (4.8-15)

여기서, <img src="../../assets/ed22a31319fbe8c7b0d344da875974dcc95eab08b689ae3956699458eb0f5d38.gif" alt="KCSC image"> : 띠장의 최대 휨모멘트 (N·mm)

<img src="../../assets/81bf417b54aab3dfc97e6494a1a439436b02d070656aad5ec48761ca927bac86.gif" alt="KCSC image"> : 식 (4.8-14)에 의한 타이로드 장력 (N)

② 띠장의 휨모멘트에 대한 검토

띠장의 휨모멘트는 식 (4.8-13)을 이용하여 검토한다.

(8) 버팀공의 설계

① 버팀공의 구조형식에는 버팀판, 버팀널말뚝, 버팀직선말뚝, 버팀틀말뚝 등이 있으며, 여기서는 버팀판 및 버팀널말뚝의 설계에 한정한다.

② 버팀공의 설치 위치는 강널말뚝의 주동붕괴면과 버팀공 수동붕괴면을 고려하여 결정한다.

③ 버팀판의 설계

가. 버팀판 앞면의 수동토압 및 타이로드 장력과 버팀판 뒷면의 주동토압의 비가 소요 안전율 이상이 되도록 설치 높이와 깊이를 정한다.

나. 단면력의 계산

일반적으로는 근사적으로 토압을 등분포 하중으로 간주하고, 수평방향으로는 연속판, 수직방향으로는 캔틸레버판으로 가정하여 다음의 식에 의해 최대 휨모멘트를 구한다.

<img src="../../assets/182083661e48542ab3747288323a12e63a561758c8b08bf578a0e038efd1a326.gif" alt="KCSC image">                       (4.8-16)

여기서, <img src="../../assets/a751b044fbca1b2c986982e79803f66875d79b3ec9cf44cab0afc7b0bb05310e.gif" alt="KCSC image"> : 수평방향 최대 휨모멘트 (N·mm)

<img src="../../assets/9924c3fb86f2a6b16a8cebe04fca7cff681b4a5fe843158dd3ee94a1cb2c6c87.gif" alt="KCSC image"> : 수직방향의 최대 휨모멘트 (N·mm)

<img src="../../assets/b2c5b4900e377e143d40f88297eb14f2bc7f4e8e2738c5faa603e66460946778.gif" alt="KCSC image"> : 버팀판의 높이 (mm)

④ 버팀널말뚝의 설계

가. 타이로드 설치점 아래의 강널말뚝 길이를 긴 말뚝으로 간주할 수 있는 경우

강널말뚝과 해저면의 교차점을 통과하는 주동붕괴면과 타이로드 설치점으로부터 아래 <img src="../../assets/c274d7f9c2a843d6c73936e8698f7eacc207c6ee51fb48f4800c5f96c29753fd.gif" alt="KCSC image"> (<img src="../../assets/128e7da00113997d9dcbb03d459efefec6f70a3347e78a5ab80789e1adf14281.gif" alt="KCSC image">: 휨모멘트 제1영점)의 위치를 통과하는 수동붕괴면이 타이로드 설치점 밑에서 교차되지 않도록 설치한다.

나. 긴 말뚝으로 간주할 수 없는 경우

타이로드 설치점에서 아래 <img src="../../assets/d4731e612c2c998d5b904daa62df57b0f8c1054ebda0aba6f70469b645f7ce4e.gif" alt="KCSC image"> (<img src="../../assets/128e7da00113997d9dcbb03d459efefec6f70a3347e78a5ab80789e1adf14281.gif" alt="KCSC image">: 긴 말뚝으로 볼 때의 제1영점 깊이)까지의 강널말뚝을 유효로 하여 버팀판의 설계와 동일하게 설계한다.

###### 4.8.7.3.6 버팀대식 널말뚝의 설계

(1) 띠장과 버팀대 위치의 결정

① 띠장의 수직간격은 식 (4.8-13)~식 (4.8-15)를 이용하여 결정하고, 널말뚝 윗면에서 1 m 이내에 제1단째의 띠장을 넣는 것을 원칙으로 한다.

② 버팀대의 수평 및 수직간격은 모두 계산에 의해 결정한다.

③ 띠장의 이음 간격은 6 m 이상으로 한다.

(2) 가상 지지점 및 근입길이

① 가상 지지점은 굴착 저면에서 균형 깊이까지의 중간 수동토압 합력의 작용점 위치로 한다.  단, 가상 지지점의 최대깊이는 굴착저면에서 5 mm로 한다.

② 근입길이는 균형깊이의 1.2배로 한다.  단, 근입길이의 최솟값은 3 mm, 최댓값은 굴착깊이의 1.8배로 한다.

(3) 단면력의 산정

버팀대식 널말뚝의 단면력 산정은 4.8.7.3.3(1)의 토압에 의한 것으로 하고, 버팀대 위치 및 가상 지지점으로 하는 단순보로서 검토한다.

(4) 휨모멘트에 대한 검토

버팀대식 널말뚝의 휨모멘트는 식 (4.8-13)을 이용하여 검토한다.

(5) 변위량의 계산

변위량은 최상단 버팀대 위치 및 최종굴착저면과 가상 지지점의 중간점을 탄성지지점으로 한 단순보로서 가정하여 계산하며, 최대변위 및 탄성지지점으로 인한 변위를 이용하여 구한 변위량은 허용범위 내에 들도록 설계한다.

(6) 보일링 및 히빙의 검토

지반의 토질 조건에 따라서 보일링 및 히빙의 검토를 실시하고, 근입길이를 결정하여야 한다.

(7) 띠장 및 버팀대의 설계 계산

① 띠장 및 버팀대에 작용하는 하중은 아래 방향 분단법을 이용하여 구한다.

② 띠장은 버팀대를 지점으로 한 단순보에 버팀대설치점 반력이 등분포하중으로 작용한다고 가정하고 설계한다.

③ 버팀대는 버팀대 위치반력이 등분포 하중으로 작용한다고 가정하고 설계한다.

#### 4.8.8 해양 구조물

##### 4.8.8.1 적용범위

(1) 4.8.8은 해양구조물중 플랫폼구조물 및 기초구조의 설계와 시공에 대해 적용한다. 설계 이전에 구조물의 목적, 용도, 사용조건, 환경조건에 기초하여 설계조건을 정하고 구조형식을 선정하는 등 기본계획을 이해하여 경제적인 설계를 하여야 한다.

##### 4.8.8.2 구조계획

###### 4.8.8.2.1 사용조건

(1) 해양구조물의 용도, 목적에 따라 소요의 기능이 발휘되도록 배려하고, 필요에 따라서 사용조건을 정해야 한다. 구조물의 사용성 확보를 위하여 구조물의 변위 및 진동에 대한 안전대책을 고려하여 설계하여야 한다.

###### 4.8.8.2.2 환경조건

(1) 해양구조물의 설계에는 구조물에 영향을 미치는 모든 환경조건을 고려하여야 한다. 환경조건에는 바람, 파도, 조류, 조수위, 얼음, 온도, 구조물에 부착되는 해양생물, 적설, 세굴, 지진 등이 있다.

###### 4.8.8.2.3 현장조사

(1) 현장의 지질조건이나 해저지형 등을 파악하기 위해서는 원칙적으로 현장조사를 실시하여야 한다. 현장조사의 범위 및 내용은 구조물의 형식, 크기, 중요도 또는 현장토질의 균질성, 해저면의 상황 등에 따라 달라진다.

###### 4.8.8.2.4 구조계획상의 주의사항

(1) 해양구조물의 세부계획에 영향을 미칠 수 있는 모든 작업상의 요구사항과 환경적 자료를 포함하여, 경제성과 안전성을 고려하여 다음 사항들에 대하여 계획하여야 한다.

● 위치선정, 방위 및 수심

● 플랫폼 갑판 입면

● 가공․제작 및 현장까지의 예인과 설치법

● 장비 및 부속구조물의 배치계획

● 접근입구, 탈출경로 및 방재에 대한 계획

● 현지공사와 공사 중의 안정

● 설치 후의 안정 및 세굴

● 보수․점검의 방법

##### 4.8.8.3 하중

###### 4.8.8.3.1 하중의 분류

(1) 고정하중

고정하중은 대기 중의 플랫폼 및 이에 반영구적으로 설치되는 장비와, 부속구조물의 자중 및  수면아래 구조물에 작용하는 정수압을 포함한다.

(2) 활하중

활하중은 플랫폼의 사용기간 동안 용도변화에 따른 하중변화를 포함하며 생산장비 자중·저장품·기기 등의 중량, 선박의 접안 및 계류에 의한 하중, 크레인에 의한 하역작업에 따르는 하중 등을 포함한다.

(3) 환경하중

바람, 파도, 조류, 얼음, 눈, 지진 등의 환경조건에 따라 생기는 하중이다. 또한, 파도와 조수에 의한 수심의 변화로 인한 정수압과 부재력의 변동도 포함된다.

(4) 시공하중

시공중 조립, 하중의 제거, 이동 및 설치로 인하여 생기는 하중을 고려한다.

(5) 동적하중

반복적인 하중이나 충격의 반작용으로 인하여 플랫폼에 가해지는 하중으로서 파도, 바람, 지진 등의 환경하중과 플랫폼에 장치된 기계류에 의하여 발생할 수 있다. 또한 선박의 정박이나 해상작업으로 인해 발생할 수 있다.

###### 4.8.8.3.2 환경하중의 산정

(1) 파도하중

파도하중은 구조물의 종류, 형상, 구조물이 건설되는 해역의 지형 등에 따라서 다르며, 이에 따라 합리적인 하중을 선정하여야 한다. 해양에 건설되는 부재에 작용하는 파도에 의한 항력과 관성력은 식 (4.8-17)과 같이 산정할 수 있다.

<img src="../../assets/02e8dcb369c3bcc7a4e2838258bb82918c5ea20e51fbb85e9d010b35e53f7b44.gif" alt="KCSC image">          (4.8-17)

여기서, <img src="../../assets/d6f8990a7a9e105e7a4f4fd8a5fda4b066b70a863010e186b520be8ec343459e.gif" alt="KCSC image"> : 부재에 작용하는 단위길이당의 파력

<img src="../../assets/8fb77318a52e70f2f1ad4e60e0f42d0b18db0742ef2f8e2c5910949c8d1707af.gif" alt="KCSC image"> : 해수 단위중량 (=10.06kN/m3)

<img src="../../assets/da5a8f413282baf13ebf0d96c4e5c42710f6cc5d29773b4d7a71b4a5a71a0a4e.gif" alt="KCSC image"> : 중력가속도

<img src="../../assets/2fb9ef245660c84ebd04bab9e319c263abceea85a575ed7a6627d6308a0d76cb.gif" alt="KCSC image"> : 항력계수 (원형부재의 경우 0.6~1.0)

<img src="../../assets/69ab4cee06a0e3d9a85b8b5456dfc667b9427f39e1f596058d9508139380f6dd.gif" alt="KCSC image"> : 파도에 의한 물입자 속도

<img src="../../assets/c76f25b3cda14c8f2b07c074287f8e2547f95c625806fc6d6234776ce4d8b18f.gif" alt="KCSC image"> : 관성력계수(원형부재의 경우 1.5~2.0)

<img src="../../assets/60c58fd6dd9d206a2582df57c70ec153939cf17724b89308634010684d06e8d7.gif" alt="KCSC image"> :파도에 의한 물입자 가속도

<img src="../../assets/3680a8b971c63b0940aa115fde1a5301863ce9c8b93f79c9279920cc10192c20.gif" alt="KCSC image"> : 부재의 단위길이당의 유수 방향의 투영 면적

<img src="../../assets/51222f5e96c14b7bda8da1ea2632d0e50682ab76e915d34f710a8c980512a862.gif" alt="KCSC image"> : 부재의 단위길이당의 체적

(2) 풍하중

풍하중은 식 (4.8-18)에 의해 산정한다.

<img src="../../assets/2368cea7885363a3dc6b81456697fb9ccbb49869a2f01236c498481016ab5562.gif" alt="KCSC image">                    (4.8-18)

여기서, <img src="../../assets/a33eb75aa74b7282f00e70f71f5aa2cf16f9843a210701059b6a19447a6f52d7.gif" alt="KCSC image"> : 바람에 의해 구조물에 작용하는 단위길이당의 힘

<img src="../../assets/d6177315a6f2c6f75d098cbdad8cbf86249eb41a651ca7700747e30aa50cbe27.gif" alt="KCSC image"> : 형상계수

<img src="../../assets/51222f5e96c14b7bda8da1ea2632d0e50682ab76e915d34f710a8c980512a862.gif" alt="KCSC image"> : 설계풍속

<img src="../../assets/3680a8b971c63b0940aa115fde1a5301863ce9c8b93f79c9279920cc10192c20.gif" alt="KCSC image"> : 풍하중의 작용 방향에 직각인 면에 대한 구조물 또는 부재의 단위길이당 투영면적

(3) 조류에 의한 하중

조류에 의해 해양구조물에 작용하는 하중은 식 (4.8-17)에서<img src="../../assets/7f75835fe5bd4fb24b700210855ef01e8dc6ceb420bfc12babc7df0ff3bc9a48.gif" alt="KCSC image"> 대신 수정된 항력계수 <img src="../../assets/faf56b2f4b0479cfdf373bcba0445365084e3e6215cea6ab0d225c0acc3ca645.gif" alt="KCSC image">를 사용하고, 파도에 의한 물입자의 속도가 0(<img src="../../assets/9e759e9ffbf778f2501e30570fa24b06c1a5ca0ace2cc300c4e1e1ba9b13a2a3.gif" alt="KCSC image">=0)이라 간주하여 구한다.

(4) 빙하중

얼음이 구조물의 강관부재에 충돌할 경우에 얼음이 구조물에 미치는 하중은 식 (4.8-19)를 이용하여 산정한다.

<img src="../../assets/4a3f2df1e81dbdcb2da2a9a10a995c85e09cdf567cf937f5dc997af1c7c3d362.gif" alt="KCSC image">                      (4.8-19)

여기서, <img src="../../assets/d6f8990a7a9e105e7a4f4fd8a5fda4b066b70a863010e186b520be8ec343459e.gif" alt="KCSC image"> : 빙력

<img src="../../assets/fb1a44f63e0cb9571b4d900dceddd4c80ba3f0181057d2d191321632d4289186.gif" alt="KCSC image"> : 얼음의 1축 압축강도

<img src="../../assets/6d3803f803478921b812bb79cb571130c0cd12504b772fe98920ecf3e0485a25.gif" alt="KCSC image"> : 부재의 바깥지름

<img src="../../assets/cd61dbc4c68fc271b00c90fa98027c300802973340f9b37b17fe301252d6ea23.gif" alt="KCSC image"> : 빙압계수 (0.3~0.7)

<img src="../../assets/0a33f6c705f728e2a7b818c021ef99aae6a70a9a1c1895c66d1e5df8e62b377d.gif" alt="KCSC image"> : 얼음의 두께

(5) 지진하중

① 일반

해양구조물은 구조물의 사용기간 동안 치명적인 구조적 손상을 입지 않도록 안전한 강도와 강성을 지니고, 구조적 손상이 발생하더라도 지진에 의해 붕괴되는 것을 방지할 수 있는 충분한 내진성능을 가지도록 설계한다.

② 내진해석

내진설계 시에는 동적해석을 원칙으로 하며, 응답스펙트럼법 또는 시각이력해석법을 사용한다. 일반적으로 구조물의 해석모델은 지반운동의 구조물과 구조물주변 유체의 부가질량을 고려하여 3차원으로 한다. 2차원 모델로 하는 경우에는 비틀림응답의 영향을 고려하여야 한다.

③ 설계스펙트럼

응답스펙트럼법에 의해 구조물의 지진응답을 구하는 경우 가설지점의 지반에 적합한 응답스펙트럼을 사용하여야 한다.

④ 시간이력해석법에 사용되는 입력지진

시간이력해석법에 사용되는 입력지진은 가설지점의 과거 지진기록, 지반조건과 유사한 지점의 지진기록, 또는 그것들을 수정한 것에 의하는 것으로 한다.

##### 4.8.8.4 구조용 강재의 설계

###### 4.8.8.4.1 일반

(1) 해양구조물에 사용하는 강재에 대하여는 허용응력 설계법을 적용한다. 측면 및 연직방향으로 설계환경하중을 받는 경우 허용응력의 1/3을 증가시킬 수 있다.

###### 4.8.8.4.2 강관부재의 허용응력

(1) 축방향력을 받는 강관부재

① 축방향력이 인장인 경우

축방향력이 인장인 경우, 허용인장응력 <img src="../../assets/b54479ba120523c054df80bd8d01ea4f3b98bf65e1e90effb58c10d8119bf5d5.gif" alt="KCSC image"> 는 다음 식으로부터 구한다.

<img src="../../assets/7fd8f517cd928ee9ee77ed9a2efd8faea00bb0108796bead7dde312dbc0ebd42.gif" alt="KCSC image">                      (4.8-20)

여기서, <img src="../../assets/adac9245773b30065cba48018c9521a4d1e185239d7420a7c5a8c77712f93b79.gif" alt="KCSC image"> = 항복강도 (MPa)

② 축방향력이 압축인 경우

축방향력이 압축이고, 강관의 바깥쪽 지름<img src="../../assets/9c3be389c386ac9e7c9fc6b09d7bfa4e64782035e9081e0c9a51e8cd474f45a1.gif" alt="KCSC image">와 강관의 두께<img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">의 비(<img src="../../assets/feb04322dedb986fbd3df79e9e32c9ef622b15eaba35dd4b562eb9bd5feb2a35.gif" alt="KCSC image"> )가 60 이하인 경우 허용압축응력<img src="../../assets/fc255bc01f602326927654bf85c2f66abfa2d4a7c49c8e1cdece6af24cebc793.gif" alt="KCSC image">는 식 (4.4-1) 및 식 (4.4-2)으로 구한다. <img src="../../assets/feb04322dedb986fbd3df79e9e32c9ef622b15eaba35dd4b562eb9bd5feb2a35.gif" alt="KCSC image">가 60보다 큰 경우에는 국부좌굴에 대한 고려가 필요하므로 식 (4.4-1) 및 식 (4.4-2)에서 <img src="../../assets/d46e59fd3beb05e8b597640a7bf1495831e2355c5cf935e1e68ebe23fd9b22be.gif" alt="KCSC image"> 대신에 탄성 국부좌굴응력 <img src="../../assets/4893dde7bb07de7fc9ab0a325283fdaa3c0e3e9f81fa141752f0591af7d0983e.gif" alt="KCSC image"> 혹은 비탄성 국부좌굴응력 <img src="../../assets/9514f437717750e3002332a9ad81b83ace88b31e00630abbabb8b05687c5a2d7.gif" alt="KCSC image"> 중에서 작은 값을 대입하여, <img src="../../assets/a2cebd6394c627d0630bd68858f6ba169d6b8b42589def495afef38fa6f044d4.gif" alt="KCSC image">와 <img src="../../assets/fc255bc01f602326927654bf85c2f66abfa2d4a7c49c8e1cdece6af24cebc793.gif" alt="KCSC image">를 계산한다.

가. 탄성 국부좌굴응력, <img src="../../assets/4893dde7bb07de7fc9ab0a325283fdaa3c0e3e9f81fa141752f0591af7d0983e.gif" alt="KCSC image">

<img src="../../assets/a450de8e290eb52b5768e65f14a58f5b5a69c25df591faf93ebc1b3238ad060e.gif" alt="KCSC image">                      (4.8-21)

여기서, <img src="../../assets/cd61dbc4c68fc271b00c90fa98027c300802973340f9b37b17fe301252d6ea23.gif" alt="KCSC image"> : 위험 탄성좌굴계수

<img src="../../assets/2d12549b8b5a0621ff3306c3bda03c65b98498fb66d2c8eaef5fd681cafc9e83.gif" alt="KCSC image">  : 탄성계수

나. 비탄성 국부좌굴응력, <img src="../../assets/9514f437717750e3002332a9ad81b83ace88b31e00630abbabb8b05687c5a2d7.gif" alt="KCSC image">

<img src="../../assets/7d8efb99c5fd613d45be51a598be3ff3220726bc954b55560389ff6b3f132433.gif" alt="KCSC image">          (4.8-22)

(2) 휨모멘트를 받는 강관부재

휨모멘트를 받는 강관부재의 허용휨응력 <img src="../../assets/85703a4b50627f81c92a4424daa3d2d6e0d2dfb03d64c94cedc7df2726120e1b.gif" alt="KCSC image">는 다음 식으로부터 구한다.

<img src="../../assets/ba4c891c8a13c9d775247962030bcf27d2dfe7e082b43ddb70e4978195302aa4.gif" alt="KCSC image"> ;             <img src="../../assets/a83ad327021f19b29677e0d1bf1f7c114ca45e97e50f70fa03206851ed8155eb.gif" alt="KCSC image">       (4.8-23)

<img src="../../assets/797d46ba669298a67fa1eebae11664daace83f98ba34a3fbf56ba23d654ae8c1.gif" alt="KCSC image"> ;

<img src="../../assets/447e0642b27d9fd58c2e24aa54d885b9b8597886212e69687495d8bbf0dfaf10.gif" alt="KCSC image">             (4.8-24)

<img src="../../assets/5a5c6ee031860164397906636501baf5a54f54a7bbbbdf4e01c1590db27e65df.gif" alt="KCSC image"> ;

<img src="../../assets/7bfc189f2ecc1772093b932cae498216f0642a2d46f2982e0f33d9651392db33.gif" alt="KCSC image">               (4.8-25)

(3) 전단을 받는 강관부재

① 전단

원통형 강관의 최대전단응력 <img src="../../assets/9d4e335044064be9fbf9ffba5baff60b88e7b8e81d7277242a1b8bdcf374d486.gif" alt="KCSC image">는 다음과 같이 계산된다.

<img src="../../assets/e629c5ef1a751b92230f8dc62f815d16006cabd067e6655ca633754d7b461cd0.gif" alt="KCSC image">                      (4.8-26)

여기서, <img src="../../assets/ddf1b8e0b76fc93aea5052db5e9226b9928de18f7078b9caa6a0058d69e24efa.gif" alt="KCSC image"> : 최대전단응력

<img src="../../assets/51222f5e96c14b7bda8da1ea2632d0e50682ab76e915d34f710a8c980512a862.gif" alt="KCSC image"> : 횡방향 전단응력

<img src="../../assets/3680a8b971c63b0940aa115fde1a5301863ce9c8b93f79c9279920cc10192c20.gif" alt="KCSC image"> : 단면적

허용전단응력 <img src="../../assets/6046e406d528a4ef41bb4b7347913ecd8d1d0d6e934e68f95dcd6292dbae22b5.gif" alt="KCSC image">는 다음과 같다.

<img src="../../assets/3927ef4bdcc62ed0f7772ff0bcc8058f3f2d9665784e4d070c283ee08b7ba459.gif" alt="KCSC image">                      (4.8-27)

② 비틈전단

원통형 강관의 최대비틈전단응력 <img src="../../assets/4ce2087ed921fea78f8782cd3d2ce55a81701dbfab62cac9b5f2857cc742b154.gif" alt="KCSC image">는 다음과 같이 계산된다.

<img src="../../assets/1ed4dcb580d85031f1faa9cb97c0e5f73e235e22ca6f2953083c5f275f08818b.gif" alt="KCSC image">                     (4.8.28)

여기서, <img src="../../assets/cb82b4bed97fed38fa729cbc45433a0a61cbe098808ce7aa7d4f5e30de622872.gif" alt="KCSC image"> : 최대비틈전단응력

<img src="../../assets/a9ed1079495cc327b5b12ecd476c8ab59df00a258e88808bfb7def81ded7cffe.gif" alt="KCSC image"> : 비틈모멘트

<img src="../../assets/749f110ba215c15634831f8e04203ac70aaf00e7b1e7d68e69166cd15a336775.gif" alt="KCSC image"> : 극관성모멘트

허용비틈전단응력 <img src="../../assets/2bd0f3891f0fa5593e8f4b7ca568f2ee19443fa8af0aab8b7d17f93ff0c47495.gif" alt="KCSC image">는 다음과 같다.

<img src="../../assets/e3d70170546c34691a1110e2bd4b784ca80e4c609a967b2090ab71f0a0f58ced.gif" alt="KCSC image">                      (4.8-29)

(4) 정수압을 받는 강관부재

정수압을 받는 모든 강관부재의 후프응력 <img src="../../assets/ed9bfa2ed0371f1b85baa4267f297ee1121d38caf3aca4e18dca5d7b1123618c.gif" alt="KCSC image">는 안전율을 고려한 임계 후프좌굴응력<img src="../../assets/1775d03617c7d23415be059ee2b81f8207b78101170b7a571990d438e44e8e00.gif" alt="KCSC image">를 넘지 않도록 해야 한다.

<img src="../../assets/2987291319093dfbec485ddc60352972325f2f6a494b14a5884eaad15545d543.gif" alt="KCSC image">                    (4.8-30)

<img src="../../assets/ed9d88d722c189c5353f62f8691bde74526719270a93a7adc0a6f68639b66a9f.gif" alt="KCSC image">                      (4.8.31)

여기서, <img src="../../assets/48c0483bf6f95ccc1dfca64be56d847ad0c487ce46112a9aeade96e3c55c629f.gif" alt="KCSC image"> : 정수압에 의한 후프응력

<img src="../../assets/05d21b3708abd1bc1f9eada4fba57fd48344153a16a3f24a8e8679398fbf00f1.gif" alt="KCSC image"> : 정수압

<img src="../../assets/07935e438486f2eee421d70f2ee3bad6ca831934f44e882b70a66e4eb7254188.gif" alt="KCSC image"> : 수압으로 인한 파괴에 대한 안전계수

(5) 축방향력과 휨모멘트를 받는 강관부재

① 축방향력이 압축인 경우

가. 강관부재 : 부재 길이방향으로 모든 점에서 4.6.2의 규정에 준하여 검토되어야 한다.

나. 강관말뚝 : 점토질 지반아래의 말뚝에 대해서는 좌굴에 대해 검토하여야 한다. 또한, 횡방향 및 축방향하중을 받는 경우 2차효과를 고려하여야 한다.

② 축방향력이 인장인 경우

축방향인장력 및 휨모멘트를 받는 강관부재는 부재길이방향으로 모든 점에서 4.6.3의 규정에 준하여 검토되어야 한다.

(6) 축방향력 및 정수압을 받는 강관부재

① 축방향력이 인장인 경우

축방향인장 및 후프압축에 의한 응력이 동시에 발생한다면, 다음의 상관식을 만족하여야 한다.

<img src="../../assets/bf06d3da92f659a1a1dabf57ddeebf1bc0d9d35e42ad2fe44821a398ab8ae70d.gif" alt="KCSC image">1.0              (4.8-32)

여기서, <img src="../../assets/26eb859f8ea3bda50311f1a1372c8efeb23e0edca5a5406462878a2f6971c895.gif" alt="KCSC image">

<img src="../../assets/004160f8e35d79891f1b1499fdc5d238ad173d934f801fb6e9f4d68f99781d9a.gif" alt="KCSC image">

<img src="../../assets/1eeb3464b5aef2b74a954b3692ccd5721bb9b4af33e3f41a4a62dd7b58d3808a.gif" alt="KCSC image"> : 포아송비 (= 0.3)

<img src="../../assets/adac9245773b30065cba48018c9521a4d1e185239d7420a7c5a8c77712f93b79.gif" alt="KCSC image"> : 항복강도

<img src="../../assets/3132d3a566e44435990a0850c6d4ec73b365a9e4e7b06c276ab2bee4138d4cad.gif" alt="KCSC image"> : 작용하는 축방향응력의 절댓값

<img src="../../assets/1d5fa65fd027c82841b5c1adc1a8a82223790eb36acfb5c86239406738a4f1fb.gif" alt="KCSC image"> : 작용하는 휨응력의 절댓값

<img src="../../assets/48c0483bf6f95ccc1dfca64be56d847ad0c487ce46112a9aeade96e3c55c629f.gif" alt="KCSC image"> : 작용하는 후프압축응력의 절댓값

<img src="../../assets/081abe87ab0680200f98263bc9ec6dffcf8311b4f47ad03ef58893137eb77579.gif" alt="KCSC image"> : 임계후프응력

<img src="../../assets/bf023cfa480bc06f84b264b2d3036100eda87b4467e9d40b8331e6797a4356e8.gif" alt="KCSC image"> : 축방향 인장에 대한 안전계수

<img src="../../assets/07935e438486f2eee421d70f2ee3bad6ca831934f44e882b70a66e4eb7254188.gif" alt="KCSC image"> : 후프압축에 대한 안전계수

② 축방향력이 압축인 경우

축방향압축 및 후프압축에 의한 응력이 동시에 발생한다면, 다음의 상관식을 만족하여야 한다.

<img src="../../assets/0ddc1db911e9ea12c10060ea34993dcbbadf84672511cd5d1bcbba59851a3fc7.gif" alt="KCSC image">         (4.8-33)

<img src="../../assets/c5939b77d7f079fbf5df5a0c433bc22d3c1d1d65ab515658831619086915993d.gif" alt="KCSC image">                   (4.8-34)

여기서, <img src="../../assets/b0a97fdb78d88fa00f346102089af3d88ed479e197e6fdc96379f9e2b64a0f0e.gif" alt="KCSC image"> : 휨에 대한 안전계수

##### 4.8.8.5 접합부의 설계

###### 4.8.8.5.1 축방향력을 받는 부재의 접합

(1) 강관의 단순접합부는 다음의 조건을 만족해야 한다.

<img src="../../assets/754d3d5824362ebaa6fc0a904a1ac35b16d74d13529e4611af1e853101ebc4f9.gif" alt="KCSC image">                  (4.8-35)

여기서, <img src="../../assets/2d2707cfb0fa95950be26adf71297ca48382213b260ad108da548d5cf67883eb.gif" alt="KCSC image"> : 지관부재의 항복강도

<img src="../../assets/15d31da51b3e857e59e7dbec4a2cb57e85302c0672c0b3b1c701f84a0c49eaf9.gif" alt="KCSC image"> : 주관부재의 항복강도로 <img src="../../assets/adac9245773b30065cba48018c9521a4d1e185239d7420a7c5a8c77712f93b79.gif" alt="KCSC image">와 <img src="../../assets/ff2d6a7cd1a85c90c6aed1d408a75641992f4bb4a18c99ae4f60b554f45cfd93.gif" alt="KCSC image">중  작은 값

θ  : 주관에 대한 지관의 경사각

<img src="../../assets/31ad145e50509197672100f73aba0592abf6ea6e7c046501369dd9ca052b8b63.gif" alt="KCSC image">

<img src="../../assets/ec710f9b645ab1bda3824032dcb6b2be47932abc11843270f91d7f8b3d9e1b11.gif" alt="KCSC image">

<img src="../../assets/395ee66cafec0169f1012cf0014dc178cdde07da0ade7eb7681d318a6aa6ddaf.gif" alt="KCSC image">

<img src="../../assets/6d3803f803478921b812bb79cb571130c0cd12504b772fe98920ecf3e0485a25.gif" alt="KCSC image"> : 주관의 외경

<img src="../../assets/004f7f41b0d7953f093dff7025bd07aaced3255e0d0ed602ed33a4d32f4cb4b6.gif" alt="KCSC image"> : 지관의 외경

<img src="../../assets/ee42ab1e0936e137361b9731b669f78650fa967d83fe306571d2ce1fdb8e7ca8.gif" alt="KCSC image"> : 주관의  관 두께

<img src="../../assets/c4dcb51e46e01d4b56d5b026178db3dc22fd602be4ec63a75e41696f49a28890.gif" alt="KCSC image">  : 지관의  관 두께

###### 4.8.8.5.2 구속조건 및 수축

(1) 구조상세는 연성 거동에 대한 구속을 최소화하고, 과도한 용접의 집중을 피하며, 용접위치의 용이한 접근이 보장되어야 한다. 또한, 격점부는 용접부의 냉각에 의한 응력집중이 최소화되도록 설계되어야 한다.

###### 4.8.8.5.3 강관 접합부

(1) 단순격점부

① 단순격점부는 하중형태에 따라 K, T, Y, 또는 크로스 격점으로 분류되며, 직경이 비슷한 K, X 격점부에서의 편심모멘트에 대해서는 유의하여 설계하여야 한다.

② 격점부에서는 지관의 펀칭전단 및 공칭내력에 대하여 안전하게 설계하여야 한다.

③ 단순격점부에서 지관사이의 최소거리는 50 mm를 확보하여야 하며, 주관 혹은 지관의 두께가 증가하는 경우에는 그림 4.8-6을 따라야 한다.

<img src="../../assets/0ac27ebcaf8983635ed07c370e28b6b350ad161c667210b8c248e3aa16f5607a.gif" alt="KCSC image">

그림 4.8-6 단순격점부의 상세

(2) 중첩되는 격점부

지관모멘트가 작고 축방향 하중의 일부가 하나의 지관에서 다른 지관으로 공통된 용접부를 통하여 직접적으로 전달되는 경우, 주관에 직각방향으로의 허용축방향 하중성분을 고려한다. 어떠한 경우에도 지관두께가 주관두께를 초과해서는 안 된다.

(3) 복합된 접합부

인접한 평면의 지관이 중첩된 접합부와 겹치면, 다음의 사항들이 고려되어야 한다.

① 어느 위치에서든 1차지관이 2차지관보다 두꺼운 경우 2차지관은 상기 (2)의 중첩되는 지관들처럼 설계되어야 한다.

② 접합부에서 단면이 커지는 경우에는 상기 (1)의 단순격점부를 따라 설계한다.

③ 구형 접합부가 사용될 경우 상기 (1)의 펀칭전단에 근거를 두어 설계한다.

④ 접합부에 장애물이 될 수 있는 2차지관은 이격시켜야 하며, 편심에 의한 모멘트가 발생될 경우에는 설계에서 고려하여야 한다.

(4) 주관을 통한 하중 전달

크로스 격점부, 헌치레그 격점부, 주관을 가로질러 하중을 전달하는 격점부 등은 일반적인 붕괴에 저항하도록 설계되어야 한다.

(5) 다른 복잡한 격점부

상기 (1)~(4)에서 다루지 않은 복잡한 격점부는 적당한 실험, 시공경험 및 상세한 구조해석을 근거로 설계하여야 한다.

##### 4.8.8.6 피로

(1) 강구조로 이루어진 해양구조물에 대해서는 피로설계를 수행하는 것을 원칙으로 하며, 피로해석 및 설계는 KDS 14 30 20 또는 관련 설계기준을 준용한다.

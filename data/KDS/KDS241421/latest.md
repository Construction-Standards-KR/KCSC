---
code: "KDS 24 14 21"
source_id: 5741
revision_date: "2025-08-22"
effective_date: "2025-08-22"
source_url: "https://www.kcsc.re.kr/standardCode/viewer/KDS%2024%2014%2021:2025-08-22"
name: "콘크리트교 설계기준 (한계상태설계법)"
captured_blocks_sha256: "92f3a2c8089e65adaf1cf237997bc6d78f27feb0d9a95ea32cdbb1f4f109a387"
---

# KDS 24 14 21 콘크리트교 설계기준 (한계상태설계법)

## 1. 일반사항

### 1.1 적용범위

(1) 이 기준에서 다루는 콘크리트교량구조설계기준은 무근콘크리트, 철근콘크리트와 프리스트레스트 콘크리트 교량 구조물과 그 부대 시설물을 설계하기 위하여 필요한 기술적 원리와 최소한의 요구 사항을 규정함으로써 콘크리트 교량 구조물의 안전성, 사용성 및 내구성을 확보하기 위한 것이다.

### 1.2 용어정의

· 계수하중(factored load): 하중 특성값에 하중계수를 곱하여 구한 하중 크기

· 긴장재: 단독 또는 몇 개의 다발로 사용되는 프리스트레싱 강재(강선, 강봉, 강연선)

· 깊은 보: 순경간이 부재 깊이의 4배 이하이거나 하중이 받침부로부터 부재 깊이의 2배 거리 이내에 작용하는 보

· 덕트: 프리스트레스트 콘크리트를 시공할 때 긴장재를 배치하기 위한 원형 관

· 등가 박벽관: 비틀림 설계할 때 단면의 속이 빈 것으로 가정한 가상의 관

· 비부착 외부강선: 콘크리트 구체 외부에 설치하여 긴장한 강선

· 스트럿-타이 모델: 2축-응력이 작용하여 균열이 발생한 부재의 응력교란영역에서 하중저항 메커니즘을 단순화한 설계 모델

· 응력교란영역: 부재 단면에서 변형전의 평면은 변형 후에도 평면으로 유지된다는 베르누이 적합 조건을 적용할 수 없는 영역으로, 집중하중이 작용하는 점 부근, 기하적 불연속이 존재하는 구간 부근으로 응력분포가 복잡하여 응력이 교란된 영역(disturbed region)으로 부르며, 줄여서 D-영역이라고 한다.

· 응력균일영역: 부재에서 D-영역을 제외한 나머지 영역으로써, 단면에 베르누이 적합 조건을 적용할 수 있는 구간으로 줄여서 B-영역이라고 한다.

· 재료계수: 재료 설계값을 구하기 위하여 재료 기준값에 곱하는 부분안전계수로서 1.0보다 작은 값으로 재료저항계수라고도 한다.

· 재료 공칭값(nominal value of material): 보통 재료 기준값으로 사용하는 값으로써, 한국산업규격 또는 제품제작회사에서 기준으로 설정한 값

· 재료 설계값(design value of material): 재료 기준값에 재료계수를 곱하여 구한 값, 또는 특수한 조건에서 직접 정한 값

· 재료 기준값(characteristic value of material): 재료의 특정 성질(강도)에 대해 실험으로 구한 많은 자료의 통계적 분포 곡선으로부터 결정한 재료 특성값. 어떤 경우에서는 공칭값(강도)을 기준값(강도)으로 사용한다.

· 지속하중조합(sustained loads, or permanent combination): 설계수명 동안 항상 작용하는 하중들의 합

· 직접하중: 하중의 일종으로서, 구조물에 직접적으로 작용하는 힘 또는 힘의 집단을 말하며 힘하중이 이에 해당된다.

· 콘크리트 유효 압축강도: 콘크리트가 충분히 양생된 상태가 아닌 경우이거나, 또는 1축-응력 상태가 아닌 다축-응력을 받는 상태일 때의 콘크리트 압축강도를 말한다.

· 트러스모델：2축-응력이 작용하는 철근콘크리트 면요소에서 균열이 발생한 이후의 하중 저항 메커니즘을 단순화한 이론으로써, 사인장 균열로 구획된 콘크리트 경사 압축재와 수평 및 수직 철근으로 트러스를 형성하여 하중에 저항한다고 하는 모델이다.

· 표피철근(skin reinforcement): 주철근이 단면의 일부에 집중 배치된 경우일 때 부재의 측면에 발생 가능한 균열을 제어하기 위한 목적으로 주철근 위치에서부터 중립축까지의 표면 근처에 배치하는 철근을 말한다.

· 프리스트레스: 프리스트레싱은 강재를 긴장하여 콘크리트에 힘을 미리 가하는 것을 의미한다. 프리스트레스는 이 프리스트레싱에 의한 효과로 단면에 발생하는 내(부)력과 변형을 일컫는다.

· 프리캐스트 구조물: 프리캐스트 구조물은 최종 위치에서가 아닌 다른 장소 또는 공장에서 제작되는 구조 부재로 구성된다. 조립된 구조물에서는 구조적인 일체성을 확보하도록 각 부재들을 연결한다.

· 하중영향((influence of load): 구조 부재에 나타나는 힘 또는 변형 하중의 영향으로, 내(부)력, 휨모멘트, 응력, 변형률이거나, 또는 구조물 전체의 처짐 및 변형

· 하중조합(combination of actions): 서로 다른 하중이 동시에 작용하고 있을 때, 한계상태의 구조적 신뢰성을 검증하는 데 적용하는 하중의 조합

### 1.3 기호정의

(1) 이 기준에서 사용된 기호들은 ISO 3898:1987에 주어진 일반적인 기호들과 이들로부터 유도된 것에 근거한다.

<img src="../../assets/1a2dda525829059582e958ea2da9ab0f1635f91f7b5ba06acd7def0eef48c4c9.gif" alt="KCSC image"> = 플랜지에 배치되는 횡방향 휨인장 철근량(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/783e30a9602214510572cdd6970697e4bf69e06bd4219a928d2e252f047a1ef5.gif" alt="KCSC image">  = 콘크리트 단면적(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/d9672a128f11f6957c835fbe073581511ad5bbe9b865d7830435f3322bf63569.gif" alt="KCSC image"> = 콘크리트 단면에서 외부 둘레로 둘러싸인 면적(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/a115f46aea84916a1fd975198d0f8446d5d6d437baa91769bfe719cfef6d1988.gif" alt="KCSC image"> = 인장 영역의 콘크리트 인장 단면적(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/a51e3dcc47e6d50f0a30ba3181e44263906a67d3de8c215ad90506c4e3bb9f18.gif" alt="KCSC image"> = 인장 영역의 콘크리트 유효 인장 단면적(그림 4.2-1 참조)(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/ba984ef9ff529a879001458221868fca2ff5edec300a7e600bea5302cf59d8c4.gif" alt="KCSC image"> = 지압력이 작용하는 재하 면적(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/a972121c22bd0ed6c9c1ccb8a3bc0eadc87754dd3048c47cef96a0d17ce36143.gif" alt="KCSC image"> = 지압강도를 계산하는데 사용하는 면적(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/ec53d4048642f2024c616254842292b1f3bddcba4902db1a306447f1bab43543.gif" alt="KCSC image">  = 전단류의 중심선으로 구획된 면적(그림 4.1-8 참조)(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/5995260d24d140908555856b5f385fbe53fe1464f8e7e7e300bb91e2d4490c8a.gif" alt="KCSC image">  = 프리스트레스 강재의 면적(량)(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image">  = 인장 철근 단면적(량)(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/ea7ca51ea4c2fa3a073870b18d319477c2eb1daa7b8de4bfda91f1eff5986798.gif" alt="KCSC image"> = 부재의 종방향의 배치한 철근량(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/ba770211a1a11f831ebce04d5048ba9fb5f4992d63095c6c9bb3338416ef6054.gif" alt="KCSC image">= 최소 인장철근량(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/8a91d252ceb098c405a21c84e90924ee3337a1205f27083190e2d999f8e6a996.gif" alt="KCSC image">  = 전단철근 면적(량)(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/3c4423dcd11b6306483d0e8f15e8b57b16c6e286059aa6b08194031aa33a28eb.gif" alt="KCSC image"> = 플랜지에 배치되는 종방향 전단철근 면적(량)(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/6f9cb553b84a15281781f57b38760095a30ec3df7f90ae558eb71926321394df.gif" alt="KCSC image">= 최대 전단철근면적(량)(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/37e38b8a12a93ab1c357d30ba06cd04635a46937dd4658b4f2ebe56c3970dbd8.gif" alt="KCSC image"> = 장기 거동을 반영한 콘크리트의 유효탄성계수

<img src="../../assets/9d4314b49ab0287abc4e13728b494d6502abbf3cc44181ab2275af2d2ae57cd4.gif" alt="KCSC image">  = 철근이나 프리스트레스 강재의 탄성계수

<img src="../../assets/0a28a75ba42d32cc2667e13d8b27b501ac9416808a1d4519196c31a89f6f39bd.gif" alt="KCSC image">    = 단면2차모멘트

<img src="../../assets/9ff1e844e06e6442fe5c08e78c6e39fcaefcc19a4f0f0bdec30973316096a3f2.gif" alt="KCSC image">  = 균열단면의 단면2차모멘트

<img src="../../assets/e2c0bed5608ca1cb28d3accdf50b879b4699b14b18df8e4c5a3324f87f22d575.gif" alt="KCSC image">   = 총단면의 단면2차모멘트

<img src="../../assets/77c391bff2906c4ff2a824a3ce0cc7210b1502862ad145ed86342c073e1594c3.gif" alt="KCSC image"> = 단면에 균열을 유발시키는 휨모멘트

<img src="../../assets/ed99243ff9de82b308ba9b48c13bf9e511d081b15b64fade631905bff7c14353.gif" alt="KCSC image">  = 사용 고정하중에 의해 단면에 유발되는 휨모멘트 값

<img src="../../assets/2795f148bdbae985b35432b3329e255e5598a65591e17e0e44e4bc763b82c18c.gif" alt="KCSC image">  = 사용 활하중에 의해 단면에 유발되는 휨모멘트 값

<img src="../../assets/229e314c5379341a5f2888053191a8277652761c27141bb78ec5b26906b3ae7c.gif" alt="KCSC image"> = 계수하중에 의한 단면의 휨모멘트 값

<img src="../../assets/230eaa634fb2512c81d8ab66e7b0689c766b16cffe34f07ab900ec33496e25bd.gif" alt="KCSC image"> = 단면에 균열을 유발시키는 축인장력

<img src="../../assets/78de002db3f2cbb1f6b70bc7a328721e2d886950cfafd3f014f2747ff67371de.gif" alt="KCSC image">  = 계수하중에 의한 축력(인장 혹은 압축) 값

<img src="../../assets/0c500927afbff319eff491fd3652019318d7b50d4d805c6e2b453a6540a9177a.gif" alt="KCSC image">   = 인장력

<img src="../../assets/f44ebf7d571c5f31ae4a3eda3f7cccf232d1ba8b31af1e43dbe2f73769c3133f.gif" alt="KCSC image">  = 부재의 설계비틀림강도

<img src="../../assets/374d0e184ccf6ade3b99c678464a2b3b04571ccc11f580ecb774bb9c522c381e.gif" alt="KCSC image">= 부재의 최대 설계비틀림강도

<img src="../../assets/ec91abb16c77d62e2c0c74aa310c126984520bed262499bd0fa7a0179550cb3f.gif" alt="KCSC image">  = 계수하중에 의한 비틀림모멘트

<img src="../../assets/cfc060fc5060455c392ba5d3d899503e27a90012096a075fd9ba091e37c360f8.gif" alt="KCSC image">   = 전단력

<img src="../../assets/02abac11862e7552106c8c4775f7f61e017c9866717e2acfb61517f1f608e961.gif" alt="KCSC image"> = 콘크리트가 기여하는 설계전단강도

<img src="../../assets/3e62125fb4fe69cca5e70e82ca3d5e72769db6b5d4d16e86fe57a982f60b57d1.gif" alt="KCSC image">  = 단면의 설계전단강도

<img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image">= 복부 스트럿의 압축 파괴를 기준으로 한 최대 설계전단강도

<img src="../../assets/35f709054f997d07897490004f0a81517c9fe2482970f786385ea62965120a33.gif" alt="KCSC image">= 콘크리트 인장강도를 기준으로 한 최소 설계전단강도

<img src="../../assets/dc2447a7fdeb990db16e0a313db121e9f9943dc43e00cbb772b7b481b7ac0120.gif" alt="KCSC image"> = 복부 철근의 항복을 기준으로 한 설계전단강도

<img src="../../assets/f3092065ed706d175d870dd1daa98d16e34773a756c1d634fc54f85ebed8c7f1.gif" alt="KCSC image">  = 작용하는 계수하중에 의한 단면 전단력

<img src="../../assets/76633ef61840863ddad2ea0d4eecfe89d69782f1e45b66692c5193d0db0c0d47.gif" alt="KCSC image">   = 전단경간, 즉 받침부 내면과 집중하중점 사이 거리

<img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">   = 단면 폭(mm)

<img src="../../assets/685d6355a4027e6b0a65e7e60496a86ea8a7bafd35606cd2dbd7bd2d5637df58.gif" alt="KCSC image">  = T-, I-, L-형 단면의 복부폭(mm)

<img src="../../assets/c8fb3226022b12cc3d63bf2cfa344f9a810a3008c929b02846838484f27e17e6.gif" alt="KCSC image">= 프리스트레싱 덕트를 고려한 공칭복부폭(nominal width)

<img src="../../assets/c384fcb82a19e94ee39a53274a45ae080798c200eb046ccc9b8891f043815ade.gif" alt="KCSC image">   = 단면의 압축 연단에서 중립축까지 깊이(mm)

<img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image">   = 단면의 유효깊이(mm)

<img src="../../assets/799115367794a9ca4d9ce77c153b5a88c225f8c780770dfe6c9c76f68601d1dd.gif" alt="KCSC image"> = 부재 단면의 유효인장면적의 깊이(mm)

<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">   = 철근의 지름(mm)

<img src="../../assets/182893702d668dd0c4638a3accb91f25b96847b148f4a1c299605e9a9188acb2.gif" alt="KCSC image"> = 서로 다른 지름의 철근이 다발을 이룰 경우의 평균 지름(mm)

<img src="../../assets/fa84856302a37677332544c47b711ba39d0b2a1e975f2722663f198b41fd4a04.gif" alt="KCSC image">  = 프리스트레스 강재의 지름(mm)

<img src="../../assets/8a00105f164387eb7a86b3dd46bf3c2612bedda38018b8dbfaf74bcb13b21580.gif" alt="KCSC image">  = 최대 골재 공칭 크기

<img src="../../assets/603bed44c35399f5f8c661ed963344a0b2a3e793bdf96ab17d47f1bc25cef477.gif" alt="KCSC image">  = 콘크리트에 유발된 휨응력(MPa)

<img src="../../assets/0513da2993933b64a88e5fdcf5c5e377092b2595ca81fa064c7cae335ade6e84.gif" alt="KCSC image">  = 스트럿 콘크리트에 작용하는 압축응력(MPa)

<img src="../../assets/9f6555dc0fb32c46f21bb42882abe8005e4b5d7aabcc4bc539e54d2ac01b2834.gif" alt="KCSC image">  = 콘크리트 설계압축강도(<img src="../../assets/d71a77c8b86a5f7043e92cb46d01f4521b5a4a6ec228a0c519d79398d85efe30.gif" alt="KCSC image">, MPa)

<img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">  = 28일 콘크리트 공시체의 기준압축강도(MPa)

<img src="../../assets/3fb0b8476f5065ab968011b770901ce36475ed7eae82e132fc4d803a69125a63.gif" alt="KCSC image"> = 콘크리트 압축강도의 평균값(MPa)

<img src="../../assets/7ab99d1fe7bd529bced8a214a0d61ce93b8ea6e5adbb6c811ffadc0e76a7340e.gif" alt="KCSC image"> = 콘크리트 하위 0.05 분위 기준인장강도(MPa)

<img src="../../assets/ceac140dfd448f358002191d8a49723b2f790875a45bc5e9cbd7b0b003a366fb.gif" alt="KCSC image"> = 콘크리트 평균인장강도(MPa)

<img src="../../assets/37d4bd75d051b94d805a9b024bfccd9462d28190187218aa2d0515efc4fd77d1.gif" alt="KCSC image"> = 콘크리트 설계인장강도 (<img src="../../assets/edaa4e3d853eef7278a4a4c6f7127a3ff36a61a3cc6e9ee44ce231409bdb8871.gif" alt="KCSC image">, MPa)

<img src="../../assets/0ca3cd63e62b7bc0554f0f5e34b271a371011e2c8c219ba3c33548dc02a62137.gif" alt="KCSC image"> = 콘크리트 유효인장강도(MPa)

<img src="../../assets/2d001ab6c80f872e2d48e4779e1f9cf23636a9f6596935db1474ffbc9f5c9df0.gif" alt="KCSC image"> = 반복 피로하중에 의해 유발된 응력 범위(MPa)

<img src="../../assets/2e38feb31f193d2ab4f7318bd09d634ea8833b3f6c7d6ca984805943dbc78f83.gif" alt="KCSC image">  = 축력 또는 프리스트레스에 의한 단면의 직각응력(MPa)

<img src="../../assets/413025d337e5d8b6a7364ad8c87d785388903e477da2d5e8a797d5ca4c7d0a1e.gif" alt="KCSC image"> = 프리스트레스 강재의 인장강도(MPa)

<img src="../../assets/fb7fe3da797b8e2b7826de42b10ae6d2043fd1abacb0a6dd350d5657fba72fe9.gif" alt="KCSC image">  = 프리스트레스 강재의 기준항복강도(MPa)

<img src="../../assets/76ed863550157806c95bd76e2193c5518fa249c241e0843d700af019ffb4d5ed.gif" alt="KCSC image">  = 콘크리트 휨인장강도(파괴계수) (MPa)

<img src="../../assets/93c0777edcb49b4ee8b3669f43ea3d569ac7821941a5c79279f64396bf8d3074.gif" alt="KCSC image">  = 철근의 응력(MPa)

<img src="../../assets/0d5b59ec750e9b637bba3501372e17796d2158de7c39e2d23a64292c00fca445.gif" alt="KCSC image">  = 콘크리트 쪼갬인장강도(MPa)

<img src="../../assets/99921f8e8a212fc08e0350da149ad4ed6faa79c9d97dbfffb862213b258f0c4c.gif" alt="KCSC image">  = 균열 발생 직후 균열 면에서 계산한 철근 응력(MPa)

<img src="../../assets/23016555ecb8f589143a6aa5baa2e23a93e9d2dac783654e4b9b81559506040e.gif" alt="KCSC image">  = 균열 면에서 균열 단면으로 계산한 철근 응력(MPa)

<img src="../../assets/020b1ad72fb76b1614c5857f69d67a8adb162f0e9ba9168476d4ed25dbacafca.gif" alt="KCSC image">  = 전단 보강 철근의 기준항복강도(MPa)

<img src="../../assets/1267fee7aedde30997a0c9a52e747743230ba64fdee6ec56352921d420085c67.gif" alt="KCSC image">  = 철근의 기준항복강도(MPa)

<img src="../../assets/e64170d6d36a8789e81b1bdaa1e64f2cc8d25f6a91f7d886e8d2b69c17148069.gif" alt="KCSC image">  = 철근의 설계항복강도(= <img src="../../assets/02af230c1ac09fbf6d4d3a57191f756c233f10507184f740cda7a688d7a4afba.gif" alt="KCSC image">, MPa)

<img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">   = 부재(단면)의 전체 깊이

<img src="../../assets/7143c71b94ea4a16e3385cf596ff859cae36e50a19bbe570c065df06c191af22.gif" alt="KCSC image">    = 길이 또는 지간

<img src="../../assets/101ec4053e2b2d243d5dfb65d2013b6d21e1f61da26c26211d464bd9af219839.gif" alt="KCSC image">   = 기본정착길이

<img src="../../assets/3a5db61924146f5811151d5f86f77e5f931cd96d8139434b8b523c942fa35be9.gif" alt="KCSC image">   = 유효 길이; 유효 지간

<img src="../../assets/675c941071341dcfbfd3a5d7b9797e561d302a11c78d687e3a0c93fb8a32c892.gif" alt="KCSC image">   = 균열 간격

<img src="../../assets/748bb108c72cc82204b083a8e8cb0b9c541bcd2e7be22b0d1c8c2c30017f2d13.gif" alt="KCSC image"> = 설계균열폭 계산에 사용하는 최대 균열 간격

<img src="../../assets/9b5e24978a56014706454e98a4f8a80b2f97558350e3cbd122ebf479b364b1a2.gif" alt="KCSC image">   = 부착 전달길이

<img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image">   = 콘크리트 탄성계수비

<img src="../../assets/0b38170ce92513f44498f79d7143bf3f1141d4d689ec161807cfa68054b6a0cd.gif" alt="KCSC image">  = 면적 <img src="../../assets/d9672a128f11f6957c835fbe073581511ad5bbe9b865d7830435f3322bf63569.gif" alt="KCSC image">를 가지는 콘크리트 단면의 둘레 길이(mm)

<img src="../../assets/f7b8e102338ed8141edfb7fab9ae714661dcfbeb6b27e72d069711732336cb93.gif" alt="KCSC image">  = 면적 <img src="../../assets/ec53d4048642f2024c616254842292b1f3bddcba4902db1a306447f1bab43543.gif" alt="KCSC image">를 가지는 콘크리트 단면적의 둘레 길이(mm)

<img src="../../assets/2b20d7a00361030c4ea3fb078576e0eed5cb2f00afcf70475be51e1dd2361a14.gif" alt="KCSC image">   = 단면의 회전 반경 또는 부재의 기하적 곡률 반경

<img src="../../assets/03cdd80706f4bf3dd82e1082bd240b77967533c3abe5f2ea243f53d127b055df.gif" alt="KCSC image">   = 스터럽의 간격(mm)

<img src="../../assets/f186fe3529419f1bc8c3e60733332fd93c0a5799b39837562b71062aa8af4107.gif" alt="KCSC image"> = 스터럽의 최대간격(mm)

<img src="../../assets/2eea618873a2ab50b7a6ab62578518f020e44c816a17f4bc8fba628ff08c84b2.gif" alt="KCSC image">   = 콘크리트 피복 두께(mm)

<img src="../../assets/00cbde37d62de8533be39be0a5e631d9b7b77c3f5a40bac8e27c9edb2256d063.gif" alt="KCSC image"> = 콘크리트 피복 최소 두께(mm)

<img src="../../assets/007a7b29e1b0672372a81a33f3ebf525175916f67453bd1d0d56c4d9df847665.gif" alt="KCSC image">= 콘크리트 피복 공칭 두께(mm)

<img src="../../assets/450cc4e3ff9394aa8170f885a468a3dca23fa5136f62b7db4c35ed1750fab581.gif" alt="KCSC image">= 부착응력에 의한 최소 피복두께(mm)

<img src="../../assets/75ca3f6bf84f518689087095724330a29f98a7423b66feb8d53b179ad50e5584.gif" alt="KCSC image">= 철근과 프리스트레싱 강재의 내구성을 고려한 콘크리트 최소 피복두께(mm)

<img src="../../assets/ef42e28fcc1f5901048e7a97ab7d4a8fbe4c62556a767546d44cb6f507a90b3f.gif" alt="KCSC image">   = 플랜지 두께(mm)

<img src="../../assets/417bb98ded550cde84d5ef3d29a4e0f657300ad7fbcf9088187b26e0502c5781.gif" alt="KCSC image">  = 계수하중에 의한 전단응력

<img src="../../assets/e98d8f36025ff891c8c2c1ca4ab89d1d1534cfe8c921cc1d9432f523440c3ed7.gif" alt="KCSC image">  = 플랜지와 복부 계면에 작용하는 계수전단응력

<img src="../../assets/b1d654101424cf51de0bd42fac11b027e420d96071e57b0b4e7c86ded73f4450.gif" alt="KCSC image">  = 설계 균열폭(mm)(식 (4.2-4) 참조)

z    = 단면의 내부 모멘트 팔길이(mm)

<img src="../../assets/88df2b1a62cfb2560d85d9625124109aa1991a68797147d00df521b56f5ae8bf.gif" alt="KCSC image"> = 축력이 전단강도에 미치는 영향을 반영하는 계수(4.1.2.3(4) 참조)

<img src="../../assets/5a41f3c35e55709769cc248aecf151fdcaee881b8287ba7a22df7ecd43a9c756.gif" alt="KCSC image">   = 휨부재의 압축 합력의 작용점 위치 계수

<img src="../../assets/a33b95a7714806319432c61e7c78c776657f35cfd0f3ca2a7ad5b000f8371d5e.gif" alt="KCSC image">= 재령에 따른 콘크리트 강도 보정 계수

<img src="../../assets/99c51594dcddd778ac28df98fb30c6d011010e04cf682247f82b08a845986747.gif" alt="KCSC image">  = 시멘트 종류에 따른 콘크리트 강도 보정 계수

<img src="../../assets/13753a4f1e7034e679ab81f48475fa84a2bdd4e4f94de39a152940e0565c6c16.gif" alt="KCSC image">   = 휨인장(주인장) 철근비

<img src="../../assets/2419d184a400ed5104beca1a615c2098b01d81032f292a0a06e3f1dfc50fa7cc.gif" alt="KCSC image">  = 유효 인장철근비

<img src="../../assets/ba0bb50ea8e7f2fb8fc2f198d293f1a01dd8e85c49cf63329f2cec53c0305f03.gif" alt="KCSC image">   = 면요소의 종방향 철근비

<img src="../../assets/530a8a6ccebfa123861f40e1bec9fdb6a826976dce46e5fc54aa4f9196e74492.gif" alt="KCSC image">   = 면요소의 횡방향 철근비

<img src="../../assets/3558f5d3a8e0e781346759e5c61401900811f55e7886a55942cc59813b84bb78.gif" alt="KCSC image">  = 골재의 절대(노)건조 밀도

<img src="../../assets/5ddc2ffc3f6322e74e1dfc36eb05bad44519b6617c68553e6146863f784fa6d9.gif" alt="KCSC image">   = 하중계수(부분안전계수)

<img src="../../assets/7f56298abc637169bf22aa531548e5c9fbc167a47032c4549633a4ac4727983b.gif" alt="KCSC image">   = 부재의 전단경간-깊이 비

<img src="../../assets/d1ff872b574c0addb8453c31a117742c80b0b227145a4998ddb4e994181a6d6e.gif" alt="KCSC image">   = 부재 복부에 형성된 스트럿의 경사각

<img src="../../assets/20a7588db9220f2285a67a1b1fbaf1a50da7db34fd39fe1ecbc48f7925aa77bb.gif" alt="KCSC image">  = 거더 플랜지에 형성된 스트럿의 경사각

<img src="../../assets/11104a18d4dea7cf7736ead40639e82ed96d52ae99dd89da7cc3e9563c07e6b6.gif" alt="KCSC image">  = 시공이음면에서 콘크리트 인장강도에 따른 부착계수

<img src="../../assets/27357158042e28abe170ac588edc1130bcea38b0e02071ddf32939dc20728d91.gif" alt="KCSC image">  = 계면의 거칠기에 따른 작용 직각응력 마찰계수(표 4.1-1 참조)

<img src="../../assets/cc9e2ba7e5db56ce2736bd848c113bc9e530c8124980b1b258bbadda0a7ddbe1.gif" alt="KCSC image">  = 콘크리트의 재료계수(표 1.4-1 참조)

<img src="../../assets/4785a622d5f03c0cd50154b138d87ccfd3b6ad76e896c6870b1dc2d1fb64b1ef.gif" alt="KCSC image">  = 철근 또는 프리스트레싱 강재의 재료계수(표 1.4-1 참조)

<img src="../../assets/39de66308d5f23ddca4be280e27d714b840ae4cc7907f32b86fbb0801e1dd2c3.gif" alt="KCSC image">   = 비틀림력에 의한 비틀림 응력

<img src="../../assets/1c230b99abbec0eb84bf1fc44ee0bfa6d8ef0f0cae0cedea4b99141218d012c0.gif" alt="KCSC image">   = 콘크리트의 압축 변형률

<img src="../../assets/d0be8d986fbc6dd93b28637a56d5f73b2c82855b2122c2597e751c6e09fef648.gif" alt="KCSC image">  = 최대 압축응력에서의 콘크리트 압축 변형률

<img src="../../assets/13a2b14ea0d312953d14bf3f43a9bf46428427d125027bbf43045b7db6caae11.gif" alt="KCSC image">  = 콘크리트 극한한계상태의 압축변형률

<img src="../../assets/1b1e053d71674be9d34cca22c742dac6fdaf63053adc2333fb747cbd291685b7.gif" alt="KCSC image">   = 철근의 인장 변형률

<img src="../../assets/c25baf36cc99714b0b402418c4ebfe6a1ff2110c8fda3990e41f98a98a727e0e.gif" alt="KCSC image">  = 콘크리트의 수축 변형률

<img src="../../assets/d5d9742916460ace65ac0d842ee512dd45d8a7858b0661363017d2b321fd93fe.gif" alt="KCSC image">  = 철근 혹은 프리스트레스 강재의 극한한계상태의 변형률

<img src="../../assets/5757468530b053d5c0e6cbf8453a360ffb321ca7c73d52261d75fece67ff34d6.gif" alt="KCSC image">   = 철근의 항복변형률

<img src="../../assets/f4b4ba1080a07ec047ec69388907445da1ddfac7402caa1e3d8ecfdf89718cbe.gif" alt="KCSC image">   = 휨부재의 극한한계상태에서 단면 응력블록 등가응력 계수(1.5.3 참조)

<img src="../../assets/7d3ae9e31a541b343c47b02a69d94a9cf4fcef7e96d2a0dd556a15d28b87a08d.gif" alt="KCSC image">   = 경량콘크리트 계수

<img src="../../assets/66c66392de2a6a4349e1f9061532342d5efbaeb7392222003090c7099dc4091f.gif" alt="KCSC image">   = 인장강화효과를 반영하는 분포계수

<img src="../../assets/961d5bc8417d7edb3c1ad14805d9ae2bf9ab202eca735d3db5be82d09f26f766.gif" alt="KCSC image">   = 2축-응력 상태인 콘크리트의 유효강도계수

<img src="../../assets/9c853b1dd5217be8e553df9dc8064cf69796332c922cec4b6d12da68f8fce1ba.gif" alt="KCSC image">= 시간 t와 <img src="../../assets/91de27ebae09f9b88f7a37b886e156d22768c091075bc787a92f36300bfadf73.gif" alt="KCSC image"> 사이의 크리프 계수

<img src="../../assets/971cec25b9da42954c53759256293fbabf4fa4b43a8a8db58a6cc846f9380315.gif" alt="KCSC image">= 고부식성 노출환경에서 4.4.4.2(5)에서 추천하는 피복두께 증가값

<img src="../../assets/701d68e150b4edda9f5c2d511b44eca484bb69eac8f106ddff0542dfa8219cd7.gif" alt="KCSC image">= 스테인리스 강재를 사용할 경우 기준 4.4.4.2(7)에서 추천하는 최소피복두께 감소값

<img src="../../assets/e9ac89b2e3771ed878fa55c176dadd568821b9c467050ad5fbb941e529017cd6.gif" alt="KCSC image">= 코팅과 같은 추가 표면처리를 하는 경우 4.4.4.2(8)에서 추천하는 최소피복두께 감소값

<img src="../../assets/60617952e9694593851090a9140e0d9f9c4d5f5e2b0dec073e0450a9f4124a85.gif" alt="KCSC image">= 비균열 상태일 때의 변형량(처짐, 곡률, 수축량 등)

<img src="../../assets/29aa7b02ebc00310664e51206a4ccc0dd384c8b43dc69fc1496539b7f949aa89.gif" alt="KCSC image">= 균열 상태일 때의 변형량(처짐, 곡률, 수축량 등)

### 1.4 설계 원칙

#### 1.4.1 설계 요구 조건

(1) 콘크리트 교량은 목표하는 수명 동안 사용 중 발생 가능한 모든 하중과 환경에 견딜 수 있는 구조적 저항 성능을 가져야 하며, 사용 용도에 부합하는 적합한 재료의 선정, 적절한 설계 및 상세, 엄격한 시공 관리를 통해 사용성과 내구성을 만족하도록 설계하여야 한다.

(2) 콘크리트 교량의 설계는 의도하는 용도에 적합한 조합 하중에 근거하여야 하며, 재료 및 구조물 치수에 대한 적절한 설계값을 선택한 후 합리적인 거동 이론을 적용하여 구한 구조 성능이 요구되는 한계 기준을 만족한다는 것을 검증하여야 한다.

#### 1.4.2 설계 기본 변수 정의

##### 1.4.2.1 한계상태

(1) 한계상태는 설계에서 요구하는 성능을 더 이상 발휘할 수 없는 한계이다. 이 한계상태는 극한한계상태, 사용한계상태와 피로한계상태의 세 종류로 구분하여 검증하여야 한다.

(2) 극한한계상태는 붕괴, 사용자의 안전을 위험하게 하는 구조적 손상 또는 파괴에 관련된 것으로, 현실적 단순화를 위하여 붕괴 자체 대신에 붕괴 직전 상태를 극한한계상태로 간주할 수 있다.

(3) 사용한계상태는 정상적 사용 중에 구조적 기능과 사용자의 안녕 그리고 구조물의 외관에 관련된 특정한 사용성 요구 성능을 더 이상 만족시키지 않는 한계상태이다.

(4) 피로한계상태는 규칙적으로 반복되는 하중이 작용하는 부재를 구성하고 있는 철근과 콘크리트에 대해서 각각 수행하여야 한다.

##### 1.4.2.2 하중

(1) 콘크리트 교량 설계에 필요한 하중 특성값, 하중조합 및 하중계수는 KDS 24 12 11과 KDS 24 12 21에서 규정한 값을 사용하여야 한다.

(2) 작용 하중에 의해 구조물의 각 부위에 유발되는 하중영향은 설계 상황에 적합한 하중 크기와 조합, 구조물의 기하학적 치수와 사용하는 재료의 설계값을 기준으로 산정하여야 한다.

##### 1.4.2.3 재료

(1) 설계에 사용하는 재료의 성질에 관한 기준값은 적절한 시험 방법에 의해 획득한 실제 실험 자료의 통계적 분포에서 특정한 분위수에 해당하는 값으로 정해야 한다. 이 설계기준에서 따로 정의하지 않는 경우에는 재료의 성질을 나타내는 값은 표준값을 사용한다.

(2) 재료의 공칭값을 기준값으로 사용할 수 있다. 이 공칭값은 한국산업규격에서 정해진 값 또는 이와 동등한 자격을 갖춘 시험 기관이나 제조 회사에서 제공하는 자료로 정할 수 있다.

(3) 재료의 설계값은 재료 기준값에 재료계수를 곱하여 결정한 값이다.

① 재료계수는 설계상황을 반영하는 각 하중조합에 대해 표 1.4-1에서 주어진 값을 적용하여야 한다.

② 충분한 품질관리에 의해 보증할 수 있다면, 표 1.4-1에서 주어진 재료계수를 증가시킬 수 있다.

<table>
<caption>
표 1.4-1 재료계수
</caption>
<tbody>
<tr>
<td>
하중조합</td>
<td>
콘크리트 <img src="../../assets/9a4d76dff602f09b1c6d2da67d7eff89941d900ef2996f84e93ecf773b43a68c.gif" alt="KCSC image"></td>
<td>
철근 또는 프리스트레싱 강재 <img src="../../assets/b17ad7fd7fe369c7f883b911f9e4b051c54474082adbf2c727ba2ea60efee345.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
극한하중조합-I, -II, -III, -IV, -V
극단상황하중조합-I, -II
사용하중조합-I, -III, -IV, -V
피로하중조합 </td>
<td>
0.65
1.0
1.0
1.0</td>
<td>
0.90
1.0
1.0
1.0</td>
</tr>
</tbody>
</table>

##### 1.4.2.4 구조물 치수

(1) 하중영향과 저항성능을 산정하는 데 사용하는 구조물 치수에 관련한 설계값은 공칭값으로 나타낼 수 있다.

(2) 구조물의 치수에 관련된 오차가 해당 구조물의 신뢰성에 현저한 영향을 미칠 경우에 치수의 설계값은 공칭값에 변동 편차를 고려하여 결정하여야 한다.

##### 1.4.2.5 설계 강도

(1) 구조물 또는 부재의 설계 강도는 충분히 정확한 역학적 거동 모델에 재료의 설계 강도, 구조물의 공칭치수를 적용하여 산정하여야 한다.

(2) 특수한 상황에서 구조물의 설계 강도를 실험에 의하여 결정할 수 있다.

#### 1.4.3 설계 사항

##### 1.4.3.1 일반

(1) 모든 가능한 설계 상황에 부합하는 하중조합에서, 하중영향과 설계강도를 기준으로 적합한 한계상태를 초과하지 않는다는 것을 검증하여야 한다.

(2) 구조 계산은 모든 변수를 포함하고 있는 적절한 설계 모델을 사용하여 수행하여야 한다. 이 설계 모델은 구조 거동을 충분히 정밀하게 예측할 수 있는 것이어야 한다.

##### 1.4.3.2 극한한계상태

(1) 검증 항목

① 구조계의 정력학적 평형 한계상태를 검토할 때, 안정화 하중영향 값이 불안정화 하중영향 값보다 크다는 것을 검증하여야 한다.

② 구조물의 단면 또는 연결부의 파괴나 과도한 변형에 대한 한계상태를 검토할 때, 설계저항강도가 계수하중영향 보다 크다는 것을 검증하여야 한다.

③ 2차영향에 의해 유발되는 안정성 한계상태를 검토할 때, 작용 하중이 계수하중을 초과하지 않는 한, 불안정이 발생하지 않는다는 것을 검증하여야 한다.

④ 콘크리트교량을 설계할 때, KDS 24 12 11과 KDS 24 12 21에서 정의한 부재저항계수는 특별한 규정이 없는 한 항상 1.0을 적용하여 극한한계상태를 검증하여야 한다.

(2) 하중 조합

① 하중의 크기와 하중계수, 하중조합은 원칙적으로 KDS 24 12 11과 KDS 24 12 21의 규정을 적용하여야 한다.

② 각각의 불리하게 작용하는 하중 경우 마다, 동시에 발생한다고 간주되는 하중들의 조합에 의해 유발되는 계수하중영향값을 결정하여야 한다.

③ 구조물 해석에서 고정하중의 하중영향이 위치마다 큰 폭으로 변화하는 경우에는 불리한 하중 조합과 유리한 하중 조합을 분리하여 별도로 검토하여야 한다.

④ KDS 24 12 11에서 정한 여러 하중 조합에서, 활하중의 하중영향을 증가시킴으로써 구조물에 불리하게 작용하는 고정하중은 KDS 24 12 11과 KDS 24 12 21에서 주어진 최대 하중계수를 적용하고, 반면에 활하중의 하중영향을 감소시킴으로써 구조물에 유리하게 작용하는 고정하중은 최소 하중계수를 적용한다.

##### 1.4.3.3 사용한계상태

(1) 사용성 요구조건을 만족시키기 위해서는 KDS 24 12 11과 KDS 24 12 21에 규정된 사용하중조합에 의한 하중영향이 적합한 사용한계기준을 초과하지 않는다는 것을 검증하여야 한다.

(2) 사용한계기준은 구조물의 형태와 현장 주변 환경에 따른 사용성 요구조건을 고려하여 정하여야 한다.

(3) 적합한 사용하중조합에서 콘크리트 압축응력의 한계값을 설정하여 콘크리트의 손상이나 과도한 크리프 변형을 방지해야 한다.

(4) 적합한 사용하중조합에서 철근의 인장응력 한계값을 설정하여 비탄성 변형과 과도한 균열을 제한하여야 한다.

(5) 사용한계상태를 검증하기 위한 간단한 보조 방법이 주어진 경우에는 여러 조합하중에 대한 상세한 계산을 생략할 수 있다.

(6) 사용한계상태를 검토할 때, 특별히 지정하지 않는 한, 재료계수값은 1.0을 취해야 한다.

##### 1.4.3.4 피로한계상태

(1) 규칙적인 교번 하중이 작용하는 구조 요소와 부재에 대하여 피로한계상태를 검증하여야 한다.

(2) 콘크리트 교량의 피로한계상태의 검증은 4.3의 규정에 따라 수행하여야 하며 교번 응력이 없거나 현저하지 않은 경우는 피로를 검토하지 않아도 된다.

### 1.5 구조해석

#### 1.5.1 일반 사항

(1) 1.5의 규정 이외의 사항은 KDS 24 10 11(4)의 규정을 적용하여야 한다.

(2) 보, 슬래브, 또는 이와 유사한 휨부재와 기둥과 같이 축력과 휨모멘트가 동시에 작용하는 부재는 일반적으로 평면유지의 가정이 유효하다고 간주할 수 있다. 다만, 평면유지의 가정이 유효하지 않은 깊은 보, 브래킷, 내민받침, 벽체 등과 같은 부재와 응력교란영역에 대해서는 1.5.4.4의 스트럿-타이 모델과 같은 추가적인 국부해석이 필요하다.

(3) 기하학적인 오차 그리고 하중재하 위치에서 발생 가능한 오차는 주요 허용오차와 관계된 기하학적 결함으로서 부재와 구조물의 해석에 포함하여야 한다. 4.1.1.2(5)에 규정된 최소 편심량은 단면 설계에 대한 것으로서 이를 구조해석에 포함하여서는 안 된다. 하중이 재하되지 않은 구조물에서의 기하 형상 오차는 구조물에 불리하게 영향을 미치는 경우 극한한계상태에서 고려하여야 하며, 사용한계상태에서는 고려할 필요가 없다.

(4) 변형 또는 내부 단면력의 변동과 같은 콘크리트의 시간 의존적 거동에 의한 하중영향은 일반적으로 사용한계상태에서 고려하면 되지만, 2차 효과에 민감하거나 내부 단면력의 재분배가 불가능한 구조물 또는 요소 부재와 같은 특수한 경우에는 극한한계상태에서도 이들의 영향을 고려하여야 한다.

(5) 프리캐스트구조물의 해석에서는 다음을 고려하여야 한다.

① 각 시공 단계에서 적절한 기하 조건과 역학적 성질

② 연결부의 실제 변형 및 강도

(6) 지지된 요소의 자중에 의한 마찰로 인해 발생하는 유리한 수평 구속 효과는 아래의 조건을 모두 만족하는 경우 고려할 수 있다.

① 마찰에 의해 구조의 전체 안정성이 좌우되지 않을 때

② 받침의 배치가 요소의 교번 하중하에서 불균등하여 반대방향 미끄러짐이 중첩되는 것을 방해할 때(예를 들어 단순지지 요소의 접촉 단부의 교번 온도 영향 작용)

③ 심각한 충격하중의 가능성이 없을 때

④ 비내진 구조 요소

(7) 구조물의 강도와 접합부의 일체성에 관련하여 설계할 때 수평 이동의 영향을 고려하여야 한다.

#### 1.5.2 구조물의 이상화

##### 1.5.2.1 전체 해석을 위한 구조 모델

(1) 구조의 요소들은 그들의 특성과 기능을 고려하여 보, 기둥, 슬래브, 판, 아치, 쉘 등으로 분류할 수 있으며, 이러한 요소들의 조합으로 이루어진 구조물의 해석을 위해서 아래의 규칙을 따라야 한다.

① 전체 단면 깊이에 대하여 4배보다 큰 경간을 갖는 부재는 보로 해석하여야 하며 그렇지 않은 경우에는 깊은 보로 해석하여야 한다.

② 전체 단면 깊이에 대하여 5배 이상의 폭을 갖는 부재는 슬래브로 해석하여야 하며, 등분포 하중이 지배적인 슬래브는 다음의 경우 일방향 슬래브로 해석할 수 있다.

가. 두개의 자유단과 평행한 변을 갖는 경우

나. 변장비가 2.0 이상인 4변 지지 직사각형 슬래브의 중심 부분

③ 리브 슬래브 또는 와플 슬래브는 플랜지와 횡방향 리브가 다음의 조건을 만족하는 충분한 비틀림 강성을 갖는다면, 분리된 요소로 해석할 필요가 없다.

가. 리브 간격이 1,500mm 이하

나. 플랜지 아래의 리브 깊이가 리브 폭의 4배 이하

다. 횡방향 리브의 순간격은 슬래브 전체 깊이의 10배 이하

라. 최소 플랜지 두께가 리브 순간격의 1/10 이상

마. 최소 플랜지 두께가 일반적인 경우에는 50mm 이상. 단, 리브 사이를 영구 블록으로 채운 경우에는 40mm이상

④ 단면 깊이가 폭의 4배 이하이며 높이가 단면 깊이의 3배 이상인 부재로서 축압축력을 주로 받는 부재는 기둥으로 해석하여야 하며, 그렇지 않은 경우에는 벽체로 해석하여야 한다.

##### 1.5.2.2 기하학적 자료

(1) T형 보의 유효 플랜지폭은 KDS 24 10 11(4.6.7)의 규정에 따른다.

(2) 보와 슬래브의 유효 경간 <img src="../../assets/d1cfbbc872905df1e3e395ef4b2d8f36d1b2f53f8ea4fe1a52f24a9ab9725062.gif" alt="KCSC image">은 다음 식과 같이 산정하여야 한다.

<img src="../../assets/3e2d199c3359950d14d5197abe352d3f2f2292b6d3744cba13451d14deb42cfe.gif" alt="KCSC image">                      (1.5-1)

여기서, <img src="../../assets/cb8d7451eec1e3ac331c9fa6ff69c8124444d0e7fa149e68c77107bf31141d99.gif" alt="KCSC image"> = 받침점 면 사이의 순경간

<img src="../../assets/79535c88d308d90a4fd7f42c12f84023520bd685bd2407ec61abed64f9ba1bd6.gif" alt="KCSC image"> 및 <img src="../../assets/a5c88d2408bce1d946de20d6c1a318512ddf191fbba2b2be9a801ad439d8267f.gif" alt="KCSC image"> = 지지조건에 따라 정해지는 값(그림 1.5-1 참조)

<table>
<tbody>
<tr>
<td>
<img src="../../assets/ba91d903a74aed75c657721ee43ce27a221c5fbcfe000611751289c91cae036a.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/ff160179ceddf227e10ebfd8e3b18c6fa79dc47e9155be110eb4c50bfafe07c2.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
(a) 비연속 부재</td>
<td>
(b) 연속 부재</td>
</tr>
<tr>
<td>
<img src="../../assets/d67ddac1a04517750e71fd6f3053bad99e916fde9fd7471fd7773083d5760239.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/bb5707465baf21b211a36541d47925ee33d7fdaf8dad0f126e01ecf3db314a99.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
(c) 완전 구속 지지</td>
<td>
(d) 독립 캔틸레버</td>
</tr>
<tr>
<td>
<img src="../../assets/96ea27aa14f7b4e2cb9de773fd768e0998049888af068e3f5cd2a34902d41cd6.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/71fd1157cfaf9cd0f6556950c59df876e40fdae6c326d018d08f38db81040887.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
(e) 연속 캔틸레버</td>
<td>
(f) 받침 지지</td>
</tr>
</tbody>
</table>

그림 1.5-1 구속조건에 따른 유효경간

(3) 보 또는 슬래브가 받침점과 일체로 된 곳에서 받침점에서의 위험 설계모멘트는 받침점 면에서의 값을 취하여야 하며, 이때 받침점 면의 모멘트 값은 고정단 모멘트 값의 0.65배 이상이어야 한다.

(4) 기둥과 벽체 등과 같이 지지하는 요소로 전달되는 설계 모멘트와 반력은 탄성 또는 재분배된 값 중에서 큰 값을 취하여야 한다.

(5) 벽체 상단 등과 같이 회전 구속이 없다고 간주되는 받침점을 갖는 연속보 또는 슬래브에서 경간을 지점의 중심간 거리로 간주하여 계산된 받침점의 계수 휨모멘트는 해석 방법에 관계없이 다음의 <img src="../../assets/9ef072f07a78f1d7bb864015cc1c52160bd1d55e0e0a9cb9ecc77dd90b085529.gif" alt="KCSC image"> 양 만큼 감소시킬 수 있다.

<img src="../../assets/f3a5b89a75b9750636c6bd80f5a76c8596d2c89ab60a0700d16b965f7b4f04e2.gif" alt="KCSC image">                      (1.5-2)

여기서, <img src="../../assets/2ddae4ac03752a4e99ae6a980431ba2174688f2b7503f895c1308546b549bd9f.gif" alt="KCSC image">는 받침점의 계수 반력이고, <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">는 받침점 폭( 그림 1.5-1(b) 참조)이다.

#### 1.5.3 휨모멘트 재분배

(1) 극한한계상태의 검증에서 한정된 재분배를 하는 선형 해석을 구조물의 부재 해석에 적용할 수 있다.

(2) 휨모멘트 재분배의 영향은 설계의 모든 관점에서 고려하여야 한다.

(3)연속보 또는 슬래브에 대하여 회전능력에 대한 명확한 검토가 없어도 다음의 조건을 만족할 경우에는 식 (1.5-3)의 비율로 휨모멘트를 재분배할 수 있다.

① 휨이 지배적이며

② 인접한 부재와의 지간의 비가 0.5와 2의 범위 안에 있을 때

<img src="../../assets/3fd1f765d035360ae2a81efec1f1c1c90599df8d248a2462310386952358b8b2.gif" alt="KCSC image"><img src="../../assets/f219e42b583d9cbdd91e8ab1dac74cc18c71ba5b1effd4d1e8c3a18fc3077d44.gif" alt="KCSC image">               (1.5-3)

여기서, <img src="../../assets/f4b4ba1080a07ec047ec69388907445da1ddfac7402caa1e3d8ecfdf89718cbe.gif" alt="KCSC image"> = 탄성해석으로 구한 휨모멘트에서 재분배할 수 있는 휨모멘트의 비율

  (<img src="../../assets/dafcf02951d45b36f1d13e9aeee3360983047145afbec1829e7fca47d6b824fc.gif" alt="KCSC image">, 4.6.2.1(3) 참조)

<img src="../../assets/06b57d3ea571e78caf1b817cff1da46359ae42d4eb59b936d56995a776a8058f.gif" alt="KCSC image"> = 극한한계상태에서의 중립축의 깊이

<img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image"> = 단면의 유효깊이

<img src="../../assets/13a2b14ea0d312953d14bf3f43a9bf46428427d125027bbf43045b7db6caae11.gif" alt="KCSC image">= 3.1.2.5에 따른 단면의 극한한계변형률

#### 1.5.4 소성해석

##### 1.5.4.1 일반사항

(1) 소성해석에 기초한 방법은 극한한계상태에서만 적용하여야 한다.

(2) 위험 단면의 연성은 예상된 붕괴 메커니즘에 도달하기에 충분하도록 커야 한다.

(3) 소성해석은 하한계해나 상한계해에 기초하여야 한다. 하한계법은 한계해석(limit analysis)에서 평형조건만을 만족하는 경우의 해를 구하는 방법이며, 상한계법은 한계해석에서 운동적합조건만을 만족하는 경우의 해를 구하는 방법이다.

(4) 하중은 점진적으로 증가하는 단조증가 하중으로 가정할 수 있다.

##### 1.5.4.2 보와 골조 및 슬래브에 대한 소성해석

(1) 소성해석을 극한한계상태에 적용하기 위해서는 1.5.4.3의 회전 능력 요구 조건을 만족하여야 한다.

(2) 다만, 아래의 조건을 만족하면 회전능력 요구 조건을 검토하지 않아도 소성해석을 극한한계상태에 적용할 수 있다.

① 인장철근량은 어느 단면에서나 아래의 조건을 만족한다.

<img src="../../assets/dac32f66e49dc3c749bd184572e913a7ecb9bf1dc4455c6c10f731c89308c197.gif" alt="KCSC image">(<img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">≤40MPa)

<img src="../../assets/505a416231dc36bb4a726d65798d863d33f62b4b4b12940ebff34b4615d95cfa.gif" alt="KCSC image">(<img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">＞40MPa)

② 받침부의 부모멘트에 대한 경간 중앙의 정모멘트 비는 0.5와 2.0 사이에 있다.

##### 1.5.4.3 회전 능력

(1) 극한한계상태에서의 소성회전 조건을 충족하기 위해서는 다음의 조건을 만족하여야 한다.

① 소성힌지영역에서 인장철근량은 아래의 조건을 만족한다.

<img src="../../assets/f059974fa9ff2bcc865b29c310c150bbbd37effeef3accaefdc8da1d759ab882.gif" alt="KCSC image">(<img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">≤40 MPa)

<img src="../../assets/8991cbf1cc15a53572021ef28060034743d3b51778e3c77806242589b7b7af3d.gif" alt="KCSC image">(<img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">&gt;40 MPa)

② 소성힌지영역에서 계산된 회전각(<img src="../../assets/e56fa40ee4283be699fcbbcc7a5882c9c9fb8123ee920d5c9a89df2d04e9e6a9.gif" alt="KCSC image">)이 허용 소성회전각(<img src="../../assets/eb33a8dabfec0903dd98230e345a31774792b33f862ae67ab086a71736eda813.gif" alt="KCSC image">) 이하이다.

(2) 허용 소성회전각(<img src="../../assets/eb33a8dabfec0903dd98230e345a31774792b33f862ae67ab086a71736eda813.gif" alt="KCSC image">)은 다음 식에 의해 계산할 수 있다.

<img src="../../assets/d5132117161968e8b5584ec4165f90729c402e287d9a75afd2a4b2a5e205729f.gif" alt="KCSC image">                        (1.5-4)

여기서, <img src="../../assets/d818ffa67d8cef6921db0c370ce09ab45e3ee46c117c609586e28e551c9576ea.gif" alt="KCSC image">= 전단지간비에 따른 보정계수(<img src="../../assets/45540a2639bc455750446a94203b81aa2314ce45ee3efa25c62ad0c03643197a.gif" alt="KCSC image">)

<img src="../../assets/bcf61fc1344e8492cd17b3924f71af2dc1ec361022364879091ef089065ed302.gif" alt="KCSC image">= 전단지간비(<img src="../../assets/24c8b0b05bfad8be9fa6d5df29c873d1f45fea5df661c99b100a12944b08753e.gif" alt="KCSC image">)

<img src="../../assets/7d0e3be0d2127581f00db0fd676ef5c573dbfc1641b220b90fa4cfde76c87aca.gif" alt="KCSC image">= 그림 1.5-2의 기준 소성회전각으로서 40MPa에서 80MPa 범위의 콘크리트

압축강도에 상응하는 값은 보간하여 구한다.

<img src="../../assets/ee154407ea7ec7b0f1afc8d617cdde9cf3b6b9d3ee356ba1d075b5ae38ac64a1.gif" alt="KCSC image">

그림 1.5-2 기준 소성회전각(<img src="../../assets/309c4e57929ec598309d4503cb44bf89eb5ad1d9da5a9dd0b9134cae33c1b30d.gif" alt="KCSC image">)

##### 1.5.4.4 스트럿-타이 모델에 의한 해석

(1) 스트럿-타이 모델은 응력교란영역의 상세설계에 사용할 수 있다. 일반적으로 이 모델은 불연속 지점으로부터 거리 <img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">(부재단면의 깊이)에까지 적용한다.

(2) 스트럿-타이 모델은 압축응력장을 대표하는 스트럿과 철근을 대표하는 타이, 그리고 절점영역으로 구성된다. 스트럿-타이 모델의 요소들이 받는 힘은 극한한계상태에서 적용된 하중과 평형을 유지하는 조건으로부터 산정하여야 한다.

(3) 스트럿-타이 모델의 요소들은 4.1.5의 규정에 따라 크기를 정하여야 한다.

(4) 스트럿-타이 모델에서 타이는 대응하는 철근의 위치와 방향이 일치하여야 한다.

#### 1.5.5 비선형 해석

(1) 평형조건과 적합조건을 만족하며, 재료의 비선형 거동이 적절히 반영되었다면, 비선형 해석법은 극한한계상태와 사용한계상태 모두에 대하여 적용하여도 좋다. 해석은 1차 또는 2차 해석을 할 수 있다.

(2) 극한한계상태에서 비탄성 변형이 발생하는 것으로 해석된 국부 위험단면의 강도는 불확실성을 적절히 고려하여 검토하여야 한다.

(3) 비선형해석을 하는 경우, 파괴에 대한 불확실성을 고려하는 것을 제외하고는 실질적인 강성을 나타내는 재료 성질을 사용하여야 하며, 적용 범위를 명확히 하여야 한다.

#### 1.4.6 장주 효과

##### 1.4.6.1 일반사항

(1) 축력과 휨모멘트가 동시에 작용하는 부재(휨압축부재) 중 횡방향 상대변위가 구속되어 있지 않은 비횡구속 골조의 휨압축부재에서 세장비 <img src="../../assets/0d266907b209de3a5ab90b54a226cb5d75e36b31d03a2bfd52dd2ac1bdc49d84.gif" alt="KCSC image">의 값이 22 이하인 경우에는 장주 효과를 무시할 수 있다.

(2) 횡방향 상대변위가 구속되어 있는 횡구속 골조의 휨압축부재에서 세장비 <img src="../../assets/0d266907b209de3a5ab90b54a226cb5d75e36b31d03a2bfd52dd2ac1bdc49d84.gif" alt="KCSC image">의 값이 <img src="../../assets/145c43dd95eb52a3a9867deaee5184c540464f42c998633fd704d4279f5a31d7.gif" alt="KCSC image"> 이하인 경우에는 장주 효과를 무시할 수 있다. 이때 휨압축부재 양단 모멘트 중 절댓값이 작은 모멘트를 <img src="../../assets/0b53f4958e867c86914d51f07592bca98f6ca615a53685e0c1e6713baf8c8aa1.gif" alt="KCSC image">으로 하고 큰 모멘트를 <img src="../../assets/7b19eeb4cb526045a9b7313fa4dde7ccb072298de58b818c5b0624c22d3f0d65.gif" alt="KCSC image">로 하며, <img src="../../assets/145c43dd95eb52a3a9867deaee5184c540464f42c998633fd704d4279f5a31d7.gif" alt="KCSC image"> 는 40을 초과할 수 없다. <img src="../../assets/47b0dc4ac0d677d7b2d2ec6f5740401fd604bd268ef160404bbd9d2e570fe972.gif" alt="KCSC image">의 값은 기둥이 단일 곡률일 때 양(＋)으로, 이중 곡률일 때 음(－)으로 취하여야 한다.

(3) 장주 효과는  KSD 24 10 11(4.5.3.2)의 대변위 이론에 따라 2차해석(<img src="../../assets/6fb2b822df39316eabb0e40226e12673bee434752ccce8409fcb3481b1b0e027.gif" alt="KCSC image"> 해석)을 적용하여 하중효과에 대한 횡방향 처짐의 영향을 고려하여야 하지만, 근사해석법으로 강성을 기반으로 하는 근사해석법이나 곡률을 기반으로 하는 근사해석법을 적용할 수 있다.

(4) 강성을 기반으로 하는 근사해석법으로는  KSD 24 10 11(4.5.3.3(2))의 모멘트 확대계수를 적용할 수 있으며, KSD 24 10 11(4.5.3.3(2))에 따라 모멘트 확대계수법을 적용하여 철근콘크리트 휨압축부재를 설계할 때에는 (1.5.6.2)에 따라야 한다. 이때 모멘트 확대계수의 값은 1.4를 초과하지 않도록 설계하여야 한다.

(5) 장주효과를 고려하여 철근콘크리트 휨압축부재를 설계할 때  KSD 24 10 11(4.5.3.3(2))에 따른 모멘트 확대계수법을 적용하는 대신, 콘크리트구조기준에 따른 모멘트 확대계수법을 적용하여 설계할 수 있다.

(6) 곡률을 기반으로 하는 근사해석법을 적용할 때에는 각각의 휨압축부재에 개별적으로 적용하여야 하며, 부재의 좌굴형상을 고려한 유효길이와 부재의 최대 곡률을 기반으로 하여 해석한 횡방향 처짐에 축력을 곱하여 2차모멘트를 구하고, 이를 1차모멘트에 추가하여 확대 모멘트를 구하여야 한다.

(7) 2축 휨이 작용하는 휨압축부재는 단면의 두 주축에 대하여 장주효과를 고려하여야 한다.

##### 1.5.6.2 모멘트 확대계수법의 적용

(1)모멘트 확대계수법을 적용하여 철근콘크리트 휨압축부재를 설계할 때에는 탄성해석으로 결정되는 계수축력 <img src="../../assets/78de002db3f2cbb1f6b70bc7a328721e2d886950cfafd3f014f2747ff67371de.gif" alt="KCSC image">와  KSD 24 10 11(4.5.3.3(2))에 명시된 확대계수모멘트 <img src="../../assets/559b6dec59b5d391037c915f24d1e3c7c3709aa33eaf15ac3b95237520e95d1f.gif" alt="KCSC image">에 근거하여 설계하여야 한다.

(2) 계수축력 <img src="../../assets/78de002db3f2cbb1f6b70bc7a328721e2d886950cfafd3f014f2747ff67371de.gif" alt="KCSC image">와 기둥 양단의 계수휨모멘트 <img src="../../assets/0b53f4958e867c86914d51f07592bca98f6ca615a53685e0c1e6713baf8c8aa1.gif" alt="KCSC image">과 <img src="../../assets/7b19eeb4cb526045a9b7313fa4dde7ccb072298de58b818c5b0624c22d3f0d65.gif" alt="KCSC image">,는 탄성골조해석에 따라 계산하여야 한다. 이때 탄성골조해석에서 단면 특성으로 다음 값을 사용할 수 있다. 다만 횡방향 지속하중이 작용할 경우와 안정성을 검토할 경우에는 단면2차모멘트를 <img src="../../assets/7d5648d3a2ab8aa8e8f7cb3de0bd2c233ac585674076da738e7ceb70aeaa7fc6.gif" alt="KCSC image">로 나누어야 한다.

① 탄성계수 : 3.1.2.2에 규정된 콘크리트의 탄성계수 <img src="../../assets/6b35add587761624f6d4828d107ac7ee0fc885c536adaa57779dc16edc47ae2b.gif" alt="KCSC image">

② 단면2차모멘트 : 다음 값에 따른다.

보：0.35<img src="../../assets/e2c0bed5608ca1cb28d3accdf50b879b4699b14b18df8e4c5a3324f87f22d575.gif" alt="KCSC image">

기둥：0.70<img src="../../assets/e2c0bed5608ca1cb28d3accdf50b879b4699b14b18df8e4c5a3324f87f22d575.gif" alt="KCSC image">

비균열 벽체：0.70<img src="../../assets/e2c0bed5608ca1cb28d3accdf50b879b4699b14b18df8e4c5a3324f87f22d575.gif" alt="KCSC image">

균열 벽체：0.35<img src="../../assets/e2c0bed5608ca1cb28d3accdf50b879b4699b14b18df8e4c5a3324f87f22d575.gif" alt="KCSC image">

③ 단면적 : 1.0<img src="../../assets/44209bb904c2bbd7a24eb3711bcc102cbb3ae50bf4c71c9da88240763f31bd13.gif" alt="KCSC image">

(3) 횡구속 골조에서 <img src="../../assets/bdacfe5dbc0b9d709beba442f2faf97eb497965c5af3370de629711b56704c47.gif" alt="KCSC image">는 각각의 하중조합에서 최대 계수축력에 대한 최대 계수지속 축력의 비이며, 비횡구속 골조에서 <img src="../../assets/bdacfe5dbc0b9d709beba442f2faf97eb497965c5af3370de629711b56704c47.gif" alt="KCSC image">는 1개 층 전체에서의 최대 계수전단력에 대한 최대 계수지속전단력의 비이다. 비횡구속 골조에서 안정성을 검토 하는 경우, <img src="../../assets/bdacfe5dbc0b9d709beba442f2faf97eb497965c5af3370de629711b56704c47.gif" alt="KCSC image">는 1개 층 전체에서의 최대 계수축력에 대한 최대 계수지속축력의 비이다.

(4)압축부재의 비지지길이 <img src="../../assets/347507f940c24943812795188f8776a16bcedfb6615fec40b20b6464cb2d5658.gif" alt="KCSC image">는 압축부재를 횡방향으로 지지할 수 있는 부재의 순간격으로 취한다. 헌치가 있는 경우에는 헌치 끝에서 비지지길이를 취한다.

(5) 회전반경 <img src="../../assets/2b20d7a00361030c4ea3fb078576e0eed5cb2f00afcf70475be51e1dd2361a14.gif" alt="KCSC image">은 전체 콘크리트 단면에 대하여 계산하여야 한다.

(6) 횡구속 골조구조물의 휨압축부재의 유효길이계수 <img src="../../assets/215f788f7ca0762939b1045fcce8e16dade6cf89010d96ca127dedb47ce10f35.gif" alt="KCSC image">는 해석에 의해 보다 작은 값이 타당하다는 것이 증명되지 않는다면 1.0으로 하여야 한다. 해석에 의해 <img src="../../assets/215f788f7ca0762939b1045fcce8e16dade6cf89010d96ca127dedb47ce10f35.gif" alt="KCSC image">를 결정할 때는 1.5.6.2(2)에 따라 상대강성을 고려하여야 한다.

(7)비횡구속 골조구조물의 휨압축부재의 유효길이계수 <img src="../../assets/215f788f7ca0762939b1045fcce8e16dade6cf89010d96ca127dedb47ce10f35.gif" alt="KCSC image">는 1.5.6.2(2)에 따라 상대강성을 고려하여 결정하여야 하며 1.0 이상이어야 한다.

(8)모멘트 확대계수를 계산할 때, 더욱 정밀한 해석에 의하지 않는다면, 좌굴하중 <img src="../../assets/e707e126854a9d315b616ed0fb692afe8199341840832f6ee02b273fc0bb505a.gif" alt="KCSC image">를 결정하는데 사용되는 <img src="../../assets/2701a3e697c643463ca91dec9a1d10fb5e79ee1344333229e8b6ba250a6702d2.gif" alt="KCSC image">는 다음 중 큰 값을 적용한다.

<img src="../../assets/e31f2d16d4cd5042da4996802979a8122a1e425ed7979323b0f71784ae31acbf.gif" alt="KCSC image">                   (1.5-5)

<img src="../../assets/e9b7c21189194d27bf51b7dededa0bd751a0335cb19393d779723d89d46d7a45.gif" alt="KCSC image">                       (1.5-6)

여기서, <img src="../../assets/cfc405aab7e7e74e8cc75294fa6f601a4f0505d48104b303392508ae841148f6.gif" alt="KCSC image">= 콘크리트의 탄성계수(MPa)

<img src="../../assets/e12c136a8248bb4d43b4550c8ee1d0487c0e97dcb93946da42eece97eb9118f3.gif" alt="KCSC image">= 도심축에 대한 콘크리트 총단면의 단면2차모멘트(<img src="../../assets/6b95cb3c20b052a7fee7e01f81cd41dee1af795ef66dd9deb9e9a906c6f9072b.gif" alt="KCSC image">)

<img src="../../assets/6a0b4f9d2495f81f4c17e24ad20468360c3b110052daa944ee5ee7bb00c734cb.gif" alt="KCSC image">= 종방향 철근의 탄성계수(MPa)

<img src="../../assets/7c5d354047ca76c9a1985c3149ce76b4d059d47e16c6fe035347dfcacb48ff20.gif" alt="KCSC image">= 도심축에 대한 종방향 철근의 단면2차모멘트(<img src="../../assets/6b95cb3c20b052a7fee7e01f81cd41dee1af795ef66dd9deb9e9a906c6f9072b.gif" alt="KCSC image">)

<img src="../../assets/d23d63b0d8f994f43be32f271a76f10f052df4c41b4e28f872181202bafcb40c.gif" alt="KCSC image">= 횡구속 골조에서 최대 계수축력에 대한 최대 계수지속축력의 비, 비횡구속 골조에서는 최대 계수전단력에 대한 최대 계수지속전단력의 비이며, 항상 양(+)이다.

(9) 편심을 가지고 긴장된 부재는, 긴장력에 의한 횡방향 처짐의 영향을 고려하여 확대 모멘트를 계산하여야 한다.

#### 1.5.7 프리스트레스트 구조물

##### 1.5.7.1 개요

(1) 이 절에서 프리스트레스는 긴장된 프리스트레싱 강재에 의해 콘크리트에 도입되는 것을 말한다.

(2) 프리스트레싱에 의한 하중영향과 강도를 검토하여야 하며, 그에 따른 정착부의 지압강도를 검증하여야 한다.

(3) 일반적으로 프리스트레스는 조합하중의 일부로서 작용력 조합으로 반영되며, 하중영향은 내부휨모멘트와 축력에 포함되어야 한다.

(4) 부재의 취성파괴를 피하여야 한다.

(5) 일반적인 경우의 프리스트레스트 콘크리트 구조물은 다음의 최소조건을 만족하여야 한다.

① 포스트텐션 부재의 콘크리트 설계기준압축강도는 30MPa 이상, 프리텐션 부재의 콘크리트 설계기준압축강도는 35MPa 이상이어야 한다.

② 프리스트레스트 콘크리트 개별 부재의 기압축 인장영역의 프리스트레싱 강재는 소수의 강재의 파괴가 전체 부재의 파괴를 유발하지 않도록 표 1.5-1의 최소한의 개수의 강재로 이루어져야 한다.

<table>
<caption>
표 1.5-1 프리스트레스트 콘크리트 개별 부재의 기압축 인장영역에 배치되어야 할 프리스트레싱 강재의 최소 개수
</caption>
<tbody>
<tr>
<td>
프리스트레싱 강재 종류</td>
<td>
최소 개수</td>
</tr>
<tr>
<td>
강봉 또는 강소선</td>
<td>
3</td>
</tr>
<tr>
<td>
강연선 또는 다발 강선의 소선</td>
<td>
7</td>
</tr>
<tr>
<td>
강연선 이외의 프리스트레싱 강재</td>
<td>
3</td>
</tr>
</tbody>
</table>

##### 1.5.7.2 긴장할 때 프리스트레스 힘의 제한

(1) 최대 긴장력

① 프리스트레싱 강재에 가하는 최대 힘, <img src="../../assets/f7b93638a5f58af501829204265dba2619db513c335207b0ab7c5f44f41a5114.gif" alt="KCSC image">(즉, 긴장작업 시 긴장단에서의 힘)는 다음 값을 초과해서는 안 된다.

<img src="../../assets/f16d9feb17cecd8458105690fb0c9e76ab350aee119508431343307943b01615.gif" alt="KCSC image">                      (1.5-7)

여기서, <img src="../../assets/cc46676ef5e82c45b9ee11df45008bce31d568cb4494e3167affaebc536e4dae.gif" alt="KCSC image">는 프리스트레싱 강재의 단면적이며, <img src="../../assets/0b0b00d7a64ea4b9af219cb41e83ffffe8c1edb2e249d52f36abbb4322d2c2a9.gif" alt="KCSC image">는 프리스트레싱 강재의 최대 응력으로 <img src="../../assets/8c4dd23d45bf10f7374cc9b79e49e42cd0c71f06abfcca1a83f67ffd43578f0f.gif" alt="KCSC image"> 또는 <img src="../../assets/6d1fb55d885b7874a0dc6b14ccf64dd95804d1f3b9f19ea9685a7c45479f4b91.gif" alt="KCSC image"> 중에서 작은 값이다. 3.3.1(6)에 따라 항복점이 뚜렷하지 않은 경우에는 <img src="../../assets/24f0429292dab80c57508808fc550941cf7112d248f714318fb711f817cc7a6f.gif" alt="KCSC image">의 값으로 <img src="../../assets/0b55ca5b0865b542442a77273cb5264a183acd2cf779548c597d0dbd0aa6d47f.gif" alt="KCSC image">의 값을 쓸 수 있다.

② 만일 긴장력을 최종 프리스트레스 힘의 ±5% 정확도로 측정할 수 있다면 초과 긴장을 할 수 있다. 이때 (예를 들어 롱라인 프리텐션 작업에서 예상보다 높은 마찰이 발생할 경우) 최대 프리스트레스 힘 <img src="../../assets/611bdfec8a479d2200a9535f658e6d8b63fbc4d236577b8dd4329559dadc0161.gif" alt="KCSC image">는 <img src="../../assets/7f7dc68de3e8257cff077dde495324b7c7602731a6322011920b3d68d601a81c.gif" alt="KCSC image">까지 증가시킬 수 있다.

(2) 콘크리트 응력의 제한

① 포스트텐션 정착장치 위치의 국부적인 콘크리트의 파쇄나 쪼갬이 방지되어야 한다.

② 프리스트레스가 개개의 프리스트레싱 강재에 순차적으로 도입될 때, 소요 콘크리트 압축강도는 감소될 수 있다. 시간 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">에서의 최소압축강도 <img src="../../assets/228713e7430ee9f733a0995074438270a976b5a5a429997f667983bcd7d7223e.gif" alt="KCSC image">는 관련된 규정에 제시된 100% 프리스트레싱을 위한 콘크리트 압축강도의 50% 이상이어야 한다. 이러한 최소압축강도와 100% 프리스트레싱을 위한 압축강도 사이에서, 프리스트레스는 30%∼100% 범위로 보간할 수 있다.

③ 긴장 또는 프리스트레스를 전달할 때 작용되는 프리스트레스 힘과 기타 하중에 의한 구조물 내의 콘크리트 압축응력은 다음과 같이 제한하여야 한다.

<img src="../../assets/63e6e089f5124e8fb2e5b018c341b5c313e6be0d048a326de2f13c50b4638150.gif" alt="KCSC image">                       (1.5-8)

여기서, <img src="../../assets/950b2ae57d3e201ae99b186816c7a6f26a6aee16c1aba404088b79275baead37.gif" alt="KCSC image">는 프리스트레스 힘을 받게 되는 시간 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">일 때의 콘크리트의 설계기준압축강도이다. <img src="../../assets/950b2ae57d3e201ae99b186816c7a6f26a6aee16c1aba404088b79275baead37.gif" alt="KCSC image">는 (1.4.2.3)에 따라 정할 수 있다. 프리텐션 부재의 경우, 실험이나 경험에 의해 입증될 수 있다면 프리스트레스 전달시의 응력은 <img src="../../assets/83697ccb33dede86960c7f8ad6b48e26707c34af39a3b1549da6cc1f29634af9.gif" alt="KCSC image">로 증가될 수 있다. 만일 압축응력이 영구히 <img src="../../assets/8ae43a63b4f5c6a1acc7bd9fb23ee438e5b261dbc2eafee2166fbbb7206fa6ac.gif" alt="KCSC image">를 초과할 때에는 크리프의 비선형성을 고려하여야 한다.

(3) 계측

포스트텐션의 경우, 프리스트레스 힘과 프리스트레싱 강재의 신장량은 계측을 통해 검사하여야 하며, 마찰에 의한 실제 손실량을 조절하여야 한다.

##### 1.5.7.3 긴장한 뒤 프리스트레스 힘의 계산

(1) 긴장 및 정착 직후(포스트텐션) 또는 프리스트레스 도입 직후(프리텐션), 시간 <img src="../../assets/44d82b57181d74220cd60f8a520319c11a0266ceccdf701ab1ec4c20f6b994d5.gif" alt="KCSC image">에서 콘크리트에 전달되는 프리스트레스 힘 <img src="../../assets/8457163933b66bf7685ba18a445d95a733b0649b724821ccd01fac853aeb8567.gif" alt="KCSC image">는 다음 값을 초과해서는 안된다.

<img src="../../assets/f4bbf0f5698d4b65027f3c2d5f1e983b03606ff39edc68767f3a773d32f3e30a.gif" alt="KCSC image">                       (1.5-9)

여기서, <img src="../../assets/73fe4fa6ff4710dd39aba6f2a6e5bb1f214490bd472c139be4471c96b12abcfc.gif" alt="KCSC image">는 긴장 도입 직후의 프리스트레싱 강재의 응력으로 <img src="../../assets/6f1bc5656b77ea3ef9059fda5d3b3eb97575d423721cef828925a9fe55226402.gif" alt="KCSC image"> 또는 <img src="../../assets/842dbae4ab2031817103dbeda2f3b1db829596e81d47972ae9e0185d9716a3b3.gif" alt="KCSC image"> 중 작은 값이며, <img src="../../assets/44d82b57181d74220cd60f8a520319c11a0266ceccdf701ab1ec4c20f6b994d5.gif" alt="KCSC image">는 긴장력이 도입되는 시간이다.

(2) 임의 시간 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image"> 및 프리스트레싱 강재의 긴장단으로부터의 거리 <img src="../../assets/eb08390b29a06f1e2240f52ab5e620cd7c2678e88a64242ce1d2f2bbac8b34c1.gif" alt="KCSC image">(또는 원호길이)에서의 긴장력 <img src="../../assets/f4e0ca7094d7e1a91cf6226d6408ac6a49bd8174624557e3b3ad08eda778c563.gif" alt="KCSC image">는 긴장단에서의 최대 힘 <img src="../../assets/8457163933b66bf7685ba18a445d95a733b0649b724821ccd01fac853aeb8567.gif" alt="KCSC image">에서 손실을 제외한 값이다.

(3) 프리스트레스 힘 <img src="../../assets/8457163933b66bf7685ba18a445d95a733b0649b724821ccd01fac853aeb8567.gif" alt="KCSC image">를 결정할 때는 다음의 영향을 고려하여야 한다.

① 탄성변형에 의한 <img src="../../assets/1417bf53595eb22250ab2f9dba26403b5621d357187bb96b2c89fa85a88a0db6.gif" alt="KCSC image">

② 단기적 릴랙세이션에 의한 <img src="../../assets/f5b16d4f36bbbe6c40c32cedb80dbc7f116e60bd5f553881d48630dadae47f49.gif" alt="KCSC image">

③ 마찰에 의한 손실 <img src="../../assets/52408bbaf47a3699992c7f415d6eeaabb6fc1344ad90a44adf028f7090e17a13.gif" alt="KCSC image">

④ 정착장치의 활동에 의한 <img src="../../assets/164b3e41a23227fb978e78e262978e0a826b79586c4a4c251f10b8dd75c93f1f.gif" alt="KCSC image">

(4) 시간 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">가 <img src="../../assets/44d82b57181d74220cd60f8a520319c11a0266ceccdf701ab1ec4c20f6b994d5.gif" alt="KCSC image">를 초과할 때의 프리스트레스 힘의 평균값 <img src="../../assets/91ed614f930b0bc9274211a9956639966b7bce6abcd302b2f532280f35bb209d.gif" alt="KCSC image">는 프리스트레싱 방법에 따라 결정되어야 한다. 이때 1.5.7.3(3)에 제시된 영향뿐만 아니라, 콘크리트의 크리프와 건조수축 및 PS강재의 장기 릴랙세이션에 의한 프리스트레스의 손실도 고려하여야 한다.

##### 1.5.7.4 프리스트레스의 손실

(1) 프리텐션닝에서 프리스트레스의 즉시 손실

① 프리텐션 작업 시 발생하는 다음의 손실들을 고려하여야 한다.

가. 긴장 작업 시 : 굴곡부(곡선 배치된 PS강선, 강연선의 경우)에서의 마찰에 의한 손실과 정착장치의 활동에 의한 손실

나. 프리스트레스를 콘크리트에 도입하기 이전 : 프리스트레싱 강재를 긴장한 후 콘크리트에 프리스트레스를 전달할 때까지 경과되는 시간동안 프리스트레싱 강재의 릴랙세이션에 의한 손실

다. 프리스트레스를 콘크리트에 도입할 때 : 정착장치로부터 해방되는 프리스트레싱 강재의 작용에 의한 콘크리트의 탄성 변형에 의한 손실

(2) 포스트텐션에서 프리스트레스의 즉시손실

① 콘크리트 탄성 변형에 의한 손실

가. 프리스트레싱 강재의 긴장 순서를 고려하여 콘크리트의 변형에 따른 힘의 손실을 고려하여야 한다.

나. 탄성변형에 의한 손실 <img src="../../assets/1417bf53595eb22250ab2f9dba26403b5621d357187bb96b2c89fa85a88a0db6.gif" alt="KCSC image">는 다음과 같이 개개의 프리스트레싱 강재의 평균적인 손실로 가정할 수 있다.

<img src="../../assets/d84f02466bf7e9f62271bc694d0d0d99b897944261e66d9a84659e6f5b29a0e6.gif" alt="KCSC image">                (1.5-10)

여기서, <img src="../../assets/60c3be1cb15931a017d2c9721180b50b1c2f29dfd1c942a758ec6a90ce270ba2.gif" alt="KCSC image"> = 시간 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">일 때 도입되는 프리스트레싱 강재의 도심위치에서의 응력 변화량

<img src="../../assets/2983adf7140c932653c05d65dd8b3d91edd6a0ffbc72d44cd4eab535ea3508a8.gif" alt="KCSC image"> 또는 1(프리스트레싱 이후에 가해지는 영구하중에 의한 응력 변화량에 대하여).

<img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image">의 값이 큰 경우 근사적으로 ½을 취할 수 있다.

<img src="../../assets/da683be2dace1526b2d7c0b5ec2ef2c4b0c92e41d92579800964e23e4e615bad.gif" alt="KCSC image"> 연속적으로 긴장되는 동일한 프리스트레싱 강재의 개수

② 마찰에 의한 손실

가. 포스트텐션 방식에서 프리스트레싱 강재의 마찰에 의한 손실, <img src="../../assets/2e28a34302b497aca1589ffa34fbc12e7904bf775cdcd6569dfcc3d6a47b0d6c.gif" alt="KCSC image">는 다음과 같이 계산한다.

<img src="../../assets/11471509aa32dd706dfc947e05cddf2630c0d57d4474216a7b7bcdfdcb9b7289.gif" alt="KCSC image">               (1.5-11)

여기서, <img src="../../assets/022654a002b39c6976e69c741715f0e16128c7a5735ea8a954791fc46ecb5dcc.gif" alt="KCSC image"> : 거리 <img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image">에 걸쳐 누적된 각 변화량 (방향 또는 부호에 무관)

<img src="../../assets/e81cf38aa705365197860372a012edafc63640dbee7071e75e836cff7ed6c3fd.gif" alt="KCSC image"> : 곡률마찰계수

<img src="../../assets/0b7d46a410e4ec0c243d012ccbf8207b95ea3df5fc46287268271e3bbfaac143.gif" alt="KCSC image"> : 파상마찰계수(/단위길이)

<img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image"> : 프리스트레스 힘이 <img src="../../assets/c16cda6673a1571a7ceb0185f147343c427cceb6bd4b7bdbed172f95e12fab55.gif" alt="KCSC image">인 점으로부터 프리스트레싱 강재를 따라 측정한 거리

나. 식 (1.5-11)을 사용할 때, <img src="../../assets/e81cf38aa705365197860372a012edafc63640dbee7071e75e836cff7ed6c3fd.gif" alt="KCSC image">값에 대한 보다 정확한 자료가 없을 경우에는 표 1.5-2의 값으로 가정해도 좋다.

다. 정확한 자료가 없는 경우, 파상마찰계수 <img src="../../assets/0b7d46a410e4ec0c243d012ccbf8207b95ea3df5fc46287268271e3bbfaac143.gif" alt="KCSC image">의 값은 단위 m당 일반적인 범위인 0.001~0.007을 사용할 수 있다.

라. 평행한 강선이나 강연선으로 구성된 외부 긴장재에 대해서는 프리스트레스의 파상마찰손실을 무시할 수 있다.

<table>
<caption>
표 1.5-2 포스트텐션 긴장재 및 외부 비부착 긴장재의 곡률마찰계수, <img src="../../assets/150493133489e8460b416efc93a56550cf9df9bdfbe16c318c22e0ba620f21c8.gif" alt="KCSC image">
</caption>
<tbody>
<tr>
<td rowspan="2">
 </td>
<td rowspan="2">
포스트텐션 긴장재</td>
<td colspan="4">
비부착 외부 긴장재</td>
</tr>
<tr>
<td>
강재덕트/
윤활유 주입안함</td>
<td>
폴리에틸렌덕트/
윤활유 주입안함</td>
<td>
강재덕트/
윤활유 주입</td>
<td>
폴리에틸렌덕트/
윤활유 주입</td>
</tr>
<tr>
<td>
냉간압연강선</td>
<td>
0.17</td>
<td>
0.25</td>
<td>
0.14</td>
<td>
0.18</td>
<td>
0.12</td>
</tr>
<tr>
<td>
강연선</td>
<td>
0.19</td>
<td>
0.24</td>
<td>
0.12</td>
<td>
0.16</td>
<td>
0.10</td>
</tr>
<tr>
<td>
이형강봉</td>
<td>
0.65</td>
<td>
-</td>
<td>
-</td>
<td>
-</td>
<td>
-</td>
</tr>
<tr>
<td>
원형강봉</td>
<td>
0.33</td>
<td>
-</td>
<td>
-</td>
<td>
-</td>
<td>
-</td>
</tr>
</tbody>
</table>

③ 정착장치에서의 손실

가. 긴장 후 정착 작업 중에 정착장치의 활동에 의한 손실과 정착장치 자체의 변형에 의한 손실을 고려하여야 한다.

나. 정착장치의 활동량은 제조사의 자료를 사용할 수 있다.

(3) 프리텐션 방식과 포스트텐션 방식에서의 프리스트레스의 장기 손실

① 장기 손실은 다음의 두 가지 응력 감소를 고려하여 계산할 수 있다.

가. 지속하중에서 크리프와 건조수축에 의한 콘크리트의 변형에 의해 발생되는 변형률의 감소에 의한 응력 감소

나. 인장 상태에서 릴랙세이션에 의한 강재의 응력 감소

강재의 긴장력은 콘크리트의 크리프와 건조수축에 의한 변형률 감소에 상호 의존한다. 이러한 상호관계는 일반적으로 감소계수 0.8을 적용함으로써 근사적으로 고려할 수 있다.

② 지속하중하에서 <img src="../../assets/ec6faf42f1d5c859675a6422d78df6a83370d8c563b897afeb5374607edfef8b.gif" alt="KCSC image">위치에서의 장기 손실은 간편식인 식 (1.5-12)를 사용하여 산정할 수 있다.

<img src="../../assets/97fa582abd4e902a1fb8d736180d782d884f7fbca0fabd7aa988c0c43cd9d3d6.gif" alt="KCSC image">   (1.5-12)

여기서, <img src="../../assets/c2a779c42e57e9d63a0aaed65d926546704db36df975dcd6b6245e972a864221.gif" alt="KCSC image"> = 시간 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">일 때 크리프, 건조수축, 그리고 릴랙세이션에 의한 <img src="../../assets/eb08390b29a06f1e2240f52ab5e620cd7c2678e88a64242ce1d2f2bbac8b34c1.gif" alt="KCSC image">위치에서             의 강재의 응력변화량

<img src="../../assets/b84bddd1165eb219ac702e0b06af2011f37326db85e8764fb7cf77ea4b3222cd.gif" alt="KCSC image">= 최종건조수축에 대한 식 (3.1-30)의 값으로부터 얻는 건조수축 변형률

<img src="../../assets/2675bb7927d2e1a4f873f8922455de54a01bf5c05dd8457242d48d84804b617c.gif" alt="KCSC image"> = <img src="../../assets/ac8631e466c48826c70e07a29948783a470f767e75b000b4c3e1ad635a66341a.gif" alt="KCSC image">

<img src="../../assets/1a36ea1d41afa7951bb7a80eb6a15a9fa71c6562f34b03a25a96183b2011f332.gif" alt="KCSC image">= PS강재의 탄성계수(3.3.3(2) 참조)

<img src="../../assets/e054bbf3ab9185415c9c80897d15465332430c8b6e06049fcfb4056949a5e9f6.gif" alt="KCSC image">= 콘크리트의 탄성계수(식 (3.1-10) 참조)

<img src="../../assets/778c981eef7f1872b1f7b33960bf17bfe92faba43448842a05fef193a35287ad.gif" alt="KCSC image">= 릴랙세이션에 의한 프리스트레스의 변화량, 식 (3.3-1)에서 식 (3.3-3)까지를 적용할 때 <img src="../../assets/3279c56e79c56934f9e7a7a654073c4d1b8a3b56d76f338a3c75774b2fc49215.gif" alt="KCSC image">일 때의 값을 사용하는데, 여기서 <img src="../../assets/ae80fb211b90837e24b6a468dba86b57afd5088e82bd709663be28450551e5bd.gif" alt="KCSC image">는 프리스트레스와 지속 하중에 의한 강재의 초기 응력

<img src="../../assets/32ec5554b36f6d985481a0a7cd149ed1a560c3ef9ff3460a5c06b46890d8ee2b.gif" alt="KCSC image"> = 시간 <img src="../../assets/91de27ebae09f9b88f7a37b886e156d22768c091075bc787a92f36300bfadf73.gif" alt="KCSC image">일 때 재하된 하중에 의한 시간 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">일 때의 크리프 계수

<img src="../../assets/6b84cd11aa5be1cc2db396cccc6710eb248c2905a40237761464d6f362e02c2b.gif" alt="KCSC image"> = 고정하중과 기타 지속하중에 의한 강재 위치에서의 콘크리트 응력

<img src="../../assets/f9108f62b44ccfe9ae28c874f6ef15fda585da361e779824264b783c03f8d650.gif" alt="KCSC image"> = 프리스트레스에 의한 강재 위치에서의 콘크리트 초기응력

<img src="../../assets/85e92939c1698f357b15003fc2ad3b1bcd94a877db014d442ceb8090135ff7a5.gif" alt="KCSC image"> = 프리스트레싱 강재의 단면적

<img src="../../assets/95981c6c213d76c0e77d1493ebd63b8e235848d144b170a5a3e1de7c81c166b3.gif" alt="KCSC image"> = 콘크리트의 단면적

<img src="../../assets/2e27183a33bda48e56dc417512e5e6cf20c74158e2d14dc9467bcf11b83b0c1f.gif" alt="KCSC image">= 콘크리트 단면의 단면2차모멘트

<img src="../../assets/159d4c8bebd3a152769657c3926c1f1ee1cc03b762b85be943b186770a298c03.gif" alt="KCSC image">= 콘크리트 단면의 도심과 프리스트레싱 강재 도심 사이의 거리

식 (1.5-12)에서 압축응력과 압축변형률은 (<img src="../../assets/e04fea3a8bba9a5cc5436933ec696bee5596befd66f1a65e6553e381f71a4ce5.gif" alt="KCSC image">)부호를 사용하여야 한다.

③ 식 (1.5-12)는 각 위치의 응력을 사용하는 경우에 부착 긴장재에 대하여, 평균적 응력을 사용하는 경우에 비부착 긴장재에 대하여 적용한다. 평균응력은 외부 긴장재의 경우에는 방향변환점으로 구분되는 직선구간에서, 내부 긴장재의 경우에는 전체 길이를 따라서 산정하여야 한다.

##### 1.5.7.5 해석할 때 프리스트레스의 고려 사항

(1) 외부 긴장재에 의한 프리스트레싱으로 2차 휨모멘트가 발생할 수 있다.

(2) 어떤 다른 힘이나 휨모멘트의 재분배를 고려하기 이전에 프리스트레싱에 의한 1차 및 2차 효과에 의한 선형해석이 수행되어야 한다.(1.5.2 참조)

(3) 소성해석 및 비선형해석에서 프리스트레스의 2차 효과는 추가적인 소성회전으로 취급될 수 있으며, 이는 회전능력의 검토 시에 포함되어야 한다.

(4) 부착 긴장재를 그라우팅한 이후에는 강재와 콘크리트는 완전부착으로 가정할 수 있다. 그러나 그라우팅 시행 전의 긴장재는 비부착으로 고려하여야 한다.

(5) 외부 긴장재는 방향변환장치 사이에서 일직선으로 가정한다.

##### 1.5.7.6 극한한계상태에서의 프리스트레스 효과

(1) 프리스트레스 힘의 설계값은 <img src="../../assets/6401666102e9f9eae713421c545f3543915e35276619d9fd60a3d0380a4c4c7d.gif" alt="KCSC image">로 결정할 수 있다(<img src="../../assets/d1396232d525bd9ac92dd3ea42f5fe956c06040af3bf374935180d491680d810.gif" alt="KCSC image">에 대한 정의는 1.5.7.3(4) 참조). 극한한계상태 검증에서 <img src="../../assets/24c394627ba14f9ba7335d19ec1ed49a35ac3b6ddcf01366e0a8325afb09ba94.gif" alt="KCSC image">는 (3)에 따라 결정한다. 그러나 비선형해석 시에는 <img src="../../assets/02a10240e1176314d4cb5282e150b35df6610175d02c5775bdd629e020c312af.gif" alt="KCSC image">로 가정하여야 한다.

(2) 영구적인 비부착 긴장재의 프리스트레스트 부재의 경우, PS강재의 응력 증가량을 계산할 때에는 일반적으로 부재 전체의 변형을 고려하는 것이 필요하다. 상세한 계산을 하지 않는 경우라면, 유효 프리스트레스로부터 극한한계상태까지의 응력의 증가는 5%로 가정할 수 있다.

(3) 전체 구조계의 변형 상태를 이용하여 응력 증가량을 계산할 경우에는 평균적인 재료성질 값을 사용하여야 한다.응력 증가량의 설계값은 <img src="../../assets/c8de557ab7a05891411cf33adc10e12b0bb90f4998c8215114e5304803f3d13d.gif" alt="KCSC image">로 계산하는데 이때 부분안전계수 <img src="../../assets/cb1ec6ded7336a567539a16603640a57c36b9f44f8e81fc6f7421bf1839ab905.gif" alt="KCSC image">는 다음과 같은 상한값과 하한값을 쓸 수 있다.

<img src="../../assets/77369928528d98ed60a083459d2cf4735413e6551186fc90d6d3acc93a48388a.gif" alt="KCSC image">

<img src="../../assets/16c94872920d68206241dfa2b36c928ed0d0d254431124eff723d1681335fa97.gif" alt="KCSC image">

만일 비균열 단면으로 선형해석을 한다면 변형한계를 더 낮게 가정할 수 있고, <img src="../../assets/7a506fd507a79441a357c3e02338fe65b135dc0b5c35666858d9f93b5a5ddfa2.gif" alt="KCSC image"> 및 <img src="../../assets/2e91a973e13c9d6fececa5e926457bd821ec86c62dbd268c2b9c65119fca3980.gif" alt="KCSC image">의 값을 1.0으로 사용할 수 있다.

##### 1.5.7.7 사용한계상태 및 피로한계상태 시에서의 프리스트레스 효과

(1) 사용성 검토에는 프리스트레스의 변화 가능성을 감안하여야 한다. 사용한계상태에서 프리스트레스 힘의 두 가지 기준값은 다음 식으로 계산한다.

<img src="../../assets/bdc612453c9217a40297ebc16f3cdece9d215ad2153afccb9c2af9db13c3e418.gif" alt="KCSC image">                     (1.5-13)

<img src="../../assets/5b27cdc59da50f6ce6cedba78bdce005e444b728ac79c2e9bda8aac7dcd04317.gif" alt="KCSC image">                     (1.5-14)

여기서, <img src="../../assets/b0944b96fe2f40bfa217f912a28e027c36930f373bb0926da9eef19440d404f7.gif" alt="KCSC image">는 상한 계수긴장력이며 <img src="../../assets/38dee8f31ee0bc1d6371c90461709cdba93c7d9410430c4c88cca094fcbd3b60.gif" alt="KCSC image">는 하한 계수긴장력이고, <img src="../../assets/bb597141a4af42e4e2c0a542c31223abcc1374d5721a874220e87ddcd1d6f6be.gif" alt="KCSC image">와 <img src="../../assets/a095357574b1412b4b565fd910bd385406f1dac38c6cf2fbd8e6da8a6759c6cb.gif" alt="KCSC image">은 해당 하중계수이다.

(2) 일반적으로 다음의 <img src="../../assets/bb597141a4af42e4e2c0a542c31223abcc1374d5721a874220e87ddcd1d6f6be.gif" alt="KCSC image">와 <img src="../../assets/a095357574b1412b4b565fd910bd385406f1dac38c6cf2fbd8e6da8a6759c6cb.gif" alt="KCSC image">를 가정할 수 있다.

<img src="../../assets/bb597141a4af42e4e2c0a542c31223abcc1374d5721a874220e87ddcd1d6f6be.gif" alt="KCSC image">=1.05, <img src="../../assets/a095357574b1412b4b565fd910bd385406f1dac38c6cf2fbd8e6da8a6759c6cb.gif" alt="KCSC image">=0.95 : 프리텐션 부재와 비부착 강선

<img src="../../assets/bb597141a4af42e4e2c0a542c31223abcc1374d5721a874220e87ddcd1d6f6be.gif" alt="KCSC image">=1.10, <img src="../../assets/a095357574b1412b4b565fd910bd385406f1dac38c6cf2fbd8e6da8a6759c6cb.gif" alt="KCSC image">=0.90 : 포스트텐션 부재와 부착 강선

사용한계상태에서 비부착 강선의 응력을 직접 측정하는 경우와 같이 강선의 응력을 적절하게 측정하는 경우에는 <img src="../../assets/bb597141a4af42e4e2c0a542c31223abcc1374d5721a874220e87ddcd1d6f6be.gif" alt="KCSC image">와 <img src="../../assets/6f70fcc98cde1e6caa05eb99ce21b5f7f187d87408b7d9ec9aae40fbf2060522.gif" alt="KCSC image">를 1.0으로 할 수 있다.

#### 1.5.8 전단벽

(1) 전단벽은 구조물의 횡방향 안정성에 기여하는 무근 또는 철근콘크리트 벽체이다.

(2) 구조물에서 각각의 전단벽에 의하여 저항하는 횡방향 하중은 작용하중, 구조물의 전단중심에 대한 하중의 편심거리와 다른 구조벽들과의 상호작용을 고려하여 구조물의 전체해석으로부터 구하여야 한다.

(3) 풍하중의 비대칭 효과를 고려하여야 한다.

(4) 축하중과 전단력의 조합 효과를 고려하여야 한다.

## 2. 조사 및 계획

내용 없음.

## 3. 재료

### 3.1 콘크리트

#### 3.1.1 일반사항

(1) 3.1에서 다루는 사항은 기준압축강도가 90MPa 이하인 보통 및 고강도 콘크리트와 경량콘크리트에 대한 규정을 명시한 것이다.

#### 3.1.2 재료특성

##### 3.1.2.1 강도

(1) 콘크리트의 압축강도는 KS F 2403(콘크리트 강도 시험용 공시체 제작 방법)에 따라 제작되고 KS F 2405(콘크리트의 압축강도시험방법)에 따라 결정된 재령 28일에 평가한 원주형 공시체의 압축강도를 기준압축강도 <img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">로 나타낸다.

(2) 설계에 대한 검증과 콘크리트의 다른 성질을 평가하기 위해서 실제 콘크리트의 평균압축강도가 필요할 경우가 있다. 충분한 통계 자료가 없다면 평균압축강도 <img src="../../assets/3fb0b8476f5065ab968011b770901ce36475ed7eae82e132fc4d803a69125a63.gif" alt="KCSC image">은 다음과 같이 평가 할 수 있다.

<img src="../../assets/b447dbfbfc146cd915c1569254b3c43f41aeb6203d384cea410b788e5a31f830.gif" alt="KCSC image">                      (3.1-1)

여기서, <img src="../../assets/0e10047d3e1c7c0f095360b7068c6e13cc45e86413c8fd4efb967385d837932c.gif" alt="KCSC image">는 평균압축강도와 기준압축강도의 차이로 기준압축강도 40MPa 이하의 콘크리트에 대해서는 4MPa, 기준압축강도 60MPa 이상의 콘크리트에 대해서는 6MPa이며, 기준압축강도 40MPa과 60MPa 사이의 콘크리트에 대해서는 두 값에 대한 직선보간으로 결정한다.

(3) 재령 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">일에서 콘크리트의 압축강도는 시멘트 종류, 온도 및 양생조건에 따라 다르다. 표준 양생된 콘크리트의 각 재령에서 평균압축강도 <img src="../../assets/228713e7430ee9f733a0995074438270a976b5a5a429997f667983bcd7d7223e.gif" alt="KCSC image">는 아래 식을 이용하여 평가할 수 있다.

<img src="../../assets/a6914bc307f36f08839b36fb1d190436ca71a49de923832ffa545da680b5c3b6.gif" alt="KCSC image">                     (3.1-2)

여기서 콘크리트 재령에 따라 발현되는 강도 보정 계수는

<img src="../../assets/90025432e31f4f8fdc5b44fb180ea6509e842ce8444e4272ee9a987113791da3.gif" alt="KCSC image">               (3.1-3)

<img src="../../assets/4c4c001de1a9a452244b352d0945415d5ce106fc70a27cb42b0926e3392c5df4.gif" alt="KCSC image">  : 재령 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">일에서 콘크리트 평균압축강도

<img src="../../assets/7cadc607c43f47b6452dc2d59331c2f37ed62175c051213084ce5233aa931efd.gif" alt="KCSC image">: 재령 28일에서 콘크리트 평균압축강도

<img src="../../assets/c4dcb51e46e01d4b56d5b026178db3dc22fd602be4ec63a75e41696f49a28890.gif" alt="KCSC image"> : 콘크리트의 재령(일)

<img src="../../assets/0475c1f93b5e9b2bea59bfe1c7ffb6247412ecd0e2d1a03e3199aad6e9c39e72.gif" alt="KCSC image">: 시멘트 종류와 양생방법에 따른 상수로

  = 0.35 : 1종 시멘트 습윤 양생

  = 0.15 : 1종 시멘트 증기 양생

  = 0.25 : 3종 시멘트 습윤 양생

  = 0.12 : 3종 시멘트 증기 양생

  = 0.40 : 2종 시멘트

(4) 콘크리트의 평균인장강도 <img src="../../assets/ceac140dfd448f358002191d8a49723b2f790875a45bc5e9cbd7b0b003a366fb.gif" alt="KCSC image">은 직접인장강도 시험에 의해 구하는 것을 원칙으로 하지만, 다음에 따라 간접적인 방법으로 구할 수 있다.

① 쪼갬 인장강도의 평균값 <img src="../../assets/e4b6e8c48c403ff647550493c15b90fda4726330852b6caeba5569135fe63b49.gif" alt="KCSC image">으로 인장강도를 결정할 경우, 평균인장강도 <img src="../../assets/ceac140dfd448f358002191d8a49723b2f790875a45bc5e9cbd7b0b003a366fb.gif" alt="KCSC image">은 아래 식에 의해 근사적으로 결정할 수 있다.

<img src="../../assets/602d3afa1d36e258ccc7d501ba673e1ada215842037f15164f4b5cab343c46c7.gif" alt="KCSC image">                       (3.1-4)

② 휨인장강도의 평균값 <img src="../../assets/fc46eb7b41a32ac5a5a8ea2f9266cbd383507510adcbb19be3d7e105372bb4a0.gif" alt="KCSC image">으로 인장강도를 결정할 경우, 평균인장강도 <img src="../../assets/ceac140dfd448f358002191d8a49723b2f790875a45bc5e9cbd7b0b003a366fb.gif" alt="KCSC image">은 아래 식에 의해 근사적으로 결정할 수 있다.

<img src="../../assets/8d3298cc28520cc9d01fc32f5908729bdda9d88c8e74fc2e240da5fcf83a128a.gif" alt="KCSC image">                       (3.1-5)

휨 인장강도는 단면의 높이에 따라 달라지므로, 단면의 높이를 고려하는 것이 필요한 경우에는 보다 정밀한 식을 사용하여야 한다.

③ 콘크리트의 인장시험 결과가 없는 경우, 콘크리트의 평균인장강도는 콘크리트의 평균압축강도로부터 다음 관계식을 이용하여 평가할 수 있다.

<img src="../../assets/b81ef9c3bc4a79fc909ea0911e9fc54f5684390345ecf424a63c1f4de13f57e0.gif" alt="KCSC image">                     (3.1-6)

④ 콘크리트의 기준인장강도는 평균인장강도로부터 다음과 같이 구할 수 있다.

<img src="../../assets/1daab6c24e2aa80a1f5f24f45d87171fb1390e01ce438b683f7072ed07569abf.gif" alt="KCSC image">                       (3.1-7)

⑤ 각 재령에서의 콘크리트 인장강도는 시험에 의해서 구하는 것을 원칙으로 하나, 적절한 시험을 행하기 어려운 경우 다음의 근사식을 사용할 수 있다.

<img src="../../assets/c716c51c3065e0a63a33a1bb3410f4cbef57b1d2b127b40c93a745b01e06ab6f.gif" alt="KCSC image">                  (3.1-8)

여기서, <img src="../../assets/45c70dcb3fd628ca7ae89e8f363f7421988bb98c8a34c11700045ab76fe2f9de.gif" alt="KCSC image"> : 식 (3.1-3)의 값

<img src="../../assets/5477645a99d42ff4d1357de3bd5e1659f529e92f2c687d6c29b6ecb223420906.gif" alt="KCSC image"> : <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">가 28일 미만이면 <img src="../../assets/e1aa0aff4888d7dcf64514f4094bceef42d9a66cfbc98b3b4d7d6be3453c8dd7.gif" alt="KCSC image">

<img src="../../assets/c4dcb51e46e01d4b56d5b026178db3dc22fd602be4ec63a75e41696f49a28890.gif" alt="KCSC image">가 28일 이상이면 <img src="../../assets/4a743222b34d87ffa555c328b3dffe0c5a98aa63dd3e063cbf186d3042435a92.gif" alt="KCSC image">

<img src="../../assets/23e446ea9689222cfd4459d30c6363795cbf7ffc02bd548edfd30dbab08798a4.gif" alt="KCSC image"> : 재령 28일 평균인장강도

(5) 경량 골재의 설계 단위질량은 아래의 표 3.1-1의 밀도에 따라 정할 수 있다. 또한 표에는 설계 목적으로 자중이나 고정하중을 계산하는 데 사용할 수 있는 무근콘크리트와 보통의 철근량을 포함하고 있는 철근콘크리트의 밀도가 주어져 있다.

(6) 철근량이 전체 밀도에서 차지하는 부분은 별도로 계산하여 결정할 수 있다.

(7) 경량콘크리트의 인장강도는 보통콘크리트의 평균인장강도 <img src="../../assets/ceac140dfd448f358002191d8a49723b2f790875a45bc5e9cbd7b0b003a366fb.gif" alt="KCSC image">에 다음 계수를 곱하여 얻을 수 있다.

<img src="../../assets/0757ace8c2df24a61cad3267a486659ece6720121a61fb561b492ba61d5ecc5b.gif" alt="KCSC image">                  (3.1-9)

여기서, <img src="../../assets/3558f5d3a8e0e781346759e5c61401900811f55e7886a55942cc59813b84bb78.gif" alt="KCSC image">는 절대건조 밀도의 상한값이다.

<table>
<caption>
표 3.1-1 골재 밀도와 경량콘크리트의 설계 단위질량
</caption>
<tbody>
<tr>
<td colspan="2">
절대건조 밀도 <img src="../../assets/7681bb3546386e16f0f71c635b0194447b17e5707a494a0276156b23791e2266.gif" alt="KCSC image"> (kg/m3)</td>
<td>
1,001∼
1,200</td>
<td>
1,201∼
1,400</td>
<td>
1,401∼
1,600</td>
<td>
1,601∼
1,800</td>
<td>
1,801∼
2,000</td>
</tr>
<tr>
<td rowspan="2">
단위 질량
(kg/m3)</td>
<td>
무근콘크리트</td>
<td>
1,250</td>
<td>
1,450</td>
<td>
1,650</td>
<td>
1,850</td>
<td>
2,050</td>
</tr>
<tr>
<td>
철근콘크리트</td>
<td>
1,350</td>
<td>
1,550</td>
<td>
1,750</td>
<td>
1,950</td>
<td>
2,150</td>
</tr>
</tbody>
</table>

##### 3.1.2.2 탄성변형

(1) 보통 콘크리트의 탄성계수 <img src="../../assets/6b35add587761624f6d4828d107ac7ee0fc885c536adaa57779dc16edc47ae2b.gif" alt="KCSC image">(<img src="../../assets/f7bfe2778d47d2d92b3e928b7d5daa4347c1f4ed9c86dc0b92e7cec24b7e017e.gif" alt="KCSC image"> 점에서 구한 할선 탄성계수)의 근삿값은 다음 식으로 평가할 수 있다.

<img src="../../assets/393b99daefd4a8fafaa57a18dc04056827d8c7a757217bf3161edaf93ff72797.gif" alt="KCSC image">                (3.1-10)

여기서, <img src="../../assets/dec554de69c097917761965004212a3a12fff4d7e256c1037d42d3aada9fa2c3.gif" alt="KCSC image">는 콘크리트의 단위 질량 <img src="../../assets/02a00209b8a05db5f661123bf6d9e4d557d2f7c7541c33c48a68a5d208afdcd6.gif" alt="KCSC image">이다.

(2) 경량콘크리트의 탄성계수는 보통 콘크리트에 대한 식 (3.1-10)의 <img src="../../assets/6b35add587761624f6d4828d107ac7ee0fc885c536adaa57779dc16edc47ae2b.gif" alt="KCSC image">에 다음 계수를 곱하여 구할 수 있다.

<img src="../../assets/3fb897c616d790e91fe964cbda68770b20ae51eeb10d92e6a1dffcbe88828b73.gif" alt="KCSC image">                     (3.1-11)

여기서, <img src="../../assets/3558f5d3a8e0e781346759e5c61401900811f55e7886a55942cc59813b84bb78.gif" alt="KCSC image">는 절대건조 밀도의 상한값이다.

(3) 포아송 비의 값은 실험에 의하지 않는 경우 일반적으로 비균열 콘크리트에 대해 1/6, 균열 콘크리트에 대해 0을 취할 수 있다.

(4) 정밀한 자료가 없는 경우, 열팽창계수는 <img src="../../assets/941c242b5344341c4f06da17c72ad8f1a5c5c097a1eae600998a3029176a2f6c.gif" alt="KCSC image">로 간주한다.

(5)경량 콘크리트의 열팽창계수는 주로 사용된 골재의 종류에 따라 다른데, 약 <img src="../../assets/a4ab078692a8204b474869d516bd389325038276d2029ba886bdabf04bc86cd7.gif" alt="KCSC image"> 과 <img src="../../assets/64ff8acff50a162509a7400919229a4aeece9f96fa762b41d53fbe6e1cee5eaf.gif" alt="KCSC image"> 사이의 값을 취할 수 있다.

(6) 시간에 따른 탄성계수의 변화는 다음 식으로 구할 수 있다.

<img src="../../assets/8adc5c4846ecfcb7ab6427a924b3a9993a471f988ada67fc31b90f4b0512cbd0.gif" alt="KCSC image">                   (3.1-12)

여기서, <img src="../../assets/f99f0ede13dbedefeb40623e7888acab03ae3b31d2d06ed2905b4f96b83b88ad.gif" alt="KCSC image">는 재령 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">일에서의 값이고, <img src="../../assets/6b35add587761624f6d4828d107ac7ee0fc885c536adaa57779dc16edc47ae2b.gif" alt="KCSC image">는 재령 28일에서 결정되는 값이다. <img src="../../assets/03e93e591c582c0e1f3a92f69503d1f7956c33fcee0eeb92b54bf8e0b41a7ea5.gif" alt="KCSC image">는 식 (3.1-3)을 따른다.

##### 3.1.2.3 크리프

콘크리트 크리프는 다음의 규정에 따라 예측할 수 있다.

(1) 시간 <img src="../../assets/9fb9f316a3ad19e23d885e602af95de99628a42d277a6cdf7bf47e3a9aa25f3b.gif" alt="KCSC image">에서 작용응력 <img src="../../assets/edf54042ff815e57e13846bce26cb699e1c0357559b8537a051e7dd6e0702c47.gif" alt="KCSC image">에 의한 콘크리트의 순간 변형 및 크리프 변형을 함께 고려한 전체 변형률 <img src="../../assets/b20e95cfff83805d42595dbb8763f4dbfd7f961250249e560a7f75b50dc0e92a.gif" alt="KCSC image">는 콘크리트의 압축강도 또는 설계기준압축강도, 부재의 크기, 평균 상대습도, 재하할 때의 재령, 재하기간, 시멘트 종류, 양생온도, 온도변화, 작용응력의 크기 등에 따라 식 (3.1-13)을 사용하여 구할 수 있다.

<img src="../../assets/e5d5272b474dc40bd7cbb9d377351d0e2b1c3d9f6de6d49e856f641a5be016a4.gif" alt="KCSC image">           (3.1-13)

여기서, <img src="../../assets/8337453ec9c603c686d7fe1f228590f62311124e41ed4d226725c8eb5bc8308d.gif" alt="KCSC image">는 초기접선 탄성계수로 식 (3.1-10)에 의하여 구한 할선탄성계수를 이용하여 식 (3.1-14)의 관계식에 의하여 구한다. <img src="../../assets/9fb9f316a3ad19e23d885e602af95de99628a42d277a6cdf7bf47e3a9aa25f3b.gif" alt="KCSC image">시간에서 초기접선 탄성계수 <img src="../../assets/5f143b0259f4645575739183b7b0f1a52f28f8b593a21f7dcb85430ca605c9ed.gif" alt="KCSC image">는 <img src="../../assets/8337453ec9c603c686d7fe1f228590f62311124e41ed4d226725c8eb5bc8308d.gif" alt="KCSC image">와 <img src="../../assets/be01072a5dafb204f8a21964c9ac08d34bc10e2cfad338ce8f3b8461a2d816c6.gif" alt="KCSC image"> 사이에 식 (3.1-15)와 같은 관계가 성립하는 것으로 하여 구하여야 한다.

<img src="../../assets/edbfebee3691c003062586655c18759bd5ea435c3e789850c1f7f0f5b7e1fb2c.gif" alt="KCSC image">                       (3.1-14)

<img src="../../assets/051bd0bcdefd53259c98326871801371067d6ae6f41485e06ee8eed5fd3ed8ae.gif" alt="KCSC image">                   (3.1-15)

여기서, <img src="../../assets/75c3e368cd9333ca61071873bf8f4647c2a6e2b52838ce255fdabda81251012a.gif" alt="KCSC image">는 재령 <img src="../../assets/9fb9f316a3ad19e23d885e602af95de99628a42d277a6cdf7bf47e3a9aa25f3b.gif" alt="KCSC image">일에서의 초기접선 탄성계수이고, <img src="../../assets/8337453ec9c603c686d7fe1f228590f62311124e41ed4d226725c8eb5bc8308d.gif" alt="KCSC image">는 재령 28일에서 초기접선 탄성계수 값이다. <img src="../../assets/1831798b8a2ed7759af8ac2abdae5256d3ddc0c18cc9f48af692c27556429a15.gif" alt="KCSC image">는 식 (3.1-3)을 따른다.

(2) 식 (3.1-13)에서 크리프계수 <img src="../../assets/e79b3d0db4c8742d238f0e2a5c28e01bc7fc492a6716a07cbd1f071203b1ef97.gif" alt="KCSC image">는 양생온도가 20 ℃이고, 하중이 작용하는 동안의 대기온도 20 ℃인 경우를 기준으로 한 것으로서 다음과 같이 구할 수 있다.

<img src="../../assets/e95acc837cdcc2bbb712b7c234c30ee380b40b1545b1956ee865f73bda39c727.gif" alt="KCSC image">                   (3.1-16)

여기서,               <img src="../../assets/8a4799f13277978461e2f08a7cf9bb969d27efd719076ecdbe5b9c202f07f872.gif" alt="KCSC image">                   (3.1-17)

<img src="../../assets/881ecd72a3a3077e9db7eccaab21941d584aa87c7dfdc343297803067200e642.gif" alt="KCSC image">                  (3.1-18)

<img src="../../assets/68742f3f3f5087e47668d95b56be7aaa4e8128a49f67febf8368e5c2e3f857b4.gif" alt="KCSC image">                     (3.1-19)

<img src="../../assets/8ed5d073d484cbda3d03223393d5773280a785bee25008eb4e7fd8be685a4212.gif" alt="KCSC image">                   (3.1-20)

<img src="../../assets/179d710caf00f3f97de329ee2cc258c7ae5876d3fc4cdf9b457105c66a35075c.gif" alt="KCSC image">              (3.1-21)

<img src="../../assets/46f1bf4e44e578d8a4a61ad3aa53fa6793eac08b58cf355135d37c1cadb45cc6.gif" alt="KCSC image">      (3.1-22)

<img src="../../assets/ebc84c157e93a4b71c0f60812754fc9967da399f6bcc56bc07fbe2b5c2819306.gif" alt="KCSC image">개념부재치수(mm)<img src="../../assets/ec4f59534f69db15476ff526334d85cb4d33a4ac44a5db35a933b7823c3faffc.gif" alt="KCSC image">

<img src="../../assets/d063ce64fa4ea27e402575af86653ca4e84fb6cc1d0cd04848819447954e39fd.gif" alt="KCSC image">단면적 <img src="../../assets/783e30a9602214510572cdd6970697e4bf69e06bd4219a928d2e252f047a1ef5.gif" alt="KCSC image">의 둘레 중에서 수분이 외기로 확산되는 둘레길이(mm)

<img src="../../assets/7cadc607c43f47b6452dc2d59331c2f37ed62175c051213084ce5233aa931efd.gif" alt="KCSC image">은 식 (3.1-1)을 따른다.

<img src="../../assets/4f8a6e14c126159f333ede1d26bf2de8588031b79e6a4c1ee4dcc83e7ad1dae4.gif" alt="KCSC image">상대습도(%)

(3) 작용 응력의 크기, 온도 및 시멘트의 종류에 따라 식 (3.1-16)의 크리프계수는 다음과 같이 보정하여야 한다.

① 양생 온도 및 시멘트 종류에 따른 보정계수

양생기간 동안 온도의 변화가 있거나 20 ℃가 아닌 대기에 노출되어 있는 경우에 하중이 재하될 때의 콘크리트 재령 <img src="../../assets/9fb9f316a3ad19e23d885e602af95de99628a42d277a6cdf7bf47e3a9aa25f3b.gif" alt="KCSC image">는 온도와 시멘트 종류를 고려하여 다음과 같이 보정하여야 한다.

<img src="../../assets/0f50c5c2322efb468501b2d5813e9618c6b3aa9aad23a339dae37172f7e030e2.gif" alt="KCSC image">            (3.1-23)

<img src="../../assets/57b4a13eee045a93d0d56068d32f741b42e27f7b3399f4dde3a6ef9dcd1ac838.gif" alt="KCSC image">        (3.1-24)

<img src="../../assets/4af1ec1ca6aef89c26c4ce306a7199c61970ec8bdd1feb8c8a97f528d45779e9.gif" alt="KCSC image">

여기서, <img src="../../assets/a3108dfb5dc0e9dce53fc79a9084b24fcad1a2111faccccb46ea42ac506739c5.gif" alt="KCSC image">는 <img src="../../assets/299a4442e0b9404863c652d907e2d67f5749534315f1359f57510b2e01096e86.gif" alt="KCSC image">일 동안 지속된 온도(℃), <img src="../../assets/299a4442e0b9404863c652d907e2d67f5749534315f1359f57510b2e01096e86.gif" alt="KCSC image">는 일정한 온도가 지속된 기간(일)이고, <img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image">은 일정한 온도를 유지한 단계의 수이다.

② 작용 응력의 크기에 따른 보정계수

작용 응력 <img src="../../assets/edf54042ff815e57e13846bce26cb699e1c0357559b8537a051e7dd6e0702c47.gif" alt="KCSC image">가 <img src="../../assets/f70a36ca0afa83a472f48cf7d084e1a6cf313952d388f93b39aad1c3d2324005.gif" alt="KCSC image">인 경우 식 (3.1-17)의 <img src="../../assets/6ef3ab728980724c521f40930b4134607c0ee651fbf2abf3f6cddc1ca4301943.gif" alt="KCSC image">를 크리프의 비선형성을 고려하여 식 (3.1-25)과 같이 보정한다.

<img src="../../assets/6f34cda8601a83aae04e1ae16b7146f35a092f9a4c67bc0ce6625b5ced17dce8.gif" alt="KCSC image">           (3.1-25)

여기서, <img src="../../assets/91bfcfb889789513165a884e4144ac0b62630b8b265564bdfdd3141670947b8c.gif" alt="KCSC image">는 식 (3.1-2)와 식 (3.1-23)에 의해 구할 수 있다.

③ 온도변화에 따른 보정계수

지속하중이 작용하는 동안 온도가 5 ℃에서 80 ℃까지 변화할 때 크리프계수는 식 (3.1-18)의 <img src="../../assets/b60b5dc31cddce426551ba056447ad9e502f2c13c7794453930d3811a7243ad1.gif" alt="KCSC image">를 식 (3.1-27)로, 그리고 식 (3.1-22)의 <img src="../../assets/21bd89ef89b1f2b2647dc0672440334bdec995bc9593b9cfa1587df2f2ce3835.gif" alt="KCSC image">를 식 (3.1-29)로 보정하여 식 (3.1-26)에 의해 구하여야 한다.

<img src="../../assets/86adfdabde88f85527b06f356fded7866755970ec2f379e514b737d4205b0e24.gif" alt="KCSC image">          (3.1-26)

<img src="../../assets/94c92c713076149456fa29cf46e4cb3c5ecd4fdf51135fb5ffdc564ea7a3d1c8.gif" alt="KCSC image">                (3.1-27)

여기서,            <img src="../../assets/b329ae024d716198b62414b385ad0ebec1471e98f90079efd7c9aa2a587b1ec4.gif" alt="KCSC image">                 (3.1-28)

<img src="../../assets/2048328f22021757a854e47e3d26ae2a06047a93f450f1aea0860111b090938c.gif" alt="KCSC image">              (3.1-29)

##### 3.1.2.4 건조수축

(1) 콘크리트의 건조수축 변형률은 대기의 평균상대습도, 부재의 크기 등을 고려하여 다음 식 (3.1-30)에 따라 구할 수 있다.

<img src="../../assets/671fed4af639a77e86920bdc62150ad19f0abf3d428841b7b75a1970e92abec8.gif" alt="KCSC image">                 (3.1-30)

여기서, <img src="../../assets/e89e12e52ce7901259f84b7ba1b2d81ccc4232204fa9389397c7fe20a2e563b1.gif" alt="KCSC image">와 <img src="../../assets/4eb680e72828af531e83ffb44b534cb4d6a1309ca7e9b8fba62f866e336362c7.gif" alt="KCSC image">는 다음 식 (3.1-31)에서 식 (3.1-34)까지를 이용하여 계산하여야하며, <img src="../../assets/748d3424765ecbd811f03e5ae08d323a228965589a7a1da1884f84a4f0e251ae.gif" alt="KCSC image">는 콘크리트가 대기 중에 노출되었을 때의 재령(일)이다.

<img src="../../assets/18a9d3ba933895c670aba88b08166e288d455377a8e34c5e71fc87fc7dc5fbae.gif" alt="KCSC image">                    (3.1-31)

<img src="../../assets/0464277dd54374fa002c7c771fffb89ad3fffe16e740f47d550a0ecf52179dbe.gif" alt="KCSC image">         (3.1-32)

<img src="../../assets/04ec826315276da07834b0a4501201d69bdeb2e6a75b0d8042f26f8d3ecdb3d9.gif" alt="KCSC image">    (3.1-33)

<img src="../../assets/07e951fb4529e736bdcf6bd4e330c009836f9d5c1b018d13339d8b74c34ebd52.gif" alt="KCSC image">             (3.1-34)

<img src="../../assets/c094f0831a75c3631f9c0aaaedd6541bf08a47273abe3ee87832896313bf4763.gif" alt="KCSC image">

(2) 외기의 온도가 20 ℃가 아닌 경우 <img src="../../assets/5dbd81c2f1d10af79c040d56cd3c9307e4577bd6f20eeb4ffa29e9e1b23fd499.gif" alt="KCSC image"> 및 <img src="../../assets/3f5d8a301c02471f444a879d5f3220b7504cb9a35ccc643f0ccf5f56be84c53b.gif" alt="KCSC image">는 다음 식 (3.1-35)와 식 (3.1-36)에 의해 보정하여야 한다.

<img src="../../assets/6e0ef1375ca572e3a97a6d35e4bd46b47047f6ae472c2d674488c896ea84229f.gif" alt="KCSC image">          (3.1-35)

<img src="../../assets/42c952c323a9036701d50b90711c0e5c03d58a06dec772ef47443a94bf04a4d3.gif" alt="KCSC image">    (3.1-36)

##### 3.1.2.5 응력-변형률 관계

(1) 비선형 해석을 위한 응력-변형률 관계

① 비선형 구조해석을 위해 단기 1축 압축력을 받는 콘크리트의 응력-변형률 곡선은 다음 식으로 표현할 수 있다.(그림 3.1-1)

<img src="../../assets/89c9debc64ff062e0a87bab6ed0fcdb55def652c1903bb91a9a44e0280170818.gif" alt="KCSC image">              (3.1-37)

여기서, <img src="../../assets/ce9dabfe091bb1b1c19f533ecce3f9d8a9c66f3a9636ff82a58af14c5f477235.gif" alt="KCSC image">이고,

<img src="../../assets/758623c1d0d9d548b5f471db81697ea0c08ce7d2170c2f1c39486da0d39a95d0.gif" alt="KCSC image">은 최대 응력에 도달하였을 때의 정점 변형률이며,

<img src="../../assets/b7afcb94121f89370cdf3db531c5191346a7cb6eaf7e0191a8b79eec0d0709ab.gif" alt="KCSC image">은 극한한계변형률을 나타낸다.(표 3.1-2)

② 식 (3.1-37)과 다르게 표현된 응력-변형률 관계가 사용 콘크리트의 거동을 잘 표현한다면, 이를 적용할 수 있다.

<img src="../../assets/0650d866c220ebd41515910454753c6fd0b985f376571b309da9acab5fea40ad.gif" alt="KCSC image">

그림 3.1-1 비선형 해석을 위한 콘크리트의 응력-변형률 곡선

<table>
<caption>
표 3.1-2 비선형 해석을 위한 콘크리트 응력-변형률 곡선의 계수값
</caption>
<tbody>
<tr>
<td>
<img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image"> (MPa)</td>
<td>
18</td>
<td>
21</td>
<td>
24</td>
<td>
27</td>
<td>
30</td>
<td>
35</td>
<td>
40</td>
<td>
50</td>
<td>
60</td>
<td>
70</td>
<td>
80</td>
<td>
90</td>
</tr>
<tr>
<td>
<img src="../../assets/41f5d2d887b905f8b138cbea9b124bd4682451f8ac39f22a31b6213a90132d4d.gif" alt="KCSC image"> (‰)</td>
<td>
1.83</td>
<td>
1.90</td>
<td>
1.97</td>
<td>
2.03</td>
<td>
2.09</td>
<td>
2.18</td>
<td>
2.26</td>
<td>
2.42</td>
<td>
2.57</td>
<td>
2.68</td>
<td>
2.79</td>
<td>
2.80</td>
</tr>
<tr>
<td>
<img src="../../assets/b7afcb94121f89370cdf3db531c5191346a7cb6eaf7e0191a8b79eec0d0709ab.gif" alt="KCSC image"> (‰)</td>
<td colspan="7">
3.3</td>
<td>
3.2</td>
<td>
3.1</td>
<td>
3.0</td>
<td>
2.9</td>
<td>
2.8</td>
</tr>
</tbody>
</table>

(2) 단면 설계를 위한 응력-변형률 관계

① 휨부재의 단면 설계를 위하여 포물선-직선 형상의 응력-변형률 관계를 사용할 수 있다.(그림 3.1-2)

<img src="../../assets/bc2ebb186b226fca6ab19cfe0d2c6beeebc4cbfdbd0e0933927eca2e9fe1c27b.gif" alt="KCSC image"> 구간에서, <img src="../../assets/d572a6366080979b5e0b80727ea8a27731b18965b33c38ef75134e093926bf65.gif" alt="KCSC image">    (3.1-38)

<img src="../../assets/f146a9a7dd6faf21dbd32eca31ce8617dd032c7c1179cf1d70bbdaebcec34344.gif" alt="KCSC image"> 구간에서, <img src="../../assets/c7fb69d59777c2ed61ef6d09a131418e0a7f627d65387da15a48cd23d2405682.gif" alt="KCSC image">           (3.1-39)

여기서, <img src="../../assets/cc9e2ba7e5db56ce2736bd848c113bc9e530c8124980b1b258bbadda0a7ddbe1.gif" alt="KCSC image">는 콘크리트에 대한 재료계수로 1.4.2.3에서 정의된 값이며,

<img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image">은 상승 곡선부의 형상을 나타내는 지수,

<img src="../../assets/d0be8d986fbc6dd93b28637a56d5f73b2c82855b2122c2597e751c6e09fef648.gif" alt="KCSC image">는 최대 응력에 처음 도달할 때의 변형률,

<img src="../../assets/13a2b14ea0d312953d14bf3f43a9bf46428427d125027bbf43045b7db6caae11.gif" alt="KCSC image">는 극한변형률이다.

콘크리트 강도가 40 MPa 이하인 경우, <img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image">, <img src="../../assets/d0be8d986fbc6dd93b28637a56d5f73b2c82855b2122c2597e751c6e09fef648.gif" alt="KCSC image">, <img src="../../assets/13a2b14ea0d312953d14bf3f43a9bf46428427d125027bbf43045b7db6caae11.gif" alt="KCSC image">는 각각 2.0, 0.002, 0.0033으로 한다. 콘크리트 강도가 40 MPa을 초과할 경우에는 매 10 MPa의 강도 증가에 대하여, <img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image">, <img src="../../assets/d0be8d986fbc6dd93b28637a56d5f73b2c82855b2122c2597e751c6e09fef648.gif" alt="KCSC image">의 값을 0.0001씩 증가시키고 <img src="../../assets/13a2b14ea0d312953d14bf3f43a9bf46428427d125027bbf43045b7db6caae11.gif" alt="KCSC image">의 값을 0.0001씩 감소시키며, <img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image">은 식 (3.1-40)에 따라 결정한다.(표 3.1-3)

<img src="../../assets/44561912835d2f866936bcc93990f22692286214bc5099f7491771ea70c8b973.gif" alt="KCSC image">              (3.1-40)

<img src="../../assets/0e5781811c863ed0f7beaf167dbc42f17aeca0afd7ce882fbe3dde00afa2d9e4.gif" alt="KCSC image">              (3.1-41)

<img src="../../assets/7a8546a652e7d57303333a8b5773ef731fc7bb8d9a37fb6af1bec633f2bacd5b.gif" alt="KCSC image">            (3.1-42)

<img src="../../assets/17c8ec794843cc0d1e801818a9af9d29970fed6df2c34430dcef82d224df5bea.gif" alt="KCSC image">

그림 3.1-3 단면설계를 위한 응력-변형률 곡선

<table>
<caption>
표 3.1-3 단면설계를 위한 응력-변형률 곡선의 콘크리트 강도 변화에 따른 계수값
</caption>
<tbody>
<tr>
<td>
<img src="../../assets/51a4f96fa1879defdf2f62444c37dceebb5498484c308f217b89668eacfe9a3b.gif" alt="KCSC image"> (MPa)</td>
<td>
18</td>
<td>
21</td>
<td>
24</td>
<td>
27</td>
<td>
30</td>
<td>
35</td>
<td>
40</td>
<td>
50</td>
<td>
60</td>
<td>
70</td>
<td>
80</td>
<td>
90</td>
</tr>
<tr>
<td>
<img src="../../assets/edc38614f7f4432a3a61eaf48e717373c0ffe61e232d9bd0b4b446632048e0aa.gif" alt="KCSC image"></td>
<td colspan="7">
2.0</td>
<td>
1.92</td>
<td>
1.50</td>
<td>
1.29</td>
<td>
1.22</td>
<td>
1.20</td>
</tr>
<tr>
<td>
<img src="../../assets/7a088d86f25bb4a04566877e703032df760b1a6d1816f1f08531117c418e2d03.gif" alt="KCSC image"> (‰)</td>
<td colspan="7">
2.0</td>
<td>
2.1</td>
<td>
2.2</td>
<td>
2.3</td>
<td>
2.4</td>
<td>
2.5</td>
</tr>
<tr>
<td>
<img src="../../assets/785a7f4701d2023d561cf62a077955cd602f524617ff7da31ec5de15ff37343b.gif" alt="KCSC image"> (‰)</td>
<td colspan="7">
3.3</td>
<td>
3.2</td>
<td>
3.1</td>
<td>
3.0</td>
<td>
2.9</td>
<td>
2.8</td>
</tr>
</tbody>
</table>

(3) 횡방향으로 구속된 콘크리트의 응력-변형률 관계

① 횡방향철근으로 구속된 휨부재는 횡구속 효과를 고려한 응력-변형률 관계를 사용하여 휨강도와 변형 성능을 검증할 수 있다. 이때의 횡구속 철근은 심부콘크리트를 구속할 수 있는 철근상세를 가진 횡방향 철근이어야 한다.

② 별도로 조사된 상세한 자료가 없는 경우, 다음 식으로 콘크리트의 압축강도와 변형률이 증가된 포물선-직선 형상의 응력-변형률 관계를 사용할 수 있다. (그림 3.1-3)

<img src="../../assets/ee955633cf46ba080c787c24999375ecdd4d1ca0ce4c0c47d6e05e29a3032fa7.gif" alt="KCSC image">                    (3.1-43)

<img src="../../assets/5233383a0ccbc4251e5600332096114a822e5d9b0530b0fa717325b033e2a332.gif" alt="KCSC image">                   (3.1-44)

<img src="../../assets/3cb2a334fd018dc8ca03b2ffe0d2907ded85206349fd7ad3ea41e0e8690da297.gif" alt="KCSC image">                   (3.1-45)

여기서, <img src="../../assets/d1b4bcbc2400908f26a0c28615643c464a495fe8cb21ec227b9cba18e3efbb3f.gif" alt="KCSC image">는 극한한계상태에서 구속에 의해서 발생하는 횡방향 유효 압축응력으로 원형후프나 나선철근으로 횡구속된 경우에는 식 (3.1-46a)으로, 사각형띠철근으로 횡구속된 경우에는 식 (3.1-46b)로 구한다.

<img src="../../assets/ec2b0e72bc894aadfb8e1af6393056bcf5cf5b54766ea76a54bc6bc41b749f7c.gif" alt="KCSC image">         (3.1-46a)

<img src="../../assets/cf98772d337b56d12c66b6edeb247a19e1c228b1cc5e69b1621c8e6fbca01d19.gif" alt="KCSC image">        (3.1-46b)

여기서, <img src="../../assets/8a5974a8c64f339a9d8ef2bc272145cbb6d4f27d608aeea36072e88e16ff56d0.gif" alt="KCSC image">은 콘크리트 심부체적에 대한 횡구속 철근의 체적비 : <img src="../../assets/77352d0f72b9f90c38934d4bc0ad18c1509ff50ac3539decff595fb1656bba99.gif" alt="KCSC image">,

<img src="../../assets/ddba7e0925bc10fb0fffbaa6de1e97d5191617e8647a46e5b0acc9ad4b758346.gif" alt="KCSC image">는 횡구속 철근의 설계기준항복강도(MPa),

<img src="../../assets/03cdd80706f4bf3dd82e1082bd240b77967533c3abe5f2ea243f53d127b055df.gif" alt="KCSC image">는 부재의 축방향으로 측정한 횡구속 철근의 간격(<img src="../../assets/8091b8907a173a07090ba8261cbd5b90a63ae97cb4e306c11330b55bfbfdb053.gif" alt="KCSC image">),

<img src="../../assets/3c548583370f943375b5f6ae172eb31a309205dfc0ab316ced1b4be7e99ba20d.gif" alt="KCSC image">는 원형 단면의 횡구속 철근 외측표면을 기준으로 한 콘크리트 심부의 단면 치수(<img src="../../assets/8091b8907a173a07090ba8261cbd5b90a63ae97cb4e306c11330b55bfbfdb053.gif" alt="KCSC image">),

<img src="../../assets/106f63992b717e15f0517ac6b540b88d73f2a1415c80cc45738ccce9cc79ec5d.gif" alt="KCSC image">는 원형 단면의 횡구속 철근 한 개의 단면적(<img src="../../assets/f5a01ef9aae4e5baf348bbd6e6882f819433a4edfe8ff4df02e1f4b48d6784d3.gif" alt="KCSC image">),

<img src="../../assets/54d8963938759d722544ff19492383cd9e6e59a9ec05d7db5b14f9ecb3dc5391.gif" alt="KCSC image">는 긴변 방향과 짧은 변 방향으로 계산한 사각형 횡구속 띠철근의 체적비(<img src="../../assets/6adddefbb37db54ca796334b95cf5c484923439eab05369aaa1df425c4418bfd.gif" alt="KCSC image">과 <img src="../../assets/9a9c54a643cf916c766be1b3c62b56fd6bfd34f4f0b84e213dc66e8c355d7a33.gif" alt="KCSC image">) 중 작은 값 : <img src="../../assets/b201773ad7ebf397ace0cd5f2db23165288a671a733dd1ebe9093b5d44481c73.gif" alt="KCSC image"> , <img src="../../assets/d44bf7b1d77b786dfe85029c37dbba00812ec6426af82fce7d6d3fab61f23c45.gif" alt="KCSC image">

<img src="../../assets/03c6f72c1dad8f5f3708845ab6c5a5625f57c3b2a1457613250e8e320f040fe0.gif" alt="KCSC image">는 긴 변 방향으로 배치된 사각형 횡구속 띠철근의 총 단면적(<img src="../../assets/f5a01ef9aae4e5baf348bbd6e6882f819433a4edfe8ff4df02e1f4b48d6784d3.gif" alt="KCSC image">),

<img src="../../assets/87e78258c3a1412558e6635e3cd4db2c0263699e87f98fff4f2f0f03c609e1ec.gif" alt="KCSC image">는 짧은 변 방향으로 배치된 사각형 횡구속 띠철근의 총 단면적(<img src="../../assets/f5a01ef9aae4e5baf348bbd6e6882f819433a4edfe8ff4df02e1f4b48d6784d3.gif" alt="KCSC image">),

<img src="../../assets/8149902d2add0786fd459a971246f23f4744080b6d7dd3176a8de66dda209921.gif" alt="KCSC image">는 사각형 횡구속 띠철근 외측표면을 기준으로 한 콘크리트 심부의 단면 치수 중에서 작은 값(<img src="../../assets/8091b8907a173a07090ba8261cbd5b90a63ae97cb4e306c11330b55bfbfdb053.gif" alt="KCSC image">),

<img src="../../assets/8075dcc2d88e584e1b06791fe7fb6ddfbf2065efeb80a144c376fe0928aa5cf4.gif" alt="KCSC image">는 사각형 횡구속 띠철근 외측표면을 기준으로 한 콘크리트 심부의 단면 치수 중에서 큰 값(<img src="../../assets/8091b8907a173a07090ba8261cbd5b90a63ae97cb4e306c11330b55bfbfdb053.gif" alt="KCSC image">),

<img src="../../assets/f80b1823f1441acb7ef3c0582cb544a9b77533a4f05bad120926e467a1e815cf.gif" alt="KCSC image">는 후프띠철근의 모서리나 보강띠철근의 갈고리로 구속된 축방향 철근 사이의 중심 간격(<img src="../../assets/8091b8907a173a07090ba8261cbd5b90a63ae97cb4e306c11330b55bfbfdb053.gif" alt="KCSC image">)으로, 식 (3.1-46b)에는 단면 둘레의 변을 따라 존재하는 모든 <img src="../../assets/d530cea18b26f14e30994c968bb858bab5e777d6107be57514d962e1d58f1e06.gif" alt="KCSC image">를 계산에 포함한다(그림 3.1-4 참조).

<img src="../../assets/f12e6a53cb90356b20e63b0209891ac0a09e23360f00dedf636d4d537989e7e2.gif" alt="KCSC image">

그림 3.1-4 구속된 콘크리트의 응력-변형률 관계와 횡구속된 압축부재

##### 3.1.2.6 설계압축강도 및 설계인장강도

(1) 설계압축강도

콘크리트의 설계압축강도는 다음 식과 같이 기준압축강도에 재료계수와 유효계수를 곱하여 구한다.

<img src="../../assets/9443271f283b1884f0e84f1af90a3664bfea2dae40b0a14c09d759feb57428b3.gif" alt="KCSC image">                      (3.1-47)

여기서, <img src="../../assets/9f6555dc0fb32c46f21bb42882abe8005e4b5d7aabcc4bc539e54d2ac01b2834.gif" alt="KCSC image">는 설계압축강도이고, <img src="../../assets/cc9e2ba7e5db56ce2736bd848c113bc9e530c8124980b1b258bbadda0a7ddbe1.gif" alt="KCSC image">는 표 1.4-1에 주어진 콘크리트의 재료계수이며. <img src="../../assets/0ae6f346ad0af1c500e39a96d8ed4f899fc139fc0c74f7ac25f7b52a3c545033.gif" alt="KCSC image"> 는 유효계수로 0.85다.

(2) 설계인장강도

콘크리트의 휨인장강도를 포함한 설계인장강도는 다음 식과 같이 기준인장강도에 재료계수를 곱하여 구한다.

<img src="../../assets/703ee195241d9dc659c57ff4158bea64d8eea3ff71ffc24416d9ed08d004863e.gif" alt="KCSC image">                     (3.1-48)

여기서, <img src="../../assets/37d4bd75d051b94d805a9b024bfccd9462d28190187218aa2d0515efc4fd77d1.gif" alt="KCSC image">는 설계인장강도이고, <img src="../../assets/cc9e2ba7e5db56ce2736bd848c113bc9e530c8124980b1b258bbadda0a7ddbe1.gif" alt="KCSC image">는 표 1.4-1에 주어진 콘크리트의 재료계수이며, <img src="../../assets/01eb406f31493f2464d8a78dd729be5fc41404283e9222118ff34b8b7763bb4e.gif" alt="KCSC image">는 인장강도 유효계수로 콘크리트 압축대의 쪼갬인장강도를 산정할 때 유효계수 값은 0.85를 취하고, 그 외의 경우 유효계수는 모두 1.0을 적용한다.

##### 3.1.2.7 증기양생한 콘크리트 재료

(1) 강도

① 콘크리트 혹은 콘크리트 부재를 증기 양생하는 경우 28일 이전 <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">일의 콘크리트 압축강도 <img src="../../assets/228713e7430ee9f733a0995074438270a976b5a5a429997f667983bcd7d7223e.gif" alt="KCSC image">는 식 (3.1-2)에 온도에 따라 조정한 콘크리트 재령 <img src="../../assets/d3ca63d8eb3a5d7c29ec2a5dc04dde072ad4bcc895b5886e5bda5adeaf778ee0.gif" alt="KCSC image">를 대입하여 구할 수 있다.(식 (3.1-24) 참조) 이때 계수 <img src="../../assets/a33b95a7714806319432c61e7c78c776657f35cfd0f3ca2a7ad5b000f8371d5e.gif" alt="KCSC image">는 1.0 이하이다. 또한, 증기양생의 효과는 식 (3.1-49)를 사용할 수 있다.

<img src="../../assets/69d18860ad099552a2965563360e0ca1381085c381031d47e560b4f47473b33c.gif" alt="KCSC image">     (3.1-49)

여기서, <img src="../../assets/a83d9f518a4537256bd3ca6fce1b9193d79e050a99fed386d68850dddf2d30f1.gif" alt="KCSC image">는 증기양생 후 평균압축강도로 부재와 동일한 증기양생을 수행한 시험체에 대하여 시간 <img src="../../assets/5c640d618102e68ac4f3bc8374989eb738483dae6c3d632b6c0ab41b2d41a1e7.gif" alt="KCSC image"> <img src="../../assets/52d6acf37a11d0c1a6b2372b9dc2a6c1e09ade5a3888da93c48332bf14a0c1ad.gif" alt="KCSC image">에서 시험에 의하여 측정한 값이다.

(2) 크리프와 건조수축

① 콘크리트 부재를 증기 양생한 경우, 크리프 변형은 식 (3.1-23)에 따라 시간함수를 사용하여 구할 수 있다.

② 크리프 변형을 구하기 위하여 식(3.1-20)의 재하시의 콘크리트 재령 <img src="../../assets/2169af25cdd2d427f3e6bab49e290c438f6edf22cca7e36aa1b0abb93bf5c17d.gif" alt="KCSC image">(일)은 식 (3.1-23)과 식 (3.1-24)에서 얻어진 등가 콘크리트 재령으로 바꾸어야 한다.

③ 증기 양생한 콘크리트 요소에서는 다음을 가정한다.

가. 증기양생 동안에는 건조수축 변형은 크지 않다.

나. 자기 수축 변형은 0이다.

### 3.2 철근

#### 3.2.1 일반사항

(1) 이 설계기준의 보강용 강재에 관련된 규정들은 KS D 3504(철근콘크리트용 봉강), KS D 3552(철선)과 KS D 7017(용접철망)에 적합한 강재를 사용할 경우에 적용된다. 이 규정들은 특수 도막 처리된 보강용 강재인 경우에는 적용되지 않는다.

(2) 철근 성질에 대한 요구 조건들은 경화된 콘크리트 내부에 배치되어 보강재로써의 기능을 확보하기 위한 것이다. 현장 가공에 의하여 철근의 특성이 영향을 받는 경우, 가공 이후의 특성에 대한 검증이 이루어져야 한다.

(3) 한국산업표준에 적합하지 않은 철근을 사용하는 경우 그 역학적 성질은 이 설계기준의 요구 조건에 의해 검증되어야 한다.

#### 3.2.2 재료특성

(1) 이 코드의 특성값은 현장에서 철근을 구부리거나 용접할 경우 온도범위가 한국산업표준에서 허용하는 범위 내에 있을 때 적용된다.

(2) 이 설계기준에 있는 설계 및 상세 규정은 설계기준항복강도 <img src="../../assets/33d5bf8b20c97dbb7ecf7670bfc6d039106871c7a4822bbf7a1707b35e8b0ac7.gif" alt="KCSC image"> 이하의 철근에만 유효하다. 단, 내진설계에 적용하는 경우 8장의 내용에 따르도록 한다.

(3) 철근의 기준항복강도 <img src="../../assets/1267fee7aedde30997a0c9a52e747743230ba64fdee6ec56352921d420085c67.gif" alt="KCSC image">(또는 <img src="../../assets/de58c9f800435d48161ba891f01b8263bde41c36923d9dd1782d6d5d7f02e4fe.gif" alt="KCSC image">: 0.2% 오프셋 항복강도)와 인장강도 <img src="../../assets/335342106083534b047abadd19139ba090373598071b9507dd61bcd60b76ab10.gif" alt="KCSC image">는 각각 항복하중의 기준값과 직접 1축 인장의 최대하중을 공칭단면적으로 나눈 값으로 정의한다. 실제 시험을 통하여 얻어지는 항복 응력은 기준항복강도의 1.3배를 초과하지 않아야 한다. 보통 철근의 응력-변형률 관계는  그림 3.2-1과 같다.

(4) 용접

① 모든 용접은 KS B 0816, KS B 0892의 규격에 따라 수행하여야 하며, 그 용접성은 KS B 0804 를 따라야 한다.

② 용접철망의 정착 길이 내의 용접 연결부의 강도는 충분하여야 한다.

③ 용접철망의 용접 연결부에 있어서 각 연결부가 규정된 기준항복강도와 공칭 단면적을 곱한 값의 30% 이상의 전단력을 견딘다면 그 강도가 적절한 것으로 가정할 수 있다. 철망의 두 강선의 지름이 다른 경우 이 힘은 더 굵은 강선의 단면적에 기초하여 구한다.

(5) 피로강도가 요구되는 경우 KS B 0802에 따라 검증되어야 한다.

<img src="../../assets/f800f0bf7b5a4e7d491845f26a273ca01c3bd613dd22ecac84114ec0701c7c72.gif" alt="KCSC image">

그림 3.2-1 보통 철근의 응력-변형률 관계

#### 3.2.3 설계 가정

(1) 설계는 철근의 공칭단면적과 3.2.2에 주어진 기준강도로부터 도출된 설계항복강도에 기초하여 수행되어야 한다. 철근의 설계항복강도는 다음과 같이 계산할 수 있다.

<img src="../../assets/e4b0535d0a4c7e1cf2b8e0a235ed7a044f22189288be89ea39a5239c8c8c5e0e.gif" alt="KCSC image">                         (3.2-1)

(2) 부재의 극한한계상태에서 변형을 검토할 필요가 없을 경우 철근의 항복 이후 응력-변형률 관계는 그림 3.2-2에 보인 수평 직선으로 가정하여 설계에 사용할 수 있다. 그러나 극한한계상태에서 변형률을 검토할 필요가 있는 경우에는 그림 3.2-2에 보인 항복점 이 후 변형률 한계 <img src="../../assets/21849c0c0b89ba681d3f79dfe4fe6e6f924bc73002b665064e66ef0bec07cbd8.gif" alt="KCSC image">까지 기울기를 갖는 응력-변형률 곡선을 사용해야 한다.

(3) 철근의 평균 단위 질량은 7,850kg/m3으로 간주할 수 있다.

(4) 철근의 평균 탄성계수의 값 <img src="../../assets/9d4314b49ab0287abc4e13728b494d6502abbf3cc44181ab2275af2d2ae57cd4.gif" alt="KCSC image">는 200GPa(kN/mm2)로 가정할 수 있다.

(5) 철근의 열팽창계수는 12×10-6/℃로 가정할 수 있다. 이 값과 콘크리트 열팽창계수 값과의 차이는 일반적으로 무시해도 좋다.

<img src="../../assets/b1582f4895b619e6e8569c2473954f396976a60cc6ca262d6582b5b29c883d02.gif" alt="KCSC image">

그림 3.2-2 철근의 설계 응력-변형률 관계

### 3.3 프리스트레싱 강재

#### 3.3.1 일반 사항

(1) 이 절은 콘크리트 구조물에서 프리스트레싱 긴장재로 사용되는 강선, 강봉 및 스트랜드에 적용된다.

(2) 프리스트레싱 강재는 그 성능을 저하시킬 수 있는 결함이 없어야 한다.

(3) 프리스트레싱 강재는 KS D 7002(PC 강선 및 PC강연선) 및 KS D 3505(PC 강봉) 혹은 동종의 강재에 적용되는 KS에 규정된 품질시험에 준한 시험을 행하여 품질을 조사, 확인하고 인장강도, 기준항복강도 등을 정하여야 한다. 특히 고강도의 프리스트레싱 강재를 사용하는 경우에는 지연 파괴의 검토 등 설계와 시공 상의 주의사항에 대해 별도의 검토가 필요하다.

(4) 프리스트레싱 긴장재의 성질에 대한 요구조건은 긴장재가 부재 내에서 최종적인 위치에 배치되는 재료인 경우에 대한 것이다. 프리스트레싱 강의 생산방법, 시험 및 인증의 적합성이 관련 KS 규격을 따르는 경우 그 긴장재는 이 설계기준의 요구조건을 만족하는 것으로 가정할 수 있다.

(5) 이 설계기준을 따르는 프리스트레싱 강재는 인장강도, 기준항복강도, 최대하중에서의 신장량으로 규정될 수 있으며, 그 값은 각각 <img src="../../assets/413025d337e5d8b6a7364ad8c87d785388903e477da2d5e8a797d5ca4c7d0a1e.gif" alt="KCSC image">, <img src="../../assets/fb7fe3da797b8e2b7826de42b10ae6d2043fd1abacb0a6dd350d5657fba72fe9.gif" alt="KCSC image"> 및 <img src="../../assets/40a9e1ec9d808e18ca31b05e11d8c75c3d55eadd473180f2c0d42ab51b327a65.gif" alt="KCSC image">로 나타낸다. 항복점이 뚜렷하지 않은 경우 0.2% 오프셋 항복강도를 항복강도로 쓸 수 있다(<img src="../../assets/fb7fe3da797b8e2b7826de42b10ae6d2043fd1abacb0a6dd350d5657fba72fe9.gif" alt="KCSC image">=<img src="../../assets/0b55ca5b0865b542442a77273cb5264a183acd2cf779548c597d0dbd0aa6d47f.gif" alt="KCSC image">).

(6) <img src="../../assets/413025d337e5d8b6a7364ad8c87d785388903e477da2d5e8a797d5ca4c7d0a1e.gif" alt="KCSC image"> 및 <img src="../../assets/fb7fe3da797b8e2b7826de42b10ae6d2043fd1abacb0a6dd350d5657fba72fe9.gif" alt="KCSC image">는 각각 구조물에 쓰일 때 요구되는 프리스트레싱 강재의 성질에 기초한 기준인장강도 및 기준항복강도 값으로서 이들 두 값 사이에는 직접적인 관계는 없다.

(7) 각 제품은 3.3.2(2)의 구분 체계에 따라 명확히 구분할 수 있어야 한다.

(8) 프리스트레싱 강재는 릴랙세이션에 관한 성질에 따라, 또는 관련 KS 규격에 따라 구분되어야 한다.

(9) 모든 제품의 배송은 3.3.2(2)의 ①~④에 따라 제품의 구분에 필요한 정보가 전부 포함된 증명서를 포함하여야 하며, 필요한 경우 추가적인 정보도 함께 포함되어야 한다.

(10) 강선 및 강봉에 용접부가 있어서는 안 된다. 스트랜드의 개별 강선은 냉간 인발 이전에 만들어진 엇갈림(staggered) 용접부만을 포함할 수 있다.

(11) 코일 형태의 긴장재는 일정 길이를 풀어 놓은 후에 강선 또는 강연선의 최대 굽힘 높이(bow height)가 관련 KS 규격에 적합하여야 한다.

#### 3.3.2 재료특성

(1) 프리스트레싱 강재의 성질은 KS D 3505, KS D 3552 및 KS D 7002 등에 주어져 있다.

(2) 프리스트레싱 강재(강성, 강연선 및 강봉)는 다음 항에 따라 나뉜다.

① 등급(Grade), 기준항복강도(<img src="../../assets/fb7fe3da797b8e2b7826de42b10ae6d2043fd1abacb0a6dd350d5657fba72fe9.gif" alt="KCSC image"> 또는 <img src="../../assets/0b55ca5b0865b542442a77273cb5264a183acd2cf779548c597d0dbd0aa6d47f.gif" alt="KCSC image">), 기준인장강도값의 기준항복강도값에 대한 비(<img src="../../assets/c95e1fa883786312aa2039cd8137aee7659f0b71c85ebea1bde66637efc5bb0f.gif" alt="KCSC image">) 및 최대하중에 대한 신장량(<img src="../../assets/40a9e1ec9d808e18ca31b05e11d8c75c3d55eadd473180f2c0d42ab51b327a65.gif" alt="KCSC image">)을 말한다.

② 구분(Class), 릴랙세이션 거동에 따라 구분된다.

➂ 크기(치수)

④ 표면 특성

(3) 프리스트레싱 강재의 실제 무게는 공칭 무게와 비교하여 KS에 규정된 한계 이상 차이가 나지 않아야 한다.

(4) 강도 - 기준항복강도(<img src="../../assets/fb7fe3da797b8e2b7826de42b10ae6d2043fd1abacb0a6dd350d5657fba72fe9.gif" alt="KCSC image">) 및 기준인장강도(<img src="../../assets/413025d337e5d8b6a7364ad8c87d785388903e477da2d5e8a797d5ca4c7d0a1e.gif" alt="KCSC image">)의 값은 축방향 인장 하중을 가할 때 각각 0.2% 영구연신율이 일어나는 하중과 인장파단이 일어나는 최대하중의 값을 공칭 단면적으로 나눈 값으로 정의된다.

(5) 연성 - 프리스트레싱 강재는 KS D 3505, KS D 3552 및 KS D 7002 등의 규격에 따라 적절한 연성을 가져야 한다.

(6)피로 - 프리스트레싱 강재는 적절한 피로강도를 가져야 하며, 긴장재의 피로응력범위는 관련 KS 규격의 규정에 따라야 한다. 프리스트레싱 강재의 피로설계 요구조건은 4.1.3을 참고하여야 한다.

(7) 릴랙세이션

① 종류 - 이 설계기준에는 3 가지 종류의 릴랙세이션이 정의되어 있다.

가. Class 1: 강선 또는 강연선 - 보통 릴랙세이션 긴장재

나. Class 2: 강선 또는 강연선 - 저 릴랙세이션 긴장재

다. Class 3: 열연(hot-rolled) 강봉

② 프리스트레싱 강재의 릴랙세이션에 의한 손실의 설계 계산은 평균기온 20 ℃에서 긴장한 이후 1,000시간이 경과하였을 때의 릴랙세이션 손실인 <img src="../../assets/6f00f71f5e24c6fafcacfa64f23f6a996ad424f2916e42cbf5d06a943f914af8.gif" alt="KCSC image">(%) 값에 기초하여야 한다. 여기서, <img src="../../assets/6f00f71f5e24c6fafcacfa64f23f6a996ad424f2916e42cbf5d06a943f914af8.gif" alt="KCSC image">값은 초기 응력에 대하여 백분율로 표시되며, 초기응력을 <img src="../../assets/9fa1f39590498550b68c0478d5c92f3e1003af718d00fea83aa5a71ffe04facb.gif" alt="KCSC image">와 같게 놓고 얻는다. <img src="../../assets/8fd664eb5527dca0659a14aa5500e1ca122bf710ddf59a806a9519b9abdabd14.gif" alt="KCSC image">는 프리스트레싱 강재 시편의 인장강도이다. 설계 계산을 할 때는 기준인장강도(<img src="../../assets/413025d337e5d8b6a7364ad8c87d785388903e477da2d5e8a797d5ca4c7d0a1e.gif" alt="KCSC image">)를 사용하여야 한다.

③ <img src="../../assets/6f00f71f5e24c6fafcacfa64f23f6a996ad424f2916e42cbf5d06a943f914af8.gif" alt="KCSC image"> 값은 생산자가 제공한 시험 증명서로부터 구하나, 그렇지 않으면 Class 1에 대하여 8%, Class 2에 대하여 2.5% 및 Class 3에 대하여 4%로 가정할 수 있다.

④ 릴랙세이션 손실은 초기 프리스트레싱 응력에 대한 프리스트레싱 응력 변화비율로 정의된다. 릴렉세이션 손실은 다음 식으로 계산할 수 있다. 식 (3.3-1) 및 식 (3.3-2)는 보통 릴랙세이션 긴장재와 저 릴랙세이션 긴장재에 각각 적용되며, 식 (3.3-3)은 열연강봉에 적용된다.

Class 1:<img src="../../assets/4ad720d91590f55be3bc4be4fb721f6f1d4c0589232ca55cf67b8ab3bac774f4.gif" alt="KCSC image">(%)    (3.3-1)

Class 2:<img src="../../assets/d672de4ca7fd24be8d6717ae521dab1578d42f6b3ac7eb5befafb15448dfb77d.gif" alt="KCSC image">(%)    (3.3-2)

Class 3:<img src="../../assets/0ed168e76dfee36fff07f2942ee1e55e64575aa7906523d168ef9bc503e3a850.gif" alt="KCSC image">(%)    (3.3-3)

여기서, <img src="../../assets/ffc3ff01663f7bfb81b2c70bd158a9e11c1b494d096c3b95dd3e941fec11e66d.gif" alt="KCSC image"> = 릴랙세이션에 의한 프리스트레스의 변화량

<img src="../../assets/cac15d2655a1be62769e5395b29a6fdeba089cbf693a6ca9494b32f6ce98094a.gif" alt="KCSC image"> = 초기 프리스트레스트 응력(1.5.7.3(1) 참조)

여기서 프리텐셔닝 부재의 경우 정착장치의 활동에 의한 손실을 초기 프리스트레싱 응력에서 빼도 좋다.(1.5.7.4(1)① 긴장작업 시의 손실 참조)

<img src="../../assets/c4dcb51e46e01d4b56d5b026178db3dc22fd602be4ec63a75e41696f49a28890.gif" alt="KCSC image"> = 긴장 이후 경과 시간(시간)

<img src="../../assets/5f7e4eb1dc0f0768ddaaef89cc11a2755f405fbe6e5847ee7bb248e170e1488a.gif" alt="KCSC image">, 여기서 <img src="../../assets/e0c89212a2bc1fdec8394b3cd311008264629cf29b7d4da79e7f15ecb5d7642c.gif" alt="KCSC image">는 프리스트레싱 강재의 기준인장강도.

<img src="../../assets/61107d8a9d9c10a7687f80bbe732d305cd475a350743c7742256fe8ea4c94b99.gif" alt="KCSC image"> = 평균기온 20℃,에서 긴장 이후 1,000시간이 경과하였을 때의 릴랙세이션 손실(%)

⑤ 릴랙세이션 손실의 장기(최종)값은 <img src="../../assets/552e4d4a15f34af6abbceb76bc12977cd56c892c11efd5d628f56705e157f491.gif" alt="KCSC image">시간(약 57년)에 대하여 산정하여도 좋다.

⑥ 릴랙세이션 손실은 강재의 온도에 매우 민감하다. 열처리를 하는 경우에는 해당 규정을 적용하여야 하며, 그렇지 않은 경우 강재의 온도가 30 ℃를 넘을 것으로 예상되면 시험에 의한 특별 검증이 수행되어야 한다.

#### 3.3.3 설계 가정

(1) 구조해석은 프리스트레싱 강재의 공칭단면적 및 <img src="../../assets/fb7fe3da797b8e2b7826de42b10ae6d2043fd1abacb0a6dd350d5657fba72fe9.gif" alt="KCSC image">, <img src="../../assets/413025d337e5d8b6a7364ad8c87d785388903e477da2d5e8a797d5ca4c7d0a1e.gif" alt="KCSC image"> 및 <img src="../../assets/40a9e1ec9d808e18ca31b05e11d8c75c3d55eadd473180f2c0d42ab51b327a65.gif" alt="KCSC image">의 값에 기초하여 수행하여야 한다.

(2) 강선 및 강봉에 대한 탄성계수의 설계값, <img src="../../assets/8b5cc1306e26247a5a26b95e71ed35451384a18bdae50eb5a44c489f193d41f4.gif" alt="KCSC image">은 200 GPa로 가정하여도 좋다. 실제값은 제작과정에 따라 195에서 210 GPa의 범위에 있을 수 있다.

(3) 스트랜드에 대하여 탄성계수의 설계값 <img src="../../assets/8b5cc1306e26247a5a26b95e71ed35451384a18bdae50eb5a44c489f193d41f4.gif" alt="KCSC image">를 200 GPa로 가정하여도 좋다. 실제값은 제작과정에 따라 185에서 205 GPa의 범위에 있을 수 있다.

(4) 설계 목적으로 사용되는 평균 밀도는 다음과 같이 가정하여도 좋다.

① 강선 및 강연선에 대하여,7,850kg/<img src="../../assets/9d32606fe3315bb9cff6a830d22cd2849eb54f7a43cc46ceb4eca3e90ccaeed9.gif" alt="KCSC image">

② 강봉에 대하여, 7,850kg/<img src="../../assets/9d32606fe3315bb9cff6a830d22cd2849eb54f7a43cc46ceb4eca3e90ccaeed9.gif" alt="KCSC image">

(5) 설계 목적으로 사용되는 열팽창계수는 12×10-6/℃로 가정하여도 좋다. 이 값과 콘크리트 열팽창계수의 차이는 일반적으로 무시하여도 좋다.

(6) 위에 주어진 값들은 완성된 구조물 내에서 프리스트레싱 강재의 온도 범위가 <img src="../../assets/e04fea3a8bba9a5cc5436933ec696bee5596befd66f1a65e6553e381f71a4ce5.gif" alt="KCSC image">40 ℃와 +100 ℃ 사이에 있으면 유효한 것으로 가정해도 좋다.

(7) 강재 응력에 대한 설계값은 이상화된 응력-변형률 곡선을 프리스트레싱 강재에 대한 재료계수 <img src="../../assets/4785a622d5f03c0cd50154b138d87ccfd3b6ad76e896c6870b1dc2d1fb64b1ef.gif" alt="KCSC image">를 곱하여 구한다.(1.4.2.3 참조)

(8) 단면 설계에서 프리스트레싱 긴장재의 응력-변형 관계는 다음 중 하나로 가정하여도 좋다.

① 항복 이후 변형율 한계 <img src="../../assets/7cc8473bfdaca496744699f71d5e8860717b4e7a5b34bad6884a7d2f96f1025b.gif" alt="KCSC image">인 경사 직선 부분으로 가정

② 항복점 이후 변형률 한계가 없는 수평 직선 부분으로 가정

<img src="../../assets/88483dc2a9c6604f2e3390f0982495abc3241d8c0bf7057a94cab4e974440bf7.gif" alt="KCSC image">

그림 3.3-1 프리스트레싱 강재의 설계응력-변형률 관계

## 4. 설계

### 4.1 극한한계상태

#### 4.1.1 휨과 축력

##### 4.1.1.1 일반

(1) 4.1의 규정은 보, 슬래브, 및 기둥과 같이 휨모멘트 또는 휨모멘트와 축력이 동시에 작용하는 부재 중에서 평면 보존 가정이 유효한 응력균일영역의 설계에 적용한다. 평면 보존 가정이 적용되지 않는 교란영역에 해당하는 구간 또는 부재의 설계는 4.1.5의 규정을 따라야 한다.

(2) 철근콘크리트 또는 프리스트레스트 부재의 단면 강도를 산정할 때 평면 보존 가정과 함께다음의 가정을 적용한다.

① 콘크리트에 부착된 철근과 프리스트레싱 긴장재의 변형률은 인장 상태나 압축 상태에서 주변 콘크리트의 변형률과 같다.

② 콘크리트의 인장강도는 무시한다.

③ 콘크리트의 압축응력분포는 3.1.2.5에 규정된 응력-변형률 관계로부터 얻는다.

④ 철근의 응력은 3.2.3(그림 3.2-2)에서 규정한 응력-변형률 관계로 부터 얻는다.

⑤ 프리스트레싱 강재의 응력은 3.2.3(그림 3.2-2)에서 규정한 응력-변형률 관계로부터 얻는다. 프리스트레싱 긴장재의 응력은 긴장재의 초기 변형률을 고려하여 결정한다.

##### 4.1.1.2 휨 및 축력이 작용하는 부재의 극한한계상태 검증

(1) 휨과 축력이 동시에 작용하는 부재에서 중립축이 단면 내에 있을 경우에는 콘크리트 압축 연단의 변형률은  3.1.2.5의 콘크리트 강도에 따라 규정된 한계변형률 <img src="../../assets/13a2b14ea0d312953d14bf3f43a9bf46428427d125027bbf43045b7db6caae11.gif" alt="KCSC image"> 이하로 제한하여야 하며, 철근과 프리스트레스 강재의 극한한계변형률은 3.2와 3.3에서 규정된 설계한계변형률 <img src="../../assets/db3ae3d9797a3b2322d3e5f5a9667df4d7b8237f42e5ad4a422e007f5fdfb4d0.gif" alt="KCSC image"> 이하로 제한하여야 한다.

(2) 휨과 축력이 동시에 작용하는 부재의 가능한 변형률 분포 범위는 아래 그림 4.1-1과 같다. 휨과 축력이 동시에 작용하는 부재에서 압축력이 지배적이어서 중립축이 단면 밖에 놓일 경우에는 압축연단의 한계변형률은 그림 4.1-1에 보인 것과 같이 <img src="../../assets/cdadfdebfcd4393f1bdb96b3f1bf377038654012bbce4818ac7a34c35d72817e.gif" alt="KCSC image">점을 기준으로 회전하여 구한 <img src="../../assets/d0be8d986fbc6dd93b28637a56d5f73b2c82855b2122c2597e751c6e09fef648.gif" alt="KCSC image">에서 <img src="../../assets/13a2b14ea0d312953d14bf3f43a9bf46428427d125027bbf43045b7db6caae11.gif" alt="KCSC image"> 사이 값 이하로 제한하여야 한다.

<img src="../../assets/99a1bea15767646cc83516d0482ebf4d93bd9e7b2ee99e0dea93ce82cef7302f.gif" alt="KCSC image">

그림 4.1-1 극한한계상태의 단면 변형률 분포

(3) 박스형 단면 거더의 압축 플랜지처럼 중심 축압축력이 작용하는 부재 부분 요소는 독립된 압축재로 간주하여 그 극한한계변형률은 3.1.2.5에 규정된 콘크리트 정점변형률 <img src="../../assets/d0be8d986fbc6dd93b28637a56d5f73b2c82855b2122c2597e751c6e09fef648.gif" alt="KCSC image"> 이하로 제한하여야 한다.

(4) 휨 또는 휨 및 축력이 작용하는 철근콘크리트와 프리스트레스트 콘크리트의 부재는 힘의 평형조건과 변형적합조건을 만족시켜야 하며, 4.1.1.1(2)의 가정을 적용하여 강도를 산정하여야 한다.

(5) 축력을 받고 있는 철근이 대칭으로 배근된 부재의 경우에도 축력이 <img src="../../assets/3b417e91e56129df95128f0293f3c153bed257ac19475678742f45f852488d5f.gif" alt="KCSC image">의 최소편심을 가지고 작용하는 것으로 가정하여 계산한 휨모멘트 <img src="../../assets/307044627c968221311bf64a28a109e44f364af0abbdc8feb53b52685f103720.gif" alt="KCSC image"> 보다 큰 휨모멘트가 작용하는 휨압축부재로 설계하여야 한다. 최소편심 <img src="../../assets/3b417e91e56129df95128f0293f3c153bed257ac19475678742f45f852488d5f.gif" alt="KCSC image">는 <img src="../../assets/4942905fbc2c61f80afa329d0cea8387c35fb67f1db04f08497396705a8720b8.gif" alt="KCSC image">로서 20mm 이상의 값으로 결정하여야 한다. 여기서 <img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">는 단면의 깊이이다.

(6) 부재 단면 외부에 설치한 긴장재의 변형률은 정착부나 방향전환부 등 인접하는 두 접촉 지점 내에서 일정하다고 가정한다. 이 변형률은 긴장력 도입 후의 초기 변형률과 접촉구간 내에 발생하는 변형에 따른 증가분을 고려하여 결정하여야 한다.

(7) 프리스트레스트 콘크리트 구조물은 급작스런 취성 파괴를 방지하기 위해 다음의 두 방법 중에서 한 방법을 선택하여 설계하여야 한다.

① 사용하중조합-III에 의해 관찰 가능한 휨균열이 발생할 수 있도록, 긴장재 수를 가상으로 감소시켜서 남아 있는 긴장재가 사용하중조합-III에 의해 발생하는 휨모멘트를 저항할 수 있도록 하는 방법

② 식 (4.1-1)에 의해 산정된 최소철근량을 배치하는 방법이다.

<img src="../../assets/15a982a4be63aec105f06e1743d70939b273e40b4a1f66ae5e8a10b194e22511.gif" alt="KCSC image">                       (4.1-1)

여기서, <img src="../../assets/64cc3c555fd6eb527914ff1b5c9c3f89e02f76c18af52df922a92a0faeef5e1a.gif" alt="KCSC image">= 프리스트레스 영향을 무시한 거더의 균열휨모멘트

<img src="../../assets/58cee0075ae1b8ba5e7365fdbce6728c7fde6363ac5a3d527ea092c6e8b23cbc.gif" alt="KCSC image">= 철근만에 의한 단면 내부팔길이

##### 4.1.1.3 축력과 2축 휨이 작용하는 부재의 휨강도

(1) 휨과 축력이 작용하는 부재의 2축 휨강도는 4.1.1.2의 규정을 적용하여 해석하는 것을 원칙으로 하지만, 아래 (2)와 (3)의 규정을 적용하여도 좋다.

(2) 세장비 비율이 식 (4.1-2)를 모두 만족하고, 상대 편심 <img src="../../assets/de3559ed31d0dec87a6756cb81f192982bd10e4e5d5a4803c5719a1be079d156.gif" alt="KCSC image">와 <img src="../../assets/3ddec0e26c2d141b331026b3ffb2d76a1495d09a2773e37e12b4bd21888d761a.gif" alt="KCSC image">가 식 (4.1-3)을 만족한다면 2축 휨강도의 검토는 생략할 수 있다.

<img src="../../assets/db57ac3c05fc85794fcf48367f6311601a85603ca98acabd4e8990cf472e7197.gif" alt="KCSC image"> 와 <img src="../../assets/01f83f003c66f3ea799432265204fdbc90f6229c78ed76fd08f846d8b6f0d4cc.gif" alt="KCSC image">                    (4.1-2)

<img src="../../assets/a5ceec9e188d0f9bbe352303e9507fd37649e4483e744332c036ad5dc6bd65e0.gif" alt="KCSC image"> 또는 <img src="../../assets/cb7bd624cc306f0e4d5b11a7483ca88e4022c09c323e520a9224866a28dab955.gif" alt="KCSC image">              (4.1-3)

여기서,  <img src="../../assets/0cee7afea24186e552846e6e5e3a13c86a589821928c0d0a141d1b3291c02606.gif" alt="KCSC image"> = 단면의 등가 폭, <img src="../../assets/c302e848262b0c702d68c6b5e52347cb115230889db134f74c3642e66694f8d0.gif" alt="KCSC image">

<img src="../../assets/254513ca3cd5e14ba24896a203732d5741c0c83a988edc33e1978372a2be9711.gif" alt="KCSC image"> = 단면의 등가 깊이, <img src="../../assets/ead04dc90e77a96b3b02aebe1597ac2afb47aa94788cc392a55115314e4e69f1.gif" alt="KCSC image">

<img src="../../assets/c9cb0751ed2dfb280b8c937fd9499d94306fa7092019a0b07538274c740b856e.gif" alt="KCSC image"> = 단면의 <img src="../../assets/bc8707588f3f6cf031d95f8440cf6cbb01630c3ce3f21a4ecb2c9753e6716b4b.gif" alt="KCSC image">축 세장비, <img src="../../assets/ea92062ff98abe9b26f807969b2a85cf10c1d9ee71763bd285191a7eae53d3fe.gif" alt="KCSC image">

<img src="../../assets/baa6eab4c2c21dfc5e758fd1f150ff2b1067dd6d251a511647e495d8b87ec6b7.gif" alt="KCSC image"> = 단면의 <img src="../../assets/3833388965bdc29d9724e3ddd55ed6a69df7f51406feb01c06d276296fcc2d7b.gif" alt="KCSC image">축 세장비, <img src="../../assets/a4685c289a404d73d47900198cc0f90ddf51cebadcc06eac39147db7601e2443.gif" alt="KCSC image">

<img src="../../assets/1282c72a01513f853c2c73b5ac070b5275f199907d71638fc19da28693cb0504.gif" alt="KCSC image"> = 단면의 <img src="../../assets/bc8707588f3f6cf031d95f8440cf6cbb01630c3ce3f21a4ecb2c9753e6716b4b.gif" alt="KCSC image">축 회전반지름

<img src="../../assets/e021b53692ef304357a486ef4fd0d846ffe12f1f82508d4f02f2f19abd00b5fb.gif" alt="KCSC image"> = 단면의 <img src="../../assets/3833388965bdc29d9724e3ddd55ed6a69df7f51406feb01c06d276296fcc2d7b.gif" alt="KCSC image">축 회전반지름

<img src="../../assets/524cd917543201e2c446dd13e96d4d5df5117ee23b08b42f288a132bb8ef6b12.gif" alt="KCSC image"> = <img src="../../assets/ee17940396af6ba3c8fa6022f0cf4d7fd2560cfa73c1e7a28a56f590422f5549.gif" alt="KCSC image">

<img src="../../assets/184c6f8ed3a777fd10e61817f814b34555cb353f5a0c5c921cc5f2dd3ef13282.gif" alt="KCSC image"> = <img src="../../assets/aa70413de80c8400a629c11ab0f26d75210f3b30965037d8cabe8b2123ffc42d.gif" alt="KCSC image">

<img src="../../assets/460c9cdb4295e75c6fbe78ce2c715840a4915f49d8ec117d99a58f9a202b56d8.gif" alt="KCSC image">= 2차 모멘트를 포함하는 <img src="../../assets/bc8707588f3f6cf031d95f8440cf6cbb01630c3ce3f21a4ecb2c9753e6716b4b.gif" alt="KCSC image">축에 대한 계수휨모멘트

<img src="../../assets/f343b9a979fbde726c95454f9cd7e425a8a694e08ad8482e253fb8c60e0451fa.gif" alt="KCSC image">= 2차 모멘트를 포함하는 <img src="../../assets/3833388965bdc29d9724e3ddd55ed6a69df7f51406feb01c06d276296fcc2d7b.gif" alt="KCSC image">축에 대한 계수휨모멘트

<img src="../../assets/5ee803ca2aed2928cb6d591094f4c70a937ac51625f2309b7a318fff3702d400.gif" alt="KCSC image"> = 각 하중조합에서의 계수축력

<img src="../../assets/6ecbf95cd44e410aa009fd28735c7008b71353ac4d97219316952d6b0e404541.gif" alt="KCSC image">

그림 4.1-2 편심의 정의

(3) 휨과 압축력이 작용하는 부재에 대하여 4.1.1.2에 따라 단면해석을 수행하여 2축 휨강도를 검증하는 대신에 다음 식으로 검증할 수 있다.

<img src="../../assets/8957d406d2d39dcc8b39af9e6a5881aa71d636ea07b3de46fabbeb3c7256f6c0.gif" alt="KCSC image">                  (4.1-4)

여기서, <img src="../../assets/460c9cdb4295e75c6fbe78ce2c715840a4915f49d8ec117d99a58f9a202b56d8.gif" alt="KCSC image">, <img src="../../assets/f343b9a979fbde726c95454f9cd7e425a8a694e08ad8482e253fb8c60e0451fa.gif" alt="KCSC image"> : 2차 모멘트를 포함하는 y와 z의 두 주축에 대한 계수휨모멘트
<img src="../../assets/bd4702bac5b01cdc24f31a1bdc9785f8e1132f87e50a9ee7722af536d7ce28e0.gif" alt="KCSC image">, <img src="../../assets/bd847f7266e241510e8f063e433609ac90948dc0ddf2958bad06ec72adaab4d8.gif" alt="KCSC image"> : y와 z의 두 주축에 대한 설계휨강도

<img src="../../assets/5477645a99d42ff4d1357de3bd5e1659f529e92f2c687d6c29b6ecb223420906.gif" alt="KCSC image"> = 단면 형상과 축력비에 따른 지수

  원형 단면과 타원형 단면의 경우, <img src="../../assets/c5983b938cf061dd5abcfcce27296fd34d511f1f630439c082f6771b70bcd2fc.gif" alt="KCSC image">

  직사각형 단면에서, <img src="../../assets/fe1256b0bb8f3c27fc3a2e449789fcd6a0af8172211d234ae1887dd0158ee01d.gif" alt="KCSC image">인 경우, <img src="../../assets/061a71c3670d304b37c16e22ea549368f59e7cfb2ee56ceed0af172ca03cf06b.gif" alt="KCSC image">
   <img src="../../assets/85ec6a6aa66d40c5cbecdf0490e84b1e1eb28320dd033f871e437dd36e489582.gif" alt="KCSC image">인 경우, <img src="../../assets/23cbdb81535551765109cf57acb152ef27aedd0e2d1bc7e24c027a878f09d9b9.gif" alt="KCSC image">
    <img src="../../assets/c0cc97aec1226e97448f1d74b2e973638bafe9c7c10deda0777f15ae447383a7.gif" alt="KCSC image">인 경우, <img src="../../assets/fd9615a2c99a9467b968a5bdcfb6d5a728609a36e1be8450f852a3093f26765e.gif" alt="KCSC image">

  중간 값에 대해서는 선형 보간 한다.
  <img src="../../assets/5ee803ca2aed2928cb6d591094f4c70a937ac51625f2309b7a318fff3702d400.gif" alt="KCSC image"> = 계수하중에 의한 축력
  <img src="../../assets/9b7fbd2fd5d3cf992f9174d10dd01113a87e0d1b24015f0b85e67ca75736515a.gif" alt="KCSC image"> = 단면의 설계중심축압축강도, <img src="../../assets/b87c89a3a2fab13f46f4708d119689ae324881af0aabe81bd0cbd7f5c9562853.gif" alt="KCSC image">

#### 4.1.2 전단

##### 4.1.2.1 일반

(1) 4.1.5에 규정한 스트럿-타이 모델에 따라 설계된 부재를 제외하고는 전단력이 작용하는 부재의 단면은 식 (4.1-5)를 만족하는지를 검증하여야 한다.

<img src="../../assets/8e2e84241ba2a24a3cd51f6c0d02623fee2641144f5f512585db6dca2278c235.gif" alt="KCSC image">                         (4.1-5)

여기서, <img src="../../assets/f3092065ed706d175d870dd1daa98d16e34773a756c1d634fc54f85ebed8c7f1.gif" alt="KCSC image">는 계수하중에 의한 단면 전단력이며, <img src="../../assets/3e62125fb4fe69cca5e70e82ca3d5e72769db6b5d4d16e86fe57a982f60b57d1.gif" alt="KCSC image">는 검증단면의 설계전단강도이다.

(2) 전단보강철근이 없는 부재의 설계전단강도 <img src="../../assets/3e62125fb4fe69cca5e70e82ca3d5e72769db6b5d4d16e86fe57a982f60b57d1.gif" alt="KCSC image">는 4.1.2.2에 규정된 전단보강철근이 없는 부재의 콘크리트 설계전단강도 <img src="../../assets/02abac11862e7552106c8c4775f7f61e017c9866717e2acfb61517f1f608e961.gif" alt="KCSC image"> 값으로 하여야 한다.

<img src="../../assets/b447a1e9398ee189527804e0284b9c6549d875570c71822a9e8fa7541837d37f.gif" alt="KCSC image">                        (4.1-6a)

(3) 전단보강철근이 배치된 부재의 설계전단강도 <img src="../../assets/3e62125fb4fe69cca5e70e82ca3d5e72769db6b5d4d16e86fe57a982f60b57d1.gif" alt="KCSC image">는 4.1.2.3에 규정된 전단보강철근의 항복을 기준으로 정한 설계전단강도 <img src="../../assets/dc2447a7fdeb990db16e0a313db121e9f9943dc43e00cbb772b7b481b7ac0120.gif" alt="KCSC image"> 값으로 하여야 한다. 이때 <img src="../../assets/dc2447a7fdeb990db16e0a313db121e9f9943dc43e00cbb772b7b481b7ac0120.gif" alt="KCSC image">의 값은 콘크리트 스트럿의 압축 파괴를 기준으로 정한 최대설계전단강도 <img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image">를 초과하지 않아야 한다. 즉,

<img src="../../assets/902c17c13c35ddb0ee45df8ad26fc58cc46e75d0363f5d3226d9e82a4890433b.gif" alt="KCSC image">                    (4.1-6b)

(4) 깊이가 변하는 부재의 경사진 상현재와 하현재에 작용하는 힘의 수직 성분과 프리스트레스트 부재의 경사진 긴장력의 수직 성분을 설계전단강도에 추가할 수 있다.

(5) 작용 계수하중에 의한 단면의 전단력 <img src="../../assets/f3092065ed706d175d870dd1daa98d16e34773a756c1d634fc54f85ebed8c7f1.gif" alt="KCSC image">가 콘크리트 설계전단강도 <img src="../../assets/02abac11862e7552106c8c4775f7f61e017c9866717e2acfb61517f1f608e961.gif" alt="KCSC image">보다 작은 구간에는 전단철근량 계산이 불필요하다. 이러한 경우에는 4.6.2에 따른 최소전단철근량을 배치하여야 한다.

(6) 작용 계수하중에 의한 단면의 전단력 <img src="../../assets/f3092065ed706d175d870dd1daa98d16e34773a756c1d634fc54f85ebed8c7f1.gif" alt="KCSC image">가 콘크리트 설계전단강도 <img src="../../assets/02abac11862e7552106c8c4775f7f61e017c9866717e2acfb61517f1f608e961.gif" alt="KCSC image">보다 큰 구간에는 4.1.2.3의 규정에 따라 충분한 전단철근을 배치하여 <img src="../../assets/8e2e84241ba2a24a3cd51f6c0d02623fee2641144f5f512585db6dca2278c235.gif" alt="KCSC image">가 되도록 하여야 한다.

(7) 부재의 어느 구간에서도 작용 전단력 <img src="../../assets/f3092065ed706d175d870dd1daa98d16e34773a756c1d634fc54f85ebed8c7f1.gif" alt="KCSC image">는 설계최대전단강도 <img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image">를 초과하지 않아야 한다.

(8) 등분포하중이 지배적으로 작용하는 부재의 경우, 작용 전단력은 받침부 내면부터 유효깊이 <img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image"> 떨어진 단면에서 취한다. 이때 소요 전단철근은 받침부까지 연장 배치하여야 한다.

(9) 전단에 의해 유발된 인장력은 종방향 인장철근이 저항할 수 있어야 한다.

##### 4.1.2.2 전단보강철근이 없는 부재

(1) 전단철근이 없는 부재의 설계전단강도 <img src="../../assets/02abac11862e7552106c8c4775f7f61e017c9866717e2acfb61517f1f608e961.gif" alt="KCSC image">는 식 (4.1-7)로 산정하여야 하며, 이 값은 식 (4.1-8)로 계산한 최소설계전단강도 <img src="../../assets/35f709054f997d07897490004f0a81517c9fe2482970f786385ea62965120a33.gif" alt="KCSC image"> 보다 작게 취할 필요는 없다.

<img src="../../assets/e463a0ee0f811e6459cd22ae5db0d6f55e4eb5111de87fd4c2263e8e6572c657.gif" alt="KCSC image">             (4.1-7)

<img src="../../assets/274898ac893388bc682dd5ca683a538f2094eab32a480a906390750ee1aad0c3.gif" alt="KCSC image">               (4.1-8)

여기서, <img src="../../assets/7e237ca36b16391d29431e9dc3cd4e6adc480b79a4592de29a87f9905707db01.gif" alt="KCSC image">= 콘크리트 재료계수로 표 1.4-1에 정해진 값

<img src="../../assets/51a4f96fa1879defdf2f62444c37dceebb5498484c308f217b89668eacfe9a3b.gif" alt="KCSC image"> = 콘크리트 기준압축강도 (MPa)

<img src="../../assets/8e4eb5c4ec6d7d8de37fe29d7fa1d89d4fde6161c597df4250b2435794378ebd.gif" alt="KCSC image"> = 콘크리트 인장강도 (MPa)

<img src="../../assets/215f788f7ca0762939b1045fcce8e16dade6cf89010d96ca127dedb47ce10f35.gif" alt="KCSC image"> = <img src="../../assets/c7cbcd00e4f5b6e98f80eafc76fc95f7a68d69044ff70887389530cb16d4ed45.gif" alt="KCSC image">로, 여기서 <img src="../../assets/004f7f41b0d7953f093dff7025bd07aaced3255e0d0ed602ed33a4d32f4cb4b6.gif" alt="KCSC image">는 mm 단위

<img src="../../assets/004f7f41b0d7953f093dff7025bd07aaced3255e0d0ed602ed33a4d32f4cb4b6.gif" alt="KCSC image"> =단면유효깊이 (<img src="../../assets/8091b8907a173a07090ba8261cbd5b90a63ae97cb4e306c11330b55bfbfdb053.gif" alt="KCSC image">)

<img src="../../assets/e48e89ff5a344bff30159395d348357e963ef54f6fd89d5ac1f4acc568fe0d9f.gif" alt="KCSC image"> = 철근비 <img src="../../assets/500fadaa84c5840d13d54d5f3de82219fc02259d9c031c0f1f925a5f2bd88e40.gif" alt="KCSC image">

<img src="../../assets/343fda875b48d06de42c115cad79018b9556b73c9838fd803449ddefb37c656a.gif" alt="KCSC image">= 주인장 철근량 (<img src="../../assets/afce6d908ec8ce0f3dc642cd5f824c886c45171b293c2ba2e7b95d3553805bf3.gif" alt="KCSC image">)

<img src="../../assets/2b65f156eeeebe747e923a3ef68c62d2d1eb2152aa64ec15ec796b0fbaecc1a4.gif" alt="KCSC image">= 단면의 복부폭 (<img src="../../assets/8091b8907a173a07090ba8261cbd5b90a63ae97cb4e306c11330b55bfbfdb053.gif" alt="KCSC image">)

<img src="../../assets/333afaacaccb8119bc6608627f4b14451bb2229e790d9f0e7feb053637315a78.gif" alt="KCSC image">= <img src="../../assets/f641dd06b089d3151446b86aa54ac24514127c46d06d6d9308f6525684a704a7.gif" alt="KCSC image"> (MPa)

<img src="../../assets/5ee803ca2aed2928cb6d591094f4c70a937ac51625f2309b7a318fff3702d400.gif" alt="KCSC image">= 축력(압축일 때 +)

<img src="../../assets/77306f4fd3a9c28dbe82f3224d7597ecfd967d3c465f0695b2a8fe511ff16dc2.gif" alt="KCSC image">= 단면적 (<img src="../../assets/f5a01ef9aae4e5baf348bbd6e6882f819433a4edfe8ff4df02e1f4b48d6784d3.gif" alt="KCSC image">)

(2) 전단철근이 없는 프리스트레스트 부재에서 휨균열이 발생한 구간의 설계전단강도는 식 (4.1-7)을 이용하여 구한다. 그러나 전단설계를 위한 하중배치에서 계수하중에 의한 휨모멘트가 균열모멘트보다 작아서 휨균열이 발생하지 않는 구간의 전단강도는 식 (4.1-9)로 산정하여야 한다.

<img src="../../assets/10440da3f8c6187a4b46888e69d7fb5849e0e4e4f4003b2b87792dcec8692f5a.gif" alt="KCSC image">             (4.1-9)

여기서, <img src="../../assets/0a28a75ba42d32cc2667e13d8b27b501ac9416808a1d4519196c31a89f6f39bd.gif" alt="KCSC image">  = 단면2차모멘트

<img src="../../assets/f30e8f52cc0642cea2d8337f55a928c8758d780860ef6d854c297cf70e641236.gif" alt="KCSC image"> = 도심축 위쪽 단면의 도심축에 대한 단면1차모멘트

<img src="../../assets/529753914c477e3ac57b3b0dbed30454495967dbd4e83a46e960adac6d77a741.gif" alt="KCSC image"> <img src="../../assets/eda1c6ba1d0a53068a03a3ed1bca972f9cd1a752a83e052f609e152d1e47c4b4.gif" alt="KCSC image"> 1.0 : 프리텐션 부재

= 1.0 : 기타 프리스트레스트 부재

<img src="../../assets/c9a1cf5c2ff30500fe0a00844f8832db3e692902f2fdbfd7c73659014b939eec.gif" alt="KCSC image"> = 전달길이의 시작점부터 검토하는 단면까지의 거리

<img src="../../assets/4ad3cb7ec036126f881c2abb88a5eba68c95aa7e04f7f5f5ac946d822330dab4.gif" alt="KCSC image"> = 프리스트레싱 긴장재의 전달길이

<img src="../../assets/a57fce1f648e81f296228f0a35986d1a7ba51c551e8cde6511a6861bba13adf7.gif" alt="KCSC image"> (MPa) : 압축인 경우 +

(3)받침점 내면으로 부터 <img src="../../assets/1ca0fcbc5efcb3c9aff957746c1427b38ea5ee9a4ba667e4ace0b9067fb82683.gif" alt="KCSC image">인 구간 내에 하중이 작용하는 깊은 부재의 설계전단강도를 식 (4.1-10)으로 계산한 값까지 증가시킬 수 있다. 이러한 전단강도의 증가는 하중이 부재의 상면에 작용하고, 종방향 철근이 단부에 완전 정착된 경우에만 유효하며, 식 (4.1-11)로 계산한 <img src="../../assets/7d5dc8ad20407a9a9054ad170534401f400de4262ddb95d3efa6b6d702ea2d08.gif" alt="KCSC image">를 초과할 수 없다.

<img src="../../assets/98c7113386f668f0cc4a1954108815764e3733275fb1965bb5be85c62b6b2309.gif" alt="KCSC image">          (4.1-10)

<img src="../../assets/698db13a4f02d2ea3d8427d13abaa8400ae0aec66296d9596bed33764fb18b65.gif" alt="KCSC image">                  (4.1-11)

여기서 <img src="../../assets/961d5bc8417d7edb3c1ad14805d9ae2bf9ab202eca735d3db5be82d09f26f766.gif" alt="KCSC image">는 다음 식으로 정의된 콘크리트 압축강도 유효계수이다.

<img src="../../assets/b5eb6df95b0838358b0c3746a6e99fc4a9c89aef3ec248304f5ffbf1452107f1.gif" alt="KCSC image">                     (4.1-12)

(4)경량콘크리트로 제작되었으며 전단철근이 없는 부재의 설계전단강도 <img src="../../assets/02abac11862e7552106c8c4775f7f61e017c9866717e2acfb61517f1f608e961.gif" alt="KCSC image">는 식 (4.1-13)으로 산정하여야 하며, 이 값은 식 (4.1-14)로 계산한 최소설계전단강도 <img src="../../assets/35f709054f997d07897490004f0a81517c9fe2482970f786385ea62965120a33.gif" alt="KCSC image">보다 작게 취할 필요가 없다.

<img src="../../assets/85b8ecbbec4508ecfd2458e7a88c93e11040eaa87bd7c3903b50e4633d7e6352.gif" alt="KCSC image">           (4.1-13)

<img src="../../assets/a0eedc4dd8a1347687be77920e29b6e5a8d55039487aaf95acdf2564290ee371.gif" alt="KCSC image">             (4.1-14)

여기서, <img src="../../assets/a9021c6671eed3f9761677ca0b2f53d9316d07e252cde3eef522673812fc89fa.gif" alt="KCSC image">= <img src="../../assets/e1d7058d0f743f34cc3dd048688938917dce203e0b01d78d1166c489f560ad0e.gif" alt="KCSC image">

<img src="../../assets/63a1cb158abab3f6058abb75ee9f3b2d2be5a21e871410ec5c242d630332d36c.gif" alt="KCSC image">= 표 3.1-1에 주어진 절대건조 밀도

이때 주인장철근비 <img src="../../assets/e48e89ff5a344bff30159395d348357e963ef54f6fd89d5ac1f4acc568fe0d9f.gif" alt="KCSC image">는 0.005보다 작게 취할 필요는 없다.

(5)전단철근 뿐만 아니라 휨철근 까지 배치하지 않는 무근콘크리트 부재에서 전단에 대한 극한한계상태를 검증하는데 콘크리트의 인장강도를 고려할 수 있다. 다만, 이러한 경우에는 균열에 의한 취성파괴가 발생하지 않는다는 것이 보장되어야 한다. 무근콘크리트 부재에서 단면이 완전 압축 상태에 있거나 또는 작용 하중에 의한 주응력이 콘크리트의 설계인장강도를 초과하지 않는다면, 극한한계상태에서 균열이 발생하지 않는다고 간주할 수 있다.

##### 4.1.2.3 전단보강철근이 배치된 부재

(1) 전단보강철근이 배치된 부재는 트러스 모델을 기반으로 설계하여야 하며, 복부의 스트럿 경사각은 식 (4.1-15)로 주어진 범위 내에서 선택하여야 한다.

<img src="../../assets/87d3287b9f16d0988edf98bb023742ac2a5254126fddc46927f90173031802f5.gif" alt="KCSC image">                      (4.1-15)

(2) 수직 스터럽이 배치된 부재의 설계전단강도 <img src="../../assets/3e62125fb4fe69cca5e70e82ca3d5e72769db6b5d4d16e86fe57a982f60b57d1.gif" alt="KCSC image">는 식 (4.1-16)으로 산정하여야 하며, 축력이 작용하지 않는 경우에는 식 (4.1-17)로 계산한 최대설계전단강도 <img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image"> 보다 크지 않아야 한다. 프리스트레스를 포함하여 축방향 압축력이 작용하고 있는 경우에는 식 (4.1-22)로 계산한 최대설계전단강도 <img src="../../assets/0ac1d34249f2a13887005dc5c2342ac3a1cfc5a3a9731299282a3c1847ba351d.gif" alt="KCSC image"> 보다 크지 않아야 한다.

<img src="../../assets/afd94722ea67601a0573e4dd1c90e89c0306668c552103e506224f4cacf51f5e.gif" alt="KCSC image">                   (4.1-16)

<img src="../../assets/4b54e78f36a4c89bf00fcc40ed7eab678e94e6d43a72a984193b841dc636f25d.gif" alt="KCSC image">                  (4.1-17)

여기서, <img src="../../assets/064c388d153a64d3826e2cdd728def53429487d1e8eb6ce63b57e5d7b95b548a.gif" alt="KCSC image">와 <img src="../../assets/7e237ca36b16391d29431e9dc3cd4e6adc480b79a4592de29a87f9905707db01.gif" alt="KCSC image"> = 각각 철근과 콘크리트의 재료저항계수

<img src="../../assets/ded649e5685ec8db3796ed7a55d9211271602c000047f3ebebb75c69fb3329bc.gif" alt="KCSC image"> = 전단철근의 항복강도

<img src="../../assets/2912468d45b51471f64a7efd27140001dd46e764b86e52604f742b2f552317fe.gif" alt="KCSC image"> = 전단 철근량

<img src="../../assets/db1c3da6ba993aab5fe6b686816320d63fe2c953b568f9a8756040c94d9c4bc3.gif" alt="KCSC image"> = 단면 내부 팔길이, 근사적으로 <img src="../../assets/64b62531cbc0f10db9f6478d0e76b06e309eb41c49d320f30773fd62a72c8a8e.gif" alt="KCSC image"> 값을 사용

<img src="../../assets/cff66614a6f7663ad33f4d7fa326cbabc7427138f303bc7051a9b9daeb32dd23.gif" alt="KCSC image"> = 전단철근 간격

<img src="../../assets/1eeb3464b5aef2b74a954b3692ccd5721bb9b4af33e3f41a4a62dd7b58d3808a.gif" alt="KCSC image"> = 식 (4.1-12)로 정의한 콘크리트 압축강도 유효계수

이때 최대 허용 전단철근량은 다음 조건을 만족하여야 한다.

<img src="../../assets/759d7639ca4bfe8b948e48227fd6e60b42da85aabf908fd1d1902745ab1bc5bf.gif" alt="KCSC image">                 (4.1-18)

<img src="../../assets/74662bfc8b516af22f336d8161e6c402149b9d87da9305e711f33351efe0d62a.gif" alt="KCSC image">

그림 4.1-3 트러스 모델과 전단 보강 부재의 기호 정의

(3) 경사 전단철근이 배치된 부재의 설계전단강도 <img src="../../assets/dc2447a7fdeb990db16e0a313db121e9f9943dc43e00cbb772b7b481b7ac0120.gif" alt="KCSC image">는 식 (4.1-19)로 산정하여야 하며, 축력이 작용하지 않는 경우에는 식 (4.1-20)으로 계산한 최대설계전단강도 <img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image">보다 크지 않아야 한다. 프리스트레스를 포함하여 축방향 압축력이 작용하고 있는 경우에는 식 (4.1-22)로 계산한 최대설계전단강도 <img src="../../assets/0ac1d34249f2a13887005dc5c2342ac3a1cfc5a3a9731299282a3c1847ba351d.gif" alt="KCSC image"> 보다 크지 않아야 한다.

<img src="../../assets/6e46697d8cc06b03ba7d5b4b0f2bb67045ccb7b7b8801d7d2ca2e2016e1f186c.gif" alt="KCSC image">            (4.1-19)

<img src="../../assets/2d44f755208a423cc4c47f52ef46f9ae1cd8ca98bf2a3ba8934f400da75b5b8c.gif" alt="KCSC image">              (4.1-20)

여기서, <img src="../../assets/b082985bfd236f8ae887711bddc0dd0996440f93e01d37764216ae76c920db25.gif" alt="KCSC image">= 경사전단철근과 주인장철근 사이의 경사각

이때 최대 허용 전단철근량은 다음 조건을 만족하여야 한다.

<img src="../../assets/b43676407eaf9b3c2de5e2b5b70f1e1cb0a4c6a4da9828f820a6f624a56a2a34.gif" alt="KCSC image">             (4.1-21)

(4) 프리스트레스를 포함하여 축방향 압축력이 작용하고 있는 부재의 경우, 수직 스터럽 또는 경사 스터럽이 배치된 부재의 설계전단강도 <img src="../../assets/dc2447a7fdeb990db16e0a313db121e9f9943dc43e00cbb772b7b481b7ac0120.gif" alt="KCSC image">는 각각 식 (4.1-16) 또는 식 (4.1-19)로 산정하여야 하며, 이는 식 (4.1-22)로 계산한최대설계전단강도 <img src="../../assets/0ac1d34249f2a13887005dc5c2342ac3a1cfc5a3a9731299282a3c1847ba351d.gif" alt="KCSC image">보다 크지 않아야 한다.

<img src="../../assets/a377ff358463c1097dcf28896e52734a3b14a3fc5fe9b1712a8ef9e594d758e5.gif" alt="KCSC image">                  (4.1-22)

여기서 <img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image">는 각각 식 (4.1.17)과 식 (4.1.20)로 구하고, <img src="../../assets/88df2b1a62cfb2560d85d9625124109aa1991a68797147d00df521b56f5ae8bf.gif" alt="KCSC image"> 값은 다음과 같다.

<img src="../../assets/b8866feeafe7f8375cdd31cbec0b96c4de11b04ed01d9957a2135bd852c69fbc.gif" alt="KCSC image">: <img src="../../assets/9644c5975abf5769f16a48644c3ad90288a26a1a5cffe0a74effb1e9e6f56cd1.gif" alt="KCSC image">          (4.1-23a)

<img src="../../assets/520aab423c3e40f6c8ccb439dd996220fc9f02c0d1a904659d5abfab97e9e070.gif" alt="KCSC image">: <img src="../../assets/158cb30b4193b317989731f79dddc0ce8f9b3754b983db660ff4ca3a4cf6b6e8.gif" alt="KCSC image">          (4.1-23b)

<img src="../../assets/f2aeb4a93759e411cef866747874377794baad01462cee37e60539584977790f.gif" alt="KCSC image">: <img src="../../assets/69568bfd5b037fbe97a167519d41fee14a2a652a03d8e0de4614bca9d15c335c.gif" alt="KCSC image">     (4.1-23c)

여기서, <img src="../../assets/2e38feb31f193d2ab4f7318bd09d634ea8833b3f6c7d6ca984805943dbc78f83.gif" alt="KCSC image"> = 계수하중에 의해 단면에 유발된 평균 압축 응력

(5) 받침점 내면으로부터 <img src="../../assets/17623a662309e425564dc219c41a6a8bd514df59a8d49b7b66047bf2ece2d8fa.gif" alt="KCSC image">인 구간 내에 하중이 작용하는 깊은 부재의 설계전단강도는 다음 값으로 증가시킬 수 있다.

<img src="../../assets/54d5abb130fbe67d1304f2d1c90e1d12d2b4a664620d8f4a79aeb41ea0e0af00.gif" alt="KCSC image">                  (4.1-24)

여기서, <img src="../../assets/02abac11862e7552106c8c4775f7f61e017c9866717e2acfb61517f1f608e961.gif" alt="KCSC image">는 가장 불리한 <img src="../../assets/eb08390b29a06f1e2240f52ab5e620cd7c2678e88a64242ce1d2f2bbac8b34c1.gif" alt="KCSC image">값으로 식 (4.1-10)에 따라 계산하고, <img src="../../assets/57bbc52c19dd24c012b3a610693b795771641f9e54446b695a3198842e66e483.gif" alt="KCSC image">는 하중점과 받침점 사이의 전단경간에 발생하는 경사균열과 교차하는 전단철근의 강도이며(그림 4.1-4 참조), 이 전단경간의 중앙부 <img src="../../assets/6ebfeacb65eadadc692d66e4f6cb7a31889eade36d85e82363e2ffbee0d716a8.gif" alt="KCSC image"> 내에 위치하는 전단철근만을 고려하여야 한다. 위 식으로 구한 <img src="../../assets/3e62125fb4fe69cca5e70e82ca3d5e72769db6b5d4d16e86fe57a982f60b57d1.gif" alt="KCSC image">는 각각 식 (4.1-17)과 식 (4.1-20)으로 산정된 <img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image"> 값을 초과할 수 없다.

<img src="../../assets/b8ad44d875469631dba651dafada123a99567e410fb643064450ce5c7e299795.gif" alt="KCSC image">

그림 4.1-4 짧은 보의 유효 전단철근

(6)복부에 지름이 <img src="../../assets/537a361d9f82d616e97aef59426891e167b798b477678bb31fcf358c14ab3129.gif" alt="KCSC image"> 이상인 프리스트레싱 덕트가 있는 부재의 최대 설계전단강도 <img src="../../assets/0ac1d34249f2a13887005dc5c2342ac3a1cfc5a3a9731299282a3c1847ba351d.gif" alt="KCSC image">는 아래 규정한 공칭복부폭을 사용하여 산정하여야 한다.

<img src="../../assets/aacd27ba305be0f8d360f027082400d4558f17fa76d197d39d3510b342aa5127.gif" alt="KCSC image"> :그라우트 된 덕트          (4.1-25a)

<img src="../../assets/e5ff0c06f2010aacd63a37df71d60a8f29b25eb5eff1271ce35e3cce89c2f64d.gif" alt="KCSC image"> :그라우트 안된 덕트         (4.1-25b)

여기서, <img src="../../assets/8c5d6cfaae6602a12cc34b9db20107c236a26298069536347cc9b9b25cbbe522.gif" alt="KCSC image">는 덕트의 외측 지름이고, <img src="../../assets/bdaeee6b81cebb2aac5f953dc9bfdae3d5dddc910ce1f83e3427a7d3c1a31372.gif" alt="KCSC image">는 가장 불리한 위치에서 구한다.

(7) 작용 전단력 <img src="../../assets/f3092065ed706d175d870dd1daa98d16e34773a756c1d634fc54f85ebed8c7f1.gif" alt="KCSC image">에 의해 종방향 철근에 발생하는 추가 인장력 <img src="../../assets/5641e9418bc9bea6d7b0b2be368967110ced8ca39da403e3b8a95c4723e3e026.gif" alt="KCSC image">는 식 (4.1-26)로 계산하여야 한다.

<img src="../../assets/f20426dd21532bed8062f673c13057604c27a3e3c42f6da00f8706848ad422a8.gif" alt="KCSC image">                (4.1-26)

(8) 하중이 단면의 하면 근처에 작용하는 경우, 단면 상면으로 하중을 전달하기 위해 충분한 수직 철근을 전단 저항에 필요한 전단철근량에 추가하여 배치하여야 한다.

(9) 프리캐스트 요소를 외부 긴장재로 연결하는 세그먼트 가설 공법으로 제작된 거더의 경우, 작용 하중이 증가함에 따라 각 세그먼트 이음부에 틈이 벌어져 복부 경사 압축대의 압축 응력을 전달하는데 유효한 단면 깊이가 중립축 깊이 <img src="../../assets/c384fcb82a19e94ee39a53274a45ae080798c200eb046ccc9b8891f043815ade.gif" alt="KCSC image"> 값까지 감소한다. 이 경우 유효한 전단강도는 먼저 <img src="../../assets/d1ff872b574c0addb8453c31a117742c80b0b227145a4998ddb4e994181a6d6e.gif" alt="KCSC image">를 가정하고 식 (4.1-16)을 변환한 식 (4.1-27)에 따라 깊이 <img src="../../assets/c384fcb82a19e94ee39a53274a45ae080798c200eb046ccc9b8891f043815ade.gif" alt="KCSC image">의 최솟값을 도출하여 산정하여야 한다.

<img src="../../assets/4ada05de2288f0199cf2aa7ea75b90d072c2857966f32b2159ee75184de1c913.gif" alt="KCSC image">                (4.1-27)

이때, 사용한 중립축 깊이 <img src="../../assets/c384fcb82a19e94ee39a53274a45ae080798c200eb046ccc9b8891f043815ade.gif" alt="KCSC image">가 유지되도록 충분한 프리스트레스 힘을 확보하여야만, 휨과 전단이 조합된 극한한계상태에서 이음부의 틈을 <img src="../../assets/a7698ba6502ca8e86161223b4639c61765c9eaf7dab305925765be4d92bc862d.gif" alt="KCSC image"> 값까지로 제한 할 수 있다. 이때 작용 전단력을 저항할 수 있도록 식 (4.1-28)로 구한 전단철근량을 각 세그먼트 이음면으로부터 <img src="../../assets/9360fe6eaada18496f0a73db61a15661e0b33185c8b66b640225dbd6d1ee6f25.gif" alt="KCSC image"> 거리 이내에 배치하여야 한다.

<img src="../../assets/d393c8f241fa7cdc9ae972e03695def63b40356b3e53705213f42d6f9c4729b4.gif" alt="KCSC image">                    (4.1-28)

<img src="../../assets/c151014e7d98d31a4d5345e5ef41f519de7f20068da94be724498a819adbcd57.gif" alt="KCSC image">

그림 4.1.5 세그멘트 조립 공법으로 시공된 교량 상부구조 복부의 경사 응력장의 제한

(10) 부재가 경량콘크리트로 제작되었을 경우에는 (1)에서 (8)까지의 규정에 나타나는 콘크리트 유효강도계수를 식 (4.1-29)로 치환한 값을 적용하여 모든 <img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image">를 산정하여야 한다. 여기서 <img src="../../assets/7d3ae9e31a541b343c47b02a69d94a9cf4fcef7e96d2a0dd556a15d28b87a08d.gif" alt="KCSC image">은 식 (3.1-9)로 규정된 경량콘크리트 계수이다.

<img src="../../assets/8db181c4c3bdbb129c8fd45eb8f4fa479859f6a8b9957b020827a295441de639.gif" alt="KCSC image">                    (4.1-29)

##### 4.1.2.4 T형 단면 부재의 플랜지와 복부 사이 계면 전단

(1)플랜지 내민부와 복부 사이 연직 계면의 작용 하중에 의한 종방향 전단응력 <img src="../../assets/e98d8f36025ff891c8c2c1ca4ab89d1d1534cfe8c921cc1d9432f523440c3ed7.gif" alt="KCSC image">는 식 (4.1-30)에 의해 산정하여야 한다.

<img src="../../assets/76cb0f150d2d8ec620df7d4015e16c9635845d71634656cf978f79a37fbc7669.gif" alt="KCSC image">                       (4.1-30)

여기서, <img src="../../assets/64b15f114ce0cb1d428fef9459a71990fffaf94c0ee8c362204aab316e58118e.gif" alt="KCSC image"> 는 그림 4.1-6에 보인 것처럼 구간 <img src="../../assets/700b9fc7bfc9639933907577869bda2c12b966f7bebe40918bcc03ba227efeb2.gif" alt="KCSC image">에서 플랜지 단면에 작용하는 종방향력의 차이이며, <img src="../../assets/ef42e28fcc1f5901048e7a97ab7d4a8fbe4c62556a767546d44cb6f507a90b3f.gif" alt="KCSC image">는 계면에서 플랜지의 두께이고, <img src="../../assets/700b9fc7bfc9639933907577869bda2c12b966f7bebe40918bcc03ba227efeb2.gif" alt="KCSC image">는 검토하는 구간 길이로 휨모멘트가 0인 단면에서 최대 휨모멘트가 발생하는 단면까지 거리의 <img src="../../assets/3fd490b7e6c761e71d629bebadb72a85826770c044a618ad85b6b5607396f3cc.gif" alt="KCSC image"> 이하이어야 하며, 집중 하중이 작용하는 부재에서는 집중하중 간의 간격보다 크지 않게 취하여야 한다.

<img src="../../assets/18bcd8c42878c3a4d82c97cf6b8efdf1a64f3114cc74d0053b44a577a6d476d9.gif" alt="KCSC image">

그림 4.1-6 플랜지의 전단

(2) 플랜지의 단위 길이당 횡방향 소요 철근량은 식 (4.1-31)에 의해 결정하여야 한다.

<img src="../../assets/c653a9b39cec0f1c2df4048b6b1ddb8ecb91bf5f77ca11460864843d228b1800.gif" alt="KCSC image">                    (4.1-31)

여기서, <img src="../../assets/a038ff4283ba93759e6bd50891daff201d0af5fd5d2300eb6315613009659206.gif" alt="KCSC image"> = 플랜지 내의 횡방향 철근 간격

<img src="../../assets/764a37a4af278b5fcc885562b01850c320c83ebae73312aeffc5827f99142198.gif" alt="KCSC image"> = 정밀한 계산법을 적용하지 않는 경우에는 다음 값을 사용할 수 있다.

<img src="../../assets/27f4ff48ace7b9c0d6aad06bdc257b20b66dbe0bba93a82218ea842abc40fac5.gif" alt="KCSC image">(<img src="../../assets/e078efc5005f086c504ceeab69dafc078d1730ebf1c925ab18d4ea7a1fb0aa89.gif" alt="KCSC image">) : 압축플랜지인 경우

<img src="../../assets/00caf964806e4dd4d0bb20ce6c10ff26b398b875d741f2c43538921a562d4ab0.gif" alt="KCSC image"> (<img src="../../assets/38a800359af676493db988bc2b3198664037e204ce11fb4485373fcb054a5a6a.gif" alt="KCSC image">) : 인장플랜지인 경우

(3) 플랜지 콘크리트의 압축 파괴를 방지하기 위하여 다음 조건이 충족되어야 한다.

<img src="../../assets/ff54bec7e026a317fbca8451998cfb2ea4b745be238a66b19b7efd4db7090104.gif" alt="KCSC image">                  (4.1-32)

(4) 플랜지와 복부 사이의 연직 계면에 전단과 횡방향 휨모멘트가 조합된 경우의 횡방향 소요 철근량은 식 (4.1-31)의 소요 전단철근량이거나 또는 이 전단철근량의 <img src="../../assets/3fd490b7e6c761e71d629bebadb72a85826770c044a618ad85b6b5607396f3cc.gif" alt="KCSC image">과 횡방향 소요 휨철근량의 합 중에서 큰 값으로 하여야 한다. 후자일 경우, 휨철근은 휨인장 영역에 배치하여야 하고, 전단에 필요한 철근의 <img src="../../assets/3fd490b7e6c761e71d629bebadb72a85826770c044a618ad85b6b5607396f3cc.gif" alt="KCSC image">은 휨인장 영역과 휨압축영역 사이에 나누어 배치하여야 한다. 또한, 콘크리트 경사 스트럿의 압축 파괴를 검증하기 위한 전단응력 <img src="../../assets/e98d8f36025ff891c8c2c1ca4ab89d1d1534cfe8c921cc1d9432f523440c3ed7.gif" alt="KCSC image">는 플랜지 깊이 <img src="../../assets/ef42e28fcc1f5901048e7a97ab7d4a8fbe4c62556a767546d44cb6f507a90b3f.gif" alt="KCSC image">를 휨압축 영역에 해당하는 두께로 감소시켜 산정하여야 한다. 전단과 동시에 횡방향 휨이 작용하는 플랜지는 4.1.7의 겹판요소 모델 설계법을 적용하여 정밀한 검증을 수행할 수 있다.

(5) <img src="../../assets/e98d8f36025ff891c8c2c1ca4ab89d1d1534cfe8c921cc1d9432f523440c3ed7.gif" alt="KCSC image">가 <img src="../../assets/ffa4368d1bf10cf366977b895e35145d53d0a7ba544dae2fc70397d691b3df63.gif" alt="KCSC image"> 이하인 경우 휨철근량 이상의 추가적인 횡방향 철근은 배치할 필요가 없다.

(6) 플랜지의 종방향 인장철근은 계면전단 위험구간을 지나서 충분히 정착하여야 한다.

##### 4.1.2.5 서로 다른 시기에 타설한 콘크리트의 계면 전단

(1) 서로 다른 시기에 타설한 콘크리트 사이 시공이음 계면의 전단은 4.1.2.1에서 4.1.2.4까지의 규정뿐만 아니라 식 (4.1-33)도 검증하여야 한다.

<img src="../../assets/16585d275da68f661e9546000573b6a3f213e88cc8250d3238e0419100d4e923.gif" alt="KCSC image">                         (4.1-33)

여기서, <img src="../../assets/417bb98ded550cde84d5ef3d29a4e0f657300ad7fbcf9088187b26e0502c5781.gif" alt="KCSC image"> = 계수하중에 의한 계면에서 전단응력

<img src="../../assets/ab8c86b8eeed23d776fd8918ad98dfa681073dd3a4ac0a1f7542c4cd82ccdeef.gif" alt="KCSC image"> = 계면의 설계전단강도

(2) 계면에 작용하는 전단응력은 식 (4.1-34)로 산정하여야 한다.

<img src="../../assets/6e1b75db28e170811304e23e3ab4a52b95bac9f62f093756d6666d290a43cd6b.gif" alt="KCSC image">                        (4.1-34)

여기서, <img src="../../assets/4ff9e8b6f63a9bcf0627146ea5664fb6c7b510564868ea2a99ad76b25bf43133.gif" alt="KCSC image"> = 새로 친 콘크리트에 작용하는 종방향력과 총 종방향력의 비

<img src="../../assets/c1d2d658fe4741d21c953aae6a468a896e8d79774473be3eea5a797fb3f38080.gif" alt="KCSC image">= 계수전단력

<img src="../../assets/3833388965bdc29d9724e3ddd55ed6a69df7f51406feb01c06d276296fcc2d7b.gif" alt="KCSC image"> = 단면의 내부 모멘트 팔길이

<img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image"> = 계면의 폭

(3) 계면의 설계전단강도 <img src="../../assets/ab8c86b8eeed23d776fd8918ad98dfa681073dd3a4ac0a1f7542c4cd82ccdeef.gif" alt="KCSC image">는 식 (4.1-35)로 산정 하여야 한다.

<img src="../../assets/53635ac026b80bd182e60d8cfad71f6f0b68c50d26a052dcb7592dd46033280f.gif" alt="KCSC image">   (4.1-35)

여기서, <img src="../../assets/167782c3e04457e09a47e3c5d3201f18497dd97a3d80d8e312bbcc6e293214e6.gif" alt="KCSC image">과 <img src="../../assets/8e7813af4a2abd3f82e816a8bc6391aea2e7f24ac6d911c49cfccf7fd61ad9d7.gif" alt="KCSC image"> =계면 거칠기에 따른 계수로 표 4.1-1에서 정한 값

<img src="../../assets/333afaacaccb8119bc6608627f4b14451bb2229e790d9f0e7feb053637315a78.gif" alt="KCSC image"> = 계면에 전단력과 동시에 작용하는 최소 법선응력(압축이 +)

      압축일 경우 <img src="../../assets/684b66d1eb69fcd88b7ea4694316f93c6777112b04e6fd34140650dab16f40f8.gif" alt="KCSC image">

      인장일 경우 <img src="../../assets/ee501ff1e88d8ecb9770ede1adfee58ba3434034308de9f4a2bd2359bf21c063.gif" alt="KCSC image">으로 취해야 한다.

<img src="../../assets/7df9bdefd0c88e49f03bc26f8b7e050c40de7aa3bb156ac1b9dd57dcf4e89975.gif" alt="KCSC image">로 <img src="../../assets/343fda875b48d06de42c115cad79018b9556b73c9838fd803449ddefb37c656a.gif" alt="KCSC image">는 계면을 가로지르는 철근량, <img src="../../assets/77306f4fd3a9c28dbe82f3224d7597ecfd967d3c465f0695b2a8fe511ff16dc2.gif" alt="KCSC image">는 계면의 면적

<img src="../../assets/5477645a99d42ff4d1357de3bd5e1659f529e92f2c687d6c29b6ecb223420906.gif" alt="KCSC image">= 그림 4.1-7에 정의한 사잇각으로 <img src="../../assets/ea92557b4ea74c355d4d4b52ede00cfacc6d647e8b0eba3210d36bf8aab72cc4.gif" alt="KCSC image">의 범위

<img src="../../assets/1eeb3464b5aef2b74a954b3692ccd5721bb9b4af33e3f41a4a62dd7b58d3808a.gif" alt="KCSC image">= 식 (4.1-12)로 정한 콘크리트 압축강도 유효계수

<img src="../../assets/03e6ae95ee24f1a641d101658a0ba5fd9514a9744caac59c64c19039e3ec8486.gif" alt="KCSC image">

그림 4.1-7 요철을 갖는 시공 이음부

<table>
<caption>
표 4.1-1 계면의 표면 상태 분류
</caption>
<tbody>
<tr>
<td>
표면 구분</td>
<td>
계 수</td>
<td>
해당 표면 상태</td>
</tr>
<tr>
<td>
매우 매끄러움</td>
<td>
<img src="../../assets/78db09cb01e6969e99b793cc7190d2a363ca6dd3cc7166a3cb44b6d90ca9da70.gif" alt="KCSC image">, <img src="../../assets/41d86085e47ab05fd9b0438ab09945710a86637b0d57df271cbd39e76d226d3f.gif" alt="KCSC image"></td>
<td>
강재, 플라스틱 또는 특별히 제작된 목재 거푸집에 타설한 표면</td>
</tr>
<tr>
<td>
매끄러움</td>
<td>
<img src="../../assets/588b57c5a66a65aa4f4d10aa633ea17d144b71badc73e802a0ddbeb9e09b3650.gif" alt="KCSC image">, <img src="../../assets/d374ba0caa251ebc8ca572db72d06ea6aa894411474bdd9008af391fbfe4a1aa.gif" alt="KCSC image"></td>
<td>
슬립폼 또는 사출 성형 거푸집에 타설한 표면 및 진동 다짐 후 더 이상의 표면처리하지 않은 자유 표면</td>
</tr>
<tr>
<td>
거침</td>
<td>
<img src="../../assets/02ef3763270314817977223c2230cf8793d12209107922e2756d0f0dfa420fa3.gif" alt="KCSC image">, <img src="../../assets/db93a0258e7f4b763d694cb9c849506754007cc0f783e0bfb802dd06ac64377a.gif" alt="KCSC image"></td>
<td>
표면을 긁어 거칠게 하거나 골재를 노출시키거나 또는 기타 방법을 통해 약 40mm 간격에 적어도 3mm 거침이 있는 표면</td>
</tr>
<tr>
<td>
요철 표면</td>
<td>
<img src="../../assets/8ee8cb485948baf85ea74335c0f252ad0e70d6caa8e1be705b709b22f7dfabf8.gif" alt="KCSC image">, <img src="../../assets/23380fd4a6da501ef11e42e096c9af098e8ba7abcda3c7b48f8f7f41ae6e8a1e.gif" alt="KCSC image"></td>
<td>
5mm 이상의 깊은 요철을 가지면 그림 4.1-7 규정에 맞게 사전 제작된 표면</td>
</tr>
</tbody>
</table>

(4) 시공 이음 계면에 현저하게 큰 균열이 발생할 가능성이 있는 경우이거나 피로 또는 동적 하중이 작용하는 경우의 <img src="../../assets/11104a18d4dea7cf7736ead40639e82ed96d52ae99dd89da7cc3e9563c07e6b6.gif" alt="KCSC image"> 값으로 표 4.1-1에서 제시된 값의 절반을 취해야 한다.

(5) 합성 거더교의 거더와 바닥판 사이 계면에는 종방향으로 계단처럼 몇 구간으로 구분하여 각 구간마다 횡방향 철근 또는 전단연결재를 등간격으로 배치할 수 있다. 이때 설계전단강도 <img src="../../assets/ab8c86b8eeed23d776fd8918ad98dfa681073dd3a4ac0a1f7542c4cd82ccdeef.gif" alt="KCSC image">는 <img src="../../assets/7e74082d9181097297f1b1665d4ce660ee72d20ab24cd7e80fae22b1eea6def2.gif" alt="KCSC image">경사로 배치된 각 철근으로부터 구한 인장 합력을 기준으로 산정하여야 한다.

#### 4.1.3 비틀림

##### 4.1.3.1 일반

(1) 구조물에서 비틀림에 대해 정역학적 평형 확보가 구조 요소의 안정성에 필수적인 경우에는 극한한계상태와 사용한계상태에서 비틀림에 대한 검증을 수행하여야 한다. 반면에 비틀림이 구조물의 안정성을 지배하지 않는 부정정 구조물의 요소 부재는 극한한계상태에서 비틀림에 관한 검증이 필요하지 않다. 그러나 비틀림에 관한 검증이 불필요한 경우에도 균열이 과도하게 발생하는 것을 방지하기 위해서 4.2.3 및 4.6.2에 규정된 최소철근량과 부재 상세를 따라야 한다.

(2) 단면의 설계비틀림강도는 적합한 박벽관 이론을 바탕으로 산정하여야 한다. 속찬 단면은 등가의 박벽관으로 치환하여 설계비틀림강도를 산정한다. T형 단면과 같은 복합 단면은 일련의 요소 단면으로 분할하여 각 요소 단면의 비틀림강도를 계산하며 총 비틀림강도는 각 요소의 강도를 합하여 구한다.

(3) T형 단면 등과 같은 복합 단면의 각 요소 단면에 작용 하중에 의해 유발되는 비틀림 모멘트는 각 요소의 비균열 단면 비틀림 강성에 비례하여 배분해야 하며, 분할된 각 요소 단면은 독립적으로 안전성에 대해 수행될 수 있다.

##### 4.1.3.2 설계

(1) 단면을 구성하고 있는 <img src="../../assets/797e5ec9a17099ad1d268d34677559707211f092b2f081984b7318711b6482af.gif" alt="KCSC image">번 벽체에 비틀림모멘트에 의해 유발되는 전단력 <img src="../../assets/13eab4571023ea1465779395e25055122d9e194415356a914a4eae2669022e72.gif" alt="KCSC image">는 식(4.1-36)으로 산정하여야 한다(그림 4.1-8 참조).

<img src="../../assets/21e0be73937ff507c588e75ef579c7e73311424605c4ac64d7c9b15251782e3e.gif" alt="KCSC image">                        (4.1-36)

<img src="../../assets/05624a9b9f3dd8d5128951351c5d9f5765a466705b69c80fc075c3b7874cb294.gif" alt="KCSC image">                      (4.1-37)

여기서, <img src="../../assets/8656c364b9e56a60b4fad3d0eba9e729b04498ec13b4e133b8b7e6b7367e0fe9.gif" alt="KCSC image"> = 작용 계수하중에 의한 비틀림모멘트

<img src="../../assets/ec53d4048642f2024c616254842292b1f3bddcba4902db1a306447f1bab43543.gif" alt="KCSC image"> = 속빈 공간을 포함하는, 벽체의 중심선으로 둘러싸인 면적

<img src="../../assets/93f79771d8d2b932cc010aa2f47d6acec86afc8224cd55d39ee7d1698c181989.gif" alt="KCSC image"> = 벽을 따라 흐르는 전단류

<img src="../../assets/52ac1f3a223b7b4b141d58bb32909813b1e0306670bda959edf22d90ecf89d3d.gif" alt="KCSC image"> = <img src="../../assets/797e5ec9a17099ad1d268d34677559707211f092b2f081984b7318711b6482af.gif" alt="KCSC image">번 벽체의 전단응력

<img src="../../assets/a80fdc4d8f7c2a83ff68c97134126dd16aba76decf83e1377c12dac5fc0ceebc.gif" alt="KCSC image"> = 인접 벽체와의 교차점 사이의 거리로 정의된 <img src="../../assets/797e5ec9a17099ad1d268d34677559707211f092b2f081984b7318711b6482af.gif" alt="KCSC image">번 벽의 측면 길이

<img src="../../assets/df0cb139f0ae7fb93b90555158e2c2ebf8746750f1d18faff5f966e3a8bcfa49.gif" alt="KCSC image"> = <img src="../../assets/18cb8c81ce0657392af62b3eb8196d60273bc7a865deaa0f55fa9c459ba4a5c5.gif" alt="KCSC image">로 결정하는 유효 벽두께로,
    속찬 단면 : <img src="../../assets/932c3dfccd35d4e8ebc16db57d18718f0f9c5df5e510d9f379f1477f9d77c0da.gif" alt="KCSC image"> 범위

      속빈 단면 : 실제 치수 이하

<img src="../../assets/7790161d7c324e0d0525d49b6c3c7bcf52d4d5f9c6a2613802d1ead452358478.gif" alt="KCSC image"> = 단면의 바깥쪽 둘레로 싸인 면적

<img src="../../assets/96b566bd547d007b98bcb1290df6e76e5d58abb48b043d5e7f414003da63dd3a.gif" alt="KCSC image"> = 단면 바깥쪽 둘레 길이

<img src="../../assets/d58732194730d99299f50fa6a163fa98cb1574d4220104dc78a34fdd17e213cf.gif" alt="KCSC image"> = 횡방향 철근의 피복 두께

<img src="../../assets/10029ee138d4118541b515229585f05d424e1749ebb4c13bd2ed4196a57c7609.gif" alt="KCSC image">

그림 4.1-8 사용한 부호와 정의

(2) 비틀림모멘트에 의해 유발된 각 벽체의 전단력 <img src="../../assets/001b36e26ac6b87f8798f486bde15f76f72a224c1ef4f9894819228c07d1cb34.gif" alt="KCSC image">는 4.1.2.3의 전단 규정에 따라 검증되어야 한다. 비틀림과 전단에 각각 필요한 횡방향 철근은 중첩하여 배치하여야 한다. 비틀림과 전단이 동시에 작용하는 부재의 최대 강도는 (4)의 규정을 만족하여야 한다.

(3) 종방향 비틀림 철근의 소요 단면적 <img src="../../assets/e1b94851596be82c243a3052d4ec0c7f270af13e8ff7916cd1a2d15c8c9f8718.gif" alt="KCSC image">은 다음 식으로 산정 할 수 있다.

<img src="../../assets/edb68387f532fbe5598f67d1497cf924c960be9cd6240615a58db7af7d8d0700.gif" alt="KCSC image">                  (4.1-38)

여기서, <img src="../../assets/f7b8e102338ed8141edfb7fab9ae714661dcfbeb6b27e72d069711732336cb93.gif" alt="KCSC image">= 면적 <img src="../../assets/7d62b076fb74205fc86e3d4cd81dfc0931b984f1137ac782395b486fad3ca8a1.gif" alt="KCSC image">의 표면 둘레 길이

<img src="../../assets/b482efff1b74672208839b01da64eedb01221a6bd8a4c44bac92be8bceb010e6.gif" alt="KCSC image">= 종방향 철근의 항복응력

<img src="../../assets/6547c607a20d0972db78ebcf3e73e92164542b806c8f52621560d2b5206b0288.gif" alt="KCSC image"> = 압축 스트럿의 경사각으로 <img src="../../assets/f4f9dfe33e213833f1b025376fef38db62af44f5d21b5e3ab8a18e9326cfa890.gif" alt="KCSC image">에서 선정

압축현재의 종방향 비틀림 철근량은 작용 휨압축력의 크기에 비례하여 감소시킬 수 있다. 인장현재의 종방향 비틀림 철근량은 휨철근량에 추가하여야 한다. 일반적으로 종방향 철근은 단면 둘레를 따라 분산 배치해야 한다. 비교적 작은 단면에서는 모서리에 집중 배치하여야 한다.

(4) 비틀림과 전단이 동시에 작용하는 부재의 최대 강도는 압축스트럿의 강도에 의해 제한된다. 이 강도를 초과하지 않기 위해서는 다음 조건을 만족하여야 한다. 전단과 비틀림의 조합하중이 작용하는 박스형 단면 거더인 경우에는 최대설계전단강도 <img src="../../assets/75d4df8864a88fb9798f2553fed8021899dbb79a47a3fd26c88753a06366f8b9.gif" alt="KCSC image">를 기준으로 콘크리트의 한계상태를 검토하여야 한다.

<img src="../../assets/08ab6479d1a988963e5d022765a0921322ff24cf21309f392422bb44638d19e9.gif" alt="KCSC image">: 속찬 단면의 경우     (4.1-39)

<img src="../../assets/4b38486582bd0132f49ec070208d6b61fb64eaffe1a8584592e477f7f93e07c6.gif" alt="KCSC image"> : 속빈 단면의 경우       (4.1-40)

여기서 <img src="../../assets/8656c364b9e56a60b4fad3d0eba9e729b04498ec13b4e133b8b7e6b7367e0fe9.gif" alt="KCSC image">와 <img src="../../assets/c1d2d658fe4741d21c953aae6a468a896e8d79774473be3eea5a797fb3f38080.gif" alt="KCSC image"> = 각각 비틀림모멘트와 전단력

<img src="../../assets/5f3c1f67b5782a5413bcbd46851f817194cc083d88bcaa16f6803791f60bfca9.gif" alt="KCSC image">로 계산한 최대 설계비틀림강도

<img src="../../assets/1eeb3464b5aef2b74a954b3692ccd5721bb9b4af33e3f41a4a62dd7b58d3808a.gif" alt="KCSC image"> = 식 (4.1-12)로 정의되는 콘크리트 유효강도 계수

<img src="../../assets/3cf9616e310d6448221714af4f4a10267034f158c83f5b3c9f40c0f750bd93ba.gif" alt="KCSC image"> = 4.1.2.3에서 규정한 최대설계전단강도

(5) 속찬 직사각형 단면인 경우 다음 조건이 만족된다면 4.6.2.7에서 규정한 최소철근량 이 필요하다.

<img src="../../assets/04897213ba265536350167b04daafdefdef63084954e190e265865cdfc2e1889.gif" alt="KCSC image">                       (4.1-41)

<img src="../../assets/7b3915c8de71dea1848f1265e81b9ab98f0da2e41f2fe07dee526fe4ae8a83ab.gif" alt="KCSC image">                   (4.1-42)

(6) 부착된 프리스트레스 강재가 없는 프리캐스트 박스형 세그먼트 공법으로 시공된 거더의 각 세그멘트 이음부에서 비틀림에 의해 발생되는 국부적 전단력을 저항하는 적절한 전단키가 설치되어 있지 않는 경우, 인장 영역에서 큰 이음부 열림은 거더의 실질적 비틀림 저항 기구를 닫힌 단면에서 열린 단면 저항기구로 근본적으로 변화시킨다. 이러한 상황의 간단한 극한한계상태 검증은 휨, 전단 및 비틀림의 조합을 고려하여 가장 큰 응력이 발생하는 복부에 대하여 수행하여야 한다.

##### 4.1.3.3 뒤틀림

(1) 극한한계상태에서는 일반적으로 뒤틀림을 무시하는 것이 안전하다.

(2) 속빈 닫힌 단면이나 속찬 단면의 경우에서는 일반적으로 뒤틀림은 무시할 수 있다.

(3) 속빈 열린 단면 부재에서는 뒤틀림을 고려할 수 있다. 세장한 단면 거더에서 뒤틀림을 고려해야 할 경우에는 보-격자모델에 기초하고, 기타 경우에는 트러스모델에 기초하여 계산한다. 두 경우 모두 설계는 휨, 축력 및 전단에 대한 설계 규정을 만족하도록 하여야 한다.

#### 4.1.4 뚫림

##### 4.1.4.1 일반

(1) 슬래브 또는 기초판에서 비교적 작은 재하 면적 <img src="../../assets/be159debaaf954b29d0c0ea8fcbc1cf876cdf21f6785aca97d645af547f61dcd.gif" alt="KCSC image">에 작용하는 집중하중이나 반력에 의해 유발되는 뚫림전단강도는 위험단면에서 검토하여야 한다.

(2) 극한한계상태에서 뚫림전단파괴를 검토하기 위한 모델은 그림 4.1-9와 같다.

<img src="../../assets/8ff3f5f6064db5673804a419fe451059bd3883ea847e58c498c74e4148ace0ed.gif" alt="KCSC image">

그림 4.1-9 뚫림전단 검증모델

(3) 확대기초판에서 위험단면 둘레 이내에 작용하는 지반 반력은 뚫림전단강도를 증가시키므로 이를 무시하고 강도를 산정할 수 있다.

##### 4.1.4.2 뚫림전단 설계

(1) 뚫림전단 설계 절차는 기본 위험단면과 유사한 형상을 갖는 일련의 위험단면 둘레에 대한 응력 검토에 기초한다. 위험단면에서 설계뚫림전단강도는 다음과 같이 구분하여 정의한다.

<img src="../../assets/cf49f8fd46e7fb24574f248ac7a9fd7ba552e7c21ed7fe4d560fb8461bb440b5.gif" alt="KCSC image"> : 검토하는 위험단면에 뚫림전단철근이 없는 슬래브의 설계뚫림전단강도(응력)

<img src="../../assets/3780c7206f5a6746cd281e544db9cc8ef68847d58ac9de451496d8c20a38745d.gif" alt="KCSC image"> : 검토하는 위험단면에 뚫림전단철근이 있는 슬래브의 설계뚫림전단강도(응력)

<img src="../../assets/cf10d87f6f689f8dcaa101cfdb17f49d3b6a691dd9722cd9ffd0ff7453bffaa7.gif" alt="KCSC image"> : 검토하는 위험단면에서 최대 설계뚫림전단강도(응력)

(2) 뚫림전단 설계는 다음과 같이 하여야 한다.

① 기둥 둘레 또는 재하면 둘레에서 계수하중에 의해 유발된 최대 뚫림전단응력은 <img src="../../assets/417bb98ded550cde84d5ef3d29a4e0f657300ad7fbcf9088187b26e0502c5781.gif" alt="KCSC image"><img src="../../assets/649e82e8b6785f0eaf176f2239f4bf60ad79ce085946917b8fef036913a69383.gif" alt="KCSC image"> 조건을 만족하여야 한다.

② 검토하는 위험단면에서 계수하중에 의한 최대 뚫림전단응력 <img src="../../assets/417bb98ded550cde84d5ef3d29a4e0f657300ad7fbcf9088187b26e0502c5781.gif" alt="KCSC image">가 <img src="../../assets/cf49f8fd46e7fb24574f248ac7a9fd7ba552e7c21ed7fe4d560fb8461bb440b5.gif" alt="KCSC image"> 보다 작은 경우에는 뚫림전단철근을 배치할 필요가 없다.

③ 검토하는 위험단면에서 <img src="../../assets/417bb98ded550cde84d5ef3d29a4e0f657300ad7fbcf9088187b26e0502c5781.gif" alt="KCSC image">가 <img src="../../assets/cf49f8fd46e7fb24574f248ac7a9fd7ba552e7c21ed7fe4d560fb8461bb440b5.gif" alt="KCSC image">를 초과하는 경우에는 4.1.4.4의 규정에 따라 뚫림전단 보강 철근을 배치하여야 한다.

(3) 계수하중에 의한 최대 전단응력은 식 (4.1-43)으로 산정하여야 한다.

<img src="../../assets/2314586b6ae330b57b88f3b93d9740ad46e4df1b5f60293dd29b2599f56a1f82.gif" alt="KCSC image">                        (4.1-43)

여기서, <img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image"> = 슬래브의 평균 유효깊이로써 <img src="../../assets/fdb7b01f40eb3643d33952609a01297d83281dba29a2cf7018e076b66d283223.gif" alt="KCSC image"> 값

<img src="../../assets/60d1c964ccac59acdb0ff648c2beadf922e1a3f4eadde184345174421fd68f15.gif" alt="KCSC image">와 <img src="../../assets/82bbc785fe930910b54df61cda2a781e923a30db6052e7f4bd28cafa0ae95b99.gif" alt="KCSC image"> = 각각위험단면에서 <img src="../../assets/fa440d7d10dd17bd40422081e28fdcfe9888e6b31ebfe5621c064e38d4434d64.gif" alt="KCSC image">방향 및 <img src="../../assets/e797b4d7541377deda3cc7325812618d7956c714d95270ef2c2b00ac37d9761b.gif" alt="KCSC image">방향 유효깊이

<img src="../../assets/aa02c98b587f5a0f7a8c3ee977201aee7a7e45cd889d0f0a27714eb03de6df9e.gif" alt="KCSC image"> = 검토하는 위험단면의 둘레길이

(4) 받침점 반력이 위험단면 둘레에 대해 편심으로 작용하는 경우의 계수하중에 의한 최대 전단응력은 식 (4.1-43)의 값에 <img src="../../assets/5a41f3c35e55709769cc248aecf151fdcaee881b8287ba7a22df7ecd43a9c756.gif" alt="KCSC image">를 곱하여야 하며, <img src="../../assets/5a41f3c35e55709769cc248aecf151fdcaee881b8287ba7a22df7ecd43a9c756.gif" alt="KCSC image">의 값은 다음과 같이 구하여야 한다.

① 사각형 기둥의 경우

<img src="../../assets/a2f8e8b8647606b3876195498e5b1383f49718ee02194a70e4695a1cde29a46e.gif" alt="KCSC image">                   (4.1-44)

여기서, <img src="../../assets/70195bf57081971f3f7ad189288d58bbabc65c847ffda945c77b4f15b815f0a7.gif" alt="KCSC image">= 기본 위험단면 둘레길이

<img src="../../assets/215f788f7ca0762939b1045fcce8e16dade6cf89010d96ca127dedb47ce10f35.gif" alt="KCSC image"> = 기둥 치수 <img src="../../assets/dfb25bf9a4a0b15320f63586b788d8761a27dc7aa519d913386ddb35ed490278.gif" alt="KCSC image">과 <img src="../../assets/8def02aaa9c5fabb6714c01deb2d92a22458d7025de4fe82e27b9661646784a0.gif" alt="KCSC image">의 비에 따른 계수이며, 이 값은 비균등 전단 및 휨과 비틀림에 의한 불균형모멘트에 비례하는 함수이다(표 4.1-2 참조).

<img src="../../assets/277d27c5a8d675eeec28b0a34cba2409f3a51da2785328634195bcce47695c4c.gif" alt="KCSC image"> = 하중 편심방향과 평행한 방향의 기둥 치수

<img src="../../assets/2cd892a59e89878beb9e88b4a36690cc5f2a66b95bef770a4ef989a17438300c.gif" alt="KCSC image"> = 하중 편심방향에 직각인 방향의 기둥 치수

<img src="../../assets/06fed7acd71569f06c8d5f21a4452e4a3398a36a28e761a3a8e1924401482f72.gif" alt="KCSC image"> = <img src="../../assets/a991e97760b67ad5db69afb11bd38e4ccc7fe8bd798858534d01fff1f956ec4e.gif" alt="KCSC image"> : 그림 4.1-10과 같은 위험단면둘레 1차모멘트

② 내부 원형기둥인 경우

<img src="../../assets/4230a7e37f917d07661d03fb3a3e336b1822b7d8bb3c0ed85b0ed9efa507bce2.gif" alt="KCSC image">                   (4.1-45)

여기서, <img src="../../assets/028c939732843cd7f1cce2c666150c48eba169f654b401732ab190d4f06aa91a.gif" alt="KCSC image">: 편심 거리

<img src="../../assets/6d3803f803478921b812bb79cb571130c0cd12504b772fe98920ecf3e0485a25.gif" alt="KCSC image"> = 원형 단면 기둥의 지름

<table>
<caption>
표 4.1-2 사각형 재하면인 경우 <img src="../../assets/29e4216ef585bf14973d9e84cbfb6d134690775ffe07fea51eaec790a6d3d1c4.gif" alt="KCSC image"> 값
</caption>
<tbody>
<tr>
<td>
<img src="../../assets/a7bdab33e83b6aa76a4c5b2f761a22cbaf22e5f24b9acfff7be83a1e5914a7c7.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/cc3cb97260df9b430f4fab1af1958a50c96ba0319c6536d601eb55a2a5739e4a.gif" alt="KCSC image"> 0.5</td>
<td>
1.0</td>
<td>
2.0</td>
<td>
<img src="../../assets/bd340bd5d7552cc87ba7fb3b408b6331e5045b72849ac76c5720b569fd523dc2.gif" alt="KCSC image"> 3.0</td>
</tr>
<tr>
<td>
<img src="../../assets/1df557d14ddd06dd77465ff1a204c67fe4c3c67e2a0057f1651280aace506bd2.gif" alt="KCSC image"></td>
<td>
0.45</td>
<td>
0.60</td>
<td>
0.70</td>
<td>
0.80</td>
</tr>
</tbody>
</table>

<img src="../../assets/3bf8184d886a81df50e8c6ad858c30e3acb5247b87d61c51856362d3963a9f4b.gif" alt="KCSC image">

그림 4.1-10 슬래브-내부기둥 접합부의 불평형 휨모멘트에 의한 전단력 분포

(5) 기둥 기초판의 계수뚫림전단력 <img src="../../assets/f3092065ed706d175d870dd1daa98d16e34773a756c1d634fc54f85ebed8c7f1.gif" alt="KCSC image">는 계수기둥하중에서 검토하는 위험단면 둘레 내의 상향 지반 반력을 차감한 값으로 하여야 한다.

(6) 기초판의 계수뚫림전단력 <img src="../../assets/f3092065ed706d175d870dd1daa98d16e34773a756c1d634fc54f85ebed8c7f1.gif" alt="KCSC image">는 토압이 유리하게 작용할 때 감소시킬 수 있다.

(7) 위험단면과 교차하는 경사진 프리스트레싱 긴장력의 뚫림 하중 방향 성분 <img src="../../assets/c2042f56871ac09cfa940f77eeca57c0b42c018d678d43524301299c092ee6c7.gif" alt="KCSC image">는 유리한 작용으로 취급하여 계산에 고려할 수 있다.

##### 4.1.4.3 전단철근이 없는 슬래브 또는 기둥 기초판의 뚫림전단강도

(1) 슬래브의 설계뚫림전단강도는 기본위험단면에 대하여 다음과 같이 산정한다.

<img src="../../assets/1296d0dc79195c933486c3051559ddbe5f1746bdc0e44780b5e97cfd5febfb45.gif" alt="KCSC image">  (4.1-46)

여기서, <img src="../../assets/7bbcb9b29237e77fd201393a76f35c922a6512c894d18db7c56b20b34805698e.gif" alt="KCSC image">와 <img src="../../assets/7ab99d1fe7bd529bced8a214a0d61ce93b8ea6e5adbb6c811ffadc0e76a7340e.gif" alt="KCSC image">= 콘크리트 기준압축강도와 인장강도로 MPa 단위

<img src="../../assets/9aa547bf7958e5d674de5403b3656bd64586b48b94b58ddb325e7c92dbcdeb13.gif" alt="KCSC image"> 이며, <img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image">는 mm 단위

<img src="../../assets/c65775e72fe6c03d4e7ef86124ea7f4942440c319f0d0795fc6bd840a3ad8b73.gif" alt="KCSC image"> 로, <img src="../../assets/96d415598b8a9d1b0f999b0df42cdae01d138f9a9fd0c0bb2760a2814095e2f6.gif" alt="KCSC image">과 <img src="../../assets/d224e024e07bafd2ae909a75d37ba90b3c652da694a7b09c9e5c778805b2e8c3.gif" alt="KCSC image">는 각각 <img src="../../assets/fa440d7d10dd17bd40422081e28fdcfe9888e6b31ebfe5621c064e38d4434d64.gif" alt="KCSC image">방향 및 <img src="../../assets/e797b4d7541377deda3cc7325812618d7956c714d95270ef2c2b00ac37d9761b.gif" alt="KCSC image">방향의 인장철근비.

<img src="../../assets/96d415598b8a9d1b0f999b0df42cdae01d138f9a9fd0c0bb2760a2814095e2f6.gif" alt="KCSC image">,<img src="../../assets/d224e024e07bafd2ae909a75d37ba90b3c652da694a7b09c9e5c778805b2e8c3.gif" alt="KCSC image">은 각 방향의 슬래브 폭을 (재하폭<img src="../../assets/da57f991e96f67bbb406cb9362ebd2a8280e32ded26c7ed9facc4d515fa39a50.gif" alt="KCSC image">)로 한 평균값

<img src="../../assets/202cb6893a1a2d42cb7e60ef6b15e0a73a7c6012c3d279cb1c626c543ca9c1a1.gif" alt="KCSC image"> 로, <img src="../../assets/b25e8335f4eadb775782036143d97d6a4458489ceb5d9f8abf5959d59d5252dd.gif" alt="KCSC image">, <img src="../../assets/f081e0f31bed133389511bc2710308d56af82a267ecaf4c9fce8e0b4e0baf71b.gif" alt="KCSC image">인 법선응력(압축이 +)

<img src="../../assets/b6be8506d6b52f793dd71fd8d856290b10fc5bd2578c489c76c60721cdab2851.gif" alt="KCSC image">,<img src="../../assets/a59f7f97b28959a137519685ae39322cf17a5a6bdaae8b00c322fbbb8ccba331.gif" alt="KCSC image"> = 내부 기둥인 경우 기둥 사이의 지간의 종방향 힘이고, 가장자리 외측 기둥인 경우 위험단면에 작용하는 계수 종방향력이다. 이 힘은 작용 계수하중 또는 프리스트레스에 의해 유발된다. <img src="../../assets/77306f4fd3a9c28dbe82f3224d7597ecfd967d3c465f0695b2a8fe511ff16dc2.gif" alt="KCSC image">는 <img src="../../assets/5ee803ca2aed2928cb6d591094f4c70a937ac51625f2309b7a318fff3702d400.gif" alt="KCSC image">를 결정할 때 사용한 콘크리트 면적이다.

(2) 기둥 기초판의 설계뚫림전단강도는 다음과 같이 산정한다.

<img src="../../assets/d5a6b390413c3c31d2ce2457100581552dbc0a89c2a34d1b65fa56a3b7bf11cb.gif" alt="KCSC image">         (4.1-47)

여기서, <img src="../../assets/daa954b20c2888afdd64dc0895cdeea9ecc2b77a641b03af9d3bd279805534d0.gif" alt="KCSC image"> = 기둥면에서부터 검토하는 위험단면까지의 거리

##### 4.1.4.4 전단철근이 있는 슬래브 또는 기초판의 뚫림전단강도

(1) 전단철근이 필요한 경우, 소요 전단철근량은 다음 식에 의해 계산하여야 한다.

<img src="../../assets/70c25cbe51198f32985460063dcfd222bf48fe6e4debf2d71b34fcdfcfb7ca1c.gif" alt="KCSC image">         (4.1-48)

여기서, <img src="../../assets/2912468d45b51471f64a7efd27140001dd46e764b86e52604f742b2f552317fe.gif" alt="KCSC image"> = 기둥 주변의 각 위험단면의 전단철근의 면적

<img src="../../assets/aac24cfe55a4317db7c73dfcb32ebd826d6d1f1b570f7a1e2ddaf989c27bfb5a.gif" alt="KCSC image"> = 전단철근의 반경 방향 간격

<img src="../../assets/1734b0d01b465c552efa3a7b4aa4cb6f0e9fca0fe890e7b510073a7800da3559.gif" alt="KCSC image">= 뚫림전단철근의 유효 설계강도

= <img src="../../assets/5e50572442816bd230dd8d0ecc33212b9914ee676de73882c91a3eea66f73b70.gif" alt="KCSC image">

<img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image"> = 슬래브의 평균 유효깊이(mm)

<img src="../../assets/b082985bfd236f8ae887711bddc0dd0996440f93e01d37764216ae76c920db25.gif" alt="KCSC image"> = 전단철근과 슬래브 평면 사이의 각

(2) 뚫림전단철근의 상세 규정은 4.6.4.4(3)에 규정한다.

(3) 전단철근이 필요하지 않은 위험단면 둘레길이 <img src="../../assets/aab8ed46b7fd74a3bdf6191400d265a7757f0ab13b9a1520f49da29fd30dd85a.gif" alt="KCSC image"> (또는 <img src="../../assets/704efc733063332668cbe2ab1b91967b0f36a37a733cf3211805f5900d0bb3b1.gif" alt="KCSC image">, 그림.4.1-11 참조)는 식 (4.1-49)로부터 계산하여야 한다.

<img src="../../assets/5d127b9a4edb77864a2576490be84876510c59476ce775945196826d75d15f3e.gif" alt="KCSC image">                      (4.1-49)

전단철근의 가장 바깥쪽의 둘레는 <img src="../../assets/aab8ed46b7fd74a3bdf6191400d265a7757f0ab13b9a1520f49da29fd30dd85a.gif" alt="KCSC image"> (또는 <img src="../../assets/704efc733063332668cbe2ab1b91967b0f36a37a733cf3211805f5900d0bb3b1.gif" alt="KCSC image">, 그림.4.1-11 참조) 안쪽으로 <img src="../../assets/6e94b95347420a29fce02e577f2c0b1dcffc9c9de2ed7217e93ca6a4f588a9b7.gif" alt="KCSC image"> 이하의 거리에 위치해야 한다.

(4) 폐합된 수직철근, 굽힘철근 또는 철망 이외 형태의 전단철근의 경우, <img src="../../assets/3780c7206f5a6746cd281e544db9cc8ef68847d58ac9de451496d8c20a38745d.gif" alt="KCSC image">는 실험을 통해 결정한다.

<img src="../../assets/7c53c9084849e2abe23ba62abd4e551e9da5c8e3e8bd8560cec29804c23999b4.gif" alt="KCSC image">

그림4.1-11 내부기둥의 위험단면 둘레길이

#### 4.1.5 스트럿-타이 모델

##### 4.1.5.1 일반

(1) 부재의 응력교란영역의 설계를 위하여 스트럿-타이 모델을 사용할 수 있다.

(2) 스트럿은 부재내의 균등한 압축응력장의 합력선을 나타낸다.

(3) 타이는 철근 또는 강선의 인장응력의 합력을 나타내며, 타이에 대응하는 강재의 위치와 방향이 일치해야 한다.

(4) 절점은 스트럿과 타이가 만나는 점, 스트럿 또는 타이의 방향전환 위치의 구속된 콘크리트 국부 영역을 나타낸다.

##### 4.1.5.2 스트럿

(1) 횡방향 압축응력이 작용하거나, 횡방향 응력이 작용하지 않는 콘크리트 스트럿(󰄤 기둥)의 유효설계강도는 식 (4.1-50)으로 계산할 수 있다.(그림 4.1-12(a) 참조)

<img src="../../assets/3888e9f3d3b6031883639a4c34dccc04b55807d6c4c054fa19fec33677e8ff1f.gif" alt="KCSC image">                    (4.1-50)

다축 압축응력이 작용하는 영역에서는 더 높은 설계강도로 가정하는 것이 적절할 수 있다.

(2) 균열이 발생한 압축 영역의 가상의 콘크리트 스트럿의 설계강도는 횡방향 인장철근에 따라 다음과 같이 정한다.

① 횡방향 인장 철근이 0.4% 미만인 압축영역(그림 4.1-12(b) 참조)

<img src="../../assets/193c28e1443d6b2241fe9d935c42508d7c88732c055915bfb229b9794303ed1c.gif" alt="KCSC image">               (4.1-51)

② 횡방향 철근이 0.4% 이상인 압축영역 (그림 4.1.12(c) 참조)

<img src="../../assets/e914cb2e412aa06d05e02773bee28d5350ea6322b4e286aa7aba88440521bb48.gif" alt="KCSC image"> : <img src="../../assets/dc640b20b1e103d0464253184038d6e7472fe88883deb7f309b2dce0203675fa.gif" alt="KCSC image">          (4.1-52)

<img src="../../assets/2b0d7afc555b3ff590b2c4155bf55d2bb679d5b9eb14fb82b650abde2489585c.gif" alt="KCSC image"> : <img src="../../assets/1029384f49a1fce2883038a5b9975789696eca9c55f50d290d16c51b9f1a2c78.gif" alt="KCSC image">       (4.1-53)

<img src="../../assets/27b4cb1b88cbed4ef47b3ce9d4ce75c1d2678f3f079528cdad2b4e3e0884785e.gif" alt="KCSC image"> : <img src="../../assets/ebbc1f6d5848006a9de158845abc5d0a1fd906825d4460aecba5056048c14b57.gif" alt="KCSC image">         (4.1-54)

여기서, <img src="../../assets/d1ff872b574c0addb8453c31a117742c80b0b227145a4998ddb4e994181a6d6e.gif" alt="KCSC image">= 철근이 1방향으로 만 배치된 경우 스트럿과 횡방향 철근 사이의 각도철근이 2방향 이상 배치되면 스트럿에 의해 발생하는 횡방향 응력을 저항하기 위해 철근이 배치되었는지의 여부를 고려하여 각도를 정한다.

(3) 깊은 보와 브래킷과 같이 집중 하중점 사이 영역의 전단 설계 방법이 4.1.2.2와 4.1.2.3에 주어져 있다.

<img src="../../assets/a252dc0b7e9c8c9a23fc9fe0374fe5ad249ad0386cfbd03b646d2035481d4833.png" alt="KCSC image">

그림 4.1-12 콘크리트 스트럿의 종류

##### 4.1.5.3 타이

(1) 타이의 설계강도는 3.2의 일반 철근이나 3.3의 프리스트레싱 강재의 설계 규정에 따른다.

(2) 철근은 절점영역에 적절히 정착되어야 한다.

(3) 병모양 스트럿의 내부에는 횡방향 파열 인장력에 저항할 수 있는 타이를 배치하여야 한다.

##### 4.1.5.4 절점영역

(1) 이 절의 규정은 집중하중이 부재에 작용하나 스트럿-타이 모델에 의해 설계되지 않는 영역에도 적용한다.

(2) 절점영역에 작용하는 힘들은 평형조건을 만족해야 한다. 절점 평면에 직각으로 작용하는 면외 인장력을 고려해야 한다.

(3) 절점력에 저항하는 철근은 충분히 정착되어야 한다.

(4) 절점영역의 크기와 상세는 지압강도의 결정에 크게 영향을 미치므로 스트럿, 타이와 외력의 기하학적 특성을 고려하여 결정하여야 한다.

(5) 절점영역내의 압축응력의 최대설계유효강도 값은 다음과 같이 정할 수 있다.

① 타이가 정착되지 않은 압축 절점(C-C-C 절점, 그림 4.1-13(a) 참조)

<img src="../../assets/05a6e6d4c6a3c0801dcdb44b6f4034ce84815b0a5fd097c7864740cf1d715b80.gif" alt="KCSC image">                (4.1-55)

여기서, <img src="../../assets/970ccb7be9baf313c90741da1c2a0a8e042dd0c407683e8d7e318b0f199db5ab.gif" alt="KCSC image"> 는 <img src="../../assets/fba173716bf4864a5f73cb4177e0cb88a69f6fa8f97d943dbf8f98926819ee0a.gif" alt="KCSC image">, <img src="../../assets/d37a6bff463ba15d53bb5a8edaffd9644e29850b516b2448c3f48c082a9ea793.gif" alt="KCSC image">, <img src="../../assets/e74e73150becba25a2593f814ba54b6906ae3e886d2a6e9d0c395d9d9ea66f1d.gif" alt="KCSC image">중 큰 값이다.

② 한쪽에 정착 타이가 있는 압축-인장 절점(C-C-T 절점, 그림 4.1-13(b) 참조)

<img src="../../assets/e914cb2e412aa06d05e02773bee28d5350ea6322b4e286aa7aba88440521bb48.gif" alt="KCSC image">              (4.1-56)

여기서, <img src="../../assets/970ccb7be9baf313c90741da1c2a0a8e042dd0c407683e8d7e318b0f199db5ab.gif" alt="KCSC image"> 는 <img src="../../assets/549c47ae2a793abcf67480e711d9170ccf8f83973e9a10a299083d19f6be4d22.gif" alt="KCSC image"> 중 큰 값이다.

③ 두 방향으로 정착 타이가 있는 압축-인장 절점(C-T-T 절점, 그림 4.1.-13(c) 참조)

<img src="../../assets/65549ef8806aafac224ac6754a21568a88579da324e0851afdf420254d701b20.gif" alt="KCSC image">              (4.1-57)

(6) 다음과 같은 조건 중에서 적어도 1개의 조건이 적용된다면 (5)에 주어진 설계압축강도는 10% 까지 증가할 수 있다.

① 3축 압축 상태

② 스트럿과 타이 사이의 모든 사잇각이 55°보다 큰 경우

③ 지점과 집중하중에 작용하는 하중은 등분포이며 절점은 스터럽으로 구속될 때

④ 철근이 여러 층 배치된 경우

⑤ 절점이 지압 또는 마찰에 의해 충분히 구속 되었을 때

(7)3축 압축 절점영역에서 3방향 스트럿 모두에 대해 힘의 분배를 안다면 <img src="../../assets/970ccb7be9baf313c90741da1c2a0a8e042dd0c407683e8d7e318b0f199db5ab.gif" alt="KCSC image">는<img src="../../assets/b662b1cc1a8c53e1c577fc64a4cdc0bfeedc81b653d7aed6aed74feb6dbbe55d.gif" alt="KCSC image"> 값 이하로 하여 식 (3.1-43)과 식 (3.1-44)에 따라 검토할 수 있다.

(8) 압축-인장 절점영역의 철근 정착은 절점영역의 시작점에서 시작한다. 예를 들어 지점에서는 정착은 그 내면에서 시작한다.(그림 4.1-13 참조) 정착길이는 전체 절점영역 길이에 걸쳐서 연장해야한다. 어떤 경우에는 철근을 절점영역밖에 정착할 수 있다. 철근의 정착과 굽힘에 대해서는 4.5.4를 따라야 한다.

(9) 3개의 스트럿이 만나는 곳의 평면 압축 절점은 그림 4.1-13(a)에 따라 검토한다. 최대 평균 절점 주응력을 (5)①에 규정된 최대 설계유효강도에 따라 검증하여야 한다.

(10) 철근을 굽힌 곳의 절점영역은 그림 4.1-13(c)에 따라 해석할 수 있다. 이때 스트럿의 압축응력은 (5)③을 기준으로 검증하여야 한다. 굽힘 지름은 4.5.2에 따라야 한다.

<img src="../../assets/a9259176c40375b802efb71d6b5dd70e26af12eabc30098d35050516d44d9172.gif" alt="KCSC image">

그림 4.1-13 절점의 종류

#### 4.1.6 지압부 설계

(1) 부분 영역에 큰 압축력이 작용하는 지압부에서는 콘크리트의 국부적 압축 파괴와 횡방향 파열 인장 한계를 검증하여야 한다.

(2) 등분포 하중이 면적 <img src="../../assets/ba984ef9ff529a879001458221868fca2ff5edec300a7e600bea5302cf59d8c4.gif" alt="KCSC image">에 작용할 경우의 설계지압강도 <img src="../../assets/5f9260f8ce5d007d771d3a6030309e6605e6bd9050e5687dcbb07910d1ae2101.gif" alt="KCSC image">는 식 (4.1-58)로 산정할 수 있다.

<img src="../../assets/e4f85f49513af180d44cd56d1edcc872471cff07bd4486ff90defd12dfee7dee.gif" alt="KCSC image">      (4.1-58)

여기서, <img src="../../assets/ba984ef9ff529a879001458221868fca2ff5edec300a7e600bea5302cf59d8c4.gif" alt="KCSC image"> = 지압력 재하 면적(그림 4.1-14 참조)

<img src="../../assets/a972121c22bd0ed6c9c1ccb8a3bc0eadc87754dd3048c47cef96a0d17ce36143.gif" alt="KCSC image">은 <img src="../../assets/ba984ef9ff529a879001458221868fca2ff5edec300a7e600bea5302cf59d8c4.gif" alt="KCSC image">와 같은 형상을 가지는 최대 설계 분포 면적으로 다음 조건을 만족하여야 한다.

① 하중 작용 방향의 분포 높이는 그림 4.1-14에 보인 조건을 만족하여야 한다.

② 분포 면적 <img src="../../assets/a972121c22bd0ed6c9c1ccb8a3bc0eadc87754dd3048c47cef96a0d17ce36143.gif" alt="KCSC image">의 중심은 재하 면적 <img src="../../assets/ba984ef9ff529a879001458221868fca2ff5edec300a7e600bea5302cf59d8c4.gif" alt="KCSC image">의 중심을 지나는 작용선상에 있어야 한다.

③ 콘크리트 표면에 두개 이상의 압축력이 작용할 때 분포 면적 <img src="../../assets/a972121c22bd0ed6c9c1ccb8a3bc0eadc87754dd3048c47cef96a0d17ce36143.gif" alt="KCSC image">은 겹칠 수 없다.

(3) 설계지압강도 <img src="../../assets/5f9260f8ce5d007d771d3a6030309e6605e6bd9050e5687dcbb07910d1ae2101.gif" alt="KCSC image"> 값은 하중이 재하면에 균등하게 재하되지 않거나, 높은 전단력이 작용하는 경우 감소시켜야 한다.

<img src="../../assets/22ec351ebaf2069835592335ab8246be9f399ed7a79fea267066e8a724b2e1e6.gif" alt="KCSC image">

그림 4.1-14 부분 재하 영역의 설계 분포 면적

#### 4.1.7 겹판요소 모델

##### 4.1.7.1 판요소 설계

(1) 평면 요소의 중심면에 작용선이 포함되는 면내력 만이 작용하는 면요소를 판요소라고 하며 그림 4.1-15와 같이 종방향 축력, 횡방향 축력과 면내 전단력이 있다.

<img src="../../assets/4b1f80c6c7ec71b68ce7e6730b9c9980bc17cce2b5c29bc2f61691c47c8e8433.gif" alt="KCSC image">

그림 4.1-15 면내력이 작용하는 철근콘크리트 판요소와 응력

(2) 철근콘크리트 판요소를 설계할 때, 종방향과 횡방향 축에 일치하게 직교 2방향으로 배치한 철근의 콘크리트 단면적에 대한 비를 각각 <img src="../../assets/ba0bb50ea8e7f2fb8fc2f198d293f1a01dd8e85c49cf63329f2cec53c0305f03.gif" alt="KCSC image">과 <img src="../../assets/530a8a6ccebfa123861f40e1bec9fdb6a826976dce46e5fc54aa4f9196e74492.gif" alt="KCSC image">이라면, 계수하중에 의해 유발된 철근과 콘크리트의 응력은 아래 식을 만족하여야 한다.

<img src="../../assets/00cd5e6fa0e9a42f80485588711faa7d294fca7ded54f9bbc6b4fd1353ac4f4d.gif" alt="KCSC image">               (4.1-59)

<img src="../../assets/38b64a911daa49bd657deef48fb5e805c8d6f4af6192bab09cdd32c2081a438f.gif" alt="KCSC image">               (4.1-60)

<img src="../../assets/b79f9a7666b7ee82162b64fca1c25a936017a66955ef58592c3b70253510c18e.gif" alt="KCSC image">            (4.1-61)

여기서, <img src="../../assets/e40069e8a5be1a54f6593d8d13aad91b9dd0af594224b8becaefb1e7d6d6c520.gif" alt="KCSC image">과 <img src="../../assets/3dd85821fefaf8aeb27dccb5bea4990acdb2022d202b01c92c909f7a9c86e6a9.gif" alt="KCSC image">= 각각 요소의 종방향과 횡방향으로 작용하는 법선응력(인장+)

<img src="../../assets/2cc435c38208d6d48e0394295417dfb87ab947caaa20c7407faa215d10deb518.gif" alt="KCSC image"> = 요소에 작용하는전단응력

<img src="../../assets/0513da2993933b64a88e5fdcf5c5e377092b2595ca81fa064c7cae335ade6e84.gif" alt="KCSC image"> = 콘크리트 스트럿에 유발된 압축응력

<img src="../../assets/d2ab9c8e67a5f298db52ea78d23bc024c759f1750c9296b503b41aec35c2c41a.gif" alt="KCSC image"> = 스트럿의 최대 유효 압축강도

<img src="../../assets/a048ad3ef571f326175572016ff4343fe161191529169f6ab0b81217f7533f37.gif" alt="KCSC image">과 <img src="../../assets/a1cd184b5732c4888430b4794b336f532aa362ed42ba3c5b22b0606421eb6eff.gif" alt="KCSC image"> = 균열면에서 각각 종방향과 횡방향으로 유발된 철근 응력

<img src="../../assets/9da6aaa3ea0526a6f31e410da47dd14d006486ae8911790748f10cbaf2b31270.gif" alt="KCSC image">과 <img src="../../assets/55c8d8f08d5256969e9523cd69ec082156dfb4f29da0dfe3c9074269980100fe.gif" alt="KCSC image"> = 각각 종방향 철근과 횡방향 철근의 항복응력

<img src="../../assets/d1ff872b574c0addb8453c31a117742c80b0b227145a4998ddb4e994181a6d6e.gif" alt="KCSC image">는 종방향 축(철근)에 대한 스트럿의 경사각이다.

(3) 콘크리트 판요소는 소성이론의 하한해를 적용하여 설계할 수 있다.

(4) 콘크리트의 기준강도가 50 MPa 이하이며, (3)의 규정에 따라 설계자가 설계에 사용한 경사각과 주응력 방향각과의 차이가 있다면 식 (4.1-61)의 검증에 사용하는 스트럿의 최대 유효강도는 식 (4.1-62)와 같이 감소시킨 값이어야 한다.

<img src="../../assets/2a1689c6240ce2986e2aa3ba2d5fb4abd648061dd5a99d31d13f8fd76b497fad.gif" alt="KCSC image">              (4.1-62)

여기서, <img src="../../assets/d1ff872b574c0addb8453c31a117742c80b0b227145a4998ddb4e994181a6d6e.gif" alt="KCSC image"> = 소성이론 하한해를 적용할 때 사용한 경사각

<img src="../../assets/4d43ffc7c3103849054b67cff915a1024a05d985992562b828e16d94c679357d.gif" alt="KCSC image"> = 작용하중에 의해 탄성 이론으로 계산한 응력 상태의 주응력 경사각

<img src="../../assets/961d5bc8417d7edb3c1ad14805d9ae2bf9ab202eca735d3db5be82d09f26f766.gif" alt="KCSC image"> = 식 (4.1.12)에 정의된 콘크리트 압축강도 유효계수

현저한 유효 강도 감소를 방지하기 위해 경사각의 차이 <img src="../../assets/4f5c46da72037f3cdca93d7fde95cc28280e022d4b7ed8371d5bcc4ff4556a14.gif" alt="KCSC image">는 극한한계상태에서는 15° 이하로, 사용한계상태 검증에서는 5°이하로 제한하여야 한다.

(5) 극한한계상태에서 두 방향 철근이 모두 항복강도 이하일 경우에는 철근의 응력 크기에 따라 콘크리트 스트럿의 최대 유효강도를 <img src="../../assets/2e3c5a3ff262c9a6e971a2316c93dfbaeff63af0d38ba5ccaf5832941ee58aa2.gif" alt="KCSC image">와 <img src="../../assets/9229bb861b4537b1bd80adbf962609898a01610c7f186eba7b1a1d2bbab45532.gif" alt="KCSC image"> 사이의 값을 갖도록 다음 식으로 정하여야 한다.

<img src="../../assets/e0dda1c8ec07356aaf5e7403c11bbc116e64a3aa581baedb746f4042f7fcee00.gif" alt="KCSC image">            (4.1-63)

여기서, <img src="../../assets/93c0777edcb49b4ee8b3669f43ea3d569ac7821941a5c79279f64396bf8d3074.gif" alt="KCSC image">는 종방향과 횡방향 철근 응력 중에서 큰 값이다.

(6) 판요소가 2축 압축상태이며 전단응력 <img src="../../assets/2cc435c38208d6d48e0394295417dfb87ab947caaa20c7407faa215d10deb518.gif" alt="KCSC image">가 작용하는 경우의 콘크리트 스트럿 최대 유효강도는 식 (4.1-64)로 정하여야 한다.

<img src="../../assets/dc2be1b68844fcd506c7fc898faef8004b327034b657979c22e9a7b871dd10f5.gif" alt="KCSC image">              (4.1-64)

여기서, <img src="../../assets/cacdc13f9dbb664aaa5b3b4b40f1acecb7df10aa55bc958b9044882223e70a63.gif" alt="KCSC image">과 <img src="../../assets/2a3c98ba9510d776d4d33b73364852668f6ff62179ae369717cac4ebe5dc1096.gif" alt="KCSC image">는 주응력으로 모두 압축 응력이어야 하며, 콘크리트의 기준강도가 50MPa 이하인 경우일 때에 유효하다.

##### 4.1.7.2 쉘요소 설계

(1) 면내력과 동시에 면외력이 작용하는 면요소를 쉘요소라고 하며, 이 절의 규정에 따라 설계하여야 한다.

(2) 쉘요소는 두께 방향의 각 깊이 마다 균열 발생 여부를 먼저 파악하여 설계하여야 한다.

① 만약 극한한계상태에서 전 깊이에 걸쳐 비균열 상태이면, 압축주응력이 설계압축강도보다 작다는 것에 대한 검증만 필요하다.

② 만약 극한한계상태에서 균열이 발생한다면 쉘요소의 설계와 검증에 겹판요소 모델을 적용하여야 한다.

(3) 겹판요소 모델에서는 그림 4.1-16에 나타낸 것과 같이 쉘요소를 세 개의 층으로 분할하여서 양 바깥 층은 모든 면내력과 휨모멘트에 대해 저항하고, 중앙의 핵판은 면외 전단력만을 저항한다고 간주한다. 각 판의 두께는 반복법에 의해 검증하여 결정하여야 한다.

<img src="../../assets/752471bbc89174c2706ac76b8154b90cb64cec316730b529419c03505ae45da3.gif" alt="KCSC image">

그림 4.1-16 쉘요소를 겹판요소로 변환

(4) 면외 전단력을 저항하는 핵판의 설계는 4.1.2에서 규정한 보의 전단설계 방법에 따라 수행하여야 한다.

(5) 그림 4.1-16에 나타낸 셀요소의 단위폭당 면내 전단력 <img src="../../assets/93f79771d8d2b932cc010aa2f47d6acec86afc8224cd55d39ee7d1698c181989.gif" alt="KCSC image">, 면외 전단력 <img src="../../assets/449f9c482feb2ec3e1dd910f038c91c5484eea1ab0864685ced512b8eb71b466.gif" alt="KCSC image">, 면내 종방향 축력 <img src="../../assets/16c22cc0240baa917b78d26bfae8b897f5abb59bd2784fdc8e463427a8444dc7.gif" alt="KCSC image">과 횡방향 휨모멘트 <img src="../../assets/9bbb4d29b90a0fc43a4fa602d1faffe531964c0e492090725191d96868e9fe8e.gif" alt="KCSC image">가 작용할 때, 양 바깥 판은 아래 식으로 산정한 면내 응력이 작용하는 판으로 간주하여 설계할 수 있다.

∙ 판-1의 전단응력：      <img src="../../assets/20ae1b2bd18e6285b37c867c8596ab59dd66b8ce11ac6ba9a40b623a6b01c4be.gif" alt="KCSC image">                 (4.1-65)

∙ 판-2의 전단응력：      <img src="../../assets/2992dc31f0d015413de430aba7e3238bedea79d36ca527aa3b49daa7c32537b9.gif" alt="KCSC image">                 (4.1-66)

∙ 판-1의 종방향 압축응력：<img src="../../assets/eec461fa43d8230e633813325416f56be96acc8c3fab9ee6dd5db5f378e4b5a6.gif" alt="KCSC image">               (4.1-67)

∙ 판-2의 종방향 압축응력：<img src="../../assets/d25a2d41ed9ebf6bf302c9b6fe4f41ec5a7dc702c44920d4564c4e2741bd83b2.gif" alt="KCSC image">                (4.1-68)

∙ 판-1의 횡방향 압축응력：<img src="../../assets/0eed7b1dc890aae2760011135205e64b6935c40704ed59750abd7c7c27fbfadd.gif" alt="KCSC image">            (4.1-69)

∙ 판-2의 횡방향 인장응력：<img src="../../assets/a720a91aa69ebf2e1df08de89f67a147e7068878ff75ba4e305674057689d058.gif" alt="KCSC image">            (4.1-70)

여기서, <img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image">는 쉘요소의 두께이고, <img src="../../assets/7b855df7a8b732df771ee355cb80d2ba5cf796d3b62c790afb4ff1e751c0f3f6.gif" alt="KCSC image">와 <img src="../../assets/dfcc48516fa5c3c8aa6e77bdf23faf5aa72d99c94a25e04260e7f1253cdec107.gif" alt="KCSC image">는 각 판의 두께이다.

(6) (5)에서 산정한 면내력이 작용하는 상층과 하층의 최적의 두께는 4.1.7.1의 설계 방법을 반복 수행하여 결정할 수 있으며, 두 층의 경사각을 다르게 설정하여 설계해도 좋다.

### 4.2 사용한계상태

#### 4.2.1 일반

##### 4.2.1.1 적용 범위

4.2는 콘크리트 교량 구조물과 그 부대시설을 구성하고 있는 부재가 충분한 기능을 발휘할 수 있도록 사용 중의 응력 한계, 균열폭 제한 및 처짐 제한에 관련된 사용한계상태의 검증에 관한 규정을 다룬 것이다.

##### 4.2.1.2 노출 환경과 한계 기준

(1) 교량과 그 부대시설의 구성 요소는 표 4.2-1에 정해진 노출 환경으로 구분하여 설계하여야 한다. 부재에 발생하는 균열폭은 노출 환경 상태에 따라 정해진 한계 균열폭을 초과하지 않아야 한다.

(2) 교량 구조물과 그 부재의 소요 사용 성능을 확보하기 위해서는 이 절에서 정한 노출 환경에 따른 응력과 균열폭 제한 규정을 시공 중인 임시 상황뿐만 아니라 운용 중인 정상 상황에서 예측되는 적합한 하중조합에서 적용하여야 한다.

(3) 부재 설계에 적용하는 영(0)응력과 균열폭 한계 기준은 표 4.2-2에 주어진 값으로 하여야 한다. 이 표에 주어진 영응력 한계 기준과 균열폭 한계 기준을 동시에 만족시키도록 설계하여야 한다. 여기서 영응력 상태란 인장측 연단 콘크리트가 압축인 상태를 의미한다.

<table>
<caption>
표 4.2-1 노출 환경에 따라 요구되는 최소 설계 등급
</caption>
<tbody>
<tr>
<td rowspan="2">
노출 환경</td>
<td colspan="4">
최소 설계 등급</td>
</tr>
<tr>
<td>
포스트 텐션</td>
<td>
프리 텐션</td>
<td>
비부착 프리스트레싱</td>
<td>
철근콘크리트</td>
</tr>
<tr>
<td>
건조 또는 영구적 수중 환경 (EC1)</td>
<td>
D</td>
<td>
D</td>
<td>
E</td>
<td>
E</td>
</tr>
<tr>
<td>
부식성 환경 (습기 또는 물과 장기간 접촉 환경; EC2, EC3, EC4 )</td>
<td>
C</td>
<td>
C</td>
<td>
E</td>
<td>
E</td>
</tr>
<tr>
<td>
고부식성 환경 (염화물 또는 해수에 노출된 환경; ED1, ED2, ED3,ES1, ES2, ES3) </td>
<td>
C </td>
<td>
B</td>
<td>
E</td>
<td>
E</td>
</tr>
</tbody>
</table>

<table>
<caption>
표 4.2-2 설계 등급에 따른 사용 한계값
</caption>
<tbody>
<tr>
<td rowspan="2">
설계 등급</td>
<td colspan="2">
한계상태 검증을 위한 하중조합</td>
<td rowspan="2">
한계균열폭(㎜)</td>
</tr>
<tr>
<td>
영(0)응력 한계상태</td>
<td>
균열폭 한계상태</td>
</tr>
<tr>
<td>
A</td>
<td>
사용하중조합-I </td>
<td>
-</td>
<td>
-</td>
</tr>
<tr>
<td>
B</td>
<td>
사용하중조합-III/IV</td>
<td>
사용하중조합-I</td>
<td>
0.2</td>
</tr>
<tr>
<td>
C</td>
<td>
사용한계상태 하중조합-V</td>
<td>
사용하중조합-III/IV</td>
<td>
0.2</td>
</tr>
<tr>
<td>
D</td>
<td>
-</td>
<td>
사용하중조합-III/IV</td>
<td>
0.3</td>
</tr>
<tr>
<td>
E</td>
<td>
-</td>
<td>
사용한계상태 하중조합-V</td>
<td>
0.3</td>
</tr>
</tbody>
</table>

#### 4.2.2 응력 한계

##### 4.2.2.1 기본 사항

(1) 구조물의 정상적 기능 발휘에 영향을 주는 균열 또는 큰 크리프 변형을 방지하기 위해 콘크리트의 압축응력의 크기를 제한하여야 한다.

① 유효 프리스트레스와 사용한계상태 하중조합-V에 의한 콘크리트 압축응력이 <img src="../../assets/af3596ec7b4478f24d35efbcdf5d646b5cd4e6ac5e2dfe6f5c38311b4100b467.gif" alt="KCSC image">를 초과하지 않아야 한다.

② 유효 프리스트레스와 사용하중조합-I에 의한 콘크리트 압축응력이 <img src="../../assets/3e943b6c90f236e0be3c039583812555ca367343e914a5545ec9e991e2a14c59.gif" alt="KCSC image">를 초과하지 않아야한다. 또한 부재를 제작하고 운반하는 시공 상황에서도 콘크리트 압축응력은 <img src="../../assets/3e943b6c90f236e0be3c039583812555ca367343e914a5545ec9e991e2a14c59.gif" alt="KCSC image">를 초과하지 않아야 한다.

(2) 철근의 비탄성 변형을 방지하고 부재의 과도한 균열 또는 변형을 방지하기 위해 철근과 강재의 응력은 다음과 같이 제한하여야 한다.

① 사용하중조합-I에 의해 유발된 보통 철근의 인장응력은 <img src="../../assets/944f93aced477c89d6c33c15d7a0f2ba15863e6c2db691e5727519c3bead1436.gif" alt="KCSC image">를 초과하지 않아야 한다.

② 유효 프리스트레스와 사용한계상태 하중조합-V에 의한 프리스트레스 강재의 응력은 <img src="../../assets/03f0598d3448dc4169cd455fee5fdf6865a0e8e8d028e9a19afca53848e36f36.gif" alt="KCSC image">를 초과하지 않아야 한다.

##### 4.2.2.2 응력 계산 방법

(1) 4.2.2.1에서 명시된 한계 응력을 검증하기 위해서는 다음의 가정을 적용하여 응력을 계산하여야 한다.

① 사용하중조합-I 상태에서 비균열 단면 해석으로 계산한 콘크리트 최대 인장응력이 콘크리트 기준인장강도 미만이면 비균열 단면으로, 초과한 곳은 균열 단면으로 간주한다.

② 비균열 단면이 사용된 곳에는 모든 콘크리트 단면이 유효하며 철근과 콘크리트는 모두 인장과 압축에서 선형탄성이라 간주한다.

③ 균열 단면이 사용된 곳에는 콘크리트는 인장력에 저항할 수 없으며 압축에서 탄성이라고 간주한다.

④ 고정하중과 활하중의 비에 따라 추정한 10에서 15 사이의 탄성계수 비를 사용하여 시간 의존적인 크리프에 의한 장기 영향을 반영할 수 있다.

⑤ 변형이 구속되어 발생한 내력에 의하여 유발되는 철근의 인장력을 제한하기 위하여 4.2.3.2에서 정한 최소철근량을 배치하여야 한다.

#### 4.2.3 균열

##### 4.2.3.1 일반 사항

(1) 구조물의 기능과 내구성을 손상시키거나 또는 외관상 수용할 수 없을 정도의 균열폭은 제한하여야 한다. 발생 가능 균열의 폭은 구조물의 기능과 환경을 고려하여 표 4.2-2에서 규정한 한계균열폭을 초과하지 않아야 한다.

(2)4.2.3.4의 규정에 따라 균열폭을 직접 계산할 수 있다. 간접적인 간단한 대안으로 4.2.3.3의 규정에 따라 철근의 지름 또는 간격을 제한하는 방법을 적용할 수 있다.

(3) 부식성 환경과 고부식성 환경에 노출된 프리스트레스트 부재의 인장 연단에서 균열 발생을 허용하지 않는다.

(4) 균열이 구조물의 기능을 손상 시키지 않는 경우에는 균열폭을 제한하지 않아도 된다.

(5) 비부착 긴장재만이 배치된 프리스트레스트 부재에는 철근콘크리트 부재의 요구조건을 적용하며, 비부착 긴장재와 부착 긴장재가 혼합되어 배치된 부재는 부착 프리스트레스트 부재의 요구조건을 적용하여야 한다.

(6) 간접적으로 균열폭을 제한하기 위해 표 4.2-4와 표 4.2-5에서 주어진 기준은 프리스트레스트 부재에서는 0.2mm, 철근콘크리트 부재에서는 0.3mm 한계균열폭을 만족시키기 위한 기준이다.

##### 4.2.3.2 최소철근량

(1) 인장응력이 유발되는 영역으로 균열제어가 필요한 부재에는 최소철근량을 배치하여야 한다. 이때 소요 최소철근량은 균열 직전의 콘크리트 인장력과 균열 직후의 철근 인장력이 같다는 평형조건으로 산정할 수 있는데, 철근 인장응력은 항복응력이나 필요 시 항복응력 보다 낮은 응력을 허용할 수 있다.

(2) 상세 계산에 의해 보다 작은 최소 철근량이 요구되지 않을 경우, 콘크리트 인장 영역 내의 소요 최소 철근량 <img src="../../assets/ba770211a1a11f831ebce04d5048ba9fb5f4992d63095c6c9bb3338416ef6054.gif" alt="KCSC image">은 식 (4.2-1)로 산정하여야 한다.

<img src="../../assets/741634fd11bf0fb26649a2fef9666e71326e31fc29247e1f81722fa561a1d72e.gif" alt="KCSC image">                     (4.2-1)

여기서, <img src="../../assets/d79d99134eeeda0517a320027f852aeef20335f3f510988ee5f7a7333e1f2bc2.gif" alt="KCSC image"> = 첫 균열 발생 직전 상태에서 계산된 콘크리트의 인장 영역 단면적
  <img src="../../assets/382d125b9576737c413eadce8fb381cfe1637b0335d60413f4ebd5dfb77cacac.gif" alt="KCSC image"> = 첫 균열 발생 직후에 허용하는 철근의 인장응력
  <img src="../../assets/da00b8c7133c5ff367faf228767183223ce0eb4f87f3c26c0e19d58467d1f824.gif" alt="KCSC image">= 첫 균열이 발생할 때 유효한 콘크리트 인장강도
  <img src="../../assets/a79fb4905f06682cabfb8f9f967501e5f8f64d5ef2afabb12ad11ade51978b35.gif" alt="KCSC image"> = 균열 발생 직전의 단면 내 응력 분포 상태를 반영하는 계수

= 1.0 : 순수인장을 받는 경우

<img src="../../assets/e701c7a6f0b37256f77a5822239d435b680609beace28ac301b426a411772192.gif" alt="KCSC image"> : 휨과 축력을 받는 부재 복부

<img src="../../assets/c07da9a6b905bf57483778aa48ad6d3430e03be7e34e3f382e1a39d159634e5b.gif" alt="KCSC image"> : 박스형이나 T형 단면 부재 플랜지

<img src="../../assets/333afaacaccb8119bc6608627f4b14451bb2229e790d9f0e7feb053637315a78.gif" alt="KCSC image"> = 단면에 작용하는 평균 법선응력(=<img src="../../assets/36d41fbdae2d0183a5d588c25d2681d430203dcca8241b1f35887be321a50c3f.gif" alt="KCSC image">)

<img src="../../assets/5ee803ca2aed2928cb6d591094f4c70a937ac51625f2309b7a318fff3702d400.gif" alt="KCSC image"> = 단면에 작용하는 축력(압축이 +)

<img src="../../assets/33ed96b55a4f526d611c0efeebb44560656dcc8b14592b1e547066eecaf26294.gif" alt="KCSC image"> = 단면 기준 깊이

<img src="../../assets/54d60ee69e947904f21adfe3e60ba692355062c2adfa5eff737ea10e5e3ddf2e.gif" alt="KCSC image">: <img src="../../assets/3622bb18f401b0eef628c0552e59581319f8b6047901a9dac6d1e76193540bbe.gif" alt="KCSC image">m 일 때

<img src="../../assets/b428e7bf0b9d239cfc248deb7f968b91dbf2c85dd38f391c45ad3dd3a0f1da41.gif" alt="KCSC image">m : <img src="../../assets/6829cefe595454ed91ff4c0e2474ec3bb32fdcccbfb28c6fdb963c08103a5f07.gif" alt="KCSC image">m 일 때

<img src="../../assets/9a6a527a90999a48958ed5a089f4239a126134b3f4e71f107816470845496f7b.gif" alt="KCSC image"> = 축력이 응력 분포에 미치는 영향을 반영하는 계수

= 1.5 :축력 <img src="../../assets/e260f060d78a68794812a64e6dd43d691f34f98a5005b9e3c2cabc7ab4e783d2.gif" alt="KCSC image">가 압축력일 때

=<img src="../../assets/0ac5074792c1f65cdef6103c614da0da7b417c70d8cf938b3d4945ff09b14cf1.gif" alt="KCSC image"> :축력 <img src="../../assets/5ee803ca2aed2928cb6d591094f4c70a937ac51625f2309b7a318fff3702d400.gif" alt="KCSC image">가 인장력일 때

<img src="../../assets/2f10af30e03a1a54b05c29d72aab30fd5bd723f0c4817ea85825979e8ab70811.gif" alt="KCSC image">= 플랜지에 균열이 처음 발생하기 직전에 부재 전 단면에 작용하는 휨모멘트와 축력으로 계산한 플랜지의 인장력

<img src="../../assets/1df557d14ddd06dd77465ff1a204c67fe4c3c67e2a0057f1651280aace506bd2.gif" alt="KCSC image"> = 간접하중영향에 의해 부등 분포하는 응력의 영향을 반영하는 계수

= 1.0 : 단면 깊이 또는 복부 폭을 포함한 플랜지 너비가 300mm 이하일 경우

= 0.65 : 단편 깊이 또는 복부 폭을 포함한 플랜지 너비가 800mm 이상일 경우

중간값은 위 두 값 사이를 보간하여 사용할 수 있다.

(3) 부착된 프리스트레스 긴강재 중심으로부터 거리 150mm 이내의 사각형 단면 내에 필요한 최소 철근량은 <img src="../../assets/64b45d1406a5e8d1fb2cdc935ae0c43e3a25ae3a2c3ec1211e5fc442752b85c3.gif" alt="KCSC image">만큼 감소시킬 수 있다. 여기서 <img src="../../assets/5995260d24d140908555856b5f385fbe53fe1464f8e7e7e300bb91e2d4490c8a.gif" alt="KCSC image">는 프리스트레스 긴강재의 단면적이고, <img src="../../assets/b0489eae02d382d29e2fb34175d132d1a8ef2b1d09a3d5ca451c85070a5d4380.gif" alt="KCSC image">은 철근과 긴장재의 부착특성 및 지름의 차이에 따른 영향을 반영하기 위한 계수로 다음과 같이 계산한다.

<img src="../../assets/3e655491c897aa42191e18ee7d40431ac8ecf033bb748f4f7d33bf7056d9df3e.gif" alt="KCSC image">                      (4.2-2)

여기서, <img src="../../assets/ac5026613a1e671e8e42a2cd874ba47639253cda9318b6f6a7587fe55488c6e7.gif" alt="KCSC image">  = 표 4.2-3에 주어진 철근과 프리스트레싱 강재의 부착강도 비, <img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">가 50MPa과 70MPa 사이의 경우에는 직선보간한 값

<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">  = 철근 지름

<img src="../../assets/c894513c8ea68fcb4858310d7bcfa6788e9738425c0b205c8bedad5981f33532.gif" alt="KCSC image"> = 프리스트레싱 강재의 등가지름

= <img src="../../assets/237fe96dfea429474319e44dccf0edd873924dbe708bf7a4636a4bdb30044455.gif" alt="KCSC image"> : 다발 프리스트레싱 강재

= <img src="../../assets/826e1c506073f08301a40f778baab29f4b6c39c68f75f31821ae26ab8baa069c.gif" alt="KCSC image"> : 7연선 1가닥

= <img src="../../assets/4559c2b92b5072b72080fafb0e2a8d0a28c4221cee91c2917e38812b052f3935.gif" alt="KCSC image"> : 3연선 1가닥

철근은 사용되지 않고 프리스트레싱 강재만 사용된 경우에는 <img src="../../assets/84b7606492492c40ead35aae39f9587902f733ef341ff71fa8764c2526229216.gif" alt="KCSC image">의 값을 1.0으로 계산한다.

(4) 유효 프리스트레스와 사용하중조합-I에 의해 콘크리트가 압축 상태에 있으면, 프리스트레스트 부재의 단면에는 최소 철근량이 필요하지 않다.

<table>
<caption>
표 4.2-3 철근에 대한 프리스트레싱 긴강재의 부착강도 비 <img src="../../assets/9d8e8d2a42b7c6047b2a51f13b4f6a9befa291a3298e27fb3e9d7dbf5582eebf.gif" alt="KCSC image">
</caption>
<tbody>
<tr>
<td rowspan="3">
PC 강재</td>
<td colspan="3">
부착강도 비 <img src="../../assets/561e52fa9450850ae185b9f981ca44f70b10e2c13e730cf9f7b68b534693e419.gif" alt="KCSC image"></td>
</tr>
<tr>
<td rowspan="2">
프리텐션 강재</td>
<td colspan="2">
부착된 포스트텐션 강재</td>
</tr>
<tr>
<td>
<img src="../../assets/0d07df898f7e3ccd042701e28fd8aebf7a47a4dfe1d90024ae16646e8154d219.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/6b755f218b598b7b59f996f74121e4b390a959215d4deb97e75521cdacf4d6fa.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
원형강봉과 강선</td>
<td>
사용되지 않음</td>
<td>
0.3</td>
<td>
0.15</td>
</tr>
<tr>
<td>
강연선</td>
<td>
0.6</td>
<td>
0.5</td>
<td>
0.25</td>
</tr>
<tr>
<td>
이형 강선</td>
<td>
0.7</td>
<td>
0.6</td>
<td>
0.3</td>
</tr>
<tr>
<td>
이형 강봉</td>
<td>
0.8</td>
<td>
0.7</td>
<td>
0.35</td>
</tr>
</tbody>
</table>

##### 4.2.3.3 간접 균열 제어

(1) 균열이 직접하중에 의해 주로 발생하는 부재에서 4.2.3.2의 규정에 따라 최소 철근량 조건을 만족하고, 배치된 철근이 표 4.2-4의 최대 지름과 표 4.2-5의 최대 철근간격 중의 하나를 만족한다면 균열폭이 허용 한계값 이내에 있다고 간주할 수 있다. 이때 철근 응력은 적합한 하중 조합과 균열 단면을 기준으로 계산하여야 한다.

(2) 균열이 간접하중인 변형 구속에 의해 지배적으로 발생하는 부재에서 4.2.3.2의 규정에 따라 최소 철근량 조건을 만족하고, 적합한 하중 조합과 균열 단면을 기준으로 계산한 철근 응력에서 표 4.2-4에 주어진 지름을 초과하지 않는 철근을 배치했을 때, 균열폭이 허용 한계값 이내에 있다고 간주할 수 있다.

<table>
<caption>
표 4.2-4 균열 제어를 위한 최대 철근 지름
</caption>
<tbody>
<tr>
<td rowspan="2">
철근 응력*
(MPa)</td>
<td colspan="2">
최대 철근 지름 (mm)</td>
</tr>
<tr>
<td>
철근
콘크리트</td>
<td>
프리스트
레스트</td>
</tr>
<tr>
<td>
160
200
240
280
320
360</td>
<td>
32
25
16
14
10
8</td>
<td>
25
16
13
8
6
5</td>
</tr>
</tbody>
</table>

<table>
<caption>
표 4.2-5 균열 제어를 위한 최대 철근 간격
</caption>
<tbody>
<tr>
<td rowspan="2">
철근 응력*
(MPa)</td>
<td colspan="3">
최대 철근 간격 (mm)</td>
</tr>
<tr>
<td>
철근콘크리트 순수휨 단면</td>
<td>
철근콘크리트 순수인장 단면</td>
<td>
프리스트레스 콘크리트 단면</td>
</tr>
<tr>
<td>
160
200
240
280
320
360</td>
<td>
300
250
200
150
100
50</td>
<td>
200
150
125
75
-
-</td>
<td>
200
150
100
50
-
-</td>
</tr>
</tbody>
</table>

(3) 깊이가 1,000 mm 이상인 보에서 주철근이 단면의 인장영역 일부에 집중 배치된 경우,복부 측면의 균열을 제어하기 위한 표피철근을 배치하여야 한다. 이 철근은 주인장 철근 위치에서부터 중립축 위치까지 균등 분포시켜야 하며, 배치 철근량은 식 (4.2-1)에서 <img src="../../assets/7e4d7f87444f2a286974c1b2cc23931007721677834ac56211bc65704f661212.gif" alt="KCSC image">는 0.5이며 <img src="../../assets/93c0777edcb49b4ee8b3669f43ea3d569ac7821941a5c79279f64396bf8d3074.gif" alt="KCSC image">는 <img src="../../assets/1267fee7aedde30997a0c9a52e747743230ba64fdee6ec56352921d420085c67.gif" alt="KCSC image">를 취하여 계산한 값 이상이어야 한다. 적정한 철근 지름과 간격은 순수 인장 상태로 가정하여 표 4.2-4와 표 4.2-5로부터 구할 수 있으며, 이 표피철근량의 절반은 주인장철근 역할을 한다고 간주할 수 있다.

(4) 응력이 급변하는 단면에는 큰 균열이 발생할 위험이 특히 크다는 것에 주의하여야 하며, 균열폭을 최소화할 수 있는 조치를 강구하여야 한다.

(5) 콘크리트 교량 상부 구조의 복부에서 균열 제어는 복부에서의 주응력과 유효인장강도를 계산하여 수행하여야 한다. 2축 응력 상태에 있는 거더 복부의 유효인장강도 <img src="../../assets/0ca3cd63e62b7bc0554f0f5e34b271a371011e2c8c219ba3c33548dc02a62137.gif" alt="KCSC image">는 다음 식으로 산정한다.

<img src="../../assets/9f619384f5f77822ce1c85e50c0a6602e8fcfbde789b0428b63c320e20077cce.gif" alt="KCSC image">                   (4.2-3)

여기서, <img src="../../assets/2a3c98ba9510d776d4d33b73364852668f6ff62179ae369717cac4ebe5dc1096.gif" alt="KCSC image">는 주압축응력으로(압축일 경우 +) <img src="../../assets/e82ac4e5a76ffe7f66bba9d19703e16237b0a39692a821418cd576cea64e059c.gif" alt="KCSC image">이어야 한다. 만약 동반하는 주인장응력 <img src="../../assets/cacdc13f9dbb664aaa5b3b4b40f1acecb7df10aa55bc958b9044882223e70a63.gif" alt="KCSC image">이 <img src="../../assets/0ca3cd63e62b7bc0554f0f5e34b271a371011e2c8c219ba3c33548dc02a62137.gif" alt="KCSC image">보다 작으면 비균열 상태로 판별할 수 있으며, 이때는 최소 철근량을 표 4.2-4와 표 4.2-5에 따라서 계산하여 종방향으로 배치하여야 한다. 만약 동반하는 주인장응력 <img src="../../assets/cacdc13f9dbb664aaa5b3b4b40f1acecb7df10aa55bc958b9044882223e70a63.gif" alt="KCSC image">이 <img src="../../assets/0ca3cd63e62b7bc0554f0f5e34b271a371011e2c8c219ba3c33548dc02a62137.gif" alt="KCSC image">보다 크면 복부 균열이 발생한 상태이며, 4.2.3.3과 4.2.3.4의 규정에 따라 균열폭을 제어하여야 한다.

(6) 상이한 철근 지름을 혼합하여 사용한 단면에서는 평균 지름 <img src="../../assets/c13b840fd05a25a3093c6c6b65795ff05962d5953fe4d4339e194b6fd7c569dc.gif" alt="KCSC image">를 사용할 수 있다. 다발철근을 사용한 경우에는 실제 지름 대신에 등가지름을 사용할 수 있다.

(7) 2중선 용접철망을 사용한 경우에는 한 가닥의 철선 지름을 사용할 수 있다.

##### 4.2.3.4 균열폭 계산

(1) 균열 발생 후의 모든 하중 단계에서 설계 균열폭은 식 (4.2-4)로 산정할 수 있다.

<img src="../../assets/be7dc354de6ab3020a2ad77b3f3c241abe230e57365c6bfd9a719a5ca1b39bc2.gif" alt="KCSC image">                    (4.2-4)

여기서, <img src="../../assets/748bb108c72cc82204b083a8e8cb0b9c541bcd2e7be22b0d1c8c2c30017f2d13.gif" alt="KCSC image"> 는 최대 균열 간격이고, <img src="../../assets/68a9954bb098ab434b5e8f8b7cabb25e8ee5218f59a45debb55c146b7ff943a7.gif" alt="KCSC image">은 적합한 하중조합에 의해 발생된 철근 평균 변형률로 인장강화효과를 고려한 값이며, <img src="../../assets/58e7e82ae617efe666dce652fe0eeb0b58dee7a960cccba82440e852a3fcdf97.gif" alt="KCSC image">은 인접된 균열 사이 콘크리트의 평균 변형률이다.

(2) 변형률 차이 <img src="../../assets/c340a757541eda4bf8ea0fa11bed29d20e6bd76611fddb8546ee20bd5133aad6.gif" alt="KCSC image">는 식 (4.2-5)로 계산 할 수 있다.

<img src="../../assets/f71b39410ac2f0999bac424fc247d308cc92047b23ae4f11fe0fa76add630c38.gif" alt="KCSC image">         (4.2-5)

여기서, <img src="../../assets/bea19b427f8c8700959ddd6caacca0601ead54339f25271cfc9526ad94ed1c18.gif" alt="KCSC image"> = 균열면에서 계산한 철근 인장응력

<img src="../../assets/edb29635fa2613183b89a2a03ae1ac9313484ba1662c9b78db2fed2b00ffb6f4.gif" alt="KCSC image"> = 첫 균열이 발생할 때 유효한 콘크리트 인장강도, <img src="../../assets/3b83b7bce8fd3a1f6b6e6a55e738512d163c54e5f2cf9f7aaa9f3db18e717cb8.gif" alt="KCSC image">일에서의 <img src="../../assets/23e446ea9689222cfd4459d30c6363795cbf7ffc02bd548edfd30dbab08798a4.gif" alt="KCSC image">

<img src="../../assets/9b2c47208b3bc004e0a3c9e35818c4cfe754aba47507be5b2597610cc61f8ad3.gif" alt="KCSC image">= 단기하중일 경우 0.6, 장기하중일 경우 0.4

<img src="../../assets/d159a1b383a0324760a837a47334398b20ac9d11e40753b95273c9b1a521d051.gif" alt="KCSC image">= 탄성계수비 <img src="../../assets/999945e5e2e89759c154cbf1109dd62480f98a0f4ff83db0529d58a45555c57b.gif" alt="KCSC image">

<img src="../../assets/213cd5f681e0591e50f92c4197e868ecf71e4c8afd33d524ef4f90d9b8a89f81.gif" alt="KCSC image"> = 식 (4.2-6)으로 계산한 유효 철근비

<img src="../../assets/688e5122c566e6878b66d04704983a823c02d820b7f38c34fbde2e883c2492b6.gif" alt="KCSC image">                      (4.2-6)

여기서, <img src="../../assets/a51e3dcc47e6d50f0a30ba3181e44263906a67d3de8c215ad90506c4e3bb9f18.gif" alt="KCSC image"> = 그림 4.2-1에 나타낸 콘크리트의 유효 인장면적으로 <img src="../../assets/799115367794a9ca4d9ce77c153b5a88c225f8c780770dfe6c9c76f68601d1dd.gif" alt="KCSC image">의 크기로 결정

<img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image"> 및 <img src="../../assets/5995260d24d140908555856b5f385fbe53fe1464f8e7e7e300bb91e2d4490c8a.gif" alt="KCSC image"> = 콘크리트 유효 인장면적 내에 있는 철근 및 프리스트레싱 강재의 단면적

<img src="../../assets/799115367794a9ca4d9ce77c153b5a88c225f8c780770dfe6c9c76f68601d1dd.gif" alt="KCSC image">= 콘크리트 유효 인장깊이로 <img src="../../assets/684de13032842f307aeccc16ccd83946b60be257be4968691489b5ed9d2bf0fc.gif" alt="KCSC image">, <img src="../../assets/0c1c70595359a5214e1eb7d625cbca698d97e9403cc19f77e9bd09dd7b2e81d2.gif" alt="KCSC image">, <img src="../../assets/fdd1c5f96680a64d95cdebd1b51fed8d9e9fec7436a6fe90614c599e004a235a.gif" alt="KCSC image"> 중 가장 작은 값

<img src="../../assets/b0489eae02d382d29e2fb34175d132d1a8ef2b1d09a3d5ca451c85070a5d4380.gif" alt="KCSC image"> = 식 (4.2-2)로 주어진 계수

<img src="../../assets/9552855712113ba39e3e0c9a0cbeb215fee3e3619a104237bedcd67b1abc31d9.gif" alt="KCSC image">

그림 4.2-1 유효 인장 면적

(3) 최종 균열의 최대 간격은, 부착된 강재의 중심간격이 <img src="../../assets/66fdeed0594a7deef693b2362e4b824ef91739a8c316fe2f91b3b77118c4b12d.gif" alt="KCSC image"> 이하인 경우에는 식 (4.2-7a)로, 부착된 강재의 중심간격이 <img src="../../assets/66fdeed0594a7deef693b2362e4b824ef91739a8c316fe2f91b3b77118c4b12d.gif" alt="KCSC image">를 초과하는 경우나 부착된 강재가 배치되지 않은 경우는 식 (4.2-7b)로 산정할 수 있다.

<img src="../../assets/3e0bb66727685721b6deb2cfd0121fdbc160ce9774a193c007e97df2b022a1e6.gif" alt="KCSC image">               (4.2-7a)
                              <img src="../../assets/5e199513ac777efb19db2aa8325d2247c7e993f3975ea6e5fa791245c798dde9.gif" alt="KCSC image">                    (4.2-7b)

여기서, <img src="../../assets/0e70aed63c1d93b53f721fa1380a2400ed44256313a0652ffa7c8d874cca0501.gif" alt="KCSC image"> = 최외단 인장철근이나 긴장재의 표면과 콘크리트 표면 사이의 최소 피복두께

<img src="../../assets/2f8e0ac2070a5642337949c0e5b2b28518eaa189739212ec89a70509d4c1ed4e.gif" alt="KCSC image"> = 부착강도에 따른 계수로, 이형철근은 0.8, 원형철근과 긴장재는 1.6

<img src="../../assets/f937fdf56fb902f46b37988ebc978a3f17eccb42ba7bbf8b55f46a7a078390be.gif" alt="KCSC image"> = 부재의 하중작용에 따른 계수로, 휨모멘트를 받는 부재는 0.5, 직접인장력을 받는 부재는 1.0

<img src="../../assets/2419d184a400ed5104beca1a615c2098b01d81032f292a0a06e3f1dfc50fa7cc.gif" alt="KCSC image"> = 콘크리트의 유효인장면적을 기준으로 한 강재비

<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> = 철근콘크리트나 긴장재와 철근이 같이 사용된 프리스트레스트 콘크리트의 경우에는 가장 큰 인장철근의 지름을, 긴장재만 사용된 프리스트레스트 콘크리트의 경우에는 4.2.3.2(3)에서 규정한 프리스트레싱 강재의 등가지름<img src="../../assets/c894513c8ea68fcb4858310d7bcfa6788e9738425c0b205c8bedad5981f33532.gif" alt="KCSC image">를 적용

용접철망이 사용된 경우에는 최종 균열의 최대 간격이 철망 줄눈 간격의 두 배를 초과하지 않는다고 간주할 수 있다.

(4) 직교 2방향으로 보강된 부재에서 주응력 축과 철근 방향 사이의 각이 <img src="../../assets/e765c5c700ffb19603274b97d83f64bae04caba8b616fca2683da68b57bbb395.gif" alt="KCSC image">보다 클 때는 다음 식으로 최대균열간격 <img src="../../assets/748bb108c72cc82204b083a8e8cb0b9c541bcd2e7be22b0d1c8c2c30017f2d13.gif" alt="KCSC image">를 산정할 수 있다.

<img src="../../assets/6959458f636b31f1dd49d5bfe9a872c2ce49194a6096d5054f973486639687ea.gif" alt="KCSC image">            (4.2-8)

여기서, <img src="../../assets/d1ff872b574c0addb8453c31a117742c80b0b227145a4998ddb4e994181a6d6e.gif" alt="KCSC image"> 는 종방향 철근과 압축 주응력 방향 사잇각이고, <img src="../../assets/91e848f48c8b405b18e465f95c4406e1b49475a5a0c3cf66f7af4afe63196e32.gif" alt="KCSC image">과 <img src="../../assets/c04c6bdf08a2a91f9397840025e8e267dce0e2e206380ecf11f2b8982b9d4eda.gif" alt="KCSC image">는 종방향과 횡방향에서 각각 계산한 균열 간격이다.

#### 4.2.4 처짐

##### 4.2.4.1 일반 사항

(1) 콘크리트 부재 또는 구조물의 변형이 원래 기능 또는 외관에 심각한 영향을 주지 않도록, 구조물의 특성, 부대시설, 고정 장치 및 기능을 고려하여 적절한 처짐 한계값을 설정여야 한다.

(2) 단순 및 연속경간일 때, 사용하중과 충격에 의한 처짐은 지간의 1/800로 제한하며, 보행자도 사용하는 도시지역 교량의 처짐은 지간의 1/1,000로 제한한다.

(3)캔틸레버의 경우 사용하중과 충격에 의한 처짐은 지간의 1/300로 제한하며, 보행자의 이용이 고려되는 경우의 처짐은 지간의 1/375로 제한한다.

(4) 처짐 한계 상태는 4.2.4.2에 의해 지간/깊이-비를 제한하는 방법 또는 4.2.4.3의 직접 계산 처짐량을 한계값과 비교하는 방법 중의 하나로 검증할 수 있다.

##### 4.2.4.2 직접 처짐 계산을 생략하는 경우

(1) 식 (4.2-9)로 주어지는 한계 지간/깊이-비보다 작게 부재를 설계하였다면, 그 처짐은 4.2.4.1 (2)와 (3)에서 설정한 처짐 한계값을 초과하지 않는다고 간주할 수 있다.

<img src="../../assets/1d370a96d0a672f88abe516c2db5d4a048852107051944aa83685ba0b3a12491.gif" alt="KCSC image"> : <img src="../../assets/1a1f4a60e919b0364cecaa9a6f46fc7e857a42c3c343bb54324862d1df85e869.gif" alt="KCSC image">   (4.2-9a)

<img src="../../assets/3930179ae48e497bd9a48d3ee689f5023da10a51782adb4530df0f51e5b0566f.gif" alt="KCSC image"> : <img src="../../assets/ada09e059634183a696d4c59693a3785473df4977cad1fd42786e1079e8f5bd6.gif" alt="KCSC image">    (4.2-9b)

여기서, <img src="../../assets/215f788f7ca0762939b1045fcce8e16dade6cf89010d96ca127dedb47ce10f35.gif" alt="KCSC image"> = 부재의 지지 조건을 반영하는 계수 (표 4.2-6 참조)

<img src="../../assets/64fb7b159bb20fa53678649a9086dbc242ff72115f947fd65eacf0b10409eda7.gif" alt="KCSC image"> = 기준 철근비 (<img src="../../assets/c2cdfab94dfcd2c0b80523bd8a393d79201083128067545800d8846a8f2edc3e.gif" alt="KCSC image">)

<img src="../../assets/13753a4f1e7034e679ab81f48475fa84a2bdd4e4f94de39a152940e0565c6c16.gif" alt="KCSC image"> = 지간 중앙(캔틸레버의 경우 지지단)의 인장 철근비

<img src="../../assets/d6c87fa7f4ab5c95da379db2a7dab172dfe7eb46b8402d000a477ea9443a60d2.gif" alt="KCSC image"> = 지간 중앙(캔틸레버의 경우 지지단)의 압축 철근비

<img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image"> = 콘크리트 기준압축강도 (MPa)

(2) 식 (4.2-9)는 단순 지지된 슬래브에 대해 4.2.4.3의 공식을 적용한 결과를 단순화 한 것으로서 부재의 중앙 단면이나 캔틸레버의 경우 지지단의 철근 인장응력이 철근의 인장강도 500 MPa의 약 60 %인 310MPa이라고 가정하여 유도한 것이다. 만약 철근 인장응력 수준이 이 가정과 다른 값이라면, 위 식으로 얻은 값에 <img src="../../assets/e0d58e42eda5dcc9c30861bde675b335f8f44e1dcdf47af1e61e392b487b95a8.gif" alt="KCSC image">를 곱해 보정해야 한다. 이 보정값은 다음 식으로 산정된 값을 취하면 일반적으로 안전한 설계가 된다.

<img src="../../assets/d61347c6b581321c885f4b091547e15df46f58f77816993f1970c052aed59c4a.gif" alt="KCSC image">                  (4.2-10)

여기서, <img src="../../assets/93c0777edcb49b4ee8b3669f43ea3d569ac7821941a5c79279f64396bf8d3074.gif" alt="KCSC image"> = 사용하중에서 지간 중앙의 인장 철근응력

<img src="../../assets/edf3d4e598681b3d3b76091855f96704593c9266b8f194630178e9e99e01cac0.gif" alt="KCSC image"> = 극한한계상태에서 중앙단면에 필요한 철근량

<img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image"> = 지간 중앙단면(캔틸레버의 경우 지지단)에 배치된 철근량

(3) 플랜지를 갖는 단면에서 플랜지 폭이 복부폭을 3배 이상 초과한다면, 위 식으로 구한 <img src="../../assets/3c63be07804d299ed3932a71f381123768f4bc0e755190f3190a1541d55efb91.gif" alt="KCSC image">값에 0.8을 곱해야 한다.

(4) 지간이 7m를 초과하며 과도한 처짐에 의한 지지 시설 손상 가능성이 있는 보와 슬래브에서는 위 식으로 계산한 <img src="../../assets/3c63be07804d299ed3932a71f381123768f4bc0e755190f3190a1541d55efb91.gif" alt="KCSC image"> 값에 <img src="../../assets/0ebc79c57f6f22e7873c80c70fc25b8b602a67bd8f0bcdc82c7033cd5b30b682.gif" alt="KCSC image"> (<img src="../../assets/3a5db61924146f5811151d5f86f77e5f931cd96d8139434b8b523c942fa35be9.gif" alt="KCSC image">는 미터 단위)를 곱하여야 한다.

<table>
<caption>
표 4.2-6 축력이 작용하지 않은 철근콘크리트부재의 기본 지간/유효깊이 비
</caption>
<tbody>
<tr>
<td>
구조계</td>
<td>
<img src="../../assets/10c80b6bccea8e6e2e3a7a6d5fb2505f8c383ffdb674381dee5d8bffe87572bd.gif" alt="KCSC image"></td>
<td>
높은 콘크리트 응력
<img src="../../assets/f2c766384a10a317747335bc5afcae33f79e8a0660a8b2cf82f337ad53b3e68a.gif" alt="KCSC image"></td>
<td>
낮은 콘크리트 응력
<img src="../../assets/134a926142599d3fd5be369277d9efbcd6d777d7184ac668d105e106b7b3a83c.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
단순지지보, 1방향- 또는 2방향 단순 지지 슬래브</td>
<td>
1.0</td>
<td>
14</td>
<td>
20</td>
</tr>
<tr>
<td>
연속보의 외측지간, 1방향- 또는 2방향 단순 지지 슬래브의 외측 판</td>
<td>
1.3</td>
<td>
18</td>
<td>
26</td>
</tr>
<tr>
<td>
보와 슬래브의 내측 지간</td>
<td>
1.5</td>
<td>
20</td>
<td>
30</td>
</tr>
<tr>
<td>
플랫슬래브(지지보 없이 기둥만으로 지지되는 슬래브)</td>
<td>
1.2</td>
<td>
17</td>
<td>
24</td>
</tr>
<tr>
<td>
캔틸레버</td>
<td>
0.4</td>
<td>
6</td>
<td>
8</td>
</tr>
</tbody>
</table>

##### 4.2.4.3 직접 처짐 계산에 의한 검증

(1) 직접 계산에 의한 처짐 검증이 필요하다고 생각되는 곳에서는 목적에 적합한 하중조합에 의한 처짐량을 계산하여 4.2.4.1에 규정된 허용 최대 한계값과 비교하여 검증하여야 한다

(2) 균열이 전혀 발생하지 않은 부재, 비균열 상태와 완전 균열 상태 사이의 중간 거동을 하는 부재, 그리고 주로 휨을 받는 부재들에 대한 처짐은 식 (4.2-11)을 적용하여 산정할 수 있다.

<img src="../../assets/750938d87e64c3a4cc166548e1eea0984d287dfa9db06313e8d77517d5c8951e.gif" alt="KCSC image">               (4.2-11)

여기서, <img src="../../assets/bf1bb7e2ed36fe118c201b4fac46146b7ffb1c2bc26bddd47d77cfd9b5953249.gif" alt="KCSC image">는 부재 전 경간에 걸친 평균 유효 변형량(처짐, 곡률, 축변형량 등을 포함)이고, <img src="../../assets/60617952e9694593851090a9140e0d9f9c4d5f5e2b0dec073e0450a9f4124a85.gif" alt="KCSC image">은 비균열 상태일 때의 변형량이며, <img src="../../assets/29aa7b02ebc00310664e51206a4ccc0dd384c8b43dc69fc1496539b7f949aa89.gif" alt="KCSC image">는 완전균열상태일 때의 변형량이다. <img src="../../assets/66c66392de2a6a4349e1f9061532342d5efbaeb7392222003090c7099dc4091f.gif" alt="KCSC image">는 식 (4.2-12)로 주어진 분포 계수이다.

<img src="../../assets/e934a1d275109b1b5ceef97667470874b8ff7141b321d91fe6bd8a92acb40f3a.gif" alt="KCSC image">                     (4.2-12)

여기서, <img src="../../assets/5a41f3c35e55709769cc248aecf151fdcaee881b8287ba7a22df7ecd43a9c756.gif" alt="KCSC image">는 평균 변형률에 미치는 하중의 반복 지속 기간을 반영하는 계수로, 단기 하중에 대해 1.0을 장기 또는 반복하중에 대해 0.5를 취하며, <img src="../../assets/23016555ecb8f589143a6aa5baa2e23a93e9d2dac783654e4b9b81559506040e.gif" alt="KCSC image">는 균열 단면을 기준으로 계산한 인장 철근 응력,<img src="../../assets/99921f8e8a212fc08e0350da149ad4ed6faa79c9d97dbfffb862213b258f0c4c.gif" alt="KCSC image">는 첫 균열이 발생한 직후에 균열 면에서 계산한 철근 인장응력이다. 분포계수는 <img src="../../assets/0baa20d4520e297e97bd896178f770f0a0d5b69278fcddc1549d0b2dfe96c091.gif" alt="KCSC image"> 범위로 비균열 부재에서 <img src="../../assets/84c3b2ee2f54461eafee413c59b4a230eb13ba1ac7f9541c7d0f960c018b32b7.gif" alt="KCSC image">이다.

(3) 크리프 변형이 발생되는 지속하중에서의 총변형량은 식 (4.2-13)에 의한 콘크리트 유효탄성계수를 적용하여 계산할 수 있다.

<img src="../../assets/9a8de6cdb688cd2f2db909893b773c7be70ffe9534a98325ad3e814dd31f4a5a.gif" alt="KCSC image">                    (4.2-13)

여기서, <img src="../../assets/c3166e70171193228ba5cb7b281182380ccbf7b427284a3b6c4de140f7c7ec6b.gif" alt="KCSC image">는 하중과 지속 기간에 맞는 크리프계수 이다.(3.1.2.3참조)

(4) 건조수축에 의한 곡률은 식 (4.2-14)로 평가할 수 있다.

<img src="../../assets/4bdb5bcedd462e275cfcd1ce833caf42538603d0a2dac1ae2fa4cf021cb6e713.gif" alt="KCSC image">                       (4.2-14)

여기서, <img src="../../assets/184966de12b61f84b9f4fd4a050f5a2e5241609c823f4ef2f46afeebfb572763.gif" alt="KCSC image">= 건조수축에 의해 유발된 곡률

<img src="../../assets/d159a1b383a0324760a837a47334398b20ac9d11e40753b95273c9b1a521d051.gif" alt="KCSC image"> = 콘크리트 유효탄성계수를 적용한 탄성계수비, <img src="../../assets/91ab25ab491af73d05b35d22f001b94d20fa955e2fd3e10425dafbf57f2fcef5.gif" alt="KCSC image">

<img src="../../assets/d17d5b64ec902dd812c9c742e8c5eb7cbddc1024305b4958771715f9cf3d9ae4.gif" alt="KCSC image">= 건조수축 변형률(3.1.2.4 참조)

<img src="../../assets/6f03b2316ecfc97b9a272af0d904c3329ab50b53e2f12c9103b9ce55292c5ef1.gif" alt="KCSC image"> = 단면 도심에 대한 철근 면적의 1차모멘트

<img src="../../assets/223670ce68b637f172bc43f788a855b26a4c1412fff961b8f0ef3d438ff91f1f.gif" alt="KCSC image"> = 단면 2차모멘트

### 4.3 피로한계상태

#### 4.3.1 일반

(1) 규칙적인 교번 하중이 작용하는 구조 요소와 부재에 대하여 피로한계상태를 검증하여야 하며, 이 검증은 해당 부재를 구성하고 있는 철근에 대해서만 수행하여야 한다.

(2) 피로는 다중 거더 구조를 가지는 상부구조의 콘크리트 바닥판에서는 검증할 필요가 없다.

(3) 피로한계상태를 검증할 필요가 있는 곳의 교번응력진폭은 KDS 24 12 21의 설계하중과 KDS 24 12 11(표 4.1-1)의 하중조합과 하중계수로 명시된 피로하중조합을 사용하여 결정하여야 한다.

(4) 고정하중과 프리스트레스에 의한 압축 영역의 압축응력이 KDS 24 12 11(표 4.1-1)에 명시된 피로하중과 피로하중조합으로 계산한 최대 활하중 인장응력의 두 배 미만인 경우에만 피로한계상태를 검증하여야 한다.

(5) 사용하중조합-III에 의한 인장 연단의 인장응력이 4.3.2에 명시된 인장응력 한계를 만족하는 프리스트레스트 부재는 피로한계상태를 검증하지 않아도 된다.

(6) 하중계수를 곱하지 않은 고정하중 및 프리스트레스 및 피로하중의 1.5배가 조합된 하중에 의해 유발된 응력이 인장이면서 그 크기가 <img src="../../assets/b667e2374e9b920d4f6d1d596ef93fc70eeab1c3e118abc3cc062e84f7187fdc.gif" alt="KCSC image">를 초과하는 경우에는 균열단면 성질을 사용하여 피로한계상태를 검증하여야 한다.

#### 4.3.2 철근

(1) 고응력영역에 있는 직선 철근과 가로방향 용접이 없는 직선 용접 철선에  KDS 24 12 11(표 4.1-1) 하중조합과 하중계수에 명시된 피로하중조합에 의해 유발된 응력 <img src="../../assets/2d001ab6c80f872e2d48e4779e1f9cf23636a9f6596935db1474ffbc9f5c9df0.gif" alt="KCSC image">는 식 (4.3-1)을 만족하여야 한다.

<img src="../../assets/b4823cacff17eb8e95785aeb0881d046c714bbffd9dd3257b7920ed13dd183e9.gif" alt="KCSC image">                    (4.3-1)

(2) 고응력영역에 있는 가로방향 용접이 있는 직선 용접 철선에  KDS 24 12 11(표 4.1-1) 하중조합과 하중계수에 명시된 피로하중조합에 의해 유발된 응력 <img src="../../assets/2d001ab6c80f872e2d48e4779e1f9cf23636a9f6596935db1474ffbc9f5c9df0.gif" alt="KCSC image">는 식 (4.3-2)를 만족하여야 한다.

<img src="../../assets/6767d90b40a7d05bf2c24c6e8b6dab212b47dd17730189b63adba064c5d42a5b.gif" alt="KCSC image">                    (4.3-2)

여기서, <img src="../../assets/c5e0dcb8345ab483dd70b0bd26e974bf14646cd5e33ccf0a6a832ff09e4f2e71.gif" alt="KCSC image"> = 피로응력범위

<img src="../../assets/388cd4d9131ef0f53867041acab69b4e94a899baeab8d6d625fc4f79c8d1d0e2.gif" alt="KCSC image"> =  KDS 24 12 11(표 4.1-1)에 명시된 피로하중조합에 의한 최소 활하중 응력 (인장일 때 +)

(3) (1) 및 (2)에서의 휨철근에 대한 고응력영역은 최대모멘트 발생 단면에서 좌우로 지간의 1/3을 취하여야 한다.

#### 4.3.3 프리스트레싱 긴장재

(1) 프리스트레싱 긴장재에서 피로응력범위는 다음 크기를 초과해서는 안 된다.

① 125MPa : 곡률 반경이 9,000mm 이상인 긴장재

② 70MPa : 곡률 반경이 3,600mm를 넘지 않은 긴장재

(2) 곡률 반경이 3,600mm과 9,000mm 사이의 값을 갖는 긴장재에서 선형보간법을 이용하여도 좋다.

#### 4.3.4 철근의 용접 이음부 혹은 기계적 이음장치

(1) 반복하중을 받는 용접 이음부 혹은 기계적 이음장치의 피로응력범위 <img src="../../assets/2d001ab6c80f872e2d48e4779e1f9cf23636a9f6596935db1474ffbc9f5c9df0.gif" alt="KCSC image">가 표 4.3-1에 주어진 공칭피로강도를 초과해서는 안 된다.

<table>
<caption>
표 4.3-1 이음부의 공칭피로강도
</caption>
<tbody>
<tr>
<td>
이음부 종류</td>
<td>
1백만회를 초과하는 경우의 <img src="../../assets/58a93a6e62c8250b95d71d35c6ba50d0406c31b30b39c812d4e0c4e0d22382de.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
에폭시 코팅 처리 되거나 되지 않은 그라우트 채움 연결부</td>
<td>
126 MPa</td>
</tr>
<tr>
<td>
냉간-압연 무나선 연결 슬리브,일체식 단조 연결 장치
쐐기식 강재 슬리브,일체식 경사-나선 연결 장치
V-홈 직접 용접 이음부</td>
<td>

84 MPa</td>
</tr>
<tr>
<td>
그 외 모든 이음</td>
<td>
28 MPa</td>
</tr>
</tbody>
</table>

(2) 전체 하중재하수 <img src="../../assets/f1bcdb5916c7413f1a86c2027f43d93c1bfc5db45c1194115eab5a8994709757.gif" alt="KCSC image">가 1백만회 이하인 경우 피로응력범위는 <img src="../../assets/61d73dcae7237c76b4819b7eda47b74f3324a8b89af529dfe2184f561a68d54b.gif" alt="KCSC image"> MPa 만큼 증가할 수 있다. 다만, 증가된 값은 식 (4.3-1) 또는 식 (4.3-2)에 주어진 <img src="../../assets/2d001ab6c80f872e2d48e4779e1f9cf23636a9f6596935db1474ffbc9f5c9df0.gif" alt="KCSC image"> 값보다 크지 않아야 한다. 실제 사용될 것과 동일한 이음 장치에 대한 피로 실험에 의해 확인되었다면 식 (4.3-1)또는 식 (4.3-2)에 의해 주어진 값보다 높은 <img src="../../assets/2d001ab6c80f872e2d48e4779e1f9cf23636a9f6596935db1474ffbc9f5c9df0.gif" alt="KCSC image"> 값을 사용할 수 있다.

### 4.4 내구성 및 피복두께

#### 4.4.1 일반 사항

(1) 콘크리트 교량은 사용수명 기간 동안 각각의 요소에 현저한 손상이 없어야 하며 과도한 유지 보수를 하지 않아도 사용성, 강도 및 안정성의 요구조건을 만족하여야 한다.

(2) 구조물의 손상 방지 대책은 기능, 사용수명, 유지관리 계획 및 작용하중을 고려하여 수립하여야 한다.

(3) 내구성 설계를 수행할 때 직접하중과 간접하중, 환경 조건(4.4.2 참조), 크리프와 수축(3.1.2.3와 3.1.2.4 참조)에 의한 변형 등의 영향을 반영하여야 한다.

(4) 철근의 부식방지를 위해서 피복 콘크리트의 밀도와 품질, 두께를 확보하여야 하며, 4.2.3의 균열폭 기준을 만족하여야 한다. 콘크리트의 밀도와 품질을 얻기 위해서는 표 4.4-1에 규정한 최소 콘크리트 기준압축강도 이상의 압축강도를 적용하여야 한다.

(5) 영구히 노출된 금속 정착장치는 점검 및 교체가 가능하다면 코팅된 재료를 사용해야 하지만, 그렇지 않은 경우는 방청 재료를 사용하여야 한다.

(6) 4.4는 콘크리트 교량의 설계내구수명 확보를 위한 최소한의 요구조건이다. 그러나 가설 혹은 기념비적인 구조물, 극한 혹은 비정상적 하중을 받는 구조물의 경우는 이 절의 요구조건을 수정할 수 있다. 또한, 신뢰할 수 있는 특별한 방법으로 내구성을 검증할 수 있다면 이 절의 요구조건을 수정할 수 있다.

<table>
<caption>
표 4.4-1 노출환경등급에 따른 최소 콘크리트 기준압축강도
</caption>
<tbody>
<tr>
<td rowspan="3">
노출환경
(표 4.4-2)</td>
<td colspan="10">
부식</td>
</tr>
<tr>
<td colspan="4">
탄산화에 의한 부식</td>
<td colspan="3">
염화물에 의한 부식</td>
<td colspan="3">
해수의 염화물에 의한 부식</td>
</tr>
<tr>
<td>
EC1</td>
<td>
EC2</td>
<td>
EC3</td>
<td>
EC4</td>
<td>
ED1</td>
<td>
ED2</td>
<td>
ED3</td>
<td>
ES1</td>
<td>
ES2</td>
<td>
ES3</td>
</tr>
<tr>
<td>
최소 콘크리트
기준압축강도(MPa)</td>
<td>
21</td>
<td>
24</td>
<td colspan="2">
30</td>
<td colspan="2">
30</td>
<td>
35</td>
<td>
30</td>
<td colspan="2">
35</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td rowspan="3">
노출환경
(표 4.4-2)</td>
<td colspan="8">
콘크리트의 손상</td>
</tr>
<tr>
<td>
위험 없음</td>
<td colspan="4">
동결/융해 침투</td>
<td colspan="3">
화학적 침투</td>
</tr>
<tr>
<td>
E0</td>
<td>
EF1</td>
<td>
EF2</td>
<td>
EF3</td>
<td>
EF4</td>
<td>
EA1</td>
<td>
EA2</td>
<td>
EA3</td>
</tr>
<tr>
<td>
최소 콘크리트
기준압축강도(MPa)</td>
<td>
18</td>
<td colspan="2">
24</td>
<td colspan="2">
30</td>
<td colspan="2">
30</td>
<td>
35</td>
</tr>
</tbody>
</table>

#### 4.4.2 환경 조건

(1) 노출 조건은 외부하중에 추가하여 구조물이 노출되어 있는 화학적이고 물리적인 조건을 말한다.

(2) 환경 조건은 일반적으로 표 4.4-2와 같이 분류할 수 있다.

<table>
<caption>
표 4.4-2 환경 조건에 따른 노출 등급
</caption>
<tbody>
<tr>
<td>
노출등급</td>
<td>
환경 조건</td>
<td>
해당 노출 등급이 발생할 수 있는 사례</td>
</tr>
<tr>
<td colspan="3">
1. 부식이나 침투 위험 없음</td>
</tr>
<tr>
<td>
E0</td>
<td>
∙ 철근이나 매입금속이 없는 콘크리트：<br>
      동결/융해, 마모나 화학적 침투가 있는 곳을 제외한 모든 노출
∙ 철근이나 매입금속이 있는 콘크리트：<br>
      매우 건조</td>
<td>
∙공기 중 습도가 매우 낮은 건물 내부의 콘크리트</td>
</tr>
<tr>
<td colspan="3">
2. 탄산화에 의한 부식</td>
</tr>
<tr>
<td>
EC1</td>
<td>
건조 또는 영구적으로 습윤한 상태</td>
<td>
∙ 공기 중 습도가 낮은 건물의 내부 콘크리트
∙ 영구적 수중 콘크리트</td>
</tr>
<tr>
<td>
EC2</td>
<td>
습윤, 드물게 건조한 상태</td>
<td>
∙ 장기간 물과 접촉한 콘크리트 표면
∙ 대다수의 기초</td>
</tr>
<tr>
<td>
EC3</td>
<td>
보통의 습도인 상태</td>
<td>
∙ 공기 중 습도가 보통이거나 높은 건물의 내부 콘크리트
∙ 비를 맞지 않는 외부 콘크리트1,2</td>
</tr>
<tr>
<td>
EC4</td>
<td>
주기적인 습윤과 건조 상태</td>
<td>
∙ EC2 노출등급에 포함되지 않는 물과 접촉한 콘크리트 표면</td>
</tr>
<tr>
<td colspan="3">
3. 염화물에 의한 부식</td>
</tr>
<tr>
<td>
ED1</td>
<td>
보통의 습도</td>
<td>
∙ 공기 중의 염화물에 노출된 콘크리트 표면</td>
</tr>
<tr>
<td>
ED2</td>
<td>
습윤, 드물게 건조한 상태</td>
<td>
∙ 염화물을 함유한 물에 노출된 콘크리트 부재</td>
</tr>
<tr>
<td>
ED3</td>
<td>
주기적인 습윤과 건조 상태</td>
<td>
∙ 염화물을 함유한 물보라에 노출된 교량 부위3
∙ 포장</td>
</tr>
<tr>
<td colspan="3">
4. 해수의 염화물에 의한 부식</td>
</tr>
<tr>
<td>
ES1</td>
<td>
해수의 직접적인 접촉없이 공기 중의 염분에 노출된 해상대기중</td>
<td>
∙ 해안 근처에 있거나 해안가에 있는 구조물</td>
</tr>
<tr>
<td>
ES2</td>
<td>
영구적으로 침수된 해중</td>
<td>
∙ 해양 구조물의 부위</td>
</tr>
<tr>
<td>
ES3</td>
<td>
간만대 혹은 물보라 지역</td>
<td>
∙ 해양 구조물의 부위</td>
</tr>
<tr>
<td colspan="3">
5. 동결/융해 작용</td>
</tr>
<tr>
<td>
EF1</td>
<td>
제빙화학제가 없는 부분포화상태</td>
<td>
∙ 비와 동결에 노출된 수직 콘크리트 표면</td>
</tr>
<tr>
<td>
EF2</td>
<td>
제빙화학제가 있는 부분포화상태</td>
<td>
∙ 동결과 공기 중 제빙화학제에 노출된 도로 구조물의 수직 콘크리트 표면</td>
</tr>
<tr>
<td>
EF3</td>
<td>
제빙화학제가 없는 완전포화상태</td>
<td>
∙ 비와 동결에 노출된 수평 콘크리트 표면</td>
</tr>
<tr>
<td>
EF4</td>
<td>
제빙화학제나 해수에 접한 완전포화상태</td>
<td>
∙ 제빙화학제에 노출된 도로와 교량 바닥판
∙ 제빙화학제를 함유한 비말대와 동결에 직접 노출된 콘크리트 표면
∙ 동결에 노출된 해양 구조물의 물보라 지역</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td>
노출등급</td>
<td>
환경 조건</td>
<td>
해당 노출 등급이 발생할 수 있는 사례</td>
</tr>
<tr>
<td colspan="3">
6. 화학적 침식</td>
</tr>
<tr>
<td>
EA1</td>
<td>
조금 유해한 화학환경</td>
<td>
∙ 천연 토양과 지하수</td>
</tr>
<tr>
<td>
EA2</td>
<td>
보통의 유해한 화학환경</td>
<td>
∙ 천연 토양과 지하수</td>
</tr>
<tr>
<td>
EA3</td>
<td>
매우 유해한 화학환경</td>
<td>
∙ 천연 토양과 지하수</td>
</tr>
<tr>
<td colspan="3">
주 1) 중공 구조물의 내부는 차도로부터의 배수 또는 누출수에 의해 영향을 받을 수 있는 표면을 제외하고 노출등급 EC3으로 간주할 수 있다.
주 2) 규정에 따라 방수처리된 표면은 노출등급 EC3으로 간주할 수 있다.
주 3) 이것은 차도로부터 6m 이내에 있는 모든 난간, 벽체, 교각을 포함하며, 또한 차도로부터 배출되는 물에 노출되기 쉬운 신축이음부(expansion joints) 하부 교각의 윗부분과 같은 표면을 포함한다. </td>
</tr>
</tbody>
</table>

(3) 표 4.4-2의 조건 외에 다음의 손상을 포함하는 유해한 하중 혹은 간접하중을 고려하여야 한다.

① 화학적 손상

가. 건물이나 구조물의 용도(액체 저장 등)

나. 산이나 황산염 용액

다. 콘크리트에 포함된 염화물

라. 알칼리 골재 반응

② 물리적 손상

가. 온도 변화

나. 마모

다. 물의 침투

#### 4.4.3 내구성을 위한 요구사항

(1) 구조물의 소요 사용수명을 확보하기 위해서는 주변의 환경조건에 대해 각각의 구조 부재를 보호하기 위한 적절한 조치를 하여야 한다.

(2) 다음 항목들을 내구성에 대한 요구사항에 포함시켜야 한다.

① 구조 개념

② 재료 선정

③ 건설 상세

④ 현장 시공

⑤ 품질 관리

⑥ 검사

⑦ 검증

⑧ 특수 조치(󰄤 스테인리스 철근, 코팅, 전기방식의 사용)

#### 4.4.4 콘크리트 피복두께

##### 4.4.4.1 일반 사항

(1) 콘크리트 피복두께는 철근(횡방향 철근, 표피철근 포함)의 표면과 그와 가장 가까운 콘크리트 표면 사이의 거리이다.

(2)공칭피복두께 <img src="../../assets/007a7b29e1b0672372a81a33f3ebf525175916f67453bd1d0d56c4d9df847665.gif" alt="KCSC image">는 도면에 명시하여야 하며, 최소피복두께 <img src="../../assets/00cbde37d62de8533be39be0a5e631d9b7b77c3f5a40bac8e27c9edb2256d063.gif" alt="KCSC image"> (4.4.4.2 참조)와 설계 편차 허용량 <img src="../../assets/f84f45799ea3f6ea6d48585b97c16d13b1558b218991b48b6dfe96880f047630.gif" alt="KCSC image"> (4.4.4.3 참조)의 합으로 구한다.

<img src="../../assets/5a2cd05e574a08b7e8902b2dd7b7f94cf76a14a796275c45b0301a739226626d.gif" alt="KCSC image">                   (4.4-1)

##### 4.4.4.2 최소피복두께

(1) 콘크리트 최소피복두께 <img src="../../assets/00cbde37d62de8533be39be0a5e631d9b7b77c3f5a40bac8e27c9edb2256d063.gif" alt="KCSC image">는 아래 사항을 고려하여 규정하여야 한다.

① 부착력의 안전한 전달

② 철근의 부식 방지(내구성)

③ 내화성

(2) 부착과 환경조건에 대한 요구사항을 만족하는 <img src="../../assets/00cbde37d62de8533be39be0a5e631d9b7b77c3f5a40bac8e27c9edb2256d063.gif" alt="KCSC image"> 중 큰 값을 설계에 사용하여야 한다.

<img src="../../assets/b35ab9d7fa32c854e7d9369a1bc4c69980ef6e3e8622c0a5140e65dd4964b4ff.gif" alt="KCSC image">(4.4-2)

여기서, <img src="../../assets/b34ae8de24a00c47032e5bf4481c5f7dba0e3e1a6e3cb7ef7142b36203b478c2.gif" alt="KCSC image"> = 부착에 대한 요구사항을 만족하는 최소피복두께(mm)

<img src="../../assets/0a7dabcc15c04258ba31f2ee60226beec2c946836b1893f60345404d9123df2f.gif" alt="KCSC image">= 환경조건에 대한 요구사항을 만족하는 최소피복두께(mm)

<img src="../../assets/52621cd2952f8d0f4287b706fd616964d8fb6f1ef98148ab5297a2c89678879c.gif" alt="KCSC image">= 고부식성 노출환경에서 이 절 (5)항의 규정에 의한 피복두께 증가값(mm)

<img src="../../assets/6a8dc1b61230c278a95ceb67d477d3686f593de7f41e5b35416172519b0d459b.gif" alt="KCSC image">= 스테인리스 철근을 사용할 때 이 절 (7)항에 의한 피복두께 감소값(mm)

<img src="../../assets/28be99ad3a98881b75a7922ee58f43d38a8c6a5765327587d88b5fd1cbaee548.gif" alt="KCSC image">= 코팅과 같은 추가 보호 조치를 취한 경우 이 절 (8)항에 의한 피복두께 감소값(mm)

(3) 부착력을 안전하게 전달하고 충분한 다짐을 위하여 최소피복두께는 표 4.4-3에 주어진 <img src="../../assets/450cc4e3ff9394aa8170f885a468a3dca23fa5136f62b7db4c35ed1750fab581.gif" alt="KCSC image">값보다 더 큰 값을 사용하여야 한다.

(4) 철근과 프리스트레싱 강재의 내구성을 고려한 최소피복두께 <img src="../../assets/75ca3f6bf84f518689087095724330a29f98a7423b66feb8d53b179ad50e5584.gif" alt="KCSC image">는 환경노출등급에 따라 표 4.4-4에 제시되어 있다.

(5) 염화물 또는 해수에 노출되는 고부식성 환경에 대한 추가적인 안전을 확보하기 위하여 최소피복두께를 <img src="../../assets/971cec25b9da42954c53759256293fbabf4fa4b43a8a8db58a6cc846f9380315.gif" alt="KCSC image">만큼 증가시켜야 한다. <img src="../../assets/971cec25b9da42954c53759256293fbabf4fa4b43a8a8db58a6cc846f9380315.gif" alt="KCSC image">는 아래 값을 적용하되, 실험 데이터와 신뢰할 수 있는 내구성 예측을 통해 타당한 근거를 제시할 경우 이보다 작은 값을 적용할 수 있다.

<img src="../../assets/971cec25b9da42954c53759256293fbabf4fa4b43a8a8db58a6cc846f9380315.gif" alt="KCSC image"> = 5mm(ED1/ES1), 10mm(ED2/ES2), 15mm(ED3/ES3)

(6) 표 4.4-1에서 요구하는 최소 강도보다 아래에서 정하는 값 이상 큰 강도를 사용하는 경우, 시공과정에서 철근 위치의 변동이 없는 슬래브 형상의 부재인 경우, 콘크리트를 제조할 때 특별한 품질관리방안이 확보되었다고 승인받은 경우에는 최소피복두께를 각각 5mm 감소시킬 수 있다.

① E0 등급이나 탄산화에 노출된 경우(EC 등급): 5MPa

② 염화물이나 해수에 노출된 경우(ED, ES 등급): 10MPa

(7) 스테인리스 철근을 사용하거나 다른 특별한 조치를 취한 경우에는 <img src="../../assets/701d68e150b4edda9f5c2d511b44eca484bb69eac8f106ddff0542dfa8219cd7.gif" alt="KCSC image">만큼 최소피복두께를 감소시킬 수 있다. 다만 이러한 경우 부착강도를 비롯한 모든 관련된 재료적 특성에 의한 영향을 고려하여야 한다. <img src="../../assets/701d68e150b4edda9f5c2d511b44eca484bb69eac8f106ddff0542dfa8219cd7.gif" alt="KCSC image">는 일반적으로 0mm를 적용하되, 실험 데이터와 신뢰할 수 있는 내구성 예측 기법에 따른 타당한 근거를 제시한 경우에는 0mm보다 큰 값을 적용할 수 있다.

(8) 코팅과 같은 추가 표면처리를 한 콘크리트의 경우 <img src="../../assets/e9ac89b2e3771ed878fa55c176dadd568821b9c467050ad5fbb941e529017cd6.gif" alt="KCSC image"> 만큼 최소피복두께를 감소시킬 수 있다. <img src="../../assets/e9ac89b2e3771ed878fa55c176dadd568821b9c467050ad5fbb941e529017cd6.gif" alt="KCSC image">는 일반적으로 0 mm를 적용하되, 실험 데이터와 신뢰할 수 있는 내구성 예측 기법에 따른 타당한 근거를 제시한 경우에는 0mm보다 큰 값을 적용할 수 있다.

(9) 프리캐스트나 현장 타설 콘크리트와 같은 다른 콘크리트 부재에 접하여 콘크리트를 타설할 경우 철근에서 표면까지의 최소피복두께는 다음 요구조건을 만족하면 표 4.4-3의 부착에 대한 최소피복두께 값으로 감소시킬 수 있다.

① 콘크리트 강도가 25MPa 이상이다.

② 콘크리트 표면이 외기에 노출된 시간이 짧다.(28일 미만)

③ 접촉면이 거칠게 처리되어 있다.

(10) 노출 골재 등과 같은 요철 표면의 경우 최소피복두께는 적어도 5mm를 증가시켜야 한다.

(11) 일반적으로 EF와 EA 등급에 대해서는 4.4.4의 규정에 따라 정한 피복두께로 충분하다. 동결융해 작용(EF 등급)에 대해서는 연행 공기량의 확보가 중요하며, 제빙화학제를 사용하는 경우에는 혼화재료의 사용에 주의할 필요가 있다. 또한, 화학적 침식(EA 등급)의 경우는 시멘트의 화학 조성이 큰 영향을 미치므로 결합재의 선정에 주의를 기울여야 한다.

(12) 방수처리나 표면처리를 하지 않은 노출 콘크리트 바닥판의 피복두께는 마모에 대비하여 최소 10 mm만큼 증가시켜야 한다.

(13) 내화를 필요로 하는 구조물의 피복두께는 화열의 온도, 지속시간, 사용골재의 성질 등을 고려하여 정하여야 한다.

<table>
<caption>
표 4.4-3 부착에 대한 요구사항을 고려한 최소피복두께 <img src="../../assets/06d34c6d28cf0cdd960d3375d4888a66e2b40ef4e4efcf959a6c955ff55c55c6.gif" alt="KCSC image">
</caption>
<tbody>
<tr>
<td>
강재의 종류</td>
<td>
최소피복두께1 (<img src="../../assets/b0f015d28179c8654e09ed47215366e9bab3f200e062877d57d91a2ea552eb39.gif" alt="KCSC image">)</td>
</tr>
<tr>
<td>
일반</td>
<td>
철근 지름</td>
</tr>
<tr>
<td>
다발</td>
<td>
등가 지름(4.5.7.1 참조)</td>
</tr>
<tr>
<td>
포스트텐션부재</td>
<td>
∙ 원형 덕트 경우 : 덕트의 지름
∙직사각형 덕트 경우 : 작은 치수 혹은 큰 치수의 1/2배 중 큰 값으로서 50mm이상인 값 <br>
      단, 두 종류의 덕트에 대하여 피복두께가 80 mm 보다 큰 경우는 없음.</td>
</tr>
<tr>
<td>
프리텐션부재</td>
<td>
∙ 강연선 및 원형 강선 경우 : 지름의 2배
∙ 이형 강선 경우 : 지름의 3배 </td>
</tr>
<tr>
<td colspan="2">
주  1) 공칭 최대 골재 치수가 32mm 보다 크다면 <img src="../../assets/3c3c219496f047075138760fc816e1234f9684cc653f7945ca7027387052a4b5.gif" alt="KCSC image"> 은 다짐을 위하여 5mm 증가시켜야 한다.</td>
</tr>
</tbody>
</table>

<table>
<caption>
표 4.4-4 철근 및 프리스트레싱 강재의 내구성을 고려한 최소피복두께, <img src="../../assets/8fee06cf8c857ee3268908f920aa7574273aeedc57ba4b9ffdc944566bf0bb64.gif" alt="KCSC image">(mm)
</caption>
<tbody>
<tr>
<td rowspan="2">
강재 종류</td>
<td colspan="7">
노출등급</td>
</tr>
<tr>
<td>
E0</td>
<td>
EC1</td>
<td>
EC2/EC3</td>
<td>
EC4</td>
<td>
ED1/ES1</td>
<td>
ED2/ES2</td>
<td>
ED3/ES3</td>
</tr>
<tr>
<td>
철근</td>
<td>
20</td>
<td>
25</td>
<td>
35</td>
<td>
40</td>
<td>
45</td>
<td>
50</td>
<td>
55</td>
</tr>
<tr>
<td>
프리스트레싱 강재</td>
<td>
20</td>
<td>
35</td>
<td>
45</td>
<td>
50</td>
<td>
55</td>
<td>
60</td>
<td>
65</td>
</tr>
</tbody>
</table>

##### 4.4.4.3 설계 편차 허용량

(1) 공칭피복두께는 최소피복두께에 설계 편차 허용량(<img src="../../assets/f84f45799ea3f6ea6d48585b97c16d13b1558b218991b48b6dfe96880f047630.gif" alt="KCSC image">)을 더하여야 한다. 소요 최소피복두께는 현장시공기준에 제시된 허용편차량에 따라 증가시켜야 하며, 이는 구조물의 종류에 따라 달라진다.

(2) 설계 편차 허용량 <img src="../../assets/f84f45799ea3f6ea6d48585b97c16d13b1558b218991b48b6dfe96880f047630.gif" alt="KCSC image">는 10mm를 적용한다.

(3) 특정 상황에 따라 설계 편차 허용량 <img src="../../assets/f84f45799ea3f6ea6d48585b97c16d13b1558b218991b48b6dfe96880f047630.gif" alt="KCSC image">는 감소시킬 수 있다.

① 모니터링 항목에 콘크리트의 피복두께 측정을 포함하는 품질보증 시스템을 적용하는 경우, 설계 편차 허용량 <img src="../../assets/f84f45799ea3f6ea6d48585b97c16d13b1558b218991b48b6dfe96880f047630.gif" alt="KCSC image"> 를 아래와 같이 감소시킬 수 있다.

<img src="../../assets/17cae8c2ef8e30b631fa59161d7b9d6d4e239fc9966728b7e0af9ee7ef07bee3.gif" alt="KCSC image">                 (4.4-3)

② 모니터링에 매우 정밀한 측정 장치를 사용하는 프리캐스트 부재 등은 설계 편차 허용량 <img src="../../assets/f84f45799ea3f6ea6d48585b97c16d13b1558b218991b48b6dfe96880f047630.gif" alt="KCSC image"> 를 아래와 같이 감소시킬 수 있다.

<img src="../../assets/61fab1f0fad110e6b37cf87767dc39a8b9e6db09349542677b1be849320976ed.gif" alt="KCSC image">                 (4.4-4)

(4) 울퉁불퉁한 표면에 타설한 콘크리트의 최소피복두께는 일반적으로 증가시켜야 한다. 최소피복두께는 요철 메우기 등 미리 준비된 지면에 타설한 콘크리트에 대하여는 20mm, 토양에 직접 타설한 콘크리트에 대하여는 50mm이다. 요철 마감과 골재가 노출된 경우와 같은 표면 상태에서는 피복두께를 증가시켜야 한다.(4.4.4.2(12) 참조)

### 4.5 철근 상세

#### 4.5.1 일반

(1) 4.5의 규정은 기본적으로 정적하중이 주로 작용하는 이형철근, 철망, 프리스트레싱 강재에 적용한다. 일반적인 교량에 적용할 수 있으나, 지진, 기계적 진동, 충격에 의한 동적하중이 작용하는 요소와 페인트, 에폭시, 아연 등으로 표면 처리된 도막철근에는 적용할 수 없다.

(2) 콘크리트 최소피복두께는 내구성 설계기준에 따른다. 경량콘크리트의 최소피복두께는 일반 콘크리트에 대해 정해진 콘크리트 최소피복두께에 5mm를 더해야 한다.

#### 4.5.2 철근 구부리기

##### 4.5.2.1 철근 구부림의 최소 내면 지름

(1) 철근을 구부릴 때는 철근 구부림에 의한 철근 자체의 손상을 막고, 구부린 철근 내부 콘크리트의 손상을 막을 수 있게 최소 내면 반지름 이상으로 구부려야 한다.

(2) 철근 구부림에 의한 철근 자체의 손상을 막기 위한 최소 내면 지름은 표 4.5-1과 같다.

표 4.5-1 철근 자체의 손상을 막기 위한 최소 내면 지름

(1) 일반 철근

<table>
<caption>
<br>
</caption>
<tbody>
<tr>
<td rowspan="2">
 </td>
<td colspan="2">
일반 철근</td>
</tr>
<tr>
<td>
D16이하의 철근</td>
<td>
D19이상의 철근</td>
</tr>
<tr>
<td>
원형철근</td>
<td>
1.25<img src="../../assets/6eb6fc2d3791892f194c7ac8f63029f51ff5b7ed519ab7ba7d3b07b166d12286.gif" alt="KCSC image"></td>
<td>
2.5<img src="../../assets/6eb6fc2d3791892f194c7ac8f63029f51ff5b7ed519ab7ba7d3b07b166d12286.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
이형철근</td>
<td>
2<img src="../../assets/6eb6fc2d3791892f194c7ac8f63029f51ff5b7ed519ab7ba7d3b07b166d12286.gif" alt="KCSC image"></td>
<td>
3.5<img src="../../assets/6eb6fc2d3791892f194c7ac8f63029f51ff5b7ed519ab7ba7d3b07b166d12286.gif" alt="KCSC image"></td>
</tr>
</tbody>
</table>

(2) 용접 후에 구부린 철근 또는 철망

<table>
<caption>
<br>
</caption>
<tbody>
<tr>
<td>
 </td>
<td>
용접철근이 내부에 있을 경우</td>
<td colspan="2">
용접철근이 외부에 있을 경우</td>
</tr>
<tr>
<td>
 </td>
<td>
<img src="../../assets/88fc01f18b55d9b70c4a4275887b60fc1762013f4bb55066013c97d4e228cccc.gif" alt="KCSC image"></td>
<td colspan="2">
<img src="../../assets/c6d90936c1448e1d5648a86f71b7d02aa8e01e5476a4c570aaa1ff0e0563d79a.gif" alt="KCSC image"></td>
</tr>
<tr>
<td rowspan="2">
최소 내면 반지름</td>
<td rowspan="2">
2.5<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/5a28db8c5c50f7518feb6cac7050987facfbb59784235411a9f53c9fd48d9df5.gif" alt="KCSC image"></td>
<td>
2.5<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
<img src="../../assets/2e79172acefc79aa66c90fc0d7f12bb5912667849946304446d2b1acfabe90ab.gif" alt="KCSC image"> 또는 곡선 영역에서의 용접</td>
<td>
10<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">*)</td>
</tr>
<tr>
<td colspan="4">
주*) 용접 품질에 따라서 곡선 영역의 최소 내면 반지름을 2.5<img src="../../assets/b2007512ec0f37738e60075097a5d732f0a6160059569e1f3a3acbe717854e81.gif" alt="KCSC image">까지 줄일 수 있다. 감소가 가능한 용접품질은 prEN ISO 17660 Annex B에 준한다.</td>
</tr>
</tbody>
</table>

(3) 구부린 철근 내부의 콘크리트 손상은 다음의 조건을 만족하는 경우에는 따로 고려하지 않을 수 있다.

① 구부린 영역의 끝점에서 정착길이가 ＞ 5<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 이거나 철근이 표면 근처에 있지 않고 구부린 위치에 배근된 횡방향 철근의 지름이 ＞ <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 인 경우

② 구부린 철근의 내면 지름이 표 4.5-1보다 큰 경우

위의 조건을 만족하지 않는 경우에 콘크리트의 손상을 막기 위한 최소 내면 지름은 식 (4.5-1)과 같다.

<img src="../../assets/3bbcb9aff078abd096cbb2f8153c178fddde7bb9143fac79c266acbb827315e1.gif" alt="KCSC image">≥<img src="../../assets/29fe441c03cd39824cb24818f48f38b53cef67925509148a04042242705944a7.gif" alt="KCSC image">                (4.5-1)

여기서, <img src="../../assets/1c6c44d705d99e7c6d47b3e6583f3e4cd8fd5267a4559be5c23ccc0b8dade1a5.gif" alt="KCSC image">= 철근 또는 서로 접촉된 철근망의 굽힘 시작점 위치에서의 극한하중에 의한 인장력

<img src="../../assets/3bbcb9aff078abd096cbb2f8153c178fddde7bb9143fac79c266acbb827315e1.gif" alt="KCSC image">= 구부림 지름

<img src="../../assets/bdf76d6f0133aee8e108d74a1f7c3cf0d26d6d1c6d89e727de579d8e2a9bc124.gif" alt="KCSC image"> = 굽힘 면에 수직인 철근(접촉된 철근망)의 중심사이 거리의 1/2, 부재 표면에 인접한 철근 또는 철근망의 경우 <img src="../../assets/bdf76d6f0133aee8e108d74a1f7c3cf0d26d6d1c6d89e727de579d8e2a9bc124.gif" alt="KCSC image">는 피복두께에 <img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image">/2를 더하여야 한다.

이 식에서 <img src="../../assets/9f6555dc0fb32c46f21bb42882abe8005e4b5d7aabcc4bc539e54d2ac01b2834.gif" alt="KCSC image">는 <img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">≤55MPa의 설계압축강도 보다 클 수 없다.

#### 4.5.3 철근의 간격

##### 4.5.3.1 철근의 최소간격

(1) 현장 타설 콘크리트에서 철근의 수평 순간격은 다음 값 이상으로 하여야 한다.

① 철근 공칭지름의 1.5배

② 굵은 골재 최대치수의 1.5배

③ 40mm

(2) 공장 또는 공장과 같은 관리조건 하에 제작된 프리캐스트 콘크리트에서 철근의 수평 순간격은 다음 값 이상으로 하여야 한다.

① 철근의 공칭지름

② 굵은골재 최대치수의 1.33배

③ 25mm

(3) 교량 바닥판을 제외한 구조요소에서, 각 단 사이의 순간격이 150mm 이하인 다단배근의 경우 상하철근은 동일 연직면 내에 배치되어야 하며 각 단 간의 연직 순간격은 25mm 이상, 철근의 공칭지름 이상으로 하여야 한다.

(4) (1), (2), (3)에 규정된 철근사이의 순간격 제한값은 겹침이음과 겹침이음 사이 또는 겹침이음과 철근 사이의 순간격에도 적용된다.

##### 4.5.3.2 철근의 최대간격

철근의 최대 간격은 4.6의 규정에 따라야 하고 4.2.3.2의 최소철근량을 만족하도록 해야 한다.

##### 4.5.3.3 프리스트레싱 강재 및 덕트의 최소 간격

(1) 프리텐션 강연선

① 4.5.5.7에 규정된 정착길이 이내에 있는 부재의 양 단부에서 프리텐션 강연선(피복이 있는 것도 포함)의 순간격은 골재 최대치수의 1.33배 이상으로 하여야 하며 중심 간격은 표 4.5-3의 값 이상으로 하여야 한다.

<table>
<caption>
표 4.5-3 프리텐션 강연선의 중심 간격
</caption>
<tbody>
<tr>
<td>
강연선 지름 (mm)</td>
<td>
간격 (mm)</td>
</tr>
<tr>
<td>
15.2
14.3
 </td>
<td>
50</td>
</tr>
<tr>
<td>
12.7
11.1
 </td>
<td>
44</td>
</tr>
<tr>
<td>
9.5</td>
<td>
38</td>
</tr>
</tbody>
</table>

② 실물실험에 의하여 검증된다면 부재단부에서 프리텐션 강연선의 순간격을 감소시켜도 좋다.

③ 강연선 다발 사이의 순간격은 골재 최대치수의 1.33배 이상, 25 mm 이상으로 하여야 한다. 프리텐셔닝 강연선을 절곡하는 경우 절곡하는 위치와 절곡위치 사이에서는 상하로 접촉하는 다발을 형성할 수 있다. 상하로 접촉하는 다발 이외의 다른 방법으로 다발을 형성할 때에는 다발을 구성하는 강연선의 수가 4개 이하가 되어야 한다.

(2) 평면상 곡선이 아닌 포스트텐션 덕트

① 직선으로 배치되는 포스트텐션 덕트의 순간격은 38mm 이상 또는 굵은골재 최대치수의 1.33배 이상으로 하여야 한다.

② 정착부로부터 900mm 이내인 구간에서 덕트 간의 간격이 상기 규정대로 유지된다면 3개 이하의 덕트를 다발로 사용해도 좋다. 세그멘탈공법 이외에는 덕트다발 사이의 수평 순간격은 100mm 이상으로 하여야 한다. 2개 이상의 평면으로 배치되는 덕트는 동일평면에서 2개까지의 덕트를 다발로 만들 수 있다. 덕트 다발의 연직 순간격은 38mm 이상, 굵은골재 최대치수의 1.33배 이상으로 하여야 한다.

③ 프리캐스트공법에서 덕트다발의 수평 순간격은 75mm까지 감소되어도 좋다.

(3) 곡선 포스트텐션 덕트

곡선 덕트의 순간격은 4.6.2.10에 규정된 바와 같은 긴장재 횡구속을 위해 요구되는 간격 이상으로 하여야 하며 직선 덕트에 요구되는 순간격보다 작아서는 안 된다.

##### 4.5.3.4 슬래브에서의 프리스트레싱 강재와 덕트의 최대간격

(1) 프리캐스트 슬래브의 프리텐션 강연선은 합성슬래브 총 두께의 1.5배 이하, 450mm이하의 간격으로 대칭으로 등분포 배치되어야 한다.

(2) 슬래브의 포스트텐션 긴장재는 중심간의 간격이 합성슬래브 최소두께의 4배 이하여야 한다.

#### 4.5.4 철근의 정착

##### 4.5.4.1 일반사항

각 단면의 철근에서 계산된 힘이 매입길이, 갈고리나 기계적 장치, 또는 이들의 조합에 의해 단면의 양 측에서 발휘될 수 있도록 철근을 정착하여야 한다. 갈고리는 인장철근을 정착하는 데만 유효하다.

##### 4.5.4.2 표준갈고리

(1) 종방향 철근의 표준갈고리는 구부림 각도가 90°에서 150̊ 사이, 150° 이상인 경우, 루프(loop), 횡방향 철근이 용접된 경우로 구분할 수 있다. 각 표준갈고리는 다음 규정을 만족하여야 한다.

① 구부림 각도가 90°에서 150° 사이인 경우에 구부린 반원 끝에서 5 <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 이상 더 연장되어야 한다.

② 구부림 각도가 150° 이상인 경우에̊ 구부린 반원 끝에서 5<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 이상 더 연장되어야 한다.

③ 루프인 경우에는 양 가지가 같이 힘을 받는 것으로 한다.

④ 횡방향 철근이 용접된 경우에 횡방향 철근의 지름은 종방향 철근 지름의 0.6배 보다는 커야 한다.

<img src="../../assets/e9968ea0f1aabb44ef4c72cba7a597f4054851e521a8ab8df8b587df661c712e.gif" alt="KCSC image">

그림 4.5-1 표준 갈고리

(2) 표준 갈고리의 정착길이는 등가인장 직선 정착길이로 계산한다. 직선철근이 아닌 경우의 정착길이 계산은 4.5.4.4와 4.5.4.5의 방법을 따른다.

##### 4.5.4.3 부착강도

(1) 극한상태의 부착 강도는 부착파괴에 대해 충분한 여유를 가지고 있어야 한다.

(2) 이형 철근의 부착강도에 대한 설계값은 다음과 같이 취한다.

<img src="../../assets/2d66e659868889b25ae80790a411892d56d2ea1a48045bf7798330f0839d0107.gif" alt="KCSC image">                    (4.5-2)

여기서, <img src="../../assets/8e4eb5c4ec6d7d8de37fe29d7fa1d89d4fde6161c597df4250b2435794378ebd.gif" alt="KCSC image">= 콘크리트 기준인장강도 <img src="../../assets/a6b9d15a3692c7a5b9824b84427700dabc1054a8bcfc0ff582c53ade74fecd42.gif" alt="KCSC image">

<img src="../../assets/7e237ca36b16391d29431e9dc3cd4e6adc480b79a4592de29a87f9905707db01.gif" alt="KCSC image"> = 콘크리트의 재료계수(표 1.4-1)

고강도 콘크리트의 경우 취성이 커지기 때문에 평균부착강도가 <img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">=50MPa일 때의 값 이상으로 커진다는 것이 입증되지 않으면 <img src="../../assets/7ab99d1fe7bd529bced8a214a0d61ce93b8ea6e5adbb6c811ffadc0e76a7340e.gif" alt="KCSC image">값은 <img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">=50MPa일 때의 값(<img src="../../assets/0e9b2c34bb2734f894e7125c98544351202f76ad325027f15c6411e4ad8a306b.gif" alt="KCSC image">3.07MPa)로 제한되어야 한다.

<img src="../../assets/0138f6897e0bf6de05399f88d98085bd5a7cf7f84b9cbf4feeb7b56bf97f9c5e.gif" alt="KCSC image"> = 부착조건과 콘크리트 타설 시의 철근의 위치에 관계되는 계수,

<img src="../../assets/0138f6897e0bf6de05399f88d98085bd5a7cf7f84b9cbf4feeb7b56bf97f9c5e.gif" alt="KCSC image"> = 1.0 : 양호한 조건의 경우

<img src="../../assets/0138f6897e0bf6de05399f88d98085bd5a7cf7f84b9cbf4feeb7b56bf97f9c5e.gif" alt="KCSC image"> = 0.7 : 그 외의 경우와 양호한 부착조건이 아닌 슬립폼으로 만들어진 구조 부재 내의 철근의 경우

<img src="../../assets/bab2be6026dd0153df3ce93d750c22710f792944f067cbb807f6d90b4f181230.gif" alt="KCSC image"> = 철근의 지름에 관계되는 계수

<img src="../../assets/bab2be6026dd0153df3ce93d750c22710f792944f067cbb807f6d90b4f181230.gif" alt="KCSC image"> = 1.0, <img src="../../assets/b2007512ec0f37738e60075097a5d732f0a6160059569e1f3a3acbe717854e81.gif" alt="KCSC image">＜32mm

<img src="../../assets/bab2be6026dd0153df3ce93d750c22710f792944f067cbb807f6d90b4f181230.gif" alt="KCSC image"> = (132-<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">)/100, <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">＞32mm의 경우

<img src="../../assets/5d7a9af8bc5f2d794609f1888660a2de27cd6e966645c9ff4adacc18a93b815f.gif" alt="KCSC image">

a)와 b) 모든 철근이 양호한 부착조건

c)와 d) 빗금치지 않은 영역-양호한 부착조건 빗금 친 영역-불량 부착조건

그림 4.5-2 부착조건

##### 4.5.4.4 기본정착길이

(1) 기본정착길이(<img src="../../assets/101ec4053e2b2d243d5dfb65d2013b6d21e1f61da26c26211d464bd9af219839.gif" alt="KCSC image">)는 균일한 부착응력 <img src="../../assets/f9fe3d362770ef746fc2394c10f673ac12e6429eb0921ead0a3dbf3aba85b83c.gif" alt="KCSC image">을 가정하여 철근의 힘 <img src="../../assets/7ef5b35bd2c4524e8976c97bd3173a6e65834d5a4af9d97fb535b0041ecf31c0.gif" alt="KCSC image">를 정착하는데 필요한 직선구간 길이이다. 기본정착길이의 산정에는 철근의 종류와 철근의 부착특성을 고려하여야 한다.

(2) 절곡 철근의 정착길이는 철근의 중심선을 따라 잰 값으로 한다.

(3) 지름이 <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">인 철근의 기본적인 정착길이는 다음과 같다.

<img src="../../assets/985c5e860deaf3a49160a8b0576fc20d831eda39887c5f47807b8070f11003c3.gif" alt="KCSC image">                     (4.5-3)

여기서, <img src="../../assets/5f25b873c44510bb698c85698abf7ba6eb2e75365b1863e15bbadef320a1d87e.gif" alt="KCSC image">：철근의 설계 응력

<img src="../../assets/f9fe3d362770ef746fc2394c10f673ac12e6429eb0921ead0a3dbf3aba85b83c.gif" alt="KCSC image">는 4.5.4.3에서 계산한 값이다.

(4) 와이어나 철근의 다발(pairs of wires/bars)이 용접된 섬유구조(welded fabric)인 경우에는 식 (4.5-3)의 지름 <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">는 등가의 지름 <img src="../../assets/475ccad6b3a1401ab86c32a516f4ae56f6f235a7d15d86d3a08ed6f178a69943.gif" alt="KCSC image">로 바꾸어 계산한다.

##### 4.5.4.5 설계정착길이

(1) 설계정착길이는 다음 식으로 계산한다.

<img src="../../assets/36dffdc961f1820727996053221c13347ab01a9e701547ad7654e64d99e2ce52.gif" alt="KCSC image">                 (4.5-4)

여기서 <img src="../../assets/b8a35f6e846190186f04fb5138b893d36e26f8acb373ef8c99ade3d43dcadee4.gif" alt="KCSC image">는 표 4.5-4의 계수이다.

<img src="../../assets/82914d6b52a1ee215d4702ca23073f8230a1723d48f056768763e8c96cfdb206.gif" alt="KCSC image"> : 적절한 피복두께를 가진 철근의 형상효과(그림 4.5-1 참조)

<img src="../../assets/37661b3630a1af3e1bb10da0ce6c0734d4d14e59737db8ee3c32f0da03862cd6.gif" alt="KCSC image"> : 콘크리트 피복두께의 효과(그림 4.5-3 참조)

<table>
<caption>
그림 4.5-3 보와 슬래브에서 <img src="../../assets/2fb9ef245660c84ebd04bab9e319c263abceea85a575ed7a6627d6308a0d76cb.gif" alt="KCSC image">의 크기
</caption>
<tbody>
<tr>
<td colspan="3">
<img src="../../assets/433ef14b9d324ac15694e2ec9a37afcf2da7de26bb0f2beda7c412fdacb99228.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
        a) 직선 철근</td>
<td>
b) 굽힘 철근 또는 갈고리</td>
<td>
c) 루프 철근</td>
</tr>
<tr>
<td>
<img src="../../assets/9c802d0b95f860fcfb8a6d58410c32f9d9afd68928ebed9316feea7b7cb9cc8c.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/aa36488e5cd2713ff3cc248dba82bcadd11d2ad65d47dc8ce58677f7d59d0fb4.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/c9e9dbec99ee5440e5234ffff1695f42c35c5dac875701c94e2bdd9fa6d81722.gif" alt="KCSC image"></td>
</tr>
</tbody>
</table>

<img src="../../assets/d2afcac7b002e63d07c1f9cbe508d2c5ce095e4432b7d6e08f44f4973940ed3a.gif" alt="KCSC image"> : 횡철근에 의한 구속 효과

<img src="../../assets/6c2f3ca48b0d482c877b5d7866d79bad30a05cbfc277000449b3cff169bc7b4a.gif" alt="KCSC image"> : 설계정착길이 <img src="../../assets/e699028eda02a22ad728c87f73c4068b10d47d9fd502c7ad716e3763ab385a09.gif" alt="KCSC image">내에 하나 또는 하나 이상의 용접된 횡철근의 영향, 여기서 <img src="../../assets/f8b3c766c3db0dd271d1a5d898bbd370b769eaaa6e8c5e027c36d6af7d0086d1.gif" alt="KCSC image">는 횡철근의 지름으로 <img src="../../assets/18f3bab8c3eb3a6c971724391c60f93afc12cafeb20ddfe3b87c99fadc2dcd8a.gif" alt="KCSC image">이어야 한다.

<img src="../../assets/b0d4b10867ed230bd7c2be7c2c205e609b32af505f05efac883adf77bc5a9ddb.gif" alt="KCSC image"> : 설계정착길이를 따라 발생하는 쪼갬 면(plane of splitting)을 가로지르는 압력에 대한 효과 (<img src="../../assets/1d4f518a17c77df43490f411015c64e3a4621b572f0919b5674dc35c4f3536a1.gif" alt="KCSC image">)의 곱 ≥ 0.7

<img src="../../assets/26f338987cd5889bb84ecea11e4577aca2fb9f768d7b29a5ad280bdd5648ad9b.gif" alt="KCSC image"> : 표준갈고리의 전 정착길이에 배근된 띠철근이나 스터럽에 의한 구속 효과

여기서 표준갈고리란 그림 4.5-3의 조건을 만족하는 갈고리를 뜻한다.

<img src="../../assets/101ec4053e2b2d243d5dfb65d2013b6d21e1f61da26c26211d464bd9af219839.gif" alt="KCSC image"> : 식 (4.5-3)과 같다.

<img src="../../assets/4cf7f3b8289f0779649be100f10db25816cdc104d0544e1bffb0d6b8a736444a.gif" alt="KCSC image"> : 다른 제한 조건이 더 이상 적용되지 않는 경우, 최소 정착길이

∙ 인장측에서의 정착길이 : <img src="../../assets/7bf228350a98c57ec528385826f6a563ad2b22ce603be16bebedaadbcd836780.gif" alt="KCSC image">

∙ 압축측에서의 정착길이 : <img src="../../assets/4e739e251dacfeb5ebaa713d53c9c6115f16cf2ffb1cf209f6de41b0763cb2a9.gif" alt="KCSC image">

<table>
<caption>
표 4.5-4 계수 <img src="../../assets/4914961a171d2a37cd24d243148c065c129c9d5b0677e68969aa5ad9744a4134.gif" alt="KCSC image">
</caption>
<tbody>
<tr>
<td rowspan="2">
영향 인자</td>
<td rowspan="2">
정착부 형태</td>
<td colspan="2">
철근</td>
</tr>
<tr>
<td>
인장측</td>
<td>
압축측</td>
</tr>
<tr>
<td rowspan="2">
철근의 형상</td>
<td>
직선</td>
<td>
<img src="../../assets/463c903658f746e6dd83f806937449bb29feccdaa54a57e6d2ba60d0914e0561.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/463c903658f746e6dd83f806937449bb29feccdaa54a57e6d2ba60d0914e0561.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
직선 외 형태
(그림 4.5-1(a),(b),(c))</td>
<td>
<img src="../../assets/1871e53c5c74e57ff66fe3bb76174c25293377ac74300cea21046a0104178dc4.gif" alt="KCSC image">이면 <img src="../../assets/282c0b55429cdfec4562a9cf9871813310ba99fbcb5b3c570a50b411ef26c254.gif" alt="KCSC image">
아니면 <img src="../../assets/a445876439ecbdc7e1298fd0bd0e0e86a3866b6923db0462ef59087dea7a8cc1.gif" alt="KCSC image">
(<img src="../../assets/2fb9ef245660c84ebd04bab9e319c263abceea85a575ed7a6627d6308a0d76cb.gif" alt="KCSC image">에 대한 크기는 그림 4.5.3 참조)</td>
<td>
<img src="../../assets/463c903658f746e6dd83f806937449bb29feccdaa54a57e6d2ba60d0914e0561.gif" alt="KCSC image"></td>
</tr>
<tr>
<td rowspan="2">
콘크리트 피복</td>
<td>
직선</td>
<td>
<img src="../../assets/2d5a1662c7bb12781771d342637a15f43bd997e300b2ac40d40e21deb83b282f.gif" alt="KCSC image">
<img src="../../assets/7357316badcc1e84fa8b5ec3771eec6a1db55f8d68fe6d16db9e1a33d5e4c516.gif" alt="KCSC image">
<img src="../../assets/78a18792cc7585d8d0adffc1e961672380ce33e17ae4ffec8c95e9d0cb3a69c9.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/8cdef2c118184e7b5b5436f2606813c55274dc5820b12a9cb09b44414b0cff2a.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
직선 외 형태
(그림 4.5-1(a),(b),(c))</td>
<td>
<img src="../../assets/3c04408b0c0f73e8bc4017f02d78b1ff65eb09439ec040d13c3fbc1f0b4462c5.gif" alt="KCSC image">
<img src="../../assets/7357316badcc1e84fa8b5ec3771eec6a1db55f8d68fe6d16db9e1a33d5e4c516.gif" alt="KCSC image">
<img src="../../assets/78a18792cc7585d8d0adffc1e961672380ce33e17ae4ffec8c95e9d0cb3a69c9.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/8dddc8c1f2e1abb0b45c853581b3c43028413efb0fed50bbcbb3bee1d73f66b1.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
주철근에 용접되어 있지 않는 횡철근에 의한 구속</td>
<td>
모든 형태</td>
<td>
<img src="../../assets/21ac3fc14045700af64f59435bc57b95d9d82c02eda8eaff36e9b20dab0547ed.gif" alt="KCSC image">
<img src="../../assets/7357316badcc1e84fa8b5ec3771eec6a1db55f8d68fe6d16db9e1a33d5e4c516.gif" alt="KCSC image">
<img src="../../assets/78a18792cc7585d8d0adffc1e961672380ce33e17ae4ffec8c95e9d0cb3a69c9.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/87f8a089ef19e3640b6e1e7087891b1685c4545224cd18595146c889e703e6bf.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
용접된 횡철근에 의한 구속*</td>
<td>
모든 형태
그림 4.5-1(d)에 의한 위치와 크기</td>
<td>
<img src="../../assets/ff19feeabd75a8d4694c449e6c893b97e559ff7d2e687e7153afe3d948864a85.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/ff19feeabd75a8d4694c449e6c893b97e559ff7d2e687e7153afe3d948864a85.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
횡방향 압력에 의한 구속</td>
<td>
모든 형태</td>
<td>
<img src="../../assets/b152ce4cd5ecceaa1dd93f228a737b1d306f4d19003fc596ca566ec73a84f440.gif" alt="KCSC image">
<img src="../../assets/7357316badcc1e84fa8b5ec3771eec6a1db55f8d68fe6d16db9e1a33d5e4c516.gif" alt="KCSC image">
<img src="../../assets/78a18792cc7585d8d0adffc1e961672380ce33e17ae4ffec8c95e9d0cb3a69c9.gif" alt="KCSC image"></td>
<td>
-</td>
</tr>
<tr>
<td rowspan="4">
표준갈고리</td>
<td>
그림 4.5-5와
그림 4.5-6을 만족하는 경우</td>
<td>
<img src="../../assets/6a5b565c9ce0256c44e2e353ede727a55778e31ebd824dd5b6afda734a72d65c.gif" alt="KCSC image"></td>
<td>
 </td>
</tr>
<tr>
<td>
그림 4.5-5와
그림 4.5-7을 만족하는 경우</td>
<td>
<img src="../../assets/e7678f3e146b99f61e1cf4474813502e6eb7bb73555025224f43c0e1a5de5200.gif" alt="KCSC image"></td>
<td>
 </td>
</tr>
<tr>
<td>
그림 4.5-5와
그림 4.5-6과
그림 4.5-7을 모두 만족하는 경우</td>
<td>
<img src="../../assets/9ea54c52797a10cd090ce8653eb6f293467bb2f131972f25cbfc36b0c19743c7.gif" alt="KCSC image"></td>
<td>
 </td>
</tr>
<tr>
<td>
그 외의 형태</td>
<td>
<img src="../../assets/addf5da309eee4308d052e00db667027c10447ef3482e6ad120a80d8e9c07f28.gif" alt="KCSC image"></td>
<td>
 </td>
</tr>
</tbody>
</table>

여기서,

<img src="../../assets/b4004f53aa3a68754886c9f9de64175237831fe79c6eb0f5254b9033707f64b1.gif" alt="KCSC image">                 (4.5-5)

<img src="../../assets/61b66cf715f22b74dd7e16e5c52d8233cf2744b17ce112a1cb20aff870ba379a.gif" alt="KCSC image">  : 설계정착길이 <img src="../../assets/e699028eda02a22ad728c87f73c4068b10d47d9fd502c7ad716e3763ab385a09.gif" alt="KCSC image">내의 횡철근의 단면적

<img src="../../assets/10184c5c4d5fc838f4374b2932b1f1919319ca819e65780dc51d654a02758c90.gif" alt="KCSC image">: 최소 횡철근의 단면적. (<img src="../../assets/120be0c30b691caeba1e487411b11d69501245cb1521a90e5755ba85c020d9c4.gif" alt="KCSC image">(보) , 0(슬래브))

<img src="../../assets/343fda875b48d06de42c115cad79018b9556b73c9838fd803449ddefb37c656a.gif" alt="KCSC image">     : 최대지름을 가진 정착철근 한 개의 단면적

<img src="../../assets/49d8a4e22320dcf1a3fee8f02489112f75379c24ed27d246dac6009883acf00f.gif" alt="KCSC image">     : 그림 4.5-4에 나타난 크기

<img src="../../assets/05d21b3708abd1bc1f9eada4fba57fd48344153a16a3f24a8e8679398fbf00f1.gif" alt="KCSC image">      : <img src="../../assets/b92a6d111730b1cde18a00adcb0e32a9b35e05e78e06d0bf11577e9eb7c28f84.gif" alt="KCSC image"> 내의 극한상태에서의 횡방향 압력(MPa)

\* 4.5.4.7에 따르면 직접 지지부(direct support)의 경우, <img src="../../assets/e699028eda02a22ad728c87f73c4068b10d47d9fd502c7ad716e3763ab385a09.gif" alt="KCSC image">는 <img src="../../assets/4cf7f3b8289f0779649be100f10db25816cdc104d0544e1bffb0d6b8a736444a.gif" alt="KCSC image">보다 작아야 하고 지지부내에는 하나 이상의 횡방향 용접와이어를 배치해야 한다. 또한, 받침부 면으로부터 15mm 이상이어야 한다.

<img src="../../assets/4a326b99d1a4961d531305c3664898a80a6fb4a12771a1de874e4fb64ec4c2d8.gif" alt="KCSC image">

그림 4.5-4 보 또는 슬래브의 <img src="../../assets/b7a8e5b14854194d22afa5e3577de2390c5f00e9352420e90c3cd01e38bbbe5e.gif" alt="KCSC image">값

<table>
<tbody>
<tr>
<td>
<img src="../../assets/b1384607311e1ca6bbb35d3f8b79a39acd1569c7e72afbae87526bd82e7ca05c.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/bb7e0d22d936ce64149fb8abc90136cc6f6430987969282e8b3d86424c30ef16.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
그림 4.5-5 표준갈고리의 정착을 위한 갈고리 철근 상세 </td>
<td>
그림 4.5-6 표 4.5-4에 규정한 표준갈고리의 피복두께</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td>
<img src="../../assets/40683b7dda6accc51c0d493f558b35c4e988f20527d59e058f0407a9dfbc5702.gif" alt="KCSC image"></td>
</tr>
</tbody>
</table>

그림 4.5-7 표 4.5-4에 규정한 표준갈고리 연장부를 띠철근 또는 스터럽을 정착된

  철근에 평행으로 둘러싼 경우

##### 4.5.4.6 스터럽, 띠철근의 정착

(1) 스터럽, 띠철근은 일반적으로 절곡, 갈고리 또는 용접 횡철근에 의해 정착된다. 철근은 갈고리 또는 절곡의 안쪽에 배치하여야 한다.

(2) 정착은 그림 4.5-8에 의한다.

  용접은 EN10080과 EN ISO 17660에 부합되어야 하고 4.5.4.7(2)의 용접성능을 가져야 한다.

<img src="../../assets/f1f3286d329c9047f8e4aec101e07f13cc087823c9f07f5c8cd8d8bd7f5eda2d.gif" alt="KCSC image">

그림 4.5-8 스터럽, 띠철근의 정착

##### 4.5.4.7 용접철근에 의한 정착

(1) 정착은 4.5.4.5, 4.5.4.6에 따른다.

  콘크리트의 지압으로 횡방향 용접철근에 의하여 추가적인 정착력이 얻어진다.

  용접 조인트의 품질이 적절하다는 것을 보여야 한다.

<img src="../../assets/468c5b4dee1043938a0f0371387066b6e52390e94ed6de0984e7b345231b326d.gif" alt="KCSC image">

그림 4.5-9 정착장치로서의 횡방향 용접철근

(2) 횡방향 용접철근(지름 14mm-32mm) 하나의 정착력은 다음과 같이 계산된다.

<img src="../../assets/2f6b86e63afe025fb3a23735759e8de42aed3de02841227c8cfaef9a8d5cdd33.gif" alt="KCSC image">                    (4.5-6)

여기서, <img src="../../assets/a023103ea488a3e3888d8f55c5961c0b405d95048497c7c61a2c1aa2fbbd4da1.gif" alt="KCSC image"> = 용접의 설계전단강도(항복력 <img src="../../assets/e71999a85cc357c9684bc6c6b79bbe36c43ca933674c7ba77dc54235acd0b995.gif" alt="KCSC image">에 계수를 곱하여 정한다. 예를 들어 <img src="../../assets/2662470c3d713c8f07d02df8e5388f5e268b34b963e54785537dd3755c56c8d3.gif" alt="KCSC image">, <img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image">는 정착철근의 단면적, <img src="../../assets/6bde0394f2538ff300bd36d27786929267df4f7d6f72de721b19f915ebc65507.gif" alt="KCSC image">는 설계 항복강도)

<img src="../../assets/b56585c0fce12da5524155fc3ecf862643b20122b732dcd601a299dc233f2c18.gif" alt="KCSC image"> = 횡방향 철근의 설계길이

<img src="../../assets/9b1f0796a4c0d90ae7cb42a0af19ae0a5e5b8d0cc420a9f0d46e98a7c46bec5f.gif" alt="KCSC image">  = 횡방향 철근의 길이

<img src="../../assets/2bb128173b9fea02d79447d92a07d9e94cf87b9b797b8f51be1e7ea94ef268a5.gif" alt="KCSC image"> = 횡방향 철근의 지름

<img src="../../assets/d998a233caa5b9d72c07c95f86c592e130f2b8f218f4b7d5a34922f9b7ccc0b9.gif" alt="KCSC image">  = 함수 (<img src="../../assets/f913fae936695052d5868a36fe5ee21756d38c7f2cf233a11bcc7b3b646a05e2.gif" alt="KCSC image">)

<img src="../../assets/b5161d9e59d2a24b083030149c7e6e6c41ba152e35ae9368017ef521294a8df7.gif" alt="KCSC image">  = 형상과 관련 있는 함수(<img src="../../assets/882d1df70b86c228df0b8464b310823a57f3b7c2feb177f90d53447a126ce85d.gif" alt="KCSC image">)

<img src="../../assets/70d6b1587a33ab04406541da1bf4ead479b11c3494aad2051c9cbb3087510e25.gif" alt="KCSC image">  = 양쪽철근에 수직한 콘크리트 피복두께

(3) 같은 크기의 두 철근이 정착되는 철근의 맞은 편에 용접되는 경우의 정착력은 식 (4.5-6) 값의 두 배로 한다.

(4) 두 철근이 <img src="../../assets/e32b229785dbe1407d098d22e67173a1ab3605af97a40fa4ad873238b8818216.gif" alt="KCSC image">의 최소 간격으로 같은 면에 용접되는 경우에는 정착력을 1.4배 한다.

(5) 공칭지름 12mm 이하의 <img src="../../assets/f3e71e5099b416ceaae339ec547223da87bab9855eae4c53e096014da5ccbd0a.gif" alt="KCSC image"> 철근의 경우, 용접된 횡철근의 정착력은 주로 용접 조인트의 설계강도에 의해 결정 된다. 최대 지름 12 mm의 용접된 횡철근의 정착력은 다음 식으로 계산된다.

<img src="../../assets/6406eaa19e8ca1c6eb0e993047d7d6a3fc26578a76afeb3d020dbb045f113a71.gif" alt="KCSC image">                 (4.5-7)

여기서, <img src="../../assets/a1fa1e0ed4b55406db0a800d47919d0103ddf2482a6b836eb7cae09fe73b693b.gif" alt="KCSC image"> = 용접의 설계전단강도(식 (4.5-6) 참조)

<img src="../../assets/f8b3c766c3db0dd271d1a5d898bbd370b769eaaa6e8c5e027c36d6af7d0086d1.gif" alt="KCSC image"> = 횡방향 철근의 지름 <img src="../../assets/f5600adc3f882fc7646133c3c60b032e13b8219b855e71a3394cf25cac13a367.gif" alt="KCSC image">

<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">  = 정착철근의 지름 <img src="../../assets/2871db84a3820a61bf230238d472b946b1f939dc1cc5feb53dd9c39fe02ffb41.gif" alt="KCSC image">

<img src="../../assets/f8b3c766c3db0dd271d1a5d898bbd370b769eaaa6e8c5e027c36d6af7d0086d1.gif" alt="KCSC image"> 보다 작은 간격으로 두개의 용접된 철근을 사용하는 경우, 식 (4.5-7)의 정착길이는 1.4배 하여야 한다.

##### 4.5.4.8 기계적 장치에 의한 정착

(1) 콘크리트에 손상을 주지 않고 철근의 강도를 발휘할 수 있도록 설치한 어떠한 기계적 장치도 정착장치로 사용해도 좋다. 기계적 정착장치의 거동은 시험에 의해 입증되어야 한다.

(2) 철근의 정착은 기계적 장치와 철근의 최대 응력점과 기계적 정착장치 사이 철근의 추가 매입길이의 조합으로 이루어져도 좋다.

(3) 기계적 정착과 정착장치를 사용한다면 상세한 내용이 설계도서에 제시되어야 한다.

#### 4.5.5 철근의 이음

##### 4.5.5.1 일반사항

(1) 철근에 작용하는 힘은 다음의 방법으로 다른 철근에 전달된다.

① 겹침이음

② 용접

③ 기계적 장치

(2) 철근의 이음 및 이음부를 엇갈리게 배치하는 것에 대한 허용 위치, 형태 및 치수는 설계도서에 명시되어야 한다.

##### 4.5.5.2 겹침이음

(1) 철근 사이의 겹침이음 상세는 다음과 같아야 한다.

① 하나의 철근에서 다른 철근으로의 하중전달이 확실하여야 한다.

② 이음부 근처에서 콘크리트의 박리가 발생하지 않아야 한다.

③ 구조물의 성능에 영향을 주는 커다란 균열은 발생하지 않아야 한다.

(2) 겹침이음

① 철근 사이에서 서로 엇갈리게 배치하고 응력이 큰 영역에서는 배치하지 않는다. 예외는 (4)와 같다.

② 일반적으로 대칭으로 배치한다.

(3) 겹침이음 철근의 배치는 그림 4.5-10을 따른다.

① 겹침이음된 두 철근 사이의 횡방향 순거리는 4<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 또는 50mm 이하이어야 한다. 이를 만족하지 못하는 경우, 겹침이음 길이는 4<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 또는 50mm를 넘는 순간격만큼 동등한 길이로 증가시켜야 한다.

② 인접한 두 겹침이음의 축방향 거리는 겹침이음 길이(<img src="../../assets/bc242a6eaf9abacc191cd3fc666bcee41494013eadd662d5dcae2fa803740e00.gif" alt="KCSC image">)의 0.3배 이상이 되어야 한다.

③ 인접한 겹침이음의 경우, 철근사이의 순거리는 2<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 또는 20mm 이상이 되어야 한다.

(4) (3)에 부합되는 경우, 인장측에서의 철근의 겹침이음 허용비율은 모든 철근이 한층에 배치되어 있을 경우 100%로 할 수 있다. 만약, 철근이 여러 층에 배치되어 있는 경우에는 50%로 감소시켜야 한다.

압축측의 모든 철근과 배력 철근은 한 단면에서 겹침이음이 되어도 된다.

<img src="../../assets/9734ce2c22111e6b268f9d4a6ecef2b575c3c2b673d4f6511df5418119304e56.gif" alt="KCSC image">

그림 4.5-10 인접 겹침이음

##### 4.5.5.3 겹침이음 길이

(1) 설계 겹침이음길이는 다음과 같이 계산한다.

<img src="../../assets/2f23b07a22b7307a93d9501d69cb3cba89b5e8dd1a19ee4f9e64df3e2dd6f486.gif" alt="KCSC image">           (4.5-8)

여기서,

<img src="../../assets/8b09f455568139bc043c034b268b6abd89e9bea74efbe860e60e2e43229e95bf.gif" alt="KCSC image">            (4.5-9)

<img src="../../assets/c6b7cf128c49e402fbf72809d4c93a8bf33a1e8fb6dbbc1c262f794a892d4e9b.gif" alt="KCSC image">의 값들은 표 4.5-4와 같다. 그러나, <img src="../../assets/d2afcac7b002e63d07c1f9cbe508d2c5ce095e4432b7d6e08f44f4973940ed3a.gif" alt="KCSC image">의 계산에 있어서 <img src="../../assets/f6e347ac0019f6509ed5ba5b46b594a572bdfb51f1210d1e95a3ff4c15e65ddd.gif" alt="KCSC image">는 <img src="../../assets/1bf270786927e43df0a4e4523b33b277dfeb3b1e9e9219abe7504aeaf8c2fbfa.gif" alt="KCSC image">로 하여야 한다. <img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image">는 겹침이음철근 1개의 면적이다. <img src="../../assets/ca7afee27b7a4935a0a2ba1b88fbbf3674b99048f4a84d77deddf159ec2de192.gif" alt="KCSC image">는 필요 철근 단면적이며, <img src="../../assets/94b05aa27d468cd030f410a902a0038907255a97f3105dbf535f8ae4d8436c33.gif" alt="KCSC image">는 사용한 철근의 단면적이다.

<img src="../../assets/cd550ffe62a64b27bb76b0d11ee4721a3c8adc101f88651753187f857ade4aa6.gif" alt="KCSC image">이지만 1.5를 넘어서는 안된다. 여기서, <img src="../../assets/cd7375825ad5a6d2bd4cbd1d182cccec70c83a4f5c811d8005a0e736f366fda5.gif" alt="KCSC image">은 고려하는 겹침길이의 중앙으로부터 0.65 <img src="../../assets/9856c010ae8b16c8d8124441ffa356022e66ff47b42cae51c64fee03610ce6d2.gif" alt="KCSC image">내에 겹침이음된 철근의 비이다.(그림 4.5-11참조) <img src="../../assets/4849b6494f5095ee2e8a43bd6b72571908cc0ba058632fc25be9c5e136d995df.gif" alt="KCSC image">의 값은 표 4.5-5에 주어져 있다.

<table>
<caption>
표 4.5-5 계수 <img src="../../assets/8c85effde127b3820b9df4ede4dcfc9563b5917b9abd58a3cc3c09bca232b234.gif" alt="KCSC image">의 값
</caption>
<tbody>
<tr>
<td>
총 단면적에 대한 겹침이음철근의 비율</td>
<td>
＜25%</td>
<td>
33%</td>
<td>
50%</td>
<td>
＞50%</td>
</tr>
<tr>
<td>
<img src="../../assets/e1c93693d797dd45c14a1f0803001b5b0e7bab12e64f6cee4cec679bf57de006.gif" alt="KCSC image"></td>
<td>
1</td>
<td>
1.15</td>
<td>
1.4</td>
<td>
1.5</td>
</tr>
<tr>
<td colspan="5">
주) 중간 값들은 보간법으로 결정할 수 있다.</td>
</tr>
</tbody>
</table>

<img src="../../assets/8198bf9097b33d1390302ad9b02a1abe28fbad3191a19109a5f3885558af7e8e.gif" alt="KCSC image">

주) 그림에서 Ⅱ번 철근과 Ⅲ번 철근은 고려하는 단면의 외측에 있다.
                     따라서 이경우의 겹침이음의 비율은 50%이고 <img src="../../assets/b5838581bcf29364582a9dbf25f64d7d7b2a44ee199f69034eb58801d7e4075c.gif" alt="KCSC image">=1.4이다.

그림 4.5-11 하나의 단면에서 겹침이음된 철근의 비율

##### 4.5.5.4 겹침이음 영역에서의 횡방향 철근

(1) 인장철근의 횡방향 철근

① 겹침이음 구역에서의 횡방향 인장력에 저항하도록 횡방향철근을 배치하여야 한다.

② 겹침이음 철근의 지름이 20mm 보다 작은 경우 또는 겹침이음철근의 비율이 어느 한 부분에서 25%보다 작은 경우에는, 전단철근이나 띠철근으로 배치된 횡방향 철근이 횡방향 인장력에 대해 충분하다고 가정할 수 있다.

③겹침이음 철근의 지름이 20mm 이상인 경우, 횡방향 철근의 전체면적<img src="../../assets/bc1ba5954affa07dcebb58696901cc1b4f03fc50de60400fc36534106c7aee03.gif" alt="KCSC image">(겹침이음된 철근에 평행한 모든 횡방향 철근 단면적의 합)은 겹침이음된 철근 하나의 면적(<img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image">)보다 작아서는 안된다(<img src="../../assets/1e632bd0a38415ff5339aa104fa49ca6395ff78d8d229eee2d1d18b3596bc32d.gif" alt="KCSC image">).

  횡방향 철근은 겹침이음 철근과 콘크리트 표면 사이에 겹침이음 철근의 방향에 수직으로 배치하여야 한다. 만약에 50% 이상의 철근이 한 지점에서 겹침이음되고 또한, 단면 내에서 이웃하는 겹침이음 사이의 거리(a)가 10<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 이하라면(그림 4.5-10 참조) 횡방향 철근은 띠철근 또는 단면 내에 정착되는 U형 철근형태로 배치하여야 한다.

④③의 횡방향 철근은 그림 4.5-12(a)에서와 같이 겹침이음의 바깥쪽 단면에 배치되어야 한다.

(2) 지속하중으로 압축력을 받는 압축철근의 횡방향 철근

인장을 받는 철근에 관한 규정 외에 겹침이음길이 양단의 바깥부분 4 <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> 안에 하나의 횡방향 철근을 배치하여야 한다. (그림 4.5-12(b))

<img src="../../assets/f705dada060e8b2f2a19d773a6826ded2f7e507c2dfd0d73a30ccb4790f29fba.gif" alt="KCSC image">

그림 4.5-12 겹침이음부의 횡방향 철근

##### 4.5.5.5 용접철망의 겹침이음

(1) 주철근의 겹침이음

① 겹침이음은 그림 4.5-13과 같이 교번배열(intermeshing) 또는 층배열(layering of fabrics)로 만들 수 있다.

② 피로 하중이 발생하는 경우에는 교번배열을 적용하여야 한다.

③ 교번배열의 경우, 주철근을 위한 겹침 배열(lapping arrangement)는 4.5.5.2를 따라야한다. 횡방향 철근의 어떠한 유리한 효과라도 무시하여야 한다. 따라서, <img src="../../assets/5e8f9b81e2353535398a6cbbd73b162ae80ae34706d6683708d245076011b182.gif" alt="KCSC image">을 취한다.

<img src="../../assets/92a1c7758fab2fc1c1dbb9d1f2a1cf5c97070f1ae931926523d717d8f63987d2.gif" alt="KCSC image">

그림 4.5-13 용접철망의 겹침이음

④ 층배열 철망의 경우, 주철근의 겹침이음은 일반적으로 한계상태에서 계산된 주철근의 응력이 설계강도의 80%를 넘지 않는 영역에서 가능하다.

⑤ 전술한 ④를 만족하지 않는다면 휨저항 강도를 계산하기 위한 철근의 유효깊이는 인장면에서 가장 멀리 떨어진 층으로 하여야 한다.

또한, 겹침이음 끝단부 바로 다음 영역에서 균열을 검토하는 경우, 사용상태에서 철근의 응력은 겹침이음부 끝단의 불연속성 때문에 25%를 증가시켜야 한다.

⑥ 어느 한 단면에서 겹침이음되는 주철근의 비율은 아래에 따라야 한다.

  교번배열의 경우, 표 4.5-5의 값을 적용할 수 있다.

층배열 격자의 경우, 임의의 단면에서 겹침이음되는 주철근의 비율은 용접철망의 단위 단면적<img src="../../assets/8f22882ee48bb3462aae87cf15f1bfdf0ad3c7d445707bc2247f409fc2d5c5e6.gif" alt="KCSC image">에 따라 다르다.

\- <img src="../../assets/731ca4edef6a7ca1d2a728825d729c5ea8da501f61888ac750b2a24b70fda665.gif" alt="KCSC image"> 의 경우, 100%

\- <img src="../../assets/d2c3ca3c498bcad17afd7bd1b8dae5c33ef28a69a44b95fd7b804d3edb7b8b28.gif" alt="KCSC image"> 의 경우, 60%

여기서, <img src="../../assets/03cdd80706f4bf3dd82e1082bd240b77967533c3abe5f2ea243f53d127b055df.gif" alt="KCSC image">는 철근 간격

<img src="../../assets/8f22882ee48bb3462aae87cf15f1bfdf0ad3c7d445707bc2247f409fc2d5c5e6.gif" alt="KCSC image">는 사용한 철근의 단위 단면적 (철근단면적을 철근 간격으로 나눈 값)이다.

  복수 층의 연결부는 최소한 1.3<img src="../../assets/b61e2118ee17027381a3480c3cfe84bf47048b4b31af73b6e3228ab5449674cb.gif" alt="KCSC image">만큼 엇갈리게 배치해야 한다(<img src="../../assets/b61e2118ee17027381a3480c3cfe84bf47048b4b31af73b6e3228ab5449674cb.gif" alt="KCSC image">는 4.5.5.3에서 결정된다.).

⑦ 겹침이음 영역에서의 추가적인 횡방향 철근은 필요하지 않다.

(2) 배력(Secondary) 또는 분배용 철근(distribution)의 겹침이음

모든 배력 철근은 같은 위치에서 겹침이음 할 수 있다. 이때 이음 길이 lo의 최솟값은 표 4.5.6과 같고 겹침이음 길이 내에 최소한 두 개의 횡방향 철근을 배치하여야 한다.

<table>
<caption>
표 4.5-6 배력 층배열 철망(secondary layered fabric)의 소요 겹침이음 길이
</caption>
<tbody>
<tr>
<td>
배력 철근의 지름</td>
<td>
겹침이음길이</td>
</tr>
<tr>
<td>
<img src="../../assets/3715adec703665584f294b8a92bbb8615e6e0d0cb3ce307bd492a8f050236075.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/0065e4bf486d40126954c11d59023624b52d7e4fe7ff23ae25230897c1983190.gif" alt="KCSC image"> ; 겹침이음길이내에서 최소한 1와이어 피치</td>
</tr>
<tr>
<td>
<img src="../../assets/8fb3b9ca393eb12e9e32fd68def446e1b8e393c12992731b174229c63bf59fd1.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/b957f49a7edd78df8d4f4966c4180362168be1310a2055911666358b1844f071.gif" alt="KCSC image"> ; 최소한 2 와이어 피치</td>
</tr>
<tr>
<td>
<img src="../../assets/dbc24e361f647b6784ed80c75522354a6d251d5f5ad2e01b761814740f8cea5e.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/6f6c3c6904ffd2ffac18407349273ce6129bd4ba0a3b45ed25243dfae6a7e249.gif" alt="KCSC image"> ; 최소한 2 와이어 피치</td>
</tr>
</tbody>
</table>

#### 4.5.6 지름이 큰 철근에 대한 추가 규정

(1) 지름이 32mm를 초과하는 철근의 경우는 앞 절에서 주어진 규정 외에 다음 규정이 적용된다.

(2) 지름이 큰 철근을 사용하는 경우, 표피철근을 사용하거나 해석을 수행하여 균열을 제어 할 수 있다.

(3) 지름이 큰 철근으로 인해 쪼갬 힘은 더욱 커지고 다웰(dowel) 작용도 더욱 커진다. 이러한 철근에는 기계적 정착이 필요하다. 직선 철근으로 정착하는 경우에는 구속철근으로서 갈고리를 가진 횡방향 철근을 사용하여야 한다.

(4) 일반적으로 지름이 큰 철근은 겹침이음을 하지 않지만, 단면 치수가 1.0m 이상이거나 철근응력이 설계강도의 80%를 넘지 않는 단면에서는 예외로 한다.

(5) 횡방향 압축응력이 존재하지 않는 정착구역에는 전단철근 외에 압축용 횡방향 철근을 추가로 배치하여야 한다.

(6) 직선의 정착길이에 대한 경우, 위의 (5)에 기술된 추가적인 보강철근의 단면적은 다음의 값 이상이어야 한다.

① 인장면에 평행한 방향으로 :<img src="../../assets/75ca8e221ab08bb0265dd6c4cd0fd4b12ffbee6160a13ce4cb71eef40b5d0c24.gif" alt="KCSC image">

② 인장면에 수직인 방향으로 :<img src="../../assets/b78192f4fbc29c9a2a46de870033a0e29011468d7ebc8697535701b93013b934.gif" alt="KCSC image">

여기서, <img src="../../assets/b6488afb6b781fee7c587ba08059c02dc86bbff95d60cb803ebacd4fcc842dab.gif" alt="KCSC image"> = 정착철근의 단면적

<img src="../../assets/9fe9e96673adc411f9cfb09c6cdb282a0154dbece02817a4ce2c1d27c096931f.gif" alt="KCSC image"> = 부재내의 같은 위치에 정착된 철근 층의 수

<img src="../../assets/3b5513ee4f2cc5989f68d2f2025d70714b823a7f028a5e978e4f1b6f64873866.gif" alt="KCSC image"> = 각 층에서 정착된 철근의 수

<img src="../../assets/76b8fd75b412b4a8a9f2094a9466e00d50d836ba83f9003696763c1d050d627c.gif" alt="KCSC image">

그림 4.5-14 횡방향 압축력이 작용하지 않는 구역에서 지름이 큰 철근을 정착

(7) 추가된 횡방향 철근은 정착구역에서 균일하게 분포되어야 하고 철근의 간격은 주철근 지름의 5배를 넘어서는 안된다.

(8) 지름이 큰 철근에 대한 표피철근 단면적은 큰 지름 철근의 직각 방향으로는 <img src="../../assets/8d68524c22744fcf03dbd91b1e6361914d33f67e2489c3cd6d56fe80d6e9d555.gif" alt="KCSC image">, 평행한 방향으로는 <img src="../../assets/3ec7684d4ba5d080b908032660fa2c62bbf9c8a1ff464cc982ade400855311d9.gif" alt="KCSC image">이상이어야 한다.

#### 4.5.7 다발철근에 대한 추가 규정

##### 4.5.7.1 일반사항

(1) 여러 개의 철근을 묶어서 단일 철근의 기능을 발휘하게 하는 것을 다발철근이라 한다. 다발로 사용하는 경우 철근의 수는 4개 이하이어야 하며, 휨부재에서 D35를 초과하는 철근은 2개까지 다발로 사용할 수 있다

(2) 다른 언급이 없다면, 개별철근에 대한 규정은 다발철근에도 적용된다. 다발철근에서 철근은 동일한 형태 및 등급을 지녀야 한다. 지름의 비가 1.7을 넘지 않는 경우에는 다른 크기의 철근으로 묶을 수 있다.

(3) 설계에서 다발철근은 동일한 면적과 동일한 무게 중심을 가지는 가상의 철근으로 대체한다. 이 가상 철근의 등가지름은 다음과 같다.

<img src="../../assets/90ea0468e5256dcf4d6b0fb22913d5aa704a9d3ee8bb5a23efabcb194b7eed25.gif" alt="KCSC image">                  (4.5-10)

여기서, <img src="../../assets/5a01814e01b8c481f16053a7d336318fc14418a6ef65786597ecc58801292c48.gif" alt="KCSC image">는 다발에서 철근의 수로 제한 값은 다음과 같다.

<img src="../../assets/f3d3d53fb80220f20311ac516556a73eb88bd01be8ce6959d203b0dd213eba3b.gif" alt="KCSC image"> ; 압축영역의 수직철근과 겹침이음 연결부의 철근

<img src="../../assets/ede24d06c1c6dc595431628e7328e728f0cb802099bef1620b4048feadd4578b.gif" alt="KCSC image"> ; 그 외의 경우

(4) 다발철근에서 철근의 간격은 4.5.3의 규정을 따른다. 이때 다발사이의 순 거리는 실제적인 철근 다발의 외곽선로부터 측정값을 사용한다.

(5) 두 개의 철근이 아래 위로 접촉되는 경우와 부착조건이 양호한 경우에는, 이들 철근을 다발철근으로 취급할 필요는 없다.

(6) 다발철근은 스터럽이나 띠철근으로 둘러싸여야 한다. 다발철근 내의 각 철근이 지간 내에서 끝날 때에는 적어도 철근 지름의 40배 이상 길이로 서로 엇갈리게 끝내야 한다. 철근 사이의 간격제한이 철근 크기를 기준으로 적용될 경우 다발의 지름은 등가 단면적으로 환산되는 한 개의 철근 지름으로 계산하여야 한다.

##### 4.5.7.2 다발철근의 정착

(1) 인장 영역의 다발철근은 단부 지점부와 중간 지점부를 넘어 자를 수 있다. 등가 지름이 32mm미만인 다발은 엇갈리지 않고 지점부 근처에서 자를 수 있다. 지점부 근처에서 정착된 등가 지름이 32mm 이상의 다발철근은 그림 4.5-15에 나타낸 것과 같이 종방향으로 서로 엇갈리게 배치되어야 한다.

(2)개별 철근이 <img src="../../assets/63d8f55d58ebdff6cc065f8b99916c2087561989ffdf844125240206442eaa1b.gif" alt="KCSC image">(여기서 <img src="../../assets/101ec4053e2b2d243d5dfb65d2013b6d21e1f61da26c26211d464bd9af219839.gif" alt="KCSC image">는 개별철근의 지름에 따른 값이다)보다 큰 엇갈림 거리로 정착되는 경우, <img src="../../assets/e699028eda02a22ad728c87f73c4068b10d47d9fd502c7ad716e3763ab385a09.gif" alt="KCSC image">(그림 4.5-15 참조)를 산정할 때 철근의 지름을 사용할 수 있다. 그 외의 경우에는 다발철근의 지름 <img src="../../assets/54341f0ab91f52eb03dd48a3438b759abed35672f420b319ba50c20ddac61699.gif" alt="KCSC image">을 사용하여야 한다.

<img src="../../assets/1d0e02d952a1a29f91447d61803200056443a1e2e9a4926ec0c6971a2d90ab96.gif" alt="KCSC image">

그림 4.5-15 넓은 폭에 걸쳐 엇갈린 다발철근의 정착

(3) 압축 영역에 정착되는 다발철근은 엇갈리게 배치할 필요가 없다. 등가 지름이 32mm이상인 다발철근은 단부에 지름이 12mm 이상인 횡철근을 4개 이상 배치하여야 한다. 단락된 철근 단부를 바로 넘어서는 영역에는 또 다른 횡철근을 배치하여야 한다.

##### 4.5.7.3 다발철근의 겹침이음

(1) 겹침 이음 길이는 등가지름 <img src="../../assets/54341f0ab91f52eb03dd48a3438b759abed35672f420b319ba50c20ddac61699.gif" alt="KCSC image">을 사용하여 4.5.5.3을 따라 계산하여야 한다.

(2) 등가 지름이 32mm이하인 2개의 철근으로 구성된 다발철근은 개별 철근을 엇갈리지 않고 겹쳐 이을 수 있다.

(3) 등가 지름이 32mm 보다 큰 2개의 철근으로 구성되거나 또는 3개의 철근으로 구성된 다발철근의 경우, 개별 철근은 그림 4.5-16에 나타낸 것과 같이 종방향으로 최소한 <img src="../../assets/ef964f3a7e8df932d6db3126d922bad10b3cb3ad614b7ec6d82c0f8023510a7c.gif" alt="KCSC image">정도 엇갈리게 배치되어야 한다. 이런 경우 철근 1개의 지름을 <img src="../../assets/bc242a6eaf9abacc191cd3fc666bcee41494013eadd662d5dcae2fa803740e00.gif" alt="KCSC image">의 계산에 사용할 수 있다. 어떠한 겹침이음 단면에서도 4개 이상의 철근이 배치되지 않도록 주의하여야 한다.

<img src="../../assets/e622f2483d2581ba3a348d103500edf36cb53f9ce394499c0c0e56ea3a5a98fe.gif" alt="KCSC image">

그림 4.5-16 4개의 철근을 포함하는 인장 영역의 겹침이음 연결부

#### 4.5.8 프리스트레스트 콘크리트 긴장재의 상세

##### 4.5.8.1 일반사항

(1) 복부를 지나는 긴장재는 스터럽 내부에, 플랜지나 슬래브를 지나는 긴장재는 가능한 한 횡방향철근 내부에 배치하여야 한다.

(2) 두께가 변하는 세그먼트의 하부 플랜지에 배치되는 덕트는 각 세그먼트 표면에 횡구속철근이 배근되어야 한다. 이때의 가외철근은 각 덕트의 양쪽 옆을 지나는 2열의 D13 이상이어야 하며 수직길이는 슬래브 두께에서 상하의 피복두께를 뺀 길이이어야 한다. 덕트 내에 작용하는 그라우팅 압력의 영향을 고려하여야 한다.

##### 4.5.8.2 프리스트레싱 강연선의 정착

(1) 일반사항

① 프리텐션 콘크리트 부재의 끝단에서의 강도를 결정할 때 전달길이와 정착길이 내에서 긴장력의 점차적인 발현이 고려되어야 한다. 프리스트레싱력은 부착이 시작되는 점에서 0.0으로부터 전달길이에서 최댓값으로 선형적으로 변한다고 가정할 수 있다.

② 전달길이와 정착길이사이에서는 긴장력은 포물선 형태로 증가하고 전달길이에서 긴장재의 인장강도에 도달한다고 가정될 수 있다. 이 절의 목적을 위해 전달길이는 긴장재 지름의 60배로 하고 정착길이는 4.5.8.2(2)의 규정에서 취한다. 비부착의 효과는 4.5.8.2(3)에 규정된 것을 고려할 수 있다.

(2) 부착된 강연선

프리텐셔닝 강연선은 위험단면을 지나 다음과 같은 정착길이(mm) 만큼 부착되어야 한다.

<img src="../../assets/4a784286cc785316a68d49ec0f025b34a4fae830c6c0e1afb0ed6d1f53bd7e6b.gif" alt="KCSC image">                 (4.5-11)

여기서, <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> = 강연선의 공칭지름(mm)

<img src="../../assets/b1befb00cb48a42ba6c2678348ed6917ea10f8a98ba288b62c7f95b6739c06e0.gif" alt="KCSC image">= 부재의 공칭강도를 구할 때 긴장재에서의 평균응력(MPa)

<img src="../../assets/2dd3d3720acafce63b1f16f3816eff30e33e4035c64087e5034626fe792c17e4.gif" alt="KCSC image">= 손실 후의 긴장재에서의 유효 응력(MPa)

<img src="../../assets/b83e2ee38fd037b8fe013c5fe0e32514678b1fc1286a7f8badfcc7e1de9dc252.gif" alt="KCSC image"> = 1.0 프리캐스트, 프리스트레스트 보

<img src="../../assets/b83e2ee38fd037b8fe013c5fe0e32514678b1fc1286a7f8badfcc7e1de9dc252.gif" alt="KCSC image"> = 1.6 프리캐스트 프리스트레스트 슬래브와 파일, 다른 값이 승인기관에 의해 연구 혹은 이전의 적용 경험에 비추어 주어질 수 있다.

식 (4.5-11) 대신 다음의 식이 프리텐션 보에 대해 사용될 수 있다.

<img src="../../assets/3551d7e9c322363f3c4d0f3e2e623ead7261c90cb09515c3ac139c6b44dd3ad6.gif" alt="KCSC image">          (4.5-12)

여기서, <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> = 강연선의 공칭지름(mm)

<img src="../../assets/8ba9150a0917871030e6c09bbdb44b6a5ac4d6444dfe22a14c0d0cfa852845be.gif" alt="KCSC image">= 프리스트레스 긴장재의 긴장 시 프리스트레싱 강재의 응력(MPa)

<img src="../../assets/2dd3d3720acafce63b1f16f3816eff30e33e4035c64087e5034626fe792c17e4.gif" alt="KCSC image">= 전 손실 이후의 프리스트레싱 강재의 유효응력(MPa)

<img src="../../assets/b1befb00cb48a42ba6c2678348ed6917ea10f8a98ba288b62c7f95b6739c06e0.gif" alt="KCSC image">= 부재의 공칭강도가 필요할 때의 프리스트레싱 강재의 평균응력(MPa)

<img src="../../assets/cd5bd06bcae63c16824d761203db025d847b6dfdc85b6d9cecb2b4595f101061.gif" alt="KCSC image"> = 28일 콘크리트 압축강도(MPa)

300mm 혹은 그 이상의 콘크리트가 아래에 타설된 프리텐션 보의 어떤 긴장재에 대해서도 식 (4.5-12)에 1.3의 승수가 곱해질 수 있다.

(3) 부분적으로 부착 안 된 강연선

비부착 영역의 끝에서 평가된 정착길이는 식 (4.5-11)을 사용하고 <img src="../../assets/b83e2ee38fd037b8fe013c5fe0e32514678b1fc1286a7f8badfcc7e1de9dc252.gif" alt="KCSC image">=2.0의 값으로 결정될 수 있다. 부분적으로 부착 안 된 강연선의 수는 총 강연선 수의 25%를 넘지 않아야 한다. 어떠한 수평열에서 부착 안 된 강연선의 수는 그 열에 배치된 강연선 수의 40%를 초과하지 않아야 한다. 임의의 강연선의 부착 안 된 길이는 검토하려는 단면에서 발휘되는 총 저항능력을 고려하여 모든 한계상태를 만족시킬 수 있는 값이어야 한다. 부착 안 된 강연선은 부재의 중심선에 대해 대칭으로 배치되어야 한다. 부재의 중심선에 대해 대칭으로 배치된 각 쌍의 강연선의 부착 안 된 길이는 같아야 한다. 각 수평열에서 외곽에 배치된 강연선은 전 길이가 부착되어야 한다.

##### 4.5.8.3 슬래브에서 덕트의 파상의 영향

(1) 각 방향으로 중심간 간격이 300mm 미만으로 배치된 덕트는 본 항에서는 근간격으로 배치된 것으로 간주된다. 근간격으로 배치된 종방향 또는 횡방향 덕트가 플랜지에 배치되고 덕트의 파상을 최소화하는 규정이 설계도서에 명시되어 있지 않다면, 상하부 철근망은 D10의 가외철근으로 결속하여야 한다. 가외철근의 간격은 각 방향으로 450mm 또는 슬래브 두께의 1.5배를 초과할 수 없다.

##### 4.5.8.4 외부긴장재의 지지점

(1) 동적해석에 의하여 입증되지 않는 한, 외부긴장재 지지점 사이의 거리는 7,500mm를 초과해서는 안 된다.

##### 4.5.8.5 포스트텐션 긴장재의 연결장치

(1) 종방향 포스트텐션 긴장재는 전체 긴장재 중 50%를 초과하는 긴장재가 한 위치에서 연결되어서는 안 되며, 인접 연결장치와의 간격이 한 세그먼트 길이 이상, 부재 두께의 2배 이상이어야 한다. 포스트텐션 긴장력이 도입될 때의 응력을 계산 할 때 연결장치 주변의 내부 공동은 단면적의 계산과 단면2차모멘트의 계산에서 제외하여야 한다.

#### 4.5.9 기타 철근 상세

##### 4.5.9.1 인장 연결 부재의 이음

(1) 인장 연결 부재의 철근 이음은 완전 용접이음 또는 완전 기계적 연결 중 한가지로만 이루어져야 한다. 인접 철근의 이음은 750mm 이상 떨어져서 서로 엇갈리게 되도록 해야 한다.

### 4.6 부재 상세

#### 4.6.1 일반 사항

(1) 안전성, 사용성, 내구성에 대한 요구조건은 해당 규정과 더불어 이 장에서 제시된 규정을 만족하여야 한다.

(2) 부재 상세는 채택된 설계 모델과 일관성이 있어야 한다.

#### 4.6.2 보

##### 4.6.2.1 주철근

(1) 해석에 의해 인장철근 보강이 요구되는 보의 모든 단면에 대하여 아래의 예외 경우를 제외하고는 식 (4.6-1)과 식 (4.6-2)에 의해서 계산된 값 중 큰 값 이상으로 하여야 한다. 균열제한이 필요한 경우에는 4.2.3.2의 균열제한을 위한 최소 철근 단면적보다는 많이 배치하여야 한다.

<img src="../../assets/4727bf6bad480be4b177c82f33674329ace6b374d513a8b0f16dd19579e828a4.gif" alt="KCSC image">                   (4.6-1)

<img src="../../assets/9234be1571af3350321c515a623cdb1fa0f4b49450bfe85c92804c780aa04b1a.gif" alt="KCSC image">                      (4.6-2)

예외 경우

① 플랜지가 인장상태인 정정 구조물에 대하여 철근의 단면적 <img src="../../assets/ba770211a1a11f831ebce04d5048ba9fb5f4992d63095c6c9bb3338416ef6054.gif" alt="KCSC image">은 위의 식 (4.6-1)과 식 (4.6-2)에서 <img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">와 <img src="../../assets/9e9a5e1d7d05da7ea38011a160d4881ce1621ab26e7d60305c333c6a84221f6f.gif" alt="KCSC image"> 중 작은 값을 대입하여 계산되는 단면적 이상으로 하여야 한다.

② 부재의 모든 단면에서 해석에 의해 필요한 철근량보다 1/3 이상 인장철근이 더 배치되는 경우는 위의 식을 따를 필요가 없다.

③ 두께가 균일한 구조용 슬래브의 기초판에 대하여 경간방향으로 보강되는 인장철근의 최소 단면적은 필요한 수축철근량과 같아야 한다. 철근의 최대간격은 슬래브 또는 기초판의 두께의 3배와 450mm 중 작은 값을 초과하지 않도록 하여야 한다.

(2) (1)의 규정을 만족하지 않는 철근 단면적 또는 긴장재 단면적이 배치된 단면은 무근 콘크리트 단면으로 간주하여야 한다.

(3) 극한한계상태에서 중립축의 깊이가 식 (4.6-3) 으로 결정되는 최대 중립축 깊이 이하가 되도록 인장철근 단면적 또는 긴장재 단면적을 제한하거나 압축철근 단면적을 증가시켜야 한다.

<img src="../../assets/dc6ebf24ec9f7680e567687a8306bf2238e0aad5f4c4d63fb4a885bf461d57fe.gif" alt="KCSC image">                   (4.6-3)

여기서, <img src="../../assets/e590afb8c0e2d24bdc2c7410bcb48340608364fffc1762346fe790613d9a627c.gif" alt="KCSC image"> = 극한한계상태에서의 최대중립축 깊이

<img src="../../assets/5c85be3273f7ba048a40b81c663758cc0dd262b5a3fb0e07fdbc24e19cff64be.gif" alt="KCSC image"> = 모멘트 재분배 후의 계수휨모멘트/탄성휨모멘트 비율, 모멘트를 재분배하지 않는 경우에는 <img src="../../assets/a94c83c44fd3af8b5e0bc92d73d35d5339b0fa745f3839546658e82cdca98ab6.gif" alt="KCSC image">

<img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image"> = 단면의 유효깊이

<img src="../../assets/2723d0b1c056e192c47fc0be12d4e3ae2aa08b0f31034f688703d20d2d201917.gif" alt="KCSC image">= 표 3.1-3에 따른 콘크리트의 극한변형률

(4) 겹침이음부를 제외한 일반 단면에서 인장철근 단면적은 콘크리트 단면적의 0.04배 이하이어야 하며, 압축철근을 배치하는 경우 압축철근 단면적은 콘크리트 단면적의 0.04배 이하이어야 한다.

(5) 비부착 긴장재를 사용하거나, 외부 긴장 방식으로 긴장하는 프리스트레스 콘크리트 부재에서는 휨강도가 균열휨모멘트의 1.15배 이상이 되어야 한다.

(6) 설계에서 단순지지로 가정한다 하더라도, 콘크리트가 일체로 시공되는 경우에는 지점부가 부분적으로 구속되는 효과를 고려하여 경간 내에서 발생하는 최대 휨모멘트의 15% 이상의 휨모멘트에 저항할 수 있도록 지점부 단면을 설계하여야 한다.

(7) 연속보의 내부 받침부에서 플랜지에 배치되는 총 인장철근단면적 <img src="../../assets/c53301a38832abb3ed606b614f43593c63dfbad0a27d55b1fbfef3b1754387ce.gif" alt="KCSC image">는 플랜지의 유효폭 전체에 걸쳐 분포하도록 배치하여야 한다. 이 인장철근의 일부를 복부폭 내부에 집중 배치할 수 있다.

##### 4.6.2.2 종방향 인장 철근의 길이 방향 배치

(1) 모든 단면에는 전단력에 의하여 복부와 플랜지에 발생하는 경사균열효과를 포함한 인장력 포락곡선에 저항하도록 충분한 철근을 배치하여야 한다.

(2)전단철근이 배치된 부재에 대해서는 경사균열에 의해 추가되는 인장력 <img src="../../assets/5ac6d1b6810dd776947026578de746be3649eba37572364a7699eb15faf26d1a.gif" alt="KCSC image">를 4.1.2.3(7)에 따라 계산하여야 한다. 전단철근이 배치되지 않은 부재에 대해서는 경사균열에 의한 추가 인장력을, 모멘트 포락곡선에 비례하는 철근의 인장력 분포를 그림 4.6-1의 철근의 저항 인장강도곡선과 같이 부재 길이에 따라 <img src="../../assets/63760b6b20e12202ccbe339b992f78c0383d993ee5254a9efe2e9a27d599f6f2.gif" alt="KCSC image">만큼 이동시키는 방법으로 반영할 수 있다. 이 규정은 전단 철근이 배치된 부재에 대해서도 적용할 수 있다. 경사균열에 의한 추가 인장력은 그림 4.6-1에 나타나 있다.

<img src="../../assets/8d77cc7fb33291236b245d30567b4bc1ffde04e9632f969ca85b7cfe86568694.gif" alt="KCSC image">                   (4.6-4)

여기서, <img src="../../assets/6b3af1d97de944b1c8beb7c573169cd50ba8910e6cfb6ea0961d9b14ea508cd6.gif" alt="KCSC image"> = 전단철근과 주인장 현재 사이의 경사각

<img src="../../assets/022654a002b39c6976e69c741715f0e16128c7a5735ea8a954791fc46ecb5dcc.gif" alt="KCSC image"> = 콘크리트 압축 스트럿과 주인장 철근 사이의 경사각

(3) 철근의 인장력은 정착길이 내에서 그림 4.6-1과 같이 선형으로 변화하는 것으로 가정할 수 있다. 충분히 안전측으로 설계하기 위한 목적으로 정착길이 내 철근의 선형분포 인장력을 무시할 수도 있다.

(4)전단강도에 기여하는 굽힘철근의 정착길이는, 인장 영역에서<img src="../../assets/16da86ffb78a1ea336d53acfdb2f1696d1e33d3f84853ab6c06e79bcbe3774e2.gif" alt="KCSC image">는, 압축영역에서는 <img src="../../assets/ec2b6297b1e4a1a2a24da9ffe2b0ad5186ca73a1b45451f9e59785413090a226.gif" alt="KCSC image">이상이어야 한다. 이때의 정착길이는 굽힘철근의 축과 종방향 철근의 교차점을 기준으로 한다.

<img src="../../assets/d3d87142261594f606c32d0a7018d5321bf99114ed4633d91f3c3f37b30b0827.gif" alt="KCSC image">

그림 4.6-1 전단균열 전이효과에 따른 주철근의 절단 위치

##### 4.6.2.3 단부 하부 철근의 정착

(1) 단부가 회전구속되지 않은 경우라도 받침부에는 경간 내에 배치된 철근량의 1/3 이상의 철근을 배치하여야 한다.

(2) 정착 영역에 작용하는 힘은 4.1.2.3(6)(전단철근이 배치된 부재)에 따라 결정하여야 한다. 이때 축력의 영향이 다음 식과 같이 포함되어야 하며, 경사균열에 의한 영향을 인장력으로 직접 고려하는 방법이나 인장력 포락곡선을 이동시키는 전이법칙을 적용하여야 한다.

<img src="../../assets/8d4de7da4a8f1888486c9158de21925cc93f95e4f424136d6b60aac280d6ea18.gif" alt="KCSC image">                     (4.6-5)

여기서, <img src="../../assets/e874aa7ad4d09b53cace794ea80ecf8c920099706c1581c40bcb5f29ed217729.gif" alt="KCSC image">는 축력으로 인장이 양의 값으로 정의된다(<img src="../../assets/8e43c3dd0635dc6ec4248e506a80e7f48f39c18e24f04f79667de8a2f90991bd.gif" alt="KCSC image">은 4.6.2.2(2) 참조).

(3) 정착길이 <img src="../../assets/b9caaf57094e0720b6f68651afd51c80bdbb632a0ff09bf695383138f0a6282e.gif" alt="KCSC image">는 보와 받침부가 접촉하는 받침부 내면을 기준으로 결정한다. 직접반력이 작용하는 경우에는 이 반력에 의하여 철근에 작용하는 횡방향 구속압력의 효과를 고려할 수 있다(그림 4.6-2 참조).

<img src="../../assets/c32b6d1cb4de4f8ddc81082af7c1c59a55d046626317be7a90f648bda51c09a5.gif" alt="KCSC image">

그림 4.6-2 단부 하부 철근의 정착

##### 4.6.2.4 내측 받침부 하부 철근의 정착

(1) 내측 받침부에는 경간 내에 배치된 철근량의 1/4 이상의 철근을 배치하여야 한다.

(2) 직선 철근의 정착길이는 <img src="../../assets/21a02ddeffcf9777578969167851db271ac4ac43984fbdbbdffbfee61487ed6a.gif" alt="KCSC image"> 이상이어야 한다. 갈고리 철근의 경우, 지름이 16mm 이상인 철근의 정착길이는 갈고리 구부림 반지름의 2배 이상이어야 하며, 지름이 16mm 미만인 철근의 정착길이는 갈고리 구부림 반지름의 4배 이상이어야 한다(그림 4.6-3(a) 참조). 좀 더 정밀한 해석을 수행하는 경우 이러한 최솟값보다 작은 정착길이로 설계할 수 있다.

(3) 내측 받침부의 지점 침하 등에 의해 발생할 수 있는 정모멘트에 저항할 수 있도록 정모멘트 철근을 배치하여야 한다. 이때에는 그림 4.6-3(b)와(c)와 같이 겹침이음으로 연속시키는 방법으로 정모멘트 철근의 역할을 하도록 하여도 좋다.

<img src="../../assets/2a9d02934dc7c20e0640fdee2d58d38abe606ac5efd2f4384079c2b9da6b1da3.gif" alt="KCSC image">

그림 4.6-3 내측 받침부의 철근 정착

##### 4.6.2.5 보의 횡방향 철근

(1) 보의 횡방향 철근은 띠철근, 스터럽 또는 등가용접철망으로 구성한다.

(2) 휨강도나 연성을 증가시키기 위해 압축철근이 배치된 경우, 압축철근이 배치된 전 구간에 횡방향 철근을 배치하여야 한다. 이때 축방향 철근 D32 이하에 대해서는 D10 이상, 축방향 철근 D35 이상이나 다발철근에 대해서는 D13 이상인 횡방향 철근으로 축방향 철근을 둘러싸야 하며, 횡방향 철근의 간격은 축방향 철근지름의 16배 이하이어야 한다.

##### 4.6.2.6 전단철근

(1) 전단철근은 부재 종방향 축과의 각도 <img src="../../assets/29a2063d68f828c9808bbb09fb38e7404b29d58efe467c0b77192a596aa4af2a.gif" alt="KCSC image">가 45°에서 90° 사이가 되도록 배치하여야 한다.

(2) 전단철근은 다음의 조합으로 구성될 수 있다.

① 종방향 인장철근과 압축부를 둘러싸는 폐쇄철근 또는 U형 철근(그림 4.6-4 참조)

② 굽힘철근

③ 종방향 철근을 둘러싸지 않지만 압축영역과 인장영역에 적절히 정착된 단일 철근

<img src="../../assets/67d67a72c8dd667086d03025e9b7cde822dd78b2f5d7d3113fbc358eb3522da9.gif" alt="KCSC image">

그림 4.6-4 전단철근의 예

(3) 전단철근은 충분히 정착되어야 한다. 비틀림모멘트가 작용하지 않는 경우에는 전단철근이 복부 면 근처에서 겹침이음 하여도 좋다.

(4) 한 단면에서 전단철근 중 최소 50%는 폐쇄철근이나 U형철근의 형태를 사용하여야 한다.

(5) 전단철근비 <img src="../../assets/07bcba63dca472ea44dcf43b3c5da942f9f4f23acfec2628febcd65970427b48.gif" alt="KCSC image">는 식 (4.6-6)을 따른다.

<img src="../../assets/096aba223bf34b9e7e9a16f0e329de2d979450d4dd2e732e553501bbf9b9ed63.gif" alt="KCSC image">                   (4.6-6)

여기서,  <img src="../../assets/d6beb74d4f9dae16cb10c6d036233de1d9e2a270643109bf527d7f2474dd2b02.gif" alt="KCSC image">= 전단철근비

<img src="../../assets/c0c5030b5af833f08ebc036cdcc34719de68d598a44a074bd4b820ac841aa46a.gif" alt="KCSC image">= 길이 <img src="../../assets/03cdd80706f4bf3dd82e1082bd240b77967533c3abe5f2ea243f53d127b055df.gif" alt="KCSC image">내의 전단철근 단면적

<img src="../../assets/47bf03cd77a163f20ab303899f432f7a4e01db057ff52c189ffbf6ec0b728534.gif" alt="KCSC image">= 부재의 종방향 축을 따른 전단철근의 간격

<img src="../../assets/9824e63ae53fb5ce950dfc0cc44253f007816387855271f46ab5ca69459c056f.gif" alt="KCSC image">= 부재의 복부 폭

<img src="../../assets/642d11f32a88fc87e286ad97e1fe4072d4d50a7bc4a34a4c52b0e7b6c43d0fd9.gif" alt="KCSC image">= 전단철근과 부재축과의 각

<img src="../../assets/d8f48d9c2cdaebca39bb844c05179710dff0908f85398db6c898c859bde93ea0.gif" alt="KCSC image">는 다음 최솟값 이상이어야 한다.

<img src="../../assets/eed4d0f326f181c470cf39e1f60c58af1658ff68396e5197f68e7ccd88a74a8d.gif" alt="KCSC image">                   (4.6-7)

(6) 부재 종방향으로 전단철근의 최대 간격 <img src="../../assets/73b49a0a6bfa8eba9bd5173c42e78ccbc49e1d1f774ea92db0663d44df25e53e.gif" alt="KCSC image">는 다음 식과 같다.

<img src="../../assets/7ab08f98234ee72059f5bea1c73f101169b3bd30240595691ce925b95b265084.gif" alt="KCSC image">                   (4.6-8)

(7) 굽힘철근의 최대 종방향 간격은 다음과 같다.

<img src="../../assets/48ec9d78ab3fff5936ba4f1145119d6058108801c0fbb28f8e7d15054f176562.gif" alt="KCSC image">                    (4.6-9)

(8) 한 단면 내에 배치되는 전단철근의 최대 폭방향 간격은 다음과 같다.

<img src="../../assets/aca2aa34638cb6426da2cf947c20a9c136944417e60c77e5ea59f9007237de9d.gif" alt="KCSC image">                  (4.6-10)

(9)압축철근은 압축철근 지름의 15배 이하의 간격을 갖는 전단철근으로 둘러싸인 경우에만 휨강도 해석에 포함하여야 한다.

##### 4.6.2.7 비틀림 철근

(1) 비틀림 철근은 폐합되어야 하며 겹침이음이나 갈고리에 의해 정착되어야 하며, 부재축과 직각 이어야 한다(그림 4.6-5 참조). 내측 지점부에는 경간 내에 배치된 철근량의 1/4 이상의 철근을 배치하여야 한다.

<img src="../../assets/0b2506f1488bb8187e78fd9c934f3b17fcaedfb59603c64e3cca6024f14694a0.gif" alt="KCSC image">

그림 4.6-5 비틀림 철근의 예

(2) 최소 비틀림철근은 4.6.2.6(5)와 (6)의 규정에 따른다.

(3) 비틀림 철근의 종방향 간격은 <img src="../../assets/eae4dbb89899c55ff0b79617de1ebcffaa6226e716fadc12e5666bb93666a2dd.gif" alt="KCSC image">을 초과하지 않아야 한다. 여기서 <img src="../../assets/0b38170ce92513f44498f79d7143bf3f1141d4d689ec161807cfa68054b6a0cd.gif" alt="KCSC image">는 단면 외부표면의 둘레길이(4.1.3.2의 규정 그림 4.1-8 참조)이다. 또한 종방향 간격이 4.6.2.6(6)의 요구조건을 만족하여야 하며 단면의 작은 치수를 초과하지 않아야 한다.

(4) 비틀림철근의 각 모서리에 적어도 하나씩의 종방향 철근이 배치되어야 하며 안쪽 둘레에 종방향 철근이 균일하게 분포되어야 한다. 이때 종방향 철근의 간격은 350mm를 넘지 않아야 한다.

##### 4.6.2.8 표피철근

(1) 표피철근(skin reinforcement)은 균열을 제어하고 피복의 박리를 방지하기 위해서 배치한다.

(2) 피복박리에 저항하기 위한 표피철근은 다음과 같은 경우에 배치되어야 한다.

① 주철근 지름이 32mm보다 큰 경우

② 등가 지름이 32mm보다 큰 다발철근이 주철근으로 사용된 경우(그림 4.6-6 참조)

  표피철근은 철망 혹은 작은 지름의 철근망으로 구성하여야 하며 그림 4.6-6과 같이 횡방향 철근의 바깥쪽에 배치하여야 한다.

<img src="../../assets/9e80f3d9ab22771320d54203759b418968cda9fdba70ef8fb586cdbf78d21440.gif" alt="KCSC image">

그림 4.6-6 표피철근의 예 (c는 극한한계상태에서 중립축 깊이)

(3) 보에서 표피철근량 <img src="../../assets/d52b2ef508825bc7b558813bb735b3f1c7856ec7a9b74a2d1ee5c22e32a9f090.gif" alt="KCSC image">는 인장 철근과 평행한 방향과 수직한 방향의 양방향에 대해서 <img src="../../assets/b8d60f46c1f2511bbd91dccbd993d6a561cea26648b10bbcb2ad7560fa842813.gif" alt="KCSC image">이상이어야 한다. 여기서 <img src="../../assets/464cef9049bec5419579c0fbcc9be9108a9b552d47b34e9a063cd0331fb7f355.gif" alt="KCSC image">는 횡방향철근 외측의 인장콘크리트 면적이다(그림 4.6-6 참조).

(4) 피복두께가 70mm를 초과하는 경우 내구성을 증진시키기 위한 표피철근이 사용되어야 하며, 이때 표피철근량은 각 방향으로 <img src="../../assets/775a0585db38d13c3fb4e9f92c633cf5846ebd80f6a317f7c99544917205ab51.gif" alt="KCSC image">이상이어야 한다.

(5) 표피철근의 피복두께는 4.4.4.2의 최소피복두께 이상이어야 한다.

(6) 철근의 정착과 상세 규정을 만족한다면, 종방향 표피철근을 종방향 휨철근에 포함하여 휨강도를 해석할 수 있으며 횡방향 표피철근은 전단철근에 포함하여 전단강도를 해석할 수 있다.

##### 4.6.2.9 반력이 직접 작용하지 않는 지점부

(1) 보가 벽이나 기둥 대신에 또 다른 보에 의해서 지지되는 경우에는 추가 철근이 배치되어야 한다. 이 규정은 슬래브가 보의 윗부분에 의해 지지되지 않는 다면 슬래브에도 적용된다.

(2) 두 보의 연결부에서 지지 철근은 지지하는 부재의 주철근을 횡방향철근으로 둘러싸야 한다. 이러한 추가 횡방향철근은 그림 4.6-7에 제시된 범위 내에서 부재가 만나는 부분의 외부까지 배치하여도 좋다.

<img src="../../assets/e6ac2c749d862fc96e0314fa53d1d063c3743696a266fd1e6a5fd9d91dda15ee.gif" alt="KCSC image">

그림 4.6-7 두 개의 보의 교차 영역에 대한 철근의 배치

##### 4.6.2.10 곡선 긴장재의 영향을 고려한 부재 상세

(1) 곡선 긴장재는 철근으로 횡구속시켜야 한다. 횡구속 철근은 사용한계상태에서의 철근응력이 0.6<img src="../../assets/1267fee7aedde30997a0c9a52e747743230ba64fdee6ec56352921d420085c67.gif" alt="KCSC image">를 초과하지 않도록 하여야 하며 <img src="../../assets/1267fee7aedde30997a0c9a52e747743230ba64fdee6ec56352921d420085c67.gif" alt="KCSC image">의 가정값은 420 MPa 이하이어야 한다. 횡구속철근의 간격은 덕트 외측지름의 3배 또는 600mm이하이어야 한다.

(2) 긴장재가 곡선 복부나 플랜지에 배치되거나 오목한 모서리나 내부 공동에 인접하여 곡선배치된 경우, 콘크리트 피복두께를 증가시키거나 횡구속철근을 배치하여야 한다. 오목한 모서리나 내부 공동은 인근 덕트와의 거리가 덕트 지름의 1.5배 이상이어야 한다.

(3) 긴장재가 양방향으로 곡선을 이룰 때에는 면내력과 면외력을 벡터합으로 더하여야 한다.

① 면내력의 영향

가. 긴장재의 배치방향의 변화로 발생하는 면내력은 다음과 같다.

<img src="../../assets/b6eae960e6ebec8144fcf2723e0129e9ef8eafadce370881d81ae97167f8c591.gif" alt="KCSC image"> = <img src="../../assets/253a574fe41cb65e0b3f8ce5c15a6da157263bd0e23ac3b72329096c9ca31e8d.gif" alt="KCSC image">                       (4.6-11)

여기서, <img src="../../assets/61e2e9491a3223693cf18620c566726c651805ddba8f36fd88cb4541adc214e5.gif" alt="KCSC image"> = 긴장재의 단위길이당 곡률면내 방향변환력(N/mm)

<img src="../../assets/8769058cd1eb2d2f63f1acc53c28fe58b9d3163e6dd2810e601ec3bfe785e4fd.gif" alt="KCSC image">= KDS 24 12 11(4.1.2)에 의한 계수 긴장력(N)

<img src="../../assets/8293a687aeebde99fce93c1db0a537529f3b7ca232d0a74087bfc7ea09bc9b4f.gif" alt="KCSC image">= 검토대상 위치의 긴장재의 곡률 반지름(mm)

나. 최대 방향변환력은 예비의 긴장재를 포함한 모든 긴장재가 인장을 받고 있다는 기본가정하에서 결정되어야 한다.

다. 방향변환력에 의한 박리(pull-out)에 저항하는 콘크리트 피복의 전단강도 <img src="../../assets/e7255a461a2004ad3412aca0259e458977eaa431c1f32db6aa8ed915f14b030d.gif" alt="KCSC image">은 다음과 같다.

<img src="../../assets/9f4cf5e97cb411a5888511895dc739343a4d20c36f45a1e734f98f9683eabb38.gif" alt="KCSC image">                         (4.6-12)

이 식에서

<img src="../../assets/990a06187286390a76b26a7c02bd4cb877209217704192cdb930515e254b6388.gif" alt="KCSC image">                    (4.6-13)

여기서, <img src="../../assets/f726134de87cb1d61230802011a3c66901dbad54092ec8a2ef5bb0c726b5b05c.gif" alt="KCSC image"> = 단위길이당 전단저항면 2면의 설계전단강도(N/mm)

<img src="../../assets/ac12ba5b9383db58499bdf8b2183a6bdd14ef36cb4a4310e83faeaf2e3493e07.gif" alt="KCSC image">= 덕트의 최소 콘크리트 피복두께 + 덕트 지름의 <img src="../../assets/3fd490b7e6c761e71d629bebadb72a85826770c044a618ad85b6b5607396f3cc.gif" alt="KCSC image">(mm)

<img src="../../assets/7e237ca36b16391d29431e9dc3cd4e6adc480b79a4592de29a87f9905707db01.gif" alt="KCSC image"> = 1.4.2.3의 콘크리트 재료계수

<img src="../../assets/3478f0341a314f45f5fd4fa6032d1b046f3d953100fcc5d6ad6a98c75ca6ad5e.gif" alt="KCSC image">= 초기 재하 시 또는 긴장 시의 콘크리트 압축강도(MPa)

라. 계수 면내 방향변환력이 식 (4.6-12)에 규정된 콘크리트 피복의 설계전단강도를 초과하면, 면내 방향변환력에 저항할 수 있도록 완전히 정착된 철근이나 긴장재로 묶어서 보강하여야 한다.

마. 여러 단으로 쌓은 덕트가 곡선거더에 사용되는 경우 콘크리트 피복두께의 휨강도를 검토하여야 한다.

바. 곡선거더에 대해서는 면내력에 의한 전체적인 휨의 영향을 검토하여야 한다.

사. 약 90°로 교차하지 않는 긴장재의 곡선덕트에서 한 긴장재에 의한 면내력 방향이 다른 긴장재 쪽을 향하도록 배치되어 있을 경우 덕트는 다음과 같이 횡구속되어야 한다.

(가) 식 (4.6-12)에 규정된 전단강도에 적합하도록 덕트 간격 유지

(나) 방사력에 저항하도록 횡구속철근 또는 긴장재 배치

(다) 인접한 외측 덕트의 긴장재를 긴장하기 전에 각 내측 덕트를 그라우팅

② 면외력의 영향

가. 연선의 쐐기작용에 의하여 덕트에 작용하게 되는 면외력은 다음과 같이 산정할 수 있다.

<img src="../../assets/2c2cde9ea0a16a945e595a2a25dd97ef18f0de8730f4485c76a5bf2079c8a14b.gif" alt="KCSC image"> = <img src="../../assets/5dbc069787fbd2bf24c6b43830d85293905f27011bcf9a61787433544cf022f4.gif" alt="KCSC image">                      (4.6-14)

여기서, <img src="../../assets/fd876e747706e78eb4468b7b04c47da2585a7107204b7ad36a8b76a8ae051a89.gif" alt="KCSC image">= 긴장재의 단위길이 당 면외력(N/mm)

<img src="../../assets/8769058cd1eb2d2f63f1acc53c28fe58b9d3163e6dd2810e601ec3bfe785e4fd.gif" alt="KCSC image">= KDS 24 12 11:2016(4.1.3)에 의한 긴장력(N)

<img src="../../assets/8293a687aeebde99fce93c1db0a537529f3b7ca232d0a74087bfc7ea09bc9b4f.gif" alt="KCSC image"> = 검토대상 위치에서 긴장재의 연직면 곡률반지름(mm)

나. 식 (4.6-13)의 설계전단강도가 충분하지 않은 경우, 총 면외력에 저항하도록 곡선구간을 국부적인 횡구속 철근으로 보강하여야 한다. 이때의 보강은 나선철근을 사용하는 것이 좋다.

#### 4.6.3 슬래브

이 규정은 단면 폭(<img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image">)과 유효 지간(<img src="../../assets/3a5db61924146f5811151d5f86f77e5f931cd96d8139434b8b523c942fa35be9.gif" alt="KCSC image">)이 슬래브 두께의 5배 이상인 1방향과 2방향 슬래브에 적용한다.(1.5.2.1참조)

##### 4.6.3.1 휨철근

(1) 일반사항

① 주방향에 대한 최소 및 최대철근비는 4.6.2.1(1)과 (3)을 적용한다. 4.6.2.1(1)의 적용에 있어 취성파괴의 위험이 적은 슬래브 경우 최소인장철근은 극한한계상태에 필요한 철근량의 1.2배로 하여도 된다.

② 일반적으로 1방향 슬래브의 경우 주철근량의 20% 이상의 배력철근을 배치하여야 한다. 배력 방향 휨모멘트가 발생하지 않는 영역에서는 받침점 부근의 상부 주철근에 대한 배력철근을 배치할 필요가 없다.

③ 철근 최대간격에 관한 규정은 다음과 같다.

가. 주철근 : <img src="../../assets/b5fbe321f127eaa2efcc87dc45ee707815f1103334770583d5b28885383857ab.gif" alt="KCSC image">(<img src="../../assets/995c6eceb976238dcc61fa71e717461e7d4a0d901b55cde3cf5cf4d20144a69a.gif" alt="KCSC image">는 슬래브 깊이)

나. 배력철근 : <img src="../../assets/23ca3552022ef82c010c166b1d802f0912e0472b89d218d6c8e3a945b8359ebe.gif" alt="KCSC image">

④ 집중하중 또는 최대 휨모멘트가 작용하는 영역에 대해서는 다음 철근간격 규정을 적용한다.

가. 주철근 : <img src="../../assets/22c3ac05e9b962dc29b3b5041c8755fd005c55a89e907b3d1b595bf6e5ef0488.gif" alt="KCSC image">

나. 배력철근 : <img src="../../assets/b5fbe321f127eaa2efcc87dc45ee707815f1103334770583d5b28885383857ab.gif" alt="KCSC image">

⑤ 슬래브에 대하여 4.6.2.2의 규정에서<img src="../../assets/8e43c3dd0635dc6ec4248e506a80e7f48f39c18e24f04f79667de8a2f90991bd.gif" alt="KCSC image">을 <img src="../../assets/126a3656364f7c24ba2bbfbeca3d2fa7f786fd7a1547ea0527f2faf8ed8ae747.gif" alt="KCSC image">로 대체하여 해당 규정의 조항을 적용할 수 있다.

(2) 슬래브 받침부 철근

① 단순지지된 슬래브에서, 경간 내부에 배치된 철근의 1/2은 받침부까지 연속시켜야 하며 4.5.5.2에 따라 정착되어야 한다.

② 해석에서는 고려하지 않더라도, 테두리보 등에 의하여 슬래브의 단부가 회전에 대하여 구속될 수 있는 경우에는 인접경간 최대모멘트의 최소 25 %를 저항할 수 있도록 슬래브에 상부철근을 배치하여야 한다. 받침부 표면에서부터 측정한 철근의 길이는 인접한 경간 길이의 0.2배 이상이어야 한다. 이 철근은 내부지점을 가로질러 연속되어야하며, 단부지점에서 정착되어야 한다. 단부지점에서의 작용 휨모멘트는 인접 경간 최대모멘트의 15% 이상으로 한다.

(3) 슬래브 모서리 철근

모서리에서 슬래브의 솟음이 구속되어 있는 경우에는 지점부에 적절한 철근을 배치하여야 한다.

(4) 자유단 모서리 철근

① 지지되지 않은 슬래브 자유단 모서리에는 축방향 철근과 횡방향 철근을 배치하여야 하며, 일반적으로 그림 4.6-8과 같이 배치한다.

② 슬래브에 배치된 정상적인 철근은 모서리 철근의 역할을 한다.

<img src="../../assets/fe84f0ef47b99a1b96deea6b5d4be2c38462f4d67b6820c5968cef8c5aa5c78e.gif" alt="KCSC image">

그림 4.6-8 슬래브의 자유단 모서리 철근

##### 4.6.3.2 전단철근

(1) 슬래브에 전단철근을 사용하는 경우 슬래브의 최소두께는 200mm 이상이어야 한다.

(2) 다음의 규정에 따라 수정되지 않는 경우, 전단철근의 상세는 4.6.2.6의 철근비 정의와 최솟값을 적용한다.

(3) 전단철근의 종방향 최대간격은 다음과 같다.

<img src="../../assets/8179308dfff67928088ff606e84bfa28a541e49904fd55480c80499236570fca.gif" alt="KCSC image">                 (4.6-15)

굽힘철근의 종방향 최대간격은 :

<img src="../../assets/72d4194a87ff3ac5688651907fe50f70a2554e29e4619802c156adcda2c9b387.gif" alt="KCSC image">                        (4.6.16)

#### 4.6.4 플랫 슬래브

##### 4.6.4.1 플랫 슬래브의 정의

(1) 기둥으로 지지된 슬래브를 플랫 슬래브라 한다.

(2) 플랫 슬래브는 일정한 두께를 갖거나 또는 지판(drop panel)과 일체가 되어야 한다.

(3) 플랫 슬래브는 격자해석, 유한요소법, 항복선 또는 등가골조법과 같은 검증된 방법을 사용하여 해석하여야 한다. 이때 적절한 기하학적 특성 및 재료 특성을 사용하여야 한다.

##### 4.6.4.2 등가골조법

(1) 플랫 슬래브 구조물은 인접 패널(4개의 인접지점에 의해 구분된 영역)의 중심선 사이의 슬래브 단면과 기둥으로 구성된 뼈대로, 가로방향과 세로방향의 두 개의 방향으로 나누어야 한다. 부재의 강성은 전단면을 사용하여 계산할 수 있다. 연직 하중에 대한 강성은 패널의 전체 폭을 기준으로 계산할 수 있으며,수평 하중에 대한 강성은 패널 전체 폭에 대한 강성의 40%를 사용하여야 한다. 패널에 작용하는 하중은 전체하중을 각 방향의 해석에 대해서 사용한다.

(2) 해석으로 구한 총 휨모멘트는 슬래브 폭 전역에 분포되어진다. 탄성 해석에서는 부(-)모멘트가 기둥의 중심선 쪽으로 집중되는 경향이 있다.

(3) 패널은 그림4.6-9와 같이 주열대와 중간대로 나누어 설계하며, 휨모멘트는 표 4.6-1과 같이 배분한다.

(4) 그림 4.6-9에 나타낸 것과 같이 주열대의 폭이 <img src="../../assets/8711b110870b231cec8481aabbb8fe35a95315d1aa9ae758907bf7ae39609dcc.gif" alt="KCSC image">와 다른 경우, 예를 들어 지판의 폭과 같은 경우, 주열대와 중간대에 의해 저항되는 설계휨모멘트는 수정된 폭에 비례하여 조정하여야 한다.

(5) 비틀림에 대해 적절하게 설계된 테두리 보가 없는 경우에 외부기둥 또는 모서리 기둥으로 전달되는 휨모멘트는 사각형 기둥의 경우 <img src="../../assets/82d989927b28b7c0d56811055df4144d44bed5d9563ea1b0a001e9b820d86c2c.gif" alt="KCSC image">(<img src="../../assets/8f06f740691b6794f69aaf4329c6f19458f43a0474f86a7647307f931556666e.gif" alt="KCSC image">의 정의는 그림 4.6-10 참조)이하이어야 한다. 이 경우 외측경간의 정 모멘트는 적절하게 조정하여야 한다. 사각형 단면이 아닌 기둥의 경우에는 등가 사각형 단면으로 치환하여 적용한다.

<table>
<caption>
표 4.6-1 플랫 슬래브에 대한 휨모멘트의 단순 분배
</caption>
<tbody>
<tr>
<td>
구분</td>
<td>
부(-)모멘트</td>
<td>
정(+)모멘트</td>
</tr>
<tr>
<td>
주열대</td>
<td>
60-80%</td>
<td>
50-70%</td>
</tr>
<tr>
<td>
중간대</td>
<td>
40-20%</td>
<td>
50-30%</td>
</tr>
<tr>
<td colspan="3">
주) 주열대와 중간대의 부모멘트와 정모멘트의 총합은 항상 100%가 되어야 한다.</td>
</tr>
</tbody>
</table>

<img src="../../assets/1eb6a25029764754bdfc4137d9576e9f8b6be1625238007da6b42c9a2b991c67.gif" alt="KCSC image">

참고: 지판의 폭이 (<img src="../../assets/9bc75cf53781a0015d4fb1bb665b5a45531d3eb185d6da40f7e2d74f7535e89b.gif" alt="KCSC image">/3) 보다 큰 경우, 주열대는 지판의 폭을 사용한다.

 중간대의 폭은 적절하게 조정하여야 한다.

그림 4.6-9 플랫 슬래브의 패널 구분

<img src="../../assets/2472f270763d239bd7de43afb9c004fc255ca810cfb193101f44e9084d120c20.gif" alt="KCSC image">

참고: <img src="../../assets/e823044e5b5a911d15a268c9945c2d5358963b976b31ae96c573f0a0c851b072.gif" alt="KCSC image">는 <img src="../../assets/27f55952614c667977eba938c0f1414f62065d658b35ad59c0f5b56ecac33759.gif" alt="KCSC image"> 보다 클 수 있다.Note: <img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image">는 <img src="../../assets/42f8b60aad1e716a61a5e3c45b5cec5355db766b89a103d7efabca6c44b24607.gif" alt="KCSC image"> 보다 클 수 있고, <img src="../../assets/e823044e5b5a911d15a268c9945c2d5358963b976b31ae96c573f0a0c851b072.gif" alt="KCSC image">는 <img src="../../assets/27f55952614c667977eba938c0f1414f62065d658b35ad59c0f5b56ecac33759.gif" alt="KCSC image"> 보다 클 수 있다.

a) 가장자리 기둥 b) 모서리 기둥

참고: <img src="../../assets/e823044e5b5a911d15a268c9945c2d5358963b976b31ae96c573f0a0c851b072.gif" alt="KCSC image">는 슬래브 모서리로부터 기둥의 가장 안쪽 표면까지의 거리

그림 4.6-10 슬래브 모서리의 유효폭의 정의

##### 4.6.4.3 기둥이 불규칙하게 배치된 플랫 슬래브

(1) 기둥이 불규칙하게 배치된 플랫 슬래브의 경우에는 등가골조법, 격자해석 또는 유사한 탄성해석법이 적용되지 않는다. 이러한 경우 다음 순서에 따른 단순 방법을 적용하여 해석을 수행하여도 좋다.

① 총 계수하중에 대한 슬래브 해석.

② 경간 중앙과 기둥의 휨모멘트는, 하나씩 건너뛴 경간에 하중이 재하되지 않음으로써 휨모멘트가 증가하는 효과를 반영하여야 한다. 따라서 위험경간에는 총 계수하중을 재하하고 나머지 경간은 계수 고정하중을 재하 한다. 경간들 사이의 고정하중의 편차가 큰 곳에서는 하중이 재하되지 않은 경간에 대해서는 고정하중 계수로 1.0을 사용하여야 한다.

③ 이러한 특별한 하중 재하에 대한 영향은 다른 위험 경간과 지점에 대해 동일한 방법으로 적용할 수 있다.

(2) 외측 기둥에 대한 휨모멘트 전달을 고려한 구속 효과는 4.6.4.2를 적용해야 한다.

##### 4.6.4.4 플랫 슬래브의 철근 배치

(1) 내측 기둥부 슬래브 철근

① 플랫 슬래브의 내측 기둥에는 기둥 중심선을 양방향 대칭으로 0.67<img src="../../assets/c65c3d1265b82a1bdf2bdff8285f60a89d2194c14ff2d1d6d0ae0bb46030f3af.gif" alt="KCSC image">의 상부 철근을 주열대 폭의 1/2 내부에 배치하여야 한다. <img src="../../assets/c65c3d1265b82a1bdf2bdff8285f60a89d2194c14ff2d1d6d0ae0bb46030f3af.gif" alt="KCSC image">는 주열대에서 부모멘트에 저항하기 위한 소요 철근량을 나타낸다(그림 4.6-9 참조).

② 각각의 직교축 방향으로 기둥을 통과하는 2개 이상의 하부 철근을 내측 기둥부에 배치하여야 한다.

(2) 외측 기둥부 슬래브 철근

슬래브에서 외측 기둥으로 휨모멘트를 전달하기 위한 철근은 그림 4.6-10에 나타낸 유효폭(<img src="../../assets/912eef61e24335d5fb735aaaab51601ce606b1913f1bda127354f6837e87ba2a.gif" alt="KCSC image">) 내에 자유단 모서리에 직각 방향으로 배치하여야 한다.

(3) 2방향(뚫림) 전단철근

① 2방향 전단철근이 요구되는 부분(4.1.4 참조)은 집중 하중이 재하되는 면 둘레 또는 기둥과 전단철근이 더 이상 요구되지 않는 위험단면 둘레의 1.5<img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image"> 사이에 2방향 전단철근을 배치해야 한다. 2방향 전단철근은 두 개 이상의 전단철근을 사용해야 한다(그림 4.6-11 참조). 이때 전단철근의 수평간격은 0.75<img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image"> 이하이어야 한다.

  위험단면 둘레 주변의 전단철근 간격은 첫 번째 지배단면 전단철근이 필요하지 않은 첫 번째 위치(재하면에서 2 <img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image"> 떨어진 위치) 내에서 1.5 <img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image"> 이하이어야 하며, 첫 번째 지배단면을 벗어난 위치에서는 2 <img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image"> 이하이어야 한다.(그림 4.1-9 참조)

② 2방향 전단철근이 필요한 위치에서의 최소 전단철근량 <img src="../../assets/c9889c73e856e17d8e3c73b91f3373e4fca2733d8586cbcef8386add54d50f06.gif" alt="KCSC image">은 식 (4.6-17)과 같다.

<img src="../../assets/9975823943a268fe6967c0f25b1ed4af6d94ef5c7d2ab80282d585b3a717604b.gif" alt="KCSC image">      (4.6-17)

여기서, <img src="../../assets/5477645a99d42ff4d1357de3bd5e1659f529e92f2c687d6c29b6ecb223420906.gif" alt="KCSC image"> = 주철근과 전단철근 사이의 경사각(예, 수직전단철근 <img src="../../assets/b42a0bc6d84958672b54247412fa553167d4b498b8f9694c0328697a4e3439d3.gif" alt="KCSC image">, <img src="../../assets/f0734aa741d5ec4c348ca4ce3ed9203232627389c8a0e951781ce3769eb38b39.gif" alt="KCSC image">)

<img src="../../assets/a2e277a8142de699e96d8ea250ca7b4ad29151a0de8d7adc225e7e4aa997b2c9.gif" alt="KCSC image">= 경사방향의 전단철근 간격

<img src="../../assets/39f829d0edcdab622ac1d7b93eacd689441d4dd92c143f7f73267851d56e8f44.gif" alt="KCSC image">= 접선방향의 전단철근 간격

<img src="../../assets/12b21f089f458a5e7828b3c3e278ce1892ff4e0a5ab2ffebfce6f8c36ebf4821.gif" alt="KCSC image"> = 1MPa

③ 굽힘철근이 재하면을 통과하거나, 재하면으로부터 0.25<img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image"> 이내에 있는 경우 굽힘철근을 전단철근으로 사용할 수 있다.

④ 받침부 표면 또는 재하면의 주변과 가장 가까운 전단철근 사이의 거리는 <img src="../../assets/938818db0c561999d2809ed538711e55da0e5be3f0493c3dacd19b5d84652b95.gif" alt="KCSC image">/2 이하로 하여야 한다. 이 거리는 인장철근 위치에서 취해야 한다. 만약 굽힘철근이 1개의 철근으로 배치된 경우라면 굽힘철근의 경사각은 30°이상을 사용할 수 있다.

<img src="../../assets/88226086a8b979935df2ec0f0442fbf0141b19a64029b43e70fee4a72a169c85.gif" alt="KCSC image">

그림 4.6-11 2방향 전단철근

#### 4.6.5 교량의 콘크리트 바닥슬래브

##### 4.6.5.1 일반 사항

(1) 교량의 콘크리트 슬래브로 된 바닥판은 지지하는 거더 또는 요소 부재와 합성되도록 하여야 한다. 완전 합성작용이 발휘되도록 바닥슬래브와 지지 요소 사이에는 충분한 전단연결재를 배치하여야 한다.

(2) 바닥판은 처짐을 포함한 과대한 변형이 발생하지 않도록 설계하여야 한다. 활하중과 그 동적효과에 의해 유발되는 바닥판 처짐량은 다음의 한계값을 초과하지 않아야 한다.

여기서 L은 바닥판 받침부의 중심간 거리이다.

① 사람의 통행이 없는 바닥판; <img src="../../assets/72522ea335b9dadbefeecdca5d00666bebc1db9c5cc7ff82e6467fd38b1728b1.gif" alt="KCSC image">

② 제한된 수의 사람이 통행하는 바닥판; <img src="../../assets/5ebe9b96cbde05f05a97c6002a86c3cbd9facd404eec3ce7be1d0e0203b30022.gif" alt="KCSC image">

③  많은 사람이 통행하는 바닥판; <img src="../../assets/f6e0788cb8166092a9392c6f4f364d0d39423ef51cf4ff1ee32fc14b7df24dde.gif" alt="KCSC image">

(3) 콘크리트 슬래브 바닥판의 피로한계상태에 대한 검증을 수행하지 않아도 된다.

(4) 지간과 폭의 비가 1:2를 넘는 콘크리트 바닥판에서 하중영향을 해석하기 위하여 KDS 24 10 11(4.6.2)에 규정된 근사해석법을 적용할 수 있다.

(5) 특별히 요구되지 않는 한, 콘크리트 바닥판은 홈 또는 마모 방지 층의 두께를 뺀 판 최소 두께는 220mm 보다 작아서는 안 된다. 프리스트레스트 콘크리트 바닥판의 최소두께는 200mm 이상이어야 한다. 바닥판의 최소 피복 두께는 4.4의 규정을 따라야 한다.

(6) 콘크리트 거더로 지지되는 콘크리트 바닥판의 전단연결재는 4.1.2.5의 규정에 따르고, 강재 거더에 지지되는 바닥판은  KDS 24 14 31의 해당 규정에 따라 전단연결재를 설계하여야 한다.

(7) 바닥판의 경사각이 25° 이하일 경우에는 주철근을 경사 방향으로 배치할 수 있다. 그러나 경사각이 이보다 클 경우에는 주 교각에 직각 방향으로 주철근을 배치하여야 한다.

(8) 윤하중의 접지에 의한 바닥판의 뚫림전단 영향을 4.1.4에 따라 검토하여야 한다.

(9) 교량의 진입부 또는 지간 내부의 바닥판의 연속성이 확보되어 있지 않는 바닥판 모서리 영역에는 격벽이나 다른 선부재로 보강하여 지지되도록 하여야 한다. 이 격벽은 윤하중에 의해 유발되는 휨모멘트와 전단력을 저항할 수 있도록 바닥판과 일체로 설계되어야 한다.

##### 4.6.5.2 경험적 설계법

(1) 적용 범위

① 교량 바닥슬래브에 대한 경험적 설계법은 윤하중을 지지하는 교량 바닥판의 주요한 구조적 거동이 휨이 아닌 아치 작용이라는 사실에 근거한 설계법이다. 이 설계법을 적용하여 바닥판을 설계하는 경우 별도의 구조 해석을 수행하지 않아도 된다.

② 경험적 설계법은 이 절 이외의 어떤 항에도 적용할 수 없다.

③ 이 설계법은 3개 이상의 지지 거더와 합성으로 거동하고, 바닥판의 지간 방향이 차량 진행 방향에 직각인 경우의 콘크리트 바닥판에만 적용할 수 있다.

④ 이 절의 규정들은 캔틸레버 바닥판에 적용할 수 없으며, 캔틸레버 바닥판에 대한 설계는 일반 슬래브 설계 방법을 따른다.

(2) 경험적 설계법을 사용하여 바닥판을 설계할 때, 바닥슬래브의 유효 지간은 다음과 같게 취하여야 한다.

① 바닥판이 벽체 또는 보와 일체로 되어 있는 경우, 받침부 내면사이 순거리

② 강재 거더 또는 콘크리트 거더로 지지된 바닥판인 경우, 플랜지 끝까지의 거리에다 복부 내면에서 플랜지 맨 끝단까지 거리를 합한 값

(3) 설계 조건

교량 바닥슬래브의 두께는 바닥판의 흠집, 마모, 철근 피복 두께를 제외한 수치로 하며, 다음의 조건을 만족시킬 경우에만 경험적 설계법을 적용할 수 있다.

① 바닥판이 콘크리트 거더 또는 강재 거더에 합성 지지된 경우

② 가로보 또는 격벽이 교각 선상에 설치되어 있는 경우

③ 거더 플랜지부의 헌치와 같이 국부적으로 두껍게 한 곳을 제외하고 전체적으로 바닥판의 두께가 균일해야 함.

④ 바닥판의 두께에 대한 유효지간의 비가 6 이상 15 이하인 경우

⑤ 바닥판의 상·하부 철근의 외측면 사이의 두께가 150mm 이상인 경우

⑥ 유효 지간이 3.6m를 초과하지 않는 경우

⑦ 바닥판의 흠집, 마모면, 그리고 보호피복두께층을 제외한 바닥판의 최소두께가 240mm 이상인 경우

⑧ 캔틸레버부의 길이가 내측 바닥판 두께의 5배 이상이거나 캔틸레버부의 길이가 내측 바닥판 두께에 3배 이상이고 연속인 콘크리트 방호책과 구조적으로 합성이 된 경우

⑨ 콘크리트는 현장 타설되어 습윤양생되어야 하며, 기준압축강도가 27MPa 이상인 경우

⑩ 콘크리트 바닥판은 바닥판을 지지하는 구조부재들과 완전합성거동을 하여야 함

⑪ 콘크리트 또는 강 거더교인 경우, 위 조항을 만족시키기 위하여 바닥판과 콘크리트 주거더를 합성시키는 전단연결재가 충분히 배치되어야 한다.

(4) 보강 철근량

① 현장 타설 콘크리트 바닥판에는 4개 층의 철근을 배치한다. 철근은 콘크리트 피복두께 요구 조건에 의해 허용되는 한도에서 바깥 표면에 가까이 배치하며, 유효 경간 방향으로 배치되는 철근을 가장 바깥쪽 층에 배치하여야 한다.

② 배치해야 되는 4개 층의 철근량은 아래에서 정한 최솟값 이상이어야 한다.

  경간 방향 : 하부 철근량 = 콘크리트 바닥판 단면의 0.3% 이상

  상부 철근량 = 콘크리트 바닥판 단면의 0.3% 이상

  경간방향에 직각방향 : 하부 철근량 = 콘크리트 바닥판 단면의 0.3% 이상

  상부 철근량 = 콘크리트 바닥판 단면의 0.3% 이상

(5) 철근의 종류 및 배치

① 배치되는 철근은 SD400 이상이어야 한다.

② 모든 철근은 직선으로 배치하며 겹침이음만 사용할 수 있다.

③ 철근의 중심간격은 100mm 이상 또한 300mm 이하로 한다. 다만, 바닥판 지간방향의 하부 인장 주철근의 중심 간격은 바닥판의 두께를 넘어서는 안 된다.

④ 사교의 경사각이 20°를 넘는 경우, 단부 바닥판의 철근은 단부 끝단에서 바닥판의 유효지간에 해당하는 위치까지 (4)에서 규정한 철근량의 2배를 배치한다.

##### 4.6.5.3 전통적 설계법

(1) 4.5에서 규정한 바닥판의 전통적 설계법은 네층으로 구성된 철근이 배치되고 4.6.5.1의 일반 사항에 부합된 경우에만 적용한다.

(2) 배력철근

① 집중하중으로 작용하는 윤하중을 수평 방향으로 분산시키기 위해 정모멘트에 발생되는 바닥판 하부에는 주철근의 직각 방향으로 배력 철근을 배치하여야 한다. 이때 철근량은 정모멘트에 의해 소요되는 주철근량에 대해 다음과 같이 계산한 백분률을 적용한 값으로 한다. 여기서 <img src="../../assets/a96316ff28cb28e47d55316e5c11a7cddca7efd7f27cba67c908d05645a2e090.gif" alt="KCSC image">은 바닥판의 지간(m)이다.

가. 주철근이 차량 및 열차진행 방향에 직각인 경우

<img src="../../assets/b1220266a282911a7e33c00fb08816dd89421fc74433eb33f6899c65434e20e4.gif" alt="KCSC image">

나. 주철근이 차량 및 열차 진행 방향에 평행한 경우

<img src="../../assets/ac2c0604037fb40e5ec46c54eee7aff04727da3078e29b02fb40e0dfe9f05c9f.gif" alt="KCSC image">

단, 합성거더교에 적용되는 장지간 교량바닥판에서는 KDS 24 10 11(4.6.2.4(3)와 4.6.2.5(3))의 교축방향 설계휨모멘트를 고려하여 배력철근(교축방향철근)량을 산정해야 한다.

② 주철근이 차량 및 열차 진행 방향에 직각인 경우 위에서 산정한 배력철근을 바닥판 지간 중앙부 1/2 구간에 배치하며, 나머지 구간에는 산정된 배력철근량의 50% 이상 배치한다.

③ 배치할 배력철근량은 온도 및 건조수축에 소요되는 철근량 이상이어야 한다.

#### 4.6.6 기 둥

##### 4.6.6.1 적용범위

(1) 이 규정은 단면의 큰 치수가 작은 치수의 4배 이하인 기둥에 적용한다.

##### 4.6.6.2 기둥의 축방향 철근

(1) 비합성 기둥의 축방향 긴장재 및 철근은 다음 식을 만족하는 최대단면적 이하로 배치하여야 한다.

<img src="../../assets/51b2967383598ad6fdbd72757589e1ace330b804106e85c09e1eb750ee0c8214.gif" alt="KCSC image">                  (4.6-18)

<img src="../../assets/9ce9f4df4cafd516490058f5d10106f332a0e6a44d8f8c5aa08a7bdd9b84708c.gif" alt="KCSC image">                     (4.6-19)

여기서, <img src="../../assets/c65c8c59efbe6529897af77b15f8a8b5a96c490bf35fa0c2029a1cda4a7c90ec.gif" alt="KCSC image"> = 겹침이음된 철근을 포함한 모든 철근의 총 단면적(<img src="../../assets/f5a01ef9aae4e5baf348bbd6e6882f819433a4edfe8ff4df02e1f4b48d6784d3.gif" alt="KCSC image">)

<img src="../../assets/9e97fd33a2f8f7b1a3f01350be02615ecc90c3622c46e6d8f91f5c698a40cd73.gif" alt="KCSC image"> = 기둥의 단면적(<img src="../../assets/f5a01ef9aae4e5baf348bbd6e6882f819433a4edfe8ff4df02e1f4b48d6784d3.gif" alt="KCSC image">)

<img src="../../assets/ecbee92df728b1ee1de763738a566e7b0161da236d6f8bd963f3c2bd07339903.gif" alt="KCSC image">= 프리스트레싱 강재의 단면적(<img src="../../assets/f5a01ef9aae4e5baf348bbd6e6882f819433a4edfe8ff4df02e1f4b48d6784d3.gif" alt="KCSC image">)

<img src="../../assets/142bc0cb353d12be28acd67c989871a80f534715cea05ef443f23eaf3c2978de.gif" alt="KCSC image"> = 프리스트레싱 강재의 설계인장강도(MPa)

<img src="../../assets/d28f0022eabdceabb48e865c408504f6a56f396ee43ce3d4ee654c4f9fb5753d.gif" alt="KCSC image"> = 축방향 철근의 설계기준항복강도(MPa)

<img src="../../assets/737299aa903b138003a98ab4319a9a8dad27bb711b8f6ad77a030559b694b7f6.gif" alt="KCSC image"> = 콘크리트의 설계기준압축강도(MPa)

<img src="../../assets/10eab4b09f8d8c1e96e5ee1b059babef4e101291b62cf70f6f323cb8b85999c5.gif" alt="KCSC image"> = 프리스트레싱 강재의 유효 긴장응력(MPa)

(2) 비합성 기둥의 축방향 긴장재 및 철근은 다음 식을 만족하는 최소단면적 이상으로 배치하여야 한다.

<img src="../../assets/3b4acce4d85a6967968a65d47f9d64d04f830cfb363e0bd80f0b88d6c7ba310d.gif" alt="KCSC image">                (4.6-20)

여기서, <img src="../../assets/c53301a38832abb3ed606b614f43593c63dfbad0a27d55b1fbfef3b1754387ce.gif" alt="KCSC image"> = 겹침이음 위치가 아닌 일반 단면에서의 축방향 철근 단면적(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

(3) 다각형 단면 기둥의 경우 각 모서리에 최소한 1개의 축방향 철근이 배치되어야 하며, 원형 단면은 4개 이상의 축방향 철근을 배치하여야 한다.

##### 4.6.6.3 기둥의 횡방향 철근

(1) 기둥의 횡방향 철근은 사각형 후프띠철근과 보강띠철근, 원형 띠철근, 단일 철근으로 제작된 나선철근, 기계적 이음으로 연결된 나선철근으로 구성한다. 내진 설계의 경우에는 해당 규정에 따라 횡방향 철근을 배치하도록 한다.

(2) 기둥의 횡방향 철근은 축방향 철근 최대 지름의 1/4 이상의 지름을 가진 철근이어야 한다. 횡방향 철근으로 용접강선망을 사용하는 경우 강선의 지름은 5mm 이상이어야 한다.

(3) 기둥의 횡방향 철근은 적절하게 정착되어야 한다.

(4) 나선철근의 간격은 4.6.6.4(3)을 따르며 띠철근의 간격은 4.6.6.5(3)을 따른다.

(5) 보 또는 슬래브의 상부 또는 하부와, 기초의 상부와 접하는 기둥 단면의 치수 중 큰 치수와 동일한 거리 이내에 있는 기둥 단면은 (4)의 최대 간격을 계수 0.6을 적용하여 감소시켜야 한다.

(6) D13 이상의 축방향 철근이 겹침이음된 구간의 기둥 단면은 (4)의 최대 간격을 계수 0.6을 적용하여 감소시켜야 하며, 겹침이음된 구간에 3개 이상의 횡방향 철근을 등간격으로 배치하여야 한다.

(7) D35 이상의 축방향 철근이 한 다발 내에 2개 이상으로 묶어 있을 경우에는 횡방향 철근 간격을 (4)에 규정된 간격의 1/2로 취하여야 한다.

(8) 기둥의 크기가 변하는 구간과 같이 축방향 철근의 방향이 변하는 위치에서는 횡방향 철근의 간격은 횡방향력을 포함하여 계산해야 한다. 이 영향은 방향의 변화가 1/12 이하인 경우 무시할 수 있다.

(9) 원형 단면과 타원형 단면을 제외한 기둥 단면에서는 모든 모서리에 있는 축방향 철근과 하나 건너 있는 축방향 철근이 135° 이하로 구부린 띠철근의 모서리에 의하여 횡지지되도록 띠철근을 배치하여야 하며, 어떤 축방향 철근도 띠철근을 따라 횡지지된 축방향 철근의 양쪽으로 중심간격이 600mm를 초과하지 않아야 한다.

(10) 하나의 후프띠철근에 보강띠철근을 추가로 사용할 때는 하나의 연속된 철근으로 한쪽 단에 135° 이상의 갈고리를 갖고, 다른 쪽 단에 90° 이상의 갈고리를 갖는 보강띠철근을 사용하여야 한다. 이때, 135°갈고리는 띠철근 지름의 6배와 80mm 중 큰 값 이상의 연장길이를 가져야 하며, 90°갈고리는 띠철근 지름의 6배 이상의 연장길이를 가져야 한다.

(11) 축방향 철근이 원형으로 배치된 경우에는 원형 띠철근을 사용할 수 있으며, 원형 띠철근의 이음부분이 엇갈리도록 배치하여야 한다.

(12) 기둥의 최하단 띠철근은 기초나 하단 연결 부재의 상부로부터 횡방향 철근 간격의 1/2 이내에 배치하여야 하며, 최상단 띠철근은 상단 연결 부재의 최하단 수평철근으로부터 횡방향 철근 간격의 1/2 이내에 배치하여야 한다.

(13) 기둥에 소성힌지가 형성되도록 설계하는 경우에는 소성힌지구역의 철근 상세를 내진설계기준의 철근 상세에 따라야 한다.

##### 4.6.6.4 나선철근 상세

(1) 4.6.6.3의 횡방향 철근의 일반 규정 외에 나선 철근에 대해서는 이 절의 상세 규정을 적용한다.

(2) 말뚝을 제외한 압축부재의 나선철근으로는 최소지름 9mm 이상의 이형철근, 원형철근, 또는 철선을 사용하며, 한 개 또는 다수의 연속 나선이 일정 간격으로 배치되어야 한다. 나선철근은 모든 축방향 철근을 둘러싸고 접촉한 상태로 배치되어야 한다.

(3) 나선철근의 순간격은 25mm 이상, 굵은골재 최대치수의 1.33배 이상으로 하며 나선철근 중심간의 간격은 축방향 철근 지름의 6배 이하, 150mm 이하로 하여야 한다.

(4) 나선철근은 압축부재 양단에서 1.5회전만큼 더 연장하여 정착시켜야 한다.

(5) 나선철근은 다음 중 하나의 방법으로 연결할 수 있다.

① 일반 철근의 경우 철근 지름의 48배 이상, 도막철근의 경우 철근 지름의 72배 이상, 철선의 경우 지름의 48배 이상의 겹침이음

② 성능이 확인된 기계적 연결 장치

③ 성능이 확인된 용접 이음

##### 4.6.6.5 띠철근 상세

(1) 4.6.6.3의 횡방향 철근의 일반 규정 외에 띠 철근에 대해서는 이절의 상세 규정을 적용한다.

(2) 띠철근 압축부재에서는 모든 축방향 철근을 다음과 같은 띠철근으로 둘러싸야 한다.

① D32 이하의 축방향 철근: D10의 띠철근

② D35 이상의 축방향 철근: D13의 띠철근

③ 다발철근: D16의 띠철근

④ 철근대신 등가단면적의 이형철선이나 용접철선망을 띠철근으로 사용해도 좋다.

(3) 띠철근의 간격은 축방향 철근 최소 지름의 20배 이하, 압축부재의 최소치수 이하, 400mm 이하로 하여야 한다. D32보다 큰 철근을 다발로 한 경우에, 띠철근의 간격은 부재 최소치수의 ½ 이하, 150mm 이하로 하여야 한다.

(4) 띠철근은 모든 모서리에 있는 축방향철근과 하나 건너 있는 축방향철근이 135° 이하로 구부린 띠철근의 모서리에 의하여 횡지지되도록 배치하여야 하며, 어떤 축방향철근도 띠철근을 따라 횡지지된 축방향철근의 양쪽으로 중심간격이 600mm를 초과하지 않아야 한다. 기둥에 소성힌지가 형성되도록 설계하는 경우에는 어떤 축방향 철근도 횡지지된 축방향 철근과의 순간격이 150mm를 초과하지 않아야 한다.

(5) 축방향 철근이 원형으로 배치된 경우에는 원형띠철근을 사용할 수 있으나 띠철근의 이음부분이 엇갈리도록 원형띠철근을 배치하여야 한다.

(6) 압축부재의 최하단 띠철근은 기초나 하단연결부재의 상부로부터 띠철근 간격의 ½이내에 배치하여야 하며, 최상단 띠철근은 상단연결부재의 최하단 수평철근으로부터 띠철근 간격의 ½이내에 배치하여야 한다.

#### 4.6.7 속빈 사각형 단면 압축부재의 보강철근

##### 4.6.7.1 일반사항

(1) 단면 내의 종방향 철근의 총단면적은 <img src="../../assets/fde8a77b9653926fbe2a9ffe6ef1ff8c923169aeaeb155986799cfe58c218dd7.gif" alt="KCSC image"> 이상이어야 한다.

(2) 단면의 각 벽에는 2개층의 철근을 배치하여야 하며 1개층은 벽면 가까이에 배치하여야 한다. 2개층의 철근량은 비슷하도록 한다.

##### 4.6.7.2 철근 간격

(1) 종방향 철근의 중심간격은 벽체두께의 1.5배 또는 450mm 중 작은 값 이하이어야 한다. 횡방향철근의 수직방향으로의 중심간격은 벽체두께의 1.25배 또는 300mm 중 작은 값 이하이어야 한다.

##### 4.6.7.3 띠철근

(1) 각 벽체에 배치된 2개층의 철근에는 중간띠철근을 배치하여야 한다. 중간띠철근의 한쪽단에는 135°표준갈고리가 있어야 하고 다른 단에는 90°의 표준갈고리가 설치되어야 한다. 중간띠철근은 종방향 철근과 횡방향 철근의 교차점에 배치하여야 한다. 그리고 모든 중간띠철근의 갈고리는 교차점에서 종방향 철근과 횡방향 철근 모두를 감싸야 한다. 종방향 철근과 횡방향 철근은 각각 600mm 이하의 간격을 갖는 중간띠철근 갈고리로 감싸야 한다.

(2) 세그먼트로 시공되는 부재에는 각 세그먼트의 상부 및 하부 모서리를 따라 추가적인 중간띠철근을 배치하여야 한다. 단면의 벽체에 배치된 1쌍의 내측 및 외측 종방향 철근 단부를 연결하기 위해서 중간띠철근을 배치하여야 한다.

##### 4.6.7.4 겹침이음

(1) 횡방향 철근은 단면의 모서리에서 90°갈고리를 겹쳐 연결할 수 있다. 횡방향 철근의 직선 겹침이음은 허용되지 않는다. 만약, 종방향 철근과 횡방향 철근의 교차점에 위치하는 4개 이상의 중간띠철근의 갈고리가 겹침이음된 철근의 겸침이음 길이 전체를 둘러싼다면 직선 겹침이음도 허용된다.

##### 4.6.7.5 후프철근

(1) 단면의 모서리에 위치한 종방향 철근은 폐쇄철근으로 둘러싸야 한다. 만약 폐쇄철근을 배치할 수 없다면 다리 길이가 적어도 벽체두께의 2배이고 끝단이 다른 끝단쪽으로 90° 꺾어진 한 쌍의 U-형 철근을 사용할 수 있다.

(2) 단면 모서리에 위치한 포스트텐션 덕트는 폐쇄철근 또는 끝단에 90°의 갈고리를 갖는 스터럽을 사용하여 모서리 영역에 정착시켜야 한다. 이때 스터럽은 단면의 외측면 가까이에 배치된 하나 이상의 종방향 철근을 감싸야 한다.

#### 4.6.8 벽체

##### 4.6.8.1 일반사항

(1) 이 규정은 두께에 대한 길이의 비가 4 이상인 철근콘크리트 벽체에 적용한다. 벽체의 철근량과 철근 상세는 스트럿-타이 모델을 적용하여 설계 할 수 있다(4.1.5 참조). 주로 면외 휨을 받는 벽체의 경우에는 슬래브의 규정을 적용한다(4.6.3 참조).

##### 4.6.8.2 수직 철근

(1) 콘크리트의 비균열이 보장되거나, 극한한계상태에서 완전한 강도를 발휘하는 것이 증명되지 않는다면, 겹침이음 위치가 아닌 부분의 수직 철근량은 0.002<img src="../../assets/783e30a9602214510572cdd6970697e4bf69e06bd4219a928d2e252f047a1ef5.gif" alt="KCSC image">∼0.04<img src="../../assets/783e30a9602214510572cdd6970697e4bf69e06bd4219a928d2e252f047a1ef5.gif" alt="KCSC image">이어야 한다.

(2) 설계에서 최소철근량이 지배적인 경우, 최소철근량의 1/2을 벽체 각 표면에 배치하여야 한다.

(3) 두 수직 철근 사이의 간격은 벽체 두께의 3배 또는 400mm 중 작은 값 이하이어야 한다.

##### 4.6.8.3 수평 철근

(1) 벽면에 평행한 수평 철근은 각 벽체의 표면에 배치되어야 한다. 수평 철근량은 수직 철근량의 25% 또는 <img src="../../assets/eac254441fab8602892ba4b9e29bcba8a11fcc6cfb2ce6a21560089f99cfc39b.gif" alt="KCSC image"> 중 큰 값 이상이어야 한다.

(2) 두 수평 철근 사이의 간격은 400mm 이하이어야 한다.

##### 4.6.8.4 횡방향 철근

(1) 두 면에서 총 수직 철근량이 <img src="../../assets/f3efc4870a8cb63e8e98e3471fbb9b22e64c662542fb96e32bcb7474bdcce7a5.gif" alt="KCSC image">를 초과하는 벽체 부분에 대해서는 기둥의 철근 상세 규정과 동일하게 전단철근 형태의 횡방향 철근을 배치하여야 한다.(4.6.6.3 참조)

(2) 주철근이 벽체 표면 가장 가까이에 배치된 곳에서 횡방향 철근은 벽체 단위면적당 4개 이상 배치하여야 한다. 지름이 16mm 이하인 용접강선망이 지름의 2배 이상의 피복두께를 갖고 배치된 경우 횡방향 철근은 배치하지 않아도 된다.

#### 4.6.9 깊은 보

(1) 깊은 보 (1.5.2.1(1)①의 정의 참조)는 각각의 면에 인접한 직교 철근망을 수직과 수평 방향으로 배치하여야 한다. 이때 깊은 보 양면 각각의 철근망은 최소 철근량이 <img src="../../assets/eac254441fab8602892ba4b9e29bcba8a11fcc6cfb2ce6a21560089f99cfc39b.gif" alt="KCSC image">로서 1m 당 150mm2(<img src="../../assets/8a8224500b89a30714cc6ae43d9f0d4a93bea1add7b3f32d3c48adfd162ca160.gif" alt="KCSC image">) 이상이어야 한다.

(2) 철근망의 두 인접한 철근 사이의 간격은 깊은 보 두께의 2배 또는 300mm 중 작은 값 이하여야 한다.

(3) 절점영역과 보의 단부 사이에 정착길이 <img src="../../assets/edb5155d8db2b1323497d8cc035fede12aade7511139a1c05590eb4cedb7024b.gif" alt="KCSC image">가 충분하지 않은 경우, 설계 모델에서 고려된 타이에 해당하는 철근은 굽힘철근, U형 또는 정착장치를 사용하여 절점영역에서 힘의 평형을 만족하기 위하여 완전히 정착되어야 한다.

#### 4.6.10 기초판

##### 4.6.10.1 말뚝 머리판

(1) 말뚝의 외측으로부터 머리판 단부까지의 거리는 머리판에서 인장력이 적절하게 지지될 수 있는 거리로 하여야 한다. 또 현장에서 예상되는 말뚝의 시공오차도 고려하여야 한다.

(2) 말뚝 머리판의 철근은 스트럿-타이 모델 또는 적절한 휨해석 방법을 적용하여 설계하여야 한다.

(3) 하중에 저항하기 위한 주인장철근은 말뚝 상단 위의 응력 도입 영역에 집중 배치되어야 한다. 만약 인장철근량이 최소철근량 이상인 경우 판의 하부 표면을 따라 고르게 분포되는 철근은 생략할 수 있다. 만약 기초판의 측면과 상부 표면에 인장력 발생의 가능성이 없다면 기초판의 측면과 상부 표면에 철근을 배치하지 않아도 된다.

(4) 인장철근의 정착을 위해 횡방향 용접철근을 사용할 수 있다. 이 경우 횡방향 철근은 철근의 정착구역에서 횡방향 철근의 일부분으로 간주할 수 있다.

(5) 말뚝의 상향 반력에 의해 발생된 압축력은 말뚝 단부로부터 45° 각도로 퍼진다고 가정할 수 있다(그림 4.6-12 참조). 이 압축력은 정착길이 계산 시 고려하여야 한다.

<img src="../../assets/562cc6af10de737f097a5916918c7594cc71d37f9cb264b51a03a0c99554311e.gif" alt="KCSC image">

그림 4.6-12 정착 성능이 증가하는 압축영역의 확대

##### 4.6.10.2 확대기초판

(1) 일반

① 주철근은 4.5.4의 규정에 따라 정착되어야 한다. 확대기초판 설계 시에는 4.6.10.2(2)의 설계 모델을 사용할 수 있다.

② 원형 확대기초판의 주철근은 직교 방향으로 배치하여야 하며 기초판 지름의 50%±10% 폭에 해당하는 기초판 중앙부에 집중 배치되어야 한다.(그림 4.6-13 참조) 이 경우 철근이 배치되지 않은 부분은 무근콘크리트로 취급하여야 한다.

③ 하중에 의해 확대기초판 상부 표면에 인장력이 유발되는 경우, 인장응력의 영향을 검토해야 하며 필요에 따라 보강하여야 한다.

<img src="../../assets/eee116d132f200fff9033cd55a3be828e253f1efb5f890b8684139547f0e1040.gif" alt="KCSC image">

그림 4.6-13 원형 확대기초판의 직교 철근

(2) 철근의 정착

① 철근의 인장력은 그림 4.6-14같이 경사균열의 영향을 고려한 평형조건을 적용하여 결정해야 한다. <img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image"> 위치의 인장력 <img src="../../assets/24479345f3282699361a83c612635b87fc79a6a7ee5253926bfde9db6f16a30e.gif" alt="KCSC image">는 기초 단부로부터 동일한 거리 <img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image"> 이내의 콘크리트에 정착되어야 한다.

② 정착된 철근의 인장력은 다음과 같다

<img src="../../assets/29b938ac05518bd76daee8f369ae030422cfb29bb20082ed6408bd0f85f16397.gif" alt="KCSC image">                      (4.6-21)

여기서, <img src="../../assets/430433248d8cb997e9f2d3252fa2bfe58efd661148b276bbaf301ffcd00ecf49.gif" alt="KCSC image"> = <img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image">거리 이내 지반반력의 합력

<img src="../../assets/0fec7fddf93b02b656b3a4f3a4b281d836583fd31eabe0d843130f7b0e955ad4.gif" alt="KCSC image"> = 외적 팔길이, 즉 <img src="../../assets/430433248d8cb997e9f2d3252fa2bfe58efd661148b276bbaf301ffcd00ecf49.gif" alt="KCSC image">과 수직력 <img src="../../assets/78de002db3f2cbb1f6b70bc7a328721e2d886950cfafd3f014f2747ff67371de.gif" alt="KCSC image"> 사이의 거리

<img src="../../assets/78de002db3f2cbb1f6b70bc7a328721e2d886950cfafd3f014f2747ff67371de.gif" alt="KCSC image">= A 단면과 B 단면 사이의 총 지반압력에 해당하는 수직력

<img src="../../assets/972a5ea74690a1bcd0b22382fa187bf0623c648ae9f360c8ecff635c004d4acb.gif" alt="KCSC image"> = 내적 팔길이, 즉 수평력 C와 철근 사이의 거리

C = 최대인장력 <img src="../../assets/9cd485b84d5d62b73d4a5b2ad06756f483804ab8f00a7b2fa0266233a9750c09.gif" alt="KCSC image">에 해당하는 압축력

③ 팔길이 <img src="../../assets/0fec7fddf93b02b656b3a4f3a4b281d836583fd31eabe0d843130f7b0e955ad4.gif" alt="KCSC image">와 <img src="../../assets/972a5ea74690a1bcd0b22382fa187bf0623c648ae9f360c8ecff635c004d4acb.gif" alt="KCSC image">는 <img src="../../assets/78de002db3f2cbb1f6b70bc7a328721e2d886950cfafd3f014f2747ff67371de.gif" alt="KCSC image">와 C에 대한 압축영역을 고려하여 결정할 수 있다. 단, 단순계산법으로서 <img src="../../assets/0fec7fddf93b02b656b3a4f3a4b281d836583fd31eabe0d843130f7b0e955ad4.gif" alt="KCSC image">는 <img src="../../assets/590e017e04935676656fd89f775f44a657b412d82997a87b002465f9c3213680.gif" alt="KCSC image">로 가정하여 결정할 수 있고(그림 4.6-14 참조), <img src="../../assets/972a5ea74690a1bcd0b22382fa187bf0623c648ae9f360c8ecff635c004d4acb.gif" alt="KCSC image">는 <img src="../../assets/61fb9f703131adc131e9765054650e6b4fcd15289785135968360c447e3d822b.gif" alt="KCSC image">를 사용하여 결정할 수 있다.

④ 그림 4.6-14의 <img src="../../assets/fbd9cfb3e87c1fb7e696a3be87c29c0c7b277c2be7cf3fdd96718698b01328f7.gif" alt="KCSC image">는 직선 철근에서 정착길이로 이용할 수 있는 길이를 나타낸다. 만약 <img src="../../assets/24479345f3282699361a83c612635b87fc79a6a7ee5253926bfde9db6f16a30e.gif" alt="KCSC image">를 정착하기 위한 정착길이가 충분하지 않은 경우 정착길이를 증가시키기 위해 갈고리철근이나 단부정착장치를 사용할 수 있다.

⑤ 직선 철근의 정착에 대해서는 <img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image">의 최솟값이 가장 큰 영향을 미친다. <img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image">의 최솟값을 근사적으로 결정할 때는 <img src="../../assets/077d4eefa4041168c14a1cf8ab3a896fee0e7eb9e9ef81b88e657511ede3af86.gif" alt="KCSC image">로 가정할 수 있다. 그 외 다른 종류로 정착되는 철근에 대해서는 더 큰 <img src="../../assets/230186f950b5908b6d4112801b06c5323e7ae811359b4fc4ab670fa807fdcca8.gif" alt="KCSC image">값을 사용할 수 있다.

<img src="../../assets/c48ae7c3fae1c8ffc5449ca1ea5dc6b05855e524176b67bb8c61421131b60c58.gif" alt="KCSC image">

그림 4.6-14 경사균열의 영향을 고려한 철근인장력 해석

##### 4.6.10.3 타이보

(1) 기초에 편심하중이 발생하지 않도록 타이보(Tie beams)를 사용할 수 있다. 타이보는 휨모멘트와 전단력에 저항하도록 설계해야 한다.

(2) 다짐기계의 작용이 타이보에 영향을 미칠 수 있는 경우, 타이보는 최소 10kN/m의 하향하중을 고려하여 설계해야 한다.

##### 4.6.10.4 암반 위 기둥의 기초

(1) 극한한계상태의 지반반력이 5MPa 이상인 기초에서 쪼갬력에 저항하기 위한 횡방향 철근이 배치되어야 한다. 이때의 횡방향 철근은 쪼갬력이 작용하는 방향에 대해 높이 h 이상 균일하게 배치하여야 한다.(그림 4.6-15 참조)

(2) 쪼갬력 <img src="../../assets/a6900be7593ff70350e67e5a9eeccf50231b4a2c477df12bfb366dde2d6bf9ea.gif" alt="KCSC image">는 식 4.6-22를 이용하여 계산할 수 있다.(그림 4.6-15 참조)

<img src="../../assets/0df07593c00f6123baa5dcb1328e9500ad6a526056b549eef6c9b4cb99c8d635.gif" alt="KCSC image">                  (4.6-22)

여기서, <img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">는 <img src="../../assets/fed9d0841351ac7a782a07b184046423c59729e7b80ebaa2a5e94fcc68acbba9.gif" alt="KCSC image"> 와<img src="../../assets/86432a17bdb5870d024eaccd60ac96a05859947abf60a3946c2936f2b75ac048.gif" alt="KCSC image"> 중 작은 값

<img src="../../assets/56cd882735c6efcfb167b46f2a0bae66e86ee5c1cb9ff509b8fad2b4eb0fe091.gif" alt="KCSC image">

그림 4.6-15 암반 위 기초의 쪼갬 방지 철근

##### 4.6.10.5 현장 타설 말뚝

(1) 4.6.10.5 규정은 철근콘크리트 현장 타설 말뚝에 적용한다.

(2) 철근 상세는 콘크리트의 타설에 부정적인 영향을 주지 않도록 설계하여야 한다.

(3) 지름이 600mm 이하인 현장 타설 말뚝은 표 4.6-2에 따라 최소 축방향 철근량 이상의 철근을 단면 주변에 배치하여야 한다.

(4) 축방향 철근의 최소 지름은 16mm 이상이어야 한다. 말뚝은 최소한 6개의 축방향 철근이 배치되어야 한다. 철근 사이의 순간격은 200mm 이하이어야 한다.

<table>
<caption>
표 4.6-2 현장 타설 말뚝의 최소 축방향 철근량
</caption>
<tbody>
<tr>
<td>
말뚝의 단면적, <img src="../../assets/12da5eca4c9fd517d877ab944266ee3f3ddc734714ece59c6ef4922bd38db344.gif" alt="KCSC image"></td>
<td>
최소 축방향 철근량, <img src="../../assets/3424ce2928120fa68e434d6114292e055ba85b58bc168a880d893762d889b0a2.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
<img src="../../assets/89bbe99f08495366c6ed2b43e1cddc690e61a2c75cb7ee54709da5872f1a3556.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/191d296f3439512abeeed71963aeafeff34db4e129d6770358b2295c5fa317be.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
<img src="../../assets/8da5cee0e115c76cd53d73d2acfbff87184a7f47db1866dd086088dbed06c784.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/7596ab77d20f5cdbc795405fc34a7c8e0883b1c476e2070f2904da64eaeb5029.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
<img src="../../assets/8e19c2786b897105d9e03511d85d87e11956b56f3b80f59284f721334c282cff.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/ace36a7c74e2be0d4102360e974888362053eb493d0e0cfd7f9fc7a64bbc6164.gif" alt="KCSC image"></td>
</tr>
</tbody>
</table>

#### 4.6.11 응력교란영역

(1) 응력교란영역의 설계는 4.1.5의 스트럿-타이 모델을 적용하고, 철근 상세는 4.5의 규정에 따라야 한다.

(2) 타이에 해당하는 철근은 4.5.5에 따른 정착길이<img src="../../assets/2429a747c211dea987d6661fdcb2f5269f32fa6e72e1ded8391586ace3e6a6a7.gif" alt="KCSC image">로서 완전히 정착되어야 한다.

##### 4.6.11.1 라멘 우각부

(1) 일반

① 압축영역의 콘크리트 설계강도, <img src="../../assets/e679ea3e4cda553a532d50a653ee6d1c8c1ffdc8f4f70cd0eef61d812d2760f6.gif" alt="KCSC image">는 4.1.5.2에 따라 결정해야 한다.

(2) 닫힘모멘트가 작용하는 라멘 우각부

① 기둥과 보의 깊이가 비슷한 경우<img src="../../assets/b6c900ff3f071aadb3c3ae5a948c57fc37ac1b62947c10669df490308cfb4c35.gif" alt="KCSC image">(그림 4.6-16(a) 참조), 또는 보-기둥 접합부내의 전단철근 설계와 정착길이 검토는 수행하지 않아도 된다. 보의 모든 인장철근은 우각부 주위에서 구부려서 배치하여야 한다.

② 그림 4.6-16(b)는 <img src="../../assets/8909601cc749ac958fcef5fe879e2ea75f27cf0b2ab0c6467abaf71a52f49074.gif" alt="KCSC image">인 곳에서 <img src="../../assets/fdabe83eb2bb0ad324eb75c0eab06f0132510d86fafaae6c8940ba482922a2a4.gif" alt="KCSC image">인 경우에 대한 스트럿-타이 모델을 나타낸다.

③ 정착길이 <img src="../../assets/bf2dcae3f2da45f06ece8f12076ad8d4e77ae5f7c76d3b45b2860e06a506acd4.gif" alt="KCSC image">는 <img src="../../assets/71cb215b0308cef72c61c6256e413607566c0ff7538b6eef125aa2c13ebbc704.gif" alt="KCSC image">에 대하여 결정하여야 한다.

④ 면내절점에 수직으로 작용하는 횡방향인장력에 대하여 철근을 배치하여야 한다.

<img src="../../assets/8b34adc7e2a9a940ca05bcb54fae937648611f9e373f86f3dd3a6be2bcd459d9.gif" alt="KCSC image">

그림 4.6-16 닫힘모멘트가 있는 라멘 우각부의 모델과 철근 상세

(3) 열림모멘트가 작용하는 라멘 우각부

① 기둥과 보의 깊이가 비슷한 경우는 그림 4.6-17(a)와 그림 4.6-18(a)에 나타낸 스트럿-타이 모델을 사용할 수 있다. 우각부 철근은 그림 4.6-17(b)와 그림 4.6-18(b)에 나타낸 것과 같이 폐합또는 두 개의 U형 철근을 겹친 형태와 경사 방향 연결 철근의 조합으로 구성하여야 한다.

② 열림모멘트가 크게 작용하는 우각부의 경우 그림 4.6-18에 나타낸 것과 같이 쪼갬을 방지하기 위한 경사철근과 전단철근을 배치하여야 한다.

<img src="../../assets/6254052c1641e73275078d607c3d907aef95d3e6bf785ba3f1a1c88bf9ee0407.gif" alt="KCSC image">

그림 4.6-17 작은 열림모멘트가 작용하는 라멘 우각부(<img src="../../assets/1ff904b33e100af11b0c96b2f37cd89bd077e5ad8d029157f8de64bc35fc4933.gif" alt="KCSC image">)

<img src="../../assets/3ae19b2e4bc61cbb6192a6ca99a8dea3495b52b24809593196432308889fdb10.gif" alt="KCSC image">

그림 4.6-18 큰 열림모멘트가 작용하는 라멘 우각부(<img src="../../assets/4ac7c386bd51ab618b0bf25c356f601be86dae3fb7affacbd0920a01abefbc74.gif" alt="KCSC image">)

##### 4.6.11.2 내민받침(브래킷, 코벨)

(1) 그림 4.6-1과 같이<img src="../../assets/78bf70a834380f8c3192617a6e287ab9283c9188d73e15e9c40289aa6354038e.gif" alt="KCSC image">인 내민받침은 4.1.5에 기술된 스트럿-타이 모델을 적용할 수 있다. 이 경우 스트럿의 경사는 <img src="../../assets/020c21caec035adc155b1211fa380a02a6d3e679e2bdeb5f0e017f9f9ac340fe.gif" alt="KCSC image">로 제한된다.

(2) <img src="../../assets/1df2e8f2ffae8715977495efb7b93f7b5567ca004880cf3ce74c159cc8658d94.gif" alt="KCSC image">인 경우, <img src="../../assets/e9a820cb7b148cb5cc998a7efd37c3a3cefd85bc4d6bd082a33926735c631ddf.gif" alt="KCSC image">인 폐합 수평철근 또는 폐합 경사철근을 주인장철근에 추가하여 배치하여야 한다.(그림 4.6-20(a) 참조)

(3) <img src="../../assets/c39786d4de2e0f26bc9d196dce3a5be26eccabf9afa08d29698a85aeae5da247.gif" alt="KCSC image"> 이고, <img src="../../assets/33b9f79690750a271081e3359893af8514e81080f31cf17fdcc3664b67c3082c.gif" alt="KCSC image">(4.1.2.2 참조)인 경우, <img src="../../assets/6f3b3d5da2ae344a3991a8f354cb289f20cdbdfa4c8119f94a88f87981c83d5e.gif" alt="KCSC image">인 폐합 수직철근을 주인장철근에 추가하여 배치하여야 한다.(그림 4.6-20(b) 참조)

(4) 내민받침에서 주인장철근의 정착을 검증하여야 한다. 수직 부재에서 주철근이 구부러진 경우에 대한 정착길이는 재하판의 단부 안쪽부터 측정한다.

(5) 균열 제어가 특별히 필요한 경우, 열림모멘트에 의한 인장력이 작용하는 부분에 대각선 방향으로 철근을 배치하여야 한다.

<img src="../../assets/8e1415a1274c37129cc806cb286c4a995464f39cf334770a05e68a26251889e8.gif" alt="KCSC image">

그림 4.6-19 내민받침의 스트럿-타이 모델

<img src="../../assets/026757d5be641aad1fe55af642b7f934fdd152360cdf93ee10c6c3820eeeb906.gif" alt="KCSC image">

그림 4.6-20 내민받침의 철근 상세

#### 4.6.12 포스트텐션 정착부

##### 4.6.12.1 일반사항

(1) 정착부는 정착장치에 집중된 프리스트레스 힘이 횡방향으로 분산되어 단면전체에 선형의 응력분포가 되기까지의 부재 영역을 말한다.

(2) 정착부는  1.5.1에서 정의한 응력교란영역으로 프리스트레스를 받는 부재의 강도한계상태에 대하여 설계하여야 한다.

(3) 프리스트레스를 정착장치에 작용하는 집중하중으로 간주하면 그 설계값은 1.4.3.2을 따르고, 3.1.2.1에 따라 콘크리트 기준인장강도를 사용해야 한다.

##### 4.6.12.2 기하조건

(1) 부재나 세그먼트의 단부에 위치하고 있는 정착부의 횡방향 치수는 단면의 높이와 폭으로 한다. 단, 이는 부재 또는 세그먼트의 종방향 길이보다 크지 않아야 한다. 정착부의 긴장재 방향으로 종방향 치수는 정착영역의 횡방향 치수 중 큰 값 이상이어야 하며 그 값의 1.5배를 넘지 않아야 한다.

(2) 중간정착부에서 정착영역은 정착부의 단면 치수 중 큰 값보다 작지 않은 거리만큼 정착력의 반대방향으로 연장되어야 한다.

##### 4.6.12.3 정착부의 검토

(1) 정착부의 강도한계상태의 안전을 검토하기 위하여 스트럿-타이 모델, 탄성해석 모델, 비선형 해석 모델과 그 외의 검증된 방법을 사용할 수 있다.

(2) 정착부의 검토에서는 다음의 힘을 고려한다.

① 지압응력: 정착판 앞의 콘크리트 압축응력

② 파열력: 정착장치 앞부분에 긴장재 축에 횡방향으로 작용하는 인장력

③ 할렬력: 부재의 횡방향 단부에 인접하여 평행하게 작용하는 인장력

④ 종방향 단부 인장력: 부재의 종방향 단부에 인접하여 평행하게 작용하는 인장력

(3) 지압응력의 검토에서 지압면적은 정착판(2 대칭축이라 가정하면)과 같은 중심, 같은 대칭축을 가지는 정착면적에 따르며 다음 식을 만족해야 한다.

<img src="../../assets/024c4f2f7ee862281cb6f18a9573bc92556d4ef99fe8281b20e25746d252c4ac.gif" alt="KCSC image">                     (4.6-23)

여기서, <img src="../../assets/68c79c055ceb07026ee90a261304b641566569959c41da416566a78cff812e01.gif" alt="KCSC image">는 1.5.7.2에 따른 강선에 작용하는 최대 인장력

<img src="../../assets/022d49284afd99e2324f5f477610e0c2082183205bfab7f5a7105d15f9660077.gif" alt="KCSC image"> 는 해당 직사각형 단면의 치수

<img src="../../assets/950b2ae57d3e201ae99b186816c7a6f26a6aee16c1aba404088b79275baead37.gif" alt="KCSC image"> 는 긴장 시의 콘크리트 강도

직사각형 단면에서 정착판과 정착면적은 근사적으로 닮은꼴이 된다. 즉, c/a와 c'/a'는 <img src="../../assets/996a15a71610851ccbcf3d28296e5aaaeeac1a025ae6f791ab3ce8d88a2acda3.gif" alt="KCSC image"> 보다 크지 않다. 여기서 a와 a'는 정착판을 포함하는 최소 직사각형의 치수이다.

같은 단면에서 정착부의 직사각형 면적은 콘크리트 내부에 있어야 하며 겹치지 않아야 한다.

지압면적을 계산하기 위한 응력 분포의 입체 그림은 각 정착부(이 입체 그림은 정착판 바로 아래의 매우 높은 응력을 받는 부분이 일축압축응력상태의 분포 응력으로 변하는 모양을 공간상에 나타낸 것이다.)에 따라 계산하여야 한다. 이 입체의 축은 강선의 축이며 그 바닥은 정착부의 사각형이며, 정착부 이하의 깊이는 1.2 Max(c.c')이다. 각각 다른 정착부의 입체는 겹칠 수 있으나, 콘크리트 내부에 있어야 한다.

(4) (3)에 따른 콘크리트의 지압 파괴를 막기 위해 지압부는 다음의 최소 횡철근 단면적으로 보강해야 한다.

<img src="../../assets/1deda68065dd6027b1f6d00db3210ada9a035b4cfc2a50fc331578c3ff30559d.gif" alt="KCSC image">                   (4.6-24)

여기서, <img src="../../assets/68c79c055ceb07026ee90a261304b641566569959c41da416566a78cff812e01.gif" alt="KCSC image">는 1.5.7.2에 따른 강선에 작용하는 최대 인장력이고 <img src="../../assets/1267fee7aedde30997a0c9a52e747743230ba64fdee6ec56352921d420085c67.gif" alt="KCSC image">는 철근의 기준항복강도이며, <img src="../../assets/e68314e60b074a3147d04b70f05984e6789833cf5ff1cf3cff374e16d686eb60.gif" alt="KCSC image">는 1.2 이상의 값을 갖는다.

(5) 집중하중으로 인한 인장력은 스트럿 타이 모델 또는 다른 적절한 방법(1.5 참조)으로 계산해야 한다. (2)의 인장력을 저항할 수 있게 철근 상세를 결정한다. 이때 철근은 설계강도를 갖는 것으로 한다. 철근응력이 300MPa 이하이면 균열에 대한 검토는 생략할 수 있다.

(6) 근사적으로 프리스트레싱 힘은 정착기구의 끝에서 부터 <img src="../../assets/5c8644e2efde23a4810d98e04576841cfb625c6bcbbaaa41c072bb1e6ada4805.gif" alt="KCSC image">의 각도(그림 4.6-21 참조)로 확산되는 것으로 가정할 수 있다. 여기서 <img src="../../assets/5a41f3c35e55709769cc248aecf151fdcaee881b8287ba7a22df7ecd43a9c756.gif" alt="KCSC image">는 <img src="../../assets/c5f9a43a53e2803b87b9c1d41c281aadeee35d0917c7933cf5816d710bdaa690.gif" alt="KCSC image">으로 가정할 수 있다.

<img src="../../assets/4aecbc97b9adbe941db2cbb99e975e0492fa23a388ce06e128ab9917b789be5c.gif" alt="KCSC image">

그림 4.6-21 프리스트레스의 전달

##### 4.6.12.4 정착부의 상세 설계

(1) 긴장재의 선정과 정착장치의 위치 결정, 철근 보강, 긴장 순서를 포함한 전반적인 설계와 시공에 관련된 상세 사항은 설계 도면으로 작성하여 시공 전에 공사 책임자의 승인을 받아야 한다.

#### 4.6.13 프리텐션 정착부

##### 4.6.13.1 계수파열저항력

(1) 프리텐션 보에 있어서 프리텐션 정착영역의 파열저항력은 프리텐션 단부의 수직철근에 의해 발휘되며 사용한계상태에서 다음과 같이 산정한다.

<img src="../../assets/bd51109aef155ca2549b3ee5258978b75d5bbefb1e97f2228d70fbbaabd3dfa4.gif" alt="KCSC image"><img src="../../assets/fa91646b64ecdb495d3de5146779d10d28ba37e672f095029ad165bac9b459ae.gif" alt="KCSC image">                      (4.6-25)

여기서, <img src="../../assets/e64170d6d36a8789e81b1bdaa1e64f2cc8d25f6a91f7d886e8d2b69c17148069.gif" alt="KCSC image"> = 철근의 설계 항복강도, 140MPa 이하(MPa)

<img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image"> = 보의 단부에서 h/4 이내에 배치되는 횡방향 철근의 총면적(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

h = 프리캐스트 보의 높이(mm)

(2) 저항력은 전달 긴장력의 4% 이상이어야 한다.

(3) 단부 수직철근은 가능한 한 보의 단부에 근접하여 배치하여야 한다.

##### 4.6.13.2 횡구속 철근

(1) 박스형 단면을 제외한 보의 경우, 단부에서 1.5 d 지점까지의 하부플랜지에는 프리스트레싱 강재를횡구속하기 위한 철근을 배치하여야 한다. 횡구속 철근은 D10 이상의 이형철근을 사용하며 간격은 150mm를 초과하지 않아야 하고 스트랜드를 둘러싼 형태여야 한다.

(2) 박스형 단면 보의 경우, 횡철근을 설치하고 스터럽의 단부를 거더의 복부까지 연장시켜 정착하여야 한다.

#### 4.6.14 결속 구조계

##### 4.6.14.1 일반 사항

(1) 극단상황하중조합에 대하여 견디도록 설계되지 않은 구조물은 국부적인 손상 후의 하중경로에 의한 점진적인 붕괴를 방지하기 위해 적절한 결속 구조계(tying system)로 설계해야 한다.

(2) 다음과 같은 결속 구조계를 사용할 수 있다.

① 주변타이(peripheral tie)

② 내부타이(internal tie)

③ 수평기둥 또는 벽체 타이(horizontal column or wall tie)

(3) 신축이음장치에 의해 정정구조물로 구분된 구조물의 각 부분은 독립된 결속구조계로 설계해야 한다.

(4) 타이 설계 시 다음의 조항에 규정된 철근의 강도 특성과 인장력 전달능력을 가지는 것으로 가정할 수 있다.

(5) 기둥, 벽체, 보와 바닥판에 다른 목적을 위해 배치된 철근은 검토하는 하중 경우에 따라 타이의 전체 또는 일부분으로서 간주될 수 있다.

##### 4.6.14.2 타이 설계

(1) 일반

타이는 시공 오차 등을 고려한 구조해석에 의해 요구되는 추가적인 철근으로서가 아니라, 최소량으로 설계해야 한다.

(2) 주변타이

① 각 층과 지붕 위치에는 연단으로부터 1.2m 이내에 적절하게 연속된 주변타이가 배치되어야 한다. 이 타이는 내부타이로 사용된 철근을 포함한다.

② 주변타이는 다음의 인장력에 저항할 수 있어야 한다.

<img src="../../assets/0ec9f9fb549d39b1f927abe4a8362edabe84a8fb080ea7052d1bce05fed1d417.gif" alt="KCSC image">               (4.6-26)

여기서, <img src="../../assets/97f8d58e8081056ebef9daaec21d68665878d5c356413fad1aec3b6eec9b32de.gif" alt="KCSC image">= 타이의 작용인장력
<img src="../../assets/c55976ec2455dcf1be1dc0d92168faa1ec1f8aa49a36c2e8847c9b563f9a8753.gif" alt="KCSC image"> = 외측 경간길이

③ 구조물 내부에 테두리 보가 설치되는 구조물은 완전 정착된 외부 테두리 보의 경우와 동일한 방법으로 주변타이를 배치하여야 한다.

(3) 내부타이

① 내부타이는 근사적으로 직각인 두 방향에서 각 바닥판 위치에 있어야 한다. 내부타이는 타이길이 전체에 적절하게 연속되어야 하며, 기둥 또는 벽체에 대한 수평타이로서 연속되지 않는 한 각 단부에서 주변타이에 정착되어야 한다.

② 전체 또는 부분적으로, 내부타이는 슬래브에 고르게 분포되거나, 보, 벽체 등 적당한 위치에서 모여 있는 것이 일반적이다. 벽체에서 내부타이는 바닥슬래브의 상단 또는 하단으로부터 0.5m 이내에 있어야 한다.

③ 각 방향에서 내부타이는 다음의 인장력 <img src="../../assets/97f8d58e8081056ebef9daaec21d68665878d5c356413fad1aec3b6eec9b32de.gif" alt="KCSC image">에 저항할 수 있어야 한다.

<img src="../../assets/cf50a90eece75a1cc757ede9380a3e942645762bcf6de8f4602ed2876201376c.gif" alt="KCSC image">                     (4.6-27)

④ 타이가 지간방향을 가로질러 분포될 수 없는 경우에는 횡방향 타이는 보의 길이 방향으로 모이게 된다. 이러한 경우 내부 보 길이방향의 최소인장력은 다음과 같다.

<img src="../../assets/a64b5377eb296d16cc350b554963b0ad497888265608a949b14f374ed352d4fb.gif" alt="KCSC image">          (4.6-28)

여기서 <img src="../../assets/cad7247a102e2654902ef1abd5cbb18efd35687966994dde21d59ad9f16dea04.gif" alt="KCSC image">는 보의 측면에 대한 슬래브의 지간길이(m)(그림 4.6-22 참조)

⑤ 내부타이는 힘의 전달을 보장하기 위해 주변타이에 연결되어야 한다.

<img src="../../assets/9fc21b60adfe25f2e346d1db96a4d950bd0391052d75d7638af4c765ab93ccf0.gif" alt="KCSC image">

그림 4.6-22 사고 상황에 대비한 타이

(4) 기둥 또는 벽체에 연결된 수평타이

① 외측 단부기둥과 벽체는 각 층과 지붕 위치에서 구조물에 대해 수평으로 접합되어야 한다.

② 이때의 타이는 구조물 전면에 대해 미터(m) 당 <img src="../../assets/94cef3d5af10fa63861e444d918f35a3d8846b9ce5fba7a78aa7bfdb4a8812c6.gif" alt="KCSC image">의 인장력에 저항 할 수 있어야한다. 기둥에 대해서는 기둥당 <img src="../../assets/18f0c2267591cab920d0a2c20fc7ee23c6a4d30669457de4cf36f84c7fd922f0.gif" alt="KCSC image">을 초과할 필요는 없다.

③ 모서리 기둥은 두 방향으로 접합되어야 한다. 이러한 경우 주변타이로 배근된 철근은 수평타이로 사용될 수 있다.

(5) 수직타이

① 일반적으로 연속수직타이는 기둥/벽체 위의 바닥판에 작용하는 사고설계 상황에서도 하중을 지지할 수 있도록 최저부터 최고 높이 까지 전체에 걸쳐 배치해야 한다. 평형조건과 충분한 변형성능이 검증된 경우 다른 해결방법, 예로서 잔류 벽체 부재의 격벽작용(diaphragm action)에 근거한 방법 또는 바닥판의 막작용(membrane action)에 근거한 방법이 사용될 수 있다.

② 보나 플랫슬래브 등 기초가 아닌 다른 부재에 의해 지지되어 있는 기둥 또는 벽체의 설계에서는 극단하중에 의한 손상을 고려하여야 하며, 하중경로가 적절한 대안으로 제공되어야 한다.

##### 4.6.14.3 타이의 연속성과 정착

(1) 두 수평방향에 대한 타이는 구조물 주위에서 적절하게 연속되고 정착되어야 한다.

(2) 타이는 현장 타설 콘크리트 상단 또는 연결부 내에 전체적으로 배치해야 한다. 타이가 한쪽 면에서 연속되지 않는 곳에서는 편심에 의한 휨작용을 고려해야 한다.

(3) 프리캐스트 부재 사이의 좁은 연결부에서는 일반적으로 타이의 겹침이음을 허용하지 않는다. 이러한 경우에는 기계적 정착을 사용하여야 한다.

#### 4.6.15 건조수축 및 온도 철근

##### 4.6.15.1 일반 사항

(1) 일상의 온도 변화에 노출되는 콘크리트 표면 부분과 매스콘크리트에는 건조수축 및 온도변화에 따른 응력에 대한 철근을 배치하여야 한다. 온도철근과 건조수축 철근을 더한 노출면에서의 총 철근량은 다음 절의 규정량 이상이어야 한다.

##### 4.6.15.2 두께 1200mm 이하인 부재

(1) 건조수축 및 온도변화에 대한 보강은 철근, 용접철선망 또는 프리스트레싱 긴장재를 사용할 수 있다.

철근이나 용접철선망의 각 방향별 단면적 <img src="../../assets/17b6f0ea8bd1421295379e173c3e76ccccea9ad02790569ee70387408276be92.gif" alt="KCSC image">는 다음 값을 만족하여야 한다.

<img src="../../assets/cc838d104bfe737b180adf8a651f2de5c5458ea206e1f55d26e88e51902c7b6b.gif" alt="KCSC image">                     (4.6-29)

여기서, <img src="../../assets/44209bb904c2bbd7a24eb3711bcc102cbb3ae50bf4c71c9da88240763f31bd13.gif" alt="KCSC image"> = 부재의 총 단면적(<img src="../../assets/8d1b083e958472560adbb24801f4d8f6bdf2c779a6b895f2aabea2f8b198e7df.gif" alt="KCSC image">)

<img src="../../assets/e64170d6d36a8789e81b1bdaa1e64f2cc8d25f6a91f7d886e8d2b69c17148069.gif" alt="KCSC image"> = 철근의 설계기준항복강도(MPa)

(2) 철근은 단면의 양면에 균등 배치하여야 한다. 그러나 두께가 150mm 이하인 부재에는 철근을 1열로 배치해도 좋다. 건조수축 및 온도변화에 대한 철근의 간격은 부재두께의 3배 또는 450mm를 초과하지 않아야 한다. 건조수축 및 온도변화에 대한 보강으로 프리스트레싱 긴장재를 사용할 때에는 손실 발생 후의 유효긴장응력을 기준으로 하며, 검토하는 방향의 전체 단면에 0.75MPa 이상의 평균 압축응력이 작용할 수 있도록 하여야 한다. 긴장재의 간격은 1,800mm나 4.5.3.3에 명시된 간격을 초과하지 않아야 한다. 긴장재의 간격이 1,400mm를 초과하는 경우에는 긴장재가 콘크리트에 부착되어야 한다.

(3) 구조물 벽체와 기초에는 부재의 양면에 양방향으로 간격 300mm 이하의 철근을 배치하되 다음 값을 초과하는 건조수축 및 온도 철근량을 사용할 필요는 없다.

<img src="../../assets/b84eac7c01d7b6aa5d74b08617260dff05a9358032c1e0322568fa0830f2a562.gif" alt="KCSC image">                    (4.6-30)

##### 4.6.15.3 두께 1,200mm를 초과하는 부재

(1) 단면의 최소치수가 1200mm를 초과하는 구조용 매스콘크리트는 D19 이상의 철근을 450mm 이하의 간격으로 건조수축 및 온도철근을 배치하여야 하며, 다음 식을 만족하는 철근량을 부재의 양면에 양방향으로 균등배치하여야 한다.

Σ<img src="../../assets/576c3f7a8001d76eba9831a8e9d869c1644ee0eeb2c3f7861d08fff4b2208b82.gif" alt="KCSC image">≥<img src="../../assets/fa91646b64ecdb495d3de5146779d10d28ba37e672f095029ad165bac9b459ae.gif" alt="KCSC image"><img src="../../assets/ee15ebd37d1cbd37457abe2382bafaf61e7c730fe6133138f0f349e3f9659f1e.gif" alt="KCSC image">                  (4.6-31)

여기서, <img src="../../assets/576c3f7a8001d76eba9831a8e9d869c1644ee0eeb2c3f7861d08fff4b2208b82.gif" alt="KCSC image"> = 최소철근 단면적(mm2)

<img src="../../assets/03cdd80706f4bf3dd82e1082bd240b77967533c3abe5f2ea243f53d127b055df.gif" alt="KCSC image">  = 철근 간격(mm)

<img src="../../assets/3c548583370f943375b5f6ae172eb31a309205dfc0ab316ced1b4be7e99ba20d.gif" alt="KCSC image"> = 부재표면에서 가장 근접한 철근 또는 철선의 중심까지의 콘크리트 피복두께(mm)

<img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image"> = 철근 또는 철선의 지름(mm)
  (2<img src="../../assets/3c548583370f943375b5f6ae172eb31a309205dfc0ab316ced1b4be7e99ba20d.gif" alt="KCSC image"> + <img src="../../assets/63ab6bcceba2b654ee616bc8064758b58c40e4be7abed1c7fc326dc8ee135640.gif" alt="KCSC image">)의 값은 75mm를 초과해서는 안 된다.

(2)건조수축 및 온도변화에 대한 보강에 프리스트레싱 긴장재를 사용하는 경우에는 4.6.14.2에 따라야 한다.

### 4.7 구조 형식에 따른 추가 규정

#### 4.7.1 프리캐스트 콘크리트 구조물의 일반사항

##### 4.7.1.1 범위

(1) 이 절은 부분 또는 완전 프리캐스트로 만들어진 구조물에 대한 추가 요구조건을 규정한 것이다.

(2) 프리캐스트 콘크리트 구조물 시공 중의 상황은 다음을 포함한다.

① 거푸집 제거

② 보관장소까지 운반

③ 보관(지점과 하중 조건)

④ 현장에 운반

⑤ 가설

⑥ 시공(조립)

##### 4.7.1.2 설계 원칙

(1) 프리캐스트 콘크리트 요소 구조물의 설계 및 상세에는 다음사항을 특별히 고려하여야 한다.

① 제작 과정

② 임시 또는 영구 받침

③ 요소 간의 연결과 이음

(2) 제작과정에서 발생하는 동적효과를 고려하여야 한다. 정밀한 해석을 하지 않는다면 정적효과에 적절한 계수를 곱함으로써 동적효과를 반영할 수 있다.

##### 4.7.1.3 바닥슬래브의 구속 모멘트

(1) 바닥슬래브의 단부 구속 모멘트는 프리캐스트 요소의 연결부 또는 마감부에 배치된 상부철근으로 저항할 수 있다. 이때, 연결부의 수평 전단력은 4.1.2.5에 따라 검토하여야 한다. 상부 철근의 길이는 4.6.2.2에 따라야 한다.

(2) 단순지지 슬래브의 단부에는 의도하지 않는 구속 모멘트가 발생될 수 있으므로 이에 따른 모서리 철근을 배치하여야 한다.

##### 4.7.1.4 벽체와 바닥슬래브의 연결

(1) 바닥슬래브 위에 설치되는 벽체에는 연직 하중의 편심 또는 집중에 대비하는 철근을 배치하여야 한다.

(2) 연직 하중이 <img src="../../assets/18c48baaf12cc2688aee8d9e0f9d6cba623034deb31c4be83c3b8f2587f1dd32.gif" alt="KCSC image">보다 크지 않은 경우, 바닥슬래브에 위에 설치된 벽체 요소에는 보강 철근을 배치하지 않아도 좋다. 여기서, <img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">는 벽체 두께이다.

(3) 연직 하중이 <img src="../../assets/18c48baaf12cc2688aee8d9e0f9d6cba623034deb31c4be83c3b8f2587f1dd32.gif" alt="KCSC image">보다 크고 <img src="../../assets/226709fa56f888f4b168b08fbadad6b14737a1f512675744690673cc87910a5e.gif" alt="KCSC image">보다 크지 않은 경우, 바닥슬래브 위에 설치된 벽체 요소에는 그림 4.7.1과 같이 지름이 6mm보다 큰 철근을 <img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">와 200mm 중 작은 값보다 크지 않은 간격 <img src="../../assets/03cdd80706f4bf3dd82e1082bd240b77967533c3abe5f2ea243f53d127b055df.gif" alt="KCSC image">로 배치하여야 한다.

(4) 수직 하중이 <img src="../../assets/226709fa56f888f4b168b08fbadad6b14737a1f512675744690673cc87910a5e.gif" alt="KCSC image">보다 큰 경우, 바닥 슬래브에 위에 설치된 벽체 요소에는 벽체단부에 작용하는 수직 하중의 가능한 편심과 집중에 대한 철근을 배치하여야 한다.

(5) 바닥 슬래브에 대하여는 4.7.1.3에 따라 설계하여야 한다.

<img src="../../assets/aa97c91d4db717039bdf3f48b39e2ca7248c22e2696218464023ba89c94f0f42.gif" alt="KCSC image">

그림 4.7-1 2개의 슬래브 연결부 위 벽체의 철근 배치

##### 4.7.1.5 바닥 시스템

(1) 바닥 시스템의 상세는 전체 구조물의 해석 및 설계 시 적용한 가정과 일치되어야 하며, 프리캐스트 제품 규격을 고려하여야 한다.

(2) 인접 요소 사이에서 횡방향 전단력 발생이 예상되는 경우에는 적절한 전단연결재를 배치하여야 한다.

(3) 설계에서 단순 지지상태로 가정한다 하여도 프리캐스트 요소의 가능한 구속 효과를 고려하여야 한다.

(4) 연결부의 전단 전달은 그림 4.7-2와 같이 주로 3가지 방법으로 설계할 수 있다.

(5) 하중의 횡방향 분포는 프리캐스트 요소 사이에서의 가능한 하중 변화를 고려하여 해석 또는 실험에 근거하여 정하여야 한다. 바닥 요소 사이에서의 전단력의 합력은 연결부와 인접부의 요소(예를 들어 바깥쪽 리브와 복부)의 설계에서 고려하여야 한다. 상세한 해석을 하지 않는 경우 등분포하중을 받는 바닥판에서의 횡방향 전단력은 다음과 같이 구할 수 있다.

<img src="../../assets/8204465ead6fbc460e02f2e72f19a7af4e15e139255b2f0ce658926ca2f05351.gif" alt="KCSC image">                         (4.7-1)

여기서, <img src="../../assets/46ac11667a837e895aa17fedaf634a8d3d2788e58eea0ca6475cba1cbd0e62dd.gif" alt="KCSC image">는 계수하중에 의한 전단 응력이고, <img src="../../assets/912eef61e24335d5fb735aaaab51601ce606b1913f1bda127354f6837e87ba2a.gif" alt="KCSC image">는 연결 방향의 길이로서 일반적인 경우 500 mm이다.

<img src="../../assets/d9606db7b2957f0b3745bddffa636d5ea744d4871eac594c548b93676d385e58.gif" alt="KCSC image">

그림 4.7-2 전단력 전달을 위한 연결부의 예

(6) 프리캐스트 바닥판이 브레이싱 요소에 수평하중을 전달하는 다이아프램으로 작용하는 곳에서는 아래 사항을 고려하여야 한다.

① 다이아프램은 브레이싱 요소와 변형적합조건을 만족하도록 실제적인 구조 모델을 구성하여 해석하여야 한다.

② 수평 변형의 영향은 수평 하중을 전달하는 모든 구조 요소에 대하여 고려하여야 한다.

③ 다이아프램은 해석 모델에서 가정한 인장력에 저항할 수 있어야 한다.

④ 개구부와 연결부의 응력집중은 보강철근의 상세에 반영되어야 한다.

(7) 다이아프램에서 연결을 통한 전단 전달을 위한 횡철근은 구조 모델과 일치하게 타이를 형성하여 지점을 따라 집중배치될 수 있다. 이 철근은 마감피복이 있다면 마감에 배치할 수 있다.

(8) 마감이 적어도 40mm 이상인 프리캐스트 요소는 연결부의 전단을 4.1.2.5를 따라 검토한다면 합성부재로 설계할 수 있다. 프리캐스트 요소는 합성작용이 유효하기 전과 후의 모든 시공 과정에서 검토하여야 한다.

(9) 휨과 다른 하중에 대한 횡방향 철근은 모두 마감 안에 둘 수 있다. 예를 들어 두 방향지지를 가정한다면 상세는 구조 모델과 일치하여야 한다.

(10) 독립 바닥슬래브 요소의 복부에는 보와 같이 전단 철근이 배치되어야 한다.

(11) 연결부를 콘크리트로 채우거나 그라우팅한 슬래브 요소 사이의 다이아프램 작용에서 길이 방향의 전단강도 <img src="../../assets/3e62125fb4fe69cca5e70e82ca3d5e72769db6b5d4d16e86fe57a982f60b57d1.gif" alt="KCSC image">는 매우 평탄한 면에서는 0.1MPa로, 보통 평탄하거나 거친 면에서는 0.15MPa로 제한된다. 여기서, 표면 상태에 대한 정의는 4.1.2.5를 참조한다.

##### 4.7.1.6 프리캐스트 요소의 연결부와 받침

(1) 연결부에 사용되는 재료는 다음 조건을 만족하여야 한다.

① 구조 수명 동안 안정적이고 내구성이 확보되어야 한다.

② 화학적, 물리적으로 적합하여야 한다.

③ 불리한 화학적 및 물리적 작용에 대해 보호되어야 한다.

④ 구조물의 내화성에 맞는 내화성능을 가져야 한다.

(2) 받침판은 설계조건에 맞는 강도와 강성을 가져야 한다.

(3) 표 4.4-2의 환경조건 E0와 EC1이외의 경우와 환경에 대해 보호되지 않는다면 도금된 금속 체결장치는 방식 재료여야 한다. 검사가 가능하다면 피복된 재료도 사용할 수 있다.

(4) 용접, 담금질 또는 냉간가공을 하기 전에 재료의 적합성을 검토하여야 한다.

(5) 연결부는 설계조건과 일치하는 하중영향에 대하여 구조적으로 필요한 강도와 강성을 충분히 확보할 수 있어야 한다.

(6) 요소의 단부에서 콘크리트의 쪼갬 또는 박리를 방지하기 위하여 다음 사항을 고려하여야 한다.

① 요소 사이의 상대적인 이동

② 허용오차

③ 조립 요구조건

④ 가설의 용이함

⑤ 점검의 용이함

(7) 연결부의 강도와 강성은 해석 또는 실험에 바탕을 두어야 하며, 불완전성을 고려하여야 한다. 실험에 근거한 설계에서는 시험조건에서 불리한 변동을 고려하여야 한다.

(8) 압축력을 전달하는 연결은 다음 조건을 만족하여야 한다.

① 압축 연결에서 전단력은 압축력의 10%이하이면 무시할 수 있다.

② 모르타르, 콘크리트 또는 폴리머와 같은 부착 재료를 사용하는 연결부에서는 재료가 굳는 동안 콘크리트 표면 사이의 상대 변위는 방지되어야 한다.

③ 부착 재료를 사용하지 않는 연결(건식연결)은 적합한 작업숙련도가 확보될 때만 사용하여야 한다. 평면 사이의 평균 지압응력은 <img src="../../assets/0ea1471255a9494f10ee9e9986f21169f7d3d60f18c1e0c033d42169fef38272.gif" alt="KCSC image">를 넘지 않아야 한다. 오목한 면을 포함하는 곡선의 건식이음에서는 기하조건을 고려하여 설계하여야 한다.

④ 인접 요소의 횡방향 인장응력을 고려하여야 한다. 이는 그림 4.7-3(a)와 같이 집중 압축력에 의한 것일 수도 있고, 그림 4.7-3(b)와 같이 무른 접착층의 팽창에 의한 것일 수도 있다. (a)의 경우에 철근은 4.1.5에 따라 산정하고 배치한다. (b)의 경우에는 인접 요소의 표면에 가깝게 배치한다.

⑤ 정밀한 모델이 없다면, (b)의 경우에 철근은 식 (4.7-2)에 따라 계산할 수 있다.

<img src="../../assets/77b654e0faad3e53554c8bb32087c1b27cb29fbf6e2e5b01dc055414b2a55458.gif" alt="KCSC image">                    (4.7-2)

여기서, <img src="../../assets/5dcf6e4e4c68c805da921c6f1f40e0809697721e3f990e594d641683af052fa7.gif" alt="KCSC image">= 각 표면에서 철근 면적
<img src="../../assets/a4a98d1306d8c9d2018ae6affe3b9715ab6c3a533b39f45ce9a6f3a68017c7c5.gif" alt="KCSC image"> = 연결층의 두께
<img src="../../assets/c509115030017d5c307dbbabfe838bf11a2fc04424539cea07d85190af07321b.gif" alt="KCSC image">= 철근방향의 접착층의 치수
<img src="../../assets/78de002db3f2cbb1f6b70bc7a328721e2d886950cfafd3f014f2747ff67371de.gif" alt="KCSC image">= 연결부의 계수압축력

⑥ 압축 연결부의 최대강도는 4.1.6 또는 실험에 의해 결정할 수 있다.

<img src="../../assets/e3cc963efaead5c3d8aaa31cb6b808dea6762c3b259fd137c9be057139ce7fca.gif" alt="KCSC image">

그림 4.7-3 압축연결부의 횡방향 인장 응력

(9) 전단력을 전달하는 연결부에서 두 콘크리트(예를 들어 프리캐스트 콘크리트와 현장타설 콘크리트) 사이의 계면에서의 전단력의 전달에 대해서는 4.1.2.5에 따른다.

(10) 휨 또는 인장력을 전달하는 연결부는 다음 조건을 만족하여야 한다.

① 철근은 연결부를 지나 연속하여 배치되고 인접 요소에 정착하여야 한다.

② 아래 방법을 사용하여 연결할 수 있다.

가. 철근의 겹침이음

나. 루프 철근의 겹침

다. 철근 또는 강판의 용접

라. 프리스트레싱

마. 기계적 장치(나사식 또는 채움식 슬리브 이음)

(11) 내민코 이음은 4.1.5의 스트럿 타이 모델을 이용하여 설계할 수 있다. 이 때 적용 가능한 두 가지 모델을 그림 4.7-4에 나타내었다. 이 두 모델을 조합해서 다른 모델을 구성해도 된다.

<img src="../../assets/990921046cf6c8b6ec6e84232d3ad8fcde109cba0d6743f08e905b3f09cf3a2d.png" alt="KCSC image">

그림 4.7-4 내민코 이음부 철근 상세의 개략 모델

(12) 받침에서 철근 정착을 지지하거나 지지되는 부재의 철근은 각각의 절점에 허용값 이내에서 정착을 확보할 수 있게 그림 4.7-5와 같이 배치하여야 한다. 여기서, 유효 지압길이 <img src="../../assets/79535c88d308d90a4fd7f42c12f84023520bd685bd2407ec61abed64f9ba1bd6.gif" alt="KCSC image">은 다음 식으로 정해지는 요소 단부에서 떨어진 거리 <img src="../../assets/6045eb8fd57cd192f0e3ab12af3eae7bc89788511b85e689d4dd59c8a7229de0.gif" alt="KCSC image">에 따라 결정하여야 한다.

① 수평루프 또는 다른 방법으로 단부 정착된 철근

<img src="../../assets/03b2adab9aaa184ac864219fcb6d2ae72a1c4e3fb9664d9c4fe0f23e44afd353.gif" alt="KCSC image">                         (4.7-3)

② 수직으로 굽힌 철근

<img src="../../assets/d66b281908db83af6af879e2d6fbc08d4ad9cdd83c04484f421d39c8cf7bc9fe.gif" alt="KCSC image">                       (4.7-4)

여기서, <img src="../../assets/c384fcb82a19e94ee39a53274a45ae080798c200eb046ccc9b8891f043815ade.gif" alt="KCSC image">는 콘크리트 피복 두께이며, <img src="../../assets/4bb3185cae21647e25bf27167bca0d34eb5cb7f36028d990741256a8c0598784.gif" alt="KCSC image">는 허용오차로서 정의는 그림 4.7-5 및 그림 4.7-6을 참조한다.

<img src="../../assets/93fe1098f0c64c99f5d5f71da1812ab849a9a4f41657d4ac1cf6213878451c06.gif" alt="KCSC image">

그림 4.7-5 받침부의 철근 상세 예

##### 4.7.1.7 프리캐스트 요소의 받침부 지압판

(1) 받침지압판은 응력제한, 인접부재 보강 및 이동 또는 구속할 수 있는 장치 등에 의해 적절한 기능을 확보하여야 한다.

(2) 이동과 회전을 허용하지 않는 고정받침지압판인 경우에는 크리프, 건조수축, 온도, 정렬오류 등에 의해 유발된 영향을 인접 부재설계에서 고려하여야 한다.

(3) (2)의 영향때문에 지지하거나 지지되는 부재의 횡방향 철근이나 두 부재를 함께 연결하는 연속 철근이 필요하게 된다. 이들은 해당 부재의 주철근의 설계에서도 또한 영향을 미칠 수 있다.

(4) 지압판은 제작과 가설 시의 오차를 고려하여 정확한 위치를 확보할 수 있게 설계되고 상세가 이루어져야 한다.

(5) 프리스트레싱 강재 정착부와 프리스트레싱을 위하여 설치한 오목한 부분의 영향을 고려하여야 한다.

(6) 그림 4.7-6에 보는 바와 같은 단순 받침부의 공칭길이는 다음과 같이 계산할 수 있다.

<img src="../../assets/389ba9bc4a619fd1a857f51d280c16226898e37acc3fa12dbe3fa88bcc656bb4.gif" alt="KCSC image">               (4.7-5)

여기서, <img src="../../assets/79535c88d308d90a4fd7f42c12f84023520bd685bd2407ec61abed64f9ba1bd6.gif" alt="KCSC image"> = 지압응력을 고려한 순 지압판 길이, <img src="../../assets/0a2db5daf52d95c28cf82bf71bbfeab12a9348ec4b88b42134e35d578c06d3d3.gif" alt="KCSC image">,

  이 값은 표 4.7-1의 최솟값보다 작지 않아야 한다.

<img src="../../assets/5f9f63b05731009b4d641fe25a668b74e913169adc9275bc114d3244feda384d.gif" alt="KCSC image"> = 받침점 반력

<img src="../../assets/e4a7b6f340efd03d4ebeed28d8a45581c76647de48019e2c95b2006da6a35295.gif" alt="KCSC image"> = 받침부의 순 폭

<img src="../../assets/f9cf33015079e05ae54b6c5e5250164b9aaa8df3af3c1e9f58fb165d00a1e26e.gif" alt="KCSC image"> = 설계지압강도

<img src="../../assets/a5c88d2408bce1d946de20d6c1a318512ddf191fbba2b2be9a801ad439d8267f.gif" alt="KCSC image"> = 지지하는 부재의 바깥쪽 끝에서 받침부 외측까지의 거리(그림 4.7-6과 표 4.7-2 참조)

<img src="../../assets/ba71b697604e77f6eb0f9211eba2f92e6894c23d0371e304dd984fb9a9dfbbb1.gif" alt="KCSC image"> = 지지되는 부재의 바깥쪽 끝에서 받침부 외측까지의 거리

<img src="../../assets/ad9dc3bb0678d6cb1f2b66ca243d8d5e5478e069d8c7118bb6a1b37c696163a6.gif" alt="KCSC image"> = 지지하는 부재사이의 간격에 대한 오차의 허용값

<img src="../../assets/2d083de060452ad1fd00649c4813295b745679a721a09b3b833eea7391f4b17a.gif" alt="KCSC image"> = 지지되는 부재의 길이에 대한 오차 허용값

<img src="../../assets/943df93f7245ad5aea04aabc03750962e27730b63e05edf6aafab07bf4c6a82d.gif" alt="KCSC image"> = <img src="../../assets/e31bb38637d1ddbbdeb55d4b34bf7ed16c05ade9b986e51c4bd095810cb02c9e.gif" alt="KCSC image"> 여기서 <img src="../../assets/cb8d7451eec1e3ac331c9fa6ff69c8124444d0e7fa149e68c77107bf31141d99.gif" alt="KCSC image">은 부재 길이

특별히 정한 다른 규정이 없다면 다음 값들을 지압강도로 쓴다.

<img src="../../assets/f9cf33015079e05ae54b6c5e5250164b9aaa8df3af3c1e9f58fb165d00a1e26e.gif" alt="KCSC image"> = <img src="../../assets/0fcaab04151607f365a924c68d608beee68d7636b8b5f689b2038c81e994c54e.gif" alt="KCSC image"> : 건식 연결                   (4.7-6)

<img src="../../assets/f9cf33015079e05ae54b6c5e5250164b9aaa8df3af3c1e9f58fb165d00a1e26e.gif" alt="KCSC image"> = <img src="../../assets/31e0942fce4f875be1512ddfc39eee6f371d11f921da91c4799c67aee99bc54b.gif" alt="KCSC image"> : 그 외의 모든 경우            (4.7-7)

여기서, <img src="../../assets/9f6555dc0fb32c46f21bb42882abe8005e4b5d7aabcc4bc539e54d2ac01b2834.gif" alt="KCSC image"> = 지지하거나 지지되는 부재의 가장 낮은 설계강도

<img src="../../assets/840194b5b130825de31e8fa65c73a2311d3f84238b064b2fd28e4293151e5704.gif" alt="KCSC image">= 접착 재료의 설계강도

(7) 만약 모르타르, 네오프렌 또는 유사한 종류의 연결재로 지압력을 균등하게 하는 조치가 취해졌다면 설계 받침 <img src="../../assets/e4a7b6f340efd03d4ebeed28d8a45581c76647de48019e2c95b2006da6a35295.gif" alt="KCSC image">은 받침의 실제폭으로 할 수 있다. 위와 같은 조치를 하지 않고 또한 정밀한 해석을 하지 않는다면 <img src="../../assets/e4a7b6f340efd03d4ebeed28d8a45581c76647de48019e2c95b2006da6a35295.gif" alt="KCSC image">은 600mm 이하로 취하여야 한다.

<img src="../../assets/70416c626c9d9ac3b6a6ce7bd95904919da157fa4024fbfa94c1c341c0ed95d7.gif" alt="KCSC image">

그림 4.7-6 받침의 예

<table>
<caption>
표 4.7-1 <img src="../../assets/b772948795784140e4d2d73932660b522ddc708943917349d190f116e993931c.gif" alt="KCSC image">의 최솟값 (단위: mm)
</caption>
<tbody>
<tr>
<td>
상대 지압응력 <img src="../../assets/9f177be1678d899b52313907c00656d11ab7767752bd93d1c77b2289f92ea33b.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/ef5b4e78f00685e2e65b48e7e753cc666738d298ecdf196287129b1cd20c7a02.gif" alt="KCSC image"></td>
<td>
0.15~0.4</td>
<td>
<img src="../../assets/613a9c1c7b406ad701f5398a6b1ee70264e4abb7e49460906187ba4cad09d72c.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
선지지 (바닥 지붕)</td>
<td>
25</td>
<td>
30</td>
<td>
40</td>
</tr>
<tr>
<td>
리브 바닥과 도리</td>
<td>
55</td>
<td>
70</td>
<td>
80</td>
</tr>
<tr>
<td>
집중 지점 (보)</td>
<td>
90</td>
<td>
110</td>
<td>
140</td>
</tr>
</tbody>
</table>

<table>
<caption>
표 4.7-2 지지하는 부재의 바깥쪽 끝으로부터 가정한 길이 <img src="../../assets/cffdbb665539438c09fbff27787926076005e92c9f38d6fe54ab6293a9337c52.gif" alt="KCSC image"> (단위: mm)
</caption>
<tbody>
<tr>
<td>
지점 재료와 종류</td>
<td>
<img src="../../assets/9f177be1678d899b52313907c00656d11ab7767752bd93d1c77b2289f92ea33b.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/ef5b4e78f00685e2e65b48e7e753cc666738d298ecdf196287129b1cd20c7a02.gif" alt="KCSC image"></td>
<td>
0.15~0.4</td>
<td>
<img src="../../assets/613a9c1c7b406ad701f5398a6b1ee70264e4abb7e49460906187ba4cad09d72c.gif" alt="KCSC image"></td>
</tr>
<tr>
<td rowspan="2">
강재</td>
<td>
선지지</td>
<td>
0</td>
<td>
0</td>
<td>
10</td>
</tr>
<tr>
<td>
집중 지지</td>
<td>
5</td>
<td>
10</td>
<td>
15</td>
</tr>
<tr>
<td rowspan="2">
철근 및
콘크리트(강도<img src="../../assets/29773b604b6ef41f70c399043c61d31be91a75d2ab193b4e74fef747509f8ec3.gif" alt="KCSC image">) </td>
<td>
선지지</td>
<td>
5</td>
<td>
10</td>
<td>
15</td>
</tr>
<tr>
<td>
집중 지지</td>
<td>
10</td>
<td>
15</td>
<td>
25</td>
</tr>
<tr>
<td rowspan="2">
무근 콘크리트,
철근 및
콘크리트(강도<img src="../../assets/b7e3e1b32d504de17a5ee5068e20f333b83178ddfec46ac8eaf0cc64e0f86037.gif" alt="KCSC image">)</td>
<td>
선지지</td>
<td>
10</td>
<td>
15</td>
<td>
25</td>
</tr>
<tr>
<td>
집중 지지</td>
<td>
20</td>
<td>
25</td>
<td>
35</td>
</tr>
<tr>
<td rowspan="2">
벽돌쌓기 구조</td>
<td>
선지지</td>
<td>
10</td>
<td>
15</td>
<td>
(-)</td>
</tr>
<tr>
<td>
집중 지지</td>
<td>
20</td>
<td>
25</td>
<td>
(-)</td>
</tr>
<tr>
<td colspan="5">
※ (-)의 경우는 콘크리트 지지석을 사용한 경우</td>
</tr>
</tbody>
</table>

<table>
<caption>
표 4.7-3 지지되는 부재의 바깥쪽 끝으로부터 가정한 길이 <img src="../../assets/0c1c5297460ad8fbe4cc8e82c42799b0a1da2becfcdfffac8a5fd3a4d79205d9.gif" alt="KCSC image">(단위: mm)
</caption>
<tbody>
<tr>
<td rowspan="2">
철근의 배근 상세</td>
<td colspan="2">
지점</td>
</tr>
<tr>
<td>
선지지</td>
<td>
집중 지지</td>
</tr>
<tr>
<td>
지점을 넘어 연속 철근 배근(구속되어나 안된 경우)</td>
<td>
0</td>
<td>
0</td>
</tr>
<tr>
<td>
수평 직선철근을 부재 끝 근처까지 배근</td>
<td>
5</td>
<td>
15, 단부 피복두께보다 작아서는 안된다.</td>
</tr>
<tr>
<td>
강선 또는 철근이 부재 끝에 노출된 경우</td>
<td>
5</td>
<td>
15</td>
</tr>
<tr>
<td>
수직 루프 철근 배근</td>
<td>
15</td>
<td>
단부 피복두께 + 굽힘철근의 내부 반경</td>
</tr>
</tbody>
</table>

<table>
<caption>
표 4.7-4 받침면 사이 순간격의 오차에 대한 허용값 <img src="../../assets/4bb3185cae21647e25bf27167bca0d34eb5cb7f36028d990741256a8c0598784.gif" alt="KCSC image">
</caption>
<tbody>
<tr>
<td>
지지 재료</td>
<td>
<img src="../../assets/95157e13edfc7d2b2b143011b367c4826b51c6c5ed423c65b659e1e7e5c8ae47.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
강재 또는 프리캐스트 콘크리트</td>
<td>
<img src="../../assets/9b46d3ed468c65fc720d8c9d0b753d610f717d7d96f0b9d90444c942912059e8.gif" alt="KCSC image"></td>
</tr>
<tr>
<td>
벽돌쌓기 부재 또는 현장타설 콘크리트</td>
<td>
<img src="../../assets/e8ee4779de5a8e4cb1cbe53cdb32f53df2e814c2410c40148159571798f0efb0.gif" alt="KCSC image"></td>
</tr>
<tr>
<td colspan="2">
여기서, <img src="../../assets/7143c71b94ea4a16e3385cf596ff859cae36e50a19bbe570c065df06c191af22.gif" alt="KCSC image">은 지간 길이</td>
</tr>
</tbody>
</table>

(8) 파괴 시 다른 하중경로가 없는 독립 부재의 지압판은 다음사항을 추가로 만족시켜야 한다.

① 공칭길이는 비 독립 부재에 비하여 20mm 더 크게 하여야 한다.

② 받침부에서 지압판의 이동을 허용한다면, 순지압 길이는 가능한 이동거리를 확보하기 위하여 증가시켜야 한다.

③ 부재가 지압판 높이와 다른 높이에 연결되었다면, 순지압 길이 <img src="../../assets/79535c88d308d90a4fd7f42c12f84023520bd685bd2407ec61abed64f9ba1bd6.gif" alt="KCSC image">은 연결재 주위로의 회전 가능성을 고려하여 증가시켜야 한다.

##### 4.7.1.8 포켓기초

(1) 콘크리트 포켓기초는 기둥의 수직력, 휨모멘트와 수평 전단력을 지반에 전달할 수 있어야 한다. 포켓은 기둥 아래와 주위에 콘크리트를 제대로 채울 수 있게 충분히 커야 한다.

(2) 표면에 요철을 갖는 포켓

① 요철 또는 전단키가 있는 포켓은 기둥과 일체로 작용하는 것으로 간주할 수 있다.

② 휨모멘트 전달에 의해 수직 인장력이 발생하는 곳에서는 겹침이음된 철근의 분리를 고려한다면, 기둥과 기초의 겹침철근에 대해 세심한 상세가 필요하다. 4.5.5.3에 의한 겹침이음 길이는 적어도 기둥과 기초의 철근 사이의 수평 간격만큼 증가시켜야 한다(그림 4.7-7(a) 참조). 겹침이음에 대해 적절한 수평 철근을 배치하여야 한다.

③ 기둥과 기초 사이의 전단력의 전달이 충분하다면 뚫림전단 설계는 4.1.4에 따라 그림 4.7-7(a)와 같이 일체로 된 기둥/기초에서와 같이 하여야 한다. 그렇지 않으면 뚫림전단은 요철면이 없는 포켓에서와 같이 검토한다.

(3) 요철면이 없는 포켓

① 기둥에서 기초로 힘과 모멘트의 전달은 그림 4.7-7(b)에서와 같이 채움 콘크리트와 이에 따른 마찰력을 통한 압축력 <img src="../../assets/8934838603c7030861c95f8c3dcda2c9541c6ba0ad1e29ad4b01b2167d220f20.gif" alt="KCSC image">, <img src="../../assets/b749b1183942b1b1ea26693ab5c79951f7137fedf15edbfb099b360b39a35795.gif" alt="KCSC image">, <img src="../../assets/f7693be596bbde6107bab1edee66ec18cdd34d2fa222cd4c525e8f1625413a66.gif" alt="KCSC image">로 이루어진다고 가정해도 좋다. 이 모델에서 <img src="../../assets/8fe6b6dd2642a4b5aad72eabf5e6b297d89eb56dd9ce3922e20c30c469c98f04.gif" alt="KCSC image">이어야 한다.

② 마찰계수 <img src="../../assets/216511abe821a4fc55062a09f580a22eca62a016233ae738542e405ef60f61ff.gif" alt="KCSC image">는 0.3보다 크게 취해서는 안 된다.

③ 다음에 대해 특별히 고려하여야 한다.

가. 포켓 벽 상부에서 <img src="../../assets/8934838603c7030861c95f8c3dcda2c9541c6ba0ad1e29ad4b01b2167d220f20.gif" alt="KCSC image">에 대한 배근 상세

나. 측벽을 따라 기초에 <img src="../../assets/8934838603c7030861c95f8c3dcda2c9541c6ba0ad1e29ad4b01b2167d220f20.gif" alt="KCSC image">의 전달

다. 기둥과 포켓 벽에서의 주철근의 정착

라. 포켓 내에서의 기둥의 전단 저항력

마. 기둥에 작용하는 힘에 의한 기초 슬래브의 뚫림 강도. 그 계산은 프리캐스트 요소 아래에 현장타설 콘크리트가 있는 경우를 고려하여야 한다.

<img src="../../assets/6b17e40131fc1b280bb550f2fd3d37a0f17cc0c99e219dcd7fc82ec698652389.gif" alt="KCSC image">

그림 4.7-7 포켓기초

##### 4.7.1.9 결속 구조계

벽체와 바닥 다이아프램처럼 자체 평면 내에 힘을 받는 판요소는 주변 또는 내부 결속재로 구조를 연결하여 붕괴 시 순차적 파괴를 방지할 수 있어야 한다.

#### 4.7.2 거더 교량

##### 4.7.2.1 일반 사항

4.7.2는 현장타설 또는 프리캐스트 공법으로 제작되는 사각형, I형, T형과 π형 단면 형상으로서 닫힌 단면이나 열린 단면형으로 된 보 또는 거더형 상부구조에 적용하여야 한다.

##### 4.7.2.2 프리캐스트 거더 교량

(1) 프리캐스트 콘크리트 거더의 설계는 거푸집 제거, 저장, 운반 및 가설을 포함하는 초기 제작 단계부터 상부 구조체의 완성 단계까지의 모든 하중, 구속 및 불안정 조건을 검토하여야 한다. 운반과 가설은 시공자의 책임하에 수행하여야 한다.

(2) 프리캐스트 콘크리트 거더의 구성 요소 두께는 아래에 규정된 값보다 작아서는 안 된다.

① 상부플랜지: 50mm

② 복부, 포스트텐션이 아닌 경우: 125mm

③ 복부, 포스트텐션인 경우: 165mm

④ 하부플랜지: 125mm

(3) 현장이 아닌 다른 장소에서 제작된 프리캐스트 부재의 최대 치수와 중량은 지역별 수송제한 규정을 따라야 한다.

(4) 만일 인양장치를 위한 정착구가 설치된 부재의 표면이 완성 후에 보행자의 시야나 부식 물질에 노출될 것으로 예상되는 경우, 인양장치의 매설 위치, 제거 깊이와 그 빈 공간을 메우는 방법을 시공 계약 도서에 명시하여야 한다.

(5) 철근, 연결부, 받침판, 다이아프램에 대한 매입물이나 정착구, 콘크리트 피복두께, 개구부, 그리고 제작과 설치 허용값의 모든 상세가 시공 계약 도서에 명시되어야 한다. 시공계약자가 책임져야 할 프리스트레스용 자재의 선정이나 공사 방법에 대해서는 공사용 상세도를 작성하고 승인을 받아야 한다.

(6) 지연 양생 콘크리트에 있어서는 90일 압축강도가 90일이 지난 후에 일어나는 모든 응력조합에 대하여 사용되어도 좋다. 보통 콘크리트에 대해 지연 양생 콘크리트의 90일 강도는 28일 강도에 1.15를 곱한 값과 같다고 추정하여 사용할 수 있다.

##### 4.7.2.3 현장타설 거더 교량

(1) 현장타설로 시공되는 박스형 거더 및 T형 거더에서 바닥판으로 이용하는 상부플랜지의 두께는 횡방향 프리스트레싱을 위한 정착과 피복두께에 필요한 두께보다 커야 하며, 동시에 복부 또는 복부 헌치 사이의 간격으로 정의되는 인접 거더 사이의 순간격의 1/20보다 작지 않아야 한다.

(2) 현장타설 거더의 하부플랜지 두께는 140mm보다 커야 하며, 또한 철근콘크리트 거더 사이 순간격의 1/16, 또는 프리스트레스트 거더 사이 순간격의 1/30보다 작지 않아야 한다.

(3) 현장타설 거더의 복부 두께는 전단, 비틀림, 콘크리트 타설과 피복두께에 대한 요구 조건을 만족하도록 결정하여야 한다.

(4) 현장타설 T형 거더 및 박스형 거더에서 바닥판의 철근은 4.5에 규정된 설계 방법으로 결정하여도 좋다.

(5) 거더 상부플랜지 면적의 0.5%에 해당하는 철근량을 단층 혹은 겹으로 균등하게 거더 지간에 평행하게 하부 슬래브에 배치하여야 한다. 이 철근의 간격은 450mm 이하이어야 한다.

#### 4.7.3 세그멘탈 공법 교량

##### 4.7.3.1 일반 사항

(1) 여기에 명시한 규정들은 세그멘탈 공법으로 시공되는 콘크리트 교량 상부구조에 대한 일반 규정들을 보완하기 위한 것이다. 따라서 이 절의 규정들은 보통콘크리트로 만든 세그멘탈 공법에만 적용하여야 한다.

(2) 설계시 가정된 시공 방법은 시공 계약 도서에 명시되어야 하며, 또한 구조체나 요소 부재가 자중 및 후속 작용 하중을 지지할 수 있게 되기까지 필요한 임시 지지 구조도 시공 계약 도서에 명시되어야 한다.

##### 4.7.3.2 세그멘탈 공법 교량의 해석

(1) 세그멘탈 공법으로 시공되는 교량의 해석은 KDS 24 10 11(4) 및  KDS 24 10 11(4.1)의 규정과 여기에 명시된 규정을 따라야 한다.

(2) 시공 단계별 해석은 4.7.3.3의 규정에 따른 시공하중 조합, 응력 및 안정성을 검토하여야 한다.

(3) 완성 구조계 해석에서는 내부 변형, 지점 조건 및 시공 과정에서 발생하는 구속 조건의 변화에 의한 간접하중 효과를 검토하여야 한다.

(4) 비부착 포스트텐션 긴장재에 의해서 연결되는 세그먼트 거더의 이음부는 동시에 발생하는 축력, 모멘트 및 전단력에 대해서 검토되어야 한다.

##### 4.7.3.3 세그멘탈 공법 교량의 설계

(1) KDS 24 12 21(4)에서 정의된 하중 외에 아래 (2), (3) 및 (4)에서 규정한 시공하중을 고려하여야 한다.

(2) 부재 단면 치수 및 철근량과 프리스트레스 크기를 결정하기 위해 사용하는 시공하중과 조건은 허용하는 최댓값을 시공 계약 도서에 명시하여야 하며, 다음과 같은 시공하중을 고려하여야 한다.

<img src="../../assets/7a49c8a735f6a73e2d7b8e2c24787006269dc4249a56c9a8a0cc3404a55a775f.gif" alt="KCSC image">   : 지지되는 구조물의 중량

<img src="../../assets/9dbcc1d694e64188ef5339ae4f811005346b6256f0d923fe6426325ee6e158c7.gif" alt="KCSC image"> : 불균형 하중 : 균형캔틸레버공법에서만 발생하는 하중차이로 한쪽 캔틸레버에 작용하는 고정하중의 2 %를 취한다.

<img src="../../assets/87c7cbb76caf52ff59b596d400e134f53d0b02fdfeb3b0aaf7d4ed7c0c324e68.gif" alt="KCSC image">   : 부가 고정하중으로 시공중에는 일반적으로 없는 경우가 많다.

<img src="../../assets/298f01274fbccf4b091afedd21d9bc97b68d6ac401e789cce9de36930c3ecd8f.gif" alt="KCSC image">  : 시공중 분포 활하중 : 주요 특수가설장비와는 별도로 플랜트, 기계류 등 잡동사니에 의한 것으로 바닥 면적당 480<img src="../../assets/1e70f4fd652b6bbb6437b14ad97b4f0b92b413745725216f786e6d53b99139bf.gif" alt="KCSC image">를 취한다. 캔틸레버공법에서 이 하중은 한 쪽에는 480<img src="../../assets/1e70f4fd652b6bbb6437b14ad97b4f0b92b413745725216f786e6d53b99139bf.gif" alt="KCSC image">, 반대편은 240<img src="../../assets/1e70f4fd652b6bbb6437b14ad97b4f0b92b413745725216f786e6d53b99139bf.gif" alt="KCSC image">을 적용한다.

<img src="../../assets/b8d16e8905c9c3e8819b8cb45e980b6ebbd64318dd324122467b5bd683b801b6.gif" alt="KCSC image">   : 특수 가설장비 : 이동식 거푸집, 이동식 가설 거더와 윈치, 트러스나 유사한 주요 보조시설, 세그먼트 운반트럭 등의 특수 장비하중과 세그먼트 인양 시 가설장비에 의한 최대하중

<img src="../../assets/422938abb4d1dc210c2e759ec5a69b2545a65bdfd4bba7c03a1e2eb5164d0663.gif" alt="KCSC image">    : 가설장비에 의한 동적하중영향 : 사용할 기계형식에 따라 결정

<img src="../../assets/af023ef8a33277465ff7b36ed2948127bf1e2649d71ab84459595f970d2c6c55.gif" alt="KCSC image">  : 종방향 가설장비 하중영향 : 가설장비에 의한 종방향 하중

<img src="../../assets/8f6b3384e8ba8382c6aae25bb7bb84221493a0a024eca15f2571b1e248c76f2f.gif" alt="KCSC image">     : 세그먼트의 불균형 하중 : 균형을 이루지 못하는 세그먼트 또는 다른 적용 가능한 비정상적 조건에 의한 영향. 원칙적으로 균형캔틸레버공법에 적용되나, 일반 가설 방법이 갖고 있는 주 특징은 아니지만 비정상적 인양 순서가 이용될 경우까지 포함하여 확대되어도 좋다.

<img src="../../assets/50e59960d02f9d2e580389dcdd50fed2ae484679dc40a0fd022141e7bb67b21e.gif" alt="KCSC image">   : KDS 24 12 21(4)의 규정에 따른 구조물에 작용하는 수평 풍하중

<img src="../../assets/e4649df112331268fa488ddb31dad741bf8fad6cd5e9ac8053b66b7a3a1b77a2.gif" alt="KCSC image">   : 장비에 작용하는 수평 풍하중으로 노출면에 <img src="../../assets/bc27af27e0c3b8afb1cc044ac4b3637e962c77a38d69efb9f61b898f8e47f084.gif" alt="KCSC image">MPa을 적용

<img src="../../assets/4d67f07d4ff45e8fe4f8426459653fa2d94966251366c1e1c895327e309aa385.gif" alt="KCSC image"> : 캔틸레버에 작용하는 상향 풍하중 : 균형캔틸레버공법을 적용하는 경우 현장조건 혹은 구조물 형상에 대한 별도의 해석이 없는 한 바닥판 면적 당 240 N/m2을 한 쪽에만 적용

<img src="../../assets/73f698cad6077ae68640b30d4c612cf8b5a7fc15a02c4e9f5746607f56292439.gif" alt="KCSC image">     : 취급하는 프리캐스트 세그먼트의 정적 무게

<img src="../../assets/588735ecee977d0c2a473ebb4ee5b286bdc2f94af57be0c4f2f97a59d824834c.gif" alt="KCSC image">    : 프리캐스트 세그먼트 하중의 예기치 못한 이완이나 설치 혹은 기타의 정적 하중의 갑작스런 작용에 의한 동적응답. 하중 <img src="../../assets/73f698cad6077ae68640b30d4c612cf8b5a7fc15a02c4e9f5746607f56292439.gif" alt="KCSC image">의 100 %를 적용

<img src="../../assets/27d9484d3637c0b316f6d7fd76c037080f3b8015aba5a62844481b11541edf6a.gif" alt="KCSC image">   : 크리프 영향

<img src="../../assets/db7f4ccaf8a889e55b653ff5d54edb7e99db4421a7e2c8d999a50d9d2fd677b2.gif" alt="KCSC image">   : 건조수축 영향

<img src="../../assets/0c500927afbff319eff491fd3652019318d7b50d4d805c6e2b453a6540a9177a.gif" alt="KCSC image">     : 온도 영향 : 균일한 온도변화(<img src="../../assets/449f4b269082610b7acaf7a2a3759126bfd3aa4eff62ee56a8b5e50cda8d6f54.gif" alt="KCSC image">)와 상하면의 온도경사(<img src="../../assets/2b05b2e7e8201ec0e621da362b354d60d921d3541eb0c478278ccf9122e25d37.gif" alt="KCSC image">)에 의한 영향의 합

(3) 휨인장응력과 주인장응력은 표 4.7-5에 주어진 사용하중조합 상태에서 계산하여야 한다. 각각의 허용응력은 원칙적으로 4.2.2의 규정에 따라야 한다. 각각의 가설하중의 분포와 작용은 시공 단계에 부합하면서 가장 불리한 영향을 주는 경우를 선택하여야한다. 시공하중에 의한 콘크리트의 압축응력은 0.5<img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">를 초과할 수 없다. 여기서 <img src="../../assets/f1937abb611de99908ea9b9cb19432666decd06d3a9c86e3a981ab1e9833888a.gif" alt="KCSC image">는 하중 재하시의 압축강도이다. 시공하중에 의한 콘크리트의 인장응력은 표 4.7-5에 명시된 값을 초과해서는 안 된다.

(4) 4.2 규정에 의해 산정한 부재의 설계강도는 아래의 시공하중조합에 의한 계수하중 영향보다 작지 않아야 한다.

① 최대 단면력 산정 시

<img src="../../assets/d4b7ce08e3d3f150fc8cd4b4213fe2be5fa09f7c536c06f4f5e0c0bb65a274a9.gif" alt="KCSC image">          (4.7-8)

② 최소 단면력 산정 시

<img src="../../assets/9c781d116fa7c4695f642718debfebcd01dcbdfec76e74d07df9ebeacd5e8112.gif" alt="KCSC image">                  (4.7-9)

(5) 교량의 시공 중 발생하는 온도 영향을 고려하여야 한다. 교량받침과 신축이음장치에 대한 설치 중 온도 변동 폭에 관한 내용이 공사 계약 도서에 명시되어야 한다.

(6) 크리프계수와 건조수축량은 3. 재료의 규정 또는 적절한 시험에 의하여 결정되어야 한다. 응력은 계약 도서에 나타난 시공 계획에 따라 크리프와 건조수축에 의한 구속응력의 재분배에 따라 결정하여야 한다. 최종 프리스트레스를 결정하기 위하여 프리스트레스의 손실량은 계약 도서에 나타난 시공 계획에 따라 계산하여야 한다.

(7) 총 손실량 개념에 의한 프리스트레스 손실량의 간략 산정은 오직 예비설계의 목적으로만 사용될 수 있다. 예비설계 이외의 모든 설계 검토를 할 경우 프리스트레스 손실량은 계약서에 제시된 시간 경과에 연관된 시공법과 공정을 감안하여 4.1에 규정된 방법으로 산정하여야 한다.

표 4.7-5 시공하중조합의 하중계수 및 허용인장응력

<table>
<tbody>
<tr>
<td rowspan="3">
하중조합</td>
<td colspan="15">
하중계수</td>
<td colspan="4">
허용 인장응력한계</td>
<td rowspan="3">
주</td>
</tr>
<tr>
<td colspan="3">
고정하중</td>
<td colspan="3">
활하중</td>
<td colspan="3">
풍하중</td>
<td colspan="5">
기타 하중</td>
<td>
토압</td>
<td colspan="2">
휨인장응력</td>
<td colspan="2">
주인장응력</td>
</tr>
<tr>
<td>
<img src="../../assets/d36d9f7419133596665cc882c1c9fff7552afc14cc88da51de83c038c3bc75f4.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/839feabe5187d23e110af504506079419811cdc5a0a2b7b529cc060a8e04b7c5.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/cd4f07f5ce0e178e954683036ee2bdfe89f6d5e9b2309263c57cc6cc8f879c5f.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/fe0f77d793b02c222d95b6f15b23d66b82ea8f161ca85a50f9ad50ce8e70ca1f.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/e17baa969db0342df4ca4e2c941528abf16eeb20b2125b2008a54730b749b4b2.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/0dfacd757d69a25ab4e81f72eec88297bf708c58661bf8c32008b37b7c8b0530.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/308ffd13b3db44692cf8f6ac48429d718be3e8340aa3eb5ee308040f98ba06e3.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/3f1a9f942a6a7f68cae005f0c75ec839a8dcdfbb0f720c5294fc35ee19fa7ccc.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/03b7b15c0b368cebb6fa0c01f2a87d6a34c3e671d8ea7b2466cd421194607b92.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/7e02d73bb6e331a7fe4e590d3f01570e0994e0d66f3e4819e84077d5c7830e64.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/27c25b82bfcd068355ece2f55a4ecedc0a9bf5e02dff77ae42f0cf797b377e22.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/8d542844764157b08b7277fa0b9d6d2bb3f989452d128719dc60a605696ecedf.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/0f3fe04a40dbcfda53e8d92fdafab8da83d5769d3e2a23579a23ff445a077870.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/8d829b114e0460faf6e25cb50e81b86511a8fc533aaa0f8809ad36d0fcfae81a.gif" alt="KCSC image"></td>
<td>
<img src="../../assets/f171bafd1813b6f8eefb4cca1ae997344c22e83f8c3ef95c10519dcdfc489b8d.gif" alt="KCSC image"></td>
<td>
기타하중
제외</td>
<td>
기타하중
포함</td>
<td>
기타하중
제외</td>
<td>
기타하중
포함</td>
</tr>
<tr>
<td>
a</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
<img src="../../assets/1ece02ab27879f0d2c565090fae7ae0adb31294e26c1b474b85d59b91a4f310b.gif" alt="KCSC image"></td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.50<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.58<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.30<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.33<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
 </td>
</tr>
<tr>
<td>
b</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
<img src="../../assets/1ece02ab27879f0d2c565090fae7ae0adb31294e26c1b474b85d59b91a4f310b.gif" alt="KCSC image"></td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.50<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.58<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.30<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.33<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
 </td>
</tr>
<tr>
<td>
c</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
0.7</td>
<td>
0.7</td>
<td>
0.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
<img src="../../assets/1ece02ab27879f0d2c565090fae7ae0adb31294e26c1b474b85d59b91a4f310b.gif" alt="KCSC image"></td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.50<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.58<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.30<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.33<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
 </td>
</tr>
<tr>
<td>
d</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
0.7</td>
<td>
1.0</td>
<td>
0.7</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
<img src="../../assets/1ece02ab27879f0d2c565090fae7ae0adb31294e26c1b474b85d59b91a4f310b.gif" alt="KCSC image"></td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.50<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.58<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.30<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.33<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
1</td>
</tr>
<tr>
<td>
e</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
0.3</td>
<td>
0.0</td>
<td>
0.3</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
<img src="../../assets/1ece02ab27879f0d2c565090fae7ae0adb31294e26c1b474b85d59b91a4f310b.gif" alt="KCSC image"></td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.50<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.58<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.30<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.33<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
2</td>
</tr>
<tr>
<td>
f</td>
<td>
1.0</td>
<td>
0.0</td>
<td>
0.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.3</td>
<td>
0.0</td>
<td>
0.3</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
1.0</td>
<td>
<img src="../../assets/1ece02ab27879f0d2c565090fae7ae0adb31294e26c1b474b85d59b91a4f310b.gif" alt="KCSC image"></td>
<td>
1.0</td>
<td>
1.0</td>
<td>
0.50<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.58<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.30<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
0.33<img src="../../assets/3b32022e7a7335ed20008644b0f0301342a055cf3e09041f6beed7d8e21de7a2.gif" alt="KCSC image"></td>
<td>
3</td>
</tr>
<tr>
<td colspan="21">
주 1) 장비가 작동하지 않는 경우
주 2) 정상적인 가설의 경우
주 3) 장비가 이동하는 경우</td>
</tr>
</tbody>
</table>

(8) 내부 긴장재로 설계된 상부구조에는 시공 중 또는 준공 후에 예상치 못한 프리스트레스 손실과 고정하중 증가에 대한 보정과 균열 및 처짐 제어를 위해 프리스트레스를 추가할 수 있는 예비 덕트와 정착구를 두어야 한다. 이러한 예비 장치가 필요한 곳에는 아래에서 정한 요구조건들이 만족되어야 한다.

① 내부 긴장재를 가진 교량에서, 교량 중심선을 따라 대칭으로 위치한 정‧부모멘트용 긴장재를 위한 예비 정착구와 덕트의 용량은 당초 시공시의 포스트텐션 힘을 증가 시킬 수 있도록 설치하여야 한다. 정‧부모멘트용 정착구와 덕트 설치시 고려되는 예비 긴장력의 총량은 정⋅부모멘트용 각각의 총 포스트텐션 힘의 크기의 5%보다 작지 않아야 한다. 예비 프리스트레싱을 위한 정착구는 교량의 길이를 따라 3개의 세그먼트 간격으로 일정하게 분포되어야 한다.

② 복부마다 최소한 한 개의 속이 빈 덕트가 있어야 한다. 연속교의 경우 예비 정모멘트용 덕트와 정착구는 교각 지점의 어느 한 편으로 경간 길이의 25% 내에는 사용할 필요가 없다.

③ 포스트텐션 힘의 조정을 위해 사용되지 않는 예비 덕트는 지간 내 다른 덕트들과 동시에 그라우팅하여야 한다.

④ 교량 중심선에 대칭인 상자박스형 단면 내부에 부식방지된 비부착 외부 긴장재를 차후에 추가 설치하기 위한 통로, 정착구 설치, 통과 구멍 및 방향변환 블록에 대한 규정이 제정되어야 한다. 이때의 추가 포스트텐셔닝 힘은 정․부모멘트용 포스트텐셔닝 힘의 10% 이상이어야 한다.

(9) 공사 계약 도서에는 설계 내용을 구현할 수 있는 한 가지 시공 방법에 관한 기술이 포함되어야 하며, 설계도면은 이 설계기준이 정하는 규정에 따라 상세하게 작성되어야 한다.

(10) 상자박스형 거더의 단면 치수는 아래에서 정한 값을 만족하여야 한다.

① 상부 및 하부플랜지의 두께는 다음에서 정한 값보다도 작아서는 안 된다.

가. 복부 또는 헌치 사이 순간격의 1/30. 플랜지의 두께가 이 치수보다 작을 경우에는 복부 순간격과 같은 간격으로 횡방향 리브를 배치하여야 한다.

나. 횡방향 프리스트레스를 도입한 경우 상부플랜지의 두께는 정착구 영역에서는 225mm 이상이어야 하며, 정착구 이외의 영역에서는 200mm 이상이어야 한다.

② 복부 또는 헌치 사이의 순간격이 4,500mm 이상인 곳에는 횡방향 프리스트레스를 도입하여야 한다. 횡방향 프리텐션에 사용되는 강연선의 지름은 12.7mm 이하이어야 한다.

③ 여기에 명시되어 있는 사항을 제외하고는 다음의 최솟값을 적용하여야 한다.

가. 종방향 또는 수직방향의 포스트텐션 긴장재를 사용하지 않은 복부: 200mm

나. 종방향 또는 수직방향의 포스트텐션 중 하나의 긴장재만을 사용한 복부: 300mm

다. 종방향과 수직방향의 포스트텐션 긴장재를 모두 사용한 복부: 375mm

  다만, 리브가 설치된 복부의 최소 두께는 175mm를 취하여도 좋다.

④ 내민 상부플랜지 길이는 복부 사이 간격의 0.45배를 초과하지 않도록 하여야 한다.

⑤ 상자박스형 단면 거더의 전체 단면 치수는 총 단면2차모멘트와 할선탄성계수를 사용하여 구한 충격을 포함한 활하중 처짐이 지간의 1/1,000 이하로 되는 단면 치수보다 작지 않아야 한다. 이 경우 활하중은 KDS 24 12 21(4.3.1.1)에 명시된 바와 같이 전차선에 재하하고, 재하차선 수에 대한 보정계수를 적용하여 구한 처짐이어야 한다.

(11) 세그멘탈 공법으로 시공된 교량에서 동결융해와 제빙염에 노출된 모든 바닥판은 추가적인 덧씌움층을 설치하여야 한다.

(12) 상부구조와 기둥이 모멘트 저항구조로 연결된 세그먼트 상부구조는 3.10.9.4에 따라 기둥으로부터 소성 힌지력을 고려하여 설계하여야 한다.

##### 4.7.3.4 세그멘탈 공법 교량의 이음부 설계

(1) 세그먼트를 조립하여 시공되는 상부구조는 콘크리트 타설 방법과 사용될 가설공법에 기초하여 아래의 규정을 만족시켜야 한다.

(2) 프리캐스트 콘크리트 세그먼트의 압축강도는 거푸집 제거 이전에 17MPa 이상이어야 하며, 상부구조체로 조립되기 이전에는 21 ℃에서 14일간 양생된 것과 동일한 성숙도를 가져야 한다.

(3) 사전 제작된 각 세그먼트 간의 연결은 현장타설 폐합식 이음 또는 블록 연결식 이음이어야 한다. 내부 포스트텐션 긴장재를 사용하는 세그멘탈 교량과 동결온도 이하 혹은 제빙제를 사용하는 지역의 교량은 블록 연결식 이음을 적용하여야 한다. 임시적 프리스트레싱 이음에서는 접착 에폭시는 경화될 때까지 최소 0.2MPa의 압축응력과 0.3MPa의 평균 응력이 전이음면에 작용되도록 긴장하여야 한다.

(4) 현장타설 세그먼트 간의 이음면은 의도적으로 거칠게 하여 골재를 노출시키거나 전단키를 설치하여야 한다. 현장타설 폐합식 이음부의 폭은 긴장재 덕트의 연결을 허용할 수 있어야 한다.

##### 4.7.3.5 캔틸레버공법 교량

(1) 이 규정은 프리캐스트와 현장타설 캔틸레버공법에 모두 적용하여야 한다.

(2) 종방향 긴장재는 복부, 슬래브 또는 이로부터 연장시킨 돌출부에 정착시킬 수 있으며, 최소 2개의 종방향 긴장재가 각 세그먼트에 정착되어야 한다.

(3)캔틸레버 부분은 가설 중의 전도에 관해 검토되어야 한다. 전도에 대한 안전율은 4.7.3.3(3)에 명시된 어떠한 하중조합에 대하여도 1.5보다 작아서는 안 된다. 만일, 분석이나 기상학적 기록에 의해 더 나은 예상 풍속이 추정되지 않는다면 가설 중 안정성 해석을 위한 최소 풍속은 25m/sec로 하여야 한다.

(4) 연속 긴장재는 이론적으로 프리스트레스가 요구되는 지점에서 최소한 세그먼트 하나의 여유를 두고 정착하여야 한다.

(5) 각 세그먼트 길이는 도면에 표시되어야 하며 시공자에 의해 제안된 변경사항은 시공법의 재분석과 최종 응력 계산에 의해 확인되어야 하며, 응력을 계산할 때 가정한 이동식 거푸집의 중량을 명시하여야 한다.

##### 4.7.3.6 경간진행공법 교량

(1) 경간진행공법의 설계에서는 시공이 진행됨에 따라 구조계의 변화로 인해 누적되는 시공 응력에 대한 대처 방안이 마련되어야 한다.

(2) 구조계의 변화로 인한 응력, 특히 한 구조계에 하중이 작용하고 다른 구조계에서 하중이 제거될 때의 효과 등을 검토하여야 한다.

(3) 크리프의 비율과 크기에 있어서 가능한 변화폭에 대한 허용범위가 설정되어야 한다.

##### 4.7.3.7 연속압출공법 교량

(1) 부착된 철근과 내부 긴장재를 가진 거더의 모든 압출 단계에서의 응력은 4.3.2에 명시된 제한값을 초과해서는 안된다.

(2) 압출 도중 하부구조에 작용하는 마찰력에 저항하고, 구조물이 어떤 경사를 가지고 아래로 압출될 경우 상부구조를 구속하기 위한 대책을 마련하여야 한다.

(3) 가장 불리한 경우의 마찰력을 결정하기 위하여 압축 받침판의 마찰계수를 0에서 0.04까지 변하는 것으로 가정하고 불리한 계수를 적용한다.

(4) 다음과 같은 허용 시공오차로 인한 영향은 중력하중에 의한 하중영향에 중첩하여야 한다.

① 인접한 두 받침판 사이에서 종방향으로: 5mm

② 인접한 두 받침판 사이에서 횡방향으로: 2.5mm

③ 조립장과 압출 장비 사이에 종방향과 횡방향으로: 2.5mm

④ 복부의 바깥면에 횡방향 편차: 2.5mm

(5) 압출용 받침판의 측면 가이드에 작용하는 수평력은 수직반력의 1%보다 작게 취해서는 안 된다.

(6) 시공 중의 응력에 관해서 시공오차에 의한 하중영향의 1/2과 4.7.3.3에 따른 온도에 의한 하중영향의 1/2이 중력하중에 의한 하중영향에 합산되어야 한다. 조합된 모멘트에 의해 콘크리트에 발생하는 인장응력은 0.58<img src="../../assets/577f10a3dbcd9b2e4683df47c00eed05068219df6e39fa3de84793db377d2f7f.gif" alt="KCSC image">를 초과하면 안 된다.

(7) 교각과 상부구조 다이아프램은 모든 압출 단계에서 상부구조를 긴장 할 수 있고 영구 받침을 설치할 수 있도록 설계되어야 한다. 압출 중의 마찰력은 하부구조 설계시 반영하여야 한다. 압출 도중에 복부 바닥면에 발생하는 국부응력이 검토되어야 한다. 또한 다음과 같은 요구조건이 만족되어야 한다.

① 압출판은 복부 바깥면으로 75mm 이상 떨어져서 설치되어야 한다.

② 바닥면과 포스트텐션 덕트 사이의 콘크리트 피복두께는 150mm보다 커야 한다.

③ 복부와 바닥면 모서리에서의 지압력을 검토하여야 하며, 그라우트되지 않은 덕트의 영향과 복부와 바닥슬래브 중심선의 교차점과 받침판 중심선 사이의 편심도 고려하여야 한다.

(8) 압출에 필요한 직선 긴장재는 상자박스형 거더인 경우 상하부 슬래브에, T형 단면인 경우 복부의 아래 1/3 지점에 설치된다. 한 시공이음부에서 50% 이상의 긴장재가 연결되어서는 안된다. 직선 긴장재의 정착과 위치는 긴장시의 콘크리트 강도에 맞추어 설계되어야 한다.

(9) 시공 이음면에는 전단키를 두거나, 최소 6mm의 조도높이를 가진 거친면을 둔다. 이음부에 있는 모든 콘크리트면에는 부착된 철근을 종⋅횡 방향으로 이음면의 한 쪽으로 2.1m의 길이에 걸쳐 설치하여야 한다. 최소철근량은 D16 철근을 125mm 간격으로 배치한 것과 동등한 것이라야 한다.

(10) 압출을 위한 시공 장비에 관한 설계 내용을 계약 도서에 명시하여야 한다.

(11) 복부의 외측과 활동면의 아래의 거푸집은 닳지 않고 충분한 강성을 갖추어 타설 중 변형이 2mm를 초과하지 않도록 하여야 한다.

##### 4.7.3.8 세그멘탈 공법 교량의 하부구조

(1) 교각과 교대는 4.2 및 4.4의 규정과 이 절 규정에 따라 설계하여야 한다.

(2) 계약 도서에 명시되어 있는 시공 방법에 의해 교각과 교대에 작용하는 가설하중, 모멘트, 전단력을 고려하여야 한다. 필요에 따라 보조 지지대와 브레이싱을 설치하여야 한다.

(3) 가설 중 하부구조에 유발되는 인장응력은 표 4.7-5에 주어진 시공하중 조합 중에서 합당한 조합에 대하여 계산하여야 한다.

(4) 중공 박스형 단면 프리캐스트 세그먼트의 조합으로 만든 교각에서 세그먼트 간의 이음면을 지나는 종방향철근의 최소량은 건조수축과 온도에 관한 철근 규정을 만족하여야 한다.

#### 4.7.4 아치 교량

##### 4.7.4.1 일반 사항

(1) 아치의 형상은 고정하중과 활하중의 조합 영향에 의해 휨모멘트가 최소로 유발되도록 선정하여야 한다.

##### 4.7.4.2 아치 리브

(1) 아치 리브의 면내 안정성은 리브에 작용하는 조합하중, 적합한 탄성계수 및 단면2차모멘트를 사용하여 검토하여야 한다. 좌굴에 대한 유효길이는 정확한 해석에 의하지 않는 한 아치 지간 길이의 1/2 값에 KDS 24 10 11(4.5.3.2)에 명시된 계수를 곱하여 산정할 수 있다.

(2) 아치 리브를 해석할 때 KDS 24 10 11(4.5.3.3)의 규정을 적용할 수 있다. 이 경우에는 근사 단면2차모멘트 수정에 필요한 할선탄성계수는 <img src="../../assets/b243b169982728a8ed3459f95689cf4d2a9ea2403fac32eed623188df2efb6af.gif" alt="KCSC image">의 강도에 기초하여 3. 재료의 규정에 따라 산정하여야 한다.

(3) 아치 리브는 압축 부재로서 철근이 배치되어야 한다. 콘크리트 총 단면적의 1%에 해당하는 최소 철근량을 리브 단면에 대하여 고르게 분포시켜야 한다. 또한, 기둥 부재에서 요구되는 횡방향 구속철근을 배치하여야 한다.

(4) 높이 7.5m 이상이며 내부가 빈 테두리 벽체는 부벽이나 다이아프램으로 브레이싱하여야 한다. 테두리 벽체에는 신축이음을 설치하여야 하며, 이음부의 간격에 따라 온도철근을 배치하여야 한다. 테두리 벽체는 아치 시점부에서 연결되어야 하며, 벽체를 채울 때는 효과적인 배수를 고려하여야 한다.

#### 4.7.5 슬래브교

##### 4.7.5.1 현장타설 슬래브 상부구조

(1) 종방향으로 철근이나 프리스트레스로 보강되고 현장타설된 슬래브는 교량으로 사용할 수 있다.

(2)활하중 분포는 정밀한 해석이나 KDS 24 10 11(4.6.2)에서 명시된 방법에 의해 결정할 수 있다. KDS 24 10 11(4.6.2)에 따른 모멘트에 대해 설계된 슬래브나 슬래브교는 전단에 대해 안전한 것으로 간주하여도 좋다.

(3) 암거의 상판과 교량 바닥판을 제외하고, 슬래브 위의 채움 토사의 두께가 600mm 이상인 모든 슬래브의 아래 면에는 횡방향 배력철근을 배치하여야 한다. 아래 면 횡방향 철근량은 2차원 해석에 의해 결정하든지 또는 정모멘트에 요구되는 주철근량의 비로 취할 수 있으며 그 비는 다음과 같다.

① 철근콘크리트 슬래브

<img src="../../assets/6809e2eadacfcc2b2143f0365151aedf861eaf9875617b29eb04613ba8406ba5.gif" alt="KCSC image">                      (4.7-10)

② 프리스트레스트 슬래브

<img src="../../assets/bfa0244656cce3a451526ad018a3d20c1e73370b4e10f8c4385e49c4b0c9ef8b.gif" alt="KCSC image">                    (4.7-11)

여기서, <img src="../../assets/a96316ff28cb28e47d55316e5c11a7cddca7efd7f27cba67c908d05645a2e090.gif" alt="KCSC image"> = 경간길이(mm)

<img src="../../assets/65cef6307b5932f4adbb04db80b6550b0221853135520fb7c622ea9201e35548.gif" alt="KCSC image">= 손실 발생 후 프리스트레스 강재의 유효 프리스트레스(MPa)

(4) 슬래브 상면에는 횡방향 건조수축 및 온도 철근을 배치하여야 한다.

##### 4.7.5.2 현장타설 속빈 슬래브교

(1) 현장타설로 시공되는 속빈 슬래브는 종방향과 횡방향 양쪽으로 포스트텐션하여도 좋다.

(2) 속빈 부위가 원형 중공일 경우, 중공의 중심간 간격은 슬래브의 전체 높이보다 작지 않아야 하며, 중공의 중심선에서 슬래브 외면에 수직으로 취한 콘크리트의 최소두께는 140mm보다 작지 않아야 한다.

  중공이 사각형일 경우, 중공의 횡방향 폭은 중공 높이의 1.5배를 초과해서는 안 되며, 중공 사이의 복부 두께는 바닥판 전체 높이의 20%보다 작지 않아야 하고, 중공 위의 콘크리트 최소두께는 175mm보다 작지 않아야 한다.

(3) 하부플랜지의 두께는 4.7.2.1의 규정을 만족하여야 한다.

(4) 중공이 위에서 규정한 치수 조건을 만족하고, 중공면적비가 40% 이하일 경우 상부구조는 KDS 24 10 11(4.6.2.3)의 규정이나 등방성판에 대한 2차원 해석 방법을 사용하여 슬래브로 해석할 수 있다.

  중공면적비가 40% 이상일 경우 슬래브는 다중구조로 취급하여야 하며, KDS 24 10 11(4.6.2.2)에 명시된 일체로 된 다연박스, 직교 이방성판, 또는 3차원 연속체 구조형식으로 해석하여야 한다.

(5) 기둥을 상부구조와 일체로 된 뼈대 구조로 할 수도 있고, 연속 상부구조의 내측 교각 위에 한 개 이상의 교량 받침을 사용할 수도 있다. 외측 교대에는 최소한 2개 이상의 교량 받침을 사용하여야 한다. 상부구조의 횡방향 회전각은 사용한계상태에서 0.005를 초과해서는 안 된다.

(6) 지간의 단부에는 지간 길이의 5% 이상이고 최소길이 900mm인 속찬 단면부가 설치되어야 한다. 정밀한 해석을 하지 않을 경우, 바닥판의 속찬 단면부는 하중을 교량 받침과 포스트텐션 정착부에 대해 분산시키는 횡방향보로 보고 해석하여도 좋다.

(7) 강재 중공 거푸집으로 만든 원형 중공 위의 슬래브 상부는 횡방향으로 포스트텐션하여야 한다. 가장 얇은 두께의 콘크리트에서는 손실 후 평균압축 프리스트레스가 3.5 MPa보다 작지 않아야 한다. 횡방향으로 프리스트레싱한 경우에는 원형 중공 위의 콘크리트에 철근을 추가로 배치할 필요가 없다.

(8) 속빈 슬래브의 바닥에는 횡방향 건조수축 및 온도철근을 배치하여야 한다.

(9) 내측 교각부에서 압축응력을 받고 있는 단면 부분은 수평 기둥으로 보고 이에 상응하게 철근을 배치하여도 좋다.

(10) 중공 내의 배수를 위한 적절한 시설을 설치하여야 한다.

##### 4.7.5.3 프리캐스트 슬래브교

(1) 프리캐스트 콘크리트 판 요소를 종방향으로 서로 인접 배치하고 횡방향으로 함께 연결시켜 슬래브 구조계를 만들 수 있다. 프리캐스트 콘크리트 판 요소는 활하중에만 저항할 수 있도록 또는 고정하중과 활하중 모두에 저항하도록 제작하여 연속화하여도 좋다.

(2) 구조용 콘크리트 덧씌우기를 하지 않는 곳에서는, 콘크리트의 최소 두께는 원형 속빈부재의 중공 상부에서 140mm, 다른 형태 속빈 부재의 중공 상부에서 175mm이어야 한다.

(3) 종방향 프리캐스트 부재는 높이 175mm보다 작지 않은 전단키에 의해 횡방향으로 서로 연결되어도 좋다. 종방향 전단전달이음은 해석 목적상 힌지로 모델링되어야 한다. 이음부는 24시간 경과 후 35MPa의 최소 압축강도를 갖는 무수축 그라우트로 채워져야 한다.

(4) 종방향 프리캐스트 부재는 횡방향 포스트텐셔닝, 현장타설 폐합이음, 구조용 덧씌우기 또는 이러한 것들의 조합으로 연결할 수 있다.

(5) 전단-휨 전달이음으로 된 바닥판은 연속판으로 모델링하여야 한다.

(6) 횡방향 포스트텐션 긴장재는 종방향으로 균등하게 분포시켜야 한다. 포스트텐션 덕트의 이음을 용이하게 하기 위해 돌출 블록을 사용하여도 좋다. 이음부의 압축깊이는 175mm보다 작지 않아야 하며, 모든 손실 후의 프리스트레스는 1.7MPa보다 작아서는 안 된다.

(7) 프리캐스트 콘크리트 휨부재 사이의 종방향 시공이음은 24시간 내에 35MPa의 압축강도를 갖는 무수축 모르터로 채워진 키로 구성되어야 한다. 키의 깊이는 165mm 이상 확보되어야 한다.

(8) 현장타설 폐합이음부의 콘크리트는 프리캐스트 부재의 강도와 동등한 강도를 가져야 한다. 종방향 이음부의 폭은 이음부 내의 철근 정착이 가능하도록 충분히 커야 하며 이음부 폭은 어떤 경우라도 300mm보다 작아서는 안 된다.

(9) 하중의 분배 성능을 향상하기 위한 목적의 구조용 덧씌우기 콘크리트의 두께는 115mm보다 작아서는 안 된다. 직교 철근망을 4.4의 규정에 충족되도록 배치하여야 한다. 이 때, 프리캐스트 부재의 상면은 거칠게 하여야 한다.

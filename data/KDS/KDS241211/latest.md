---
code: "KDS 24 12 11"
source_id: 4182
revision_date: "2021-04-12"
effective_date: "2021-04-12"
source_url: "https://www.kcsc.re.kr/standardCode/viewer/KDS%2024%2012%2011:2021-04-12"
name: "교량 설계하중조합(한계상태설계법)"
captured_blocks_sha256: "7d5217a252d0045fc5d7c486f5f1d96f6d4f4ddb1ef16eeef087d60bab216bfd"
---

# KDS 24 12 11 교량 설계하중조합(한계상태설계법)

## 1. 일반사항

### 1.1 적용범위

이 기준은 교량의 설계에서 사용되는 하중들에 대한 최소한의 요구 조건, 적용한계, 하중계수 및 하중조합에 대해 규정한다. 또한 이 코드는 기존 교량의 구조적 안전성 평가에도 적용될 수 있다. 이 규정들은 하중에 대한 최소 요구조건이므로, 필요한 경우 발주자의 판단에 따라 이 기준 이상의 하중을 사용할 수 있다.

## 2. 조사 및 계획

내용 없음.

## 3. 재료

내용 없음.

## 4. 설계

### 4.1 하중의 종류와 하중조합

(1) 하중계수를 고려한 총 설계하중은 다음과 같이 결정된다.

<img src="../../assets/8a26b29c2f0eef5b840b2400582f0cc4fa44f90c1bbcc7e87126afaa577e5ecf.gif" alt="Q= SIGMA  eta   _{i} ` gamma   _{i} ```Q  _{i}">                        (4.1-1)

여기서, <img src="../../assets/850895b7df17f3cd6335c377606e809d95430dd94f6489e4490f15d75d028e5a.gif" alt="eta   _{i}"> = 하중수정계수 (KDS 24 10 11(1.3.2)  참조)

<img src="../../assets/670b341786b95d697c7141f940bc11587d0ab01eddc527c190dc16a8a2147321.gif" alt="Q  _{i}">= 하중 또는 하중효과

<img src="../../assets/6e8ec6f3ab9f20c27e8dccd37e294ed9e5c2da40338ed469948f643c0aeefd4d.gif" alt="gamma   _{i}"> = 하중계수 (표 4.1-1과 표 4.1-2 참조)

(2) 교량의 부재들과 연결부들은 다음의 각 한계상태에서 규정된 극한하중효과의 조합들에 대하여 식 (4.1-1)에 의해 검토하여야 한다.

① 극한한계상태 하중조합Ⅰ: 일반적인 차량통행을 고려한 기본하중조합. 이때 풍하중은 고려하지 않는다.

② 극한한계상태 하중조합Ⅱ: 발주자가 규정하는 특수차량이나 통행허가차량을 고려한 하중조합. 풍하중은 고려하지 않는다.

③ 극한한계상태 하중조합Ⅲ: 거더 높이에서의 풍속 25 m/s를 초과하는 설계. 풍하중을 고려하는 하중조합

④ 극한한계상태 하중조합Ⅳ: 활하중에 비하여 고정하중이 매우 큰 경우에 적용하는 하중조합

⑤ 극한한계상태 하중조합Ⅴ: 차량 통행이 가능한 최대 풍속과 일상적인 차량통행에 의한 하중효과를 고려한 하중조합

⑥ 극단상황한계상태 하중조합Ⅰ: 지진하중을 고려하는 하중조합

⑦ 극단상황한계상태 하중조합Ⅱ: 빙하중, 선박 또는 차량의 충돌하중 및 감소된 활하중을 포함한 수리학적 사건에 관계된 하중조합. 이때 차량충돌하중 CT의 일부분인 활하중은 제외된다.

⑧ 사용한계상태 하중조합Ⅰ: 교량의 정상 운용 상태에서 발생 가능한 모든 하중의 표준값과 25m/s 의 풍하중을 조합한 하중상태이며, 교량의 설계 수명 동안 발생 확률이 매우 낮은 하중조합이다. 이 하중조합은 철근콘크리트의 사용성 검증에 사용할 수 있다. 또한 옹벽과 사면의 안정성 검증, 매설된 금속 구조물, 터널라이닝판과 열가소성 파이프에서의 변형제어에도 적용한다.

⑨ 사용한계상태 하중조합Ⅱ: 차량하중에 의한 강구조물의 항복과 마찰이음부의 미끄러짐에 대한 하중조합

⑩ 사용한계상태 하중조합Ⅲ: 교량의 정상 운용 상태에서 설계 수명 동안 종종 발생 가능한 하중조합이다. 이 조합은 부착된 프리스트레스 강재가 배치된 상부구조의 균열폭과 인장응력 크기를 검증하는데 사용한다.

⑪ 사용한계상태 하중조합IV: 설계수명 동안 종종 발생 가능한 하중조합으로 교량 특성상 하부구조는 연직하중보다 수평하중에 노출될 때 더 위험하기 때문에 연직 활하중 대신에 수평 풍하중을 고려한 하중조합이다. 따라서 이 조합은 부착된 프리스트레스 강재가 배치된 하부구조의 사용성 검증에 사용해야 한다. 물론 하부구조는 사용하중조합III에서의 사용성 요구조건도 동시에 만족하도록 설계하여야 한다.

⑫ 사용한계상태 하중조합V: 설계수명 동안 작용하는 고정하중과 수명의 약 50%기간 동안 지속하여 작용하는 하중을 고려한 하중조합이다.

⑬ 피로한계상태 하중조합: KDS 24 12 21(4.3.2) 에 규정되어 있는 피로설계트럭하중을 이용하여 반복적인 차량하중과 동적응답에 의한 피로파괴를 검토하기 위한 하중조합

(3) 이 기준의 하중조합들에 적용되는 하중계수는 표 4.1-1에 정리되어 있다. 설계 시 적절한 모든 하중조합들에 대한 검토가 이루어져야 할 것이다. 각 하중조합에서 모든 하중들은 적절한 하중계수에 의해 곱하여져야 하며, 필요시에는 KDS 24 12 21(4.3.1.2) 에 제시된 다차로재하계수에 의해 곱하여져야 한다. 곱하여진 하중들은 KDS 24 10 11(식 (1.3-1))에 의해 조합되고, 최종적으로 KDS 24 10 11(1.3.2) 의 하중수정계수에 의해 곱하여져야 한다.

(4) 하중계수들은 최대하중조합효과가 계산되도록 선정되어야 하며, 각 하중조합에서 정과 부의 극한상태가 모두 검토되어야 한다. 한 하중이 다른 하중의 효과를 감소시키는 하중조합에서는 그러한 하중에 최소하중계수를 적용하여야 한다. 상시하중효과에 대해서는 표 4.1-2에 제시된 두 가지 하중계수중에서 큰 하중조합효과를 주는 하중계수가 적용되어야 한다. 반면에 상시하중효과가 구조물의 안정성이나 내하성능의 증가를 가져오는 경우에는 최소 하중계수가 적용되어야 한다.

(5) TU, CR 및 SH하중에 제시된 두 가지 하중계수중에서 큰 값은 변형량 계산에 적용되며, 나머지 모든 경우에는 작은 값이 적용된다.

(6) 뒤채움이나 얕은 기초 또는 깊은 기초의 설치와 관계없이 사면의 전체 안정성은 , KDS 24 12 41(4.1.1)에서 규정된 적절한 저항계수와 사용하중조합-Ⅰ에 근거하여 평가되어야 한다.

(7) 온도 경사에 대한 하중계수(<img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG">)와 침하에 대한 하중계수(<img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}">)는 공사별 특별시방에 의해 결정하여야 한다. 공사별 하중계수값이 없는 경우에 <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma   _{TG}">는 다음과 같이 결정한다.

① 극한한계상태와 극단상황한계상태 조합 - 0.0 (고려하지 않음.)

② 활하중이 고려되지 않는 사용한계상태조합 - 1.0

③ 활하중이 고려되는 사용한계상태조합 - 0.5

(8) 세그먼트방식으로 가설되는 교량에서는 사용한계상태에 대하여 식 (4.1-2)의 하중조합이 고려되어야 한다.

<img src="../../assets/3d9ddc4ec7bd795dd7fe709e29bfd167a1d3f583431f3836271f0429a099d972.gif" alt="rm DC+DW+EH+EV+ES+WA+CR+SH+TG+PS">    (4.1-2)

(9) 극단상황한계상태조합Ⅰ에서의 활하중계수(<img src="../../assets/bb9be8d3db37e9ce3816d7bb5929596ace71a60e0808c67dc1ec0f68500cc472.gif" alt="gamma _{ EQ}">)는 공사별 특별시방에 의해 결정하여야 한다.

<table><caption>표 4.1-1 하중조합과 하중계수 (도로교)</caption><tbody><tr> <td rowspan="2"> 하중   한계상태 하중조합 </td> <td rowspan="2"> DC DD DW EH EV ES EL PS CR SH </td> <td rowspan="2"> LL IM BR PL LS CF </td> <td rowspan="2"> WA BP WP </td> <td rowspan="2"> WS </td> <td rowspan="2"> WL </td> <td rowspan="2"> FR </td> <td rowspan="2"> TU </td> <td rowspan="2"> TG </td> <td rowspan="2"> GD SD </td> <td colspan="5"> 이 하중들은 한 번에 한 가지만 고려 </td></tr><tr> <td> EQ </td> <td colspan="2"> IC </td> <td> CT </td> <td> CV </td></tr><tr> <td> 극한Ⅰ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> 1.80 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> 0.50/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 극한Ⅱ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> 1.40 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> 0.50/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 극한Ⅲ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> - </td> <td> 1.00 </td> <td> 1.40 </td> <td> - </td> <td> 1.00 </td> <td> 0.50/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 극한Ⅳ -  EH, EV, ES, DW DC만 고려 </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> - </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> 0.50/ 1.20 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 극한Ⅴ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> 1.40 </td> <td> 1.00 </td> <td> 0.40 </td> <td> 1.0 </td> <td> 1.00 </td> <td> 0.50/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 극단상황Ⅰ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> <img src="../../assets/4a184f2200dc29295c779d9e1b260fa2608d8f3d0bf2c0437d7127422824dab6.gif" alt="gamma_EQ`"> </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 극단상황Ⅱ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> 0.50 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td colspan="2"> 1.00 </td> <td> 1.00 </td></tr><tr> <td> 사용Ⅰ </td> <td> 1.00 </td> <td> 1.00 </td> <td> 1.00 </td> <td> 0.30 </td> <td> 1.0 </td> <td> 1.00 </td> <td> 1.00/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 사용Ⅱ </td> <td> 1.00 </td> <td> 1.30 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> 1.00/ 1.20 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 사용Ⅲ </td> <td> 1.00 </td> <td> 0.80 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> 1.00/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 사용IV </td> <td> 1.00 </td> <td> - </td> <td> 1.00 </td> <td> 0.70 </td> <td> - </td> <td> 1.00 </td> <td> 1.00/ 1.20 </td> <td> - </td> <td> 1.0 </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr><tr> <td> 사용V </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> 0.50 </td> <td> - </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td> <td> - </td></tr><tr> <td> 피로 - LL, IM &amp; CF만 고려 </td> <td> - </td> <td> 0.75 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td colspan="2"> - </td> <td> - </td></tr></tbody></table>

<table><caption>표 4.1(철)-1 하중조합과 하중계수 (철도교)</caption><tbody><tr> <td rowspan="2"> 하중           한계상태 하중조합 </td> <td rowspan="2"> DC DD DW EH EV ES EL PS CR SH </td> <td rowspan="2"> LL IM PL LS </td> <td rowspan="2"> WA BP WP </td> <td rowspan="2"> WS </td> <td rowspan="2"> WL </td> <td rowspan="2"> TU </td> <td rowspan="2"> TG </td> <td rowspan="2"> GD SD </td> <td rowspan="2"> CF (LF) </td> <td rowspan="2"> SB LR </td> <td colspan="5"> 이 하중들은 한 번에 한 가지만 고려 </td></tr><tr> <td> EQ </td> <td> IC </td> <td> CT </td> <td> CV </td> <td> DR </td></tr><tr> <td> 극한Ⅰ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> 1.85 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 0.50/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> 1.35 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 극한Ⅱ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> 1.40 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 0.50/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> 1.35 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 극한Ⅲ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> - </td> <td> 1.00 </td> <td> 1.35 </td> <td> - </td> <td> 0.50/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 극한Ⅳ -  EH, EV, ES, DW DC만 고려 </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> - </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 0.50/ 1.20 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 극한Ⅴ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> 1.40 </td> <td> 1.00 </td> <td> 0.70 </td> <td> 1.35 </td> <td> 0.50/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> 1.35 </td> <td> 1.40 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 극단상황Ⅰ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> <img src="../../assets/4a184f2200dc29295c779d9e1b260fa2608d8f3d0bf2c0437d7127422824dab6.gif" alt="gamma_EQ`"> </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 극단상황Ⅱ </td> <td> <img src="../../assets/9033cd20c38ccc7b3a53daaae1a806605a41caa1ae0fd1042f795db9c5c392ae.gif" alt="gamma_p"> </td> <td> 0.50 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> 1.00 </td> <td> 1.00 </td> <td> 1.00 </td> <td> - </td></tr><tr> <td> 극단상황Ⅲ </td> <td> 1.00 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> 1.00 </td></tr><tr> <td> 사용Ⅰ </td> <td> 1.00 </td> <td> 1.00 </td> <td> 1.00 </td> <td> 0.30 </td> <td> 1.0 </td> <td> 1.00/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> 1.00 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 사용Ⅱ </td> <td> 1.00 </td> <td> 1.30 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00/ 1.20 </td> <td> - </td> <td> - </td> <td> 1.30 </td> <td> 1.30 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 사용Ⅲ </td> <td> 1.00 </td> <td> 1.00 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> 1.00/ 1.20 </td> <td> <img src="../../assets/ee6143cef6b95b4f6cbdd5eecbd078ba892df90545d4bc7dc9f192c64a31ab75.gif" alt="gamma_TG"> </td> <td> <img src="../../assets/1bde944cdbc71063783873c7e79582d4714d7170e30dd1bb6e716bbf35cdda96.gif" alt="gamma   _{SD}"> </td> <td> 1.00 </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 사용IV </td> <td> 1.00 </td> <td> - </td> <td> 1.00 </td> <td> 0.70 </td> <td> - </td> <td> 1.00/ 1.20 </td> <td> - </td> <td> 1.0 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 사용V </td> <td> 1.00 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> 0.50 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr><tr> <td> 피로 - LL, IM &amp; CF만 고려 </td> <td> - </td> <td> 1.0 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> 1.0 </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td> <td> - </td></tr></tbody></table>

<table><caption>표 4.1-2 <img src="../../assets/19e7f3e26e1bba4e5656106091a0b3df75b7aa3a96562220938ae6157b05ac1f.gif" alt=" gamma   _{p}">에 관한 하중계수</caption><tbody><tr> <td rowspan="2"> 하중의 종류 </td> <td colspan="2"> 하중계수 </td></tr><tr> <td> 최대 </td> <td> 최소 </td></tr><tr> <td>  DC : 구조부재와 비구조적 부착물 </td> <td> 1.25 1.50(극한한계상태 조합IV에서만) </td> <td> 0.90 </td></tr><tr> <td>  DD : 말뚝부마찰력 </td> <td> 1.80 </td> <td> 0.45 </td></tr><tr> <td>  DW : 포장(도로교), 자갈도상(철도교)과 시설물 </td> <td> 1.50 </td> <td> 0.65 </td></tr><tr> <td>  EH : 수평토압  주동  정지 </td> <td>   1.50 1.35 </td> <td>   0.90 0.90 </td></tr><tr> <td>  EV : 연직토압  전체 안정성  옹벽 및 교대  강성 암거 (예, 콘크리트 박스)  뼈대형 강성구조물 (예, 라멘형)  연성 암거 (예, 파형강관)  박스형 연성 강재암거 </td> <td>   1.00 1.35 1.30 1.35 1.95 1.50 </td> <td>   - 1.00 0.90 0.90 0.90 0.90 </td></tr><tr> <td>  ES : 상재토하중 </td> <td> 1.50 </td> <td> 0.75 </td></tr><tr> <td>  EL : 시공중 발생하는 구속응력 </td> <td> 1.0 </td> <td> 1.0 </td></tr><tr> <td>  PS : 프리스트레스힘  세그멘탈콘크리트교량의 상부, 하부구조  비세그멘탈콘크리트교량 상부구조  비세그멘탈콘크리트교량 하부구조   - <img src="../../assets/cb1e23170cd274b5462f5f308089e6ed7528cc45a16912d18a2afdd383798427.gif" alt="I  _{g}">를 사용하는 경우   - <img src="../../assets/d57571da0c1b6578cf0731ad3c7f421cf09590d253826d4ca92c837074c61788.gif" alt="I  _{effective}">를 사용하는 경우  강재 하부구조 </td> <td colspan="2">   1.0 1.0   0.5 1.0 1.0 </td></tr><tr> <td>  CR, SH : 크리프, 건조수축  세그멘탈콘크리트교량의 상부,하부구조  비세그멘탈콘크리트교량 상부구조  비세그멘탈콘크리트교량 하부구조   - <img src="../../assets/cb1e23170cd274b5462f5f308089e6ed7528cc45a16912d18a2afdd383798427.gif" alt="I  _{g}">를 사용하는 경우   - <img src="../../assets/d57571da0c1b6578cf0731ad3c7f421cf09590d253826d4ca92c837074c61788.gif" alt="I  _{effective}">를 사용하는 경우  강재 하부구조 </td> <td colspan="2">   DC에 대한 <img src="../../assets/26a5ff1dc204df467cddbe56343a105334f0f0b9320eca02a52f55e667d80b35.gif" alt="gamma_p`">사용 1.0   0.5 1.0 1.0 </td></tr></tbody></table>

#### 4.1.2 가설 시 하중에 대한 하중계수

(1) 구조물과 부속물의 중량에 대한 하중계수는 1.25 이상의 값을 택해야 한다.

(2) 발주자에 의해 특별히 제시되지 않은 경우에는 시공하중, 설비하중 그리고 동적효과에 대한 하중계수는 1.5 이상의 값을 택해야 한다. 풍하중에 대한 하중계수 는 1.25 이상의 값이어야 한다. 모든 다른 하중계수들은 1.0을 택한다.

#### 4.1.3 받침인상과 포스트텐션힘을 위한 하중계수

(1) 발주자에 의해 정하지 않았다면, 사용하는 설계인상력을 받침인상위치에 가장 가까운 지점에 발생하는 고정하중에 의한 반력의 1.3배보다 작아서는 안 된다. 받침인상작업 시 교통통제가 이루어지지 않은 경우에는 활하중계수를 곱한 활하중에 의한 반력을 포함하여야한다.

(2) 포스트텐션의 정착부에 대한 설계력은 최대 긴장력의 1.2배를 택한다.

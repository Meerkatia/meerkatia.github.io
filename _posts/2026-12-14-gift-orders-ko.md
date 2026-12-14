---
layout: post
project: de-arsenal
project_name: de arsenal · libra
lang: ko
date: 2026-12-14 09:00:00 +0900
permalink: /ko/projects/de-arsenal/blog/gift-orders/
alt: /projects/de-arsenal/blog/gift-orders/
title: "매출도 고객별 합계도 맞았다. 그런데 주문 두 건의 주인이 바뀌었다"
description: "선물 주문에서 구매자와 수령인을 바꿔 봤습니다. arche로 변경 경로를 추적하고 fons와 Libra로 주문별 차이를 확인했습니다."
---

Ada가 Ben에게 20달러짜리 선물을 보냈습니다. Ben도 Ada에게 20달러짜리 선물을 보냈습니다. 두 사람의 구매 내역을 서로 바꿔 적으면 매출 보고서에서 알아챌 수 있을까요?

직접 해봤습니다. **고객별 구매액을 한 행씩 비교해도 차이는 0건이었습니다.** 같은 주문을 주문 번호로 비교하자 두 건이 달랐습니다.

## 고객을 누구로 볼 것인가

이번 실험에서 구매 실적은 돈을 낸 사람에게 쌓입니다. 배송지 기준으로 보고서를 만든다면 수령인이 맞을 수도 있습니다. 그래서 채점 기준부터 정했습니다. 주문마다 고객 ID가 구매자와 일치해야 합니다.

기존 [SQL 예제](/ko/impact/)에서 주문, 고객 집계, 보고서 뷰를 가져와 한 줄을 바꿨습니다.

```diff
- buyer AS customer_id,
+ recipient AS customer_id,
```

Ada가 자신을 위해 쓴 100달러와 Ben이 자신을 위해 쓴 60달러는 고정했습니다. 여기에 두 사람이 서로 보낸 선물만 바꿔 넣었습니다.

| 선물 금액 (Ada → Ben / Ben → Ada) | 총매출 | 고객별 차이 | 주문별 차이 |
|---|---:|---:|---:|
| 선물 없음 | $160 | 0/2 | 0/2 |
| $20 / $20 | $200 | 0/2 | 2/4 |
| $30 / $10 | $200 | 2/2 | 2/4 |

분모는 비교한 행 수입니다. 세 경우 모두 변경 전후의 총매출은 같았습니다.

## 어떤 검사가 무엇을 놓쳤나

**arche로 리뷰할 파일을 좁혔습니다.** Git 커밋 두 개를 비교하자 다음 경로가 나왔습니다.

```text
orders.customer_id
  → customer.customer_id
  → reporting.account
```

영향 목록에 구매액인 `reporting.value`는 없었습니다. 금액을 더하는 식은 그대로지만 어느 고객에게 더할지가 바뀌었습니다. 마지막 실험에서 Ada의 구매액은 130달러에서 110달러로, Ben은 70달러에서 90달러로 바뀌었습니다. 집계 기준이 바뀐 리뷰라면 금액도 같이 봐야 합니다.

**fons로 선물 주문만 꺼냈습니다.** 아래 쿼리를 세 CSV에 똑같이 실행했습니다.

```sql
SELECT buyer, recipient, price
FROM sales
WHERE buyer <> recipient
ORDER BY buyer
```

가운데 실험에서 돌아온 두 줄입니다.

```text
Ada,Ben,20
Ben,Ada,20
```

고객별 집계에서는 두 사람 모두 20달러를 잃고 다시 20달러를 얻습니다. Ada의 120달러와 Ben의 80달러만 남은 보고서로는 어떤 주문이 바뀌었는지 복원할 수 없습니다.

**Libra로 비교 단위를 바꿨습니다.** 먼저 최종 보고서에서 `account`를 키로 잡았습니다. 다음에는 집계 직전으로 돌아가 주문 번호를 남긴 쿼리 두 개를 비교했습니다.

```sql
SELECT order_id, buyer AS customer_id, price FROM raw_orders;
-- 변경안
SELECT order_id, recipient AS customer_id, price FROM raw_orders;
```

같은 금액을 주고받은 경우에도 `order_id`로 맞춰 보니 `customer_id`가 두 행에서 달랐습니다. 최종 보고서에는 주문 번호가 없어서 비교 옵션만 바꿔서는 이 결과를 얻을 수 없습니다.

## 이 PR에 남길 코멘트

> 구매 실적은 결제한 사람 기준입니다. 선물 주문 두 건이 수령인에게 넘어갑니다. 구매자 기준을 유지하고 배송 보고서에 필요한 수령인은 별도 컬럼으로 남겨 주세요. 서로 같은 금액을 선물한 두 주문을 회귀 테스트에 추가하면 좋겠습니다.

Claude Code나 Codex에서 스킬을 설치했다면 다음처럼 요청해 볼 수 있습니다.

> arche로 고객 ID가 바뀐 뒤 어떤 집계에 쓰이는지 찾아줘. fons로 구매자와 수령인이 다른 주문 수를 확인하고, Libra로 변경 전후를 고객별 합계와 주문별 구매자 두 수준에서 비교해 줘. 비교할 키가 없으면 어느 단계에서 사라지는지 알려줘. 원본은 수정하지 마.

## 재현과 한계

합성 주문을 최대 네 건씩 사용했습니다. fons 0.6.0은 CSV를 읽었고 de-libra 1.5.1은 같은 행을 담은 SQLite에서 실행했습니다. arche는 커밋 `ca577e9`의 스크립트를 썼습니다. 전체 실험을 두 번 실행해 JSON 파일이 바이트 단위로 일치하는 것을 확인했습니다.

세 도구는 로컬에서 각각 실행했습니다. 위 요청문은 사용 예시입니다. 에이전트의 자율 수행 능력, 모델 비용, 운영 DB 성능은 측정하지 않았습니다. 선물 주문이 없는 첫 데이터에서는 주문별 비교도 오류를 드러내지 못했습니다. 테스트 데이터에 구매자와 수령인이 다른 주문을 남겨 두는 이유입니다.

[재현 코드와 실행 방법](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/gifts) · [실측 JSON](https://github.com/Meerkatia/meerkatia.github.io/blob/main/_demo/gifts/results.json)

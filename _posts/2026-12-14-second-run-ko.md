---
layout: post
series: field
lang: "ko"
project: "de-arsenal"
project_name: "de arsenal"
title: "주문 CSV를 두 번 처리해도 매출은 159.49달러였다"
permalink: "/ko/projects/de-arsenal/blog/second-run/"
alt: "/projects/de-arsenal/blog/second-run/"
date: "2026-12-14 10:03:00 +0900"
description: "de arsenal의 주문 예제에서 원본 중복을 제거한 뒤, 출력 폴더를 비우지 않고 다시 실행했습니다."
---

de arsenal 1.5.1에 포함된 csv-cleanup 예제로 같은 폴더에서 작업을 연달아 두 번 실행했습니다. 중간에 출력 폴더를 비우지 않았습니다.

## 첫 실행에서 사라진 17달러

| 확인 시점 | 행 | 고유 주문 | 합계 |
|---|---:|---:|---:|
| 원본 CSV | 4 | 3 | $176.49 |
| 첫 실행 후 | 3 | 3 | $159.49 |
| 두 번째 실행 후 | 3 | 3 | $159.49 |

원본에는 Bob의 17달러 주문이 같은 번호로 두 번 들어 있습니다. 첫 실행에서는 중복이 빠졌습니다. 두 번째 실행 뒤에도 출력 폴더 전체를 읽은 결과는 세 행이었습니다.

여기에는 서로 다른 검사가 두 개 있습니다. 첫 번째는 원본에 섞인 중복을 처리했는가, 두 번째는 이미 처리한 입력이 결과에 또 쌓였는가입니다. 원본을 그대로 덮어쓰기만 해도 두 번째 검사는 통과할 수 있습니다. 그래서 1회차와 2회차가 같은지만 보면 첫 번째 버그를 놓칩니다.

## 완료 메시지 대신 확인한 값

DuckDB로 두 번 모두 아래 집계를 읽었습니다. 합계는 센트 단위로 기록했습니다.

```sql
SELECT COUNT(*), COUNT(DISTINCT id),
       CAST(ROUND(SUM(amount) * 100) AS BIGINT)
FROM 'data/clean/*.parquet'
```

이 예제의 한 행은 주문 한 건입니다. 상품별 행이라면 한 주문에 여러 줄이 있어도 정상입니다. 그 경우에는 주문 번호와 품목 번호를 함께 확인해야 합니다.

이번 결과가 보장하는 범위는 동일한 입력으로 정상 종료한 두 번의 실행에서 위 세 값이 같았다는 데까지입니다. 쓰는 도중 프로세스가 죽거나, 같은 주문의 수정본이 늦게 도착하거나, 외부 결제 요청을 다시 보내는 경우는 실험하지 않았습니다.

[실행 코드와 결과](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field) · [같은 주문을 고객별로만 비교했을 때 놓친 오류](/ko/projects/de-arsenal/blog/gift-orders/)

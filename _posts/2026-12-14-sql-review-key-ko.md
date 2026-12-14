---
layout: "post"
lang: "ko"
project: "arche"
project_name: "arche"
title: "Claude Code가 SQL 한 줄을 리뷰한다면, 어디까지 찾아야 할까?"
permalink: "/ko/projects/arche/blog/sql-review-key/"
alt: "/projects/arche/blog/sql-review-key/"
date: "2026-12-14 10:05:00 +0900"
description: "할인 쿠폰을 매출에 반영하는 PR입니다. 주문 화면은 120달러에서 100달러로 잘 바뀌었습니다. 리뷰에 “계산이 맞습니다”라고만 달리면 승인하시겠어요?"
---

할인 쿠폰을 매출에 반영하는 PR입니다. 주문 화면은 120달러에서 100달러로 잘 바뀌었습니다. 리뷰에 “계산이 맞습니다”라고만 달리면 승인하시겠어요?

```diff
- price AS amount
+ price - discount AS amount
```

## 리뷰어에게 먼저 줘 볼 문제

[SQL 파일 다섯 개](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/impact)만 새 폴더에 복사한 뒤 아래 질문을 보내 보세요. 정답이 들어 있는 실험 스크립트와 이 글은 빼 둡니다.

> orders.sql에서 amount를 위와 같이 바꾸려고 해. 이 값을 이어받는 컬럼과 경로를 전부 적고, 머지 전에 확인할 사항을 하나 알려줘. 파일은 수정하지 마.

## 채점할 때 보고서 이름만 세지 않는 이유

arche로 변경 전후 커밋을 분석했습니다. 금액을 이어받은 컬럼은 네 개였습니다.

| 중간 집계 | 최종 보고서 |
|---|---|
| revenue.total | dashboard.sales |
| customer.spend | reporting.value |

최종 보고서 두 개만 적으면 수정의 범위는 알 수 있습니다. 하지만 합계를 어디서 계산하는지 빠집니다. 반대로 위 네 개에 고객 ID까지 넣었다면 틀린 후보를 하나 보탠 셈입니다. 네 개를 모두 찾은 답도 이 경우 정밀도는 4/5입니다.

같은 파일에서 이번에는 금액을 그대로 두고 지역 코드만 소문자로 바꿨습니다. arche의 목록에는 revenue.region과 dashboard.label만 남았습니다. 에이전트가 매번 모든 보고서를 나열하는지 가려낼 대조 문제입니다.

## 제가 승인 전에 묻고 싶은 한 가지

“지역 매출과 고객 구매 실적 모두 할인 후 금액으로 집계하나요?” 두 지표의 정의가 다르면 공통 컬럼을 고치는 순간 한쪽이 틀립니다. 경로를 다 맞힌 답에도 이 질문을 따로 채점하는 이유입니다.

이번에 실행한 것은 arche의 정적 분석입니다. Claude Code의 스킬 유무별 점수는 아직 없습니다. [채점표와 동일 프롬프트](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field)를 먼저 공개합니다. [보고서 값이 어떻게 바뀌는지 직접 확인하기](/ko/impact/)

---

**실험 노트 여섯 편**

1. Claude Code가 SQL 한 줄을 리뷰한다면, 어디까지 찾아야 할까?
2. [같은 이메일인데 컬럼 이름을 바꾸자 그대로 보였다](/ko/projects/fons/blog/email-column/)
3. [매출 집계를 두 번 돌리면 매출도 두 배가 될까?](/ko/projects/de-arsenal/blog/second-run/)
4. [출시 보류 62건이 32건으로 줄었다. 앱은 그대로였다](/ko/projects/guardmeerkat/blog/release-verdicts/)
5. [Claude Code와 Codex에 같은 스킬을 설치했을까?](/ko/projects/arche/blog/same-skill/)
6. [모델 비용은 1.75달러 줄었다. 검토 시간이 2분 늘었다면?](/ko/projects/fons/blog/cost-per-answer/)

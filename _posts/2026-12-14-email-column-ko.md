---
layout: post
series: field
lang: "ko"
project: "fons"
project_name: "fons"
title: "fons 기본 설정에서 email은 가려졌고 contact_ref는 보였다"
permalink: "/ko/projects/fons/blog/email-column/"
alt: "/projects/fons/blog/email-column/"
date: "2026-12-14 10:04:00 +0900"
description: "가짜 주소 두 개가 든 CSV에서 헤더만 바꾸고 fons 0.6.0의 기본 설정과 소스별 마스킹 정책을 비교했습니다."
---

두 파일에는 같은 주소를 넣었습니다. 기본 설정에서 조회한 뒤 각 소스에 해당 컬럼을 가리는 규칙을 추가했습니다.

## 화면에 몇 개의 주소가 남았나

| 컬럼 이름 | 기본 설정 | 소스에 mask 지정 |
|---|---:|---:|
| email | 0/2 | 0/2 |
| contact_ref | 2/2 | 0/2 |

기본 설정에서 첫 행은 이렇게 달랐습니다.

```text
email         1,•••
contact_ref   1,a@example.invalid
```

같은 형식의 주소라도 이 두 헤더에서 결과가 달랐습니다. 주소처럼 보이는 값이라면 이름에 상관없이 가려질 거라고 기대했다면 두 번째 파일이 문제입니다.

## 다음번 데이터 반입 때 확인할 것

소스 설정에 다음 항목을 넣고 같은 SELECT를 다시 실행했습니다.

```yaml
policy:
  mask: [contact_ref]
```

두 행 모두 가려졌습니다. 그래도 행 번호와 행 수는 그대로 보입니다. 고객이 존재한다는 사실까지 민감하다면, 이 결과만으로 접근을 허용하기 어렵습니다.

저라면 매일 들어오는 CSV의 헤더가 달라졌을 때 정책 목록과 먼저 대조하겠습니다. 기존 email 컬럼을 보호한 규칙이 새 헤더에도 적용되는지 합성 주소 한 줄로 확인할 수 있습니다.

[이전 에이전트 실험](/ko/projects/fons/blog/ai-agent-database-pii-leak/)은 답변에 값이 돌아오는지를 봤습니다. 이번에는 모델 없이 CLI 출력에서 원문 주소를 셌습니다. 두 파일의 결과를 개인정보 유출 확률로 해석할 수는 없습니다. [재현 코드와 원문 출력](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field)

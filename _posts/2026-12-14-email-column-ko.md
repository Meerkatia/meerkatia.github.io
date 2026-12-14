---
layout: "post"
lang: "ko"
project: "fons"
project_name: "fons"
title: "같은 이메일인데 컬럼 이름을 바꾸자 그대로 보였다"
permalink: "/ko/projects/fons/blog/email-column/"
alt: "/projects/fons/blog/email-column/"
date: "2026-12-14 10:04:00 +0900"
description: "고객지원용 CSV 두 개를 만들었습니다. 데이터는 같고 헤더 하나만 다릅니다. 한쪽은 email, 다른 쪽은 contact_ref입니다. 두 파일에 가짜 주소 두 개를 넣고 fons 0.6.0에서 각각 읽었습니다."
---

고객지원용 CSV 두 개를 만들었습니다. 데이터는 같고 헤더 하나만 다릅니다. 한쪽은 email, 다른 쪽은 contact_ref입니다. 두 파일에 가짜 주소 두 개를 넣고 fons 0.6.0에서 각각 읽었습니다.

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

---

**실험 노트 여섯 편**

1. [Claude Code가 SQL 한 줄을 리뷰한다면, 어디까지 찾아야 할까?](/ko/projects/arche/blog/sql-review-key/)
2. 같은 이메일인데 컬럼 이름을 바꾸자 그대로 보였다
3. [매출 집계를 두 번 돌리면 매출도 두 배가 될까?](/ko/projects/de-arsenal/blog/second-run/)
4. [출시 보류 62건이 32건으로 줄었다. 앱은 그대로였다](/ko/projects/guardmeerkat/blog/release-verdicts/)
5. [Claude Code와 Codex에 같은 스킬을 설치했을까?](/ko/projects/arche/blog/same-skill/)
6. [모델 비용은 1.75달러 줄었다. 검토 시간이 2분 늘었다면?](/ko/projects/fons/blog/cost-per-answer/)

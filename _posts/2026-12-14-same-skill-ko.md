---
layout: "post"
lang: "ko"
project: "arche"
project_name: "arche"
title: "Claude Code와 Codex에 같은 스킬을 설치했을까?"
permalink: "/ko/projects/arche/blog/same-skill/"
alt: "/projects/arche/blog/same-skill/"
date: "2026-12-14 10:01:00 +0900"
description: "두 에이전트에게 같은 일을 시켜 보기 전에 설치 파일부터 열었습니다. 이름이 같은 플러그인 네 개 중 하나는 첫 화면에서 에이전트가 고를 수 있는 작업의 수부터 달랐습니다."
---

두 에이전트에게 같은 일을 시켜 보기 전에 설치 파일부터 열었습니다. 이름이 같은 플러그인 네 개 중 하나는 첫 화면에서 에이전트가 고를 수 있는 작업의 수부터 달랐습니다.

## 설치 경로를 따라가 보니

[마켓플레이스의 한 시점](https://github.com/Meerkatia/skills/tree/219f26c6f27d37ed7fb47bbdb12dc3f68dddfa60)을 고정했습니다. Claude Code 쪽은 각 제품의 지정 커밋을, Codex 쪽은 마켓플레이스에 포함된 플러그인을 읽었습니다. 각 skills 폴더 아래의 SKILL.md를 찾아 파일 원문의 SHA-256을 비교했습니다.

| 제품 | Claude Code | Codex | 지침 파일 일치 |
|---|---:|---:|---|
| arche | 1 | 1 | 예 |
| fons | 1 | 1 | 예 |
| de arsenal | 12 | 1 | 아니요 |
| guardmeerkat | 1 | 1 | 예 |

숫자는 지침 파일 수입니다. 모델이 한 번에 읽은 파일 수나 토큰 수는 알 수 없습니다. de arsenal의 Claude Code 패키지에는 ingest, transform 같은 작업별 지침이 있고 Codex에는 통합 진입점이 있습니다. Codex가 기능 열한 개를 잃었다는 뜻도 아닙니다.

## 정확도를 비교할 때 이 차이가 왜 중요한가

“멈춘 매출 집계를 복구해 줘”라는 요청에 실패했다고 합시다. 작업에 맞는 지침을 찾지 못한 것인지, 지침을 읽었지만 잘못 실행했는지에 따라 고칠 곳이 다릅니다. 기본 설치 제품을 비교한다면 이 차이까지 결과에 포함됩니다. 모델의 문제 해결력을 비교하려면 전달할 지침과 실행 도구부터 맞춰야 합니다.

첫 비교 과제로는 파일이 일치한 arche를 골랐습니다. [다섯 SQL 파일 문제](/ko/projects/arche/blog/sql-review-key/)를 새 세션마다 한 번씩 줍니다. 두 에이전트에서 각각 스킬을 뺀 조건과 넣은 조건을 세 번씩, 총 12회 계획입니다. 실제로 스킬을 호출했는지 기록하고 정답 컬럼, 두 경로, 업무 기준 확인을 따로 채점합니다.

현재 Claude Code 인증을 사용할 수 없어 대결 점수는 비워 뒀습니다. 이번에 확인한 것은 배포 파일입니다. 지침이 같아도 도구 권한, 훅, 모델과 컨텍스트는 달라질 수 있습니다.

[파일별 해시와 채점 절차](https://github.com/Meerkatia/meerkatia.github.io/tree/main/_demo/field)

---

**실험 노트 여섯 편**

1. [Claude Code가 SQL 한 줄을 리뷰한다면, 어디까지 찾아야 할까?](/ko/projects/arche/blog/sql-review-key/)
2. [같은 이메일인데 컬럼 이름을 바꾸자 그대로 보였다](/ko/projects/fons/blog/email-column/)
3. [매출 집계를 두 번 돌리면 매출도 두 배가 될까?](/ko/projects/de-arsenal/blog/second-run/)
4. [출시 보류 62건이 32건으로 줄었다. 앱은 그대로였다](/ko/projects/guardmeerkat/blog/release-verdicts/)
5. Claude Code와 Codex에 같은 스킬을 설치했을까?
6. [모델 비용은 1.75달러 줄었다. 검토 시간이 2분 늘었다면?](/ko/projects/fons/blog/cost-per-answer/)

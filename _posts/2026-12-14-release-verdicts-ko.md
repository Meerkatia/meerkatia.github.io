---
layout: "post"
lang: "ko"
project: "guardmeerkat"
project_name: "guardmeerkat"
title: "출시 보류 62건이 32건으로 줄었다. 앱은 그대로였다"
permalink: "/ko/projects/guardmeerkat/blog/release-verdicts/"
alt: "/projects/guardmeerkat/blog/release-verdicts/"
date: "2026-12-14 10:02:00 +0900"
description: "출시 전 검사에서 어제 걸렸던 앱이 오늘 통과했습니다. 개발자는 코드를 한 줄도 고치지 않았습니다. 이 경우 어느 쪽을 믿어야 할까요?"
---

출시 전 검사에서 어제 걸렸던 앱이 오늘 통과했습니다. 개발자는 코드를 한 줄도 고치지 않았습니다. 이 경우 어느 쪽을 믿어야 할까요?

guardmeerkat의 [두 번째 평가 기록](https://github.com/Meerkatia/guardmeerkat/blob/160813e43247ed7a5bf38e7e10877226613c5b43/benchmark/NOTES.md)을 다시 읽었습니다. 같은 공개 저장소 400개를 두고 검사 규칙을 고치자 출시 보류 판정이 30건 줄었습니다.

| 검사 시점 | 보류 판정 | 전체에서 차지하는 비율 |
|---|---:|---:|
| v0.1.0 | 62건 | 15.5% |
| 규칙 수정 후 | 32건 | 8.0% |

## 경고를 받은 사람이 확인해야 할 것

가령 “로그인한 사용자라면 누구나 쓸 수 있다”는 문구가 있다고 합시다. 누구나 가입할 수 있는 고객 서비스와, 관리자가 직원만 초대하는 사내 도구에서 같은 문구가 뜻하는 범위는 다릅니다.

검토자가 로그인한 계정의 범위를 확인해야 했던 11건 중 8건에는 가입 흐름이 코드에 보였습니다. 나머지 3건은 저장소에 없는 설정을 확인해야 했습니다. 이런 경우 리뷰 댓글에는 확인할 설정과 담당자를 남기는 편이 단정적인 판정보다 쓸모 있습니다.

## 32건을 그대로 사고 건수로 읽을 수 없는 이유

수정 후에도 두 건은 판단이 불명확했습니다. 반대로 보류되지 않은 368건을 모두 사람이 검증한 것도 아닙니다. 경고가 줄어든 만큼 실제 위험이 줄었다거나, 검사에 통과한 앱은 안전하다고 말할 근거가 없습니다.

이 표본은 2026년 6월부터 11월 사이에 30일을 뽑아 공개 TypeScript 저장소 중 Supabase 검색에 걸린 후보에서 추렸습니다. 검사기가 Supabase 앱으로 인식한 것은 351개였습니다. 400개 모두 AI가 만들었다는 증거는 없습니다.

한 사람이 코드를 검토했고 운영 서비스는 테스트하지 않았습니다. 같은 표본으로 규칙을 손본 뒤 다시 측정했으므로 새 프로젝트에서의 성능은 별도로 봐야 합니다. 다음 평가에서는 처음 보는 앱을 따로 남겨 두고 통과한 사례도 표본 검토해야 놓친 문제를 셀 수 있습니다.

[원 평가 기록과 표본의 한계](https://github.com/Meerkatia/guardmeerkat/blob/160813e43247ed7a5bf38e7e10877226613c5b43/benchmark/NOTES.md) · [출시 전 리뷰 요청 예시](/ko/play/guardmeerkat/)

---

**실험 노트 여섯 편**

1. [Claude Code가 SQL 한 줄을 리뷰한다면, 어디까지 찾아야 할까?](/ko/projects/arche/blog/sql-review-key/)
2. [같은 이메일인데 컬럼 이름을 바꾸자 그대로 보였다](/ko/projects/fons/blog/email-column/)
3. [매출 집계를 두 번 돌리면 매출도 두 배가 될까?](/ko/projects/de-arsenal/blog/second-run/)
4. 출시 보류 62건이 32건으로 줄었다. 앱은 그대로였다
5. [Claude Code와 Codex에 같은 스킬을 설치했을까?](/ko/projects/arche/blog/same-skill/)
6. [모델 비용은 1.75달러 줄었다. 검토 시간이 2분 늘었다면?](/ko/projects/fons/blog/cost-per-answer/)

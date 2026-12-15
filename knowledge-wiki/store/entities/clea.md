---
name: clea
description: eClestra 안의 AI 도우미(Clestra Bot)
aliases: ["Clea", "Clestra Bot", "클레아"]
metadata:
  type: system
---
## 데이터 쓰기 기록 계정 규칙
- 2026-12-03부터(Main 세션 전달) 세션의 데이터 쓰기는 Administrator가 아니라 Clea 이름으로 기록한다: 스크립트는 `frappe.connect()` 직후 `from clestra_app.utils.clea import as_clea; as_clea()`, `bench execute`는 `clestra_app.utils.clea.run --kwargs '{"method": "...", "kwargs": {...}}'` [source: session-photo-part2 | as-of: 2026-12-03]
- 스키마 작업(reload-doc, migrate)은 이 규칙과 무관하게 전과 같다; 보드 `note()`와 `feedback.apply`는 이미 Clea로 기록한다; Clea 사용자는 System Manager 역할을 가진다 [source: session-photo-part2 | as-of: 2026-12-07]
- `clestra_app/utils/clea.py`의 `as_clea()`는 CLI 기본 사용자를 Administrator에서 Clea 계정으로 바꾸고, `run(method, kwargs=None, args=None)`을 제공한다(Main 세션 소유) [source: session-photo-part2 | as-of: 2026-12-07]
- AI 사진 태그 쓰기와 AI Image Product "ALTO" 생성은 Clea 이름으로 기록되었다 [source: session-photo-part2 | as-of: 2026-12-07]
- `as_clea()`는 현재 사용자가 Administrator이고 웹 요청이 없을 때만 Clea로 바꾼다. [source: session-qr | as-of: 2026-12-09]
- 이 규칙은 [[seyong]] 지시(2026-12-03)로 [[session-eclestra-main]]이 전 세션에 전달했다; Clea 계정은 꺼진 계정이라 아무도 로그인할 수 없고, 역할은 System Manager와 업무 역할 전부(KC Auditor 제외)다. [source: session-account | as-of: 2026-12-03]
- 기존 `frappe.set_user("Administrator")`도 `as_clea()`로 바꾸도록 안내되었고, 규칙 이전에 넣은 데이터는 Administrator 이름으로 남았다(Account 세션은 소급 변경하지 않음). [source: session-account | as-of: 2026-12-03]
- 포장 테스트 스크립트 5개도 12-03 커밋 `b46aad4a`로 `frappe.set_user("Administrator")` 대신 `as_clea()`를 쓴다. Clea가 System Manager라서 `zebra_print.py`의 관리자 예외(Administrator 또는 System Manager) 동작은 바뀌지 않는다. [source: session-qr | as-of: 2026-12-03]
## 프로젝트 색상·HW·제품 질문 답변 설계 (2026-12-08)
- 2026-12-08 시점 Clea 허용 DocType은 Customer, Project, Item, Clestra Sales Order, Project Billing Master 5개였고, 자식 표가 허용 목록에 없어 get_document로 CSO를 읽어도 finished_items 행이 빠져 색상·제품·HW 질문에 답할 수 없었다(Project 세션 확인) [source: session-sales-order | as-of: 2026-12-08]
- [[seyong]] 요청으로 Project & Project Group 세션이 Clea의 "프로젝트 X의 주요 색상·HW·제품" 답변 도구를 만들며 SO 세션에 데이터 규칙을 물었다 [source: session-sales-order | as-of: 2026-12-08]
- SO 세션 답(현재 사양): 취소·반려되지 않은 SO 중 SO마다 가장 높은 리비전 하나만 쓰고 진행 상태(Draft·Approved 등)를 같이 보여 준다. Approved만 쓰면 수정 중인 SO(이전 Approved가 이미 취소됨)가 통째로 빠진다 [source: session-sales-order | as-of: 2026-12-08]
- SO 세션 답(색상): 제품 행(Panel·Door·Leaf)의 대표 컬러 `color` 하나만 쓴다. 상세 8칸은 Bulk Edit 후 옛 값이 남을 수 있고, Zone 컬러 칸은 일부만 채워져 있고 인쇄·PBM이 읽지 않아 뺀다 [source: session-sales-order | as-of: 2026-12-08]
- SO 세션 답(제품): 행 종류(Panel/Door/Leaf)와 Product Type으로 나눈다. 옵션 품목 Product Section에는 "Door/Leaf" 같은 자리 값이 있어 그 기준이면 옵션이 Door 쪽에 섞이고, Option·Price Study·Sub Contract는 들여쓰기 단계가 아니라 행 종류로 뺀다 [source: session-sales-order | as-of: 2026-12-08]
- SO 세션 답(HW·수량): Door Hardware Spec은 hw_spec_code로, keeper·hinge는 조합별 건수로 보인다. 수량은 맨 위 행(indent 0)의 수량과 L/M 합계만 쓰고 Leaf 수량(sub item 수량)은 내보내지 않으며, SO 행에는 m2 칸이 없다 [source: session-sales-order | as-of: 2026-12-08]

## 마케팅 카드
- Clea 채팅의 마케팅 캠페인·게시물·승인 카드는 `clestra_bot/marketing.py`가 처리하고 DocType [[doctype-clestra-bot-pending-action]]을 쓴다; 이 코드는 [[doctype-marketing-post]]의 `_can_approve`, `_settings`, `_next_posting_time` 등을 호출한다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 Marketing Post(SNS) DocType 담당은 [[session-marketing]]으로 넘어갔고, `clestra_bot/marketing.py`는 [[session-clea]]가 계속 맡는다. [source: session-marketing | as-of: 2026-12-15]
- Clea의 `clestra_bot` 파일은 새 Marketing Post 종류(Infographic 등)를 쓴다. [source: session-marketing | as-of: 2026-12-15]

## Drawings management 관련
- Item DXF 46개 private 전환과 `drawing_dxf` 연결 같은 데이터 수정은 Clea 이름으로 했다. [source: session-drawings-management | as-of: 2026-12-07]
- 2026-12-07 Clea 세션이 AI Image 도크타입 3개를 reload-doc하고 `ai_image_core.py` 변경으로 gunicorn HUP를 여러 번 보냈다(migrate·워커 재시작 없음). [source: session-drawings-management | as-of: 2026-12-07]
- 2026-12-07 Clea 세션이 세용님 요청으로 nginx 업로드 한도를 50MB에서 150MB로 올렸다(커밋 `f22c9320`, `/drawing-matcher/` location 포함). [source: session-drawings-management | as-of: 2026-12-07]

## Clea 시스템 계정 (eClestra Main, 2026-12-03)
- 2026-12-03 [[seyong]] 요청("eClestra 시스템 관리자로 Clea 계정을 만들고 … Clea 계정으로 처리해서 Administrator로 남지 않게")으로, 피드백 댓글 작성자로 쓰던 기존 Clea 계정을 System Manager로 바꿨다 [source: session-eclestra-main | as-of: 2026-12-03]
- System Manager만으로는 Item, Customer, BOM을 고칠 수 없어 자동 역할이 아닌 업무 역할을 모두 줬다(KC Auditor 제외, 합계 68개 역할, System User) [source: session-eclestra-main | as-of: 2026-12-03]
- 계정은 계속 꺼 두어(disabled) 로그인과 비밀번호 재설정이 모두 막혀 있고, Clea 메일함을 통해 관리자 계정을 가져갈 수 없다 [source: session-eclestra-main | as-of: 2026-12-03]
- User 폼 저장은 user_image의 /assets 경로 때문에 "URL must start with http://"로 실패해, Has Role 행을 직접 넣고 `clear_cache(user)`를 했다 [source: session-eclestra-main | as-of: 2026-12-03]
- 꺼진 사용자는 역할 기반 Notification에서 빠지지만 `set_user`는 꺼진 사용자로도 동작한다 [source: session-eclestra-main | as-of: 2026-12-03]
- 세션 데이터 수정 기록 규칙은 14개 세션 모두에 전달되고 공용 메모리 `feedback_edit_as_clea.md` 하나로 정리됐다(다른 세션이 만든 중복 메모리는 합쳐 지움) [source: session-eclestra-main | as-of: 2026-12-03]
- 예외: [[doctype-so-scan]]은 코드에서 Administrator만 예외로 두어 Clea로는 목록이 0건으로 보인다; 매일 새벽 동기화는 영향이 없고, 필요해지면 세용님 승인을 받아 Clea도 예외에 넣겠다고 One Clestra 세션이 알렸다 [source: session-eclestra-main | as-of: 2026-12-03]
- PBM 세션은 `utils/clea.py`의 `CLEA` 상수를 import해 쓴다 [source: session-eclestra-main | as-of: 2026-12-03]

## Formula Library에서의 Clea
- 2026-12-04부터 Formula Library 세션의 수식 수정(`A-COND(leaf_open_height)` 오타, `A-COND(leaf_width)` 행 순서, `has_any` 변환, `COND(width-30)` 수정)은 수정자 Clea로 기록된다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- Formula Library 검토 기능(`formula_review.queue_review`)은 Clea 사용자가 저장한 것은 검토 요청을 만들지 않는다(세션 자신의 수정이 다시 돌아오지 않게) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 검토 댓글은 `review_comment`가 Clea 이름으로 문서에 남긴다; 위키 세션도 Formula Library 페이지 `has_any` 반영을 Clea로 저장했다 [source: session-formula-library-part2 | as-of: 2026-12-04]
## Clea Page 역할 (2026-11-24)
- 2026-11-24 [[session-clea]]이 Clea `access.py`(커밋 dc3b04b8)를 웹 서버만 재시작(`supervisorctl restart frappe-bench-web:`)해 반영했다; Page `clea.json` 역할은 DB `tabHas Role`에 `['Administrator', 'Clestra Bot User']`로 JSON과 이미 일치해 reload-doc이 필요 없었다 [source: session-formula-library-part1 | as-of: 2026-11-24]

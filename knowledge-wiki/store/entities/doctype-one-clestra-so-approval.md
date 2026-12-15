---
name: doctype-one-clestra-so-approval
description: One Clestra SO Approval. One Clestra SO 결재 행(결재 종류·순서·직원 코드·결재자·승인·서명)
aliases: ["One Clestra SO Approval"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO Approval`는 One Clestra 모듈(폴더 `one_clestra`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 9개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: appr_type:Data, seq:Int, ehr_cd:Data, approver:Data, appr_flag:Data, chk_dt:Data, cmpl_flag:Data, appr_no:Data, signature:Attach Image [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-one-clestra-so]](`approvals`) [source: repo-doctypes | as-of: 2026-12-14]

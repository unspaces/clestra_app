---
name: doctype-job-id
description: Job ID DocType
aliases: ["Job ID DocType"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Job ID`는 Clestra Project 모듈(폴더 `clestra_project`)의 커스텀 DocType이고 필드는 `job_id`(Data) 하나뿐이며 이름도 그 값이다(autoname `field:job_id`) [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Employee, Manufacturing Manager, Manufacturing User, Sales Manager, Sales Master Manager, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- Job ID 번호 체계는 [[code-job-id]]; 다른 커스텀 DocType들은 job_id를 Link가 아니라 Data 필드로 둔다(예: [[doctype-clestra-sales-order]], [[doctype-project-group]], [[doctype-project-billing-master]], [[doctype-service-request]]) [source: repo-doctypes | as-of: 2026-12-14]

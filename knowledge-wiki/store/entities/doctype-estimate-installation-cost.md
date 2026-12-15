---
name: doctype-estimate-installation-cost
description: Estimate Installation Cost. 설치 그룹별 설치·해체·재설치 단가(수도권 Metro / 지방 Regional)
aliases: ["Estimate Installation Cost"]
metadata:
  type: doctype
---
## DocType 정의
- `Estimate Installation Cost`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `format:EST-INST-{install_group}-{YY}-{MM}` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 10개; 필수(*): `install_group` [source: repo-doctypes | as-of: 2026-12-14]
- Table MultiSelect `items` ("Items") → [[doctype-estimate-installation-cost-item]] (자식 표 필드 1개, Link 대상 [[doctype-item]]) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: install_group:Data, item_code:Data, metro_new_inst:Currency, metro_dismantle:Currency, metro_reinst:Currency, reg_new_inst:Currency, reg_dismantle:Currency, reg_reinst:Currency, remark:Small Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 단가 칸: Metro New Inst. / Metro Dismantle / Metro Reinstall / Regional New Inst. / Regional Dismantle / Regional Reinstall [source: repo-doctypes | as-of: 2026-12-14]
- 대상 품목은 Estimate Installation Cost Item Table MultiSelect이고, 매칭 안 된 옛 코드는 `item_code`("Unmatched Legacy Codes")에 텍스트로 둔다 [source: repo-doctypes | as-of: 2026-12-14]

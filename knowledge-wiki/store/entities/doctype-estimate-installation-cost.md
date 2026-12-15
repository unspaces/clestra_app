---
name: doctype-estimate-installation-cost
description: Estimate Installation Cost. 견적용 설치 그룹별 설치·해체·재설치 단가(수도권 Metro / 지방 Regional) 마스터; 대상 완제품 Item을 다중 선택해 견적에서 단가를 찾는다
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
- 대상 품목은 Estimate Installation Cost Item([[doctype-estimate-installation-cost-item]]) Table MultiSelect이고, 매칭 안 된 옛 코드는 `item_code`("Unmatched Legacy Codes")에 텍스트로 둔다 [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력
- 1ce244cc: item_code 텍스트를 Items(Item Link 다중선택, 자식 doctype Estimate Installation Cost Item + 부모 Table MultiSelect)로 바꿨다 — 140자 Data 한도로 코드가 잘리던 문제 제거, 품목 rename 자동 추종 [source: repo-git-log-part2 | as-of: 2026-10-01]
- 1ce244cc: `install_group` 필드 신설, 문서명 = `EST-INST-{install_group}-YY-MM`(기존 이름에서 백필); 옛 item_code는 "Unmatched Legacy Codes"로 남겨 매칭 못 한 제품군 이름만 보관 [source: repo-git-log-part2 | as-of: 2026-10-01]
- 1ce244cc: `get_installation_cost`는 Items 표를 조회하고 여러 문서에 있으면 최신 생성 문서 우선; 패치 `migrate_estimate_installation_cost_items`가 순수코드→KR- 변환(예: MP_PC_RW→KR-MP-PC-RW) [source: repo-git-log-part2 | as-of: 2026-10-01]
- 14d03c10: Items 선택을 Item Group = Finished Product로 제한 [source: repo-git-log-part2 | as-of: 2026-10-01]
- 69508a2f: Clestra Quotation 모듈로 옮겨진 견적 도크타입 6종 중 하나다 [source: repo-git-log-part2 | as-of: 2026-10-01]

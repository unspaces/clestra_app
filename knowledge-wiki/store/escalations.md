---
name: escalations
description: 순위를 매긴 위험·차단 목록. 보안(종류와 위치 계열만), 돈·생산에 닿는 데이터 오류, 운영과 git의 어긋남, 막힌 인프라·이관, 사용자 결정 대기, 출처 사이 CONFLICT. 무엇부터 챙길지 정할 때 읽는다.
---
순위 기준: ① 지금 열려 있는 보안 노출 ② 금액·생산 수량을 틀리게 만들 수 있는 데이터 ③ 운영 서버와 git 기록의 어긋남 ④ 막힌 인프라·이관 ⑤ 일을 막고 있는 결정 대기 ⑥ 출처 사이의 충돌.
각 항목은 한 줄 요약, 왜 중요한지, 출처 순이다. 비밀값은 적지 않는다. 상태는 as-of 날짜 기준이며 그 뒤 바뀌었을 수 있다.

## 1. 보안

1. **현재 쓰는 사이트 암호화 키와 옛 DB 비밀번호가 GitHub main의 추적 파일에 평문으로 남아 있다.** 2026-11-19 정리 때 사이트 설정 백업 파일 4개 중 2개만 추적이 풀렸다. 왜 중요: 이 키와 DB 사본을 함께 가진 사람은 DB에 암호화해 둔 외부 서비스 비밀 10건을 풀 수 있다. 추적 해제와 키 교체 절차는 준비만 됐고 세용님 확인을 기다린다(보드 128; 보드 32는 On Hold). → [[server-operations]] [source: session-eclestra-main | as-of: 2026-12-15] [source: session-clea | as-of: 2026-12-11]
2. **외부 환율 API 키 하나가 환율 모듈 코드에 평문으로 있고, 다른 하나는 git 이력에 남아 있다.** 왜 중요: 저장소를 읽는 누구나 키를 쓸 수 있다. 설정의 Password 칸에서 읽도록 바꾸는 변경은 운영에 반영되지 않았고, 이력에 남은 키는 폐기만 하면 된다. → [[doctype-currency-exchange]] [source: session-eclestra-main | as-of: 2026-12-15]
3. **키 교체 뒤 다시 넣어야 할 DB 저장 비밀이 여러 종류다**(AI·이미지 서비스 키, 메일 자격 증명, SNS 토큰, API secret 3개 — 서버·Mac 접속 파일, Taicang 프린터 설정 포함). 왜 중요: 하나라도 빠지면 Clea 메일·봇·이미지 생성·읽기 전용 API·Taicang 라벨 인쇄가 멈춘다. → [[server-operations]] [source: session-eclestra-main | as-of: 2026-12-15]
4. **회사 제한이 없는 계정 5개가 한국 PCS(원가·마진)를 볼 수 있다.** 회사 권한이 빠진 다중 회사 계정 2개, 회사가 빈 계정 1개, KC 감사 계정 2개. 왜 중요: 다른 법인 사용자와 외부 감사인이 원가를 본다. 처리 방법은 결정 대기(Quotation 보드 79). → [[doctype-clestra-quotation]] [[role-kc-auditor]] [source: session-quotation | as-of: 2026-12-03] [source: artifact-session-board-topics | as-of: 2026-12-14]
5. **NAS의 dwg·docker 공유 폴더가 서버의 읽기 전용 NAS 계정에 열려 있다.** 왜 중요: 사진 동기화용 계정이 설계 원본과 컨테이너 자료까지 읽는다. 의도한 것인지 확인 또는 권한 회수가 필요하다. → [[synology-nas]] [source: session-eclestra-main | as-of: 2026-12-14]
6. **서버 커널 CVE(TCP IP 옵션 use-after-free, CVSS 9.8) 조치 결과가 기록에 없다.** 세션은 서버에 접근하지 못해 패치 커널 재부팅이나 임시 차단 규칙을 사용자에게 안내만 했다. 왜 중요: 인증 없이 원격으로 커널을 멈출 수 있는 종류다. → [[session-cve-check]] [source: session-cve-check | as-of: 2026-11-03]
7. **레거시 Oracle 계정 비밀번호 회전이 권고됐고 실행 여부는 이 자료들에 없다.** → [[one-clestra-migration]] [source: repo-docs | as-of: 2026-07-05]
8. **조직도 페이지가 역할 제한 없이 모든 Desk 사용자에게 보인다**(직원 이름·직책·소속). 의도인지 확인하라는 지적만 있었다. → [[org-chart]] [source: session-formula-library-part1 | as-of: 2026-11-26]

## 2. 금액·생산 수량에 닿는 데이터

9. **2026-12-01~12-04 잘못된 아스트라갈·Half Glazing 수식 결과로 계산된 PBM·Sales Order가 다시 계산되지 않았다.** 왜 중요: Leaf 폭 등 치수와 BOM 수량이 틀린 채 남아 있을 수 있다. 영향 문서 수는 세지 않았고 재계산 여부는 결정 대기. → [[doctype-formula-library]] [[doctype-project-billing-master]] [source: session-formula-library-part2 | as-of: 2026-12-04]
10. **Netflix Seoul 양개 2000 도어 힌지가 도면(H:PC)과 설계팀 엑셀·SO(H:WC)에서 다르다.** 만들어 놓고 SO에서 쓰지 않은 Door Hardware Spec 하나도 남아 있다. 왜 중요: 잘못된 힌지로 생산될 수 있다. 실무자 확인 전에는 건드리지 않기로 했다. → [[netflix-seoul]] [source: session-netflix-seoul-check | as-of: 2026-12-14]
11. **Half Glazing Leaf open 높이 수식이 under_cut을 빼지 않는다.** 의도인지 요청자 확인이 필요하다. → [[leaf-dimension-formulas]] [source: session-formula-library-part1 | as-of: 2026-11-27]
12. **One Clestra에서 삭제된 SO 3건이 eClestra에 남아 있다.** 제외 여부 결정 대기. → [[one-clestra-migration]] [source: session-one-clestra | as-of: 2026-12-15]
13. **Design Request 두 문서의 번호가 작성 순서와 반대다**(사용자 지시로 바꾼 결과). 서로 바꿀지 결정 대기. → [[doctype-design-request]] [source: session-design-request | as-of: 2026-12-03]

## 3. 운영 서버와 git 기록의 어긋남

14. **운영에 반영됐지만 커밋되지 않은 변경이 여러 세션에 남아 있다**: Marketing 3~6차(Marketing Post, Marketing Settings, Social Media Campaign, 새 Marketing Post Slide, 글꼴)와 Clea 마케팅 기능(Clestra Bot Pending Action 포함), Project Match 필터, Item DXF 파일 3개, M365 신청 메일 서명·앱 아이콘·HR 워크스페이스. 왜 중요: git 기준으로 다시 배포하거나 되돌리면 운영 기능이 사라지고, 다른 세션의 재시작 때 승인 전 코드가 함께 올라간 일이 이미 있었다. → [[session-protocol]] [[doctype-marketing-post]] [source: session-marketing | as-of: 2026-12-15] [source: session-clea | as-of: 2026-12-15] [source: session-photo-part2 | as-of: 2026-12-15] [source: session-drawings-management | as-of: 2026-12-14] [source: session-eclestra-main | as-of: 2026-12-14] [source: repo-doctypes | as-of: 2026-12-14]
15. **여러 세션이 한 서버를 함께 고치며 재시작이 겹친다.** 2026-12-02 새 앱 생성 명령이 예고 없이 웹·워커를 재시작했다. 이때 다른 세션의 미커밋 수정이 운영에 올라갔는지는 출처가 엇갈린다(CONFLICT: Account 세션은 올라갔다고, Project 세션은 의도치 않게 배포된 코드가 없었다고 기록). 2026-12-11에는 HOLD가 HUP보다 늦게 도착했고, 이후 HUP 전 `git status`로 다른 세션의 미커밋 .py를 확인하는 규칙이 생겼다. → [[session-protocol]] [[server-operations]] [source: session-account | as-of: 2026-12-02] [source: session-project | as-of: 2026-12-02] [source: session-clea | as-of: 2026-12-11]

## 4. 막힌 인프라·이관

16. **AWS 서버 디스크가 부족하고 정리(캐시 삭제) 대 볼륨 확장 결정이 나지 않았다.** 왜 중요: 디스크가 차면 업로드·백업·빌드가 실패한다. → [[server-operations]] [source: session-drawings-management | as-of: 2026-12-13]
17. **One Clestra 원본 보관용 S3 버킷이 만들어지지 않아 보관 전체가 막혀 있다.** 원본은 gumi 서버에만 있다. 왜 중요: gumi 서버를 재활용하기 전에 보관이 끝나야 하고, 그 전에 전체 디스크 이미지가 권장됐다. → [[aws-s3]] [[gumi-server]] [source: session-one-clestra | as-of: 2026-12-15]
18. **Instagram 연결이 통째로 막혔다**: 저장된 토큰의 모든 요청에 Meta가 "API access blocked"로 답한다(12-11에는 한 계정만 실패). 왜 중요: Marketing Post 자동 게시가 멈췄다. 새 토큰 발급과 Meta 앱 상태 확인이 필요하다. → [[instagram]] [source: session-marketing | as-of: 2026-12-15]

## 5. 일을 막고 있는 결정 대기

19. **One Clestra SO → Clestra Sales Order 이관 계획 승인과 SO Scan 모호 PDF 1,007행 검토**(보드 37, 12-08 이후 변화 없음). → [[one-clestra-migration]] [source: session-one-clestra | as-of: 2026-12-15]
20. **Fabrication Schedule 프로젝트 164묶음을 Project에 연결하는 일**: 181줄 중 13줄만 연결됐다. 왜 중요: 생산 일정과 프로젝트 실적이 이어지지 않는다. → [[fabrication-project-match]] [source: session-eclestra-main | as-of: 2026-12-13]
21. **생산팀 W45~47 Production Schedule 문서가 없어 11월 실적과 연 누계를 채우지 못한다.** → [[doctype-production-schedule]] [source: session-eclestra-main | as-of: 2026-12-04]
22. **EXCOM에 올린 AI 결정들**(Clea 우선 경로, 2027 로컬 AI 예산 ₩76.9M, 엑셀 이전 KPI·법인별 데이터 오너, AI 사용 가이드라인, IT 인력, ChatGPT Business 시범)의 결과가 자료에 없다. → [[ai-adoption]] [[excom]] [source: artifact-ai-excom | as-of: 2026-11-17] [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
23. **회계관리 4단계(자료 이관)는 KC그린홀딩스 더존 자료 표본이 있어야 시작한다.** 전자세금계산서 발행 경로·은행 거래내역 수집·세무 대리인은 5·7단계 전에 정해야 하고, 승인 역할 사용자와 감가상각 설정도 미정이다. 지금 회계 자료는 모두 가상 표본이다. → [[accounting-kr]] [[artifact-accounting-plan]] [source: session-account | as-of: 2026-12-03] [source: artifact-accounting-plan | as-of: 2026-12-02]
24. **법인 지급 결재를 eClestra로 할 범위와 시작일**: 요청의 "May 1st 2026"이 이미 지나 2027년인지 확인이 필요하다. → [[payment-approval]] [source: session-eclestra-main | as-of: 2026-12-10]
25. **Taicang 포장: 진행 중 포장 목록 하나를 옛 방식으로 마칠지 bottom-up으로 다시 구성할지, 작업 방식 변경 수용 여부**는 Freddy의 결정이 필요하다. → [[packing-and-qr-labels]] [[freddy]] [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
26. **Korea 하드웨어 스펙 187종의 Item 매핑 확정과 후보 없는 47종 지정**이 마스터 담당자 검토를 기다린다. → [[artifact-korea-hardware-item-mapping]] [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
27. **문서 5개(Customer, Project, Project Group, Design Request, Clestra Sales Order)의 권한·승인 담당 배정 워크시트**와 Design Request 승인 워크플로 강제 여부가 2026-07-31 시점 결정 대기였고, 그 뒤 결과는 이 자료에 없다. → [[artifact-permission-worksheet]] [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 6. 출처 사이 충돌(CONFLICT)

아래는 노드 안에 `CONFLICT:`로 표시된 곳이다. 두 줄을 모두 읽고 어느 쪽이 사용자 결정·커밋 기록이고 어느 쪽이 세션의 관찰인지 출처로 구분한다.

28. **MPR 글자 F의 뜻**: One Clestra 화면 안내는 "F - USA", eClestra 데이터는 프랑스 쪽(1F0 = Clestra Illkirch). 사용자가 확정한 기록이 없다. 왜 중요: 프로젝트 번호의 지역·법인 판정이 갈린다. → [[code-mpr]] [[clestra-france]] [source: artifact-one-clestra-sales-order | as-of: 2026-07-31] [source: session-project | as-of: 2026-12-09]
29. **SO 개정 때 원 주문 serial 재사용 조건**: hooks.py 기록은 같은 job+contract+sub의 모든 개정에서 재사용한다고 하고, 코드는 Amend(`amended_from`)일 때만 재사용한다. 왜 중요: 번호 체계 설명과 실제 채번이 다르다. → [[code-project-number]] [source: repo-hooks | as-of: 2026-12-14] [source: session-project | as-of: 2026-12-14]
30. **One Clestra SO 데이터의 시작 시점과 필드 수**: 같은 날 기록이 "2022-04부터만 있음"과 "2020년분 45건 포함"으로 엇갈리고, 필드 수는 60(2026-11-27 DB 대조)과 44(2026-12-14 저장소 목록)로 다르다(세는 기준 차이일 수 있음). 왜 중요: 과거 주문 집계 범위가 달라진다. → [[one-clestra]] [[doctype-clestra-sales-order]] [source: session-sales-order | as-of: 2026-12-08] [source: session-formula-library-part1 | as-of: 2026-11-27] [source: repo-doctypes | as-of: 2026-12-14]
31. **One Clestra 매일 이관 cron**: 2026-08-17 사용자 지시로 멈췄다는 기록과, 2026-09-08 커밋의 "매일 07:00 KST cron으로 돈다"는 기록이 엇갈린다. 왜 중요: 레거시 자료가 아직 eClestra를 덮어쓰고 있을 수 있다. → [[one-clestra-migration]] [source: session-one-clestra | as-of: 2026-08-17] [source: repo-git-log-part1 | as-of: 2026-09-08]
32. **Netflix Seoul 수량 대조**: 서버 세션 보고(PC 93/90, KAB 99/97)와 분석 문서 층별 표(PC 전 층 일치, KAB 9F만 32/31)가 다르다. 왜 중요: 견적 대비 도면 수량 차이의 크기가 다르게 보고됐다. → [[netflix-seoul]] [source: session-netflix-seoul-check | as-of: 2026-12-14] [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
33. **Detail Drawing 구현 여부**: 2026-11-11 브랜치에 구현을 올렸다는 기록과, 2026-12-14 "구현되지 않았다"는 보드 기록이 엇갈린다. → [[doctype-detail-drawing]] [source: session-drawing-list-automation | as-of: 2026-11-11] [source: session-drawings-management | as-of: 2026-12-14]
34. **운영 Frappe/ERPNext 버전**: 저장소 문서는 2026-06-08 업데이트 뒤 둘 다 v15.110.0, Clea 세션 요약(2026-12-11)은 Frappe 15.33 / ERPNext 15.29. 왜 중요: 보안 패치·버그 우회 판단의 기준 버전이 다르다. → [[frappe-erpnext]] [source: repo-docs | as-of: 2026-07-05] [source: session-clea | as-of: 2026-12-11]
35. **2026-12-02 예고 없는 재시작 때 미커밋 코드 반영 여부**(위 15번). → [[server-operations]] [source: session-account | as-of: 2026-12-02] [source: session-project | as-of: 2026-12-02]
36. **Marketing Post 막대 색**: 운영 게시물의 측정값과 브랜드 가이드 값이 다르고 어느 쪽을 쓸지 결정 대기다. → [[clestra-brand-guide]] [[doctype-marketing-post]] [source: session-marketing | as-of: 2026-12-15]
37. **작은 충돌들**(영향이 작거나 기록 정밀도 차이):
    - SO Scan `company` 권한 플래그 시점: 세션 기록 2026-12-01, 커밋 2026-11-30. → [[doctype-so-scan]] [source: session-formula-library-part1 | as-of: 2026-11-27] [source: repo-git-log-part2 | as-of: 2026-11-30]
    - One Clestra SO HW 행 수: 11,045 대 11,046(같은 날 두 세션). → [[doctype-one-clestra-so-hw]] [source: session-one-clestra | as-of: 2026-12-07] [source: session-project | as-of: 2026-12-07]
    - NAS 11월 말 중단 구간의 끝: 11-28 00:00 대 11-30 00:00 KST. → [[synology-nas]] [source: session-one-clestra | as-of: 2026-12-01] [source: session-photo-part1 | as-of: 2026-11-30]
    - Defender 보안 운영 시작 월: 11-16 덱은 11월, 11-17 덱 메모는 10월. → [[ai-adoption]] [source: artifact-ai-adoption-plan | as-of: 2026-11-16] [source: artifact-ai-excom | as-of: 2026-11-17]
    - 커밋 69508a2f: 세션 요약은 "이동을 되돌린 커밋", 커밋 기록은 견적 DocType 6종의 이동 커밋. → [[doctype-clestra-quotation]] [source: session-formula-library-part1 | as-of: 2026-11-10] [source: repo-git-log-part2 | as-of: 2026-10-01]
    - 2026-12-15 wiki-kb 비공개 처리의 hooks.py 변경 줄 수: 1줄 대 2줄. → [[server-operations]] [[wiki-kb]] [source: session-one-clestra | as-of: 2026-12-15] [source: session-project | as-of: 2026-12-15]
    - 문서 안 불일치: 도면 자동화 분석 문서의 추출 방법(ODA 대 libredwg), Item 되돌리기 계획의 VERIFY 확정 여부. → [[artifact-drawing-automation-analysis]] [[artifact-item-reversal-plan]] [source: artifact-drawing-automation-analysis | as-of: 2026-12-14] [source: artifact-item-reversal-plan | as-of: 2026-08-13]

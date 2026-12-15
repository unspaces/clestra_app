---
name: code-mpr
description: MPR 코드 체계(주문 유형 숫자 + 국가·공장 글자 + 지역 숫자, 예 1K0). Project ID·DR·CSO 이름의 맨 앞 조각이며 지역·딜러 집계와 사진 앨범 후보 필터의 기준
aliases: ["MPR", "MPR 코드", "MPR 코드 체계", "Project.mpr", "mpr", "DIVISION_MPR", "Reference of MPR Code"]
metadata:
  type: code_scheme
---
## 세 자리 구조
- MPR 세 자리 = 첫째 주문 유형 숫자(예: 1 Partition, 2 Ceiling) + 둘째 국가 글자(예: V = Taicang/중국) + 셋째 지역(Region) 숫자 [source: session-project | as-of: 2026-12-02]
- MPR 코드 = 주문 종류(1 신규 Partition, 7 Dealer …) + 국가·공장 + 지역 자리이며, [[doctype-fabrication-schedule]]의 지역은 새 칸 없이 Project.mpr과 company로 표현한다 [source: session-eclestra-main | as-of: 2026-12-09]
- 셋째 자리 7 = "Oversea Project"(해외 프로젝트)이며 2026-12-02 FB-00353으로 추가됐다(`1V7` 파티션, `2V7` 천장; 아부다비 목업을 [[taicang-factory]]에 발주하는 용도) [source: session-project | as-of: 2026-12-02]
- MPR은 [[code-project-number]]의 Project ID(`PROJ-{mpr}-...`), DR, CSO 이름 맨 앞 조각으로 쓰인다(예: `PROJ-3K0-02393-002-001`, `PROJ-1K0-02393-001-001`) [source: session-project | as-of: 2026-12-02]
- MPR 값은 [[doctype-mpr-code]] 마스터에 등록된 것만 `Project.mpr`(Link)에 넣을 수 있다 [source: session-project | as-of: 2026-11-27]
- One Clestra 주문 번호는 MPR Code가 맨 앞에 온다(예 `3K0.01985.003.001.01184-00`)([[one-clestra]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]

## 첫째 자리(주문 유형) 사례
- 레거시 One Clestra Project 목록(2026-07-30 화면)에서 Job ID 앞 MPR은 NEW - Partition 건이 주로 1K0(인도는 1P0), AS - Partition/Interior 건이 3K0, 딜러(CH SPACE) 경유 건이 7K0이다(예외: NEW인 SAP LABS가 3K0)([[artifact-one-clestra-project]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 영업팀 월간보고의 Dealer L/M은 MPR이 '7'로 시작하는 [[clestra-korea]] 승인 SO로 집계한다([[doctype-team-monthly-report]]) [source: session-eclestra-main | as-of: 2026-12-03]

## 둘째 글자 = 국가·공장(지역)
- CONFLICT: One Clestra SO 화면의 "Reference of MPR Code": K - Gumi, J - Japan, V - Taicang, W - Hongkong, G - Singapore, F - USA([[artifact-one-clestra-sales-order]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- CONFLICT: (해결 단계 보충) eClestra 데이터에서 F는 프랑스 쪽으로 쓰인다: Project 세션의 칸 대응 제안에서 디자인 스케줄 지역 CH-FRANCE CIC가 MPR 1F0으로 표현되고, 1F0 Project는 2026-12-09 기준 Clestra Illkirch 회사([[clestra-france]]) 1건뿐이다 — One Clestra 안내의 "F - USA"와 맞지 않으며, 사용자가 F의 뜻을 확정한 기록은 자료에 없다 [source: session-project | as-of: 2026-12-09]
- repo head 코드의 `COUNTRY_CODE`(Job ID 첫 자리, [[code-job-id]])는 France 7, USA 8을 따로 두며 MPR 글자와 별개 체계다; `COMPANY_COUNTRY` 고정 표에는 프랑스·미국 회사가 모두 없다 [source: repo-code:utils/codification.py | as-of: 2026-12-14]
- 디자인 스케줄 지역 → MPR / 회사: KOREA 1K0 / Clestra Korea, KOREA-DEALER 7K0 / Clestra Korea, CH-PUNE 1P0 / Clestra India, CH-HK 1W0 / Clestra Hong Kong, CH-SGP 1G0 / Clestra Singapore, CH-KK 1J0 / Clestra K.K., CH-TAICANG 1V1~1V7 / Clestra China(지역 자리는 줄마다 정함) [source: session-eclestra-main | as-of: 2026-12-09]
- `Project.mpr`(Custom Field, 예 1K0, 1W0, 3V6)의 2번째 글자가 지역을 뜻한다는 것이 [[seyong]]의 규칙이다("MPR 글자=지역") [source: session-photo-part2 | as-of: 2026-12-11]
- division → MPR 2번째 글자 매핑(`DIVISION_MPR`): KR=K, HK=V 또는 W([[seyong]] 지정, 2026-12-11), JP=J, SG=G, CN=V(Photo 세션이 회사별 분포로 정함) [source: session-photo-part2 | as-of: 2026-12-11]
- CN과 HK가 모두 V를 쓰므로 V 현장은 HK·CN 양쪽 후보에 나온다 [source: session-photo-part2 | as-of: 2026-12-11]
- 2번째 글자별 Project 수(회사 기준): K Korea 1637; V China 1054; W HK 455·Korea 81; G Singapore 477·HK 34·Korea 33; J K.K. 385·Korea 41; P India 21·Korea 18; F France [source: session-photo-part2 | as-of: 2026-12-11]

## 회사와 MPR 글자 불일치
- 회사와 MPR 글자가 다른 Project가 꽤 있다: Clestra Hong Kong에 G 34건, Clestra Korea에 W 81·J 41·G 33·P 18, Clestra Singapore에 K 2, K.K.에 K 1 [source: session-photo-part2 | as-of: 2026-12-11] [source: session-project | as-of: 2026-12-11]
- [[session-photo]]가 앨범 후보를 MPR 둘째 글자(KR=K, HK=V·W, JP=J, SG=G, CN=V; KR·HK는 2026-12-11 사용자 지정)로 거르게 바꿀 때, [[session-project]]가 회사와 MPR 글자가 다른 Project와 둘째 자리가 숫자인 Project 7건을 알렸다 [source: session-project | as-of: 2026-12-11]
- 2번째 자리가 숫자인 Project 7건(000, 001, 110, 113 — SG UBS/Prudential/Protelindo, Paris 등)이 있고, MPR이 없는 Project는 735건(그중 Korea 443)이다 [source: session-photo-part2 | as-of: 2026-12-11]
- 둘째 자리가 숫자인 MPR(`000`, `001`, `110`, `113`) 7건은 Singapore UBS·Prudential·Protelindo, Paris BOSCH, 테스트 Project 3건이며 MPR 코드 자체가 잘못 들어간 것이다; Photo 세션은 이 경우 빈 MPR처럼 회사 기준으로 후보를 낸다. 테스트 3건 삭제와 4건 MPR 정정은 결정 대기(보드 120) [source: session-project | as-of: 2026-12-11]

## 값 예와 미등록 코드
- MPR 값 예: 3K0(한국 APPLE KOREA 아셈타워 01693 계열), 1J0(job 30560) [source: session-project | as-of: 2026-11-27]
- 중국 프로젝트는 1V1~1V6 중 하나를 골라야 하는데 [[doctype-so-scan]] 양식에서 1V0으로 읽힌 4건은 결정 대기다; 미국 01567(3U0)은 코드 등록이 필요하다 [source: session-project | as-of: 2026-11-27]
- SO Scan job용 새 Project 590건의 MPR은 SO PDF 양식의 고정 위치에서 읽었고, 사용자가 크롭 이미지와 함께 검토해 "MPR 검토 마쳤습니다. 모두 정확하게 입력됐습니다."라고 확인했다. 20건은 MPR = X(미상)이다 [source: session-project | as-of: 2026-11-27]

## 변경 이력 (repo-git-log-part2)
- 6fd6bcad: MPR Code Region에 "Oversea Project"(셋째 자리 7) 추가(FB-00353) — Taicang이 해외(아부다비) 프로젝트 목업을 1V7·2V7로 등록할 수 있게; MPR Code 1V7(Partition - New)·2V7(Ceiling) 레코드는 DB에 직접 생성 [source: repo-git-log-part2 | as-of: 2026-12-02]

# 미결 사항 (2026-12-14 기준)

> **요약** 세션 보드·세션 기록·아티팩트에 남은 열린 항목을 영역별로 모았다. 각 줄은 `기록일 — 항목 — 상태/담당 (보드 주제)` 형식이다.
> 가장 많이 막혀 있는 것은 **세용님 결정**이다. 그중 우선순위가 높은 것을 아래 첫 절에 모았다.
> 보안 항목은 일반 설명만 적었다. 상세는 [보안 원칙](#security)을 따른다. 이미 정해진 것은 [결정 로그](#decisions)에 있다.

## 세용님 결정을 기다리는 것부터 본다

2026-12-14 세션 보드 요약 기준 우선순위는 ① Quotation(주제가 가장 많음) ② Project & Project Group(12-14 새 질문) ③ Drawings management·Photo(승인 한 번이면 끝나는 커밋) 순이다.

| 보드 | 기다리는 결정 | 영역 |
|---|---|---|
| Quotation | **#71 PCS 단계별 승인자**, **#79 회사 제한 없는 계정 5개**, 그 밖에 #65~#81 | 영업 |
| Sales Order | SO-32267 Pair Door 옵션 중복 수정 방법, #122 선제작 시트 결정 4건 | 영업 |
| Project & Project Group | Shirleyley·Mckinsey Azabudai Job ID, #97 Change MPR, #103 Work Schedule 커밋 | 마스터 |
| Drawings management | #106 Item DXF 3개 파일 커밋, #33 상세도면 go/no-go, 분석 문서 제안 수락 | 설계 |
| PBM | #100 BMP 메일을 PBM 없는 SO에만 보낼지 | 생산 |
| Photo | 커밋 승인, #6 앨범 945개 연결 요청, #5 AI 태그 전체 실행, #62 Disclosure 기준, #92 미리보기 크기 | 운영/IT |
| Clea | 커밋 승인, Instagram 새 토큰, #113 피드백 반영 범위, Clea 위키 페이지 | 운영/IT |
| One Clestra | 미러 정리 마지막 명령 실행, S3 버킷 생성, #49 OC SO 이관 승인, KC 감사인 Korea 권한 | 영업 |

## 영업 (견적·PCS·Sales Order·One Clestra)

### Sales Order
- [ ] 2026-12-14 — `SO-1G0-62027-001-001-32267-01` Pair Door 2개의 Active Leaf에 클로저 홈·D70 클로저·드롭 실이 2번씩, Inactive Leaf에는 0 → PBM-TC-26-200에 2배로 잡힘. 입력 과정 문제(프로그램 버그 아님). ① SO를 요청자 amend로 고칠지 승인 후 직접 고칠지 ② Leaf 선택 창 개선 — 세용님 결정 대기 (보드 Sales Order, PBM #123)
- [ ] 2026-12-14 — 선제작 시트 설계 결정 4건: 업로드 대신 CSO 시트로 할지, 층별 수량을 데이터로 둘지, 엑셀 PDF를 CSO 인쇄로 대체할지, 구현 순서·착수 시점. 추가로 DHS "Not supplied" 필드, 규칙 담당자, 한국 먼저 여부 — 세용님 결정 대기 (보드 #122)
- [ ] 2026-12-14 — Netflix 2·3차 CDCM 키 실린더 흑색/표준 값이 DHS와 SO 사이에서 서로 바뀌어 있음 — 확인 필요, 보고만 함
- [ ] 2026-12-11 — Approved `42726-03`의 Leaf 10행이 TBC 색상 — Clea로 직접 고칠지 요청자에게 맡길지 결정 대기 (보드 #99)
- [ ] 2026-12-03 — 오래된 미결 4건(21077-02 ↔ DR-3W0-21075-001-01 연결, KR-SC-256, 42679-00 LH Leaf, 1건 내용 미확인) — 미결 (보드 #24)
- [ ] 2026-12-08 — "C" 접두 색상코드(C9104, C9123, C9906, C7100, C7099)의 의미 — 확인 필요

### 견적·PCS
- [ ] 2026-11-30 — PCS 단계별 승인자 지정(구현 위치 `sign()`) — 세용님 결정 대기, 우선 (보드 Quotation #71)
- [ ] 2026-11-30 — 회사 제한이 없는 계정 5개(China 1, Taicang 1, 회사 미지정 1, KC 감사인 2)가 모든 회사의 PCS 원가·마진·견적을 읽을 수 있음 — 세용님 결정 대기, 우선 (보드 Quotation #79, [보안 원칙](#security))
- [ ] 2026-11-30 — PCS 원가에 견적 계수(설치 1.15 등)를 포함할지(QTN-26-09-28-1 AB20 12,069,122 vs 10,494,889) — 세용님 결정 대기 (보드 Quotation #72)
- [ ] 2026-11-30 — PCS가 SO 금액을 언제부터 쓸지(권고: 프로젝트 전체 발주 후) — 세용님 결정 대기 (보드 Quotation #73)
- [ ] 2026-11-30 — 해외 법인 PCS 국가별 규칙(지금 규칙은 모두 한국 기준) — 세용님 결정 대기 (보드 Quotation #81)
- [ ] 2026-11-30 — 견적 화면·마스터 소건 8개: #65 ID Code 정확 일치 우선, #66 패널 M2 단위, #67 Door 설명 형식, #68 중복 Quotation Master 2건 활성, #69 KR 인쇄 일정, #70 FL 바로가기, #75 그리드 헤더 어긋남, #80 `CHI-26/`·`PCS-XXXX` 의미 — 세용님 결정 대기 (보드 Quotation #65~#80)
- [ ] 2026-12-14 — Netflix 최종 견적 기준 파일(261021 시트 + 추가분) — 영업 확인 필요
- [ ] 2026-12-14 — Opportunities → Clestra Quotation 전환 절차가 기록에 없음 — 확인 필요

### One Clestra (레거시)
- [ ] 2026-12-14 — oc-mirror 정리 마지막 단계: 서버 관리자 권한 명령 2줄 실행 — 세용님 작업 대기 (보드 One Clestra)
- [ ] 2026-12-02 — 레거시 자료 S3 보관 버킷 생성(AWS 콘솔 작업), 12-14에도 없음 — 세용님 작업 대기. 검증 전 gumi 서버 포맷 금지
- [ ] 2026-12 — One Clestra SO → CSO 이관 계획 승인 — 세용님 결정 대기 (보드 #49)
- [ ] 2026-12-03 — KC 감사인에게 Korea Company 사용자 권한을 줄지(주면 SO Scan 전부 노출) — 세용님 결정 대기
- [ ] 2026-12 — SO Scan Connections 건수를 다른 디비전에 숨길지(Connections 건수는 권한 hook을 무시) — 미결 (보드 #82)
- [ ] 2026-06-10 — One Clestra 이관 때 생긴 "-001" 쌍둥이 Project 99쌍 병합 — 미결
- [ ] 2026-12-01 — 레거시 첨부 대조: DB 기록 6,982건 중 6,808건만 파일 존재, 자료실 파일 134개 위치 불명 — 확인 필요
- [ ] 2026-11-27 — SO Scan NAS 동기화 장애 원인 불명(12-05·06은 정상) — 미해결

## 설계 (Design Request·도면·자동화)
- [ ] 2026-12-07 — Item DXF 기능 3개 파일 미커밋(main 커밋·푸시 승인 필요, 12-13까지 매일 확인) — 세용님 결정 대기 (보드 Drawings #106)
- [ ] 2026-11-12 — 상세도면(Detail Drawing) go/no-go, 요청자의 Excel 목록·PDF 샘플 대기, PR #1 병합 여부 — 세용님 결정 대기 (보드 Drawings #33)
- [ ] 2026-12-14 — 자동화 분석 문서의 변경 대부분이 제안(suggestion) 상태이고 전수 분석 최종 결과가 문서에 없음 — 세용님 수락 대기
- [ ] 2026-12-14 — 자동화 다음 단계(2 SO 자동 작성 PoC → 3 견적 물량 PoC → 4 설계 보조) 착수 시점 — 미정 ([도면 자동화](#drawing-automation))
- [ ] 2026-12-14 — 도곽에 Job ID가 없어 도면 → Project 자동 연결 불가(현장명 일치율 34%), `CLESTRA FORM`에 Job ID 속성 추가 제안 — 디자인팀 결정 대기
- [ ] 2026-12-14 — 블록에 속성(ATTRIB)을 넣을 수 있는지, 도면·엑셀이 다를 때 정본, 실측 기록 형식 — 디자인팀 질문
- [ ] 2026-12-14 — 양개 2000 도어 힌지 정본(도면 H:PC vs 엑셀·SO H:WC), 사용처 없는 DHS `NETFLIX SEOUL-SW-P-GEN-2000-01` — 실무자 확인 대기
- [ ] 2026-12-14 — Quotation Master 양개 프레임 `P1B-P-*`의 Door Set Type이 "Single Door" — 확인 필요
- [ ] 2026-12-14 — 라운드 ID Code(KDV-R200, PC-R, KDV-R700) 등록과 연결 Item 코드 — 제안만, 설계팀 확인 필요
- [ ] 2026-12-14 — 02360/02373 표기 혼선(유리발주서 머리글이 아직 "2360") — 병합 안 하기로 함, 혼선 남음
- [ ] 2026-12-14 — 설계 도면 규칙(SCOPE = LM, PC 1,085/1,385mm, 도어 태그는 최종 송부본에만)과 ROUND 표기는 다른 프로젝트로 미검증 — 검증 필요
- [ ] 2026-12-14 — libredwg 0.15 SVG 크기 문제 근본 해결 — 미정(미리보기는 0.13.4로 회피)
- [ ] 2026-12-07 — 유리 실 6종이 같은 DXF 하나를 공유 — 업로더 확인 필요
- [ ] 2026-12-07 — Item DXF private은 클라이언트 기본값일 뿐, 사이드바 첨부는 public이 됨(서버 강제 없음) — 미결
- [ ] 2026-12-03 — `DR-1K0-02387-001-01`과 `DR-7K0-02387-001-01` 충돌 — Design Request 세션 확인 필요
- [ ] 2026-11-27 — DR 개선 제안 7건(Create > SO는 Approved일 때만, Submitted 공유, track_changes, CSO 통화 규칙, extra_features 옛 텍스트 4건, end_client read_only 해제, 같은 Project Group DHS 선택) — On Hold (보드 DR #36)
- [ ] 2026-11-19 — Drawing Matcher(저장소 브랜치)와 운영 `/drawing-matcher/`가 같은 것인지 — 확인 필요
- [ ] 2026-11-12 — Detail Drawing 필드 KLPKLS의 의미 — 확인 필요

## 생산 (PBM·Formula Library·QR·포장)

### PBM
- [ ] 2026-12-03 — BMP 메일을 PBM이 아직 없는 SO에만 보낼지(12-04~13 실제 발송 0~4통/일) — 세용님 결정 대기 (보드 PBM #100)
- [ ] 2026-12-14 — PBM-TC-26-200: SO-32267 수정 후 Get BOM Items 다시 실행 — 다른 사람 대기 (보드 PBM #123)
- [ ] 2026-12-14 — `equal_leaf_w=1`인 Draft PBM 3건(PBM-IN-26-032, PBM-IN-26-035, PBM-TC-26-045)은 Get BOM Items를 다시 눌러야 반영 — 담당자 몫
- [ ] 2026-12-03 — PBM-TC-26-152 Leaf 방향 데이터 보정 — 명시적 승인 전 적용 금지
- [ ] 2026-12-03 — PBM-KR-26-157 수동 추가 Leaf 행 width=100 → 재생성 시 `OW:-315` — 미조치
- [ ] 2026-12-01 — 도어클로저가 있는 CL-300AS 도어에 표준·CL-300AS Top Cover가 둘 다 나옴(BOM 설정) — 태창 확인 필요
- [ ] 2026-12-01 — 수식 오류 "name 'a' is not defined"(PBM-TC-26-177, Get BOM Items마다 2건) — 원인 수식 미발견
- [ ] 2026-11-30 — 6월 이후 PBM 21건의 모든 행 `app_country`가 비어 있음 — 정보만

### Formula Library
- [ ] 2026-12-04 — `width-30`(General)은 폭이 없으면 빈 값이 아니라 -30 — Conditional로 되돌릴지 수식 작성자 답 대기
- [ ] 2026-12-04 — 12-01~04 잘못된 아스트라갈/Half Glazing 결과로 계산된 PBM·SO 탐색·재계산 — 제안, 미실시
- [ ] 2026-12-04 — Half Glazing 행이 under_cut을 빼지 않는 문제, PBM-KR-26-157 `panel_crh=0` 입력 누락 여부 — 사용자 확인 몫
- [ ] 2026-12-04 — PBM 수식 함수에 `sqrt`가 없음(SOF와 불일치), process_field가 예외를 삼켜 값이 조용히 빔 — 미수정
- [ ] 2026-12-04 — KR M1·Align 도어 Item에 BOM이 없어 해당 수식 행이 실제로 쓰이지 않음 — 정보
- [ ] 2026-12-04 — 미사용 문서 `UNIFIED-KR (leaf_height)`, `UNIFIED-KR (leaf_width)`, `XXXXXXCOND(...)` 정리 — 미변환
- [ ] 2026-09-10 — 기존 수식 오류 5건(빈값 가드 누락, 단일/양개 프레임 지정, 아스트라갈 Y/N 순서, `eight` 오타, 태창 C2SG 포괄 첫 행). 11월에 오타·포괄 행·확인창 중국어·일본어 문구를 다시 제안 — 결정 대기

### QR·포장
- [ ] 2026-12-10 — 태창 태블릿 스캔건 한자 깨짐 — 기기 IME 영어 전환 확인 대기 (보드 QR #116)
- [ ] 2026-12-03 — 포장 개선 4건(PBM 재승인 없이 QR 라벨 재생성 버튼, `_detail_print_maps` 역조회, print_group 없는 품목 5개, 중복 qr_token 58건) — On Hold (보드 QR #4)
- [ ] 2026-12-10 — 스캐너 QR 메모장 시험, 태블릿 체크박스 실기기 확인 — 현장 확인 대기
- [ ] 2026-12-10 — PPL 0106 팔레트 1 라벨·크기가 삭제·재생성으로 유실 — 현장 재입력 요청
- [ ] 2026-12-10 — 카메라 기본 꺼짐이 공장에 맞는지, 박스 #32 수기 수정 — 현장 피드백 대기
- [ ] 2026-12-10 — CHKK 계정 중 1명은 한 번도 로그인하지 않음 — 안내 필요
- [ ] 2026-11-09 — `PPL-PROJ-1V4-11941-000-001-0101` 마무리 방식(Top-down 복귀 vs 즉시 전환) — 태창 답변 대기
- [ ] 2026-11-09 — 태창 작업 방식(문서 소유자 1명, 팀별 Package, 수량 정정 권한자) — 태창 결정 필요
- [ ] 2026-10-15 — "Item Name (Chinese)" 입력, 전체 품목 바코드 발급 여부, 긴 태창 Item 코드 정비 — 요청 상태

## 마스터 (Project·Job ID·Item·데이터 모델)

### Project·Job ID
- [ ] 2026-12-14 — Shirleyley 그룹이 받을 Job ID, Mckinsey Azabudai의 현지 ID, 같은 경우의 다른 기존 그룹 여부 — 세용님 결정 대기 (보드 Project, 12-14 새 질문)
- [ ] 2026-12-14 — FB-00362 K.K. Job ID 재매핑 12건(번호가 서로 겹쳐 체인 순서로 변경, 승인 CSO가 있는 그룹 8개·QR 라벨 영향) — 공장 협조 후 재요청 대기 (보드 Project #121)
- [ ] 2026-12 — Change MPR 버튼 + 서버 가드, project.js 커밋 — 세용님 결정 대기 (보드 Project #97)
- [ ] 2026-12 — Work Schedule DocType + 간트(PM팀 검토, bar 분리, 휴가 표시) 커밋 — 세용님 결정 대기 (보드 Project #103)
- [ ] 2026-12 — MPR 2번째 자리가 숫자인 Project 7건(싱가포르 3, 파리 1, 테스트 3) — 미결 (보드 #120)
- [ ] 2026-12 — Fabrication Schedule → Project 연결: CH-FRANCE CIC의 company(Illkirch vs Paris), `UNKNOWN MIGRATED` 고객, 한국/해외 중복 쌍 병합, 제안 필드 3개 — 진행 중 (보드 #110)
- [ ] 2026-12 — 임시 계약번호(P/L) 설계 — 미결정 (보드 #107)
- [ ] 2026-12 — 레퍼런스: 이름이 맞는 앨범 178개 검토 엑셀, SO Scan Project 590건 연도를 발행일로 채울지, Disclosure/Industry 원천 — 미결 (보드 #77)
- [ ] 2026-12 — SO Scan 신규 Project: 보류 Job 3건 이름, MPR 공란 20건(중국 `1V1`~`1V6`, USA `3U0` 등록 필요) — 사용자 대기 (보드 #53)
- [ ] 2026-12 — Job ID 미배정 `-X` Project Group 5개 — 미결 (보드 #10)
- [ ] 2026-12 — APPLE 01693 그룹 contract 047 중복 — 담당자 확인 대기 (보드 #44)
- [ ] 2026-12 — Industry를 customer_group에서 가져오기 — On Hold (보드 #13)
- [ ] 2026-12 — Work Schedule·project_dashboard·project.js·fabrication match 수정이 live에만 반영되고 미커밋 — 커밋 대기

### Item·속성
- [ ] 2026-12-11 — Product Section 정리(KR Sub Contract 266개 중 259개, TC Price Study 745개 중 742개 비어 있음, KR-OPT-108 Panel 지정 의도 불명) — 담당자 진행 중 (보드 #95)
- [ ] 2026-09-28 — 한국 하드웨어 Item 매핑: 47종은 후보 없음(직접 지정 필요), 후보 1개짜리도 오매핑 사례 — 미결 ([Item 속성](#item-attributes))
- [ ] 2026-10-02 — 속성 채움률 Door Handle Direction 0%, Panel Set Type 0.4% — 속성 필터로 검색 불가 수준
- [ ] 2026-08-13 — Item 코드 접두어 통일(역전 마이그레이션) 실행 결과와 계획상 미확정 2건(BOM Creator door_frame CSV 소비자, drawing_annotation 재사용 필터) — 확인 필요

### 데이터 모델·repo
- [ ] 2026-12-14 — repo 스냅샷과 live 코드가 크게 다름(live 전용 DocType·utils 다수) — live 확인 필요 ([전체 데이터 모델](#data-model))
- [ ] 2026-12-14 — 같은 이름 DocType 폴더 중복 5쌍(MPR Code, VP Management, Site Check, Inspection Items, Inspection List Builder) — 정리 필요
- [ ] 2026-12-14 — `workspace_overrides.FIXTURE_DIR` 절대경로 하드코딩 — 다른 bench 경로에서 동작 안 함
- [ ] 2026-12-14 — Item Image 참조처 없음, 구/신 구조 병존(Sales Order Finished Items vs …New, Packing List Pallet vs PPL) — 사용 여부 확인 필요
- [ ] 2026-12-14 — PBM/CSO 컨트롤러 백업 파일 공존, patches.txt 미등록 일회성 패치 다수, hooks.py `fixtures` 미선언 — 정리 필요

## 회계
- [ ] 2026-12-14 — Payment Approval: 시작일 "May 1st 2026"이 2027년인지, 결재표(유형별 결재권자·금액 한도)·사용자·현행 양식 샘플 — 요청자 회신 대기 (보드 Main #119)
- [ ] 2026-12-02 — 화면을 검토할 KC그린홀딩스 회계 담당자 지정 — 1단계 전 필요
- [ ] 2026-12-02 — 전자세금계산서 발행 경로(발행 사업자 API 계약) — 5단계 전 결정
- [ ] 2026-12-02 — 세무 서식·감가상각 규칙을 확인할 세무 대리인 — 5단계 전 결정
- [ ] 2026-12-02 — 은행·법인카드 거래내역 수집 수단(조회 서비스 또는 은행 엑셀 업로드) — 7단계 전 결정
- [ ] 2026-12-02 — 부속명세는 KC그린홀딩스가 실제 제출하는 서식만 구현(일부 "확인 후 결정") — 확인 필요
- [ ] 2026-12-02 — 자료 이관 범위 — 개발 후 결정

## 운영/IT

### 프로젝트 사진
- [ ] 2026-11-23 — 앨범 Project 연결: 967개 중 20개 연결, 945개 대기(KR 213, HK 150, CN 127, JP 169, SG 86, division 없음 200), 연도 0인 미연결 410개 — 세용님 결정 대기, division 담당자에게 메일 예정 (보드 Photo #6)
- [ ] 2026-11-26 — AI 사진 태그 v4 결과 검토와 전체 약 3만 장 실행 여부(약 $10) — 세용님 결정 대기 (보드 Photo #5)
- [ ] 2026-11-30 — Disclosure 기준을 Project로 할지 앨범으로 할지(권장 Project), 결정 전 nas.py 수정 안 함 — 세용님 결정 대기 (보드 Photo #62, Main #64, Project #77)
- [ ] 2026-12-03 — KC 감사 계정 사진 미리보기 1920px 유지 vs 480px 축소(권장 480px) — 세용님 결정 대기 (보드 Photo #92)
- [ ] 2026-12-11 — Photo 변경(MPR 후보 필터, Year 필터, breadcrumb) 미커밋 — 세용님 커밋 승인 대기 (보드 Photo)
- [ ] 2026-12-11 — Project References 화면 경로도 "Projects"로 바꿀지 — 세용님 답 대기
- [ ] 2026-12-11 — JP=J, SG=G, CN=V 매핑을 Photo 세션이 데이터로 정함 — 세용님 확인 필요
- [ ] 2026-11-26 — 사진 태그 쓰기 권한(Projects User·Sales에 열지) — On Hold (보드 Photo #9)
- [ ] 2026-12-09 — "내부용" 앨범 2개 숨김 처리 여부(마케팅은 이름 필터로 제외 중) — 미정
- [ ] 2026-12-09 — 사진이 똑같은 중복 앨범(MITSUBISHI 279장, 폭스바겐 293장) 정리 — 미정
- [ ] 2026-12-14 — 썸네일 4장이 매번 실패 — 원인 미조사
- [ ] 2026-12-10 — worker.log 4개 파일에 동시 기록되는 이상 — 담당 없음
- [ ] 2026-11-28 — NAS 연결 실패 시 동기화를 오류로 기록하는 개선 — 제안, 요청 없음

### Clea·마케팅
- [ ] 2026-12-11 — Instagram 게시 토큰이 대상 계정에 접근하지 못함 → Meta 설정에서 자산 할당 후 새 토큰 입력 필요, 그전까지 승인해도 게시 실패 — 세용님 작업 대기 (보드 Clea)
- [ ] 2026-12-11 — Marketing/Clea 변경 미커밋, 봇 브랜치 미러 필요 — 세용님 커밋 승인 대기 (보드 Clea)
- [ ] 2026-12-11 — 해외 영업 피드백 반영 범위(HK 고객명 비공개, AI-edited 라벨, Clea 카드 album 필드, 맞는 사진 없음 알림, Facebook·LinkedIn 게시, 문장 다양성) — 세용님 결정 대기 (보드 Clea #113)
- [ ] 2026-12-11 — 한 사용자의 Clea 접근 권한 유지 여부 — 세용님 결정 대기
- [ ] 2026-11-20 — clea.com 도메인 매입 여부 — 미결
- [ ] 2026-11-19 — EXCOM에 올린 AI 도입 요청(로컬 AI 예산, 가이드라인 등)의 승인 결과가 기록에 없음 — 확인 필요 ([Clea·AI](#clea-ai))

### eClestra Main·서버
- [ ] 2026-12-13 — AWS 디스크 여유가 하루 약 1GB씩 줄어듦(12-13 7.3GB), EBS 확장 — 미결정 ([서버·배포 운영](#server-ops))
- [ ] 2026-12-14 — iPhone(iOS Safari) 파비콘이 바뀌지 않음(iOS 캐시 추정) — 미결 (보드 Main #112)
- [ ] 2026-12-14 — HR 하위 워크스페이스(Leaves, Recruitment 등) 숨길지 — 미결
- [ ] 2026-12-14 — 코어 HR 워크스페이스 JSON 미커밋 변경 처리 — 확인 필요
- [ ] 2026-12-14 — Department 편집 권한: HR 담당자가 HR Manager를 가져 Done 처리 가능 — 정리 대기 (보드 Main #15)
- [ ] 2026-12-04 — Site Check 권한 변경 JSON 미커밋 — 미적용 (보드 Main #16)
- [ ] 2026-12-04 — SO Scan을 Korea 전체가 열람할 때 다른 나라 파일의 쓰기 범위 — 미결 (보드 Main #63)
- [ ] 2026-12-04 — DocType별 CSS 통일(CSO·PBM부터) — 진행 중 (보드 Main #78)
- [ ] 2026-12-04 — CSO item_type 구분 — 대기 (보드 Main #76)
- [ ] 2026-12-09 — 코어 수정 2곳(frappe `www/app.html`, erpnext `hooks.py`)을 Frappe/ERPNext 업데이트 때마다 다시 적용 — 상시 주의
- [ ] 2026-12-14 — 파일 모드만 바뀐 hooks.py와 주인 불명 미커밋 파일 — 손대지 않는 것이 규칙, 정리 주체 미정
- [ ] 2026-12-02 — 사이드바 재정렬로 export된 workspace JSON 약 40개(코어 앱 포함) 미커밋 — 처리 미정
- [ ] 2026-12-14 — 레거시 결재 이니셜 "J.L"이 누구인지 — 확인 필요
- [ ] 2026-11-19 — IT 1인 체제라 표준화와 AI 파일럿을 순차로 진행해야 함 — 운영 제약
- [ ] 2026-07-31 — 권한 워크시트: 문서별 실제 담당자·Role 배정 회신 — 대기 ([권한](#permissions))

## 보안 (일반 항목만)
값·경로·계정은 적지 않는다. 조치는 담당자 확인 후 [보안 원칙](#security)에 따라 진행한다.

- [ ] 2026-12-11 — 저장소 이력에 남은 암호화 키가 아직 교체되지 않음 — 보류, 위험 남음 (보드 Main #32)
- [ ] 2026-12-11 — 일부 설정 파일에 평문 자격 증명이 남아 있음 — 담당자 확인 필요
- [ ] 2026-12-14 — 소스 코드에 외부 API 키가 하드코딩되어 있음 — 설정 파일·Password 필드로 옮기기 권장, 미결
- [ ] 2026-12-14 — NAS 읽기 전용 계정에 필요 이상의 공유 폴더가 열려 있음 — 권한 축소 권고, 미적용
- [ ] 2026-11-03 — 서버 리눅스 커널 취약점 패치 적용 여부 — 확인 필요
- [ ] 2026-11-19 — 개인 AI 계정에 회사 메일함을 연결해 달라는 요청 사례 — AI 사용 가이드라인 필요
- 관련: 회사 제한이 없는 계정 5개 문제는 영업 › 견적·PCS의 보드 Quotation #79 항목에 있다.

## 위키
- [ ] 2026-12-11 — Clea 전용 위키 페이지가 4개 언어 모두 없음 — 세용님 결정 대기
- [ ] 2026-12-10 — marketing-post CN·JP 번역 — 미작성
- [ ] 2026-12-04 — 위키·빌더 툴팁의 "Leaf B에는 공급되지 않음"을 "Door 행 직속 품목에서는 Leaf A 속성만 보인다"로 수정 — 승인 대기 ([Formula Library](#formula-library))
- [ ] 2026-12-03 — 사이드바 그룹명 "운영회의"가 새 이름(Monthly Business Review)과 다름 — 확인 필요
- [ ] 2026-12-14 — 사이드바에 없는 옛 페이지(시공 1~5단계, account-request 등) 정리 — 미정
- [ ] 2026-12-14 — CN·JP 사이드바 전체 목록, pbm-recent-features KR 존재 여부, bulk-editing-items 다른 언어 존재 여부 — 확인 필요 ([기존 eClestra 위키](#wiki-existing))
- [ ] 2026-12-14 — 이 Knowledge Wiki는 여러 세션의 초기 구간(예 eClestra Main 11-13~12-03, Sales Order 08~11월)을 직접 읽지 못함 — 보완 필요 ([출처](#sources))

## 관련 페이지
- [결정 로그](#decisions) · [멀티 세션 운영 규칙](#session-protocol) · [보안 원칙](#security)
- [Sales Order](#sales-order) · [견적·PCS](#quotation) · [Project](#project) · [PBM](#pbm) · [포장·QR](#packing-qr)
- [프로젝트 사진](#project-photo) · [Clea·AI](#clea-ai) · [회계](#accounting) · [출처](#sources)

## 출처
- 아티팩트 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd (2026-12-14)
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW (2026-12-14)
- 아티팩트 "eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)" — https://claude.ai/artifact/5vVGnShotXRvRogDoCcpj9 (2026-12-02)
- 아티팩트 "eClestra Permission Assignment Worksheet" — https://claude.ai/artifact/LR2UZmFakdXAxsFebqFR4b (2026-07-31)
- 아티팩트 "Korea 하드웨어 Item 매핑 검토" — https://claude.ai/artifact/2Uuxodr8vZ7cNWvL65TnvE · "Item Attribute Coverage" — https://claude.ai/artifact/1ujzkEdaFcan5YWmAc2nT3
- 아티팩트 "Formula Code Sets" — https://claude.ai/artifact/M6AF1e2guyqSnrKZkgp5GF · "item_reversal_plan.md" — https://claude.ai/artifact/LYJrJ9qRAmPv8g7SEt83S6
- 아티팩트 "Taicang Packing Reply" — https://claude.ai/artifact/4GYjHzhSqMX4TPsGqEpSsd · "Reply to Freddy — bottom-up packing implemented" — https://claude.ai/artifact/SPDKUDSyZEXbFhp5grL87y
- 아티팩트 "Clestra AI Adoption Plan" — https://claude.ai/artifact/FQHXJ1oGkp1eUjvifCYLSv · "AI at Clestra — EXCOM" — https://claude.ai/artifact/HCnzNNVkhUXvEjGgc84exZ
- 세션 "Sales Order" (2026-08-25 ~ 12-14), "Quotation" (11-30 ~ 12-14), "One Clestra" (08-21 ~ 12-14)
- 세션 "PBM (Project Billing Master)" (11-30 ~ 12-14), "QR" (11-30 ~ 12-14), "Formula Library" (10-16 ~ 12-14)
- 세션 "Drawings management" (11-23 ~ 12-14), "Design Request" (11-27 ~ 12-14), "Netflix Seoul 프로젝트 파일 검증" (12-14)
- 세션 "Project & Project Group" (2026-11-27 ~ 12-14), "Photo" (11-26 ~ 12-14), "Wiki" (07-30 ~ 12-14)
- 세션 "eClestra Main" (2026-12-03 ~ 12-14), "Account" (12-03 ~ 12-14), "Clea" (12-11 ~ 12-14), "clea.com" (11-20), "CVE" (11-03)
- GitHub `unspaces/clestra_app` `main` (코드 기준 `9d1ae84`)

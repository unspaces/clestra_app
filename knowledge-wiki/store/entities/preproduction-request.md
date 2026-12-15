---
name: preproduction-request
description: 설계팀 선제작 요청 엑셀(선제작요청서). 한국 SO의 실제 원천 문서이며, 이를 SO 초안으로 옮기는 기능(엑셀 가져오기 → CSO 시트 입력)이 2026-12 설계됐다
aliases: ["선제작요청서", "선제작 요청 엑셀", "(선제작) 엑셀", "선제작 엑셀", "pre-production request", "pre-production Excel", "선제작요청"]
metadata:
  type: process
---
## Current picture
- 한국 SO의 실제 원천은 설계팀 선제작 요청 엑셀이며, 발주 차수별 시트를 PDF로 출력해 [[doctype-clestra-sales-order]]에 손으로 입력하고 SO의 Zone은 시트 이름(발주 차수)을 따른다 [source: session-sales-order | as-of: 2026-12-14]
- 7월 이후 제출된 한국 SO 131건 중 35건에 선제작 PDF가 첨부돼 있다 [source: session-sales-order | as-of: 2026-12-14]
- Netflix 4개 시트는 SO와 행이 모두 맞았지만, 확인한 4개 SO 79행 중 57행(72%)은 엑셀에 없는 옵션·외주 행이라 엑셀만으로는 입력 일부만 준다 [source: session-sales-order | as-of: 2026-12-14]
- 사용자 결정(2026-12-14): 층별 수량은 합계 + 비고(권장안), 엑셀 태그와 DHS가 다르면 엑셀을 따름(권장안), 2단계(DHS → 옵션·외주 행)도 상세 설계 [source: session-sales-order | as-of: 2026-12-14]
- 이후 제안: 엑셀 업로드(1단계) 대신 CSO 안 시트 보기로 엑셀처럼 작성하고(붙여넣기 지원), 층별 수량을 데이터로 저장하며(앞 결정 변경), 선제작요청서 모양 인쇄 형식을 둔다 [source: session-sales-order | as-of: 2026-12-14]
- 결정 대기(보드 122): 시트 입력·층별 수량 데이터화·인쇄 형식 대체·구현 순서(2단계 → 시트 → 인쇄)와 시작 여부; 2026-12-15 기준 코드 변경 없음 [source: session-sales-order | as-of: 2026-12-15]
- 다른 절: 현재 업무 방식, 엑셀 형식, 검증 결과, 설계 1단계, 설계 2단계, CSO 안 시트 입력 제안, 작업 조건, 결정 대기 [source: session-sales-order | as-of: 2026-12-14]

## 현재 업무 방식 (2026-12-14)
- 한국 SO의 실제 원천은 설계팀(디자인팀)의 선제작 요청 엑셀이며, 발주 차수별 시트를 PDF로 출력해 [[doctype-clestra-sales-order]]에 손으로 입력한다(예: [[netflix-seoul]]의 `(선제작)Netflix Seoul.xlsx`) [source: session-sales-order | as-of: 2026-12-14]
- SO의 Zone은 공간이 아니라 이 엑셀의 시트 이름(발주 차수: 선제작1차-R2최종, 2차(양개도어), 3차·4차(ASD) 등)을 따른다 [source: session-sales-order | as-of: 2026-12-14]
- Netflix 건에는 [[doctype-design-request]]가 한 건도 없다 [source: session-sales-order | as-of: 2026-12-14]
- 엑셀 원본은 [[synology-nas]]의 설계 폴더 `/Clestra Korea/SO Scan/디자인팀 자료/03. dwg(backup CD)-편집하지마세요(to 2019)/2021-2030/<연도>/<가나다>/<폴더>/작업/문서/*선제작*.xlsx`에 있다 [source: session-sales-order | as-of: 2026-12-14]
- 폴더 예: Netflix 엑셀은 설계 폴더의 `2026/나/Netflix Seoul`에, 휴온스 SO-7K0-01582-046-098-01315-00에 PDF로 첨부된 엑셀 원본은 `2026/하/휴온스 제천/작업/문서/`에 있다 [source: session-sales-order | as-of: 2026-12-14]
- NAS 폴더 이름은 프로젝트 이름과 다를 수 있다(예: 프로젝트 휴온스 1공장 = 폴더 "휴온스 제천"). 2026년 14개 폴더 중 3개에서 이런 엑셀 약 50개가 나왔다 [source: session-sales-order | as-of: 2026-12-14]
- 7월 이후 제출된 한국 SO 131건 중 35건에 선제작 PDF가 첨부돼 있다(주로 설계팀([[role-kr-design-team]]) 담당자 1와 설계팀 담당자 2 작성) [source: session-sales-order | as-of: 2026-12-14]
- 엑셀의 계획용 시트(예상물량, LM 수식이 있는 도면 물량)는 발주 줄과 별개다 [source: session-sales-order | as-of: 2026-12-14]

## 엑셀 형식 (9개 파일, 739행 조사)
- 모든 시트에 NAME이 든 머리글 행이 있고, 그 위에 Job ID, 유리, 하드웨어, 컬러, 현장(On Site) 날짜가 있다 [source: session-sales-order | as-of: 2026-12-14]
- 머리글 블록의 Job ID([[code-job-id]]) 정규식: `\d[A-Z]\d-\d{5}-\d{3}-\d{3}` [source: session-sales-order | as-of: 2026-12-14]
- 첫 열은 TYPE, PRODUCT, ZONE, FLOOR, PART 중 하나이고, 수량은 EA, TOTAL, 층별 열, 차수별 누적 열(CIC) 등으로 다르다. 열 이름도 LM/L.M, 비고/Remark/REMARK, COLOR, 방향 등으로 다르다 [source: session-sales-order | as-of: 2026-12-14]
- 도어 전용 시트와 Leaf 전용 시트(LH/LW 열, `X Leaf <for LH>`)가 있다 [source: session-sales-order | as-of: 2026-12-14]
- 도어 NAME 형식: `[TAG] FRAME UNIT / LEAF <HAND>`(예: `[GEN] C26 FSDU / N54T FGD <RH>`, [[code-door-tag]]). 비고 형식: `K: x H: y / U.C: n (LH:n)`(keeper, hinge, under-cut, leaf height) [source: session-sales-order | as-of: 2026-12-14]
- NAME의 58%는 첫 단어가 품목 코드로 바로 맞는다(KLP30 → KR-MP-KLP30, 즉 `KR-<family>-<첫 토큰>`). 나머지는 도어 행과 BTJ6 표기(AS PANEL 등)라 별칭 표가 필요하다 [source: session-sales-order | as-of: 2026-12-14]
- 대괄호 태그는 [[doctype-door-hardware-spec]] 코드 `SW-{S|P}-{tag}`를 고른다 [source: session-sales-order | as-of: 2026-12-14]

## 검증 결과 (2026-12-14, 읽기 전용)
- Netflix 1차-R2최종 시트는 [[one-clestra]] SO SOR202607-0040과 23/23행(합계 모두) 일치, 2차(양개) 시트는 SO 01190-01과 10/10행(Panel 1, Door 3, Leaf 6), 3차(ASD)는 01243-01과 3/3, 4차(SEC)는 01258-00과 2/2 일치했다 [source: session-sales-order | as-of: 2026-12-14]
- Netflix 모든 도어 행에서 손잡이 방향, hinge/keeper(`K: WC` → Keeper-WC-A, WC → Hinge-WC-A), under-cut 12, leaf height 2578이 맞았다 [source: session-sales-order | as-of: 2026-12-14]
- 차이: 2차 2000폭 양개 도어는 엑셀 태그 `[GEN-2000]`이 SW-P-GEN-2000을 가리키지만 SO는 SW-P-GEN-01을 썼다. 3차는 엑셀이 43T ASD, SO Leaf는 SDA45T(43T 품목 없음) [source: session-sales-order | as-of: 2026-12-14]
- 엑셀에 없는 SO 행: 옵션 행(2차 35, 3차 13, 4차 6), zone "add"의 PC 1-skin 1행, zone "Inactive Leaf Only" 4행(9/28·10/12 메일에서 옴) [source: session-sales-order | as-of: 2026-12-14]
- Netflix SO 01224(PC 추가)와 01280(8F)은 시트 없이 메일로 왔다 [source: session-sales-order | as-of: 2026-12-14]
- 휴온스 사례(SO-7K0-01582-046-098-01315-00, 시트 261203): NO-DOOR-FRAME + FGHDA45T-EG-CR 2/2 일치, 폭은 엑셀 917 vs SO 916(엑셀 비고: 기존 사이즈 구미([[gumi-factory]]) 확인), 엑셀 컬러 c5914가 SO에 비어 있음, 옵션 OPT-003 ×2·OPT-066. SO 첨부는 엑셀을 PDF로 출력한 것이다 [source: session-sales-order | as-of: 2026-12-14]
- 확인한 4개 SO의 79행 중 57행(72%)이 옵션·외주 행이고 이것은 엑셀 표에 전혀 없다. 그래서 엑셀만 가져오면 입력 일부만 줄고 하드웨어 행은 2단계가 필요하다 [source: session-sales-order | as-of: 2026-12-14]

## 설계 1단계: 엑셀 → SO 초안 (2026-12-14 설계, 이후 시트 입력으로 대체 제안)
- 화면: SO의 "Get Items from Design Request"([[doctype-design-request]]) 옆에 "Get Items from Excel" 버튼, 엑셀 업로드 후 시트 선택 → 시트마다 시트 이름의 zone(이름 변경 가능), 미리보기에서 맞춤/선택 필요 표시, 안 맞는 행은 기존 품목 검색으로 고르고 "remember"로 별칭 저장 [source: session-sales-order | as-of: 2026-12-14]
- 기존 행은 두고 새 zone을 더하며(CIC는 시트 5개를 한 SO에 합침) SO는 Draft로 남아 검증·승인은 지금과 같다 [source: session-sales-order | as-of: 2026-12-14]
- 서버 함수는 Design Request 가져오기와 같은 모양(`header`, `items`, `zones`, `source`)을 돌려 같은 코드 경로로 적용한다 [source: session-sales-order | as-of: 2026-12-14]
- 변환 규칙: 빈 TYPE/PART 칸은 윗행 값을 따르고 합계 행은 건너뛰며 `(*…)` 메모 줄은 앞 행 비고로 넣는다. Job ID는 SO의 프로젝트·Sub No와 대조해 다르면 경고하고, 컬러는 빈 칸만 채운다 [source: session-sales-order | as-of: 2026-12-14]
- 도어 행: 태그로 DHS 선택, 프레임+Leaf(별칭 표)로 Door 품목 + Leaf 1행(Pair는 Active·Inactive 2행), `<LH>`로 손잡이 방향, 비고의 K:/H:/U.C:/LH:로 keeper·hinge·under-cut·leaf height. Leaf 폭은 기존 Leaf 수식([[leaf-dimension-formulas]])으로 계산하고, Leaf 전용 시트는 NO-DOOR-FRAME + Leaf가 된다 [source: session-sales-order | as-of: 2026-12-14]
- 새 DocType 1개 제안: 엑셀 이름 → Item 별칭 표(Leaf 품목, WC → Hinge-WC-A 같은 짧은 코드 포함). 이번 확인에서 찾은 도어 조합 5개로 시작 [source: session-sales-order | as-of: 2026-12-14]
- 파일은 업로드만 받고 NAS를 직접 읽지 않는다(폴더 이름이 프로젝트 이름과 맞지 않고, NAS 원본을 건드리지 않기 위해) [source: session-sales-order | as-of: 2026-12-14]
- 사용자 결정(2026-12-14): 층별 수량은 합계 + 비고에 층별 내역("6F 22 / 7F 15 …")(권장안), 엑셀 태그와 DHS가 다르면 엑셀을 따른다(권장안), 2단계도 상세 설계한다 [source: session-sales-order | as-of: 2026-12-14]

## 설계 2단계: DHS → 옵션·외주 행
- HW Spec 값으로 옵션·외주 행 대부분을 자동 생성할 수 있지만 검토된 규칙 표가 필요하다. 상세는 [[doctype-door-hardware-spec]]의 "HW Spec → 옵션 행 자동 생성 설계" 절 [source: session-sales-order | as-of: 2026-12-14]
- 규칙 표 담당은 설계팀([[role-kr-design-team]]) 담당자 1와 설계팀 담당자 2(Role Permission Manager로 편집 권한만)으로 제안됐다 [source: session-sales-order | as-of: 2026-12-14]
- 구현 순서 제안: 2단계 먼저(엑셀에서 오지 않는 SO에도 도움) [source: session-sales-order | as-of: 2026-12-14]

## CSO 안 시트 입력 제안 (2026-12-14, 업로드 대체)
- 사용자 질문: "엑셀 파일을 업로드하는 방법 말고 엑셀 파일처럼 작성할 수 있게 CSO 기능을 추가할 수 있을까요?" → 가능하며 업로드보다 권장. 같은 Order Details(finished_items, [[doctype-sales-order-finished-items]]) 행을 편집하는 SO 안 시트 보기이고, 엑셀에서 붙여넣기로 기존 파일도 처리하므로 1단계 파일 업로드는 빠진다 [source: session-sales-order | as-of: 2026-12-14]
- 근거: Netflix 2차는 엑셀 4줄이 SO 46행이다. 7월 이후 한국 SO 2,431행 중 맨 위 행(Panel, Door, 맨 위 옵션)은 1,010행, Leaf 173행, 그 아래 옵션 1,212행이라 시트는 맨 위 행만 보여 주고 Leaf·옵션은 자동 생성한다 [source: session-sales-order | as-of: 2026-12-14]
- Frappe([[frappe-erpnext]]) 코어에 편집 표 컴포넌트(`frappe-datatable`)와 엑셀 여러 행 TSV 붙여넣기(core `table.js`)가 이미 있어 새 라이브러리가 필요 없다 [source: session-sales-order | as-of: 2026-12-14]
- 구성: zone마다 시트 탭(= 차수), 열은 PART / NAME / CH / PH / UW(LW) / LH / 층별 / TOTAL / LM / Remark(TOTAL·LM 계산, 하단 합계 행), 입력 중 품목 제안(별칭 표), 도어 문법 입력 시 Door·Leaf·손잡이·DHS·K/H/U.C/LH 자동, Ctrl+D 채우기, 모르는 NAME은 빨간색 [source: session-sales-order | as-of: 2026-12-14]
- 머리글 블록 대응: 컬러 → zone 컬러 칸, 하드웨어 → DHS(2단계), 현장 날짜 → SO On Site Date, 유리 등 메모 → SO Notes [source: session-sales-order | as-of: 2026-12-14]
- 공장용 PDF 대신 선제작요청서 모양의 새 인쇄 형식(zone별)을 제안했다 [source: session-sales-order | as-of: 2026-12-14]
- 시트와 기존 Order Details 표는 같은 행을 고치므로 어긋날 일이 없고 가격·Leaf 수식·PBM·QR·기존 인쇄는 그대로다; 다음 차수는 기존 zone 또는 SO를 복사해 시작한다(두 복사 기능 모두 이미 있음) [source: session-sales-order | as-of: 2026-12-14]
- 층별 수량 데이터화 안: zone 단위 층 목록을 열로 보이고 행마다 새 구조 필드에 저장하며 계획 수량 = 층 합계로 한다; 앱에는 스프레드시트 라이브러리가 없고 코어 그리드 붙여넣기는 보이는 열에 맞춰 넣는다 [source: session-sales-order | as-of: 2026-12-14]
- 필요 작업: 2단계(DHS → 옵션), 시트 보기 컴포넌트(Design Request 가져오기와 같은 경로로 행 기록), Order Details 행의 층별 수량 필드(계획 수량 = 층 합계), 선제작요청서 인쇄 형식 [source: session-sales-order | as-of: 2026-12-14]
- 층별 수량을 데이터로 저장하면 나중에 층별 패킹("층별 패킹 요망")이 가능해지며, 이는 앞서 정한 "합계 + 비고" 결정을 바꾸는 것이다 [source: session-sales-order | as-of: 2026-12-14]

## 작업 조건
- 작업 조건(사용자): "NAS 원본과 운영 데이터는 읽기만 하고 바꾸지 마세요. PROJ-1K0-02360-000-001과 -002 중복 레코드는 병합하지 마세요. 코드 커밋·배포는 먼저 확인받아 주세요."(PROJ-1K0-02360은 [[netflix-seoul]]) [source: session-sales-order | as-of: 2026-12-14]

## 결정 대기
- 2026-12-15 시점 시트 입력·층별 수량 데이터화·인쇄 형식 대체·구현 순서(2단계 → 시트 → 인쇄)와 시작 여부는 사용자 결정 대기(보드 122)이고 코드 변경은 없다 [source: session-sales-order | as-of: 2026-12-15]

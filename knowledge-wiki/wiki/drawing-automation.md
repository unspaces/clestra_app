# 도면 자동화 · Drawing Matcher

> **요약** 도면 자동화 작업은 네 갈래다. ① Item DXF 도면 필드(2026-12-07, 미커밋) ② 상세도면 목록 Detail Drawing(PR #1, 결정 대기) ③ 벡터 도면에서 부품을 찾는 Drawing Matcher(브랜치 구현) ④ 도면 기반 견적·설계·SO 자동화 분석(2026-12-14 조사 완료, 제안 단계).
> 목표 흐름(세용님, 2026-12-14)은 다음과 같다. 견적 단계에서 사람이 제품 모델과 설치 구역을 지정하면 LM과 도어·PC 행이 자동으로 채워진다. 디자인팀이 컨펌하면 선제작요청서·유리발주서가 나오고, 사람이 Door Hardware Spec을 지정해 최종 컨펌하면 Sales Order가 작성된다.
> PoC 1순위는 도면 파싱이 아니라 **디자인팀 선제작요청서 엑셀 가져오기**다. DWG 읽기는 libredwg 0.15를 물량 산출에, 0.13.4를 미리보기에 쓴다.

## 목표 흐름: 사람은 모델과 구역만 정한다 (2026-12-14)

> "견적 단계에서 제품 모델 선택과 제품 설치 구역을 사람이 지정해 주면 LM 자동 산출과 도어와 PC행 자동기입이 될 수 있게 하는 것이 목표예요. … 디자인팀에서 컨펌을 하면 선제작요청서, 유리발주서가 나오고 Door Hardware Spec 등을 사람이 지정하고 최종 컨펌을 하면 Sales Order가 작성이 되는거죠." — 세용님

1. 견적: 사람이 제품 모델과 설치 구역(Zone)을 지정한다.
2. 시스템이 LM을 산출하고, 도어·PC 행을 자동으로 기입한다.
3. 디자인팀이 컨펌하면 선제작요청서와 유리발주서가 생성된다.
4. 사람이 Door Hardware Spec 등을 지정하고 최종 컨펌한다.
5. Sales Order가 작성된다.

- 현재 실무(엑셀 수기 작성 → PDF → SO 수기 입력)는 [Design Request](#design-request)를 본다.
- A1 분석 결론
  - 견적 자동 산출: 반자동이 현실적이다. 도면에서 물량을 뽑고, 화면에서 사람이 확인한다.
  - 설계: 판넬 분할·개구부·입면 초안까지는 규칙 기반으로 자동화할 수 있다.
  - SO 자동 작성: 가장 빨리 효과가 난다. 다만 실제 원천은 도면이 아니라 디자인팀 엑셀이다.
- 인테리어 원본 도면에는 Clestra 레이어가 거의 없다. 그래서 제품 모델을 사람이 지정하는 단계는 반드시 필요하다.

## 갈래별 상태 (2026-12-14 기준)

| 갈래 | 내용 | 상태 | 보드 |
|---|---|---|---|
| Item DXF 필드 | Item에 DXF Attach 필드를 두고 private으로 저장 | 운영 반영, 3개 파일 미커밋 | #106 |
| Detail Drawing | 상세도면 PDF 목록 doctype + 일괄 업로드 | PR #1, go / no-go 대기 | #33 |
| Drawing Matcher | 벡터 도면에서 부품 위치 매칭 | 브랜치 구현, 테스트 7개 통과 | |
| 도면 기반 자동화 분석 | DWG 15,168개 전수 분석, Netflix 검증 | 조사 완료, 문서 제안 수락 대기 | |
| 선제작 시트(SO 세션) | CSO 안의 엑셀형 입력 시트 | 설계안, 결정 4건 대기 | #122 |
| `drawing_converter` | DWG → PNG / SVG 미리보기 | 운영 중 | |

## 로드맵과 우선순위

### 단계별 진행안 (A1 문서)

1. 조사 — 2026-12-14 완료.
2. SO 자동 작성 PoC — 디자인팀 엑셀을 DR·SO 품목 초안으로 가져온다.
3. 견적 물량 PoC — 블록 이름 규칙, MTEXT 도어 태그 파서, 평면 영역 선택, 확인 화면을 만든다. 첫 산출물은 유리발주서다.
4. 설계 보조 — 판넬 분할 엔진, 입면 DXF 초안.
5. 표준 정착 — 템플릿·블록 라이브러리를 정비하고, AI가 검토를 돕는다.

### 전수 분석 결론에 따른 우선순위

1. 블록 이름 → Item 사전. `[M+]`, `[M1]`부터 만든다.
2. 2026년식 도어 태그 파서 → Door Hardware Spec.
3. 레이어 정규화 사전.
4. 설계 기본값: 유리 H = CH − 30, 프로파일 3250, PC = 도어 UW 옆, AS 1000 / 1200, 화이트보드 975.
5. 도곽 Job ID 속성.

- 2015년 이전 도면은 참고용으로만 쓴다. 블록·레이어·태그 규칙의 상세는 [도면 작도 규칙](#drawings)을 본다.

### PoC 1순위: 선제작요청서 엑셀 가져오기

- 이유: Netflix에는 DR이 없고, SO는 실제로 엑셀을 보고 입력됐다. 1차 시트 수량은 One Clestra SO `SOR202607-0040`과 23/23행 일치한다.
- 흐름(안)
  1. 차수별 시트를 읽는다(TYPE / PART / NAME / CH / PH / UW / 층별 수량 / LM / Remark).
  2. DR 초안(제품 행)이나 SO 품목 초안을 만든다.
  3. 기존 Get Items from Design Request로 Clestra Sales Order 초안을 만든다. 항상 Draft로 만들고, 기존 승인 워크플로를 그대로 쓴다. `frappe.enqueue`로 백그라운드에서 돌린다.
  4. 도면 파싱은 엑셀 수량을 검증하는 데 쓴다.
- Sales Order 세션은 업로드 대신 CSO 안에 "엑셀처럼 작성하는 시트"를 두자고 제안했다. Door NAME 파서, HW Spec Item Rule(DHS 값 → 옵션 행), 선제작요청서 print format이 함께 설계돼 있다. 상세는 [Clestra Sales Order](#sales-order)를 본다(보드 #122).

## 제안 DocType (A1 문서, 미구현)

| DocType | 필드·역할 |
|---|---|
| Drawing Takeoff Rule | 레이어·블록 이름 패턴 → Quotation Master ID Code / `item_type` 매핑, 태그 별칭 사전 |
| Drawing Import | `project`, 원본(NAS 경로 또는 첨부), 상태, 추출 결과 JSON, 매칭 안 된 행, 생성된 Design Request / SO 링크 |

### 견적 물량 추출 원칙 6가지

1. 레이어 → ID Code 매핑은 도면마다 사람이 정한다. 범례가 있으면 그것을 기본값으로 쓴다.
2. 태그 별칭 사전을 Drawing Takeoff Rule에 둔다. DOOR·DOOR1040·FGD → 단일, DOOR_P → 양개, DOOR_S·ASD → 스틸, PCnnn → 폭 nnn의 PC.
3. LM의 정본은 NOTE(신규) 숫자다. 치수 합은 교차 확인용이고, 차이가 0.1%를 넘으면 표시한다.
4. 파일 안의 평면을 영역으로 나누고, 사람이 한 벌과 층을 지정한다. "파일 = 층"을 가정하지 않는다.
5. 표기 여부는 레이어 목록이 아니라 그 레이어의 치수·글자 수로 판정한다.
6. 철거·재사용 현장 규칙은 따로 둔다(현대차 판교의 `-1CLESTRA-<품목> 신규-` / `해체재사용-`).

## 도면 태그 → SO 필드 매핑 (Netflix 검증)

판정은 ○ 바로 가능, △ 일부 가능, ✗ 불가다.

| SO 필드 | 원천 | 판정 |
|---|---|---|
| `zone_name` | 엑셀 시트 이름 | ✗(도면) — SO Zone은 공간이 아니라 발주 차수다 |
| `item_type`, `item_code` | 엑셀 NAME, 블록 이름 | △ — 도어·PC·KAB·KT1·ABM은 블록, KLP·KLS·KDV는 LM 공식 |
| `width` | 도어 태그 UW, 엑셀 UW, `_CL_PC240` | ○ — UW 1100 / 1600 / 2000, PC 240 / 300 / 435 |
| `height`, `ch`, `ph` | 입면 치수, 엑셀 CH·PH(2645 / 2620) | △ — 도면 메모 2650과 달라 엑셀을 우선한다 |
| `planned_qty` | 블록·태그 개수, 엑셀 층별 열 | ○ — PC·KAB는 ±1 |
| `leaf_height` | 태그 `LH:2578` | ○ |
| `handle_direct` | 태그 `<LH>` / `<RH>` / `<RHR>` | ○ |
| `under_cut` | 태그 `UC:12` | ○ |
| `hinge`, `keeper` | 태그 `H:`, `K:` | △ — 양개 2000은 도면 H:PC, 엑셀·SO H:WC |
| `door_hw_spec` | 태그 접두어 `[GEN]`, `[GEN-1600]`, `[GEN-2000]`, `[ASD-SEC]` | △ — DHS 이름에 대응시켜야 한다 |
| `color_*` | 도면 메모 `COLOR: c7099`, 엑셀 Color 7099 | ○(단일 색) |
| `glass` | 유리 치수 레이어 | ○ |
| `project`, `job_id` | 엑셀 머리글 Job ID(`1K0-02373-000-001-00`) | ○ |
| `remark` | 메일·영업 판단 | ✗ |

## 설계 자동화 아이디어 (A1 문서 3장)

| 항목 | 내용 |
|---|---|
| A. 판넬 분할 | 벽 구간 − 도어 개구부를 모듈 규칙(`panel_module_size`)으로 나눈다. Netflix에서는 프로파일 정척 수량(KLS·KDV·KLP)이 핵심이다 |
| B. 입면도 초안 | ezdxf로 표준 블록을 배치해 DXF를 만든다 |
| C. CAD 표준화 | 동적 블록 + 속성(ZONE, ITEM, W, H, CH, HW) → Data Extraction |
| D. 실측 연동 | 실측값으로 다시 계산한다 |
| E. 유리발주서 자동 생성 | 최종 PL의 `-CLESTRA-DIM(GLASS 12T)` 폭과 개수, 높이 PH로 만든다. 평면·입면 중 한쪽만 센다. Netflix 6F에서 S-165 / S-196 / S-226과 일치했다 |

## eClestra 안의 기존 기반

- `drawing_converter`(`apps/clestra_app/clestra_app/drawing_converter/`)
  - `dwg_to_dxf.py`, `dwg_to_svg.py`
  - `pipeline.py`: `_EZDXF_MAX_DWG_BYTES` = 8MB. CSO `on_update` hook으로 미리보기를 만든다.
  - `svg_to_png.py`: `_MAX_SVG_BYTES` = 25MB
  - DWG / DXF를 PNG·SVG 미리보기로 바꾸고 캐시한다.
- Drawing Annotation과 QR 매칭은 이미지 파일만 쓴다. DWG 원본은 직접 쓰지 않는다.
- NAS 연동: `project_photo/nas.py`와 SO Scan이 DSM FileStation API와 읽기 전용 NAS 계정으로 NAS를 읽는다. SO Scan은 `01. SO Scan` 폴더만 보고, 설계 폴더 `03. dwg(backup CD)`는 동기화 대상이 아니다. NAS 썸네일 API는 pdf / dwg / xlsx에 404를 돌려준다.
- nginx `client_max_body_size`를 50m에서 150m로 올렸다(Clea, `f22c9320`). `/drawing-matcher/` location도 포함된다. 지금까지 본 가장 큰 DWG는 17MB다.
- 기존 위키 `sales-order-drawing`("도면 첨부와 자동 연계")이 4개 언어로 있다. [기존 eClestra 위키](#wiki-existing) 참고.
- A1 분석은 GitHub `unspaces/eClestra`의 origin/main(2026-12-11 확인)을 기준으로 했다. 2026-03 로컬 체크아웃에는 `zone`, `section_length`, Quotation Master가 없으므로 최신 코드 기준으로 개발해야 한다.

## Item DXF 도면 필드 (2026-12-07)

| 항목 | 값 |
|---|---|
| Custom Field | `drawing_dxf`, label "Drawing (DXF)", fieldtype Attach |
| 위치 | `insert_after` "image". Property Setter로 `field_order`를 조정해 화면에서는 Cost Code 바로 위에 보인다 |
| description | "DXF drawing of this item. Uploaded as a private file." |
| 업로더 옵션 | `public/js/item.js` refresh에서 `make_attachments_public: 0`, `allowed_file_types: [".dxf"]` |
| 패치 | `patches/add_item_drawing_dxf.py` |

- 대상: Gumi `KR-` Item 46개. 반제품 프로파일(CL-319 캐핑, 실 등)과 도어 프레임(P1B Single / Pair, C26 / C32)이다. 2026-04-17~21에 두 사람이 올렸고, 합계 14MB다.
- 패치가 하는 일
  1. Item에 붙은 .dxf File을 private으로 바꾼다.
  2. 가장 최근 파일을 `Item.drawing_dxf`에 연결한다.
  3. `File.attached_to_field`를 설정한다.
- 확인 결과: 옛 public URL(`/files/CL-319.dxf`)은 404를 낸다. 변경 전에는 로그인 없이 200이었다. 새 private URL은 로그인하지 않으면 403이다.
- Attach 필드에 `in_standard_filter`를 켜면 쓸모없는 업로드 버튼이 생겨서 켜지 않았다.
- 별도 doctype을 만들지 않은 이유: 개정 이력(Rev A → B), 다대다 연결, 승인·배포 상태, 수백 장 검색 같은 요구가 아직 없다.

### 등록 절차

1. Item 폼의 "Drawing (DXF)" 필드에 .dxf 파일을 올린다. 기본값이 private이다.
2. Item 목록 → Filter → "Drawing (DXF)" is set / not set으로 도면 유무를 거른다. 2026-12-07 기준 set 46, not set 15,255, 전체 15,301이다.

- 주의: 사이드바 첨부로 올리면 public이 된다. Item의 `make_attachments_public=1` 때문이다. 반드시 필드로 올린다. private 기본값은 클라이언트 설정일 뿐이고, 서버가 강제하지 않는다.
- Item 마스터 전반은 [Item](#item)을 본다.

## Detail Drawing — 상세도면 목록 (PR #1)

- 배경: Vladimir(해외 영업, 이메일로 소통)가 상세도면 목록을 요청했다. 약 3,000장이고 5,000장 이상으로 늘어날 예정이다. 코드 예: `+D-FPDU-C26-FGD54N-001`.
- 저장소 `unspaces/clestra_app` PR #1 "feat: Detail Drawing DocType with bulk PDF upload". 브랜치는 `claude/bold-lamport-linfxg`이고, 병합 여부는 확인이 필요하다.
- 기본 속성: module Clestra Selling, autoname `detail_code`, `allow_import`.

| 구분 | 필드 |
|---|---|
| 필터 필드(Vladimir 엑셀 열) | Product Series, Door Configuration, Door Type, Door Frame, Door Leaf, Handing(엑셀 Column12, RH / LH), Installation, Ceiling, KLPKLS(뜻 확인 필요) |
| 하드웨어 | Hinge Type, Lock Set Type, Door Closer, Cylinder/Thumbturn, Hardware |
| 상태 | `check_status`: Pending / Review / Done |
| 파일 | `drawing_pdf`(Attach), `pdf_version`, `pdf_updated_on` |

- **Bulk Upload PDFs** 버튼(FileUploader + 커스텀 method)
  - 파일명과 `detail_code`를 대소문자 구분 없이 매칭한다.
  - 파일은 private으로 저장한다. 다시 올리면 버전이 올라가고, 같은 파일은 건너뛴다.
  - "없는 도면 생성" 옵션이 있고, 매칭되지 않은 파일 요약을 보여 준다.
- 목록의 각 행에 PDF 버튼이 있다.
- 권한: System Manager, Design Manager, Design User는 전체 권한. Sales Manager, Sales Master Manager, Sales User는 read / report / print / export.

### PDF 일괄 등록 절차 (설계안)

1. Vladimir 엑셀 목록을 Data Import로 가져온다.
2. 목록 화면에서 Bulk Upload PDFs로 PDF 여러 장을 올린다. 파일명은 `detail_code` + `.pdf`다(예: `+D-FPDU-C26-FGD54N-001.pdf`).
3. 매칭되지 않은 파일 요약을 확인한다. 필요하면 "없는 도면 생성"을 쓴다.
4. 디자인팀이 `check_status`를 Pending → Review → Done으로 관리한다.

- 파일럿: PDF 12장. 006과 012가 검토 대상으로 표시됐다.
- 배포 시 주의
  - PR 설명은 Frappe `max_file_size` 기본값 10MB를 전제로 한다. 운영 업로드 한도는 [서버·배포 운영](#server-ops)을 본다. PDF 5,000장이면 약 5GB이므로 디스크와 함께 검토해야 한다(아래 "디스크" 절).
  - PR 설명은 `bench migrate`를 적고 있지만, 운영 규칙은 통째 migrate 금지다. reload-doctype으로 대상만 반영한다.
  - 12-03 이후 Custom DocPerm으로 관리하는 Clestra doctype 27개 목록에 새 doctype은 자동으로 들어가지 않는다. KC Auditor 등 권한은 Role Permission Manager에서 따로 준다. [계정·권한·HR](#permissions) 참고.

## Drawing Matcher — 벡터 도면 부품 매칭

- 저장소 eClestra, 브랜치 `claude/vector-images-drawing-matcher-rfr8h`. 2026-04-16에 질문이 나왔고, 06-12에 계획을 세워 11-19에 구현을 마쳤다.

| 구성 | 내용 |
|---|---|
| DocType | `Part Drawing`(Item별 부품 템플릿), `Assembly Drawing`(조립 도면, child table과 overlay), `Matched Part Instance`(istable, 매칭 결과) |
| API | `ingest_part_drawing`, `ingest_assembly_drawing`, `run_match`, `get_overlay_svg` |
| Page | `/app/drawing-matcher`(svg-pan-zoom) |
| 의존성 | ezdxf, PyMuPDF, svgelements, shapely, scikit-image, scipy |

- 모듈 `drawing_matcher/`
  - `parsers/`: DXF(ezdxf), SVG(svgelements), PDF(PyMuPDF), DWG(libredwg 가드)
  - `normalize.py`: SVG와 feature-index JSON을 만든다.
  - `features.py`: Hu moments와 turning function, 128점 리샘플. 크기·회전·대칭에 불변이다.
  - `match.py`: 사전 필터 뒤에 scikit-image similarity-transform RANSAC을 돌리고 confidence를 낸다.
  - `overlay.py`: 하이라이트 오버레이
- 테스트 7개가 통과했다.
- 운영 서버의 nginx `/drawing-matcher/` location은 원격 GPU 서버(clestra-server)의 매칭 서버로 연결된다. 이 브랜치 구현과 같은 것인지는 확인이 필요하다.

## DWG 읽기: libredwg 0.15는 물량, 0.13.4는 미리보기

- 문제: 서버 `/usr/local`의 libredwg 0.13.4 `dwg2dxf`
  - 5MB가 넘는 평면·입면 DWG 18개(Netflix PL-06~09 전부)에서 멈춘다.
  - 작은 파일 12개는 "Invalid sort handle code 331" 오류가 나서 ezdxf가 거부한다. SORTENTSTABLE을 지우면 읽힌다.
  - `--as r2000`은 엔티티를 잃는다. `dwgread -O JSON`은 모든 파일에서 동작한다.
  - `dwg2SVG` 폴백에는 레이어·블록이 없어 물량을 셀 수 없다.
- 0.15는 Netflix DWG 64개를 모두 읽었다. 0.13.4는 22개만 읽었다. Netflix DWG 버전은 AC1021 / 1024 / 1027 / 1032이고, 단위는 mm(`$INSUNITS=4`)다.
- **결정(세용님 2026-12-14)**: "0.13.4는 미리보기용으로 남겨 두고 0.15는 물량 산출 코드에서만 쓰도록 하는 권장안으로 확정할게요."

| 용도 | 버전 | 위치(AWS 운영 서버) | 호출 |
|---|---|---|---|
| 미리보기(PNG / SVG) | 0.13.4 | `/usr/local`(PATH) | `drawing_converter` |
| 물량 산출 | 0.15 | `/home/frappe/opt/libredwg-0.15` | 반드시 전체 경로 `/home/frappe/opt/libredwg-0.15/bin/dwg2dxf` |

- 미리보기에 0.15를 쓰지 않는 이유: 0.15의 `dwg2SVG`는 SVG를 더 크게 만든다. 8MB가 넘는 DWG 17개 중 SVG 25MB 상한에 들어가는 파일이 9개에서 3개로 줄어든다. ezdxf를 거쳐 렌더링하면 SVG가 636MB였다.
- ODA File Converter는 필요 없다.

## 분석 서버 clestra-server와 도구

- clestra-server는 Tailscale로 연결된 원격 GPU·분석 서버다. 일반 사용자 권한으로 쓰고, sudo는 없다.
  - 사양: Ubuntu 24.04, 16코어, 31GB RAM, /home 1.7TB
  - libredwg 0.15를 사용자 공간 `~/opt/libredwg-0.15`에 설치했다(`./configure --prefix=$HOME/opt/libredwg-0.15 --disable-bindings`, rpath). tarball은 `~/opt/src`에 있다.
- 분석 도구 `~/opt/takeoff`
  - venv: ezdxf 1.4.5, openpyxl, smbprotocol, xlrd
  - 스크립트: `nas.py`, `walk_all.py`, `extract.py`, `dump_xlsx.py`, `run_batch.py`, `run_all.sh`, `census.py`, `analyze.py`, `analyze2.py`, `analyze3.py`, `form_export.py`
  - 데이터: `~/opt/takeoff/data`(334MB)
- 재실행 절차
  1. `ssh clestra-server`
  2. `cd ~/opt/takeoff; . venv/bin/activate`
  3. `python analyze.py`. `run_batch.py`는 이미 처리한 파일을 건너뛴다.
- NAS 읽기: SMB로 `clestra-nas` 공유 "Clestra Korea"를 읽기 전용 계정으로 읽는다. 속도는 24MB/s로, AWS에서 DSM API로 받는 것보다 훨씬 빠르다. NAS 자격 파일은 권한 600으로 서버에 두며, 내용과 위치는 기록하지 않는다([보안 원칙](#security)).
- 검증: BIFC 22F를 다시 추출해 같은 결과를 얻었다(LM 47.235, DOOR 14, PC300 12, KAB 21). clestra-server에서 12초, AWS에서 18초 걸렸다.
- 분석 방법: 레이어 목록은 0.15 `dwglayers`로, 수량은 `dwg2dxf` → ezdxf로 뽑는다. 견적서는 SCHEDULE OF RATES·견적내역서 시트의 P열과 ROUNDUP 안 LM을 읽는다. 원본은 수정하지 않고, 내려받은 사본은 분석 후 지운다.

### 전수 분석 규모 (2026-12-14 11:12 UTC 완료)

| 구분 | DWG 수 |
|---|---|
| 설계 2011~2026 | 11,173 |
| 견적 | 1,323 |
| SO Scan | 136 |
| 라이브러리 | 2,536 |
| 합계 | 15,168 읽음, 66개(0.4%) 실패 — 대부분 2011~13년 파일 |

- 최종 결과는 채팅 보고로만 있다. A1 문서에는 아직 반영되지 않았다.

### AWS 쪽 조사 스크립트와 API

- `drawing_survey.py`: 서버에서 `bench execute`로 실행한다. NAS 두 폴더를 임시 폴더로 내려받아 읽은 뒤 지운다. 결과는 `~/drawing-survey/netflix_seoul_survey.json`(파일 목록, DWG 레이어·블록·텍스트, 엑셀 시트, PDF 앞 3쪽, eClestra SO·DR)이다. 필요한 것: `dwg2dxf`, ezdxf, openpyxl.
- eClestra 읽기 전용 API(Role "Read Only API", 2026-12-14)
  - 읽을 수 있는 doctype: Clestra Quotation, Quotation Master, PCS, Clestra Sales Order, Design Request, Door Hardware Spec
  - Project와 Item은 403이다.
  - Company가 Clestra Korea로 제한돼 CSO 1,043건 중 191건만 보인다.
- **DSM 로그인에 실패하면 최소 5분을 기다린다.** 반복해서 시도하면 DSM이 서버 IP를 차단한다. NAS 연동 운영은 [서버·배포 운영](#server-ops)을 본다.

## 라운드 ID Code 제안 (Quotation Master)

세용님 요청("라운드 코드는 제안해주세요")에 대한 제안이다. 운영 Quotation Master에는 라운드 코드가 없다.

| ID Code | 이름 | 단위·단가 | 비고 |
|---|---|---|---|
| `KDV-R200` | Mplus Double Glazed Round Partition (R200) | Nos, 751,000원 | 라운드 코너 1개 = 1 Nos. 폭이 있는 Panel 행으로 Wall LM에서 뺀다 |
| `PC-R` | Mplus Power Column Round Panel | Nos, 620,000원 | 폭 300~650 |
| `KDV-R700` | (선택) | 단가 미정 | 근거 파일 `NETFLIX MPLUS KDV(R700)-R.dwg` |

- `KDV-R200` 원가 구성: AA10 395,200, AB20 100,000, AD43 11,856, AD41 11,856, AB52 29,323, SP1 16,756.
- "Minus Glass (M2)" 197,000원/M2는 최종 견적 수량이 0이라 코드를 만들지 않았다. "ROUND(by Int.)"는 인테리어 공급분이라 대상이 아니다.
- Netflix 품목 중 Quotation Master에 이미 있는 것: KDV(판넬), `P1B-C26-4054(44)`(단일 프레임), `P1B-P-C26-4054(44)`(양개 프레임), 54T FGD A/I, PC, KABDV, KT1DV, ABM30, ABL.
- 연결할 Item 코드는 API 권한(Item 403) 때문에 확인하지 못했다. 설계팀 확인이 필요하다.
- Quotation Master 구조는 [견적](#quotation)을 본다.

## AWS 운영 서버 디스크 여유 공간

| 날짜 | 여유 공간 |
|---|---|
| 2026-11-12 | 사용률 95% |
| 2026-11-27 | 15GB |
| 2026-12-04 | 9.2GB |
| 2026-12-05 | 8.2GB |
| 2026-12-08 | 7.6GB |
| 2026-12-12 | 6.6GB |
| 2026-12-13 | 7.3GB |

- 하루 약 1GB씩 줄고 있다.
- npm 캐시 `~/.npm/_cacache`가 3.5~4.1GB다. `npm cache clean --force`는 안전하고 약 4GB를 확보한다.
- 백업 가드는 여유 공간이 3.5GB 아래면 백업을 멈춘다.
- 근본 대책은 EBS 확장인데, 아직 결정하지 않았다.
- Detail Drawing PDF(3~5GB 예상)를 들이기 전에 디스크 대책이 필요하다. 서버 운영 전반은 [서버·배포 운영](#server-ops)을 본다.

## 작업 규칙 (Drawings management 세션)

- 작업 브랜치는 2026-12-07부터 `main`이다. 이전 이름은 `zone-child-table-migration`이다.
- 커밋은 자기 파일만 경로를 지정해서 한다. `git add -A`는 금지다. 커밋·푸시는 세용님 승인 후에 한다.
- DB 덤프 `oc_migration/project_before_exxon_01800.sql.gz`는 절대 커밋하지 않는다.
- 커밋 `5280f33c`와 `d6e16935`로 되돌리거나 checkout하지 않는다. 그 커밋들의 `hooks.py`에 문법 오류가 있고, `5d2e48fa`에서 고쳐졌다.
- 통째 `bench migrate`는 금지다. reload-doctype으로 대상만 반영하고, 그 뒤 `ensure_custom_permissions`를 다시 실행한다. Python을 바꾸면 다른 세션에 공지한 뒤 restart하고, JS를 바꾸면 clear-cache를 한다.
- 데이터 수정은 Clea 명의로 한다(`as_clea()`, `clestra_app.utils.clea.run`). DB 조회는 `bench --site eclestra mariadb`를 쓰고, `set sql_select_limit=100000`을 건다.
- 화면 확인은 `bench browse`와 headless playwright로 한다.
- 공통 규칙은 [멀티 세션 운영 규칙](#session-protocol)을 본다.

## 결정 이력

- 2026-11-11 — Vladimir의 상세도면 목록은 SharePoint + PnP PowerShell 대신 eClestra 안의 Detail Drawing doctype으로 만들기를 권장했다 — 메인 테넌트가 Ocineo라서 PowerShell 앱(Microsoft Entra app) 승인이 오래 걸린다. SharePoint는 매우 느려 eClestra 개발 전에 이미 배제됐다. eClestra는 갱신이 쉽고 Sales Order와 연결할 수 있다.
- 2026-11-11 — PR #1을 작성했고, 테스트는 sandbox가 아니라 eClestra 환경에서 하기로 했다 — sandbox에는 bench가 없다. 사용자: "아뇨 eClestra 환경에서요".
- 2026-11-12 — Vladimir에게 보낼 설계 검토와 영문 이메일 초안을 작성했다. go / no-go는 세용님이 정한다 — Excel 목록과 PDF 샘플을 기다린다.
- 2026-11-19 — Drawing Matcher를 벡터 기반(DXF / SVG / PDF / DWG)으로 구현했다 — 래스터보다 훨씬 정확하고, 크기·회전·대칭에 불변이다.
- 2026-12-07 — Item DXF는 별도 doctype 없이 Item의 Attach 필드 "Drawing (DXF)"로 두고 private으로 바꿨다 — 사용자 지시. 개정·승인 관리 요구는 아직 없다.
- 2026-12-14 — clestra-server에 libredwg 0.15를 사용자 공간에 설치하고, NAS를 SMB로 직접 읽어 전수 분석했다 — AWS DSM API보다 빠르고 서버 자원이 크다(사용자 "네").
- 2026-12-14 — libredwg 0.13.4는 미리보기용, 0.15는 물량 산출용으로만 쓴다. ODA는 쓰지 않는다 — 0.15는 64/64를 읽지만 SVG 크기 상한을 넘긴다.
- 2026-12-14 — 자동화 PoC 1순위를 디자인팀 선제작요청서 엑셀 가져오기로 권장했다. 도면 파싱은 검증용 2순위다 — Netflix에 DR이 없고, SO가 실제로 엑셀을 보고 입력된다.

## 미결 사항

- [ ] 2026-12-07 — Item DXF 변경 3개 파일(`patches/add_item_drawing_dxf.py`, `public/js/item.js`, `patches.txt`)을 main에 커밋·푸시할지 — Waiting on Seyong (보드 #106)
- [ ] 2026-12-07 — 유리 실 6종(KR-SEAL-MP-1076T, 10T, 1276T, 12T, MPSVC-10T, MPSVC-12T)이 DXF 하나를 공유한다 — 업로더 확인 필요
- [ ] 2026-12-07 — DXF private은 클라이언트 기본값일 뿐이고, 사이드바 첨부는 public이 된다 — 서버 강제 없음, 미결
- [ ] 2026-11-12 — Detail Drawing go / no-go, Vladimir의 Excel 목록과 PDF 샘플, PR #1 병합 여부 — Waiting on Seyong (보드 #33)
- [ ] 2026-11-12 — Detail Drawing 필드 KLPKLS의 뜻 — 확인 필요
- [ ] 2026-11-19 — Drawing Matcher 브랜치와 운영 `/drawing-matcher/`(clestra-server 매칭 서버)가 같은 것인지 — 확인 필요
- [ ] 2026-12-13 — AWS 디스크 여유가 하루 약 1GB씩 준다(7.3GB). EBS 확장 — 미결정 ([서버·배포 운영](#server-ops))
- [ ] 2026-12-14 — libredwg 0.15 SVG 크기 문제의 근본 해결 — 미정(미리보기는 0.13.4로 회피)
- [ ] 2026-12-14 — 라운드 ID Code(`KDV-R200`, `PC-R`, `KDV-R700`) 등록 — 제안만 함, 운영 미반영
- [ ] 2026-12-14 — Quotation Master 양개 프레임 `P1B-P-*` 행의 `door_set_type`이 "Single Door"다 — 데이터 오류 의심, 확인 필요
- [ ] 2026-12-14 — Netflix 최종 견적 기준 파일(261021 "260710 저철분 (야간) (층별) (양개 제외)" 시트 + 추가분 "261021" 시트, 20,500,000원) — 영업 확인 필요
- [ ] 2026-12-14 — A1 문서의 제안(suggestion) 대부분이 미수락이고, 전수 분석 최종 결과가 문서에 없다 — 세용님 수락 대기
- [ ] 2026-12-14 — 읽기 전용 NAS 계정에 dwg·docker share 권한도 열려 있다 — 권한 축소 권고, 미적용 ([보안 원칙](#security))
- [ ] 2026-12-14 — 선제작 시트 설계 결정 4건(시트 vs 업로드, 층별 수량 데이터화, 엑셀 PDF 대체, 착수 시점) — 결정 대기 ([Clestra Sales Order](#sales-order), 보드 #122)

## 관련 페이지

- [도면 작도 규칙](#drawings) — 레이어·블록·도어 태그·LM·유리 규칙(파서가 따를 규칙)
- [Design Request](#design-request) — 현재 설계 업무 흐름과 Netflix 예시
- [Clestra Sales Order](#sales-order) — 선제작 시트, HW Spec Item Rule
- [견적](#quotation) — Clestra Quotation, Quotation Master, PCS
- [Item](#item), [서버·배포 운영](#server-ops), [보안 원칙](#security), [Clea·AI](#clea-ai)
- [결정 로그](#decisions), [미결 사항](#open-issues)

## 출처

- "Drawings management" 세션 — 2026-11-23 ~ 12-14. 11-12 ~ 11-22는 12-07 요약과 보드 #33 기록으로만 확인했다.
- "Drawing list automation setup" 세션 — 2026-11-11(전체)
- "Use vector images for drawing matcher accuracy" 세션 — 2026-04-16 질문, 06-12 계획, 11-19 완료 보고
- "Netflix Seoul 프로젝트 파일 검증" 세션 — 2026-12-14(전체)
- "eClestra Main" 세션 — 2026-12-03 ~ 12-14(libredwg 경로, `drawing_converter`, NAS 권한)
- "Sales Order" 세션 — 2026-12-03 ~ 12-14(선제작 시트 설계)
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW (2026-12-14, rev 97, 제안 다수 미수락)
- 아티팩트 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd (2026-12-14)

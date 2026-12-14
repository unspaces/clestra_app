# Project · Project Group · Job ID

> **요약** 프로젝트 마스터는 **Project Group**(고객·현장 단위, Job ID 1개) → **Project**(계약 단위, MPR + Contract No) → 거래 문서(CSO, DR, PBM, DHS, Work Schedule …)의 계층이다. Project ID는 `PROJ-{mpr}-{job_id}-{contract_no}-###`이다.
> Job ID는 국가 prefix가 붙은 5자리 번호로 자동 배정되고, 계약번호는 Job 안의 최대값 + 1로 자동 부여된 뒤 저장 후 잠긴다. 바꿀 때는 "Change Contract No" 버튼과 MPR 변경 연쇄를 쓰며, 제출된 SO가 있으면 막힌다.
> Job ID·MPR·계약번호는 CSO·DR·PBM 이름과 여러 문서의 복사본에 들어간다. 공장 PBM의 job_id는 자동으로 바뀌지 않으므로 Job ID 변경 전 공장 협조가 필요하다.
> 코드 자리별 뜻(Job ID 국가 prefix, MPR 구조)은 [코드·ID 체계](#codes)에 있다.

## 계층과 개념

```
Customer (법인, End Client)
  └─ Project Group  ── Job ID 1개, 건물·브랜드·현장 단위
       └─ Project   ── 계약(층·차수) 단위: MPR + Contract No
            ├─ Design Request (DR)        ├─ Door Hardware Spec (DHS)
            ├─ Clestra Sales Order (CSO)  ├─ Work Schedule
            ├─ PBM / BMP                  ├─ SO Scan, Project Photo, Project References
            └─ PCS (예산서, 1건)
```

- **Job ID의 의미**: 연속성, 그리고 "같은 Job = 같은 사양(CH, Color)". One Clestra 시절 번호가 eClestra에서도 이어진다. 진행 중 프로젝트는 이미 등록돼 있으므로 Project 목록 필터로 찾는다.
- 같은 Customer라도 다른 건물이면 새 Project Group을 만든다. 공장과 관계자에게 알리면 여러 건물을 한 Job ID에 둘 수도 있다.
- Project 이름 예: `Google Korea GFC 22F`. `project_name`은 전사 유일이다.
- 레거시 One Clestra 데이터 원칙(2026-11-27, 세용님): mpr + job_id + contract_no가 다르면 병합하지 않는다. job_id가 같으면 Project Group으로 묶는다.
- 담당 세션: "Project & Project Group"(2026-11-12~). Project doctype 필드 추가·Project 생성·Project Dashboard·Work Schedule은 이 세션 소유이다(Main 세션은 Project 필드를 추가하지 않는다).

## 용어

| 용어 | 뜻 |
|---|---|
| Project Group | 고객 + 현장 묶음. Job ID 1개. 필수: company, project_group_name, customer |
| Job ID | 국가 prefix 1자리 + 번호, 총 5자리. doctype `Job ID`(autoname `field:job_id`) |
| Project | 계약 단위. 필수: mpr, project_group_id, contract_no, project_name(UNIQUE) |
| MPR Code | 주문유형 · 공장(국가) · 지역 3자리 코드(예 `1K0`). doctype `MPR Code`(autoname `field:mpr`) |
| Contract No | Job 안의 계약 순번, 3자리 zero-pad(예 `001`, `121`) |
| `-X` 그룹 | Job ID가 아직 배정되지 않은 Project Group(예 `KR-TOSS BANK-X`, 5개) |
| OC SO / OC Hardware Spec | Oracle(One Clestra) 시절 주문서·하드웨어 사양 이관본 |
| SO Scan | 과거 SO 스캔 PDF. Project Connections의 Sales 그룹에 표시 |
| Project References | 사진 앨범(레퍼런스) doctype. Project와 별개로 유지 → [프로젝트 사진](#project-photo) |

## 데이터 모델

### Project Group (live 기준)

| fieldname | 타입 | 비고 |
|---|---|---|
| `company` | Link Company | 필수 |
| `project_group_name` | Data | 필수 |
| `job_id` | Link Job ID | 최초 저장 전에만 편집(Property Setter: `read_only_depends_on = eval:!doc.__islocal`) |
| `customer` | Link Customer | 필수, "End Client" |
| `building_address` | Link Address | |
| `abbr` | Data | fetch company.abbr |
| `from_oracle_migration` | Check | Oracle 이관 그룹. 켜져 있으면 Job ID prefix·중복 검사 생략 |

- 이름: repo autoname `format:{job_id}-{project_group_name}`. live 이름은 회사 약어가 앞에 붙은 형태이다(예 `KR-APPLE KOREA 아셈타워-01693`, `KR-CGB 차병원 판교-02337`, `KR-CIC-02393`, `KK-1J0-30563`). 정확한 live autoname은 확인 필요.
- 권한(repo): System Manager · Projects Manager rwcd, Projects User 읽기.

### Project (ERPNext 표준 + Custom Field)

| fieldname | 타입 | 비고 |
|---|---|---|
| `project_group_id` | Link Project Group | 필수 |
| `mpr` | Link MPR Code | 필수. 저장 후 read-only(project.js, 2026-12-03). 변경은 서버 가드 + 연쇄 rename |
| `contract_no` | Data | 자동 부여, 저장 후 잠금 |
| `project_name` | Data | UNIQUE. 저장 시 `clean_spaces`(앞뒤·중복 공백 정리, 55598634) |
| `customer`, `project_group_name`, `job_id`, `company` | fetch `project_group_id.*` | read-only |
| `oc_project_name` | Data | Oracle 원본 프로젝트명(3,955건 채움) |
| `project_year` | Data(4자리) | `oc_proj_no`가 `PRJYYYYMM-NNNN`이면 그 YYYY, 아니면 생성 연도 |
| `disclosure`, `industry`, `reference_link`, `reference_remark` | 레퍼런스 | 2026-12-02 추가(d8c2e99a) |
| `end_client`, `edit_proj_name`, `company_abbr`, `project_name_region`, `project_segment`, `general_contractor` | repo Custom Field | 총 17개(`add_project_custom_fields`) |

- 제안 필드(보드 110, 미결): `sales_person`(Link User), `contract_status`(Waiting / Almost Contracted / Contracted), `planned_color`(Data).
- 권한(`custom_permissions.py`, after_migrate마다 재적용): Projects User 읽기 전용, Sales Master Manager rwcd, Sales Manager / Sales User / Manufacturing Manager / User / Design Manager / User 읽기·쓰기.

### MPR Code · Job ID doctype

- `MPR Code`: `order_type`, `country_code`, `local_currency`(라벨 "Region"), `mpr`(read-only, unique). live 39건. Clestra App과 Clestra Manufacturing 두 모듈에 같은 이름 폴더가 있고 live는 Manufacturing을 쓴다.
- `Job ID`: `job_id`(Data, unique) 하나. live 184건(2026-12-04 Main 조사).
- 코드 구조 → [코드·ID 체계](#codes).

### job_id 복사본 (denormalized)

| 저장 방식 | doctype |
|---|---|
| `project.job_id`를 fetch | CSO, PBM, DR, Billing Master Preview, Work Schedule, Service Request, Glass Blind PO |
| Data로 저장(자동 갱신 안 됨) | SO Archive Index, Packing List PBM Item |

- CSO·DR의 mpr / job_id / contract_no는 Link가 아니라 Data + fetch_from이다. Job ID를 Link하는 곳은 Project Group, Project, PBM뿐이다.
- 그래서 Job ID·그룹 rename 때 이 문서들의 값은 따로 갱신해야 한다(특히 공장 PBM).

## 신규 Project 생성 절차

1. Project Group이 없으면 만든다: company, project_group_name, customer를 넣는다.
   - Job ID를 비워 두면 자동 배정(`next_job_id`)된다. 직접 넣으면 국가 prefix가 맞고 쓰지 않은 번호여야 한다.
   - 새 그룹은 자동 Job ID를 쓰는 것이 원칙이다.
2. Project Group에서 Create > Project를 누른다. `project_group_id` · `customer` · `job_id` · `company`가 채워진다.
3. `mpr`을 고른다. `contract_no`는 자동 부여(`assign_contract_no`)된다. `project_name`을 넣는다(전사 유일).
4. 저장하면 이름이 `PROJ-{mpr}-{job_id}-{contract_no}-###`로 정해진다. 빈 구성요소는 `X`.
5. 이후 DR · CSO · PBM은 `project` Link로 MPR · Job · Contract를 fetch해 각자의 ID를 만든다.

## Job ID 배정 규칙 (`utils/codification.py`, live)

- `next_job_id`: prefix별 최대값 + 1.
- `assign_job_id_to_project_group`: 사용자가 넣은 job_id가 비어 있는 번호면 그대로, 아니면 다음 번호.
- Project Group validate: 국가 prefix 강제("only the last 4 digits are editable"). 네이티브 그룹은 `_enforce_unique_job_id`로 중복 차단. `from_oracle_migration`이면 검사 생략.
- `reassign_native_group_job_id`, `_rekey_group_to_job_id`: 그룹 docname과 하위 Project 이름만 바꾼다. **SO 이름·serial은 다시 쓰지 않는다.**
- Project job_id 변경 연쇄: `propagate_job_id_change` → `rekey_project_name` → `design_request.rename_for_job_id`.

### Job ID를 바꾸기 전에

- 공장 PBM의 job_id, Data로 복사된 SO Archive Index · Packing List PBM Item은 자동으로 바뀌지 않는다.
- 세용님 결정(2026-12-14, FB-00362): "변경은 가능하지만 공장의 Project Billing Master의 job id도 변경해야 하므로 미리 협조를 요청한 후 다시 변경을 요청하라고 전해주세요."
- K.K. 재매핑 요청(12건, 보드 121): 30564→30556, 30563→30553, 30562→30008, 30561→30555, 30560→30554, 30559→30506, 30558→30360, 30557→30011, 30556→30531, 30555→30155, 30554→30324, 30553→30551.
  - 서로 겹치는 번호가 있어 체인 순서대로 바꿔야 한다.
  - 영향: 승인된 CSO가 있는 그룹 8개(CSO 15건), Cathay QR 라벨 163장. Barclays는 구미 Production Schedule에 있다.
  - 요청 매핑 파일: `/home/frappe/backup-local/kk-job-id-20261214/requested_mapping.json`.

## 계약번호는 자동 부여되고 저장 후 잠긴다 (`utils/project_naming.py`)

- `assign_contract_no`: 같은 Job(Job 미정이면 같은 그룹)의 contract_no 중 `REGEXP '^[0-9]+$'`인 값의 `MAX(CAST(... AS UNSIGNED))` + 1, 3자리 zero-pad. **취소된 문서도 센다.** 새 Project Group의 첫 Project는 `001`.
- `guard_contract_no`: 저장 후 잠금, 같은 Project Group 안 중복 차단. 비어 있는 옛 자료만 편집할 수 있다.
- 오류 문구: "Duplicate Contract No", "Contract No is locked", "Submitted Sales Order exists".

### "Change Contract No" 버튼 (3안, 2026-12-02 배포, a4980cf6)

대화창: Current / New Contract No, "Numbers already used in this job". Change를 누르면:

1. Project를 rename한다(새 contract_no 반영).
2. 해당 Project의 모든 DR을 rename한다(제출된 DR 포함).
3. Draft CSO를 rename하고 SO Archive Index의 mpr / contract_no를 갱신한다.
4. Draft PBM의 `contract_no`(fetch 사본)만 SQL로 갱신한다. 제출된 PBM은 그대로 둔다.
5. 댓글이 남는다. 취소된 SO는 번호를 유지한다.
6. 제출된 CSO가 있으면 차단된다 → 사용자가 Cancel + Amend해야 한다.

- 구현: `_rename_children_for_contract`, `change_contract_no`, `propagate_contract_no_change`.
- 예: `PROJ-3J0-00149-122-001` → `-121-001`, Draft SO → `SO-3J0-00149-121-001-12067-01`(2026-12-03, 사용자 "121이 맞겠어요").

### 임시(Provisional) 계약번호 설계안 (보드 107, 미결정)

| 표기 | 뜻 | 저장값 |
|---|---|---|
| `P` | 표시 전용 임시(화면 `003P`) | `003` |
| `L` | Lost(실주)로 번호 반환 | `003L`, 두 번째 반환 `003L2` |

- L로 반환하면 다음 계약이 `003`을 다시 쓴다. `X / C / D / V`는 다른 의미와 충돌하므로 쓰지 않는다.
- 미결 질문: 임시 상태에서 SO 제출을 막을지, DR `request_type` "Design"이면 자동 임시로 할지.

## MPR 변경

- MPR 칸은 저장 후 read-only(project.js). 서버 측 `guard_mpr_change` + `propagate_id_change`가 Project · DR · Draft CSO 이름을 연쇄로 바꾼다(d49747a8, 2026-12-03). 제출된 CSO가 있으면 막힌다.
- 바꾸면 "Project ID updated" 창과 댓글이 남는다.
- 위키 project 페이지 12-03 "MPR 바꾸기" 절은 "MPR은 잠기지 않는다"고 적었다. 이후 read-only로 바뀐 것과 맞는지 확인 필요. "Change MPR" 버튼 추가는 세용님 결정 대기(보드 97).
- 배경: DR 이름이 MPR 변경(3K0 → 1K0)을 따라가지 않았던 문제(FB-00349, 보드 48, 예 `DR-3K0-99999-1000-01` → `DR-1K0-99999-1000-01`).
- 2026-12-03 정정(보드 87 결정 "MPR칸을 기준으로 ID를 업데이트"): 이름 ≠ 계약번호 Project 10건, MPR 불일치 18건 rename. 예 `PROJ--02340--001` → `PROJ-1K0-02340-000-001`, `PROJ-1KO-02047`의 문자 O → 숫자 0.

## project_name 유일성

- DB collation `utf8mb4_unicode_ci` 때문에 전각 공백(U+3000)과 일반 공백, 대소문자 차이를 같은 이름으로 본다. 병합·이관 때 충돌 원인이 된다.
- 2026-11-27 결정: 프로젝트 이름은 바꾸지 않고, 선택 화면에 "계약번호 · 연도"를 표시한다. 1,012건 이름 변경 취소 — 링크·복사본 11,000여 건 영향을 피하려고(세용님 결정).

## 병합

1. Project 폼 "Merge into..." 버튼(`project_merge.js`) → `frappe.client.rename_doc(merge=1)`.
2. `rename_doc(merge=True)`는 **원본(source)의 값을 버리고** 대상(target) 값을 유지한다. 필요한 값은 병합 전에 대상으로 옮긴다.
3. project_name UNIQUE 제약 때문에 이름 변경 순서를 조정해야 한다.
4. 대응표 백업: `/home/frappe/backup-local/project-merge-20261127/`.

| 시기 | 병합·정리 |
|---|---|
| 2026-11-12 ~ 11-27 | 중복 Project 47건 + APPLE 054건 병합, Project Group 2건 병합(01693, 02337) |
| 2026-06-10 ~ | One Clestra 이관에서 생긴 "-001" 쌍둥이 Project 99쌍 — 병합 미결 |
| 2026-12-14 | `PROJ-1K0-02360-000-001`과 `-002`(Netflix 중복)는 병합하지 않음(사용자 결정). 02360 = 목업 + R200, 02373 = 본 물량 |

## SO Scan 기반 신규 Project 590건

- 2026-11 생성. customer `UNKNOWN MIGRATED`, 계약번호·연도는 비우고 MPR은 PDF에서 판독. SO Scan 문서를 Project에 연결하기 위해서다(사용자 확인 후 진행).
- 남은 일(보드 53): 보류 Job 01745 / 02152 / 10839 이름, MPR 공란 20건(중국 4건은 `1V1`~`1V6` 필요, USA 01567은 `3U0` 등록 필요), 590건 `project_year`.

## Project 대시보드 (60ba6331)

| Connections 그룹 | doctype |
|---|---|
| Sales | Clestra Sales Order, Design Request, SO Scan |
| Photos | Project References, Project Photo |
| Site | Work Schedule |
| Specs | Door Hardware Spec, OC Hardware Spec |

- One Clestra SO는 Connections에 표시하지 않는다. Frappe Connections 건수는 권한 hook을 무시한다(보드 82).
- Activity heatmap: 현장(site) `#2490EF`, 설계(design) `#F5A623`, 생산(production) `#29A56C`, hover 시 popover.
- `project_dashboard.py`의 'Cancelled' 필터 수정은 live 반영·미커밋 상태였다(마지막 확인 시점).

## Work Schedule (공사 스케줄, 보드 103)

- 이름 `WS-.YY.-.####`. 41건, 팀별 Gantt. Workspace Site Operation과 Selling에 바로가기.
- 미결: PM팀 검토(팀 목록·필드·22개 Project 연결), 실측 / 철거 / 설치를 여러 bar로 분리, 휴가·팀 불가 표시, 커밋 여부.

## Fabrication Schedule → Project 연결 (보드 110, 진행 중)

- 페이지 `/app/fabrication-project-match`: 공장 Fabrication Schedule 행을 Project에 매칭한다. `create_project` 확인 큐를 운영한다.
- 진행: 164개 그룹, 2차 판정 중, 181행 중 13행 연결(마지막 확인 시점).
- 매칭 오류 수정: Link 박스 선택 시 save 요청이 2번 나가 두 번째가 오류로 보였다(첫 번째는 저장됨) → 행당 1회 저장(미커밋).
- 영업 담당 이니셜(KSG, KKW, LJK, JHB, SWS, LSJ/Jenny, JER, KTH, YBS, YSH)을 User에 매핑해 쓴다. LSJ와 Jenny가 같은 사람인지 확인 요청 중(보드 14).
- 남은 쟁점: CH-FRANCE CIC의 company(Illkirch vs Paris), `UNKNOWN MIGRATED` 고객 처리, 한국/해외법인 중복 쌍 병합(예 GSK TAIWAN 11274), 제안 필드 3개.
- Fabrication Schedule / Production Schedule doctype 자체는 Main 세션이 월간보고용으로 만들었다(df9b60c5, 2026-12-04).

## 레퍼런스 정보

- Project에 `disclosure`, `industry`, `reference_link`, `reference_remark`를 두고, 사진 앨범 Project References는 유지한다(2026-12-02). 비어 있는 Project 필드는 앨범 값으로 채웠다.
- 앨범 953/967개가 Project에 연결되지 않았고 사진은 30,312장이다(2026-12-02). 사진·앨범 연결은 [프로젝트 사진](#project-photo).

## 운영 메모

- 데이터 수정은 Clea 명의로 한다: 스크립트는 `from clestra_app.utils.clea import as_clea; as_clea()`, bench execute는 `clestra_app.utils.clea.run`. 스키마 작업은 예외 → [멀티 세션 운영 규칙](#session-protocol).
- 배포(HUP) 게이트: gunicorn 마스터 시작 시각 이후 바뀐 .py 확인 → 문법 검사 → 다른 세션의 미커밋 .py 확인 → Feedback이 "Waiting for Approval"이면 HOLD. reload-doc 전 DB ↔ JSON DocField diff → [서버·배포 운영](#server-ops).
- 권한은 Custom DocPerm으로만 바꾼다. 필드 description은 영어로 쓴다.
- 위키 project 페이지에 12-02 "Contract No" 절, 12-03 "MPR 바꾸기" 절이 있다. 스크린샷은 PROJ-3K0-02076-003-001(UBS)로 찍었다. job-id 페이지(KR 전용, 2026-08-06)가 Job ID 의미를 설명한다.
- `bench backup`이 goofys 마운트 오류로 실패하면 `--backup-path`를 지정한다.

## 결정 이력

- 2026-06-10 — One Clestra → eClestra Project 이관("-001" 쌍둥이 99쌍 발생) — 병합은 미결.
- 2026-08-06 — Job ID 위키 페이지 신설 — One Clestra 번호를 이어 쓰는 규칙과 "같은 Job = 같은 사양"을 알리려고.
- 2026-11-12 ~ 11-27 — 중복 Project 47건 + APPLE 054건, Project Group 2건 병합 — 이관 중 생긴 중복 정리.
- 2026-11-12 ~ 11-27 — SO Scan 기반 신규 Project 590건 생성 — SO Scan 문서를 Project에 연결.
- 2026-11-12 ~ 11-27 — `oc_project_name`, `project_year` 추가, 저장 시 `clean_spaces` — 원본명 보존, 공백 불일치 방지.
- 2026-11-27 — 프로젝트 이름은 바꾸지 않고 "계약번호 · 연도" 표시 — 링크·복사본 11,000여 건 영향 회피(세용님).
- 2026-11-27 — 레거시 데이터는 mpr + job_id + contract_no가 다르면 병합하지 않고, job_id가 같으면 Project Group으로 묶음 — 세용님 의도.
- 2026-12-02 — 레퍼런스 필드 4개 추가(d8c2e99a), Project References 앨범 유지 — 레퍼런스를 Project에서도 관리.
- 2026-12-02 — "Change Contract No" 3안 배포(a4980cf6) — 계약번호 변경 시 Project · DR · Draft CSO 일괄 rename, 제출 CSO는 Cancel + Amend 강제.
- 2026-12-02 — MPR Region `7 = Oversea Project` 추가, `1V7` / `2V7` 생성(FB-00353) — 해외 프로젝트 구분.
- 2026-12-03 — 이름 ≠ 계약번호 10건, MPR 불일치 18건 rename — 보드 87 결정 "MPR칸을 기준으로 ID를 업데이트".
- 2026-12-03 — MPR 칸 저장 후 read-only, 변경 연쇄·가드(d49747a8). 99999 그룹(테스트) 2건은 그대로 둠 — 사용자 결정.
- 2026-12-03 — 데이터 쓰기는 Clea 명의 — 변경 이력 주체 일원화.
- 2026-12-08 — Clea `project_specs` 규칙 확정, OC SO · OC Hardware Spec을 Clea 허용 목록에 추가(6f947b09, a4a75b82) — 규칙은 [Clestra Sales Order](#sales-order).
- 2026-12-11 — 다른 세션의 미커밋 .py 확인을 HUP 절차에 추가 — HOLD 전 HUP으로 FB-00359가 의도치 않게 배포된 사고 재발 방지.
- 2026-12-14 — FB-00362(K.K. Job ID를 현지 ID와 일치: 예 `1J0-00556-00` → `1J0-30556-00`)는 공장 협조 후 재요청으로 회신, Resolved — PBM job_id가 자동 갱신되지 않음.
- 2026-12-14 — 02360 / 02373 Netflix 중복 Project 병합하지 않음 — 사용자 결정.

## 미결 사항

- [ ] 2026-12-14 — K.K. Job ID 재매핑 12건(FB-00362), 공장 협조 후 재요청 — Waiting on Others (보드 #121)
- [ ] 2026-12-14 — Shirleyley 그룹이 받을 Job ID, Mckinsey Azabudai의 현지 ID, 기존 그룹 추가 여부 — 세용님 답변 대기(Sales Order 세션에서 넘어온 Job ID 직접 입력 건)
- [ ] 2026-12 — MPR 2번째 자리가 숫자인 Project 7건(`000` / `001` / `110` / `113`: Singapore UBS / Prudential / Protelindo, Paris BOSCH, 테스트 3) — 미결 (보드 #120)
- [ ] 2026-12 — Fabrication Schedule → Project 연결 — 진행 중 (보드 #110)
- [ ] 2026-12 — 임시 계약번호(P/L) 설계 — 미결정 (보드 #107)
- [ ] 2026-12 — Work Schedule: PM팀 검토, bar 분리, 휴가 표시, 커밋 — Waiting on Seyong (보드 #103)
- [ ] 2026-12 — "Project MPR 칸 잠금": Change MPR 버튼, project.js 커밋 여부 — Waiting on Seyong (보드 #97)
- [ ] 2026-12 — 레퍼런스: 이름 매칭된 앨범 178개 검토 엑셀, 590건 `project_year`를 SO Scan 발행일로 채울지, Disclosure/Industry의 원천(Project vs 앨범) — 미결 (보드 #77)
- [ ] 2026-12 — Project Disclosure 기준 — 대기 (보드 #64)
- [ ] 2026-12 — SO Scan 신규 프로젝트: 보류 Job 이름, MPR 공란 20건, 연도 — 사용자 대기 (보드 #53)
- [ ] 2026-12 — APPLE 01693 그룹의 contract 047 중복 — 담당자 확인 대기 (보드 #44)
- [ ] 2026-12 — LSJ와 Jenny 동일인 여부 — 확인 요청 (보드 #14)
- [ ] 2026-12 — Industry를 customer_group에서 가져오기 — On Hold (보드 #13)
- [ ] 2026-12 — `-X` Project Group 5개 Job ID 배정 — 미결 (보드 #10)
- [ ] 2026-06-10 — "-001" 쌍둥이 Project 99쌍 병합 — 미결
- [ ] 2026-12-03 — `DR-1K0-02387-001-01`이 `DR-7K0-02387-001-01`과 충돌 — Design Request 세션에 전달(확인 필요)
- [ ] 2026-12 — Work Schedule 파일, `project_dashboard.py`('Cancelled' 필터), project.js, fabrication match 수정이 live 반영·미커밋 — 커밋 승인 대기
- [ ] 2026-12 — 미등록 MPR `1V0`, `3U0` — 확인 필요

## 관련 페이지

- [코드·ID 체계](#codes) — Job ID 국가 prefix, MPR 구조, 문서 ID 형식
- [Clestra Sales Order](#sales-order) — SO 이름, 데이터 해석 규칙
- [Design Request](#design-request) — DR 이름 연쇄 변경
- [PBM](#pbm) — 공장 PBM의 job_id
- [견적·PCS](#quotation) — PCS(Project당 1건)
- [프로젝트 사진](#project-photo) — Project References, Project Match
- [One Clestra 레거시 이관](#one-clestra) — OC SO, SO Scan, 쌍둥이 Project

## 출처

- "Project & Project Group" 세션 (2026-11-12 ~ 2026-12-14; 직접 열람 2026-11-27 ~ 12-14, 이전은 요약)
- "Wiki" 세션 (2026-07-30 ~ 2026-12-14) — project, job-id, project-codification 위키 페이지
- "Photo" 세션 (2026-11-26 ~ 2026-12-14) — project_year, 레퍼런스 필드
- "Design Request" 세션 (2026-11-27 ~ 2026-12-14) — DR 연쇄 rename, FB-00349
- "PBM (Project Billing Master)" 세션 (2026-11-30 ~ 2026-12-14) — Draft PBM contract_no 갱신
- "Sales Order" 세션 (2026-08-25 ~ 2026-12-14), "One Clestra" 세션 (2026-08-21 ~ 2026-12-14) — 레거시 병합 원칙
- "eClestra Main" 세션 (2026-12-03 ~ 2026-12-14) — Fabrication / Production Schedule, 모듈 조사
- "Netflix Seoul 프로젝트 파일 검증" 세션 (2026-12-14) — 02360 / 02373
- GitHub `unspaces/clestra_app` (코드 기준 `9d1ae84`) — `utils/project_naming.py`, `add_project_custom_fields`, project*.js
- 아티팩트 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd (2026-12-14)
- 아티팩트 "eClestra Permission Assignment Worksheet" — https://claude.ai/artifact/LR2UZmFakdXAxsFebqFR4b (2026-07-31)

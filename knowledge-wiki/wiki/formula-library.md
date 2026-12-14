# Formula Library

> **요약** Formula Library는 BOM 품목의 치수(폭·높이·Leaf·Open 치수)와 수량, 견적 원가를 계산하는 수식 저장소다. [PBM](#pbm), Sales Order Formula(SOF), [견적](#quotation) 엔진이 이 수식을 실행한다.
> 먼저 알 것: ① Conditional 수식은 **위에서부터 처음 맞는 행이 이긴다** — 좁은 조건을 위에 둔다. ② 조건은 Item 코드 대신 **도어 속성**으로 쓰고, Formula Code Set은 보조 수단이다.
> ③ 수식을 고쳐도 이미 계산된 PBM·SO 값은 Get BOM Items(Get Sub Assembly Items)를 다시 돌리기 전까지 바뀌지 않는다.

## 세 엔진이 같은 수식을 쓴다

- 규모: 문서 270건, 조건행 628개(2026-11-30 기준). Formula Type은 General 145 / Conditional 122 / Value 3건. Status는 모두 Active.
- 쓰는 곳:
  - **PBM** — BOM 행의 치수 Link를 `process_field`가 계산([PBM](#pbm)).
  - **SOF**(Sales Order Formula) — SO 품목의 Leaf 폭·높이를 `compute_leaf_dimensions`로 계산.
  - **견적** — Quotation Master·Costing Template의 Cost Code 수식([견적](#quotation)). PCS 예산 원가도 이 결과를 쓴다.
  - **VP BOM** — `VP BOM.formula`.
- 주 작성자: hj.kim(Clestra Korea). 구조 변경 결정은 세용님이 한다. 담당 세션: "Formula Library"(Formula Library, Sales Order Formula 소유).
- 2026-12-04부터 사람이 저장한 수식은 세션이 자동 검토한다(아래 "검토 파이프라인").

## 데이터 모델

### Formula Library 필드

| 필드 | 형식 | 의미 |
|---|---|---|
| `formula_name` | autoname `field:formula_name` | 문서 이름(사용자가 알기 쉽게 정함) |
| `formula_type` | — | General / Conditional / Value |
| `category` | — | Size Calculation / Quantity Adjustment / Cost Estimation / Empty Value / Default / Quotation |
| `company` | Link | 수식 소속 회사 |
| `pbm_only` | Check | 켜면 SOF Leaf 치수 자동 계산에서 제외(`_so_usable_ref`) |
| `status` | — | 표시용. 어떤 코드도 읽지 않는다 |
| `formula` | Code | General 식, 또는 Conditional의 자동 생성 코드 |
| `conditions` | Table(Condition Formula Detail) | 조건행. 필수 조건 `eval:doc.formula_type == 'Conditional' && !doc.base_formula` |
| `base_formula` | Link Formula Library | 2차 수식의 1차(베이스). Conditional일 때 보임 |
| `derived_expression` | — | `{BASE}` 템플릿. base_formula가 있으면 보이고 필수 |

- Condition Formula Detail(CFD) 행 필드: `condition`, `result_formula`, `else_condition`, `description`.
- `track_changes = 1`(2026-11-10, 85ff73b7).

### BOM은 치수 필드마다 Formula Library를 Link한다

- BOM Item에 `formula_library`라는 단일 필드는 **없다**.
- BOM Item(DocField)과 BOM / BOM Creator / BOM Creator Item(Custom Field)에 치수 필드마다 Link 열이 있다(17개):
  `width`, `depth`, `ph`, `pw`, `ch`, `leaf_width`, `leaf_height`, `open_width`, `open_height`, `panel_trh`, `panel_crh`, `under_cut`, `ceiling_visible`, `base_visible_h`, `abl_a`, `abl_b`, `qty_custom`.
- 사용량 예(2026-12-01): `leaf_width` 727행, `leaf_height` 490행.

### 그 밖의 참조

| 참조 위치 | 필드 |
|---|---|
| Sales Order Formula | `width_formula_ref`, `height_formula_ref` |
| Quotation Master | `{code}_formula`(AA10, AC40, AB20, AB44, AC33, AB30, AC34, AD43, AD41, AB52, SP1) |
| Quotation Costing Template Item / Quotation Cost Code Item | `formula` |
| VP BOM | `formula` |

- 관련 doctype: **Formula Code Set**, **Formula Variable**, **Sales Order Formula**. 세 doctype 모두 2026-12-03부터 Custom DocPerm이라 권한은 `/app/permission-manager`에서만 바꾼다([계정·권한·HR](#permissions)).
- SOF는 autoname `field:item_code`. `apply_to_sales_order`가 `get_cached_doc("Sales Order Formula", row.item_code)`로 찾는다.

## Formula Type 3종과 조건행 평가

| Type | 쓰는 법 | 예 |
|---|---|---|
| General | 한 줄 산식. 분기 금지 | `width-30`, `width-64`, `width-112`, `leaf_height-121` |
| Conditional | 조건행 표(condition → result_formula) | `A-COND(leaf_width)` |
| Value | 고정값 | — |

- Conditional은 저장할 때 `formula` 필드가 아래 모양의 체인으로 **자동 생성**된다.

```
if <행1 condition>:
    return <행1 result_formula>
elif <행2 condition>:
    return <행2 result_formula>
else:
    return <Else 행 result_formula>
```

- 위에서부터 검사해 **처음 맞는 행**이 이긴다. 구체적인 행(Half Glazing, 아스트라갈 Y, 단일 프레임 예외)을 일반 행 **위에** 둔다.
- 조건 없는 마지막 행이 Else다. 맞는 행도 Else도 없으면 **빈 값**이다.
- General에 삼항식(`x if … else y`)을 쓰면 엔진이 "if" 분기로 처리해 None이 된다. 분기는 Conditional로 쓴다.

## 변수

### 크기 변수

| 그룹 | 변수 |
|---|---|
| 폭·높이 | `width`, `depth`, `ch`, `ph`, `pw`, `height`(SO만) |
| Leaf·Open | `leaf_width`, `leaf_height`, `open_width`, `open_height` |
| 판넬·하부 | `panel_trh`, `panel_crh`, `under_cut`, `ceiling_visible`, `base_visible_h` |
| 기타 | `abl_a`, `abl_b`, `qty_custom`(PBM만), `qty` |

- 변수 카탈로그 `get_variable_catalog(category="Size Calculation")`: PBM 32개, SO 32개. 차이는 `height`(SO만)와 `qty_custom`(PBM만).
- SO finished_items의 필드명은 `leaf_open_w` / `leaf_open_h`라 `COND (leaf_open_*)` 수식은 사실상 PBM 전용이다.

### 조건 변수 (행에서 읽음)

- `CONDITIONAL_FORMULA_FIELDS = ["door_frame", "astragal", "leaf_item_code", "sub_contract"]`.
- `astragal`(Y/N)은 Item 속성이 아니라 주문 행 값이다.

### 도어(프레임) 속성 변수

- 최상위 Door(`door_frame`) Item에서 읽는다(`FRAME_ATTRIBUTE_FIELDS`, `get_frame_attributes(door_frame)`, 27484d5).

| Item 필드 | 변수 | 조건식 예 | 값 예 |
|---|---|---|---|
| Product Type | `product_type` | `product_type == "Mplus (P94+)"` | Mplus (P94+) · ALTO · M1 (P94) · Align (P95) |
| Door Set Type | `door_set_type` | `door_set_type == "Pair"` | Single · Pair |
| Frame Code | `frame_code` | `frame_code in ["C26", "C32"]` | C26 · C32 · C42 |
| Applicable Leaf Thickness | `door_leaf_thk` | `"40T" in door_leaf_thk` | 40T · 43T · 44T · 45T · 54T · 70T · 10T(복수) |
| Frame Hinge Type | `frame_hinge_type` | `frame_hinge_type == "Pivot"` | Butt · Pivot · Floor |
| Door Open Type | `door_open_type` | `door_open_type == "Swing"` | Swing · Sliding |
| Transom | `transom` | `transom == "Full height"` | Full height · Double glazing transom … |

### Leaf 속성 변수

- `LEAF_ATTRIBUTE_FIELDS = ("leaf_thk", "leaf_act_status", "leaf_material", "leaf_glazing")` + `leaf_attribute_vars(item_code, cache)`(`leaf_item_code`도 반환). PBM(f793b450)과 SOF가 공급한다.
- `leaf_glazing` 값: "All Glazed", "Vision Light", "Half Glazing", "Flush Glazing".
- PBM은 Pair의 Leaf A·B가 각각 별도 행이고, 각 Leaf 행은 자기 Item의 속성을 받는다(`leaf_item_code` = 행 자신).
- "Leaf B 미공급"은 **Door 행 바로 아래 BOM 품목**에만 해당한다. 그 품목은 Leaf A 속성만 본다. 예: PBM-KR-26-166 Leaf A `KR-MP-ALDGAGDA40T` / Leaf B `KR-MP-ALDGAGDI40T`(둘 다 40T·AL).
- Leaf material은 도어 속성이 아니다. AL Leaf는 `COND (AL40T_…)`, `COND (AL44T_…)` 별도 수식을 쓰고, BOM이 어느 수식을 쓸지 정한다.

## 조건식은 네 가지 규칙을 지킨다

1. 값은 Item 폼과 **정확히** 같게(대소문자·공백 포함). `"Mplus (P94+)"`는 맞고 `"MPLUS"`는 안 맞는다.
2. `door_leaf_thk`는 복수 값(frozenset)이다. `"40T" in door_leaf_thk` 또는 `has_any(...)`로 쓴다. `door_leaf_thk == "40T"`는 "40T, 54T" 프레임에서 절대 참이 안 된다.
3. 처음 맞는 행이 쓰인다. 예: 40T 프레임은 "40–45T" 행과 "40T with astragal Y" 행에 모두 맞는다. 40–45T가 위에 있으면 아스트라갈 행은 실행되지 않는다.
4. 비어 있는 속성은 아무것과도 맞지 않는다. Frame Code나 Leaf Thk가 빈 Item은 치수가 빈 값이 된다(속성 채움률은 [Item 속성·하드웨어 매핑](#item-attributes)).

- 함정:
  - `door_leaf_thk & {...}`는 저장 시 `&` → `and`로 바뀌어 항상 참이 된다. 집합 연산 금지.
  - `leaf_glazing == "All Glazed" or "Vision Light"`는 항상 참이다 → `leaf_glazing in ["All Glazed", "Vision Light"]`.
  - 오타 변수에 Register를 누르면 경고만 사라지고 값은 계속 빈다.

### has_any (2026-12-04, 62c42880)

- 후보 중 하나라도 값에 있으면 True. PBM·SOF 수식에서만 쓸 수 있다(견적·힌지 스코프 불가).
- 예: `has_any(door_leaf_thk, ["40T", "43T", "44T", "45T", "70T"])`. 도입 때 실수식 17행을 변환했다.

```python
def has_any(values, *candidates):
    if len(candidates) == 1 and isinstance(candidates[0], (list, tuple, set, frozenset)):
        candidates = candidates[0]
    if values is None:
        return False
    if isinstance(values, str):
        values = (values,)
    return any(c in values for c in candidates)
```

## 도어 속성 조건이 우선, Code Set은 보조

### Formula Code Set (2026-09-10 도입)

- 같은 규칙을 따르는 door frame Item 코드 묶음(DocType). 조건에 `{SET_NAME}` 토큰으로 쓴다. 예 `door_frame in {LEAF_H_42}`, `{LEAF_H_42_C26_4054}`.
- 토큰은 **조건에서만** 펼쳐진다(결과식에서는 안 됨). 세트를 저장하면 그 세트를 쓰는 모든 수식이 즉시 다시 빌드된다.
- 세트 이름 읽는 법:

| 조각 | 뜻 |
|---|---|
| `LEAF_W_` / `LEAF_H_` | 계산하는 치수(Leaf 폭/높이) |
| `_GIVEN_` | 사용자가 입력한 값을 그대로 통과 |
| `SGL` / `PAIR` | 단일 / 양개 |
| `B` / `P` | 잼 공제 6mm / 7mm(`(width-44*2-6)` vs `(width-44*2-7)`) |
| `TC_` | Taicang 전용 |

- 세트 예: `KR_LEAF_H_42`, `LEAF_H_44_C32_OPENH`, `LEAF_H_TRH_SGL`, `LEAF_OPEN_GIVEN_P1B`, `OPEN_H_GIVEN_P1B`.

| 정리 지표 (2026-09-10) | 값 |
|---|---|
| 조건행 | 2,242 → 561 |
| 재작성 수식 | 74개(KR 50, TC 24) |
| 코드 세트 | 82개(위키 2026-11-30 기준 83세트) |
| 검증 | 입력 조합 10,560개에서 이전 버전과 차이 0 |
| 바뀌지 않은 것 | 수식 이름, BOM 링크, Sales Order Formula 레코드 |

- 74개 수식의 이전 버전은 모두 보관돼 개별 복원할 수 있다.

### Door Attribute Conditions (2026-09-15)

- Clestra Korea의 Leaf 폭 수식 5개를 속성 조건으로 바꿨다: `COND (leaf_width)`, `COND (AL40T_AC_leaf_width)`, `COND (AL40T_INA_leaf_width)`, `COND (AL44T_AC_leaf_width)`, `COND (AL44T_INA_leaf_width)`. Taicang 수식은 그대로 두었다.
- 예: `COND (AL40T_AC_leaf_width)` 66행 → 속성 조건 11행.

```
product_type in ["Mplus (P94+)", "ALTO"] and door_set_type == "Pair" and frame_code in ["C26","C32"] and "40T" in door_leaf_thk and astragal == "Y" …
```

### 새 도어 프레임을 추가할 때

1. 새 door frame Item에 도어 속성(Product Type, Door Set Type, Frame Code, Applicable Leaf Thickness 등)을 채운다. 속성 조건 행이 자동으로 이 프레임을 잡는다.
2. Code Set 방식 수식이면 **Formula Code Set**(수식이 아니라 세트)을 열어 해당 세트에 Item 코드를 추가·저장한다. 수식·BOM은 건드리지 않는다.
3. 프레임은 보통 치수마다(leaf width, leaf height, open width) 세트 하나씩에 속한다. 치수마다 반복한다.
4. 한 프레임만의 예외는 리터럴로 `door_frame == "KR-MP-C2SG-3M"`처럼 쓰고 속성 행보다 위에 둔다. 리터럴·세트·속성 조건은 한 수식에 섞어 써도 된다.

## 1차·2차 수식 (Base Formula · `{BASE}`)

- 같은 조건에 오프셋만 다른 수식(예 `-7`, `-55`, `-110`)을 조건행 복제 없이 만든다(FB-00339, 2026-11-27 도입).
- 2차 수식은 베이스의 조건행을 복사하고, 각 결과식을 `(베이스 결과)`로 감싸 템플릿에 넣는다. 예 `{BASE}-110`, `({BASE}+300)/1000*1.1*qty`.
- 괄호 감싸기는 필수다: `((width-44*2-6-4)/2)-55`. 감싸지 않으면 `width-44*2-6-4/2-55`로 깨진다.

### 만드는 법

1. Formula Type = Conditional, **Base Formula**에 1차 수식 지정.
2. **Derived Expression**에 `{BASE}-110`처럼 차이만 쓴다.
3. Conditions는 비우고 저장 → 조건행이 복사된다. 2차 수식의 조건은 베이스에서 편집한다.
4. 1차를 저장했을 때 달라진 2차가 있으면 확인창이 뜬다.
   - KR "아래 2차 수식이 Base Formula 와 다릅니다. 지금의 Base Formula 로 업데이트할까요?"
   - EN "These formulas differ from their Base Formula. Update them to match it now?"
   - Yes = 전부 갱신. No = 유지, 버튼 "2차 수식 업데이트 (N)" / "Update from Base (N)"이 남는다.

- No를 골라도 2차에서 Derived Expression / Base Formula / Type을 바꿔 저장하면 그 시점 베이스로 다시 생성된다.
- Base Formula를 지우고 저장하면 조건행은 남고 다시 편집할 수 있다. 이후 베이스를 따르지 않는다.
- 연쇄 금지: 파생의 파생, 베이스로 쓰이는 문서에 베이스 지정 모두 불가.
- 위키 예: `COND(AL40T_INA_leaf_width)` -7 / -55 / -110. `COND(leaf_width)-7`은 연결되지 않았다.

### 생성 코드 (formula_library.py, 2026-11-30 동의 모델)

```python
if self.base_formula and (
    self.flags.update_from_base
    or not self.conditions
    or any(self.has_value_changed(f) for f in ("base_formula", "derived_expression", "formula_type"))
):
    self._copy_rows_from_base()

def _rows_from_base(base, expression):
    return [{"condition": row.condition,
             "result_formula": (expression or "").replace("{BASE}", f"({row.result_formula})"),
             "else_condition": row.else_condition} for row in base.conditions]
```

- 화이트리스트 API: `get_outdated_formulas(name)`(베이스면 파생들, 파생이면 자기), `update_derived_formulas(name)`(POST, `flags.update_from_base=True`).

| 오류 문구 |
|---|
| Base Formula can only be used when Formula Type is Conditional. |
| Base Formula cannot be this document itself. |
| Derived Expression must contain {BASE}, for example {BASE}-110. |
| Base Formula X is itself derived from Y. Chaining is not supported — point at the first-step formula instead. |
| Base Formula X has no condition rows. |

## 엔진마다 처리 방식이 조금씩 다르다

### PBM `process_field` (project_billing_master.py)

```python
# 수식에 "if"가 있으면
code_str = f"result = None\n{formula.replace('return', 'result =')}"   # compile(..., "exec")
# 없으면 compile(formula, "eval")
safe_globals = {'math': math, 'ceil': math.ceil, 'floor': math.floor, 'round': round, 'int': int, 'has_any': has_any}
```

- 스코프 = safe_globals + 크기 변수 + 조건 변수 4개 + 프레임 속성 7개 + Leaf 속성 4개.
- 크기 변수 None → 0으로 보정한다. 그래서 `open_width > 0`은 오류 없이 False다.
- 단 `leaf_width-110`은 leaf_width가 비면 **-110**이 된다. PBM Leaf 행 11,806건 중 4,529건(38.4%)이 leaf_width 공란.
- 예외(NameError 등)는 삼켜지고 값이 조용히 빈다.
- 부모가 계산한 치수는 자식 스코프로 넘어가지 않는다(주석 처리된 코드를 되살리지 말 것).
- `sqrt`가 없다(SOF와 불일치, 미수정).

### SOF `compute_leaf_dimensions`

```python
variables = {var: flt(get(var) or 0) for var in _PARENT_NUMERIC_VARS}
```

- `leaf_height` / `leaf_width`만 계산한다. `pbm_only` 수식은 쓰지 않는다.

### 견적 엔진

- Cost Code별 수식을 `safe_eval` / `safe_exec`로 순서대로 계산한다. math, re, frappe, flt만 쓰고 `formula_helper`·`has_any`는 쓰지 않는다([견적](#quotation)).
- 견적 수식을 바꾸면 승인 전 PCS 예산 금액도 다음 업데이트 때 바뀐다.

## Leaf 폭 수식표 (`A-COND(leaf_width)`)

| 도어 | leaf_width |
|---|---|
| Mplus/ALTO · Single · C26/C32 | `width-44*2-6` |
| Mplus/ALTO · Single · C42 | `width-42*2-7` |
| Mplus/ALTO · Pair · C26/C32 | `(width-44*2-6-4)/2` |
| 〃 아스트라갈 Y · AL 40T | `(width-44*2-6-4-2)/2` |
| 〃 아스트라갈 Y · AL 44T | `(width-44*2-6-4-3)/2` |
| M1 (P94) · Single · C32 · 40T/54T | `width-43*2-6` |
| M1 · Single · C32 · 43/44/45T | `width-44*2-6` |
| M1 · Pair · C32 · 40T/54T | `(width-43*2-6-4)/2` |
| M1 · Pair · C32 · 43/44/45T | `(width-44*2-6-4)/2` |
| Align (P95) · Pair · C32(16행, 40T 포함) | `(width-44*2-6-4)/2` |

- 폭 2000 결과(2026-12-04 수정 후): Mplus·ALTO C26/C32 40T 아스트라갈 Y 950, 44T 949.5 / M1 C32 40T 951, 44T 949.5 / Align Pair 40T 아스트라갈 N 951.
- 맞는 행이 없는 조합(Mplus Pair C42, M1 C26, FGD/AL/Wood 프레임)은 빈 값이다. "의도된 폴백 없음"(사용자 확정).
- 이전 Code Set 시절 대표 형태: 단일 B `(width-44*2-6)-110`, 단일 P `(width-44*2-7)-110`, 양개 `((width-44*2-6-4)/2)-7`, 입력값 통과 `leaf_width-7`.

## Leaf 높이·Open 수식표

### Leaf 높이 / Open 높이 (`-271`은 open 치수 차감)

| # | 조건 | 결과 |
|---|---|---|
| 1 | `(open_height > 0)` | `open_height` |
| 2 | `(leaf_height > 0)`(open_height 공란) | `leaf_height-271` |
| 3 | Mplus/ALTO · Full height · C26/C42 | `(ch-ceiling_visible-42-3-under_cut)-271` |
| 4 | Mplus/ALTO · Full height · C32 | `(ch-ceiling_visible-44-3-under_cut)-271` |
| 5 | Mplus/ALTO · 트랜섬(Double/Single/Steel/Flush/Louver/Offset glazing, Open, Wood transom) · C26 | `(panel_trh-55-3-under_cut)-271` |
| 6 | M1 · Full height · C32 · 40T/54T | `(ch-ceiling_visible-43-3-under_cut)-271` |
| 7 | M1 · Full height · C32 · 43/44/45T | `(ch-ceiling_visible-44-3-under_cut)-271` |
| 8 | Align (P95) · Full height · C32 | `(ch-ceiling_visible-44-3-under_cut)-271` |

- Half Glazing 행(`leaf_glazing == "Half Glazing"`)은 일반 행 **위에** 둔다. 결과식 형태: `(ch-ceiling_visible-42-3-panel_crh)-135.5`(2026-11-10) / `(leaf_height+under_cut)-panel_crh`(2026-12-04 사용자 안).
- 검증 예(PBM-KR-26-157, ch 2395, ceiling_visible 10, under_cut 12, panel_crh 0):
  - All Glazed `2395-10-42-3-12-271 = 2057`
  - Half Glazing `2395-10-42-3-0-135.5 = 2204.5`
- 시험값(ch 2395, cv 0, uc 10): 2069 / 2214.5. open_height 1800 → 1800, leaf_height 2100 → 1829.
- `COND (leaf_open_height)`: 4행(Half Glazing)은 `panel_crh`, 3행은 `under_cut`를 뺀다(확인 필요).

### Open 폭 (`COND (leaf_open_width)`)

| # | 조건 | 결과 |
|---|---|---|
| 1 | `(open_width > 0)` | `open_width` |
| 2 | `(leaf_width > 0) and ((open_width is None) or (open_width == 0))` | `leaf_width-271` |
| 3~ | 속성 행 9개 | leaf_width 식에 `-271`(Pair는 `((…)/2)-271`) |

### 오프셋·수량 수식 예

| 수식 | 쓰임·메모 |
|---|---|
| `COND(AL44T_INA_leaf_width)-55` | ATHMER 하부 씰(BOM 7곳: KR-ATHMERM1B, KR-MP-ATHMER). 5행이 `-7`이라 씰이 48mm 길던 결함 → 2026-12-01 통합으로 해소 |
| `leaf_height-121`(General) | TC-FGD-VER-COVER2 / BOM-TC-OPT-017-001. TC-26-091 부모 2856 → 2735 |
| `({BASE}+300)/1000*1.1*qty` | 2차 수식 수량 템플릿 예 |
| `COND ((leaf_height)/1000*1.1)*qty` | 결과식 오타(`qtyeight`)로 한 행이 빈 값 — 미결 |
| `COND ((((leaf_width*2)+(ch*2))*1.1)/1000)*qty` | 2026-09-10 빈값 가드 누락 지적 대상 |
| `COND ((leaf_width*qty)/1000)*1.1` | 〃 |

## 힌지 수식

| 수식 | 스코프 | 내용 |
|---|---|---|
| `Hinge Holes - Mplus` | hinge_type, butt, pivot, ch, panel_trh, math | 힌지 홀 수 |
| `Hinge Type - Mplus` | hinge_type, butt, pivot, leaf_thk, math | 힌지 종류. 2026-12-01부터 Taicang P95·C45 도어도 사용 |
| `Hinge Holes - Taicang` | General | ch > 2500 → 4, 이하 → 3 |

- `HINGE_FORMULA_SCOPE`는 formula_helper도 읽는다. 지우면 폼에서 변수가 빨갛게 표시된다.
- `leaf_thk`는 Leaf Item 실물 두께(→ 도어 Item → DHS.door_leaf_thk, 8196d393). 자동 입력 규칙은 [PBM](#pbm).
- PBM 코드(`_compute_door_hinge`)는 Taicang `hinge_num`을 하위 Leaf의 `leaf_height` > 2500 기준으로 계산한다. `Hinge Holes - Taicang`(ch 기준)과의 관계는 확인 필요.

## Item 이름을 바꾸면 수식 안 코드도 바뀐다

- Item rename 훅(`utils/item_rename.py`)이 같은 회사의 `Formula Library.formula`와 CFD `condition` / `result_formula` 안 옛 코드를 새 코드로 바꾼다.
- 수식이 Item 코드를 문자열로 참조하므로 SQL로 `item_code`만 바꾸면 수식이 깨진다.
- 2026-08-13 계획(A12): 치환은 따옴표에 고정한 정규식으로만 한다. 단순 REPLACE는 `FLM-ETC` ⊂ `FLM-ETCH` 같은 부분 일치 사고가 난다.

```
(door_frame|leaf_item_code|sub_contract)\s*[=!]=\s*["']literal["']
```

- 현재 `Item.item_code == Item.name`(접두어 포함, 예 `KR-SC-124`)이 성립한다. 운영 코드에 정규식 방식이 들어갔는지는 확인 필요. 이름 규칙은 [Item](#item).

## 작성 도구 (빌더)

- 빌더: 조건 빌더 / 결과 빌더 / 수식 빌더. 연산자 그룹 Compare / Logic / Math / Value.
- Condition 칸에서 `/`를 치면 Item 코드 검색 창이 뜬다(`==`, `!=`, `in`, 따옴표 뒤에서만).
- 저장 시 검증:
  - General: 미등록 변수 "Variable Check" 창 + **Register** 버튼(+ Formula Variable 등록).
  - Conditional: 행별 경고 목록(버튼 없음).
  - 자동 보정: `=` → `==`, AND/OR → and/or, 빠진 `*` 보충. `&`도 `and`로 바뀌어 뜻이 달라진다.
- 함수(위키 표기): min, max, round, abs, int, float, len, sum, pow, bool, ceil, floor, sqrt. PBM 실제 스코프와 다를 수 있다(위 "엔진" 절).
- 표시 언어: `T(ko, en)` — `User.company == "Clestra Korea"`면 한글, 그 외 영어. 서버 카탈로그도 `_localize`(200cceda). 중국어·일본어 문구는 없다.
- 이름 관례:
  - `COND(...)` 조건식, `A-COND(...)` 2026-12-01 통합 베이스(`A-COND(leaf_width)`, `A-COND(leaf_height)`, `A-COND(leaf_open_height)`, `A-COND(leaf_open_width)`, `A-COND(ph)`).
  - 오프셋 2차 `<베이스>-<숫자>`(예 `COND(AL40T_INA_leaf_width)-110`, `COND(leaf_width)-7`, `COND(ph-70)`).
  - 문서 이름은 사용자가 알기 쉽게 정한 것이라 결과식과 달라도 유지한다(2026-12-04 지시).

## 검토 파이프라인 (2026-12-04, ed3d5dc3)

1. 사람이 Formula Library를 저장 → `FormulaLibrary.on_update` → `formula_review.queue_review(doc)`.
2. 커밋 후 inbox에 JSON을 쓰고 → `feedback_channel` 서버가 세션 이벤트 "Review Formula Library: <doc>"을 보낸다.
3. 세션이 변경을 검토한다.
   - 명백한 오류(변수 오타, 의도가 분명한 행 순서)는 Clea로 고치고 보고한다.
   - 값이 바뀌는데 의도가 불분명하면 문서에 댓글(`review_comment(name, text)`, notify=False)을 남기고 세용님께 알린다.

- 건너뛰는 저장: Clea 저장, `flags.update_from_base`, migrate/install/patch, 변경 없는 저장.
- 같은 문서의 읽지 않은 요청은 새 요청으로 교체된다. 변경 요약은 최대 40줄.
- Feedback 형태지만 Feedback 레코드가 아니다 — `feedback.apply`를 쓰지 않는다.

## 운영 메모

- 코드: `clestra_app/doctype/formula_library/formula_library.py`·`.js`·`.json`, `formula_review.py`, `api/formula_helper.py`(빌더 카탈로그·SAFE_FUNCTIONS), `clestra_selling/doctype/sales_order_formula/sales_order_formula.py`(has_any, LEAF_ATTRIBUTE_FIELDS), PBM `project_billing_master.py`(process_field, HINGE_FORMULA_SCOPE).
- reload-doc: `bench --site eclestra reload-doc clestra_app doctype formula_library`(인자 3개). 실행 전 DB↔JSON 필드를 비교한다. 재시작 절차는 [서버·배포 운영](#server-ops).
- 콘솔 팁: 로직은 `def run():` 안에 둔다. `condition`은 MariaDB 예약어라 `` `condition` ``으로 쓴다. 자식 표 이름은 `frappe.get_meta("Formula Library").get_field("conditions").options`로 확인한다.
- 시험: 임시 `ZZTMP*` 문서 + commit 패치 + rollback, PBM 메모리 dry run(`doc.get_sub_assembly_items(selected_po_items=json)` → `detail_bom_items` 확인 → rollback), 조합 그리드 비교(1,296 / 2,880 / 144 케이스).
- 금지: 실제 수식 저장으로 시험, 확인창 Yes 클릭으로 시험. 대량 변환 전에는 270건 전체를 백업한다.
- 위키: `eclestra.com/wiki-kr/formula-library`(EN·CN·JP 동일 route, 로그인 필요, Teams에 공유된 주소라 route 고정).
  - 구성: 소개 → 폼 → Formula Type 3종 → 도어 속성 조건 → Formula Code Set → 변수 → 작성 도구 → Base Formula → Item 이름 변경 → FAQ 7개. 스크린샷 6장/언어.
- Teams 공지(2026-11-30): "Formula Library now has a Base Formula option, so a 2nd-step formula can reuse the conditions of its 1st-step formula. … In Derived Expression, write the difference with {BASE}, for example {BASE}-110. Leave Conditions empty and save. … The conditions of a 2nd-step formula are edited in its base formula."

| 커밋 | 날짜 | 내용 |
|---|---|---|
| 4167d082 | 2026-11-09 | `open_width` / `open_height` 결과식 허용 |
| 85ff73b7 | 2026-11-10 | track_changes |
| 23ca2776 | 2026-11-10 | Leaf 속성 팔레트·린트 |
| b153764d | 2026-11-27(확인 필요) | base_formula 구현 |
| f434f5d5 | 2026-11-30 | 동의 모델·필수값 수정·JS |
| 200cceda | 2026-11-30 | 빌더 영어화 |
| 62c42880 | 2026-12-04 | has_any |
| ed3d5dc3 | 2026-12-04 | 검토 기능 |

## 결정 이력

- 2026-09-10 — Formula Code Set 도입, 74개 수식 재작성(결과 동일) — 프레임 추가를 수식 수정 없이 세트 편집 1회로.
- 2026-09-10 — 발견된 기존 오류 5건은 자동 수정하지 않고 결정 대기 — 계산값이 바뀌므로.
- 2026-09-15 — Clestra Korea Leaf 폭 수식 5개를 도어 속성 조건으로 전환, Taicang 수식은 유지 — 코드셋 관리 부담.
- 2026-11-09 — `open_width/open_height`를 결과식 허용 변수에 추가 — "Uses potentially unallowed variables: open_width" 오탐.
- 2026-11-10 — Leaf 속성을 PBM·SOF 스코프에 공급, `COND (leaf_open_height)` 3행 연산자 수정 — FB-00341(Leaf Glazing을 조건으로).
- 2026-11-19 — FB-00339 해결안으로 엔진 수정 대신 저장 시점 파생(`base_formula` + `{BASE}`) 제안 — 오프셋 문서 54건·조건행 273개 복제, 30쌍 중 6쌍 드리프트. 계산값을 자식 스코프로 넘기는 안은 비권장.
- 2026-11-27 — base_formula 배포, 오프셋 29쌍 중 25건 변환(값 차이 0, 336회 비교·견적 교차검증), 4건 보류 후 작성자에게 메일 — 사용자 승인.
- 2026-11-30 — 베이스 저장 시 자동 전파를 없애고 **확인 후 갱신**으로 변경, "Conditions is required" 수정 — 작성자 요청. copy-on-every-save로 되돌리지 않는다.
- 2026-11-30 — 빌더 영어화, 위키 4개 언어 게시 — 다른 디비전 사용자.
- 2026-12-01 — 작성자가 Leaf 수식을 `A-COND(...)` 베이스로 통합(`A-COND(leaf_width)` 16행, 파생 30~34개) — 이후 행 순서 때문에 아스트라갈 차감이 빠지는 문제 발생.
- 2026-12-03 — 스크립트·콘솔 데이터 수정은 Clea 명의 — 세용님 지시.
- 2026-12-04 — 아스트라갈 행 순서 수정, 16행에 40T 추가, `penel_crh` 오타 수정, has_any 도입, 검토 기능 도입, FB-00341 Resolved — 사용자 요청.
- 2026-12-04 — `COND(width-30)`을 작성자가 General `width-30`으로 변경(폭 없으면 -30) — 기존 `width-N`과 같은 방식이라 유지.

## 미결 사항

- [ ] 2026-12-04 — General `width-30`은 폭이 없으면 빈 값이 아니라 -30 — Conditional로 되돌릴지 사용자 답 대기(제안)
- [ ] 2026-12-04 — 2026-12-01 ~ 12-04 사이 잘못된 아스트라갈/Half Glazing 결과로 계산된 PBM·SO 탐색·재계산 — 미실시(제안)
- [ ] 2026-12-04 — 위키·빌더 툴팁 "Leaf B에는 공급되지 않음"을 "Door 행 직속 품목은 Leaf A 속성만 본다"로 수정 — 승인 대기
- [ ] 2026-12-04 — FB-00341 후속: Half Glazing 행이 under_cut을 빼지 않는 문제, PBM-KR-26-157 `panel_crh=0` 입력 누락 여부 — 사용자 확인
- [ ] 상시 — PBM safe_globals에 `sqrt` 없음(SOF와 불일치), `process_field`가 예외를 삼킴 — 미수정
- [ ] 상시 — KR의 M1·Align 도어 Item에 BOM이 없어 해당 수식 행이 실제로 쓰이지 않음 — 정보
- [ ] 상시 — 미사용 문서 `UNIFIED-KR (leaf_height)`, `UNIFIED-KR (leaf_width)`, `XXXXXXCOND((leaf_height+1000)/1000*1.1)` 정리 — 미변환
- [ ] 2026-11 — `COND ((leaf_height)/1000*1.1)*qty`의 `qtyeight` 오타, Taicang C2SG 포괄 첫 행(`(leaf_width > 0) → leaf_width`가 프레임 조건 없이 모든 도어에 적용), 확인창 중국어·일본어 문구 — 제안만
- [ ] 2026-09-10 — 오프셋 수식 row 2 `KR-MP-P1B-C26-4054-P` 행에 빈값 가드 없음(사용자 입력 폭 무시, 해당 프레임 billing 541행 중 27행 영향). 수정안 `... and ((leaf_width is None) or (leaf_width == 0))` — 이후 2차 수식 전환으로 해소됐는지 확인 필요
- [ ] 2026-09-10 — `COND (leaf_width)-7` row 31이 양개 블록에 단일 프레임 `KR-MP-P1B-C32-44-P` 지정(→ `KR-MP-P1B-P-C32-44-P`여야 함) — 현재 상태 확인 필요
- [ ] 2026-12-11 — 아티팩트 "Door Attribute Conditions", "Formula Code Sets" 변경 감시 끊김 — 재연결 안 함
- [ ] 2026-12 — Quotations workspace에 Formula Library 바로가기, Formula Library 목록 누락 — Waiting on Seyong (Quotation 보드 #70, #80)
- Formula Library 세션 보드 열린 주제 없음(2026-12-14 기준, 주제 17·18·19·20·50·57·58·85·101 모두 Done).

## 관련 페이지

- [Project Billing Master (PBM)](#pbm) — 수식 실행(Get BOM Items), 힌지 자동 입력
- [Clestra Sales Order](#sales-order) — SO 행 치수, Leaf A/B, Equal Leaf W
- [견적·Quotation Master·PCS](#quotation) — Cost Code 수식
- [Item](#item) · [Item 속성·하드웨어 매핑](#item-attributes) — 도어 속성 값, 채움률, Item 이름 규칙
- [계정·권한·HR](#permissions) · [서버·배포 운영](#server-ops) · [멀티 세션 운영 규칙](#session-protocol)

## 출처

- 세션 "Formula Library" — 2026-10-16 ~ 2026-12-14 원문(10-16 ~ 11-08은 듬성듬성, 2026-09-04 ~ 10-15 원문 미열람)
- 세션 "PBM (Project Billing Master)" — 2026-11-30 ~ 12-14(process_field, 힌지 수식)
- 세션 "Quotation" — 2026-11-30 ~ 12-14(견적 엔진, 보드 #70·#80)
- 세션 "Wiki" — 2026-11-30 ~ 12-14(formula-library 위키 페이지)
- 저장소 스냅샷 `clestra_app`(Formula Library·CFD doctype JSON, item_rename 훅)
- 아티팩트 "Door Attribute Conditions" — https://claude.ai/artifact/2bFhntbKfaJYiAtQfepNy6 (2026-09-15)
- 아티팩트 "Formula Code Sets" — https://claude.ai/artifact/M6AF1e2guyqSnrKZkgp5GF (2026-09-10)
- 아티팩트 "item_reversal_plan.md" — https://claude.ai/artifact/LYJrJ9qRAmPv8g7SEt83S6 (2026-08-13)
- 아티팩트 "Item Attribute Coverage" — https://claude.ai/artifact/1ujzkEdaFcan5YWmAc2nT3 (2026-10-02)

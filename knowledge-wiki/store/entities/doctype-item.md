---
name: doctype-item
description: "ERPNext Item(Clestra 커스텀 필드 확장). 회사 약어가 붙은 회사별 품목 마스터({abbr}-{code})로, 도어·Leaf 속성과 Product Section이 Formula Library 수식·BOM 조건·CSO·PBM 판정의 근거가 된다"
aliases: ["Item", "품목", "아이템", "Item 마스터", "품목 마스터", "item master"]
metadata:
  type: doctype
---
## Current picture
- Item은 ERPNext 표준 DocType에 Clestra Custom Field를 얹은 품목 마스터이고, custom DocType 34개의 Link 필드 58개가 Item을 가리킨다 [source: repo-doctypes | as-of: 2026-12-14]
- Item 전체는 15,301건이다 [source: session-drawings-management | as-of: 2026-12-07]
- 이름 규칙은 `item_code == name == {abbr}-{code}`이다; "순수 item_code" 설계는 2026-08-13 폐기됐다([[code-item-code]]) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-11-30 기준 `Item.item_code == Item.name`이 어긋난 것은 0건이다 [source: session-pbm | as-of: 2026-11-30]
- hooks.py 주석은 item_code를 순수 코드로 둔다고 적지만, 2026-08-13 이후 `item_rename.autoname`은 name·item_code를 함께 세팅한다 [source: repo-hooks | as-of: 2026-12-14] [source: repo-git-log-part1 | as-of: 2026-08-13]
- item_code나 company가 바뀌면 on_update에서 name을 `{abbr}-{item_code}`로 자동 rename한다 [source: repo-hooks | as-of: 2026-12-14]
- item_code에 "OPT"/"PS"/"SC"만 넣으면 `{약어}-{토큰}-{다음번호}`로 채번한다(2026-08-27부터) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 도어 프레임 Item 속성 7종이 [[doctype-formula-library]] 수식과 BOM 매칭 조건에 쓰이고, 값이 비면 속성 조건이 거짓이 된다 [source: repo-git-log-part1 | as-of: 2026-09-14] [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-11-10부터 Leaf Item 속성 4종(`leaf_thk`, `leaf_act_status`, `leaf_material`, `leaf_glazing`)도 수식에 주입된다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 도어 프레임 힌지 필드는 `frame_hinge_type`이다; Item 필드명은 `hinge_type`이었다(~2026-09-14까지) [source: repo-git-log-part1 | as-of: 2026-09-14]
- product_section 선택지: 빈값, Door, Leaf, Door/Leaf, Door/Leaf/Panel, Panel; Door/Leaf 계열은 여러 부위에 쓰는 Option·Sub Contract·Price Study 품목에만 쓴다 [source: session-sales-order | as-of: 2026-12-03]
- 조건별 이미지는 `Item.image_variants`(2026-09-02부터)로 두고, PBM 인쇄는 Jinja `pick_image`로 고른다 [source: repo-git-log-part1 | as-of: 2026-09-02] [source: repo-hooks | as-of: 2026-12-14]
- DXF 도면은 2026-12-07부터 Custom Field `drawing_dxf`(private 파일)로 붙이고, DXF 관리용 새 doctype은 만들지 않기로 했다 [source: session-drawings-management | as-of: 2026-12-07]
- `item_code` 컬럼에는 인덱스가 없어 PBM은 2026-11-30부터 name으로 조회한다 [source: session-pbm | as-of: 2026-11-30]
- 미결: DXF private 기본값은 화면에서만 적용되고 서버에서 강제하지 않는다 [source: session-drawings-management | as-of: 2026-12-07]
- 미결: KR-OPT-108이 Panel로 지정된 의도가 확인되지 않았고, TC 옵션 품목 814개 중 740개는 2026-12-03 시점 Product Section이 비어 있었다 [source: session-sales-order | as-of: 2026-12-03]
- 다른 절: 개요·규모, custom DocType에서의 참조, item_code와 name, Product Section 필드, 수식 조건에 쓰는 Item 속성, 라벨·QR 관련 필드, 기타 운용 필드, 이미지 필드, Drawing (DXF) 필드, hooks.py doc_events, Item 관련 패치, 변경 이력 [source: repo-doctypes | as-of: 2026-12-14]

## 개요·규모
- Item 전체는 15,301건이고, Drawing (DXF) 있음 46건, 없음 15,255건이다. [source: session-drawings-management | as-of: 2026-12-07]
- EXCOM AI 덱([[artifact-ai-excom]])은 [[clea]]가 재사용할 자산으로 "20,000 Item records"와 BOM(예: VP computation BOM)을 들었다(집계 기준은 덱에 없음, 위 15,301건과 기준이 다를 수 있음). [source: artifact-ai-excom | as-of: 2026-11-17]

## custom DocType에서의 참조 (repo 기준)
- Item은 ERPNext 표준 DocType이라 clestra_app custom DocType 목록에는 정의가 없고, custom DocType 34개의 Link 필드 58개가 Item을 가리킨다(Link 대상 중 Selection Library 61개 다음으로 많음) [source: repo-doctypes | as-of: 2026-12-14]
- Item Link가 여러 개인 DocType: [[doctype-project-billing-master-sub-item]] 6개(parent_item_code, item_code, door_frame, fg_item_code, leaf_item_code, leaf_b_item_code), [[doctype-project-billing-master-item]] 5개(item_code, product_bundle_item, leaf_item_code, door_frame, leaf_b_item_code), [[doctype-quotation-master]] 5개(item_code, clch_item_code, base_item_code, joint_item_code, leveler_item_code), [[doctype-sales-order-finished-items]] 4개(item_code, leaf_item_code, leaf_b_item_code, fg_item), [[doctype-design-request-finished-items]] 3개(item_code, leaf_item_code, leaf_b_item_code) [source: repo-doctypes | as-of: 2026-12-14]
- Item Link가 2개인 DocType: [[doctype-qbom-creator-item]](item_code, fg_item), [[doctype-qbom-item]](item_code, original_item), [[doctype-item-bom-alias]](alias_item, source_item), [[doctype-panel-cover]](item_name, item_code), [[doctype-design-request-product]](door_item_code, leaf_item_code), [[doctype-item-bundle]](door_item, leaf_item) [source: repo-doctypes | as-of: 2026-12-14]
- Item Link가 1개인 DocType: [[doctype-conditional-color-rules]](value), [[doctype-formula-code-set-item]], [[doctype-qbom-creator]], [[doctype-qbom-explosion-item]], [[doctype-door-summary]], [[doctype-drawing-annotation]], [[doctype-drawing-annotation-position]], [[doctype-packing-package-item]], [[doctype-pbm-annotation-override]], [[doctype-qr-item-detail]], [[doctype-qr-label]], [[doctype-vp-bom]], [[doctype-vp-caculated-data]], [[doctype-vp-management]], [[doctype-vp-summary]], [[doctype-estimate-installation-cost-item]](item), [[doctype-clestra-quotation-child]], [[doctype-clestra-quotation-item]], [[doctype-item-bundle-recommendation]](item), [[doctype-sales-order-finished-items-new]], [[doctype-sales-order-formula]], [[doctype-selection-library-item-map]], [[doctype-site-check-defect]] [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-product-type]] 설명에는 Item.product_type을 비롯한 8개 필드가 Product Type을 Link로 참조한다고 적혀 있다 [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-cost-code]] 설명에는 Item.cost_code가 Cost Code 마스터를 참조한다고 적혀 있다 [source: repo-doctypes | as-of: 2026-12-14]

## item_code와 name (역전 계획, 2026-08-13)
- 2026-08-13 Item 역전 계획([[artifact-item-reversal-plan]])의 목표 불변식: `Item.item_code == Item.name == {company_abbr}-{pure_code}`; 실측 Item 수 clean 13,360 + irregular 698 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- Item을 Link로 가리키는 곳: tabBOM.item, BOM Item.item_code, BOM Creator(.item_code/fg_item), BOM Creator Item, QBOM*, Sales Order Formula.item_code, Sales Order Item, Item Price; rename_doc이 이 Link들을 캐스케이드한다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- Item 관련 hook 모듈: `utils/item_rename.py`(이름 규칙), `item_hooks.py`(sync_product_section, sync_detail_spec, propagate_item_type_to_item_price — 모두 doc.name 기준), `item_door_attrs.apply_door_attrs`, `codification.py`, `oc_item_image.py` [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 데이터 품질(2026-08-13 라이브): company_abbr NULL 0, company_abbr≠Company.abbr 0, company 없는 Item 0 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 2026-11-30 기준 `Item.item_code == Item.name`이 15,286건 중 어긋난 것 0건이다(`item_rename.autoname`이 둘 다 세팅) [source: session-pbm | as-of: 2026-11-30]
- `item_code` 컬럼에는 인덱스가 없어 item_code로 조회하면 전 건 스캔이 된다; PBM은 2026-11-30부터 이름(name)으로 조회한다 [source: session-pbm | as-of: 2026-11-30]

## Product Section 필드
- Item.product_section은 Custom Field이며 fixture 없이 DB에만 있다 [source: session-sales-order | as-of: 2026-12-03]
- Item-product_section 선택지(2026-12-03): 빈값, Door, Leaf, Door/Leaf, Door/Leaf/Panel, Panel [source: session-sales-order | as-of: 2026-12-03]
- BOM과 BOM Creator의 product_section 선택지(2026-12-03): 빈값, Door, Leaf, Door/Leaf, Door/Leaf/Panel, Panel, Sub Items. BOM Creator `set_parent_item_fields`가 Item 값을 BOM Creator로, 거기서 BOM으로 복사하므로 세 곳 선택지가 같아야 한다([[doctype-bom-creator]]) [source: session-sales-order | as-of: 2026-12-03]
- Door/Leaf 값은 2026-12-03에, Door/Leaf/Panel 값은 같은 날 사용자 요청으로 추가됐다 [source: session-sales-order | as-of: 2026-12-03]
- Item description 운용 규칙: "Door/Leaf and Door/Leaf/Panel: only for Option, Sub Contract and Price Study items used on more than one part. Added under a Door in a Sales Order, the user picks Door or Leaf for each row; added under a Panel, the row stays there. Do not use them for hinges, keepers or other hardware: those must match their parent (Door or Leaf) or they drop out of the BOM Items." [source: session-sales-order | as-of: 2026-12-03]
- 힌지·키퍼 같은 비옵션 하드웨어 품목은 Product Section이 부모(Door 또는 Leaf)와 정확히 같아야 PBM BOM Items로 전개되고, Door/Leaf를 넣으면 BOM Items에서 빠진다(PBM 세션 확인) [source: session-sales-order | as-of: 2026-12-03]
- [[doctype-clestra-sales-order]] 옵션 자동 배치는 이 값을 `get_effective_dim_rules` 응답의 product_section으로 읽는다(`_resolve_dim_rule`, `_DIM_RULE_CACHE`에 캐시) [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 시점 Door/Leaf로 지정된 품목은 없었고 KR-OPT-108의 Product Section은 비어 있었다(~설계팀 정리 전까지; 이후 Panel) [source: session-sales-order | as-of: 2026-12-03]
- 설계팀 담당자 1([[role-kr-design-team]])이 2026-12-03경(보고 기준 "어제") KR 옵션 품목 132개의 Product Section을 정리했고, KR-OPT-108은 Panel로 지정됐다(사용자가 처음 말한 값은 Door/Leaf라 확인 필요) [source: session-sales-order | as-of: 2026-12-03]
- TC(Taicang) 옵션 품목 814개 중 740개는 2026-12-03 시점 Product Section이 비어 있었다 [source: session-sales-order | as-of: 2026-12-03]
- 품목 코드 예: KR-OPT-108(한국 옵션), TC-OPT-019(태창 옵션), TC-P-AC-742(Price Study "extend WC for door"), KR-SC-256 [source: session-sales-order | as-of: 2026-12-03]

## 수식 조건에 쓰는 Item 속성 (Formula Library)
- [[doctype-formula-library]] 수식에는 상위 Door(door_frame) Item 속성 7종 `product_type`, `frame_code`, `transom`, `door_leaf_thk`, `door_set_type`, `door_open_type`, `frame_hinge_type`이 주입되고, 같은 7종이 BOM 매칭 조건에도 쓰인다 [source: session-formula-library-part1 | as-of: 2026-11-10] [source: repo-git-log-part1 | as-of: 2026-09-14]
- 도어 프레임 Item의 도어 속성(Product Type, Door Set Type, Frame Code, Applicable Leaf Thickness, Frame Hinge Type, Door Open Type, Transom)은 Formula Library 조건이 직접 읽으므로, 새 도어 프레임을 만들 때 채워야 치수가 계산된다; 값은 Item 폼 표기 그대로(대소문자·공백 포함) 비교된다([[artifact-door-attribute-conditions]]) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- Applicable Leaf Thickness는 한 프레임에 여러 값(예: 40T, 54T)을 가질 수 있다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 2026-11-10부터 Leaf Item 속성 4종 `leaf_thk`, `leaf_act_status`, `leaf_material`, `leaf_glazing`도 Leaf 경로(`leaf_item_code`)로 주입된다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- `Item.leaf_glazing`(Leaf Specification 섹션의 Leaf Glazing)은 Select이고 옵션은 `All Glazed / Vision Light / Flush Glazing / Half Glazing`이다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- `leaf_glazing` 값이 채워진 Item은 604건이고 모두 `item_type = Leaf`다(All Glazed 262, Vision Light 192, Flush Glazing 93, Half Glazing 57) [source: session-formula-library-part1 | as-of: 2026-11-10]
- `leaf_glazing`은 Project Billing Master Item과 Sales Order Finished Items에는 필드가 없다(Item 속성으로만 공급) [source: session-formula-library-part1 | as-of: 2026-11-10]
- product_type 값 예: "Mplus (P94+)", "ALTO", "M1 (P94)", "Align (P95)"; frame_code 예: C26, C32, C42; transom 예: "Full height" 및 각종 glazing transom; door_leaf_thk 예: 40T/43T/44T/45T/54T/70T [source: session-formula-library-part1 | as-of: 2026-11-09]
- `door_leaf_thk`는 한 프레임에 여러 두께가 들 수 있어 `get_frame_attributes`가 `frozenset`으로 주며, 조건에서는 `"40T" in door_leaf_thk` 또는 `has_any(door_leaf_thk, [...])`로 쓴다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- Item 마스터에 속성 값이 비어 있으면 속성 조건이 거짓이 되어 다른 행으로 계산되거나 빈 값이 나온다(예: Half Glazing 도어인데 Leaf Glazing이 빈 Item은 일반 행 `-271`로 계산) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04에도 Leaf Glazing이 `Half Glazing`인 Item은 57개다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- PBM은 Door 행 아래 Leaf A·B를 별도 행으로 두고 각 Leaf 행이 자기 Item의 `leaf_thk`, `leaf_act_status`, `leaf_material`, `leaf_glazing`을 받는다; Door 행 바로 아래 BOM 품목들은 Leaf A의 속성만 본다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 기준 등록된 Align Pair C32 프레임은 두께가 `40T, 54T`인 것 6개와 `70T`인 것 6개 두 종류뿐이다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 기준 KR의 M1·Align 도어 Item에는 BOM이 없다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 두께가 10T 또는 공란인 Mplus/ALTO Pair 프레임 예: `KR-AT-P1B-P-C32-10-CL`, `KR-MP-P1B-P-C32-10-CL`, `TC-MP-NO-DOOR-FRAME-P-C26`, `TC-MP-NO-DOOR-FRAME-P-C32` [source: session-formula-library-part2 | as-of: 2026-11-30]
- Leaf Item 예: `KR-MP-ALDGAGDA40T`(Leaf A), `KR-MP-ALDGAGDI40T`(Leaf B), 둘 다 40T·AL [source: session-formula-library-part2 | as-of: 2026-12-04]
- Item 이름(코드)을 바꾸면 같은 회사의 Formula Library 수식 안에 적힌 Item 코드도 함께 바뀐다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- `door_set_type`(Single/Pair)과 `door_open_type`이 CSO Pair 도어 경고, 견적 Pair 도어, PBM 하드웨어 전개 게이트의 판정 근거로 쓰인다(2026-09-18~29 커밋) [source: repo-git-log-part2 | as-of: 2026-09-29]
- Item의 Door 사양 힌지 필드는 `frame_hinge_type`(Butt/Pivot/Floor)이다(`hinge_type`은 Item에 없음) [source: repo-git-log-part2 | as-of: 2026-10-02]

## 라벨·QR 관련 필드
- Item에 "Item Name (Chinese)" 필드가 있으며, 값을 채우면 QR 라벨([[doctype-qr-label]])에 중국어 품명이 인쇄된다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- Packing QR([[doctype-packing-qr]])에서 QR이 생성되려면 품목이 Item 마스터에 등록돼 있어야 한다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 2026-10-15부터 Taicang bottom-up 포장용으로 품목마다 한 번 발급되고 바뀌지 않는 짧은 고유 번호 바코드가 있으며(item code는 최대 93자라 인코딩하지 않음), billing master 사용 품목 1,560개에 발급됐다([[packing-and-qr-labels]]) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]

## 기타 운용 필드
- `exclude_from_cover` 체크 필드가 PBM에서 그 품목을 Door Cover에서 빼고 Sub Items에 둘지를 정한다(예: TC-P95-NON-WD-GL-LEAF는 2026-12-01 Taicang 사용자가 1→0으로 바꿔 Door Cover로 옮겨짐) [source: session-pbm | as-of: 2026-12-01]
- 품목 `app_country`에 사용 국가 코드가 적히고(일본 품목은 JP), CSO는 주문 회사 abbr로 대조한다 [source: repo-git-log-part2 | as-of: 2026-10-08]

## 이미지 필드 (Drawing Matcher 시점)
- Item에는 `image` 필드와 자식 표 `Item Image`(`clestra_app/doctype/item_image/item_image.json`, [[doctype-item-image]])가 있으며, 2026-04-16 시점 PNG/JPG/SVG를 받지만 일반 첨부로만 취급했다 [source: session-drawing-matcher | as-of: 2026-04-16]

## Drawing (DXF) 필드와 DXF 도면 파일
- 2026-12-07 이전에는 DXF 도면이 Item 사이드바 첨부로만 붙어 있었고, 이를 읽는 코드는 없었다([[doctype-drawing-annotation]]과 QR 매칭은 이미지 파일만 씀). [source: session-drawings-management | as-of: 2026-12-07]
- 2026-12-07 기준 DXF 파일은 46개로 아이템 하나에 하나씩 붙어 있고, 모두 구미([[gumi-factory]]) KR- 아이템이다(반제품 프로파일: CL-319 캡핑·씰 등, 도어 프레임: P1B Single/Pair, C26/C32). [source: session-drawings-management | as-of: 2026-12-07]
- 이 DXF들은 2026-04-17~21에 두 사용자가 올린 뒤 바뀐 적이 없고 전체 14MB다. [source: session-drawings-management | as-of: 2026-12-07]
- DXF 46개는 모두 public이라 로그인 없이 다운로드됐다(~2026-12-07까지). 2026-12-07 모두 private으로 바꿔(물리 파일 32개 이동) 예전 공개 주소는 404, 새 주소는 비로그인 403이다. [source: session-drawings-management | as-of: 2026-12-07]
- Item에 Custom Field `drawing_dxf`가 추가됐다: label "Drawing (DXF)", fieldtype Attach, insert_after "image", description "DXF drawing of this item. Uploaded as a private file." (패치 `patches/add_item_drawing_dxf.py`, 재실행해도 안전). [source: session-drawings-management | as-of: 2026-12-07]
- 패치는 Custom Field를 만들고 Property Setter `field_order`에 넣고, Item의 .dxf File을 private으로 바꾸고, 아이템별 최신 File을 `Item.drawing_dxf`에 연결하며 `File.attached_to_field`를 `drawing_dxf`로 채운다. [source: session-drawings-management | as-of: 2026-12-07]
- 폼에서 Drawing (DXF) 필드는 Cost Code 바로 위에 보인다. [source: session-drawings-management | as-of: 2026-12-07]
- Item doctype은 `make_attachments_public=1`이라 Item 업로드는 기본 public이다. [source: session-drawings-management | as-of: 2026-12-07]
- `public/js/item.js` refresh에서 `drawing_dxf.df.options = { make_attachments_public: 0, restrictions: { allowed_file_types: [".dxf"] } }`로 덮어써, 업로드 창은 `.dxf`만 받고 Private이 기본 체크된다. [source: session-drawings-management | as-of: 2026-12-07]
- private 기본값은 화면(클라이언트)에서만 적용되고 서버에서 강제하지 않아, 사용자가 Private을 끄면 public으로 올라간다. Item 사이드바 첨부도 여전히 기본 public이다. [source: session-drawings-management | as-of: 2026-12-07]
- 서버 강제(File hook)는 `hooks.py`를 다른 세션이 미커밋 수정 중이라 넣지 않았다. File 자체의 `before_insert`가 먼저 public 경로에 저장하므로 `before_insert` hook으로는 부족하다. [source: session-drawings-management | as-of: 2026-12-07]
- 리스트에서 도면 유무로 거르는 법: Item 리스트 → Filter → Drawing (DXF) → is → set(있음) / not set(없음). Attach 필드를 `in_standard_filter`로 두면 업로드 컨트롤이 떠서 쓸 수 없다. [source: session-drawings-management | as-of: 2026-12-07]
- 유리 씰 6종(KR-SEAL-MP-1076T, KR-SEAL-MP-10T, KR-SEAL-MP-1276T, KR-SEAL-MP-12T, KR-SEAL-MPSVC-10T, KR-SEAL-MPSVC-12T)은 파일 이름은 다르지만 내용이 똑같은 DXF 하나를 쓴다. -PC/-SEAL 변형이 기본 프로파일 도면을 같이 쓰는 것은 자연스러워 보인다. [source: session-drawings-management | as-of: 2026-12-07]
- 프레임 도면 파일 이름(`MP-FPDU-C26`, `MP-FSDU-C32`…)은 [[vladimir-popovic]] 목록의 Detail Code(`+D-FPDU-C26-FGD54N-…`)와 같은 체계다([[doctype-detail-drawing]]). [source: session-drawings-management | as-of: 2026-12-07]
- 결정(2026-12-07): DXF 관리용 새 doctype은 만들지 않는다. 46개가 아이템과 1:1이고 7개월간 바뀌지 않아 Item 첨부로 충분하다는 판단이다. [source: session-drawings-management | as-of: 2026-12-07]
- 새 doctype이 맞는 조건으로 제시된 것: 도면 개정(Rev A→B) 이력, 한 아이템에 여러 도면 또는 한 도면을 여러 아이템이 공유, 승인·배포 상태, 수백 개 이상으로 늘어 도면 자체 검색이 필요할 때. [source: session-drawings-management | as-of: 2026-12-07]
- 기존 `drawing_converter`로 DXF의 PNG 미리보기를 붙일 수 있다는 선택지가 제시됐다(미구현). [source: session-drawings-management | as-of: 2026-12-07]
- private 전환 뒤 처음 올린 두 사용자 계정 기준으로 읽기 권한이 있음을 확인했지만 실제 다운로드까지는 시험하지 않았다. 폼 확인 때 테스트 파일은 고르기만 하고 올리지 않았다. [source: session-drawings-management | as-of: 2026-12-07]
- [[eclestra-wiki]]의 Item 페이지는 4개 언어 모두 이미지·첨부 필드를 다루지 않아, Drawing (DXF) 필드 추가 때 위키는 고치지 않았다. [source: session-drawings-management | as-of: 2026-12-07]
- `drawing_dxf` 변경 파일(패치·`item.js`·`patches.txt` 한 줄)은 웹 재시작(HUP)과 무관하다: 패치는 이미 실행돼 다시 돌려도 바뀌는 것이 없고 migrate 때만 실행되며, `item.js`는 폼 JS라 이미 반영돼 있다. [source: session-drawings-management | as-of: 2026-12-15]

## hooks.py doc_events (2026-12-14 기준)
- `autoname` → `item_rename.autoname`: 새 Item 이름에 회사 약어를 붙인다(`{abbr}-{item_code}`); ERPNext controller autoname(name=item_code) 뒤에 돌아 name을 다시 찍고, 주석상 item_code는 순수 코드로 둔다 — [[code-item-code]] [source: repo-hooks | as-of: 2026-12-14]
- `before_insert` 순서 1: `item_rename.before_insert_remap_company` — [[gumi-factory]] 사용자가 만든 신규 Item의 company를 Clestra Korea(카탈로그)로 보정한다 [source: repo-hooks | as-of: 2026-12-14]
- `before_insert` 순서 2: `item_code_series.assign_item_code_series` — item_code에 "OPT"/"PS"/"SC"(또는 "KR-OPT")만 넣으면 `{약어}-{토큰}-{다음번호}`로 채번하고 item_type/item_group도 채운다; remap_company 뒤에 둬야 보정된 회사 약어를 써서 GUMI- 접두가 생기지 않는다 [source: repo-hooks | as-of: 2026-12-14]
- `before_insert` 순서 3·4: `item_door_attrs.apply_door_attrs`(신규 Door Item 이름에서 door_set_type/door_open_type/transom/door_leaf_thk를 최초 1회 채움), `item_leaf_attrs.apply_leaf_attrs`(신규 Leaf Item 이름에서 leaf_act_status/leaf_thk/leaf_material/leaf_glazing/leaf_glazing_layer를 최초 1회 채움) — before_insert라 이후 사용자가 지워도 다시 채우지 않는다 [source: repo-hooks | as-of: 2026-12-14]
- `validate`: `item_image_variant.validate_image_variants`(image_variants의 조건 문법·필드명을 저장 때 검증 — 오타가 "이미지가 안 나온다"는 무증상 버그가 되지 않게), `item_hooks.sync_product_section`, `item_hooks.sync_detail_spec` [source: repo-hooks | as-of: 2026-12-14]
- `on_update` 순서: `propagate_item_type_to_item_price`(item_type 변경을 fetch_from으로 참조하는 Item Price에 전파), `propagate_company_to_item_price`(company 변경을 Item Price.company에 전파), `item_rename.rename_on_item_code_change`(item_code나 company가 바뀌면 name을 `{abbr}-{item_code}`로 자동 rename) — rename이 Link를 모두 갱신하므로 마지막에 둔다 — [[doctype-item-price]] [source: repo-hooks | as-of: 2026-12-14]
- `rename_on_item_code_change` 도입 계기: autoname은 생성 때만 돌아 Data Import로 item_code만 고치면 name이 옛 코드로 남아 2026-08-04에 728건이 어긋났다 [source: repo-hooks | as-of: 2026-12-14]
- `after_delete` → `item_code_series.release_item_code_series`: 끝번호(예: KR-PS-331)를 지우면 채번 카운터를 되돌려 그 번호를 다시 쓰게 하고, 그 위 번호가 살아 있으면 되돌리지 않는다(중간 빈 번호는 재사용 안 함) [source: repo-hooks | as-of: 2026-12-14]
- `before_rename`·`after_rename` → `item_rename.before_rename_item`·`after_rename_item` [source: repo-hooks | as-of: 2026-12-14]
- `doctype_js` `public/js/item.js`, `doctype_list_js` `public/js/item_list.js` [source: repo-hooks | as-of: 2026-12-14]
- PBM 인쇄는 `Item.image` 대신 Jinja `pick_image`(회사·조건별 이미지 변형)를 부른다 [source: repo-hooks | as-of: 2026-12-14]

## Item 관련 패치 (patches.txt, 2026-12-14)
- 이름·코드: `rename_items_append_company_abbr`, `add_item_autoname_property_setter`, `item_autoname_expression`, `seed_opt_item_series`, `seed_item_code_series`, `resync_item_code_series` [source: repo-hooks | as-of: 2026-12-14]
- 필드 구성: `add_item_custom_fields`, `set_item_type_field`, `hide_item_legacy_fields`, `add_item_detail_spec`, `reorganize_item_custom_fields`, `set_item_field_order`, `translate_item_field_descriptions`, `move_item_image_settings_section`, `add_item_wiki_page_link`, `add_item_qr_print_exception`, `add_item_sales_order_handling_section` [source: repo-hooks | as-of: 2026-12-14]
- 도어·leaf 속성: `backfill_door_attributes`, `add_item_door_leaf_thk`, `backfill_item_transom`, `merge_transom_solid_into_steel`, `add_transom_open_wood`, `add_door_leaf_thk_standard_filter`, `add_item_frame_code_hinge_type`, `add_item_leaf_attributes`, `fix_leaf_attr_typos`, `rename_item_hinge_type`, `add_leaf_thk_link_filter`, `add_frame_code_c60`, `merge_product_thickness_44`, `merge_product_thickness_25` [source: repo-hooks | as-of: 2026-12-14]
- 입력 플래그: `add_item_requires_color_input`, `add_item_requires_abl_input`, `add_item_use_billing_color`, `add_item_use_screw_color`, `add_item_image_variants` [source: repo-hooks | as-of: 2026-12-14]
- 기타: `item_company_ignore_user_permissions`, `backfill_item_type_from_product_section`, `copy_finished_items_product_section_to_item_type` [source: repo-hooks | as-of: 2026-12-14]

## 변경 이력 (repo 커밋 기록)
- 2026-02-11 Item에 필수 Company Link 필드를 추가했다(item.json/item.py) [source: repo-git-log-part1 | as-of: 2026-02-11]
- 2026-04-15 Item 이름에 회사 약어를 붙이는 관련 패치(rename/revert/image 공개화)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-05-13 ERPNext item DocType을 upstream으로 복원하고 Clestra Custom Field는 `add_item_custom_fields` 패치로 관리하게 했다; item.js의 onload company 자동입력과 product_type set_query는 clestra_app doctype_js로 옮겼다(2026-05-14) [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-07-10 `Item.qr_print_include` 값이 Sub 아이템의 QR 인쇄 대상 여부(qr_printable)를 정한다(Door/Leaf=1, Panel=0) [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-15 `Item.cost_code` Custom Field를 Data에서 Link([[doctype-cost-code]])로 바꿨다(기존 값 501건 모두 보존, orphan 0); description에 A~D 분류 영문 안내를 넣었다 [source: repo-git-log-part1 | as-of: 2026-07-15]
- 2026-07-15 `Item.wiki_page` Link 필드를 추가했다(patches/add_item_wiki_page_link.py) [source: repo-git-log-part1 | as-of: 2026-07-15]
- 2026-08-10 Item 도어 속성 관련 패치·모듈이 커밋됐다(item_door_attrs.py, merge_transom_solid_into_steel, add_door_leaf_thk_standard_filter, add_transom_open_wood; 파일 목록 기준) [source: repo-git-log-part1 | as-of: 2026-08-10]
- 2026-08-13 `15e3451f` item_code 역전: "순수 item_code" 설계를 폐기하고 `item_code == name == {abbr}-{code}`로 통일했다; Item 14,074건 전량 item_code := name(rename 489건 cascade + blanket flip 13,682건) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 같은 커밋에서 item_rename의 autoname이 name·item_code를 동시에 세팅하게 했고, 역전을 깨던 after_rename의 prefix-strip을 제거했으며, Formula 전파를 따옴표 앵커 REPLACE + in_migrate 가드로 바꿨다; PBM CSV·Formula/CFD 리터럴·BOM door_frame 참조는 라이브 데이터에 1회 재정합했다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 같은 커밋에서 `sales_order_formula._resolve_item_code`는 passthrough가 됐고, 쓰이지 않던 overrides/item_price.py·importer_patch를 제거했다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 Item Search Helper([[doctype-clestra-sales-order]])가 Item 폼의 "… Specification" 섹션 구성대로 item_type별 사양 필터를 제공하게 됐다; Door 908건 중 frame_code 465건, hinge_type 542건이 채워져 있었다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- Item Door Specification 섹션은 2열이고 frame_code는 transom 뒤, hinge_type은 handle_direct 뒤에 있다(Custom Field insert_after 기준; 필드명 hinge_type은 ~2026-09-14까지, 이후 frame_hinge_type); Leaf Specification도 2열이다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-27 `2867e26a` item_code에 "OPT"/"PS"/"SC"(또는 "KR-OPT")만 넣으면 {회사약어}-{토큰}-{다음번호}로 채번하고 item_type/item_group도 채운다(예 OPT → KR-OPT-127 Option, PS → KR-PS-329 Price Study, SC → KR-SC-251 Sub Contract, item_group Sub Assemblies; item_code_series.py) — ERPNext Item Variant는 속성값 abbr로 코드를 만들어 순번을 매기지 못해서 쓰지 않았다([[code-item-code]]) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-09-02 `466a0343` 방금 만든 끝번호를 지우면 채번 카운터를 되돌려 그 번호를 다시 쓴다(after_delete `release_item_code_series`, 카운터가 지운 번호와 같을 때만); 중간 빈 번호는 재사용하지 않는다 — 이전엔 tabSeries 카운터가 단조 증가만 해 KR-PS-331을 지워도 다음이 332였다 [source: repo-git-log-part1 | as-of: 2026-09-02]
- 2026-09-02 `f8543720` 조건별 아이템 이미지 `Item.image_variants`(Image Settings 섹션, [[doctype-item-image-variant]]: condition/description/image): 우선순위 조건 일치 → 조건 없는 기본 행 → Item.image(기존 334건 그대로 유효) — TC-TC4037처럼 여러 회사가 같이 쓰는 아이템이 PBM 조건에 따라 다른 이미지를 써야 해서; 별도 마스터 doctype은 만들지 않았다("아이템 이미지는 Item에 등록" 규칙 유지, 담당자 확인); 필드 설명 영문화 [source: repo-git-log-part1 | as-of: 2026-09-02]
- 2026-09-09 `de8dc694` frame_code 옵션에 데이터에는 있던 C60(72건, 사용자 요청)·C20(31건)을 추가했다(옵션 밖 값은 폼에서 빈칸으로 보여 저장하면 날아감; 이후 옵션 밖 값 0건, 숫자 오름차순); Sales Order Handling 섹션과 requires_color_input(Check) 신설 — CSO 서브행에서 Door/Panel/Leaf가 아닌데 색상만 받는 품목용(예 KR-SC-032 "Paint - Touch-up") [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `79bed502` Requires ABL Input(requires_abl_input) 체크박스를 requires_color_input 옆에 추가했다; CSO finished_items의 abl_a/abl_b(Int, 'ABL A'/'ABL B', PBM 인쇄에서 품명 옆 (abl_a + abl_b))는 9,690행 중 20행만 값이 있었다 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-14 `7c70b2df` Item.hinge_type → frame_hinge_type 이름 변경: hinge_type 이름이 11개 doctype(BOM Item·Design Request Product·Door Hardware Spec·DHS Child·Door Summary·PBM Item·PBM Sub Item, 커스텀 BOM·BOM Creator·BOM Creator Item·Item)에 있는데 Item 것만 '도어 프레임의 힌지 종류'라 구분했다(frame_code와 짝); 나머지 10개는 그대로; 데이터 832건 이관 [source: repo-git-log-part1 | as-of: 2026-09-14]
- 2026-09-15 `2d9ad647` Item.leaf_thk에 link_filters를 걸어 [[doctype-product-thickness]] 중 type=Leaf만 고르게 했다(마스터에 Leaf 20 / Leaf Glass 6 / Panel Glass 6 / Panel & Leaf Glass 3이 섞여 있음) [source: repo-git-log-part1 | as-of: 2026-09-15]
- e242e2cb: Item에 `use_billing_color`(Use Billing Color) 체크박스를 Color 아래 추가 — BOM Creator에서 Item 마스터로 이관, 패치가 활성 BOM에서 켜져 있던 아이템(KR-PVCBLOCK-1T/4T)을 그대로 켬 [source: repo-git-log-part2 | as-of: 2026-10-22]
- a0ffe30e: Item `use_screw_color`(Check)를 use_billing_color 바로 다음에 추가(Custom Field + field_order 삽입, is_system_generated=False), 데이터 이관 없음 [source: repo-git-log-part2 | as-of: 2026-10-22]

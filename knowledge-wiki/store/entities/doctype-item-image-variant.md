---
name: doctype-item-image-variant
description: Item Image Variant. Item.image_variants 자식 표의 조건별 품목 이미지 행(조건·설명·이미지); 여러 회사가 같이 쓰는 품목이 PBM 조건에 따라 다른 이미지를 쓰게 한다
aliases: ["Item Image Variant"]
metadata:
  type: doctype
---
## DocType 정의
- `Item Image Variant`는 Items 모듈(폴더 `items`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 3개; 필수(*): `image` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: condition:Data, description:Data, image:Attach Image [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
- `validate` 훅 `item_image_variant.validate_image_variants`가 image_variants의 조건 문법·필드명을 저장 때 검증하고, PBM 인쇄는 Jinja `pick_image`로 회사·조건별 이미지 변형을 고른다 [source: repo-hooks | as-of: 2026-12-14]
## 변경 이력 (repo-git-log-part1)
- 2026-09-02 `f8543720` [[doctype-item]]의 `image_variants`(Image Settings 섹션, Image Captions 섹션 바로 위) 자식 표로 들어갔다: 열 condition/description/image, 이미지 선택 우선순위는 조건 일치 행 → 조건 없는 기본 행 → Item.image; 계기는 TC-TC4037처럼 여러 회사가 같이 쓰는 아이템이 PBM([[doctype-project-billing-master]]) 입력 조건에 따라 다른 이미지를 써야 하는데 Item.image는 한 장뿐이어서; 별도 마스터 doctype을 만들지 않은 것은 "아이템 이미지는 Item에 등록한다" 규칙을 지키기 위해서(담당자 확인) [source: repo-git-log-part1 | as-of: 2026-09-02]

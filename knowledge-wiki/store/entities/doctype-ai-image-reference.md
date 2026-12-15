---
name: doctype-ai-image-reference
description: AI Image Reference. AI 이미지 생성에 넣는 참고 이미지(제품 상세·마감·하드웨어) 자식 표. 이미지마다 무엇을 가져올지 적어 Gemini 프롬프트에 쓴다
aliases: ["AI Image Reference"]
metadata:
  type: doctype
---
## DocType 정의
- `AI Image Reference`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 3개; 필수(*): `image`, `role`, `description` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: image:Attach Image, description:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `role`(필수) 값은 Product detail / Finish reference / Hardware reference이고, `description`("What to take from it", 필수)에 그 이미지에서 가져올 점을 적는다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-ai-image-generation]](`references`), [[doctype-ai-image-product]](`detail_images`) [source: repo-doctypes | as-of: 2026-12-14]

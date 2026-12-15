---
name: doctype-inspection-items
description: Inspection Items. 현장 검수 체크 항목(구역·O/X·상세·사진) 자식 표; Inspection과 Inspection List Builder가 쓰며 두 모듈 폴더에 정의가 따로 있다
aliases: ["Inspection Items"]
metadata:
  type: doctype
---
## DocType 정의
- 정의(clestra_app 모듈 폴더): `Inspection Items`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 정의(clestra_app 모듈 폴더): 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
- 정의(site_operations 모듈 폴더): `Inspection Items`는 Site Operations 모듈(폴더 `site_operations`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 정의(site_operations 모듈 폴더): 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
- 같은 이름의 DocType 정의가 두 모듈 폴더(`clestra_app`, `site_operations`)에 따로 있고 필드·선택지·권한이 다르다 [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- (clestra_app 정의) 필드 8개 [source: repo-doctypes | as-of: 2026-12-14]
- (clestra_app 정의) 기타 필드: check_item:Text, details:Long Text, image:Image, attach_image:Attach Image, o_check:Check, x_check:Check, image_uploaded:Check [source: repo-doctypes | as-of: 2026-12-14]
- (site_operations 정의) 필드 8개 [source: repo-doctypes | as-of: 2026-12-14]
- (site_operations 정의) 기타 필드: check_item:Text, o_check:Check, x_check:Check, details:Long Text, image_uploaded:Check, attach_image:Attach Image, image:Image [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `section` 값: Door & Partition / Glass / Door / Solid Panel / Glass Panel / Others; `o_check`/`x_check`로 적합·부적합을 표시한다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-inspection]](`items`), [[doctype-inspection-list-builder]](`inspection_object`) [source: repo-doctypes | as-of: 2026-12-14]

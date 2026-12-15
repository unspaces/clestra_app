---
name: doctype-qr-label-bundle
description: QR Label Bundle. QR Label의 묶음 번호·수량·Zone 행
aliases: ["QR Label Bundle"]
metadata:
  type: doctype
---
## DocType 정의
- `QR Label Bundle`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 3개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: bundle_no:Data, qty:Float, zone:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-qr-label]](`bundles`) [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part2)
- 033e8bf5: QR Label Bundle 신규 doctype(QR Label 통합 커밋, `save_label_bundles`) [source: repo-git-log-part2 | as-of: 2026-10-19]

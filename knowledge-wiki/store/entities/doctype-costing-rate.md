---
name: doctype-costing-rate
description: Costing Rate. 공장(Gumi/Taichang)별 VP·MFG·Overhead 요율을 적용 기간과 상태로 관리하는 마스터
aliases: ["Costing Rate"]
metadata:
  type: doctype
---
## DocType 정의
- `Costing Rate`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `format:{type}-{rate}-{start_date}` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 7개 [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `type`: VP/MFG/Overhead [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: start_date:Date, end_date:Date, note:Small Text, rate:Float [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `factory` 선택지 표기는 "Taichang"이다(다른 DocType의 공장 표기는 Taicang — [[taicang-factory]]; Gumi는 [[gumi-factory]]) [source: repo-doctypes | as-of: 2026-12-14]
- `status` 값: Active / Inactive / Expired / Scheduled [source: repo-doctypes | as-of: 2026-12-14]

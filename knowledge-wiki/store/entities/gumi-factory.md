---
name: gumi-factory
description: 한국 구미 공장. 생산·포장
aliases: ["Gumi Factory", "Gumi", "구미 공장", "구미공장"]
metadata:
  type: site
---
## 품목 도면
- Item에 DXF 도면이 붙은 46개 아이템은 모두 구미 KR- 아이템(반제품 프로파일 CL-319 캡핑·씰, 도어 프레임 P1B Single/Pair, C26/C32)이며, 2026-12-07부터 Item `drawing_dxf` 필드로 private 연결된다([[doctype-item]]). [source: session-drawings-management | as-of: 2026-12-07]

## 포장 방식
- eClestra의 기존(top-down) 포장 흐름은 구미 공장과 함께 설계했으며, billing master에서 포장을 미리 계획하고 완제품 단위를 한 단위로 포장한다; 2026-10-15 Taicang용 bottom-up 모드가 추가된 뒤에도 구미는 이 흐름을 그대로 쓴다([[packing-and-qr-labels]]) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]

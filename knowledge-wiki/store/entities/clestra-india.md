---
name: clestra-india
description: 인도 법인 Clestra India(푸네 공장 쪽 판매 회사). IN- 완제품은 KR- BOM을 빌려 쓰고, 회계는 Tally·INR 법정 장부라 eClestra 회계 이관 전 통화·GST 결정이 필요하다
aliases: ["Clestra India", "CHINDIA", "India", "IN"]
metadata:
  type: company
---
## 회계
- 인도 지사는 회계 프로그램으로 [[tally]]를 쓰며, [[eclestra]]로 이관할 계획이다. [source: session-account | as-of: 2026-12-02]
- Clestra India·[[pune-factory]]의 기본 통화는 현재 USD이고 법정 장부는 INR이며 회계연도는 4~3월이다; 회계 계획 문서([[artifact-accounting-plan]])는 `Accounting IN` 전에 이것과 GST를 먼저 정해야 한다고 적었다. [source: artifact-accounting-plan | as-of: 2026-12-02]

## 품목·BOM (repo-git-log-part1)
- Clestra India 완제품(IN-)은 KR- 완제품의 접두어만 바꾼 것이라 BOM이 같고, 2026-08-27부터 [[doctype-item-bom-alias]]로 KR- 소스 BOM을 빌려 쓴다(시드 85건) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-28부터 India PBM은 OSP·po_items 품목 검색에 [India, Korea] 카탈로그를 함께 보이고, BOM 회사 체인은 India→Gumi→Korea 순이다 [source: repo-git-log-part1 | as-of: 2026-08-28]
- 2026-08-20부터 CSO set_warehouse가 'All Warehouses - PUNE'이면 품목 검색이 Item.company='Clestra India'로 한정되고(라이브 310건), PUNE 창고 일반 단가는 Standard Selling IN(INR) 가격표(2026-08-17~), VP 가격표 매핑은 2026-08-25에 추가됐다 [source: repo-git-log-part1 | as-of: 2026-08-25]

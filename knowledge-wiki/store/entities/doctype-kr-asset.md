---
name: doctype-kr-asset
description: accounting_kr 고정자산등록(KR Asset)·자산유형(KR Asset Type)·자산변동(KR Asset Change); 세법 상각률로 감가상각을 계산해 상각 결산전표를 만든다
aliases: ["KR Asset", "KR Asset Type", "KR Asset Change", "고정자산등록", "자산유형등록", "고정자산"]
metadata:
  type: doctype
---
## 구조
- KR Asset은 `A`+yyyymm+5자리로 자동채번하고([[code-kr-voucher-number]]), validate에서 자산유형 값 채움·status·이동을 반영한다. [source: session-account | as-of: 2026-12-02]
- 상각방법은 정액법·정률법이며, method Select가 첫 옵션(정액법)으로 자동 채워지는 문제를 옵션을 빈 줄로 시작해 고쳤다. [source: session-account | as-of: 2026-12-02]
- KR Asset Change로 자본적지출·매각·폐기·전부이동을 입력하고, 자산 목록(kr_asset_list.js)에서 일괄이동·일괄매각폐기를 처리한다(assets.bulk_change). [source: session-account | as-of: 2026-12-02]
- 목록 제목 열 라벨을 번역 충돌 때문에 "Asset Name"에서 "Fixed Asset Name"으로 바꿨다. [source: session-account | as-of: 2026-12-02]
- 감가상각 계산(assets.schedule): 월할, 취득월·처분월 1개월, 정률 상각률은 세법 표(5년 0.451), 비망가액 1,000원, 정률 기준 금액은 회계연도 시작 때만 갱신, 매각 처분손익 전표 자동 생성 없음. [source: session-account | as-of: 2026-12-02]
- 상각 결산전표는 감가상각비현황(KR Depreciation Schedule)의 버튼으로 미결 Closing 전표([[doctype-kr-voucher]])를 만들며 `source_key="DEPR|from|to"`로 중복을 막는다. [source: session-account | as-of: 2026-12-02]
- 자산 목록 일괄 버튼은 서버 처리만 확인했고 UI 클릭은 검증하지 않았다(2026-12-02 기준). [source: session-account | as-of: 2026-12-02]

## 변경 이력 (repo-git-log-part2)
- 68d022b9: 정액법·정률법(세법 상각률), 비망가액 1,000원, 자본적지출·매각·폐기·전부이동; 감가상각은 `assets.schedule`이 등록 값에서 매번 계산; 보고서 KR Depreciation Schedule(감가상각비현황·고정자산명세서)·KR Asset Changes, 자산 목록 일괄이동·일괄매각폐기 [source: repo-git-log-part2 | as-of: 2026-12-02]

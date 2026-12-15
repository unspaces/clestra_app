---
name: code-kr-voucher-number
description: accounting_kr 전표번호·회계번호·자산번호 채번 규칙
aliases: ["전표번호", "회계번호", "KR 전표 번호", "KR-V", "KR-A"]
metadata:
  type: code_scheme
---
## 형식
- 전표번호: `<company abbr>-V<yyyymmdd>-00001` (예: Clestra Korea 표본 `KR-V20200115-00001`). [[doctype-kr-voucher]] 저장 시 부여. [source: session-account | as-of: 2026-12-02]
- 회계번호: `<company abbr>-A<yyyymmdd>-00001`. 미결 전표를 승인할 때 붙는다. [source: session-account | as-of: 2026-12-02]
- 실패한 insert도 series 카운터를 증가시키므로 번호 연속성을 가정하지 않는다(테스트 단언을 형식 검사로 완화). [source: session-account | as-of: 2026-12-02]
- 고정자산 번호([[doctype-kr-asset]]): `A` + yyyymm + 5자리 자동채번. [source: session-account | as-of: 2026-12-02]
- 회사별 마스터 이름(계정·거래처·관리내역 등): `"<code> - <company abbr>"` (utils.scoped_name). [source: session-account | as-of: 2026-12-02]

---
name: role-kr-accounting-manager
description: accounting_kr의 승인 역할 KR Accounting Manager. 전표 승인·승인해제·예산 승인
aliases: ["KR Accounting Manager", "회계 승인 역할"]
metadata:
  type: team_role
---
## 권한
- [[accounting-kr]] 설치 시(install.py before_install) 만든 역할로, 전표 승인·승인해제와 일괄 승인, 예산 승인을 한다. [source: session-account | as-of: 2026-12-02]
- 회계관리 워크스페이스는 System Manager, KR Accounting Manager, [[role-kr-accounting-user]]에게만 보인다. [source: session-account | as-of: 2026-12-02]
- 2026-12-02 기준 이 역할을 가진 사용자가 없고, [[seyong]]이 필요한 User에게 추후 직접 부여하기로 했다(에이전트의 부여 시도는 권한 분류기에서 차단). [source: session-account | as-of: 2026-12-02]

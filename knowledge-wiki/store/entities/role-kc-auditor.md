---
name: role-kc-auditor
description: KC Auditor 역할. 모회사 KC그린홀딩스 감사인용 eClestra 계정 역할(사진 열람은 되고 원본 다운로드는 막힘)
aliases: ["KC Auditor", "KC 감사 계정", "KC 감사인", "모회사 감사인", "감사 계정", "감사인 계정", "KC그린홀딩스 감사인"]
metadata:
  type: team_role
---
## 개요·사진(Project Photo) 권한
- 모회사 [[kc-green-holdings]]의 감사인용 역할이다; 사진은 보지만 원본은 받지 못한다(2026-12-03 [[seyong]] 결정) [source: session-photo-part2 | as-of: 2026-12-03]
- [[doctype-project-photo]]에서 역할에 KC Auditor가 있고 System Manager가 없으면 원본 다운로드가 거부된다 [source: session-photo-part2 | as-of: 2026-12-03]
- 감사 계정은 두 개이며 역할은 KC Auditor뿐이다 [source: session-photo-part2 | as-of: 2026-12-07]
- 감사인 미리보기 크기를 1920px로 둘지 480px로 줄일지는 보드 92번 주제로 세용님 결정 대기다(Photo 세션은 480px 권고) [source: session-photo-part2 | as-of: 2026-12-07]

## 회계관리(Accounting KR) 권한 (Account 세션)
- [[seyong]]이 KC그린홀딩스 감사인 2명의 계정을 요청했고, [[session-eclestra-main]]이 이 역할을 만들어 다른 모듈 업무 doctype 297개에 Custom DocPerm으로 읽기를 주었다(Accounting KR 제외). 요구 수준: 회계관리 워크스페이스 doctype은 읽기·쓰기, 나머지는 읽기. [source: session-account | as-of: 2026-12-03]
- 사용자 결정 "읽기 + 수정"에 따라 [[accounting-kr]] 문서 26종에 읽기·보고서·인쇄·내보내기, 그중 23종에 수정 권한을 doctype JSON DocPerm으로 넣었다(커밋 `6bf30ced`). [source: session-account | as-of: 2026-12-03]
- 회계환경설정·전표마감·회계기수 3종은 읽기 전용이며, 생성·삭제·공유·메일·가져오기는 막혀 있다. [source: session-account | as-of: 2026-12-03]
- KR 보고서 19개 열람, 회계관리 워크스페이스·메뉴 블록 표시가 허용되며, 감사인 계정의 회사가 Clestra Korea라 보고서 회사 조건이 자동으로 채워진다. [source: session-account | as-of: 2026-12-03]
- 생성 권한이 없어 새 전표 입력·이카운트 빠른입력·승인·승인해제는 못 하고, 미결 전표 수정은 가능하다. [source: session-account | as-of: 2026-12-03]
- 권한 반영에는 웹 재적재 없이 캐시 비우기만 했다; 완료 후 eClestra Main에 초대 메일 진행 가능을 알렸다. [source: session-account | as-of: 2026-12-03]
- [[clea]] 계정은 업무 역할 전부를 갖지만 KC Auditor는 제외된다. [source: session-account | as-of: 2026-12-03]

## 위키 접근과 권한 확인 (Wiki 세션)
- 세용님 지시("KC Auditor 에게 회계관리 문서, 보고서 권한도 같이 주세요")를 Wiki 세션은 읽기 전용으로 해석해 [[session-account]]에 넘겼으나, 세용님이 Account 세션에서 직접 "읽기 + 수정"을 골랐다. [source: session-wiki | as-of: 2026-12-03]
- Wiki 세션 확인 결과(감사인 계정으로 로그인하지 않고 서버에서 그 계정 권한만 조회): 23종 조회·수정·인쇄·내보내기, 3종(KR Voucher Closing, KR Fiscal Period, KR Accounting Settings) 조회만, 생성·삭제·승인 불가, 보고서 19/19 열림(합계잔액시산표 19행), 전표 목록 13건, 회계관리 메뉴 보임, 회사 Clestra Korea 자동 입력. [source: session-wiki | as-of: 2026-12-03]
- 위키는 Guest만 막으므로 KC Auditor도 게시된 wiki-kr 페이지를 볼 수 있다; `wiki-kr/accounting-kr` 개요 쪽에 "감사인(KC Auditor) 계정으로 할 수 있는 것" 절이 있다. 실제 감사인 계정으로는 로그인하지 않는 것이 Wiki 세션 규칙이다. [source: session-wiki | as-of: 2026-12-03]

## One Clestra 계열 문서 (One Clestra 세션)
- KC Auditor의 읽기·인쇄·보고서 대상 297개 doctype에는 One Clestra SO, One Clestra Signature, [[doctype-so-scan]]이 포함된다. [source: session-one-clestra | as-of: 2026-12-03]
- 감사인 2명은 회사가 Clestra Korea이지만 Korea Company User Permission이 없어 SO Scan이 0건 보인다; Korea UP를 더하면 모든 SO Scan이 보이게 되며 이는 사용자 결정 대기다. [source: session-one-clestra | as-of: 2026-12-03]
- [[doctype-oc-hardware-spec]]에서 처음에 열려 있던 엑셀 내보내기를 2026-12-07 export=0으로 막아 원래 정책(보기·인쇄·보고서만)으로 되돌렸다. [source: session-one-clestra | as-of: 2026-12-07]

## QR·포장 doctype (QR 세션)
- 2026-12-03 Custom DocPerm 전환으로 [[doctype-packing-qr]], [[doctype-packing-package]], [[doctype-qr-label]], [[doctype-print-group]]에는 기존 권한에 읽기 전용 KC Auditor 한 줄만 더해졌다. [source: session-qr | as-of: 2026-12-03]

## Formula Library 계열 doctype (Formula Library 세션)
- 2026-12-03 eClestra Main 세션 통보: KC Auditor 읽기 권한 부여로 Clestra doctype 27개에 Custom DocPerm이 생겼고, Formula Library 세션 영역에서는 [[doctype-formula-code-set]], [[doctype-formula-variable]], [[doctype-sales-order-formula]]가 포함된다 [source: session-formula-library-part2 | as-of: 2026-12-03]
- 이 doctype들의 권한은 이후 JSON이 아니라 Role Permission Manager(`/app/permission-manager`)에서만 바꾼다; 기존 사용자의 접근 권한은 바뀌지 않았다 [source: session-formula-library-part2 | as-of: 2026-12-03]
## 권한 전환 영향 (session-project)
- 2026-12-03 eClestra Main이 KC Auditor 역할을 만들면서 Project References와 Project Photo를 포함한 Clestra doctype 27개의 권한이 Role Permission Manager(Custom DocPerm) 기준으로 바뀌었다고 Project 세션에 알렸다 [source: session-project | as-of: 2026-12-03]

## 견적·PCS (Quotation 세션)
- 2026-12-03 KC Auditor 역할에 [[doctype-clestra-quotation]], [[doctype-quotation-master]], [[doctype-pcs]] 읽기 한 줄씩이 더해졌고, [[doctype-pcs-cost-code]]는 이때 처음 Custom DocPerm 대상이 돼 기존 System Manager 권한이 그대로 옮겨졌다. [source: session-quotation | as-of: 2026-12-03]
- 감사 계정 2개는 다중 회사로 설정돼 있고 회사 제한(Company User Permission)이 하나도 없어, 모든 회사의 PCS 원가·마진, 견적, 견적 마스터를 읽을 수 있다(수정 불가). 그룹 감사라 전체 열람이 맞는지는 결정 대기(보드 79)다. [source: session-quotation | as-of: 2026-12-03]

## hooks.py 연결 (2026-12-14 main 5e52238b 기준)
- `after_migrate`의 `custom_permissions.ensure_custom_permissions`가 migrate 때마다 커스텀 DocPerm 규칙을 다시 적용한다 — DocType 재적재가 DocPerm 행을 지우고 JSON 선언분만 다시 넣기 때문이며, KC Auditor 읽기 줄 같은 Custom DocPerm이 이 경로로 유지된다 [source: repo-hooks | as-of: 2026-12-14]

## BOM Creator (PBM 세션)
- 2026-12-09 BOM Creator "Back to Draft" 버튼은 Amend 권한이 있는 사용자에게만 보이며, 읽기 전용인 KC Auditor에게는 보이지 않는다([[doctype-bom-creator]]) [source: session-pbm | as-of: 2026-12-09]
- 2026-12-03 KC Auditor 관련 메모가 여러 세션에서 중복으로 기록됐고 PBM 세션은 자기 중복분만 지웠다 [source: session-pbm | as-of: 2026-12-03]

## 변경 이력 (repo-git-log-part2)
- 6bf30ced: KC Auditor 역할이 accounting_kr 문서 읽기·수정(설정·마감·기수는 읽기 전용)과 보고서·메뉴 권한을 받았다 [source: repo-git-log-part2 | as-of: 2026-12-03]
- 70c5533f: KC Auditor(모회사 감사 계정)는 Project Photo 원본을 내려받지 못한다 — download() 거절, 썸네일·미리보기만; System Manager를 함께 가진 계정은 예외; Download Original 버튼과 Other Versions는 숨기지 않고 회색 비활성(세용님 요청) [source: repo-git-log-part2 | as-of: 2026-12-03]

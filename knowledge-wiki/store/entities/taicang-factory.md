---
name: taicang-factory
description: 중국 태창(Taicang) 공장. eClestra 회사 "Taicang Factory"로 등록된 Bottom-up 포장·QR·라벨 인쇄 현장이자 TC- 품목·PBM-TC 문서의 공장
aliases: ["Taicang", "Taicang Factory", "태창", "태창 공장", "TC"]
metadata:
  type: site
---
## 개요
- Taicang은 eClestra에서 회사(Company) "Taicang Factory"로 등록돼 있고, 현장 포장 사용자들의 User.company가 Taicang Factory다. [source: session-qr | as-of: 2026-12-10]
- 현장 담당은 [[freddy]], [[alvin]] 등이며, 요청은 Teams로 [[seyong]]에게 오고 [[session-qr]]이 고친다. [source: session-qr | as-of: 2026-12-10]
- 현장은 중국에서 태블릿·iPhone·Windows PC로 eClestra를 쓰고, 손 스캐너는 [[honeywell-voyager-1472g]]이다. [source: session-qr | as-of: 2026-12-10]
- Taicang 품목 코드는 `TC-` 접두사를 쓴다(예: TC-MP-FGS70A-IG, TC-SCREW-M4x8 M/C-C2SG), Taicang PBM 이름 예는 PBM-TC-26-162다. [source: session-qr | as-of: 2026-12-09]

## 수주·품목 (Sales Order 세션)
- Taicang은 색이 확정되기 전 "color to be confirmed (TBC)"로 공장에 먼저 발주하고 확정 뒤 SO를 amend한다(FB-00357, 요청자 Steven ZUO) [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 시점 TC 옵션 품목 814개 중 740개는 Product Section이 비어 있다 [source: session-sales-order | as-of: 2026-12-03]
- TC에는 좌/우 pivot 품목이 따로 있어, DHS([[doctype-door-hardware-spec]]) → 옵션 자동 규칙을 해외에 넓힐 때 손잡이 방향 조건이 필요하다 [source: session-sales-order | as-of: 2026-12-14]
- TC 품목 예: TC-OPT-012(클로저 타공), TC-S-HW-145(D70 도어클로저), TC-S-HW-221(드롭씰), TC-S-HW-169(하부 플러시볼트 드롭씰 키트), TC-MP-ALAGDA40T/ALAGDI40T(Active/Inactive Leaf) [source: session-sales-order | as-of: 2026-12-14]

## PBM·BOM 규칙 (PBM 세션)
- Taicang [[doctype-project-billing-master]]의 Hinge Type은 2026-12-01(8ca7678d, FB-00352)부터 DHS가 있는 모든 도어에서 [[doctype-formula-library]] "Hinge Type - Mplus"로 채워진다; 그 전에는 Mplus 도어만 채워져 Align(P95)·C45 도어는 빈 값이었다(~2026-12-01까지) [source: session-pbm | as-of: 2026-12-01]
- Hinge Type이 비면 PBM이 BOM 조건을 적용하지 않아 CL-300과 CL-300AS 자재가 함께 나온다(PBM-TC-26-177, [[alvin]] 제보) [source: session-pbm | as-of: 2026-12-01]
- Taicang `hinge_num`은 Leaf `leaf_height`가 2500 초과면 4, 아니면 3이다 [source: session-pbm | as-of: 2026-12-01]
- hooks.py `app_include_js`의 `pbm_print_default_v3.js`로 Taicang Factory 사용자는 PBM 인쇄 기본 포맷이 "Clestra PBM EN"이다(새로고침에도 유지) [source: repo-hooks | as-of: 2026-12-14]
- Taicang 사용자는 회사 국가가 한국이 아니라 [[doctype-bom-creator]] "Back to Draft" 버튼 등 `clestra.t` 문구를 영어로 본다 [source: session-pbm | as-of: 2026-12-09]
- 2026-12-14 PBM-TC-26-200을 [[clea]] 이름으로 Get BOM Items → Generate Billing 다시 실행했다(FB-00363); SO-32267 쪽 수정 뒤 재생성은 보드 123으로 Sales Order 세션([[session-sales-order]])을 기다린다 [source: session-pbm | as-of: 2026-12-14]

## 라벨 인쇄
- Taicang 라벨 프린터는 중국어 글꼴을 지원한다(2026-10 기준). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- eClestra에 "Taicang Factory" Label Printer(Agent 방식)가 등록돼 있고, 팔레트 라벨은 Packing QR([[doctype-packing-qr]])의 company가 Taicang Factory이면 이 프린터로 나간다([[doctype-label-printer]]). [source: session-qr | as-of: 2026-12-10]
- 테스트 인쇄는 실제 Taicang 프린터로 출력되므로 개발 세션은 보내지 않는다. [source: session-qr | as-of: 2026-12-10]
- 2026-08 Taicang 라벨 프린터 설치용으로 Zebra ZT231(300dpi) + Android 태블릿 구성의 런북과 방문 체크리스트가 만들어졌다. 주력은 현장 LAN의 로컬 인쇄 에이전트, 보조는 Web Bluetooth이며 Tailscale 없이 바깥으로 나가는 HTTPS만 쓴다([[label-print-agent]]). [source: repo-docs | as-of: 2026-08-09]
- 중국 본토에서는 claude.ai에 직접 접속할 수 없어 방문 전에 파일·키를 확보하고, 현장 백업은 폰 Tailscale로 AWS의 Claude Code에 접속하는 방식으로 잡았다. [source: repo-docs | as-of: 2026-08-09]
- 한 사용자가 여러 회사(7개) Company 권한을 가지면, 문서 회사에 프린터가 없을 때 Taicang Factory와 [[clestra-korea]] 프린터가 모두 후보가 되어 "Multiple printers available" 오류가 났다(12-10 수정). [source: session-qr | as-of: 2026-12-10]

## Bottom-up 포장 도입 경과(2026-10~11)
- Taicang은 도어 단위를 세트가 아니라 따로 포장하고 현장이 미리 계획한 포장을 100% 따를 수 없어, [[gumi-factory]]의 계획형 흐름과 별도로 bottom-up 모드(품목 바코드 → 패키지 → 팔레트)가 2026-10-15 구현됐다([[artifact-freddy-bottom-up-packing]]) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- Taicang item code 다수는 최대 93자의 긴 설명문이라 바코드에 item code 대신 품목별 짧은 고유 번호를 쓰며, 짧은 코드로 바꾸는 검토를 제안받았다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 2026-10-15 billing master에 쓰이는 Taicang 품목 1,560개에 바코드가 발급됐다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 2026-11-09 /pack 작업자 화면 버그(10-19부터 첫 로딩 실패)가 고쳐졌고 화면이 중국어로 바뀌었으며, 새 Taicang 포장 문서는 모두 Bottom-up으로 시작하게 됐다([[artifact-taicang-packing-reply]]) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2026-11-09 시점 현장은 여전히 데스크 화면에서 품목 행을 손으로 넣는 top-down 방식으로 일했고 시스템의 Package는 0개였다(~2026-11-09 시점; 2026-12-10 기록은 Bottom-up 사용) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 포장 팀은 솔리드 패널, 프로파일, 부속, 도어 리프 4팀이며, [[seyong]]은 packing 문서마다 소유자 1명, 팀별 자기 Package에서만 폰 작업, 데스크 품목 표 포장 금지를 요구했다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 오류·로딩 실패는 Teams로 즉시(스크린샷과 화면 이름) 알리고 메일은 결정 사항에만 쓰도록 Seyong이 요청했다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## 포장 현장 운영(2026-12)
- Taicang은 Bottom-up 포장(포장할 때 바코드를 찍어 상자를 만들고 팔레트에 싣는 방식)을 쓴다([[packing-and-qr-labels]]). [source: session-qr | as-of: 2026-12-10]
- Taicang 포장 사용자 3명은 Taicang Packing QR 4건 모두에 쓰기 권한이 있고, 받는 쪽(CHKK, [[clestra-kk]])은 보기만 한다(12-10부터). [source: session-qr | as-of: 2026-12-10]

## 회계
- Taicang의 기본 통화는 현재 HKD이고 장부는 RMB로 쓴다; 회계 계획 문서는 중국 모듈 `Accounting CN`([[kingdee-k3]] 대체) 전에 이것과 发票를 먼저 정해야 한다고 적었다. [source: artifact-accounting-plan | as-of: 2026-12-02]

## 문제·미결
- 현장 태블릿(Android)의 중국어 입력기가 손 스캐너 입력을 한자로 바꿔 /pack([[pack-page]]) 스캔이 깨진다. 웹에서는 막을 수 없어 태블릿 키보드를 영문으로 바꿔야 하며, 12-14 기준 현장 재시험 전이다(12-10 약 17:00 이후 /pack 포장 기록 없음). [source: session-qr | as-of: 2026-12-14]
- Top Cover: 도어클로저가 있는 CL-300AS 도어에 일반 커버와 CL-300AS용 커버가 둘 다 나온다 — BOM의 도어클로저용 일반 커버 행에 Hinge Type 조건이 없기 때문이며, 둘 다 필요한지는 Taicang(Alvin) 확인이 필요하다 [source: session-pbm | as-of: 2026-12-01]

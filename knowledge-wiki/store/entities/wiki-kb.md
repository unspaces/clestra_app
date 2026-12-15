---
name: wiki-kb
description: eClestra 위키 안의 비공개 회사 지식 베이스(Wiki Space "지식 베이스", 주소 wiki-kb, 31페이지). 2026-12-15부터 System Manager만 열람하며 브랜드 가이드·Vademecum 같은 기밀 자료도 담는다
aliases: ["wiki-kb", "/wiki-kb", "지식 베이스", "비공개 지식 베이스", "eClestra 지식 베이스", "knowledge base wiki"]
metadata:
  type: system
---
## 구성
- 2026-12-15 [[session-wiki]]가 지식 베이스 29페이지를 [[eclestra-wiki]]에 새 Wiki Space "지식 베이스"(주소 `wiki-kb`)로 올렸다; 요청받은 주소 `kb`는 Frappe 기본 도움말 경로와 겹쳐 쓰지 않았다. [source: session-wiki | as-of: 2026-12-15]
- 사이드바는 원본 순서대로 8그룹이다: 시작하기 / 영업 / 설계 / 생산·출하 / 마스터 데이터 / 경영지원 / IT·운영 / 기록. [source: session-wiki | as-of: 2026-12-15]
- 본문은 원본 그대로이며, 첫 줄 제목 제거·내부 링크 주소 변환·굵은 글씨와 `<doc>` 같은 자리표시 보호 처리만 했다; 29페이지를 HTML로 바꿔 표·코드 블록 개수가 원본과 같은 것을 확인했다. 기록자는 [[clea]]다. [source: session-wiki | as-of: 2026-12-15]
- 원본은 클라우드 세션 "Knowledge-wiki 회사 지식 베이스 정리"가 GitHub `unspaces/clestra_app`의 `claude/nice-dijkstra-tqokft` 브랜치에 둔 `knowledge-wiki/wiki/*.md`(페이지별 마크다운)와 `manifest.json`(목차)이다; entities/·_schema.md 같은 Agent Knowledge 형식은 그 브랜치에 없다. [source: session-marketing | as-of: 2026-12-15]
- 페이지 예: `wiki-kb/overview`, `wiki-kb/sources`, `wiki-kb/marketing`, `wiki-kb/brand`, `wiki-kb/vademecum`. [source: session-marketing | as-of: 2026-12-15]

## 공개 범위
- 처음(2026-12-15 00:49 UTC)에는 사용자가 고른 대로 비공개(published=0)로 두어 웹에서는 누구도 열 수 없고(404) System Manager만 Desk의 Wiki Page 목록에서 내용을 볼 수 있었다(~2026-12-15 01:12 UTC까지). [source: session-wiki | as-of: 2026-12-15]
- 사용자 지적("https://eclestra.com/wiki-kb/overview → 404 에러가 납니다"): Frappe 위키는 published=0 페이지를 System Manager를 포함한 모두에게 404로 보여 준다; 내용 문제는 아니었다. [source: session-wiki | as-of: 2026-12-15]
- 2026-12-15 01:12 UTC부터 clestra_app의 새 파일 `utils/kb_wiki.py`와 hooks.py `page_renderer` 한 줄로 `wiki-kb` 페이지를 System Manager에게만 보여 준다(웹 gunicorn 무중단 재적재, 다른 세션 보류 요청 없음): 관리자 200, 게스트 404, 일반 직원 거부, 위키 검색에도 안 나온다. [source: session-wiki | as-of: 2026-12-15]
- 위키에는 역할별 차단 기능이 없어서, 감사 계정([[role-kc-auditor]] 등)을 막고 공개하려면 코드 변경과 재적재가 필요하다(Wiki 세션 설명). [source: session-wiki | as-of: 2026-12-15]
- Vademecum이 기밀이라 걱정했던 부분은 System Manager 전용 전환으로 해결됐다(Marketing 세션 보고). [source: session-marketing | as-of: 2026-12-15]

## 페이지 추가·수정 (2026-12-15)
- 브라우저 확인 중 문단 바로 다음 줄의 목록 23곳이 목록이 되지 않아 빈 줄을 넣었고(이 위키는 목록 앞에 빈 줄 필요), 굵은 글씨 안 코드 4곳의 별표 노출을 고쳤다. [source: session-wiki | as-of: 2026-12-15]
- [[session-marketing]] 요청으로 새 페이지 2개를 올려 모두 31페이지가 됐다: "Vademecum (Clestra 신입 안내서)"(시작하기 그룹, [[clestra-vademecum]]), "브랜드·디자인 가이드"(경영지원 그룹, [[clestra-brand-guide]]; 로고·PPT 그림 11장은 비공개 파일, 게스트 403). [source: session-wiki | as-of: 2026-12-15]
- 마케팅 페이지의 담당 세션을 Marketing 세션으로 바꾸고 Instagram 상태를 최신으로 고쳤으며, 출처 페이지에 NAS 자료 2개를 더했다. [source: session-wiki | as-of: 2026-12-15]
- 01:18 UTC Marketing 세션이 고친 원고로 brand·vademecum 두 페이지를 덮어썼다(절마다 출처 줄 brand 8개·vademecum 16개, 브랜드 색 CONFLICT 표시, PPT 레이아웃 이름 `1_Intertitre_CR` 수정; 그림 11장·색 견본 유지, 게스트 404). [source: session-wiki | as-of: 2026-12-15]
- Marketing 세션이 만든 knowledge-wiki 형식 파일 32개는 원본 브랜치 형식(페이지별 마크다운 + 목차)과 달라 위키 페이지로 올리지 않고 서버의 받은 폴더에 그대로 두었다. [source: session-wiki | as-of: 2026-12-15]

## 문제·미결
- 2026-12-15 기준 `hooks.py`·`utils/kb_wiki.py`는 커밋 전이며, main 커밋 여부는 사용자 결정 대기다(hooks.py에는 다른 세션이 바꾼 파일 mode 변경도 함께 들어감). [source: session-wiki | as-of: 2026-12-15]
- 위험: 새 두 페이지(brand, vademecum)는 원본 브랜치에 없어, 클라우드 세션이 브랜치를 기준으로 wiki-kb를 다시 만들면 빠질 수 있다; 브랜치에 커밋·push할지는 사용자 결정 대기다. [source: session-marketing | as-of: 2026-12-15]
- Wiki 세션은 Knowledge-wiki(클라우드) 세션에 변경 내용을 보냈지만 읽었는지는 확인되지 않는다. [source: session-wiki | as-of: 2026-12-15]
- 이 훅이 /pack, /pkg, /pallet, /qr_item과 QR 위키 페이지 열람에 영향을 줄 수 있어 QR 세션이 반영 뒤 확인을 제안했다([[session-qr]]). [source: session-qr | as-of: 2026-12-15]

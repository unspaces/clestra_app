---
name: libredwg
description: DWG를 DXF·SVG로 바꾸는 오픈소스 라이브러리. eClestra 도면 미리보기(0.13.4)와 DWG 수량 산출·규칙 분석(0.15)에 병행해 쓰인다
aliases: ["libredwg", "LibreDWG", "dwg2dxf", "dwglayers", "dwg2SVG", "dwgread", "libredwg 0.15", "libredwg 0.13.4"]
metadata:
  type: system
---
## 설치 위치와 버전
- AWS [[eclestra]] 서버에는 `/usr/local`의 0.13.4(eClestra 도면 미리보기용)와 사용자 홈 아래 `opt/libredwg-0.15`가 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 서버 0.13.4는 2026-06-24 소스 빌드로 `/usr/local`에 make install(root 소유)한 것이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 공식 0.15(tag 0.15, 2026-11-28, tarball sha256이 dist.sha256과 일치)를 `/home/frappe/opt/libredwg-0.15`에 자체 rpath로 빌드했다(sudo·서비스 재시작 없음, 소스 tarball은 `/home/frappe/opt/src`에 보관) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- eClestra 서버의 0.15 설치 prefix는 244MB이고, 소스 tarball과 dist.sha256만 남기고 빌드 트리는 지웠다 [source: session-eclestra-main | as-of: 2026-12-14]
- [[clestra-server]]에는 2026-12-14 `~/opt/libredwg-0.15`로 0.15를 설치했다(사용자 공간 소스 빌드, `./configure --prefix=$HOME/opt/libredwg-0.15 --disable-bindings` + rpath, `make -j8`). 빌드는 10분 안팎이다. [source: session-drawings-management | as-of: 2026-12-14]
- eClestra 도면 미리보기는 계속 AWS의 0.13.4를 쓰고, clestra-server 설치는 미리보기와 관계없다. [source: session-drawings-management | as-of: 2026-12-14]

## 쓰임
- eClestra 서버 `drawing_converter`의 `dwg_to_dxf.py`·`dwg_to_svg.py`는 `dwg2dxf`·`dwg2SVG`를 PATH(shutil.which)로 불러 `/usr/local/bin`의 것을 쓰며, `dwgread`는 쓰지 않는다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `drawing_converter` 상수: pipeline.py `_EZDXF_MAX_DWG_BYTES` = 8MB(넘으면 SVG 경로), svg_to_png.py `_MAX_SVG_BYTES` = 25MB; pipeline의 `run`은 Clestra Sales Order on_update 훅이다 [source: session-eclestra-main | as-of: 2026-12-14]
- 도면 분석에는 `dwglayers`(레이어 목록), `dwg2dxf`(DXF 변환 후 ezdxf로 읽기)를 쓴다. [source: session-drawings-management | as-of: 2026-12-14]
- 도면 매칭 서버에 DWG를 SVG로 바꾸는 입력 경로를 붙일 때 `dwg2SVG`를 쓸 수 있다([[session-drawing-matcher]]). [source: session-drawings-management | as-of: 2026-12-14]

## 결정: 0.13.4와 0.15 병행 (2026-12-14, Netflix Seoul 검증)
- 결정(2026-12-14, [[seyong]]): 0.13.4는 `/usr/local`에 미리보기용으로 남기고, 0.15는 물량 산출 등 새 코드에서만 `dwg2dxf`를 전체 경로로 불러 쓴다; 되돌리려면 그 폴더만 지우면 된다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결정 원문(Netflix 세션 전달): "0.13.4는 미리보기용으로 남겨 두고 0.15는 물량 산출 코드에서만 쓰도록 하는 권장안으로 확정할게요"; `/usr/local` 교체·PATH 변경·재시작 없음 [source: session-eclestra-main | as-of: 2026-12-14]
- 이 결정 전 사용자는 "서버 libredwg 를 0.15로 올리세요"라고 했으나, 미리보기 손상 때문에 병행 방식으로 확정됐다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 서버 도면 미리보기는 8MB 넘는 DWG를 `dwg2SVG`로 SVG로 바꾸는데, 0.15는 SVG를 훨씬 크게 만들어 미리보기 한도(25MB) 안에 드는 대형 도면이 17개 중 9개에서 3개로 줄어든다(지금 보이는 미리보기 6개가 깨짐) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 검증 기록 (2026-12-14, [[session-netflix-seoul-check]]·[[session-eclestra-main]])
- 0.13.4는 실제 PL 도면을 읽지 못했다: 5MB 넘는 평·입면 18개는 dwg2dxf에서 멈추고 작은 파일 12개는 ezdxf가 거부했으며, 대안으로 `dwgread -O JSON`이 큰 파일도 읽었다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 맥(Homebrew)에 설치한 0.15에서는 PL-06(9.8MB)과 PL-08이 정상 변환돼, ODA 도입보다 서버 libredwg 업그레이드를 먼저 권했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- Netflix DWG 64개(고유 이름 기준)가 0.15에서 모두 DXF로 변환돼 ezdxf로 읽혔고 0.13.4는 22개만 성공했다; 5MB 넘는 26개 전부, 정렬 핸들(SORTENTSTABLE) 오류 파일, 변환 중 잘리던 파일이 0.15에서 풀렸다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 0.13.4로 검증할 때는 `dwgread -O JSON`을 스트리밍으로 읽어 조사했고, 그 뒤 0.15를 빌드해 64/64 통과했다 [source: session-eclestra-main | as-of: 2026-12-14]
- PL-07에서 0.15 결과의 블록 수와 유리 치수 합이 이전 분석 값과 같았다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- PL-07 검증 값: [M+] 블록 삽입 146개, GLASS 치수 합 48.26m [source: session-eclestra-main | as-of: 2026-12-14]
- eClestra Main 검증(2026-12-14): 0.15에서 가장 큰 DXF는 123MB였고 ezdxf로 23초 안에 읽혔으며, PL-07 Clestra 블록은 146개로 앞선 집계와 같았다 [source: session-eclestra-main | as-of: 2026-12-14]
- `dwgread -O JSON` 스트리밍 해석 규칙: 객체 하나는 `    {` 줄과 `    },` 줄 사이에 있고, handle의 절대값은 리스트의 마지막 원소이며, `entmode` 2는 modelspace, LWPOLYLINE은 `flag & 512`면 닫힌 선, ATTRIB의 ownerhandle은 그 INSERT다 [source: session-eclestra-main | as-of: 2026-12-14]

## 문제·한계
- 0.13.4 문제 기록(eClestra Main): `dwg2dxf` 기본 모드는 큰 DWG에서 SIGABRT(munmap_chunk)로 죽고, `--as r2000`은 엔티티를 잃으며 `-b` 출력은 ezdxf가 읽지 못한다; SORTENTSTABLE이 든 출력은 ezdxf에서 "Invalid sort handle code 331" 오류가 나서 DXF 글자에서 그 표를 걸러 냈다(0.15는 필요 없음) [source: session-eclestra-main | as-of: 2026-12-14]
- ezdxf로 직접 SVG를 그리는 방법(큰 도면을 다른 렌더링 경로로 돌리는 시험)은 한 파일에서 SVG 636MB·249초·메모리 4.8GB를 썼고 다른 파일은 오류가 나서 쓸 수 없었다 [source: session-netflix-seoul-check | as-of: 2026-12-14] [source: session-eclestra-main | as-of: 2026-12-14]
- 2011–2013 오래된 DWG 일부는 변환에 실패하고(전수 15,168개 중 66개, 0.4%), 일부 건축 DWG는 ezdxf에서 DXFStructureError가 난 뒤 recover도 실패한다. [source: session-drawings-management | as-of: 2026-12-14]
- 오래된 DWG의 깨진 한글은 surrogate 문자를 만들어 JSON 저장이 실패하므로 `ensure_ascii=True`로 저장한다. [source: session-drawings-management | as-of: 2026-12-14]

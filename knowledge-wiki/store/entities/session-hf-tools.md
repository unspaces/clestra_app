---
name: session-hf-tools
description: Claude Code 작업 세션 "Hugging Face 도구 설치". 2026-12-04~07 사용자 맥북에 Hugging Face 도구·PyTorch(MPS)·Ollama 로컬 LLM(qwen3:30b-a3b)을 설치·시험한 기록
aliases: ["Hugging Face 도구 설치 세션", "Hugging Face 도구 설치", "huggingface_hub", "hf"]
metadata:
  type: workstream
---
## 범위·기간
- 사용자의 맥북(M2 Max, 32GB)에 Hugging Face 도구·PyTorch·Ollama와 로컬 LLM을 설치한 세션이며, 이 자료가 다루는 기간은 2026-12-04~2026-12-07이다 [source: session-hf-tools | as-of: 2026-12-07]
- 요청은 Dispatch에서 온 작업(Task from Dispatch) 형태로 들어왔다 [source: session-hf-tools | as-of: 2026-12-04]

## Hugging Face 설치 (2026-12-04)
- `huggingface_hub` 2.6.0, `transformers` 5.20.2를 기본 `python3`(3.10)에 설치했다(전에는 둘 다 없었음) [source: session-hf-tools | as-of: 2026-12-04]
- 이 버전에서 `huggingface-cli` 명령은 없어지고 `hf`로 바뀌었다(`hf --version` 2.6.0, 로그인은 `hf auth login`) [source: session-hf-tools | as-of: 2026-12-04]
- 맥북에는 Python이 둘이다: `pip3`는 Homebrew Python 3.13(`/usr/local`, Intel x86_64 빌드), `python3`는 python.org Python 3.10(arm64 네이티브) [source: session-hf-tools | as-of: 2026-12-05]
- `pip3 install ... --break-system-packages` 요청으로 3.13 쪽에도 설치되어 `transformers` 5.26.0이 들어갔고, 터미널의 `hf`는 3.13 쪽이 먼저 잡힌다 [source: session-hf-tools | as-of: 2026-12-04]
- 다운로드·로그인 용도로는 3.13 쪽 `hf`도 문제없지만, 3.10 쪽을 확실히 쓰려면 python.org 3.10 설치 경로의 `bin/hf`를 직접 호출하라고 안내했다 [source: session-hf-tools | as-of: 2026-12-05]

## PyTorch (2026-12-05)
- Python 3.10에 `torch` 2.14.1, `torchvision` 0.29.2, `torchaudio` 2.11.1을 설치했고 `MPS available: True`, 작은 BERT 모델(무작위 가중치)로 `mps:0` 추론이 성공했다 [source: session-hf-tools | as-of: 2026-12-05]
- Homebrew Python 3.13(Intel 빌드)에는 `No matching distribution found for torch`로 설치 실패했고, 설치되더라도 Rosetta로 돌아 MPS를 쓸 수 없다 [source: session-hf-tools | as-of: 2026-12-05]
- 권장: 패키지 추가는 `python3 -m pip install ...`(3.10)로 하고, 3.13에서 MPS가 필요하면 `/opt/homebrew`의 arm64 `python3.13`을 쓰는 방법이 있다 [source: session-hf-tools | as-of: 2026-12-05]

## Ollama와 로컬 모델 (2026-12-05)
- Ollama 0.32.5가 이미 `/Applications/Ollama.app`으로 설치되어 서버가 응답 중이어서 새로 설치·기동하지 않았다 [source: session-hf-tools | as-of: 2026-12-05]
- `qwen3:30b-a3b`(18GB, 약 18.56GB 다운로드)를 받아 `ollama list`에 등록했고 한국어 답변 테스트를 통과했다 [source: session-hf-tools | as-of: 2026-12-05]
- 성능: 약 74 토큰/초, 100% GPU(Metal), 첫 로딩 10초, 로드 시 메모리 24GB(컨텍스트 65,536 기준), 5분 미사용 시 자동 언로드 [source: session-hf-tools | as-of: 2026-12-05]
- 이 모델은 답 전에 긴 추론을 출력하므로 짧은 답만 원하면 `--think=false`로 끈다 [source: session-hf-tools | as-of: 2026-12-05]

## 상태 (2026-12-07)
- 2026-12-07 기준 설치는 끝났고 autocompact를 auto로 설정한 것이 마지막 기록이다 [source: session-hf-tools | as-of: 2026-12-07]

## 미결
- Hugging Face 로그인은 사용자가 직접 `hf auth login`을 실행해야 하는 상태로 남았다 [source: session-hf-tools | as-of: 2026-12-04]

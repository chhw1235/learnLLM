# CLAUDE.md

이 파일은 Claude Code(claude.ai/code)가 이 저장소에서 작업할 때 참고하는 안내서입니다.

## 저장소 소개

Sebastian Raschka의 **『Build a Large Language Model (From Scratch)』**(한국어판: 『밑바닥부터 만들면서 배우는 LLM』, 길벗 2025)을 장별로 따라 하며 공부하는 개인 학습용 저장소입니다. 코드는 책을 보며 직접 입력한 실습 코드이며, 빌드 시스템, 테스트, `requirements.txt`는 없습니다.

[urlNote.txt](urlNote.txt)에는 공식 예제 코드 저장소(`rasbt/LLMs-from-scratch`, 한국어판 `rickiepark/llm-from-scratch`), 정오표, 해설 영상 링크가 정리되어 있습니다. 사용자의 코드가 책과 다를 때는 이 저장소들과 비교해 확인합니다.

## 파일 구조

- [practice/](practice/): 실습 코드를 두는 폴더입니다. 파일 이름은 해당 실습의 주제를 따릅니다.
  - [practice/SimpleTokenizerV1.py](practice/SimpleTokenizerV1.py): 2장 텍스트 토큰화(2.2~2.3절) 실습입니다. `the-verdict.txt`(단편 소설)가 없으면 내려받고, 정규식으로 토큰을 분리하고(4690개), 어휘 사전을 만든 뒤(1130개), `SimpleTokenizerV1` 클래스의 `encode`/`decode`를 테스트합니다.
  - [practice/SimpleTokenizerV2.py](practice/SimpleTokenizerV2.py): 2.4절 특수 토큰 실습입니다. 어휘 사전 끝에 `<|endoftext|>`, `<|unk|>`를 추가하고(1132개), 사전에 없는 단어를 `<|unk|>`로 바꾸는 `SimpleTokenizerV2`를 테스트합니다.
  - [practice/BytePairEncoding.py](practice/BytePairEncoding.py): 2.5절 바이트 페어 인코딩 실습입니다. `tiktoken`의 GPT-2 토크나이저로 인코딩·디코딩하고, 연습문제 2.1(`"Akwirw ier"`를 조각으로 나누고 복원하기)을 풉니다.
  - [practice/SlidingWindow.py](practice/SlidingWindow.py): 2.6절 슬라이딩 윈도 실습입니다. 입력과 한 칸 민 타깃 쌍을 만들고, `GPTDatasetV1`과 `create_dataloader_v1`으로 데이터 로더를 테스트합니다. 실행할 때마다 `the-verdict.txt`를 새로 내려받습니다.
  - [practice/TokenEmbedding.py](practice/TokenEmbedding.py): 2.7절 토큰 임베딩 실습입니다. `torch.nn.Embedding(6, 3)`으로 임베딩 층을 만들고, 토큰 ID `[2, 3, 5, 1]`을 4×3 벡터로 바꿉니다.
  - [practice/PositionalEncoding.py](practice/PositionalEncoding.py): 2.8절 단어 위치 인코딩 실습입니다. 토큰 임베딩(50257×256)과 위치 임베딩(4×256)을 더해 입력 임베딩 `[8, 4, 256]`을 만듭니다. 임베딩 값은 난수라서 책과 모양만 비교합니다.
  - [practice/SimpleSelfAttention.py](practice/SimpleSelfAttention.py): 3.3절 훈련 가능한 가중치가 없는 셀프 어텐션 실습입니다. 단어 6개(3차원)로 어텐션 점수(점곱), 어텐션 가중치(소프트맥스), 문맥 벡터(가중합)를 구하고, 행렬 곱셈으로 모든 단어에 대해 한 번에 계산합니다.
- [notes.md](notes.md): 학습 노트입니다. 현재 진도, 날짜별로 공부한 내용, 대화에서 정리한 설명이 있습니다. **대화를 시작할 때 먼저 읽고**, 공부를 마칠 때 그날 내용을 추가합니다.

코드의 주석은 한국어로 작성하며, 책의 쪽수나 절 번호(예: `121 page`, `2.3 section`)와 책에 나온 기대 출력값(예: `# 4690`, `# 1130`)을 함께 적습니다. 코드를 추가하거나 수정할 때도 이 방식을 따릅니다.

## 실행 환경

- Windows, Python **3.14** 가상환경(`.venv/`)을 사용합니다. `.venv/Scripts/python.exe practice/SimpleTokenizerV1.py`처럼 실행하거나 가상환경을 활성화한 뒤 실행합니다.
- 가상환경에는 `torch`, `tiktoken`, `numpy`, `pandas`, `matplotlib`, `tqdm`, JupyterLab이 설치되어 있어 이후 장(tiktoken BPE, PyTorch 데이터셋과 모델, GPT-2 가중치)까지 다룰 수 있습니다.
- 스크립트는 `the-verdict.txt`를 상대 경로로 읽고 내려받으므로, 실행한 위치(현재 디렉터리)에 파일이 생깁니다. 저장소 루트에서 실행하는 것을 기본으로 합니다.

## git에서 제외하는 파일

`.venv/`, 내려받는 데이터(`the-verdict.txt`), 모델 가중치(`*.pth`, `*.pt`, `*.safetensors`)는 코드를 실행하면 다시 받거나 만들 수 있으므로 `.gitignore`로 제외합니다. 이 파일들은 커밋하지 않습니다.

## 커밋 금지 규칙 (개인정보·저작권)

다음 내용은 **절대 커밋하지 않습니다.** 공개 저장소에 한 번 올라가면 기록에서 완전히 지우기 어렵기 때문입니다.

- **개인정보**: 이메일 주소, 전화번호, 실명, 주소, 계정 아이디와 비밀번호, API 키, 토큰, `.env` 같은 비밀 설정 파일
- **저작권 침해 우려가 있는 내용**:
  - 책 본문, 그림, 표를 그대로 옮기거나 스캔·촬영한 파일(PDF, 이미지 등)
  - 유료 강의 자료, 정오표 등 출판사나 저자의 자료 원본
  - 라이선스를 확인하지 않은 데이터셋과 모델 가중치

커밋하기 전에 다음을 지킵니다.

1. `git status`와 `git diff --staged`로 올라갈 파일과 내용을 직접 확인합니다.
2. 위 항목에 해당하는 내용이 있으면 커밋하지 않고 사용자에게 먼저 알립니다.
3. 필요하면 해당 파일을 `.gitignore`에 추가합니다.

책을 보며 직접 작성한 실습 코드, 짧은 인용과 출처 표기(쪽수, 절 번호), 공식 저장소 링크는 커밋해도 됩니다.

## 작업 원칙

- 학습용 저장소이므로 개념은 책의 장과 절을 기준으로 설명하고, 이름과 구조도 책을 따릅니다(`SimpleTokenizerV1`, `V2`, `GPTDatasetV1` 등). 임의로 리팩터링하지 않습니다.
- 사용자가 요청하지 않는 한, 현재 진도보다 앞선 내용으로 코드를 "고치지" 않습니다.
- "오늘 공부한 내용"처럼 학습 내용을 리스트로 물으면 **항목 제목만 짧게** 나열합니다. 설명, 코드, 하위 항목은 붙이지 않고, 사용자가 특정 항목을 물을 때만 자세히 설명합니다.
- 코드를 한 줄씩 설명해 달라고 하면 각 줄이 **무엇을 하는지**와 **왜 필요한지**(LLM 학습 흐름에서의 목적)를 함께 설명합니다.
- 사용자가 Python 코드를 Java로 1:1 대응해 달라고 요청한 적이 있습니다. Python 문법을 설명할 때 Java와 비교하는 방법도 쓸 수 있습니다.

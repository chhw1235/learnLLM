# 학습 노트

다른 PC에서 Claude와 이어서 공부할 때 참고하는 기록입니다. 대화 기록은 PC마다 따로 저장되므로, 진도와 대화에서 정리한 내용을 여기에 남깁니다.

## 현재 진도

- 2장 2.7절(토큰 임베딩 만들기)까지 완료했습니다.
- 다음은 2.8절, 단어 위치 인코딩하기입니다.

## 2026-12-21

### 공부한 내용

- 2.4절: 특수 토큰 `<|endoftext|>`, `<|unk|>` 추가
- `all_tokens`로 어휘 사전 만들기 (1132개)
- `enumerate`
- 딕셔너리 컴프리헨션 `{token:integer for ...}`
- `SimpleTokenizerV2`의 `encode`와 `decode`
- 모르는 단어가 `<|unk|>`(1131)로 나오는 이유
- `SimpleTokenizerV2`를 Java로 옮기기

### 대화에서 정리한 내용

**`all_tokens`와 어휘 사전**
- `sorted(list(set(preprocessed)))`: `set`으로 중복을 없애고 정렬해서 단어 1130개를 얻습니다. `sorted`는 set도 바로 받으므로 `list()`는 없어도 결과가 같습니다.
- `extend`로 특수 토큰 2개를 맨 뒤에 붙입니다. `append`를 쓰면 리스트 통째로 항목 하나가 됩니다.
- 책에서 `enumerate(all` / `_tokens)`처럼 줄이 나뉜 것은 지면 폭 때문이고, 코드에서는 `all_tokens` 한 단어입니다.

**`enumerate`와 딕셔너리 컴프리헨션**
- `enumerate(리스트)`는 `(번호, 값)` 튜플을 0번부터 차례로 내놓습니다.
- `{token:integer for integer,token in enumerate(all_tokens)}`은 세 부분으로 되어 있습니다.
  - `for integer,token in enumerate(...)`: 쌍을 꺼내 두 변수에 나눠 넣습니다.
  - `token:integer`: 꺼낸 값으로 `키:값` 항목을 만듭니다. enumerate가 준 순서를 뒤집어 `단어: 번호` 형태가 됩니다.
- `for` 없이 `in`만 쓰면 "들어 있는가?"를 묻는 검사가 됩니다. 그래서 `{token in enumerate(all_tokens)}`는 전혀 다른 코드이고 `NameError`가 납니다.
- `str_to_int`는 단어 → 번호(encode용), `int_to_str`은 번호 → 단어(decode용)입니다.

**모르는 단어가 `<|unk|>`와 1131로 나오는 이유**
- encode에서 사전에 없는 단어("Hello", "palace")를 `"<|unk|>"`라는 글자로 바꾼 뒤 번호로 변환합니다. 원래 단어는 이때 버려지므로 decode해도 되살릴 수 없습니다.
- `<|unk|>.`처럼 마침표가 붙는 것은 `.`을 따로 떼어 저장했다가 decode에서 구두점 앞 공백을 지웠기 때문입니다.
- 1131인 이유: 단어 1130개가 0~1129번, 그 뒤에 `extend`로 붙인 `<|endoftext|>`가 1130번, `<|unk|>`가 1131번을 받습니다. 숫자 자체에 뜻은 없고, 마지막에 추가되어 마지막 번호를 받은 것입니다.
- 2.5절 BPE에서는 모르는 단어를 작은 조각으로 쪼개서 이 문제를 해결합니다.

**Python ↔ Java 대응**
- 딕셔너리 ↔ `Map`, 리스트 컴프리헨션 ↔ `stream().map().collect()`, `A if 조건 else B` ↔ `조건 ? A : B`, `re.sub`의 `\1` ↔ `replaceAll`의 `$1`
- Java의 `String.split()`은 구분자를 버리므로, Python `re.split`처럼 구분자를 남기려면 `Matcher`로 직접 나누는 함수가 필요합니다.

### 메모

- 회사에서 쓰는 노트북(개인 노트북)에 `.venv`와 Python이 없어서 코드를 실행해 보지 못했습니다. 집에서 실행해 출력값을 확인합니다.
  - `print(len(vocab.items()))` → `1132`
  - `tokenizer.encode(text)` → `[1131, 5, 355, 1126, 628, 975, 10, 1130, 55, 988, 956, 984, 722, 988, 1131, 7]`
- [practice/SimpleTokenizerV2.py](practice/SimpleTokenizerV2.py)에는 `encode` 안에 확인용 `print("preprocessed ::: ...")`가 들어 있습니다.

## 2026-12-21 (집)

- 2.5절 BPE: [practice/BytePairEncoding.py](practice/BytePairEncoding.py), 연습문제 2.1
- 2.6절 슬라이딩 윈도: [practice/SlidingWindow.py](practice/SlidingWindow.py), `GPTDatasetV1`, `create_dataloader_v1`
- 이날 노트는 남기지 않아서, 커밋과 실습 파일을 보고 나중에 적었습니다.

## 2026-12-23

### 공부한 내용

- 2.5절 BytePairEncoding.py 실행 결과
- Python 3.14 설치와 `.venv` 환경 설정
- 스마트 앱 컨트롤과 torch 차단 문제
- 텐서(tensor)
- `iter`와 `next`
- 2.6절 SlidingWindow.py 전체 흐름과 목적
- "다음 토큰 예측"으로 LLM을 학습하는 원리
- 2.7절 토큰 임베딩 (`torch.nn.Embedding`): [practice/TokenEmbedding.py](practice/TokenEmbedding.py)
- 역전파(backpropagation)
- `torch.tensor([2, 3, 5, 1])`
- 임베딩 초기값이 무작위인 이유

### 대화에서 정리한 내용

**텐서**
- 숫자를 담는 다차원 배열입니다(0차원 스칼라, 1차원 벡터, 2차원 행렬...). Java의 `int[][]`와 비슷합니다.
- 리스트 대신 쓰는 이유: 한꺼번에 계산하고, GPU로 옮길 수 있고, 기울기를 자동으로 계산합니다(autograd).
- 2.6절 출력 `[8, 4]`는 배치 8개 × 토큰 4개입니다.

**`iter`와 `next`**
- Java의 `Iterator`와 같습니다. `iter(dataloader)`로 반복자를 만들고 `next()`를 부를 때마다 배치 하나를 꺼냅니다.
- `for batch in dataloader:`도 내부에서 같은 일을 합니다. 처음 몇 개만 확인할 때 `next`를 직접 씁니다.

**2.6절 SlidingWindow.py의 목적**
- 소설을 "입력(x)과 한 칸 민 타깃(y)" 쌍으로, 같은 길이로 잘라, 배치 텐서로 묶는 과정입니다. 학습은 아직 일어나지 않고, 5장 학습에 쓸 재료를 만드는 단계입니다.
- `class`와 `def`는 정의만 되고, 115줄에서 호출할 때 실행됩니다. `__len__`과 `__getitem__`은 DataLoader가 호출합니다.
- `stride=max_length`이면 조각끼리 겹치지 않아 과대적합 위험이 줄어듭니다.

**"다음 토큰 예측"으로 학습하는 원리 (5장 미리 보기)**
- 모델이 어휘 전체에 대해 다음 토큰의 확률을 내놓습니다. 그 확률을 정답(타깃)과 비교해 오차를 구하고, 역전파로 가중치를 조금씩 고치는 일을 반복합니다.
- 다음 토큰을 잘 맞히려면 문법, 지식, 문맥을 알아야 해서, 그 과정에서 그런 능력이 생깁니다.
- 소설 한 편으로는 원리 확인 수준입니다. 책도 5장에서 OpenAI의 학습된 GPT-2 가중치를 불러와 씁니다.

**2.7절 토큰 임베딩**
- 토큰 ID는 번호일 뿐 의미가 없어서, ID 하나를 실수 벡터로 바꿉니다.
- `torch.nn.Embedding(vocab_size, output_dim)`은 vocab_size행 × output_dim열 표이고, **토큰 ID번째 행을 꺼내는 것**이 전부입니다.
- `[2, 3, 5, 1]` → 2, 3, 5, 1번 행 → 모양 `[4]`가 `[4, 3]`이 됩니다.
- 지금 값은 `manual_seed(123)`으로 만든 난수라 의미가 없습니다. 0이 아니라 난수로 시작하는 건 토큰마다 다른 출발점을 주기 위해서입니다. 5장 학습으로 의미가 생깁니다.

**역전파**
- 모델이 틀렸을 때 각 가중치를 얼마나, 어느 방향으로 고칠지(기울기)를 오차에서부터 거꾸로 계산하는 방법입니다.
- 출력의 `requires_grad=True`는 학습 대상, `grad_fn=<EmbeddingBackward0>`은 역전파 때 되돌아갈 계산 기록입니다.

**환경 메모**
- 이 노트북은 스마트 앱 컨트롤이 서명 없는 `python3.15.exe`(uv)와 torch DLL을 차단했습니다. python.org의 Python 3.14.11을 설치했고, 이후 torch도 정상 동작합니다(스마트 앱 컨트롤 설정을 바꾼 것으로 보임).
- VS Code 실행 버튼이 `.venv`를 쓰도록 워크스페이스 설정(`c:\workspace\.vscode\settings.json`, 저장소 밖)을 바꿨습니다.

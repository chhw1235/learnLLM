# 학습 노트

다른 PC에서 Claude와 이어서 공부할 때 참고하는 기록입니다. 대화 기록은 PC마다 따로 저장되므로, 진도와 대화에서 정리한 내용을 여기에 남깁니다.

## 현재 진도

- 2장 2.4절(특수 문맥 토큰 추가하기)까지 완료했습니다.
- 다음은 2.5절, 바이트 페어 인코딩(BPE, `tiktoken`)입니다.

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

- 회사 PC에는 `.venv`와 Python이 없어서 코드를 실행해 보지 못했습니다. 집에서 실행해 출력값을 확인합니다.
  - `print(len(vocab.items()))` → `1132`
  - `tokenizer.encode(text)` → `[1131, 5, 355, 1126, 628, 975, 10, 1130, 55, 988, 956, 984, 722, 988, 1131, 7]`
- [practice/SimpleTokenizerV2.py](practice/SimpleTokenizerV2.py)에는 `encode` 안에 확인용 `print("preprocessed ::: ...")`가 들어 있습니다.

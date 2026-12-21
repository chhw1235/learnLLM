#section 2.5  https://github.com/openai/tiktoken 사용
from importlib.metadata import version
import tiktoken

print(version("tiktoken"));

tokenizer = tiktoken.get_encoding("gpt2")

text = (
    "Hello, do you like tea? <|endoftext|> In the sunlit terraces"
     "of someunknownPlace."
)

integers = tokenizer.encode(text, allowed_special={"<|endoftext|>"})

print(integers)
# [15496, 11, 466, 345, 588, 8887, 30, 220, 50256, 554, 262, 4252, 18250, 8812, 2114, 1659, 617, 34680, 27271, 13]

tokenizer.special_tokens_set
# {'<|endoftext|>'}

print(tokenizer.encode(text, allowed_special='all'))
# 위와 같은 결과

strings = tokenizer.decode(integers)
print(strings)
# Hello, do you like tea? <|endoftext|> In the sunlit terracesof someunknownPlace.

#BPE 토크아니저는 알지 못하는 단어를 개별 문자 또는 부분다언 나누기 때문에 모르는 단어가 나오면
#더 짥은 단어로 쪼개서 토크화한다. 그래서 특수 토든이 필요 없음


# 연습문제2.1
print("----------------------------------------연습문제 2.1")

def test_tokenizer(test_string):
    enTest = tokenizer.encode(test_string, allowed_special='all')
    print("encode ::: " +  str(enTest))

    deTest = tokenizer.decode(enTest)
    print("decode ::: " +  str(deTest))
    
test_tokenizer("Akwirw ier")
test_tokenizer("Ak")
test_tokenizer("w")
test_tokenizer("ir")
deTest = tokenizer.decode([33901, 86, 343, 86, 220, 959])
print("decode" +  str(deTest))
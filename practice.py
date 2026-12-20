import os
import urllib.request
import re


class SimpleTokenizerV1:
    def __init__(self, vocab):  # 정해진 이름 __init__ → 자동 호출
        self.str_to_int = vocab
        self.int_to_str = {i:s for s,i in vocab.items()}

        # print(self.int_to_str)

    def encode(self, text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)

        preprocessed = [
            item.strip() for item in preprocessed if item.strip()
        ]
        ids = [self.str_to_int[s] for s in preprocessed]
        print("ids ::: " + str(ids))
        return ids

    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids])
        # 구둣점 문자 앞의 공백을 삭제합니다.
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
        return text



if not os.path.exists("the-verdict.txt"):
    url = ("https://raw.githubusercontent.com/rasbt/"
           "LLMs-from-scratch/main/ch02/01_main-chapter-code/"
           "the-verdict.txt")
    file_path = "the-verdict.txt"
    urllib.request.urlretrieve(url, file_path)


with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

print("총 문자 개수:", len(raw_text))
print(raw_text[:99])

# 기본적인 토근나이져
text = "The rain in Spain.???The rain in Spain.---The rain in Spain."
result = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)

result=[item for item in result if item.strip()]
print(len(result))

#####################2.3 secttion
preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
preprocessed = [item.strip() for item in preprocessed if item.strip()]
print(len(preprocessed))     # 4690


all_words = sorted(set(preprocessed))
vocab_size = len(all_words)

print(vocab_size)            # 1130

vocab = {token:integer for integer,token in enumerate(all_words)}
for i, item in enumerate(vocab.items()):
    print(item)
    if i >= 50:
        break


tokenizer = SimpleTokenizerV1(vocab)

text = """"It's the last he painted, you know,"
           Mrs. Gisburn said with pardonable pride."""

# text = "Hello, do you like tea?" # 소설에 Hello 단어가 없어 에러 발생

ids = tokenizer.encode(text)
print(ids)
# [1, 56, 2, 850, 988, 602, 533, 746, 5, 1126, 596, 5, 1, 67, 7, 38, 851, 1108, 754, 793, 7]

print(tokenizer.decode(ids))
# " It' s the last he painted, you know," Mrs. Gisburn said with pardonable pride.
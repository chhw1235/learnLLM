#section 2.8 단어 위치 인코딩하기
# 2.7절의 토큰 임베딩은 같은 토큰 ID면 문장 어디에 있든 항상 같은 벡터를 낸다.
# 그런데 "개가 사람을 물었다"와 "사람이 개를 물었다"처럼 단어의 순서(위치)에 따라 뜻이 달라진다.
# 그래서 위치마다 다른 벡터(위치 임베딩)를 만들어 토큰 임베딩에 더해 준다.
# 토큰 임베딩 + 위치 임베딩 = 입력 임베딩 → 이것이 LLM에 실제로 들어가는 입력이다.
import os
import urllib.request

import tiktoken
import torch
from torch.utils.data import Dataset, DataLoader


#####################0. 준비: 2.6절의 데이터셋과 데이터 로더 (SlidingWindow.py와 같은 코드)
class GPTDatasetV1(Dataset):
    def __init__(self, txt, tokenizer, max_length, stride):
        self.input_ids = []
        self.target_ids = []

        # 전체 텍스트를 토큰화합니다.
        token_ids = tokenizer.encode(txt, allowed_special={"<|endoftext|>"})
        assert len(token_ids) > max_length, "토큰화된 입력의 개수는 적어도 max_length+1과 같아야 합니다."

        # 슬라이딩 윈도를 사용해 책을 max_length 길이의 중첩된 시퀀스로 나눕니다.
        for i in range(0, len(token_ids) - max_length, stride):
            input_chunk = token_ids[i:i + max_length]
            target_chunk = token_ids[i + 1: i + max_length + 1]
            self.input_ids.append(torch.tensor(input_chunk))
            self.target_ids.append(torch.tensor(target_chunk))

    def __len__(self):
        return len(self.input_ids)

    def __getitem__(self, idx):
        return self.input_ids[idx], self.target_ids[idx]


def create_dataloader_v1(txt, batch_size=4, max_length=256,
                         stride=128, shuffle=True, drop_last=True,
                         num_workers=0):

    # 토크나이저를 초기화합니다.
    tokenizer = tiktoken.get_encoding("gpt2")

    # 데이터셋을 만듭니다.
    dataset = GPTDatasetV1(txt, tokenizer, max_length, stride)

    # 데이터 로더를 만듭니다.
    dataloader = DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=shuffle,
        drop_last=drop_last,
        num_workers=num_workers
    )

    return dataloader


# 소설 파일 내려받기 (없을 때만)
if not os.path.exists("the-verdict.txt"):
    url = ("https://raw.githubusercontent.com/rasbt/"
           "LLMs-from-scratch/main/ch02/01_main-chapter-code/"
           "the-verdict.txt")
    urllib.request.urlretrieve(url, "the-verdict.txt")

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()


#####################1. 토큰 임베딩 층 만들기 (실제 크기)
# 2.7절에서는 6 × 3 짜리 작은 예시였지만, 이번에는 GPT-2 BPE 어휘 사전 크기 그대로 쓴다.
vocab_size = 50257   # GPT-2 BPE 어휘 사전 크기
output_dim = 256     # 임베딩 벡터의 길이 (토큰 하나를 숫자 256개로 표현)

token_embedding_layer = torch.nn.Embedding(vocab_size, output_dim)


#####################2. 데이터 로더에서 배치 하나 꺼내기
max_length = 4
dataloader = create_dataloader_v1(
    raw_text, batch_size=8, max_length=max_length,
    stride=max_length, shuffle=False
)

print("dataloader :: " + str(dataloader));

data_iter = iter(dataloader)
inputs, targets = next(data_iter)

print("토큰 ID:\n", inputs)
print("\n입력 크기:\n", inputs.shape)
# 토큰 ID:
#  tensor([[   40,   367,  2885,  1464],
#         [ 1807,  3619,   402,   271],
#         [10899,  2138,   257,  7026],
#         [15632,   438,  2016,   257],
#         [  922,  5891,  1576,   438],
#         [  568,   340,   373,   645],
#         [ 1049,  5975,   284,   502],
#         [  284,  3285,   326,    11]])
#
# 입력 크기:
#  torch.Size([8, 4])      ← 샘플 8개 × 토큰 4개


#####################3. 토큰 ID를 토큰 임베딩으로 바꾸기
# 토큰 ID 칸 하나하나가 숫자 256개짜리 벡터로 바뀐다. [8, 4] → [8, 4, 256]
token_embeddings = token_embedding_layer(inputs)
print(token_embeddings.shape)
# torch.Size([8, 4, 256])

# 임베딩 벡터의 값을 확인합니다. (난수라서 값은 책과 다를 수 있다. 모양만 비교)
print(token_embeddings)


#####################4. 위치 임베딩 층 만들기
# GPT-2는 "절대 위치 임베딩"을 쓴다: 0번째 자리, 1번째 자리 ... 마다 벡터를 하나씩 둔다.
# 만드는 방법은 토큰 임베딩과 똑같고, 행의 개수만 어휘 사전 크기 대신 문맥 길이(자리 수)다.
context_length = max_length   # 자리 수: 0, 1, 2, 3
pos_embedding_layer = torch.nn.Embedding(context_length, output_dim)

# 임베딩 층의 가중치를 확인합니다. 모양: [4, 256]
print(pos_embedding_layer.weight)


#####################5. 위치 임베딩 꺼내기
# torch.arange(4) → tensor([0, 1, 2, 3]): 자리 번호 0~3을 만든다.
# 자리 번호 0~3번째 행을 꺼내므로 결과 모양은 [4, 256]
pos_embeddings = pos_embedding_layer(torch.arange(max_length))
print(pos_embeddings.shape)
# torch.Size([4, 256])

# 위치 임베딩 값을 확인합니다.
print(pos_embeddings)


#####################6. 입력 임베딩 = 토큰 임베딩 + 위치 임베딩
# [8, 4, 256] + [4, 256] → [8, 4, 256]
# 모양이 다르지만 PyTorch가 [4, 256]을 샘플 8개 각각에 똑같이 더해 준다. (브로드캐스팅)
# 그래서 같은 토큰이라도 자리가 다르면 다른 벡터가 된다.
input_embeddings = token_embeddings + pos_embeddings
print(input_embeddings.shape)
# torch.Size([8, 4, 256])

# 입력 임베딩 값을 확인합니다.
print(input_embeddings)

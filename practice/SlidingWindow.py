#section 2.6 슬라이딩 윈도로 데이터 샘플링하기
# LLM은 "다음 단어 예측"으로 훈련하므로, 입력(x)과 한 토큰 오른쪽으로 민 타깃(y) 쌍을 만든다.
import os
import urllib.request

import tiktoken
import torch
from torch.utils.data import Dataset, DataLoader

# 소설 데이터
url = ("https://raw.githubusercontent.com/rasbt/"
        "LLMs-from-scratch/main/ch02/01_main-chapter-code/"
        "the-verdict.txt")
urllib.request.urlretrieve(url, "the-verdict.txt")

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

tokenizer = tiktoken.get_encoding("gpt2")


#1. 전체 텍스트를 BPE로 토큰화
enc_text = tokenizer.encode(raw_text)
print(len(enc_text))
# 5145

enc_sample = enc_text[50:]   # 앞부분을 건너뛰고 50번째 토큰부터 사용


#2. 문맥 크기는 입력에 얼마나 많은 토큰을 포함 할지 결정
context_size = 4

x = enc_sample[:context_size]
y = enc_sample[1:context_size+1]

print(f"x: {x}")
print(f"y:      {y}")
# x: [290, 4920, 2241, 287]
# y:      [4920, 2241, 287, 257]


#####################3. 한 번에 하나씩 예측하는 과정 보기
# 앞의 토큰들(context)을 보고 다음 토큰(desired)을 맞히는 문제가 context_size개 들어 있다.
for i in range(1, context_size+1):
    context = enc_sample[:i]
    desired = enc_sample[i]

    print(context, "---->", desired)
# [290] ----> 4920
# [290, 4920] ----> 2241
# [290, 4920, 2241] ----> 287
# [290, 4920, 2241, 287] ----> 257

# 같은 내용을 텍스트로 확인
for i in range(1, context_size+1):
    context = enc_sample[:i]
    desired = enc_sample[i]

    print(tokenizer.decode(context), "---->", tokenizer.decode([desired]))
#  and ---->  established
#  and established ---->  himself
#  and established himself ---->  in
#  and established himself in ---->  a


#####################4. 데이터셋 클래스 GPTDatasetV1
class GPTDatasetV1(Dataset):
    def __init__(self, txt, tokenizer, max_length, stride):
        self.input_ids = []
        self.target_ids = []

        # 전체 텍스트를 토큰화합니다.
        token_ids = tokenizer.encode(txt, allowed_special={"<|endoftext|>"})
        assert len(token_ids) > max_length, "토큰화된 입력의 개수는 적어도 max_length+1과 같아야 합니다."

        # 슬라이딩 윈도를 사용해 책을 max_length 길이의 중첩된 시퀀스로 나눕니다.
        # i는 stride만큼씩 이동하는 윈도의 시작 위치
        for i in range(0, len(token_ids) - max_length, stride):
            input_chunk = token_ids[i:i + max_length]
            target_chunk = token_ids[i + 1: i + max_length + 1]
            self.input_ids.append(torch.tensor(input_chunk))
            self.target_ids.append(torch.tensor(target_chunk))

    def __len__(self):            # 샘플 개수 (DataLoader가 호출)
        return len(self.input_ids)

    def __getitem__(self, idx):   # idx번째 (입력, 타깃) 쌍 (DataLoader가 호출)
        return self.input_ids[idx], self.target_ids[idx]


#####################5. 데이터 로더 만드는 함수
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
        batch_size=batch_size,     # 한 번에 묶어서 꺼낼 샘플 수
        shuffle=shuffle,           # 샘플 순서를 섞을지
        drop_last=drop_last,       # 마지막 배치가 batch_size보다 작으면 버릴지
        num_workers=num_workers    # 데이터를 준비할 CPU 프로세스 수
    )

    return dataloader


#####################6. 테스트: batch_size=1, max_length=4, stride=1
dataloader = create_dataloader_v1(
    raw_text, batch_size=1, max_length=4, stride=1, shuffle=False
)

data_iter = iter(dataloader)
first_batch = next(data_iter)
print(first_batch)
# [tensor([[  40,  367, 2885, 1464]]), tensor([[ 367, 2885, 1464, 1807]])]

second_batch = next(data_iter)
print(second_batch)
# [tensor([[ 367, 2885, 1464, 1807]]), tensor([[2885, 1464, 1807, 3619]])]
# stride=1이라 두 번째 배치는 한 칸만 밀려서 시작한다.


#####################7. 테스트: batch_size=8, max_length=4, stride=4
# stride를 max_length와 같게 하면 샘플끼리 겹치지 않는다. (겹치면 과대적합 위험)
dataloader = create_dataloader_v1(raw_text, batch_size=8, max_length=4, stride=4, shuffle=False)

data_iter = iter(dataloader)
inputs, targets = next(data_iter)
print("입력:\n", inputs)
print("\n타깃:\n", targets)
# 입력:
#  tensor([[   40,   367,  2885,  1464],
#         [ 1807,  3619,   402,   271],
#         [10899,  2138,   257,  7026],
#         [15632,   438,  2016,   257],
#         [  922,  5891,  1576,   438],
#         [  568,   340,   373,   645],
#         [ 1049,  5975,   284,   502],
#         [  284,  3285,   326,    11]])
#
# 타깃:
#  tensor([[  367,  2885,  1464,  1807],
#         [ 3619,   402,   271, 10899],
#         [ 2138,   257,  7026, 15632],
#         [  438,  2016,   257,   922],
#         [ 5891,  1576,   438,   568],
#         [  340,   373,   645,  1049],
#         [ 5975,   284,   502,   284],
#         [ 3285,   326,    11,   287]])

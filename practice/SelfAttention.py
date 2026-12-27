#section 3.4 훈련 가능한 가중치를 가진 셀프 어텐션 구현하기
# 3.3절과 흐름은 같다: 점수 → 비율 → 섞기
# 달라지는 점 3가지
#   1. 입력을 그대로 쓰지 않고, 학습되는 가중치 행렬 3개(W_query, W_key, W_value)로
#      쿼리(찾는 것), 키(나는 이런 정보), 밸류(실제로 넘겨줄 내용) 벡터로 바꾼다.
#   2. 점수 = 쿼리 · 키  (3.3절은 입력 · 입력)
#   3. 소프트맥스 전에 점수를 √(키 차원)으로 나눈다. (스케일드 점곱 어텐션)
#   그리고 마지막에 섞는 대상은 입력이 아니라 밸류 벡터다.
import torch
import torch.nn as nn


#####################0. 입력: 3.3절과 같은 단어 6개 (3차원)
inputs = torch.tensor(
  [[0.43, 0.15, 0.89], # Your     (x^1)
   [0.55, 0.87, 0.66], # journey  (x^2)
   [0.57, 0.85, 0.64], # starts   (x^3)
   [0.22, 0.58, 0.33], # with     (x^4)
   [0.77, 0.25, 0.10], # one      (x^5)
   [0.05, 0.80, 0.55]] # step     (x^6)
)


######################################## 3.4.1 단계별로 어텐션 가중치 계산하기 (journey 하나만)

#####################단계 1. 쿼리, 키, 밸류 벡터 만들기
x_2 = inputs[1] # 두 번째 입력 원소
d_in = inputs.shape[1] # 입력 임베딩 크기, d=3
d_out = 2 # 출력 임베딩 크기, d=2  (설명하기 쉽게 입력과 다르게 함. GPT는 보통 같다)

# 가중치 행렬 3개를 [3, 2] 크기의 난수로 만든다. 이 행렬들이 훈련으로 학습되는 부분이다.
# requires_grad=False는 출력을 간단히 하려는 것. 실제 훈련할 때는 True로 해야 값이 바뀐다.
torch.manual_seed(123)

W_query = torch.nn.Parameter(torch.rand(d_in, d_out), requires_grad=False)
W_key   = torch.nn.Parameter(torch.rand(d_in, d_out), requires_grad=False)
W_value = torch.nn.Parameter(torch.rand(d_in, d_out), requires_grad=False)

# journey의 쿼리, 키, 밸류  [3] @ [3, 2] = [2]
query_2 = x_2 @ W_query # 두 번째 입력 원소에 대한 값을 계산하므로 _2로 씁니다.
key_2 = x_2 @ W_key
value_2 = x_2 @ W_value

print(query_2)
# tensor([0.4306, 1.4551])

# 모든 단어의 키, 밸류  [6, 3] @ [3, 2] = [6, 2]
keys = inputs @ W_key
values = inputs @ W_value

print("keys.shape:", keys.shape)
print("values.shape:", values.shape)
# keys.shape: torch.Size([6, 2])
# values.shape: torch.Size([6, 2])


#####################단계 2. 어텐션 점수 = 쿼리 · 키
# journey의 쿼리와 journey 자신의 키
keys_2 = keys[1] # 파이썬 인덱스는 0부터 시작합니다.
attn_score_22 = query_2.dot(keys_2)
print(attn_score_22)
# tensor(1.8524)

# journey의 쿼리와 모든 단어의 키  [2] @ [2, 6] = [6]
attn_scores_2 = query_2 @ keys.T # 주어진 쿼리에 대한 모든 어텐션 점수
print(attn_scores_2)
# tensor([1.2705, 1.8524, 1.8111, 1.0795, 0.5577, 1.5440])


#####################단계 3. 어텐션 가중치 = softmax(점수 / √d_k)
# d_k = 키 벡터의 길이(2). √2 ≈ 1.414로 나눠서 점수가 너무 커지지 않게 한다.
# (차원이 클수록 점곱 값이 커져서 소프트맥스가 한쪽으로 쏠리고, 학습이 잘 안 되기 때문)
d_k = keys.shape[1]
attn_weights_2 = torch.softmax(attn_scores_2 / d_k**0.5, dim=-1)
print(attn_weights_2)
# tensor([0.1500, 0.2264, 0.2199, 0.1311, 0.0906, 0.1820])


#####################단계 4. 문맥 벡터 = 가중치로 밸류를 섞기
# [6] @ [6, 2] = [2]
context_vec_2 = attn_weights_2 @ values
print(context_vec_2)
# tensor([0.3061, 0.8210])


######################################## 3.4.2 셀프 어텐션 파이썬 클래스 구현하기
# 위 4단계를 모든 단어에 대해 한 번에 하는 클래스. nn.Module을 상속하면 PyTorch 모델 부품이 된다.

#####################SelfAttention_v1: nn.Parameter로 가중치 직접 만들기
class SelfAttention_v1(nn.Module):

    def __init__(self, d_in, d_out):
        super().__init__()
        self.W_query = nn.Parameter(torch.rand(d_in, d_out))
        self.W_key   = nn.Parameter(torch.rand(d_in, d_out))
        self.W_value = nn.Parameter(torch.rand(d_in, d_out))

    def forward(self, x):   # sa_v1(inputs)처럼 호출하면 실행되는 메서드
        keys = x @ self.W_key
        queries = x @ self.W_query
        values = x @ self.W_value

        attn_scores = queries @ keys.T # omega
        attn_weights = torch.softmax(
            attn_scores / keys.shape[-1]**0.5, dim=-1
        )

        context_vec = attn_weights @ values
        return context_vec

torch.manual_seed(123)
sa_v1 = SelfAttention_v1(d_in, d_out)
print(sa_v1(inputs))
# tensor([[0.2996, 0.8053],
#         [0.3061, 0.8210],   ← 3.4.1의 context_vec_2와 같다
#         [0.3058, 0.8203],
#         [0.2948, 0.7939],
#         [0.2927, 0.7891],
#         [0.2990, 0.8040]], grad_fn=<MmBackward0>)


#####################SelfAttention_v2: nn.Linear로 가중치 만들기 (실제로 쓰는 방식)
# nn.Linear(bias=False)는 "x @ 가중치 행렬"과 같은 계산을 한다.
# 장점: 훈련이 안정적으로 되도록 가중치 초깃값을 알맞게 정해 준다.
class SelfAttention_v2(nn.Module):

    def __init__(self, d_in, d_out, qkv_bias=False):
        super().__init__()
        self.W_query = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.W_key   = nn.Linear(d_in, d_out, bias=qkv_bias)
        self.W_value = nn.Linear(d_in, d_out, bias=qkv_bias)

    def forward(self, x):
        keys = self.W_key(x)
        queries = self.W_query(x)
        values = self.W_value(x)

        attn_scores = queries @ keys.T
        attn_weights = torch.softmax(attn_scores / keys.shape[-1]**0.5, dim=-1)

        context_vec = attn_weights @ values
        return context_vec

torch.manual_seed(789)
sa_v2 = SelfAttention_v2(d_in, d_out)
print(sa_v2(inputs))
# tensor([[-0.0739,  0.0713],
#         [-0.0748,  0.0703],
#         [-0.0749,  0.0702],
#         [-0.0760,  0.0685],
#         [-0.0763,  0.0679],
#         [-0.0754,  0.0693]], grad_fn=<MmBackward0>)
# 가중치 초깃값이 달라서 v1과 출력이 다르다. (계산 방식은 같음)

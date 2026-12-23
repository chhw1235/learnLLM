#section 2.7 토큰 임베딩 만들기
# 토큰 ID는 단순한 번호라서 단어 사이의 관계(의미)를 담지 못한다.
# 그래서 토큰 ID 하나를 여러 개의 실수로 된 벡터(임베딩)로 바꾼다.
# 이 벡터의 값은 처음에는 무작위 5장에서 의미를 학습해 의미를 담도록 조정된다.
# 역전파(backpropagation)는 모델이 틀렸을 때, 어떤 숫자를 얼마나 고쳐야 하는지 거꾸로 계산하는 방법
import torch


#1. 예시 입력: 토큰 ID 4개
# 실제 GPT-2 대신 아주 작은 예시로 원리를 확인한다.
input_ids = torch.tensor([2, 3, 5, 1])
print("Input IDs: " + str(input_ids))


vocab_size = 6     # 어휘 사전 크기 (토큰 ID가 0~5까지 있다고 가정, 실제 GPT-2는 50257)
output_dim = 3     # 임베딩 벡터의 길이 (실제 GPT-2 small은 768)


#2. 임베딩 층 만들기
# 실행할 때마다 같은 난수가 나오도록 고정한다. (책의 출력값과 비교하기 위해)
torch.manual_seed(123)

# vocab_size행 × output_dim열 크기의 가중치 행렬을 무작위 값으로 만든다.
# 행 하나가 토큰 ID 하나의 임베딩 벡터다.
embedding_layer = torch.nn.Embedding(vocab_size, output_dim)

print("Embedding Weights:\n" + str(embedding_layer.weight))
# Parameter containing:
# tensor([[ 0.3374, -0.1778, -0.1690],
#         [ 0.9178,  1.5810,  1.3010],
#         [ 1.2753, -0.2010, -0.1606],
#         [-0.4015,  0.9666, -1.1481],
#         [-1.1589,  0.3255, -0.6315],
#         [-2.8400, -0.7849, -1.4096]], requires_grad=True)
# requires_grad=True: 학습할 때 이 값들이 바뀐다는 뜻


#3. 토큰 ID 하나를 임베딩 벡터로 바꾸기
# 토큰 ID 3 → 가중치 행렬의 3번 행(0부터 셈)을 꺼낸다.
print(embedding_layer(torch.tensor([3])))
# tensor([[-0.4015,  0.9666, -1.1481]], grad_fn=<EmbeddingBackward0>)


#4. 토큰 ID 여러 개를 한 번에 바꾸기
# [2, 3, 5, 1] → 2번, 3번, 5번, 1번 행을 차례로 꺼낸다. 결과 모양: [4, 3]
print(embedding_layer(input_ids))
# tensor([[ 1.2753, -0.2010, -0.1606],
#         [-0.4015,  0.9666, -1.1481],
#         [-2.8400, -0.7849, -1.4096],
#         [ 0.9178,  1.5810,  1.3010]], grad_fn=<EmbeddingBackward0>)

# 절별 동영상 강의 링크

『밑바닥부터 만들면서 배우는 LLM』의 절마다 볼 수 있는 무료 유튜브 영상을 정리했습니다.

- **한국어 해설**: 한국어판 [해설 영상 재생목록](https://www.youtube.com/playlist?list=PLJN246lAkhQhgakhcxz-5GwG_NYuJgSv1). 절의 개념을 설명합니다.
- **원작자 라이브코딩**: 원서 저자 Sebastian Raschka가 직접 올린 [라이브코딩 재생목록](https://www.youtube.com/playlist?list=PLQRyiBCWmqp5twpd8Izmaxu5XRkxd5yC-)(영어). 코드를 직접 작성하며 설명합니다.
- 두 재생목록의 영상 목록은 2026-12-27에 확인했습니다. 영상이 없는 절은 `-`로 표시했습니다.
- 절 제목은 한국어 해설 영상의 제목을 따랐습니다. 한국어 영상이 없는 절(5.4~5.5, 6.2~6.4, 6.6~6.8, 7.2~7.8)은 원작자 영상 제목을 옮긴 것이라 책의 제목과 조금 다를 수 있습니다.
- 유료 강의는 [urlNote.txt](urlNote.txt)의 인프런 링크를 참고합니다.

## 0~1장: 소개

| 절 | 한국어 해설 | 원작자(Sebastian Raschka) 라이브코딩 |
| --- | --- | --- |
| 책 소개 | [0. 책소개](https://www.youtube.com/watch?v=R80Gfde4cpg) (11:09) | - |
| 왜 이 책을 공부해야 하나 | [1.0 왜 이 책을 공부해야 하나요](https://www.youtube.com/watch?v=dy9l1aT5e68) (10:16) | - |
| 개발 환경 | - | [Python Environment Setup](https://www.youtube.com/watch?v=2U3JLwKdbmQ) (21:10) |
| 1.1 LLM이란 무엇인가 | [1.1 LLM이란 무엇인가요?](https://www.youtube.com/watch?v=WGNsHC1l-B4) (15:46) | - |
| 1.2 LLM 애플리케이션 | [1.2 LLM 애플리케이션](https://www.youtube.com/watch?v=1JxPypCW4-k) (7:23) | - |
| 1.3 LLM의 구축 단계 | [1.3 LLM의 구축 단계](https://www.youtube.com/watch?v=HxDzGPUzcaU) (8:44) | - |
| 1.4 트랜스포머 구조 소개 | [1.4 트랜스포머 구조 소개](https://www.youtube.com/watch?v=JZUm4IAVnK4) (12:54) | - |
| 1.5 대규모 데이터셋 활용하기 | [1.5 대규모 데이터셋 활용하기](https://www.youtube.com/watch?v=IQcwyYMZiCw) (4:38) | - |
| 1.6 GPT 구조 자세히 살펴보기 | [1.6 GPT 구조 자세히 살펴보기](https://www.youtube.com/watch?v=oyUKLkfKKAw) (7:09) | - |
| 1.7 대규모 언어 모델 만들기 | [1.7 대규모 언어 모델 만들기](https://www.youtube.com/watch?v=ruGjCo6MUjY) (2:55) | - |

## 2장: 텍스트 데이터 다루기

| 절 | 실습 파일 | 한국어 해설 | 원작자(Sebastian Raschka) 라이브코딩 |
| --- | --- | --- | --- |
| 2.1 단어 임베딩 이해하기 | - | [2.1](https://www.youtube.com/watch?v=91NxIfuo4is) (8:37) | - |
| 2.2 텍스트 토큰화하기 | [SimpleTokenizerV1.py](practice/SimpleTokenizerV1.py) | [2.2](https://www.youtube.com/watch?v=jC4-UVLsWBE) (2:33) | [Tokenizing Text](https://www.youtube.com/watch?v=Iu5wqyddPco) (14:10) |
| 2.3 토큰을 토큰 ID로 변환하기 | [SimpleTokenizerV1.py](practice/SimpleTokenizerV1.py) | [2.3](https://www.youtube.com/watch?v=0m63Tv8RzlY) (7:34) | [Convert Tokens into Token IDs](https://www.youtube.com/watch?v=5uEwiN_9hJk) (9:59) |
| 2.4 특수 문맥 토큰 추가하기 | [SimpleTokenizerV2.py](practice/SimpleTokenizerV2.py) | [2.4](https://www.youtube.com/watch?v=j4AnyuJ0fH4) (7:06) | [Adding Special Context Tokens](https://www.youtube.com/watch?v=jA7kx6cTKVE) (6:36) |
| 2.5 바이트 페어 인코딩 | [BytePairEncoding.py](practice/BytePairEncoding.py) | [2.5](https://www.youtube.com/watch?v=0ptaKXD9cs4) (5:32) | [Byte Pair Encoding (BPE)](https://www.youtube.com/watch?v=ePfY7P0iNik) (13:40) |
| 2.6 슬라이딩 윈도로 데이터 샘플링하기 | [SlidingWindow.py](practice/SlidingWindow.py) | [2.6](https://www.youtube.com/watch?v=YykdiZbQC4g) (8:18) | [Data Sampling with a Sliding Window](https://www.youtube.com/watch?v=KA02GeM0pv4) (23:16) |
| 2.7 토큰 임베딩 만들기 | [TokenEmbedding.py](practice/TokenEmbedding.py) | [2.7](https://www.youtube.com/watch?v=vod8Ldyw7-Y) (9:22) | [Creating Token Embeddings](https://www.youtube.com/watch?v=x2tYF_DHpgc) (8:37) |
| 2.8 단어 위치 인코딩하기 | [PositionalEncoding.py](practice/PositionalEncoding.py) | [2.8](https://www.youtube.com/watch?v=xKEeFY3u_zg) (15:37) | [Encoding Word Positions](https://www.youtube.com/watch?v=EOU366BvhuA) (12:23) |

## 3장: 어텐션 메커니즘 구현하기

| 절 | 실습 파일 | 한국어 해설 | 원작자(Sebastian Raschka) 라이브코딩 |
| --- | --- | --- | --- |
| 3.1 긴 시퀀스 모델링의 문제점 | - | [3.1](https://www.youtube.com/watch?v=mEkIB7aFftw) (8:01) | - |
| 3.2 어텐션 메커니즘으로 데이터 의존성 포착하기 | - | [3.2](https://www.youtube.com/watch?v=wKfEGu7X2g4) (8:17) | - |
| 3.3 셀프 어텐션으로 입력의 서로 다른 부분에 주의 기울이기 | [SimpleSelfAttention.py](practice/SimpleSelfAttention.py) | [3.3](https://www.youtube.com/watch?v=96kfzL2tWxE) (9:29) | 3.3.1 [A Simple Self-Attention Mechanism](https://www.youtube.com/watch?v=2rluVS_ap9M) (41:10)<br>3.3.2 [Computing Attention Weights](https://www.youtube.com/watch?v=Dj1fjQNQl2g) (11:43) ※ |
| 3.4 훈련 가능한 가중치를 가진 셀프 어텐션 구현하기 | [SelfAttention.py](practice/SelfAttention.py) | [3.4](https://www.youtube.com/watch?v=SNZ94VseLN8) (5:40) | 3.4.1 [Step-by-Step Guide to Computing Attention Weights](https://www.youtube.com/watch?v=2-PYMkJ0OxY) (20:00)<br>3.4.2 [Implementing a Compact Self-Attention Class](https://www.youtube.com/watch?v=NcaoYngcF9E) (8:32) |
| 3.5 코잘 어텐션으로 미래의 단어를 감추기 | - | [3.5](https://www.youtube.com/watch?v=P4W9bymlYQI) (6:36) | 3.5.1 [Applying a Causal Attention Mask](https://www.youtube.com/watch?v=-dk_Ewo1FGo) (11:37)<br>3.5.2 [Masking Additional Attention Weights with Dropout](https://www.youtube.com/watch?v=DixrLzbWVtM) (5:38)<br>3.5.3 [Implementing a Compact Causal Self-Attention Class](https://www.youtube.com/watch?v=v0rGOGe9N_I) (8:53) |
| 3.6 싱글 헤드 어텐션을 멀티 헤드 어텐션으로 확장하기 | - | [3.6](https://www.youtube.com/watch?v=YN7tAB_Upvw) (7:45) | 3.6.1 [Stacking Multiple Single-Head Attention Layers](https://www.youtube.com/watch?v=hzL0qlZq4Us) (12:05)<br>3.6.2 [Multi-Head Attention with Weight Splits](https://www.youtube.com/watch?v=zJyrNEpap90) (16:47) |

※ 영상 제목에 절 번호가 없습니다. 재생목록에서 3.3.1과 3.4.1 사이에 있어서 3.3.2로 분류했습니다.

## 4장: 밑바닥부터 GPT 모델 구현하기

| 절 | 실습 파일 | 한국어 해설 | 원작자(Sebastian Raschka) 라이브코딩 |
| --- | --- | --- | --- |
| 4.1 LLM 구조 구현하기 | - | [4.1](https://www.youtube.com/watch?v=8i01ZyAhsd0) (7:40) | [Coding an LLM Architecture](https://www.youtube.com/watch?v=8K1yCsO1CsU) (14:00) |
| 4.2 층 정규화로 활성화 정규화하기 | - | [4.2](https://www.youtube.com/watch?v=e5sJ0nfjUBM) (10:34) | [Layer Normalization in Transformers](https://www.youtube.com/watch?v=QKirqpM3bfk) (22:14) |
| 4.3 GELU 활성화 함수를 사용하는 피드 포워드 네트워크 구현하기 | - | [4.3](https://www.youtube.com/watch?v=3XqaAtDH4Os) (7:29) | [Implementing a feed forward network with GELU](https://www.youtube.com/watch?v=IMWbSrTfrC0) (16:19) |
| 4.4 숏컷 연결 추가하기 | - | [4.4](https://www.youtube.com/watch?v=9atF75W2J_M) (6:14) | [Adding Shortcut Connections](https://www.youtube.com/watch?v=PniIF7GdWps) (10:52) |
| 4.5 어텐션과 선형 층을 트랜스포머 블록에 연결하기 | - | [4.5](https://www.youtube.com/watch?v=Uo0huQLqm6U) (3:35) | [Connecting Attention & Linear Layers](https://www.youtube.com/watch?v=zCPoalAsudQ) (12:14) |
| 4.6 GPT 모델 만들기 | - | [4.6](https://www.youtube.com/watch?v=xAnHCALPMI8) (9:43) | [Coding the GPT Model](https://www.youtube.com/watch?v=EegLikdHKDE) (12:45) |
| 4.7 텍스트 생성하기 | - | [4.7](https://www.youtube.com/watch?v=zAsaYeiDn8k) (8:49) | [Generating Text with a GPT Model](https://www.youtube.com/watch?v=JUbbwU5lW98) (17:47) |

## 5장: 레이블이 없는 데이터를 활용한 사전 훈련

| 절 | 실습 파일 | 한국어 해설 | 원작자(Sebastian Raschka) 라이브코딩 |
| --- | --- | --- | --- |
| 5.1 텍스트 생성 모델 평가하기 | - | [5.1](https://www.youtube.com/watch?v=LSVpOxR_y6I) (16:03) | 5.1.1 [Using GPT to Generate Text](https://www.youtube.com/watch?v=qfKfX0CZyw0) (17:32)<br>5.1.2 [Calculating Text Generation Loss](https://www.youtube.com/watch?v=8WrV0I7sfpk) (27:14)<br>5.1.3 [Training & Validation Loss](https://www.youtube.com/watch?v=A2N6djHKzfI) (24:52) |
| 5.2 LLM 훈련하기 | - | [5.2](https://www.youtube.com/watch?v=2SVFzK10Zo4) (6:13) | [Training a Large Language Model](https://www.youtube.com/watch?v=117SQ2vf6dg) (27:04) |
| 5.3 무작위성을 제어하기 위한 디코딩 전략 | - | [5.3](https://www.youtube.com/watch?v=6xpkLoyLlGM) (10:41) | 5.3.1 [Temperature Scaling](https://www.youtube.com/watch?v=ORUM7DP3fEQ) (13:43)<br>5.3.2 [Top-k Sampling](https://www.youtube.com/watch?v=aW6bk8oAh9g) (8:20)<br>5.3.3 [Modifying the Text Generation Function](https://www.youtube.com/watch?v=GhpKXv6LNXg) (10:51) |
| 5.4 모델 가중치 저장하고 로드하기 | - | - | [Loading and Saving Model Weights](https://www.youtube.com/watch?v=i7QmQl2FK-g) (4:24) |
| 5.5 OpenAI의 사전 훈련된 가중치 로드하기 | - | - | [Loading Pretrained Weights from OpenAI](https://www.youtube.com/watch?v=glpWXw9dHWY) (20:04) |

## 6장: 분류를 위해 미세 튜닝하기

| 절 | 실습 파일 | 한국어 해설 | 원작자(Sebastian Raschka) 라이브코딩 |
| --- | --- | --- | --- |
| 6.1 여러 가지 미세 튜닝 방법 | - | [6.1](https://www.youtube.com/watch?v=vcEs6x1g0E4) (7:11) | - |
| 6.2 데이터셋 준비 | - | - | [Preparing the Dataset](https://www.youtube.com/watch?v=t_0XAf_SZmo) (26:58) |
| 6.3 데이터 로더 만들기 | - | - | [Creating Data Loaders](https://www.youtube.com/watch?v=m4qiVQHp9Do) (16:08) |
| 6.4 사전 훈련된 가중치로 모델 초기화하기 | - | - | [Initializing a Model with Pretrained Weights](https://www.youtube.com/watch?v=wq9VdwBHl0w) (10:11) |
| 6.5 분류 헤드 추가하기 | - | [6.5](https://www.youtube.com/watch?v=0LNt4O448js) (9:23) | [Adding a Classification Head](https://www.youtube.com/watch?v=PTzHj5UmP9Y) (15:38) |
| 6.6 분류 손실과 정확도 계산하기 | - | - | [Calculating Classification Loss and Accuracy](https://www.youtube.com/watch?v=4Gjrtw2vQgU) (22:32) |
| 6.7 지도 학습 데이터로 모델 미세 튜닝하기 | - | - | [Fine-Tuning the Model on Supervised Data](https://www.youtube.com/watch?v=DfCbtGgY3cs) (33:36) |
| 6.8 LLM을 스팸 분류기로 사용하기 | - | - | [Using the LLM as a Spam Classifier](https://www.youtube.com/watch?v=7Okki_IhSSw) (11:07) |

## 7장: 지시를 따르도록 미세 튜닝하기

| 절 | 실습 파일 | 한국어 해설 | 원작자(Sebastian Raschka) 라이브코딩 |
| --- | --- | --- | --- |
| 7.1 지시 미세 튜닝 소개 | - | [7.1](https://www.youtube.com/watch?v=MbP29CN11KQ) (7:33) | - |
| 7.2 지시 미세 튜닝을 위한 데이터셋 준비하기 | - | - | [Preparing a Dataset for Instruction Fine-Tuning](https://www.youtube.com/watch?v=epsaFNREHos) (15:48) |
| 7.3 훈련 배치 만들기 | - | - | [Organizing Data into Training Batches](https://www.youtube.com/watch?v=tDQ7Gbh9_3w) (23:45) |
| 7.4 지시 데이터셋을 위한 데이터 로더 만들기 | - | - | [Creating Data Loaders for an Instruction Dataset](https://www.youtube.com/watch?v=nTp9AP2xra4) (7:31) |
| 7.5 사전 훈련된 LLM 로드하기 | - | - | [Loading a Pretrained LLM](https://www.youtube.com/watch?v=xLexMENUMWc) (7:48) |
| 7.6 지시 데이터에서 LLM 미세 튜닝하기 | - | - | [Fine-Tuning the LLM on Instruction Data](https://www.youtube.com/watch?v=9RP6uDGAzuQ) (20:02) |
| 7.7 응답을 추출하여 저장하기 | - | - | [Extracting and Saving Responses](https://www.youtube.com/watch?v=W7yaec7jCPY) (9:40) |
| 7.8 미세 튜닝된 LLM 평가하기 | - | - | [Evaluating the Fine-Tuned LLM](https://www.youtube.com/watch?v=yjrk_lsx5Fo) (21:57) |

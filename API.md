# PyTorch API 찾아보기

2–7주차에서 정리한 항목을 기능별로 모았다. API 이름은 공식 문서로 연결된다. 주차는 교재의 API 표 수록 기준이다. 짧은 명칭에서 F는 torch.nn.functional, nn은 torch.nn, optim은 torch.optim을 뜻한다.

[일별 실습으로 돌아가기](STUDY.md)

## 생성·난수

| API | 용도 | 주차 |
|---|---|---|
| [`torch.Generator`](https://docs.pytorch.org/docs/stable/generated/torch.Generator.html) | 별도 난수 생성기로 섞기와 분할을 제어한다 | 6 |
| [`torch.arange`](https://docs.pytorch.org/docs/stable/generated/torch.arange.html) | 끝값을 제외한 등간격 수열을 만든다 | 2 |
| [`torch.cuda.manual_seed_all`](https://docs.pytorch.org/docs/stable/generated/torch.cuda.manual_seed_all.html) | 모든 CUDA 장치의 난수 시드를 설정한다 | 6 · 7 |
| [`torch.linspace`](https://docs.pytorch.org/docs/stable/generated/torch.linspace.html) | 양 끝을 포함해 원하는 개수의 등간격 점을 만든다 | 3 · 4 |
| [`torch.manual_seed`](https://docs.pytorch.org/docs/stable/generated/torch.manual_seed.html) | 난수 시드를 고정해 초기 조건을 맞춘다 | 2 · 3 · 4 · 5 · 6 · 7 |
| [`torch.ones`](https://docs.pytorch.org/docs/stable/generated/torch.ones.html) | 지정한 크기의 텐서를 1로 채운다 | 3 |
| [`torch.ones_like`](https://docs.pytorch.org/docs/stable/generated/torch.ones_like.html) | 입력의 모양과 장치에 맞춰 1로 채운다 | 2 · 4 |
| [`torch.randint`](https://docs.pytorch.org/docs/stable/generated/torch.randint.html) | 상한을 제외한 범위에서 정수 난수를 뽑는다 | 5 · 7 |
| [`torch.randn`](https://docs.pytorch.org/docs/stable/generated/torch.randn.html) | 표준정규분포에서 난수를 뽑는다 | 2 · 3 · 4 · 5 · 6 · 7 |
| [`torch.tensor`](https://docs.pytorch.org/docs/stable/generated/torch.tensor.html) | 입력 데이터를 복사해 새 텐서를 만든다 | 2 · 3 · 4 · 5 · 6 · 7 |
| [`torch.zeros`](https://docs.pytorch.org/docs/stable/generated/torch.zeros.html) | 원하는 크기의 영 텐서를 만든다 | 2 · 3 · 4 · 5 · 6 |
| [`torch.zeros_like`](https://docs.pytorch.org/docs/stable/generated/torch.zeros_like.html) | 입력과 같은 모양의 영 텐서를 만든다 | 5 |

## 형상·결합

| API | 용도 | 주차 |
|---|---|---|
| [`Tensor.flatten`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.flatten.html) | 연속된 여러 축을 한 축으로 합친다 | 3 · 4 · 7 |
| [`Tensor.numel`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.numel.html) | 텐서의 총 원소 수를 센다 | 5 |
| [`Tensor.repeat_interleave`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.repeat_interleave.html) | 원소나 행을 각각 지정한 횟수만큼 반복한다 | 4 · 5 |
| [`Tensor.reshape`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.reshape.html) | 원소 수를 유지하며 모양을 바꾼다 | 2 |
| [`Tensor.reshape_as`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.reshape_as.html) | 다른 텐서와 같은 모양으로 바꾼다 | 3 · 4 |
| [`Tensor.size`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.size.html) | 전체 모양 또는 특정 축의 길이를 구한다 | 5 · 6 |
| [`Tensor.squeeze`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.squeeze.html) | 크기가 1인 축을 제거한다 | 2 · 4 · 5 |
| [`Tensor.transpose`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.transpose.html) | 선택한 두 축을 맞바꾼다 | 2 |
| [`Tensor.unsqueeze`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.unsqueeze.html) | 지정한 위치에 길이 1인 축을 추가한다 | 2 · 5 |
| [`tensor.ndim`](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.ndim) | 축이 몇 개인지 읽는다 | 2 |
| [`tensor.shape`](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.shape) | 각 축의 길이를 읽는다 | 2 |
| [`torch.cat`](https://docs.pytorch.org/docs/stable/generated/torch.cat.html) | 기존 축을 따라 텐서를 이어 붙인다 | 3 · 7 |
| [`torch.flatten`](https://docs.pytorch.org/docs/stable/generated/torch.flatten.html) | 시작 축과 마지막 축 사이를 하나로 펼친다 | 5 |
| [`torch.meshgrid`](https://docs.pytorch.org/docs/stable/generated/torch.meshgrid.html) | 여러 좌표 벡터로 격자 좌표를 만든다 | 3 · 4 |
| [`torch.stack`](https://docs.pytorch.org/docs/stable/generated/torch.stack.html) | 새 축을 만들어 같은 모양의 텐서를 쌓는다 | 3 · 4 · 7 |

## 연산·통계

| API | 용도 | 주차 |
|---|---|---|
| [`Tensor.abs`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.abs.html) | 원소별 절댓값을 구한다 | 4 · 5 · 7 |
| [`Tensor.argmax`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.argmax.html) | 최댓값의 위치를 구해 예측 클래스를 고른다 | 5 |
| [`Tensor.clamp`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.clamp.html) | 원소를 지정한 상한과 하한 안으로 제한한다 | 3 · 5 |
| [`Tensor.item`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.item.html) | 원소 한 개를 파이썬 숫자로 꺼낸다 | 2 · 3 · 4 · 5 · 6 · 7 |
| [`Tensor.max`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.max.html) | 최댓값을 구하고 축을 지정하면 위치도 반환한다 | 5 |
| [`Tensor.mean`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.mean.html) | 전체 또는 지정한 축을 따라 평균을 구한다 | 3 · 4 · 5 · 6 · 7 |
| [`Tensor.norm`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.norm.html) | 벡터 크기를 구해 층별 기울기의 크기를 비교한다 | 5 · 7 |
| [`Tensor.sqrt`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.sqrt.html) | 원소별 제곱근을 구한다 | 7 |
| [`Tensor.square`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.square.html) | 원소별 제곱을 계산한다 | 7 |
| [`Tensor.std`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.std.html) | 반복 예측의 산포를 표준편차로 요약한다 | 7 |
| [`Tensor.sum`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.sum.html) | 전체 또는 지정한 축의 합을 계산한다 | 4 · 5 · 7 |
| [`torch.exp`](https://docs.pytorch.org/docs/stable/generated/torch.exp.html) | 원소별로 자연상수의 거듭제곱을 계산한다 | 3 · 5 |
| [`torch.log`](https://docs.pytorch.org/docs/stable/generated/torch.log.html) | 원소별 자연로그를 계산한다 | 3 · 4 · 5 |
| [`torch.matmul`](https://docs.pytorch.org/docs/stable/generated/torch.matmul.html) | 마지막 두 축을 기준으로 행렬곱을 계산한다 | 2 |

## 자료형·장치

| API | 용도 | 주차 |
|---|---|---|
| [`Tensor.bool`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.bool.html) | 0은 거짓, 0 이외의 값은 참으로 바꾼다 | 4 |
| [`Tensor.cpu`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.cpu.html) | 텐서를 CPU로 옮겨 반환한다 | 4 · 5 |
| [`Tensor.float`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.float.html) | 자료형을 float32로 변환한다 | 3 · 4 · 5 · 6 · 7 |
| [`Tensor.numpy`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.numpy.html) | CPU 텐서를 NumPy 배열로 변환한다 | 3 |
| [`Tensor.to`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.to.html) | 텐서의 장치 또는 자료형을 바꾸고 결과를 반환한다 | 2 · 5 · 6 · 7 |
| [`tensor.device`](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.device) | 텐서가 저장된 장치를 확인한다 | 2 |
| [`tensor.dtype`](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.dtype) | 원소의 자료형을 확인한다 | 2 |
| [`torch.cuda.get_device_name`](https://docs.pytorch.org/docs/stable/generated/torch.cuda.get_device_name.html) | 선택한 GPU의 이름을 조회한다 | 2 |
| [`torch.cuda.is_available`](https://docs.pytorch.org/docs/stable/generated/torch.cuda.is_available.html) | 현재 환경에서 CUDA를 사용할 수 있는지 확인한다 | 2 · 5 · 6 · 7 |
| [`torch.device`](https://docs.pytorch.org/docs/stable/tensor_attributes.html#torch.device) | 장치의 종류와 번호를 지정한다 | 2 · 5 · 6 · 7 |

## 자동미분

| API | 용도 | 주차 |
|---|---|---|
| [`Tensor.backward`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.backward.html) | 역전파로 리프 텐서의 .grad에 기울기를 누적한다 | 2 · 3 · 4 · 5 · 6 · 7 |
| [`Tensor.clone`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.clone.html) | 미분 경로를 유지하며 별도 저장 공간에 복사한다 | 4 · 5 |
| [`Tensor.detach`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.detach.html) | 저장 공간을 공유하며 미분 경로를 끊는다 | 2 · 3 · 4 · 6 · 7 |
| [`Tensor.requires_grad_`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.requires_grad_.html) | 텐서의 미분 추적 설정을 제자리에서 바꾼다 | 5 |
| [`Tensor.zero_`](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.zero_.html) | 기존 텐서의 값을 제자리에서 0으로 만든다 | 2 · 3 · 4 |
| [`tensor.grad`](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.grad) | 역전파로 쌓인 기울기를 읽는다 | 2 |
| [`tensor.grad_fn`](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.grad_fn) | 텐서를 만든 연산의 역전파 노드를 확인한다 | 2 |
| [`tensor.requires_grad`](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.requires_grad) | 해당 텐서에 미분 추적이 필요한지 확인한다 | 2 |
| [`torch.inference_mode`](https://docs.pytorch.org/docs/stable/generated/torch.autograd.grad_mode.inference_mode.html) | 추론에서 미분 기록과 추가 추적 비용을 줄인다 | 2 · 5 · 6 · 7 |
| [`torch.no_grad`](https://docs.pytorch.org/docs/stable/generated/torch.no_grad.html) | 블록 안의 역방향 미분 기록을 잠시 끈다 | 2 · 3 · 4 |

## 모델·상태

| API | 용도 | 주차 |
|---|---|---|
| [`Module.eval`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.eval) | Dropout과 BatchNorm 등을 평가 모드로 설정한다 | 5 · 6 · 7 |
| [`Module.load_state_dict`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.load_state_dict) | 저장한 가중치와 버퍼를 모델에 복원한다 | 6 · 7 |
| [`Module.modules`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.modules) | 모델 자신을 포함해 하위 모듈을 순회한다 | 5 · 6 · 7 |
| [`Module.named_modules`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.named_modules) | 이름으로 층을 식별하며 하위 모듈을 순회한다 | 5 · 7 |
| [`Module.named_parameters`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.named_parameters) | 이름과 파라미터를 쌍으로 순회한다 | 2 |
| [`Module.parameters`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.parameters) | 학습 파라미터를 순회하는 반복자를 반환한다 | 2 · 3 · 5 · 6 · 7 |
| [`Module.state_dict`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.state_dict) | 모델 파라미터와 영속 버퍼를 매핑으로 얻는다 | 6 · 7 |
| [`Module.to`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.to) | 모델의 파라미터와 버퍼를 지정한 장치로 옮긴다 | 2 · 5 · 7 |
| [`Module.train`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.train) | Dropout과 BatchNorm 등을 학습 모드로 설정한다 | 5 · 6 · 7 |
| [`nn.Module`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html) | 층과 파라미터를 등록하는 모델의 기본 클래스다 | 2 · 5 · 6 · 7 |
| [`nn.ModuleList`](https://docs.pytorch.org/docs/stable/generated/torch.nn.ModuleList.html) | 여러 층을 등록하고 실행 순서는 직접 정한다 | 7 |

## 층·활성화

| API | 용도 | 주차 |
|---|---|---|
| [`F.relu`](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.relu.html) | 함수 형태로 ReLU를 적용한다 | 7 |
| [`nn.BatchNorm1d`](https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm1d.html) | 학습 시 채널별로 배치 통계를 이용해 정규화한다 | 6 |
| [`nn.Dropout`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Dropout.html) | 학습 중 원소를 확률적으로 제거해 과적합을 줄인다 | 7 |
| [`nn.LayerNorm`](https://docs.pytorch.org/docs/stable/generated/torch.nn.LayerNorm.html) | 각 입력의 지정된 마지막 축들을 정규화한다 | 6 |
| [`nn.Linear`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Linear.html) | 입력의 마지막 축에 선형 변환과 편향을 적용한다 | 2 · 3 · 5 · 6 · 7 |
| [`nn.ReLU`](https://docs.pytorch.org/docs/stable/generated/torch.nn.ReLU.html) | ReLU 활성화를 층으로 사용한다 | 5 · 6 · 7 |
| [`nn.Sequential`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Sequential.html) | 등록한 순서대로 층의 출력을 다음 층에 전달한다 | 5 · 6 |
| [`nn.Sigmoid`](https://docs.pytorch.org/docs/stable/generated/torch.nn.Sigmoid.html) | 시그모이드 활성화를 층으로 사용한다 | 5 · 7 |
| [`torch.relu`](https://docs.pytorch.org/docs/stable/generated/torch.relu.html) | 음수는 0으로 바꾸고 양수는 유지한다 | 2 |
| [`torch.sigmoid`](https://docs.pytorch.org/docs/stable/generated/torch.sigmoid.html) | 점수를 0과 1 사이의 값으로 변환한다 | 3 · 4 · 5 · 6 · 7 |

## 손실

| API | 용도 | 주차 |
|---|---|---|
| [`F.binary_cross_entropy_with_logits`](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.binary_cross_entropy_with_logits.html) | 이진 분류 점수에서 안정적으로 BCE를 계산한다 | 3 · 4 · 5 · 7 |
| [`F.mse_loss`](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.mse_loss.html) | 함수 호출로 평균제곱오차를 계산한다 | 3 |
| [`nn.BCEWithLogitsLoss`](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html) | 로짓을 입력받는 이진 분류 손실 모듈을 만든다 | 3 · 6 |
| [`nn.CrossEntropyLoss`](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html) | 클래스별 로짓과 정답으로 교차엔트로피를 계산한다 | 3 · 5 · 7 |
| [`nn.MSELoss`](https://docs.pytorch.org/docs/stable/generated/torch.nn.MSELoss.html) | 회귀 예측과 정답의 제곱 오차를 집계한다 | 2 |

## 초기화·최적화

| API | 용도 | 주차 |
|---|---|---|
| [`Optimizer.step`](https://docs.pytorch.org/docs/stable/optim.html#torch.optim.Optimizer.step) | 현재 기울기와 최적화 규칙으로 한 번 갱신한다 | 2 · 3 · 5 · 6 · 7 |
| [`Optimizer.zero_grad`](https://docs.pytorch.org/docs/stable/generated/torch.optim.Optimizer.zero_grad.html) | 다음 역전파 전에 이전 기울기를 비운다 | 2 · 3 · 5 · 6 · 7 |
| [`nn.init.kaiming_normal_`](https://docs.pytorch.org/docs/stable/nn.init.html#torch.nn.init.kaiming_normal_) | ReLU 계열의 분산을 고려해 가중치를 초기화한다 | 5 · 6 · 7 |
| [`nn.init.normal_`](https://docs.pytorch.org/docs/stable/nn.init.html#torch.nn.init.normal_) | 평균과 표준편차를 지정해 정규분포로 초기화한다 | 6 |
| [`nn.init.xavier_normal_`](https://docs.pytorch.org/docs/stable/nn.init.html#torch.nn.init.xavier_normal_) | 입력·출력 연결 수를 반영해 정규분포로 초기화한다 | 5 · 6 · 7 |
| [`nn.init.zeros_`](https://docs.pytorch.org/docs/stable/nn.init.html#torch.nn.init.zeros_) | 파라미터를 제자리에서 0으로 초기화한다 | 5 · 6 |
| [`optim.Adagrad`](https://docs.pytorch.org/docs/stable/generated/torch.optim.Adagrad.html) | 기울기 제곱의 누적합으로 갱신 폭을 조절한다 | 6 |
| [`optim.Adam`](https://docs.pytorch.org/docs/stable/generated/torch.optim.Adam.html) | 기울기의 1차·2차 모멘트로 갱신 폭을 조절한다 | 5 · 6 · 7 |
| [`optim.AdamW`](https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html) | Adam 갱신과 가중치 감쇠를 분리한다 | 7 |
| [`optim.RMSprop`](https://docs.pytorch.org/docs/stable/generated/torch.optim.RMSprop.html) | 기울기 제곱의 이동평균으로 갱신 폭을 조절한다 | 6 |
| [`optim.SGD`](https://docs.pytorch.org/docs/stable/generated/torch.optim.SGD.html) | 기울기와 학습률로 파라미터를 갱신한다 | 2 · 3 · 6 |

## 데이터

| API | 용도 | 주차 |
|---|---|---|
| [`DataLoader`](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.DataLoader) | 데이터셋에서 미니배치를 순서대로 꺼낸다 | 5 · 6 |
| [`Subset`](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.Subset) | 지정한 인덱스로 원본 데이터의 부분집합을 만든다 | 5 |
| [`TensorDataset`](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.TensorDataset) | 첫 축이 같은 텐서를 묶어 샘플 단위로 읽는다 | 6 |
| [`random_split`](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.random_split) | 겹치지 않는 임의 부분집합으로 분할한다 | 5 |
| [`torchvision.datasets.FakeData`](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.FakeData.html) | 임의 이미지와 레이블로 데이터 흐름을 점검한다 | 5 |
| [`torchvision.datasets.MNIST`](https://docs.pytorch.org/vision/stable/generated/torchvision.datasets.MNIST.html) | 손글씨 숫자 이미지와 정답을 불러온다 | 5 |
| [`transforms.Compose`](https://docs.pytorch.org/vision/stable/generated/torchvision.transforms.Compose.html) | 전처리 단계를 지정한 순서대로 적용한다 | 5 |
| [`transforms.Normalize`](https://docs.pytorch.org/vision/stable/generated/torchvision.transforms.Normalize.html) | 채널마다 평균을 빼고 표준편차로 나눈다 | 5 |
| [`transforms.ToTensor`](https://docs.pytorch.org/vision/stable/generated/torchvision.transforms.ToTensor.html) | 이미지 배열을 채널 우선 텐서로 변환한다 | 5 |

## 검증

| API | 용도 | 주차 |
|---|---|---|
| [`torch.allclose`](https://docs.pytorch.org/docs/stable/generated/torch.allclose.html) | 모든 원소가 허용오차 안에 있는지 검사한다 | 4 |
| [`torch.equal`](https://docs.pytorch.org/docs/stable/generated/torch.equal.html) | 두 텐서의 모양과 원소 값이 같은지 검사한다 | 7 |
| [`torch.testing.assert_close`](https://docs.pytorch.org/docs/stable/testing.html#torch.testing.assert_close) | 근사 일치하지 않으면 차이를 설명하는 예외를 낸다 | 6 |

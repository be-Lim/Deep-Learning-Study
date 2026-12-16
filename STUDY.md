# 45일 실습 바로가기

일차를 누르면 직접 구현할 노트북이 열린다. 노트북에서 같은 D번호를 찾는다. 주차는 강의 순서이고 D번호는 실습 순서다. 연결한 API는 미리 익힌 개념을 되짚을 때 사용한다.

- 먼저 입력·출력 모양이나 예상 수치를 적고 코드를 작성한다.
- 한 조건만 바꾼 뒤 동일한 검증 데이터로 비교한다. 데이터 분할, 시드와 체크포인트 선택 기준을 기록한다.
- 다음 날에는 전날 사용한 API 하나와 3일 전 질문을 자료 없이 다시 풀어 본다.

## D01–D07

| 구현 | 오늘의 주제 | 다시 볼 API |
|---|---|---|
| [D01](01-foundations/classification.ipynb) | 딥러닝의 역사와 첫 구현 진단 | [nn.Linear](https://docs.pytorch.org/docs/stable/generated/torch.nn.Linear.html) · [Module.parameters](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.parameters) |
| [D02](01-foundations/classification.ipynb) | 텐서의 축과 브로드캐스팅 | [Tensor.squeeze](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.squeeze.html) · [Tensor.unsqueeze](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.unsqueeze.html) |
| [D03](01-foundations/classification.ipynb) | 정규방정식과 경사하강법 비교 | [F.mse_loss](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.mse_loss.html) · [Tensor.backward](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.backward.html) |
| [D04](01-foundations/classification.ipynb) | 이진분류의 손실과 결정경계 | [nn.BCEWithLogitsLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html) · [torch.sigmoid](https://docs.pytorch.org/docs/stable/generated/torch.sigmoid.html) |
| [D05](01-foundations/classification.ipynb) | 세 클래스 분류와 정보량 | [nn.CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html) · [torch.log](https://docs.pytorch.org/docs/stable/generated/torch.log.html) |
| [D06](01-foundations/classification.ipynb) | XOR와 활성함수의 미분 | [torch.sigmoid](https://docs.pytorch.org/docs/stable/generated/torch.sigmoid.html) · [Tensor.backward](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.backward.html) |
| [D07](01-foundations/classification.ipynb) | 주간 점검 · XOR를 처음부터 다시 풀기 | [F.binary_cross_entropy_with_logits](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.binary_cross_entropy_with_logits.html) · [Tensor.zero_](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.zero_.html) |

## D08–D14

| 구현 | 오늘의 주제 | 다시 볼 API |
|---|---|---|
| [D08](02-backprop-training/training.ipynb) | 계산 그래프를 손으로 미분하기 | [Tensor.backward](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.backward.html) · [tensor.grad](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.grad) |
| [D09](02-backprop-training/training.ipynb) | 행렬로 역전파 직접 작성하기 | [Tensor.sum](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.sum.html) · [Tensor.transpose](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.transpose.html) |
| [D10](02-backprop-training/training.ipynb) | ReLU 역전파와 자동미분 대조하기 | [torch.testing.assert_close](https://docs.pytorch.org/docs/stable/testing.html#torch.testing.assert_close) · [Tensor.clone](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.clone.html) |
| [D11](02-backprop-training/training.ipynb) | 한 배치가 모델에 들어가기까지 | [DataLoader](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.DataLoader) · [random_split](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.random_split) |
| [D12](02-backprop-training/training.ipynb) | 다시 쓸 학습·검증 함수 만들기 | [Module.train](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.train) · [Module.eval](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.eval) |
| [D13](02-backprop-training/training.ipynb) | 한 배치로 오류 찾고 모델 저장하기 | [Module.state_dict](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.state_dict) · [Module.load_state_dict](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.load_state_dict) |
| [D14](02-backprop-training/training.ipynb) | 주간 점검 · 빈 노트북에서 이미지 분류하기 | [nn.CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html) · [Optimizer.step](https://docs.pytorch.org/docs/stable/optim.html#torch.optim.Optimizer.step) |

## D15–D21

| 구현 | 오늘의 주제 | 다시 볼 API |
|---|---|---|
| [D15](03-optimization/generalization.ipynb) | 기울기가 같아도 갱신이 다른 이유 | [optim.SGD](https://docs.pytorch.org/docs/stable/generated/torch.optim.SGD.html) · [optim.Adam](https://docs.pytorch.org/docs/stable/generated/torch.optim.Adam.html) |
| [D16](03-optimization/generalization.ipynb) | 기울기 소실과 초기화 분리하기 | [nn.init.kaiming_normal_](https://docs.pytorch.org/docs/stable/nn.init.html#torch.nn.init.kaiming_normal_) · [nn.init.xavier_normal_](https://docs.pytorch.org/docs/stable/nn.init.html#torch.nn.init.xavier_normal_) |
| [D17](03-optimization/generalization.ipynb) | BatchNorm과 LayerNorm의 축 비교하기 | [nn.BatchNorm1d](https://docs.pytorch.org/docs/stable/generated/torch.nn.BatchNorm1d.html) · [nn.LayerNorm](https://docs.pytorch.org/docs/stable/generated/torch.nn.LayerNorm.html) |
| [D18](03-optimization/generalization.ipynb) | 과적합과 우연한 단서 분리하기 | [nn.Dropout](https://docs.pytorch.org/docs/stable/generated/torch.nn.Dropout.html) · [optim.AdamW](https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html) |
| [D19](03-optimization/generalization.ipynb) | 저장한 모델을 다시 믿을 수 있는가 | [Module.state_dict](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.state_dict) · [Module.load_state_dict](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.load_state_dict) |
| [D20](03-optimization/generalization.ipynb) | 검증 데이터가 섞이지 않는 증강 실험 | [transforms.Compose](https://docs.pytorch.org/vision/stable/generated/torchvision.transforms.Compose.html) · [Subset](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.Subset) |
| [D21](03-optimization/generalization.ipynb) | 주간 점검 · 일반화 가설 하나 검증하기 | [Module.eval](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.eval) · [torch.inference_mode](https://docs.pytorch.org/docs/stable/generated/torch.autograd.grad_mode.inference_mode.html) |

## D22–D28

| 구현 | 오늘의 주제 | 다시 볼 API |
|---|---|---|
| [D22](04-cnn/cnn_comparison.ipynb) | 필터 하나를 손으로 움직이기 | [torch.matmul](https://docs.pytorch.org/docs/stable/generated/torch.matmul.html) · [Tensor.sum](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.sum.html) |
| [D23](04-cnn/cnn_comparison.ipynb) | 출력 크기와 수용 영역 예측하기 | [tensor.shape](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.shape) · [Tensor.size](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.size.html) |
| [D24](04-cnn/cnn_comparison.ipynb) | MLP와 CNN을 같은 조건에서 비교하기 | [torch.flatten](https://docs.pytorch.org/docs/stable/generated/torch.flatten.html) · [nn.Linear](https://docs.pytorch.org/docs/stable/generated/torch.nn.Linear.html) |
| [D25](04-cnn/cnn_comparison.ipynb) | AlexNet·VGG·GoogLeNet의 설계 | [nn.Sequential](https://docs.pytorch.org/docs/stable/generated/torch.nn.Sequential.html) · [torch.cat](https://docs.pytorch.org/docs/stable/generated/torch.cat.html) |
| [D26](04-cnn/cnn_comparison.ipynb) | ResNet·SENet·MobileNet의 블록 비교 | [nn.ModuleList](https://docs.pytorch.org/docs/stable/generated/torch.nn.ModuleList.html) · [Tensor.mean](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.mean.html) |
| [D27](04-cnn/cnn_comparison.ipynb) | 저장된 결론을 직접 검증하기 | [torch.testing.assert_close](https://docs.pytorch.org/docs/stable/testing.html#torch.testing.assert_close) · [tensor.grad](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.grad) |
| [D28](04-cnn/cnn_comparison.ipynb) | 주간 점검 · 모델을 바꾸고 결과 해석하기 | [Module.eval](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.eval) · [Module.load_state_dict](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.load_state_dict) |

## D29–D35

| 구현 | 오늘의 주제 | 다시 볼 API |
|---|---|---|
| [D29](05-attention/attention.ipynb) | RNN의 한계와 LSTM 게이트 유도 | [torch.sigmoid](https://docs.pytorch.org/docs/stable/generated/torch.sigmoid.html) · [Tensor.backward](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.backward.html) |
| [D30](05-attention/attention.ipynb) | 토큰에서 가중합까지 계산하기 | [torch.matmul](https://docs.pytorch.org/docs/stable/generated/torch.matmul.html) · [Tensor.transpose](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.transpose.html) |
| [D31](05-attention/attention.ipynb) | 네 개의 헤드와 인코더 연결하기 | [Tensor.reshape](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.reshape.html) · [nn.LayerNorm](https://docs.pytorch.org/docs/stable/generated/torch.nn.LayerNorm.html) |
| [D32](05-attention/attention.ipynb) | NaN이 처음 생기는 위치 찾기 | [torch.testing.assert_close](https://docs.pytorch.org/docs/stable/testing.html#torch.testing.assert_close) · [Tensor.abs](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.abs.html) |
| [D33](05-attention/pretrained.ipynb) | BERT와 GPT-2를 직접 실행하기 | [Module.eval](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.eval) · [torch.inference_mode](https://docs.pytorch.org/docs/stable/generated/torch.autograd.grad_mode.inference_mode.html) |
| [D34](05-attention/attention.ipynb) | 이미지 패치에서 작은 ViT까지 | [Tensor.transpose](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.transpose.html) · [torch.cat](https://docs.pytorch.org/docs/stable/generated/torch.cat.html) |
| [D35](05-attention/attention.ipynb) | 주간 점검 · 어텐션 오류를 테스트로 잡기 | [torch.allclose](https://docs.pytorch.org/docs/stable/generated/torch.allclose.html) · [Tensor.reshape](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.reshape.html) |

## D36–D42

| 구현 | 오늘의 주제 | 다시 볼 API |
|---|---|---|
| [D36](07-restoration/denoising.ipynb) | 오토인코더와 복원 실험 설계 | [nn.MSELoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.MSELoss.html) · [torch.randn](https://docs.pytorch.org/docs/stable/generated/torch.randn.html) |
| [D37](06-generative-efficient/generative.ipynb) | VAE에서 확률과 손실 연결하기 | [torch.exp](https://docs.pytorch.org/docs/stable/generated/torch.exp.html) · [Tensor.mean](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.mean.html) |
| [D38](06-generative-efficient/generative.ipynb) | GAN의 교대 학습과 생성 | [Tensor.detach](https://docs.pytorch.org/docs/stable/generated/torch.Tensor.detach.html) · [nn.BCEWithLogitsLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html) |
| [D39](06-generative-efficient/generative.ipynb) | DDPM 정방향과 시간 조건부 U-Net | [torch.randint](https://docs.pytorch.org/docs/stable/generated/torch.randint.html) · [torch.randn](https://docs.pytorch.org/docs/stable/generated/torch.randn.html) |
| [D40](06-generative-efficient/generative.ipynb) | DDPM 학습부터 역방향 샘플링까지 | [F.mse_loss](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.mse_loss.html) · [torch.no_grad](https://docs.pytorch.org/docs/stable/generated/torch.no_grad.html) |
| [D41](06-generative-efficient/efficient.ipynb) | CLIP·VLM과 LoRA 실습 | [torch.matmul](https://docs.pytorch.org/docs/stable/generated/torch.matmul.html) · [tensor.requires_grad](https://docs.pytorch.org/docs/stable/tensors.html#torch.Tensor.requires_grad) |
| [D42](06-generative-efficient/efficient.ipynb) | 주간 점검 · 지식 증류와 양자화 비교 | [torch.no_grad](https://docs.pytorch.org/docs/stable/generated/torch.no_grad.html) · [nn.CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html) |

## D43–D45

| 구현 | 오늘의 주제 | 다시 볼 API |
|---|---|---|
| [D43](07-restoration/denoising.ipynb) | 기준 모델과 잡음 제거 모델 학습하기 | [DataLoader](https://docs.pytorch.org/docs/stable/data.html#torch.utils.data.DataLoader) · [nn.MSELoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.MSELoss.html) |
| [D44](07-restoration/denoising.ipynb) | 검증 결과 재현과 실패 사례 분석 | [Module.load_state_dict](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.load_state_dict) · [torch.allclose](https://docs.pytorch.org/docs/stable/generated/torch.allclose.html) |
| [D45](07-restoration/denoising.ipynb) | 최종 점검 · 시험 평가와 3분 발표 | [Module.eval](https://docs.pytorch.org/docs/stable/generated/torch.nn.Module.html#torch.nn.Module.eval) · [torch.inference_mode](https://docs.pytorch.org/docs/stable/generated/torch.autograd.grad_mode.inference_mode.html) |


## 실험을 이어 가는 지점

- **D14 → D42**　교사 모델을 불러올 수 있도록 구조, 입력 전처리, 클래스 순서와 체크포인트 생성 절차를 남긴다.
- **D36 → D43–45**　D36에서 정한 잡음 규칙과 데이터 분할을 유지한다. D44까지 검증으로 모델을 고르고, D45에 시험 결과를 [보고서](07-restoration/REPORT.md)에 기록한다.
- **기록 양식**　D번호 / 바꾼 인자 하나 / 예상 / 관찰한 값과 모양 / 틀렸던 가정 / 다음 검산

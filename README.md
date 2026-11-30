# irrational-number-approximation

「대수」 연구 보고서 수행평가 **「무리수 근삿값 계산법의 역사적 전개와 「대수」 개념을 활용한 무리수 근사 알고리즘 구현 및 분석」**의 구현 코드이다.

`math` 모듈 없이 사칙연산과 제곱근만으로 지수함수, 로그함수, 삼각함수의 값을 근사하고, 반복 횟수에 따라 근삿값이 참값에 가까워지는 모습을 그래프로 비교한다.

## 탐구 대상

| 수 | 함수 |
| --- | --- |
| $2^{\sqrt{2}}$ | 지수함수 |
| $\log_2 3$ | 로그함수 |
| $\sin 1$, $\cos 1$, $\tan 1$ | 삼각함수 |

## 알고리즘

| 함수 | 방법 |
| --- | --- |
| `approx_sqrt(x)` | 이분법: $\sqrt{x}$가 들어 있는 구간을 반씩 줄여 나간다. |
| `approx_power(a, x)` | 지수 $x$를 2진수로 나타내어, $a^{\frac{1}{2}}, a^{\frac{1}{4}}, a^{\frac{1}{8}}, \cdots$ 중 일부를 곱한다. |
| `approx_log(a, b)` | 정수 부분을 구한 뒤, 제곱을 반복하여 소수 부분의 2진수 자릿수를 하나씩 정한다. |
| `approx_trig(x)` | 단위원 위의 점 $(1, 0)$에서 출발해 접선 방향으로 조금씩 이동한 뒤, 원 위로 보정한다. $\tan x$는 $\frac{\sin x}{\cos x}$로 구한다. |

## 파일 구성

```
irrational-number-approximation/
├── approximation.py   # 근사 알고리즘
├── visualization.py   # math 모듈과의 비교, 그래프 저장
├── main.py            # 값을 직접 입력해 계산하는 실행 파일
└── figures/           # 결과 그래프 (svg)
```

## 실행 방법

Python 3과 아래 라이브러리가 필요하다.

```
pip install matplotlib koreanize-matplotlib
```

```
python main.py
```

메뉴에서 번호를 고르고 값을 입력한다. 여러 값은 쉼표로 구분하고, $\sqrt{b}$는 `r b` 또는 `√b`로 입력한다.

```
선택: 2
a, x: 2, r2
a^x ≈ 2.6651441426902136
```

## 결과

![결과 그래프](figures/all.svg)

위: 반복 횟수에 따른 근삿값 (점선은 `math` 모듈의 값)
아래: 참값과 일치하는 자릿수 (오차의 크기로 계산)

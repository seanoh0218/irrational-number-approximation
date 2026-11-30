def approx_sqrt(x, max_iter=200):
    """√x : 이분법. √x는 x와 1 사이에 있으므로 그 구간에서 시작한다."""
    if x < 0:
        raise ValueError("음수의 제곱근은 구할 수 없습니다.")
    if x == 0:
        return 0.0
    lo, hi = min(x, 1.0), max(x, 1.0)
    for _ in range(max_iter):
        m = (lo + hi) / 2
        if m == lo or m == hi:  # 실수 표현 한계까지 좁혀지면 멈춤
            break
        if m * m < x:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def approx_power(a, x, bits=52):
    """a^x : x = 정수부 + 0.d1d2d3...(2진수) 이면
    a^x = a^정수부 × a^(d1/2) × a^(d2/4) × ...
    a^(1/2), a^(1/4), ... 는 제곱근을 반복해서 구한다."""
    if a <= 0:
        raise ValueError("밑은 양수여야 합니다.")
    if x < 0:
        return 1 / approx_power(a, -x, bits)
    result = 1.0
    for _ in range(int(x)):  # 정수 부분
        result *= a
    frac, root = x - int(x), a
    for _ in range(bits):  # 소수 부분
        root = approx_sqrt(root)
        frac *= 2
        if frac >= 1:
            result *= root
            frac -= 1
    return result


def approx_log(a, b, bits=52):
    """log_a(b) : y = a^f 이면 y² = a^(2f) 이므로
    y를 제곱할 때마다 f의 2진수 자릿수가 하나씩 나온다."""
    if a <= 0 or a == 1 or b <= 0:
        raise ValueError("밑은 1이 아닌 양수, 진수는 양수여야 합니다.")
    if a < 1:
        return -approx_log(1 / a, b, bits)
    k, y = 0, float(b)
    while y >= a:  # 정수 부분
        y /= a
        k += 1
    while y < 1:
        y *= a
        k -= 1
    value, place = float(k), 1.0
    for _ in range(bits):  # 소수 부분
        place /= 2
        y *= y
        if y >= a:
            value += place
            y /= a
    return value


def approx_trig(x, steps_per_unit=100_000, normalize=True):
    """(sin x, cos x) : 점 (1, 0)에서 단위원을 따라 길이 x만큼,
    아주 작은 걸음 h로 접선 방향 (-y, x)를 따라 걷는다.
    마지막에 원점까지의 거리로 나눠 원 위로 되돌린다(보정)."""
    n = max(1, round(abs(x) * steps_per_unit))
    h = x / n
    c, s = 1.0, 0.0
    for _ in range(n):
        c, s = c - h * s, s + h * c
    if normalize:
        r = approx_sqrt(c * c + s * s)
        c, s = c / r, s / r
    return s, c


def interactive():
    def num(text):
        text = text.strip()
        return approx_sqrt(float(text[1:])) if text[0] in "r√" else float(text)

    menu = "\n1) √x   2) a^x   3) log_a(b)   4) sin x, cos x   0) 종료"
    while True:
        print(menu)
        choice = input("선택: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                x = num(input("x: "))
                print("√x ≈", approx_sqrt(x))
            elif choice == "2":
                a, x = map(num, input("a, x (√b는 r b): ").split(","))
                print("a^x ≈", approx_power(a, x))
            elif choice == "3":
                a, b = map(num, input("밑 a, 진수 b: ").split(","))
                print("log_a(b) ≈", approx_log(a, b))
            elif choice == "4":
                s, c = approx_trig(num(input("x (라디안): ")))
                print("sin x ≈", s, "\ncos x ≈", c)
        except (ValueError, IndexError) as e:
            print("입력 오류:", e)


if __name__ == "__main__":
    interactive()
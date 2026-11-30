from approximation import approx_sqrt, approx_power, approx_log, approx_trig
from visualization import print_comparison, save_all_figures
from time import sleep

MENU = """
1) √x
2) a^x
3) log_a(b)
4) sin x, cos x, tan x
5) 보고서용 결과표 출력
6) 그래프 저장
0) 종료"""


def num(text):
    """숫자로 바꾼다. 'r2' 또는 '√2'라고 쓰면 √2로 계산한다."""
    text = text.strip()
    return approx_sqrt(float(text[1:])) if text[0] in 'r√' else float(text)


def ask(prompt, count=1):
    values = [num(t) for t in input(prompt).split(',')]
    if len(values) != count:
        raise ValueError(f'값을 {count}개 입력해 주세요.')
    return values


def main():
    print('초월수 근삿값 계산기  (√b는 r b 또는 √b로 입력)')
    while True:
        sleep(2)
        print(MENU)
        choice = input('선택: ').strip()
        try:
            if choice == '0':
                break
            elif choice == '1':
                (x,) = ask('x: ')
                print('√x ≈', approx_sqrt(x))
            elif choice == '2':
                a, x = ask('a, x: ', 2)
                print('a^x ≈', approx_power(a, x))
            elif choice == '3':
                a, b = ask('밑 a, 진수 b: ', 2)
                print('log_a(b) ≈', approx_log(a, b))
            elif choice == '4':
                (x,) = ask('x (라디안): ')
                s, c, t = approx_trig(x)
                print('sin x ≈', s)
                print('cos x ≈', c)
                print('tan x ≈', t)
            elif choice == '5':
                print_comparison()
            elif choice == '6':
                save_all_figures()
            else:
                print('0~6 중에서 골라 주세요.')
        except (ValueError, IndexError) as e:
            print('입력 오류:', e)


if __name__ == '__main__':
    main()

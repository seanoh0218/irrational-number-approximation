import math
from pathlib import Path

import matplotlib.pyplot as plt
import koreanize_matplotlib
from matplotlib.ticker import MaxNLocator

from approximation import approx_sqrt, approx_power, approx_log, approx_trig

BASE = Path(__file__).resolve().parent
FIG_DIR = BASE / 'figures'

TRIG_STEPS = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000,
              10_000, 20_000, 50_000, 100_000]

SQRT2 = approx_sqrt(2)

# 이름: (제목, 반복 횟수 k → 근삿값, 정답, 위 그래프 범위, 아래 그래프 범위, 아래 가로축 로그 눈금)
CASES = {
    'sqrt': (r'$\sqrt{2}$', lambda k: approx_sqrt(2, k), math.sqrt(2),
             range(1, 26), range(1, 61), False),
    'power': (r'$2^{\sqrt{2}}$', lambda k: approx_power(2, SQRT2, k), 2 ** math.sqrt(2),
              range(0, 21), range(0, 53), False),
    'log': (r'$\log_2 3$', lambda k: approx_log(2, 3, k), math.log2(3),
            range(0, 21), range(0, 53), False),
    'sin': ('sin 1', lambda k: approx_trig(1, k)[0], math.sin(1),
            range(1, 31), TRIG_STEPS, True),
    'cos': ('cos 1', lambda k: approx_trig(1, k)[1], math.cos(1),
            range(1, 31), TRIG_STEPS, True),
    'tan': ('tan 1', lambda k: approx_trig(1, k)[2], math.tan(1),
            range(1, 31), TRIG_STEPS, True),
}


def print_comparison():
    s, c, t = approx_trig(1)
    rows = [
        ('2^√2', approx_power(2, SQRT2), 2 ** math.sqrt(2)),
        ('log₂3', approx_log(2, 3), math.log2(3)),
        ('sin 1', s, math.sin(1)),
        ('cos 1', c, math.cos(1)),
        ('tan 1', t, math.tan(1)),
    ]
    print(f'{"값":<7}{"직접 계산":>20}{"math 모듈":>20}{"오차":>10}')
    for name, mine, ref in rows:
        print(f'{name:<7}{mine:>20.15f}{ref:>20.15f}{abs(mine - ref):>10.1e}')
    print(f'검증: sin²1 + cos²1 = {s*s + c*c:.15f}')


def plot_case(ax_val, ax_dig, title, f, true, short, long, log_x):
    """위: 근삿값이 math 값(점선)으로 다가가는 모습 + 확대 창
       아래: 끝까지 반복했을 때 맞은 자릿수"""
    xs, vals = list(short), [f(k) for k in short]
    ax_val.axhline(true, color='crimson', ls='--', lw=1.2, label='math 모듈로 계산한 값')
    ax_val.plot(xs, vals, 'o-', ms=4, color='tab:blue', label='직접 근사한 값')
    ax_val.set(title=f'{title}   (math: {true:.10f})', xlabel='반복 횟수', ylabel='값')

    cut = len(xs) // 3
    box = [0.42, 0.1, 0.55, 0.42] if vals[0] < true else [0.42, 0.5, 0.55, 0.42]
    ins = ax_val.inset_axes(box)
    ins.axhline(true, color='crimson', ls='--', lw=1)
    ins.plot(xs[cut:], vals[cut:], 'o-', ms=3, color='tab:blue')
    lo, hi = min(min(vals[cut:]), true), max(max(vals[cut:]), true)
    ins.set_ylim(lo - (hi - lo) * 0.15, hi + (hi - lo) * 0.15)
    ins.set_title('확대', fontsize=8, pad=2)
    ins.tick_params(labelsize=7)
    ins.ticklabel_format(axis='y', useOffset=False)
    ins.grid(True, alpha=0.3)
    ax_val.indicate_inset_zoom(ins, edgecolor='gray')

    errors = [abs(f(k) - true) for k in long]
    digits = [16 if e == 0 else min(16, max(0, -math.log10(e))) for e in errors]
    ax_dig.plot(list(long), digits, 'o-', ms=3, color='tab:green')
    ax_dig.set(xlabel='반복 횟수' + (' (로그 눈금)' if log_x else ''),
               ylabel='맞은 자릿수', ylim=(0, 17))
    if log_x:
        ax_dig.set_xscale('log')
    else:
        ax_dig.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax_val.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax_val.grid(True, alpha=0.3)
    ax_dig.grid(True, alpha=0.3)


def make_figure(names, filename, show=False):
    fig, axes = plt.subplots(2, len(names), figsize=(max(7, 4.75 * len(names)), 8),
                             squeeze=False)
    for i, name in enumerate(names):
        plot_case(axes[0, i], axes[1, i], *CASES[name])

    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper center', ncol=2, fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.95))

    FIG_DIR.mkdir(exist_ok=True)
    fig.savefig(FIG_DIR / filename, dpi=200)
    if show:
        plt.show()
    plt.close(fig)


def save_all_figures():
    make_figure(['power', 'log', 'sin', 'cos', 'tan'], 'all.svg')
    for name in CASES:
        make_figure([name], f'{name}.svg')
    print('그래프 저장 완료:', FIG_DIR)


if __name__ == '__main__':
    print_comparison()
    save_all_figures()

# Strategies on three layouts, used in "Adaptive Experiments and Bandits"
import random

RATES = [0.04, 0.07, 0.05]
VISITS, RUNS, EXPLORE = 5000, 200, 1500


def best(values, r):
    top = max(values)
    return r.choice([i for i, v in enumerate(values) if v == top])   # ties at random


def run(strategy, seed):
    r = random.Random(seed)
    shown, clicked = [0, 0, 0], [0, 0, 0]
    committed = None
    for t in range(VISITS):
        if strategy == 'uniform':
            a = t % 3
        elif strategy == 'explore then commit':
            if t < EXPLORE:
                a = t % 3
            else:
                if committed is None:
                    committed = best([clicked[i] / shown[i] for i in range(3)], r)
                a = committed
        elif strategy == 'epsilon-greedy':
            if t < 3:
                a = t
            elif r.random() < 0.1:
                a = r.randrange(3)
            else:
                a = best([clicked[i] / shown[i] for i in range(3)], r)
        elif strategy == 'thompson':
            a = best([r.betavariate(1 + clicked[i], 1 + shown[i] - clicked[i]) for i in range(3)], r)
        else:                                                         # oracle
            a = 1
        shown[a] += 1
        clicked[a] += r.random() < RATES[a]
    return sum(clicked), shown, committed


for name in ['uniform', 'explore then commit', 'epsilon-greedy', 'thompson', 'oracle']:
    res = [run(name, s) for s in range(RUNS)]
    clicks = sum(x[0] for x in res) / RUNS
    visits = [sum(x[1][i] for x in res) / RUNS for i in range(3)]
    line = f'{name:20s} clicks {clicks:.1f}  best share {visits[1] / VISITS:.1%}  visits {[round(v) for v in visits]}'
    if name == 'explore then commit':
        line += f'  wrong winner {sum(x[2] != 1 for x in res) / RUNS:.1%}'
    print(line)

# Three home page layouts, used in "Supervised, Unsupervised and Reinforcement Learning"
import random

RATES = [0.04, 0.07, 0.05]   # click rate of each layout, unknown to the program
VISITS, RUNS = 5000, 200


def run(explore, seed):
    r = random.Random(seed)
    shown, clicked, total = [0, 0, 0], [0, 0, 0], 0
    for t in range(VISITS):
        if t < 3:
            a = t                       # try each layout once
        elif r.random() < explore:
            a = r.randrange(3)
        else:
            rate = [clicked[i] / shown[i] for i in range(3)]
            # break ties at random: always taking the first one would favor layout 1
            a = r.choice([i for i in range(3) if rate[i] == max(rate)])
        c = r.random() < RATES[a]
        shown[a] += 1
        clicked[a] += c
        total += c
    return total, shown.index(max(shown)), shown[1] / VISITS


for name, explore in [('random', 1), ('best so far', 0), ('best so far, 10% tries', 0.1)]:
    res = [run(explore, s) for s in range(RUNS)]
    print(f'{name:24s} clicks {sum(x[0] for x in res) / RUNS:.1f}'
          f'  settled on another layout {sum(x[1] != 1 for x in res) / RUNS:.0%}'
          f'  visits to the best {sum(x[2] for x in res) / RUNS:.0%}')
print('knowing the best layout  clicks', VISITS * max(RATES))

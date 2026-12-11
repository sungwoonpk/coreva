# A table with planted problems, used in "Exploratory Data Analysis"
import random
from collections import Counter

r = random.Random(7)
rows = []
for i in range(5000):
    list_price = round(r.uniform(40, 180), 2)
    age = r.randrange(0, 7)
    cond = r.randrange(1, 5)
    price = round(list_price * (0.60 - 0.07 * age + 0.05 * cond) * r.uniform(0.9, 1.1), 2)
    price = max(price, 3.0)
    days = max(1, round(r.gauss(22 - 2.8 * cond, 4)))
    rows.append({'id': i, 'list': list_price, 'age': age, 'cond': cond,
                 'price': price, 'days': days, 'course': r.randrange(4)})

# plant the problems, each on different rows
bad = r.sample(range(5000), 150 + 40 + 5 + 60)
for i in bad[:150]:
    rows[i]['price'] = None
for i in bad[150:190]:
    rows[i]['price'] = 0.0
for i in bad[190:195]:
    rows[i]['price'] = round(rows[i]['price'] * 100, 2)
for i in bad[195:]:
    rows[i]['age'] = -1
rows += [dict(rows[i]) for i in r.sample(range(5000), 120)]

n = len(rows)
blank = sum(x['price'] is None for x in rows)
print('shape', n, 'rows,', len(rows[0]), 'columns')
print(f'blank prices {blank} ({blank / n:.2%})')
print('ages below 0', sum(x['age'] < 0 for x in rows))
print('prices equal to 0', sum(x['price'] == 0 for x in rows))
print('prices above 1.5 x list', sum((x['price'] or 0) > 1.5 * x['list'] for x in rows))
print('ids appearing twice', sum(c > 1 for c in Counter(x['id'] for x in rows).values()))

unique = {x['id']: x for x in rows}.values()
clean = [x for x in unique
         if x['price'] and x['price'] <= 1.5 * x['list'] and x['age'] >= 0]
print('usable rows', len(clean))
for c in range(1, 5):
    d = [x['days'] for x in clean if x['cond'] == c]
    print(f'condition {c}: {len(d)} listings, {sum(d) / len(d):.1f} days to sell')

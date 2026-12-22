# Annual review filed; HR (the spider) has the statement.
import os

LINE = 'Water: 2/5. Light: 4/5. Loyalty: 0/5 — absent 19 days in March, then brought home a new plant and called it my "friend"; HR (the spider) has my statement.'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as h:
    h.write(LINE + '\n')

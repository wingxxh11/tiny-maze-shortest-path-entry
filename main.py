import os
import re
import sys
path = next(os.scandir('/input'))
sys.stdout = open(path.path.replace('in', 'out'), 'w')
for text in re.findall(r'\n\D+', open(path.path).read()):
    size = text.index('\n', 1)
    rows = text + '\n' * size
    dist = [-1] * len(rows)
    start = rows.index('S')
    dist[start] = 0
    queue = [start]
    for node in queue:
        for nxt in node - 1, node + 1, node - size, node + size:
            if rows[nxt] > '#' and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[rows.index('E')])

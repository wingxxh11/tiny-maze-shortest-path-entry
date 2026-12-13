import os
import re
import sys
lines = next(os.scandir('/input'))
sys.stdout = open(lines.path.replace('in', 'out'), 'w')
for line in re.findall(r'\n\D+', open(lines.path).read()):
    file = line.index('\n', 1)
    rows = line + '\n' * file
    dist = [-1] * len(rows)
    start = rows.index('S')
    dist[start] = 0
    queue = [start]
    for node in queue:
        for nxt in node + 1, node - 1, node + file, node - file:
            if rows[nxt] > '#' and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[rows.index('E')])

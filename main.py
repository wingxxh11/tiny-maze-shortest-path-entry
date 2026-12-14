import os, re
file = os.listdir('/input')[0]
out = open('/output/' + file, 'w')
for rows in re.split('\d+\n', open('/input/' + file).read())[2:]:
    line = rows.find('\n') + 1
    rows = rows + '\n' * line
    dist = {rows.find('E'): 0}
    queue = list(dist)
    for node in queue:
        for nxt in node - line, node + line, node + 1, node - 1:
            if rows[nxt] > '#' and nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist.get(rows.find('S'), -1), file=out)
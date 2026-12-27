import numpy as np

data = open('src/2/data.txt').read()

safe = 0

for i, line in enumerate(data.splitlines()):
    report = [int(word) for word in line.strip().split(' ')]

    diff = np.diff(report)

    if np.all(abs(diff) >= 1) and np.all(abs(diff) <= 3) and (np.all(diff > 0) or np.all(diff < 0)):
        safe += 1
        print(f'report {i} safe')
    else:
        print(f'report {i} unsafe')

print(safe)  
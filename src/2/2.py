import numpy as np

data = open('src/2/data.txt').read()

safe = 0

def checkSafe(levels: list[int]) -> bool:
    diff = np.diff(levels)

    return bool(np.all(abs(diff) >= 1) and np.all(abs(diff) <= 3) and (np.all(diff > 0) or np.all(diff < 0)))

for i, line in enumerate(data.splitlines()):
    report = [int(word) for word in line.strip().split(' ')]

    if checkSafe(report):
        safe += 1
        # print(f'report {i} safe')
        continue

    # print(f'unsafe original {report=}')

    for j, level in enumerate(report):
        new_report = [value for value in report]
        new_report.pop(j)

        # print(f'checking {new_report=}')

        if checkSafe(new_report):
            safe += 1
            # print(f'report {i} safe after removing level {j}')
            break

    # print(f'report {i} unsafe')

print(safe)  
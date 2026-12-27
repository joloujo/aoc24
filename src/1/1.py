data = open('src/1/data.txt').read()

# print(data)

left = []
right = []

for line in data.splitlines():
    words = line.strip().split('   ')
    
    left.append(int(words[0]))
    right.append(int(words[1]))

left.sort()
right.sort()

distance = 0

for l, r in zip(left, right):
    distance += abs(l-r)

print(distance)
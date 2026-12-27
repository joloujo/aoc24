data = open('src/1/data.txt').read()

# print(data)

left = []
right = []

for line in data.splitlines():
    words = line.strip().split('   ')
    
    left.append(int(words[0]))
    right.append(int(words[1]))

similarity = 0

for l in left:
    similarity += l * right.count(l)

print(similarity)
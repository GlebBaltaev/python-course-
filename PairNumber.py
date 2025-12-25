words = []
while line := input():
    words.extend(line.split())
pairs = set()
for i in range(len(words) - 1):
    pair = tuple(sorted([words[i], words[i + 1]]))
    pairs.add(pair)
print(len(pairs))
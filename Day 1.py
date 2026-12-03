from collections import Counter

with open("Day 1.txt") as f:
    input = [int(line) for line in f]

top_3 = [item for item, count in Counter(input).most_common(3)]

print(top_3[0] * top_3[1] * top_3[2])

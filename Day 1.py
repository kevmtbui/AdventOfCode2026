from collections import Counter

with open("Day 1.txt") as f:
    input = [int(line) for line in f]

#Part 1
top_3 = [item for item, count in Counter(input).most_common(3)]
print(top_3[0] * top_3[1] * top_3[2])

#Part 2
bot_3 = [item for item, count in Counter(input).most_common()[:-4:-1]]
print(bot_3[0] * bot_3[1] * bot_3[2])


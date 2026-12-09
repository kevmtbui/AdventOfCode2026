with open("Day 8.txt") as f:
    seed = f.readline().split(":", 1)[1].strip()
    start = f.readline().split(":", 1)[1].strip()
    length = f.readline().split(":", 1)[1].strip()

password = seed
N = 1

#Part 1
while len(password) < int(start) + int(length):
    x = password[N-1:2*N-1][::-1]
    password = password + x
    N += 1

print(password[int(start)-1:int(start)-1+int(length)])
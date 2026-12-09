from math import isqrt

with open("Day 8.txt") as f:
    seed = f.readline().split(":", 1)[1].strip()
    start = int(f.readline().split(":", 1)[1].strip())
    length = int(f.readline().split(":", 1)[1].strip())

password = seed
N = 1

#Part 1
while len(password) < start + length:
    x = password[N-1:2*N-1][::-1]
    password = password + x
    N += 1

print(password[start-1:start-1+length])


#Part 2
def letter_at(seed, p):
    L0 = len(seed)
    while p >= L0:
        m = p - L0                     
        N = (isqrt(8*m + 1) - 1) // 2 + 1
        while N*(N-1)//2 > m: N -= 1
        while N*(N+1)//2 <= m: N += 1
        k = m - N*(N-1)//2
        p = (N - 1) + (N - 1 - k)      
    return seed[p]

def password(start, length):
    return "".join(letter_at(seed, start - 1 + i) for i in range(length))

print(password(start + 100000000000000, length))
l = list(map(int, input().split()))
m = []
c = 0
for i in l:
    if i != 0:
        m.append(i)
    else:
        c += 1
for j in range(c):
    m.append(0)  

print(m)

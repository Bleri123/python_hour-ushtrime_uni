x = 2
n = 4
p = 1

for i in range(1, n + 1, 2):
    f=1
    for j in range(1, i + 2, 1):
        f=f*j
    p = p * (f - n*x)
y = pow(x, 2) + 2*p + 1
print(y)
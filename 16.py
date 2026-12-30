x=int(input("Jepe vleren e x: "))
n=int(input("Jepe vleren e n: "))
p=1

for i in range(3, n + x +1, 2):
    if i!=5:
        f=1
        for j in range(1, 2*i - 3, 1):
            f=f*j
    p = pow(f-n*x,2)
y = 5*pow(x, 2) + x*p-3
print(y)
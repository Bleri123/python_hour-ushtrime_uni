from math import *
n = 3
x = 2
f = 1

if x<5:
    p=1
    i=2
    while i<n+x+1:
    # for i in range(2, n+x, 2):
        p=p*pow(i+x,3)
        i=i=2
    f=pow(x,3)+ 5 * p - n
else:
    f = 3*pow(x + n, 3) + x - 1

print("Vlera:", f)
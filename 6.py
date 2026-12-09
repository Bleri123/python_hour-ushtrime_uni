from math import *

n =int(input("Jep Vleren e n: "))
x =int(input("Jep vleren e x: "))

if x<7:
    s=0
    i=2
    for i in range(2, n, 2):
        s = s + pow(i+x, 2)
    f = 2*x + 5 * s
    # while i<=n:
    #     s = s + pow(i+x, 2)
    #     i = i+2
    # f = 2*x + 5 * s 
else:
    f = 3* pow(x,2) + x - 1
print("Vlera e funksionit eshte: ", f)
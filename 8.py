from math import *

n = int(input("Vlera e n= "))
x = int(input("Vlera e x= "))
p = 1
# i = 1

# while i < n+1:
#     if i != 3:
#         p = p * (3*i+x)^2
#     i = i + 2

# print("Vlera: ", p)

for i in range(1, n+2, 2):
    if i!=3:
        p=p*pow(3*i+x,2)
print(p)
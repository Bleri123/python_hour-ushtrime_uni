from math import *

n = 5
x = 2
s = 0
# i = 3

# while i<=n+1:
#     if i!=4:
#         s = s + pow(2*i+x,3)
#     i=i+1
# print("Shuma eshte: ", s)

for i in range(3, n+2, 1):
    if i!=4:
        s = s + pow(2*i+x,3)
print("Shuma eshte: ", s)

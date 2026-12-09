from math import*
n=int(input("Jep vleren e n: "))

s=0
i=5
for i in range(5, n+1, 2):
     s = s + pow(i,2)
print("Shuma eshte: ", s)
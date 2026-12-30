x=int(input("Jepe vleren e x: "))
n=int(input("Jepe vleren e n: "))
s=0
i=1
while i<= n:
    f=1
    j=1
    while j<= i+x:
        f=f*j
        j=j+1
    s=s+f+i
    i=i+1
y=2*pow(x,2)+s-5
print(y)
# for i in range(1, n+1, 1):
#     f=1
#     for j in range(1, i+x+1, 1):
#         f=f*j
#     s=s+f+i

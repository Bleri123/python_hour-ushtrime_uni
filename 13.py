# n=2
# x=1
# f=1
# for i in range(1, 2*n+x+1, 1):
#     f=f*i
# s=0
# for i in range(1, n+2, 1):
#     s=s+f-3*i
# y=5*x+3*s+3
# print(y)
n = 2
x = 1
f = 1

i = 1
while i <= 2*n+x:
    f = f*i
    i = i + 1

s = 0
i = 1
while i <= n+1:
    s = s+f-3*i
    i = i + 1

y = 5*x+3*s+3
print(y)

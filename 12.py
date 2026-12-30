n = 2
x = 1
if x<5:
    f = 1
    for i in range(1, n+x+1, 1):
        f = f*i
    y = 2*x+f-1
elif x>5:
    f = 1
    for i in range(1, 3*x+n+1, 1):
        f = f*i
    y = 2*x+f-1
else:
    y=2*x+1
print(y)
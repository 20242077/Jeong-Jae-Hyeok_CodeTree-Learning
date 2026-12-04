N = int(input())

# Please write your code here.
def f(N) :
    remeinder = N % 2
    if N == 1:
        return 0
    if remeinder == 1 :
        return f(N//3) + 1
    else :
        return f(N//2) + 1

print(f(N))
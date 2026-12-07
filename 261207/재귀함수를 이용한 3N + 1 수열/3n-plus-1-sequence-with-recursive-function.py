n = int(input())

# Please write your code here.
cnt = 0
def f(n,cnt) :
    if n == 1 :
        return cnt
    if n % 2 == 0 :
        return f(int(n/2),cnt+1)
    else :
        return f(3*n + 1, cnt+1)

print(f(n,cnt))
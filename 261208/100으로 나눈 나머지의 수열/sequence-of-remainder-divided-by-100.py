N = int(input())

# Please write your code here.
# An = (An-1 * An-2) % 100
def f(n) :
    if n == 1 :
        return 2
    if n == 2 :
        return 4
    return (f(n-1)*f(n-2)) % 100

print(f(N))
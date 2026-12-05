N = int(input())

# Please write your code here.
def F(N) :
    if N == 1:
        return 1
    if N == 2 :
        return 1
    return F(N-1) + F(N-2)

print(F(N))
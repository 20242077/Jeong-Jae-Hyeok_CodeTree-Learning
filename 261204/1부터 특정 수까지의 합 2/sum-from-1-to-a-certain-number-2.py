N = int(input())

# Please write your code here.
def CodeTree(n) :
    if n == 1 :
        return 1
    return CodeTree(n-1) + n
print(CodeTree(N))

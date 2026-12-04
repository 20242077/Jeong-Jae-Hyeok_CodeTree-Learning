N = int(input())

# Please write your code here.
def CodeTree(n) :
    if n < 10 :
        return n**2
    return CodeTree(n//10) + (n % 10)**2

print(CodeTree(N))
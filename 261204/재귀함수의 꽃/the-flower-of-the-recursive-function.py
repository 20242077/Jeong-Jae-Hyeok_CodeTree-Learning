N = int(input())

# Please write your code here.
def CodeTree(n) :
    if n == 0:
        return
    print(n, end= " ")
    CodeTree(n-1)
    print(n, end = " ")

CodeTree(N)
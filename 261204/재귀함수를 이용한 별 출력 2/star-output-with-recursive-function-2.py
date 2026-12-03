n = int(input())

# Please write your code here.
def CodeTree(n) :
    if n == 0 :
        return
    print("* " * n)
    CodeTree(n-1)
    print("* " * n)

CodeTree(n)
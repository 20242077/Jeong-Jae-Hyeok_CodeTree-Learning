n = int(input())

# Please write your code here.
def CodeTree(n) :
    if n == 0 :
        return
    CodeTree(n-1)
    print("HelloWorld")

CodeTree(n)
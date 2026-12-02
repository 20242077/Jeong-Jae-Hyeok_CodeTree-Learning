n = int(input())

# Please write your code here.
def TreeCode(n) :
    if n == 0:
        return
    TreeCode(n-1)
    print(n,end = " ")

def CodeTree(n) :
    if n == 0 :
        return
    print(n,end=" ")
    CodeTree(n-1)

TreeCode(n)
print()
CodeTree(n)
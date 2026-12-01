a, b = map(int, input().split())

# Please write your code here.

def CodeTree(a,b) :
    if a > b:
        a += 25
        b *= 2
        return a,b
    else :
        b += 25
        a *= 2
        return a,b

n,m = CodeTree(a,b)
print(f"{n} {m}")
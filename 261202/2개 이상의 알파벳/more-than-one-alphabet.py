A = input()

# Please write your code here.
def CodeTree(A) :
    alp = A[0]
    answer = True
    for i in range(1,len(A)) :
        if alp != A[i] :
            answer = False
            break
    return answer

if CodeTree(A) :
    print("No")
else :
    print("Yes")
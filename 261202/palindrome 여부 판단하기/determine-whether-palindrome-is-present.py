A = input()

# Please write your code here.
def palindrome(A) :
    reverse = A[::-1]
    if A == reverse :
        return True
    else :
        return False

if palindrome(A) :
    print("Yes")
else :
    print("No")
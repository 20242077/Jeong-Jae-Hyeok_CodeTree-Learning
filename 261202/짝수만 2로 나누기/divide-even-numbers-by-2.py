n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.
def Even(arr) :
    for i in range(len(arr)) :
        if arr[i] % 2 == 0 :
            arr[i] = arr[i] // 2

Even(arr)
for i in range(n) :
        print(arr[i], end =" ")
def reverse(arr):
    l = 0
    r = len(arr)-1
    while (l < r):
        arr[l],arr[r] = arr[r],arr[l]
        l += 1
        r -= 1
    print("Your reversed list is :",arr)

arr = list(map(int,input("Enter list elements : ").split()))
print("Your original list is :",arr)
reverse(arr)

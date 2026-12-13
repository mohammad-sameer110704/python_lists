def arraySortedOrNot(arr):
    n = len(arr)
    g = 0
    for i in range(n-1):
        if arr[i] > arr[i+1]:
            g += 1
    if arr[n-1] > arr[0]:
        g +=1
    if g <= 1:
        print("arr is sorted")
    else:
        print("arr is not sorted")
arr = list(map(int,input("Enter list elements : ").split()))
arraySortedOrNot(arr)
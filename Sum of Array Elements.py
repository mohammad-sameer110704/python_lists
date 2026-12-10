def summ(arr):
    c=0
    for num in arr:
        c += num
    print("Sum of all elements in the given list is :",c)

arr = list(map(int,input("Enter list elements : ").split()))
summ(arr)
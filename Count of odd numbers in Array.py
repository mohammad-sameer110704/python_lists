def countOdd(arr):
    c = 0
    for num in arr:
        if num % 2 != 0:
            c += 1
        print("Total odd numbers in the list equla to :",c)
arr = list(map(int,input("Enter list elements : ").split()))
countOdd(arr)
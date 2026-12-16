def fab(n):
    if n < 1 :
        print("Invalid input, Input must be greater than 0 ")
    if n == 1:
        print("0")
    if n == 2:
        print("0,1")
    if n > 2:
        a = 0
        b = 1
        print("Your output is :",end=" ")
        print(a,b,end=" ")
        for i in range(n-2):
            c=a+b
            print(c,end=" ")
            a = b
            b = c
n = int(input("Enter a number greater than 0:"))
fab(n)
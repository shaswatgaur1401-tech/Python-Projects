''' Write a program to print the following star pattern.
* * *
*   *
* * * for n = 3 '''

n = int(input("Enter the value of n: "))

for i in range(1 , n + 1):

    if(i==1 or i==n):
        print("*" * n)

    else:
        print("*", end = "")            # print first star
        print(" "*(n-2), end = "")      # print spaces in between
        print("*", end = "")            # print last star
        print("")

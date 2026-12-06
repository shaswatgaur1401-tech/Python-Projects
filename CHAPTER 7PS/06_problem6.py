" Write a program to calculate the factorial of a given number using for loop."


n = int(input("Enter the value of n: "))

factorial = 1
for i in range(1, n + 1):          # if 'n' entered here then it takes value till 'n-1' that's why we use 'n+1' so it include 'n' also
    factorial *= i
print(f"The factorial of {n} is {factorial}")
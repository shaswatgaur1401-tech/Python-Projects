" Write a program to print multiplication table of n using for loops in reversed order "

n = int(input("Enter your number: " ))

for i in range(1 , 11):
    print(f"{n} * {11-i} = {n * (11-i)}")       # '11-i' or basically 'n+1-i' used to reverse the order of multiplication table

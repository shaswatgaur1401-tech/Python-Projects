" Attempt problem 1 using while loop "


n = int(input("Enter a number: "))
i = 1                                    # value of i means starting point of the loop
while i <= 10:                           # or < 11
    print(f"{n} x {i} = {n * i}")
    i += 1
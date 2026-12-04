''' Write a program to print the following star pattern.
  *
 ***
***** for n = 3 '''


n = int(input("Enter the value of n: "))

for i in range(1, n + 1):                  # n + 1 used because we want pattern 'n' times
    print(" " * (n-i), end = "")                            # print spaces before stars
    print("*" * (2*i - 1), end = "")                                 # print stars in odd numbers
    print("")                                              # end of line print new line

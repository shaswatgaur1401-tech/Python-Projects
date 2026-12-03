''' break is used to come out of the loop when encountered. It instructs the program to – exit the loop now'''

for i in range(10):
    print(i)
    if i == 6:
        break    # exit the loop at i = 6 and the program will not print any value after 6




''' continue is used to stop the current iteration of the loop and continue with the next one. It instructs the
Program to “skip this iteration” '''

for i in range(10):
    if i == 4:
        continue
    print(i)     # continue skips the iteration when i = 4 and the program will not print 4 but will continue to print the rest of the values after 4



    '''Remember this rule:
Python executes code from top to bottom.
- break before print() = 6 is not printed.
- print() before break = 6 is printed.
This is one of the most important concepts to understand when learning loops.'''
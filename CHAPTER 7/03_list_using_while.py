# Quick Quiz: Write a program to print the content of a list using while loops

l = [1 , "Python", 3.5, "Hello", "harry", "World", "False"]        # len of list is 7, so the loop will run 7 times 

i = 0

while(i < len(l)):
    print(l[i])
    i += 1        # you can also use i = i + 1 to increment the value of i by 1 each time the loop runs
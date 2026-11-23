# This is a simple program to demonstrate the use of input() function in Python

a = input("Enter number 1 : ")
b = input("Enter number 2 : ")

print ("number a is : ", a)
print ("number b is : ", b)
print ("sum is : ", a + b)    # it will not give the real addition of two numbers because input() function always returns string value. So it will concatenate the two strings instead of adding them.

# for real addition we need to convert the input values to integer or float Because input() function always returns string value.

a = int(input("Enter number 1 : "))
b = int(input("Enter number 2 : "))

print ("number a is : ", a)
print ("number b is : ", b)
print ("sum is : ", a + b)



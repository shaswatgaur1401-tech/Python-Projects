a = 21
t = type(a) # class 'int' (number without decimal called integer or int)
print(t)

b = 21.5
t = type(b) # class 'float' (decimal number called float)
print(t)

c = "ritesh"
t = type(c) # class 'str' (text called string)
print(t)               

d = "1080"
t = type(d) # class 'str'
print(t)                  # if a "number" is in quotes then it is considered as string


# there are many functions to convert one data type to another data type in python. Some of them are:

a = "31.2"
b = float(a) # convert string to float
t = type(b) # class 'float'
print(t)


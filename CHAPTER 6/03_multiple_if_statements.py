a = int(input("Enter your age :"))

# if statement no.1

if(a%2 == 0):                       # % shows divide
     print("a is even")
# End of statement no.1     

# if statement no.2     

if(a>=18):
     print("You're Eligible")
     print("WELCOME")
elif(a<0):
     print("Age is not be Negative")

elif(a==0):
     print("Age can't be ZERO")         

else:
     print("You're Not Eligible")
# End of statement no.2

print("End of program")                # here we see two if's and both work independently


'''Important Notes:
1. There can be any number of elif statements.
2. Last else is executed only if all the conditions inside elifs fail'''
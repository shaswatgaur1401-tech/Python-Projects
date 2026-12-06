" Write a program which finds out whether a given name is present in a list or not."


l1 = ["Ritesh", "Shreyash", "Harry", "Ansh", "Janvi", "Akash"]

name = input("Enter a name to search: ")

if (name in l1):
    print(f"{name} is present in the list.")        # use of 'in' keyword to check if the name is present in the list
else:
    print(f"{name} is not present in the list.")


# use of 'f-string' to format the output message with the name entered by the user.
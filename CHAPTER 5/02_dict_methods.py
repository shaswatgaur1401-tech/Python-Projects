marks = {
    "Harry":100,
    "Ritesh":95,
    "Aakash":65
}

#print(marks.items())    # 'items' method 1

#print(marks.keys())     # 'keys' method 2

#print(marks.values())   # 'values' method 3

#marks.update({"Harry": 99 , "Renuka": 100})   # 'update' method 4 you can see harry updates to 99 and renuka with 100 added new in the dictionary
#print(marks)                  # dictionary is mutable

print(marks.get("Harry2"))   # Prints None
print(marks["Harry2"])        # Returns an Error
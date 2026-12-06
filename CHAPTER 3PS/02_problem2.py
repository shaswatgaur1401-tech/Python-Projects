''' Write a program to fill in a letter template given below with name and date'''

letter = '''
Dear <|Name|>,
You are now a Billionaire!
<|Date|>
'''

print(letter.replace("Dear <|Name|>","Ritesh").replace("<|Date|>","7 SEPTEMBER 2035"))

# Here we used the replace function
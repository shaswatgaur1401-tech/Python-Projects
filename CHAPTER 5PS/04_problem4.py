# What will be the length of following set s:

s = set()
s.add(20)
s.add(20.0)
s.add('20')   # In Python sets, 20 and 20.0 are treated as equal, because 20 (integer value) and 20.0 (float value) are same as 20
              # So Only one is stored. But '20' is a string, so it is stored separately.

print(s)
print(len(s))
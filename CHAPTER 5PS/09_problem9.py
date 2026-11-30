# Can you change the values inside a list which is contained in set S?

s = {8, 7, 12, "Harry", [1,2]}          # [ ] is a list

'''No, you cannot change the values inside a list contained in a set
because Python does not allow lists inside sets'''

'''This code produces a TypeError: unhashable type: 'list'.

Why?
1. A set can contain only hashable (immutable) elements.
2. Lists are mutable, so they are unhashable.
3. Therefore, a list cannot be stored inside a set.

Alternative: Use a tuple instead of a list.'''

s = {8, 7, 12, "Harry", (1, 2)}
print(s)                                # ( ) is a tuple

''' This code works because tuples are hashable (provided their elements are hashable).

Conclusion: A list cannot be stored inside a set because lists are mutable and unhashable.'''
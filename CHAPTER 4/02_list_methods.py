friends = ["Apples", "Oranges", 7, 20.03, "Ritesh","Risabh"]
print(friends)

friends.append("Anshu")   # append is used to add new entry in end of the list
print(friends)

l1 = [7,14,24,6,64,1]
l1.sort()                 # sort is used to sort the list in simple way
print(l1)

l2 = [7,14,24,6,64,1]
l2.reverse()
print(l2)                 # reverse arranges list in reverse order

l3 = [7,14,24,6,64,1]
l3.insert(3,36)           # insert 36 such that its Index in the list is 3

l4 = [7,14,24,6,64,1]
l4.pop(3)
print(l4)               # pop used to remove an entry using its Index no.
                        # so the value 6 got removed

l5 = [7,14,24,6,64,1]
l5.remove(24)           # it removes the entry   
print(l5)
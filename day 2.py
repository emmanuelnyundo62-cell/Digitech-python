my_list = [1,2,3,4]
print(my_list)

my_list.append(5)
print(my_list)

my_list.extend([678])
print(my_list)

my_list.insert(2,9)
print(my_list)

my_list.remove(9)
print(my_list)

popping = my_list.pop(4)
print(my_list, "removed element is", popping)

counting = my_list.count(4)
print(counting)

my_list.sort()
print(my_list)

my_list.reverse()
print(my_list)

length = len(my_list)
print(length)

maxinum = max(my_list)
print(maxinum)

checking = 4 in my_list
print(checking)

my_list.clear()
print(my_list)

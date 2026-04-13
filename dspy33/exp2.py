lst=[]
n=int(input("Enter number of elements in the list: "))
for i in range(n):
    element=input(f"Enter element{i+1}: ")
    lst.append(element)
print("\n List after creation: ",lst)
new_element=input("Enter element to append: ")
lst.append(new_element)
print("List after appending: ",lst)
remove_element=input("Enter element to remove: ")
lst.remove(remove_element)
print("List after removing: ",lst)
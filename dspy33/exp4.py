d={}
n=int(input("Enter number of key-value pairs: "))
for i in range(n):
    key=input("Enter key: ")
    value=input("Enter value: ")
    d[key]=value
print("\n Dictionary after creation: ",d)
update_key=input("Enter key to update: ")
update_value=input("Enter new value: ")
d[update_key]=update_value
print("Dictionary after updating: ",d)
remove_key=input("Enter key to remove: ")
del d[remove_key]
print("Dictionary after removing: ",d)

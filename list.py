l=[34,56,"apple","banana","cherry",[45,67,78],99,9.8]
print(type(l))
#ordered
print(l)
#changable
l[1]=99
print(l)
#allow duplicates
print(l)
#indexing
print(l[5])
print(l[-8])
#heterogenious
print(type(l[1]))
print(type(l[2]))
#append()
l1=[1,2,3,4]
l1.append(8)
print(l1)
#insert
l1.insert(6,7)
print(l1)
#extend
l2=[67,87,89]
l1.extend(l2)
print(l1)
#remove
l1.remove(7)
print(l1)
#pop()
l1.pop()
print(l1)
#clear()
l1.clear()
print(l1)

      

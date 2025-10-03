'''print("d")

a=None  #absence of value
dt=type(a)
print(dt)'''

'''
empty_list=[] #first empty list
print(empty_list)
print(type(empty_list))
l=len(empty_list)
print(l)

print("============")
empty_list2=list()
print(empty_list2)
print(type(empty_list2))
print(len(empty_list2))

'''
print("======")
fl=[10,3,34,14,3.14,False,False,6+3j]#filled list creation
'''print(fl)
print(type(fl))
print(len(fl))
print(fl[2]) #get the index 
element=fl[6]
print(element)
print(fl[-1000])#IndexError: list index out of range
print(fl[0])
print(fl[-1])'''

print(fl[len(fl)-1])
print(fl[-1])
print(fl[-len(fl)])

fl[len(fl)-1]=788888
print(fl)


l=[1,2,6,78,78,9,56]
print(len(l)) # length of elements in the list

# positive index

print(l[0])  #first element
print(l[len(l)-1]) # last element

print("=========")

# negative index

print(l[-len(l)]) #first element
print(l[-1])   #last elenemt


l[5]=89 # modifying the elements
l[-len(l)]=67
l[len(l)-1] =90
print(l)






#1 append(object) : adds an element to the end of the list
#2 insert(index,object) :madds an element to specific index, existing else shifts 1
#3 count(object)-> returns the no of occurances of an element
#4 index(object)-> returns the idex of first occurance of that element
#4.1 index(object,start):
#4.2 index(object,start,end):

'''
el=[]

f1=[10,20,30,10,10,20]
f1.append(40)
print(f1)
print(f1.index(10))
print(f1.index(10,1,4))
f1.remove(30)
f1.insert(2,300)
print(f1)

f1[4]=500
print(f1)
'''
'''
#5) pop():

f1=[10,20,30,40,50,60]
ele=f1.pop()
print(ele) # retun the removed element
print(f1)

#5.1) pop(index):

ele=f1.pop(0)
print(ele)
print(f1) # remove the element at specific index

#6) remove:

e=f1.remove(20) #removes the first occurance of the value
print(e) #null its not returing something
print(f1)

# 7) clear: removes all the elements fronm the list
f1.clear()
print(f1)

#8) reverse
f1=[45,56,78,34]
a=f1.reverse()
print(a)
print(f1)

#9) sort: sort the list in ascending order or return none
#fl=[True,'madhu',34,4,67,89]TypeError: '<' not supported between instances of 'str' and 'bool'
fl=[90,34,4,67,89]
fl.sort()
f1.pop(0)
#print(b)
print(fl)

'''
'''
10): extend:
l1=[47,67,34,56,89]
l2=[89,67,78,90,56]
#l1.extend(l2)
l2.extend(l1)
#l2.join(l1)AttributeError: 'list' object has no attribute 'join'
l2.extend([666])

print(l2)
print(l2.sort())
print(l2)
'''

l=[56,67,89,True,89,9,56,34,-4,-7]
l.sort()
print(l)
l.reverse()
print(l)

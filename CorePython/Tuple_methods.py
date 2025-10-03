et = ()
print(type(et))

ft=(10,2,3,10,True,3-3j)
print(ft)

print(ft[0])
print(ft[-1])

#ft[0]=123  TypeError: 'tuple' object does not support item assignment


#ft.append(100)AttributeError: 'tuple' object has no attribute 'append'

#ft.insert(1,67) no insert

c=ft.count(2) 
print(c)

i=ft.index(3-3j)
print(i)
'''
p=ft.pop()
print(p)  #pop id not there 
'''

#ft.sort() not allowed

ft=(10)
print(type(ft)) # int because of one value

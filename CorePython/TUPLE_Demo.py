et=()
print(et)
print(type(et))


et1=tuple()
print(et1)
print(type(et1))

print(len(et1))

print("--------------")

ft=(2,56,7.78,8,9,0.78,34+7j,True,False,4,5,False)
#allow duplicates
#allow heterogenoues
#ordered collection
#index based 
print(len(ft))
print(ft)

print(ft[0]) # +ve index first element
print(ft[len(ft)-1]) # last element
print("============")

print(ft[-1])# -ve index of last element
print(ft[-len(ft)]) # 1st elemennt
'''
#Immutable
#modifying the elemnt not allowed in tuple 
ft[8]=6778
print(ft)
#TypeError: 'tuple' object does not support item assignment
'''


t=(10)
print(type(t)) #<class 'int'>

t=(19,)
print(type(t))

c=ft[len(ft)-6]
print(c)
print(c.real)
print(c.imag)


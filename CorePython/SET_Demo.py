es=set()
print(es)
print(type(es))

fs={10,30,6.78,90,90,True,True,30}
print(fs)
print(type(fs))
'''
#doest allow index
#immutable

#print(fs[-5]) #TypeError: 'set' object is not subscriptable


fs[1]=34
print(fs)#TypeError: 'set' object does not support item assignment
'''
fs.add(499)#adds an element arbitrarily into a set
print(fs)

print(len(fs))#len=6 so duplicates are not allowed

fs1={1,2,4,56}
fs1 |={5} #adds 5 into fs1
fs1 -={56} #removing 56 from fs1
print(fs1)


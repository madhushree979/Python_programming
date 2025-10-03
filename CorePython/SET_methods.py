es=set()
print(type(es))

fs={1,3,5,7,8,8.9,True,False,99-0.0j}
print(fs)
# print(fs[3])
'''
# fs.append(10)
#print(fs)

fs.insert(3,4)
print(fs)
'''

fs.add(1.3) #  adds an element randomly into the set
print(fs)
'''
fs.count(1)
print(fs)

fs.remove(1)
print(fs)
'''
#a=es.pop() #KeyError: 'pop from an empty set'
a=fs.pop()
print(a)
print(fs)

#fs.remove(90) #KeyError: 90 if it is not present in the set
fs.remove(1)
print(fs)


fs.discard(34) #if element is present it will remove if not it will be quit
print(fs)

fs.clear()
print(fs) 


##
##s1={10,20,30,60} 
##s2={40,50,60,30}
###s1.update(s2)
###s2.update(s1)
##
###print(s2)
##
##r=s1.issubset(s2)
##print(r)

s1={10,30}
s2={10,30,40}
r=s2.issuperset(s1)
print(r)




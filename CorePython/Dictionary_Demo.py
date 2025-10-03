ed ={}
print(ed)
print(type(ed))


ed =dict()
print(ed)
print(type(ed))
print(len(ed))

fd = {1:96666,True:96666, 2:67.566+5j, 3:77.899,7:96666,3:None}
print(fd)
print(len(fd)) #True is considered as 1

#print(fd[0]) #KeyError: 0
print(fd[3])   # key based not index based 

fd[1]=89898  #instead of key we have to give index
print(fd)

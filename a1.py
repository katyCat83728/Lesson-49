# empty tuple
tuple = ()
print(tuple)

# tuple integers
t2 = (5,87,21)
print(t2)

# tuple with mixed datatypes
t3=(1,"Despacito",3.4,False)
print(t3)

# nested tuple
t4 = ('despacito',[7,54,3],(5,23,4))
print(t4)

# accessing tuple elements using indexing
t5 = ('d','e','s','p','a','c','i','t','o')
print(t5[3])

# nested tuple again
t4 = ('despacito',[7,54,3],(5,23,4))
print(t4[2][1])

# slicing
print(t4[0:2])

# iterating
for l in (t5):
    print("Despacito ",l)
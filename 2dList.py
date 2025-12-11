import random

NumD=[random.randint(1,50) for i in range(10)]
print(NumD)


A=[[1,2,3],[6,7,8]]
print(A)
row=len(A)
column=len(A[0])
print(row,column)

#Slicing
#Full List
print(NumD[:])
print(NumD[0:])
#Slicing from A to B-1
print(NumD[1:5])
print(NumD[-10:-1])
print(NumD[5:9])
print(NumD[3:])
print(NumD[:5])
name="Aditya Sengupta"
if 5 in NumD:
    print("yes")
if "A" in name:
    print("yay")

name=list(name)
random.shuffle(name)
print(name)
print("".join(name))
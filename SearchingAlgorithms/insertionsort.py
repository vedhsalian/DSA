data=[12,53,32,45,54,22,37]

for i in range(len(data)-1):
    pointer=i+1
    while pointer>0:
        if data[pointer]<data[pointer-1]:
            data[pointer-1],data[pointer]=data[pointer],data[pointer-1]
        pointer-=1
    print(i)
print(data)
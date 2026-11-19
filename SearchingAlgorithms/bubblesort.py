data=[52,76,34,45,65,21,55,67,28,93]

for i in range(len(data)):
    swap=False
    for j in range(0,len(data)-1):
        if data[j]<data[j+1]:
            swap=True
            data[j],data[j+1]=data[j+1],data[j]
    if swap==False:
        break
    print("Pass: "+str(i+1))
    print(data)
    
data=[23,63,96,45,87,43,56,98,12]

key=int(input("What key are you searching for?"))

for i in data:
    if key==i:
        print("Item found at index "+str(data.index(i)))
        break
else:
    print("Key not found")
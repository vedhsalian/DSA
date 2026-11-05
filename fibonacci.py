n=int(input("Enter the number of terms"))
sequence=[]

def fibonacci(n):
    if n==1:
        return 0
    elif n==2:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)

for i in range(1,n+1):
    sequence.append(fibonacci(i))
print(sequence)
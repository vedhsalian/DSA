n=int(input("Sum of numbers up until: "))

def sum(n):
    if n==1:
        return 1
    else:
        return n+sum(n-1)

answer=sum(n)
print(answer)
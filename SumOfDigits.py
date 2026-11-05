number=int(input("Enter a number: "))
sum=0

def sumofdigits(n):
    global sum
    if n<=0:
        return sum
    else:
        sum+=n%10
        n=n//10
        return sumofdigits(n)

result=sumofdigits(number)
print(result)
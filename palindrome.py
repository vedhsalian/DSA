s=input("Enter a string: ")
p=s
result=""

def reverse(s):
    global result
    if len(s)==0:
        return result
    else:
        result=result+s[-1]
        return reverse(s[:-1])

reversedword=reverse(s)
print(reversedword)
if reversedword==p:
    print(p+" is a palindrome.")
else:
    print(p+" is not a palindrome.")
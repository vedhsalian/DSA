s=input("Enter a string: ")
result=""

def reverse(s):
    global result
    if len(s)==0:
        return result
    else:
        result=result+s[-1]
        return reverse(s[:-1])

rev=reverse(s)
print(rev)
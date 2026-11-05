s=input("Enter a word: ")
lengthofstring=0

def length(s):
    global lengthofstring
    if s=="":
        return lengthofstring
    else:
        s=s[:-1]
        lengthofstring+=1
        return length(s)

ans=length(s)
print(ans)
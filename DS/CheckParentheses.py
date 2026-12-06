expression="(A[B+C]"

class Stack():
    def __init__(self):
        self.stack=[]

    def push(self,item):
        self.stack.append(item)

    def popitem(self):
        if self.isempty():
            print("Can't pop, stack is empty")
        else:
            self.stack.pop()

    def peek(self):
        if self.isempty():
           return "The stack is empty"
        else:
            return self.stack[-1]

    def isempty(self):
        if len(self.stack)==0:
            return True
        else:
            return False

stack1=Stack()

balanced=True

for character in expression:
    if character=="(" or character=="[" or character=="{":
        stack1.push(character)
    top=stack1.peek()
    if character==")":
        if top!="(":
            balanced=False
            break
        else:
            stack1.popitem()
    if character=="]":
        if top!="[":
            balanced=False
            break
        else:
            stack1.popitem()
    if character=="}":
        if top!="{":
            balanced=False
            break
        else:
            stack1.popitem()

if balanced==False or stack1.isempty()==False:
    print("The expression is not balanced")
else:
    print("Expression is balanced")

stack1.stack=[]

for character in expression:
    if character=="(" or character=="[" or character=="{":
        stack1.push(character)
    top=stack1.peek()
    print(top)
    if (character==")" and top!="(") or (character=="]" and top!="[") or (character=="}" and top!="{"):
        balanced=False
    else:
        stack1.popitem()

if balanced==False or stack1.isempty()==False:
    print("The expression is not balanced")
else:
    print("Expression is balanced")
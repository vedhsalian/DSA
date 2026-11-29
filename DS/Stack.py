class Stack():
    def __init__(self):
        self.stack=[]

    def push(self,item):
        self.stack.append(item)

    def pop(self):
        if self.isempty():
            print("Can't pop stack is empty")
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

stack1.push("math")
stack1.push("science")
print(stack1.stack)

print(stack1.peek())
stack1.pop()
stack1.pop()
print(stack1.peek())

stack1.pop()
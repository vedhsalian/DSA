class Queue():
    def __init__(self):
        self.queue=[]

    def enqueue(self,item):
        self.queue.append(item)

    def dequeue(self):
        if self.isempty():
            print("The queue is empty, nothing to delete")
        else:
            del self.queue[0]

    def front(self):
        if self.isempty():
            return "The queue is empty"
        else:
            return self.queue[0]

    def isempty(self):
        if len(self.queue)==0:
            return True
        else:
            return False

queue1=Queue()

queue1.enqueue("first")
queue1.enqueue("second")
queue1.enqueue("third")

print(queue1.front())

queue1.dequeue()

print(queue1.queue)

queue1.dequeue()

print(queue1.front())

queue1.dequeue()
queue1.dequeue()
print(queue1.front())
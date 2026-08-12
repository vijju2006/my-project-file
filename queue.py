#queue
class queue:
    def __init__(self):
        self.queue=[]
    def enqueue(self,data):
        self.queue.append(data)
        print(data,"inserted")
    def dequeue(self):
        if len(self.queue)==0:
            print("queue is empty")
        else:
            print(self.queue.pop(0),"removed")
    def peek(self):
        if len(self.queue)==0:
            print("queue is emptu=y") 
        else:
            print("front element",self.queue[0])
    def display(self):
        if len(self.queue)==0:
            print("queue is empty")
        else:
            print("queue elements are:",self.queue)  
q=queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.display()
q.dequeue()  
q.peek()
q.display()  
                                             
        
#dequeue operation on queue
"""queue=list(map(int,input("enter queue elements:").split()))
if len(queue)==0:
    print("queue underflow")
else:
    removed=queue.pop(0)
    print("deleted element",removed)
    print("updated queue",queue)"""    
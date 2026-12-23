class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class MyCircularQueue:

    def __init__(self, k: int):
        self.k = k
        self.front = None
        self.rear = None
        self.length = 0

    def enQueue(self, value: int) -> bool:
        if self.length < self.k:
            temp = Node(value)
            if self.front == None:
                self.front = temp
                self.rear = temp
                temp.next = temp
                temp.prev = temp
            else:
                temp.prev = self.rear
                self.rear.next = temp
                self.rear = temp
                self.rear.next = self.front
                self.front.prev = self.rear
            self.length += 1
            return True
        else:
            return False


    def deQueue(self) -> bool:
        if self.length == 0:
            return False
        
        if self.length == 1:
            self.front = None
            self.rear = None
        else:
            self.front = self.front.next
            self.front.prev = self.rear
            self.rear.next = self.front
        self.length -= 1
        return True

    def Front(self) -> int:
        return self.front.val if self.front else -1

    def Rear(self) -> int:
        return self.rear.val if self.rear else -1
        

    def isEmpty(self) -> bool:
        return True if self.length == 0 else False
        

    def isFull(self) -> bool:
        return self.length == self.k

# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()
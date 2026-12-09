class Node:
    def __init__(self, val: int):
        self.val = val
        self.next = None
        self.prev = None

    def setVal(self,val:int) -> None:
        self.val=val
    
    def getVal(self) -> int:
        return self.val

    def setNext(self, next: Node) -> None:
        self.next = next

    def getNext(self) -> Node:
        return self.next

    def setPrev(self, prev: Node) -> None:
        self.prev = prev

    def getPrev(self) -> Node:
        return self.prev


class Deque:
    
    def __init__(self):
        self.length = 0
        self.head = None
        self.tail = None



    def isEmpty(self) -> bool:
        return True if self.length == 0 else False
        

    def append(self, value: int) -> None:
        new_tail = Node(value)
        new_tail.setPrev(self.tail)
        if self.tail != None:
            self.tail.setNext(new_tail)
        self.tail = new_tail
        self.length += 1
        if self.length == 1:
            self.head = self.tail
        

    def appendleft(self, value: int) -> None:
        new_head = Node(value)
        new_head.setNext(self.head)
        if self.tail != None:
            self.head.setPrev(new_head)
        self.head = new_head
        self.length += 1
        if self.length == 1:
            self.tail = self.head
        

    def pop(self) -> int:
        if self.length == 0:
            return -1
        popped = self.tail
        new_tail = self.tail.getPrev()
        if new_tail != None:
            new_tail.setNext(None)
        else:
            self.head = None
        self.tail = new_tail
        self.length-= 1
        return popped.getVal()

 

    def popleft(self) -> int:
        if self.length == 0:
            return -1
        popped = self.head
        new_head = self.head.getNext()
        if new_head != None:
            new_head.setPrev(None)
            self.head = new_head
        else:
            self.tail = None
        self.head = new_head
        self.length-=1
        return popped.getVal()

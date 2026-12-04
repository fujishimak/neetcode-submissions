class Node:
    def __init__(self, val: int, next: Node=None):
        self.val = val
        self.next = next


    def setNext(self,next: Node):
        self.next = next

    def getNext(self):
        return self.next

    def clearNext(self):
        self.next = None

    def setValue(self,val:int):
        self.val = val
    
    def getValue(self):
        return self.val

    def toString(self):
        return f"Node value is {self.val} and next node is {self.next}"

    



class LinkedList:
    
    def __init__(self):
        
        self.head = None
        self.tail = None
        self.length = 0

    
    def get(self, index: int) -> int:
        print(f"Index requested is {index}")
        if (self.length == 0) or (index > (self.length - 1)):
            print("Index is out of bounds")
            return -1
        
        return self.__indexToVal__(self.head, 0, index)

    def __indexToVal__(self, n: Node, curr_index: int, target_index:int) -> int:

        print(f"Current Index is {curr_index} and target index is {target_index}")
        if curr_index == target_index:
            print(f"Found! {n.toString()}")
            return n.getValue()
        else:
            print(f"Not found, node at index {curr_index} is {n.toString()}, moving on...")
            return self.__indexToVal__(n.getNext(), curr_index+1, target_index)

    
    def insertHead(self, val: int) -> None:
        if(self.head == None):
            new_head = Node(val,None)
        else:
            new_head = Node(val,self.head)
        self.head = new_head
        self.length+=1
        if self.length == 1:
            self.tail = self.head
        

    def insertTail(self, val: int) -> None:
        new_tail = Node(val, None)
        if self.tail != None:
            self.tail.setNext(new_tail)
        self.tail = new_tail 
            
        self.length+=1
        if self.length == 1:
            self.head = self.tail
        

    def remove(self, index: int) -> bool:
        if index > (self.length - 1):
            return False
        elif (index == 0) and (self.length == 1):
            self.length-=1
            self.head = None
            self.tail = None
            return True
        elif index == 0:
            self.length-=1
            self.head = self.head.getNext()
            return True



        return self.__evictItem__(self.head, 1, index)

    def __evictItem__(self, prev: Node, curr_index: int, target_index: int) -> bool:
        if curr_index == target_index:
            self.length-=1
            if prev.getNext().getNext() == None:
                self.tail = prev
                prev.setNext(None)
            else:
                prev.setNext(prev.getNext().getNext())
            return True
        else:
            return self.__evictItem__(prev.getNext(), curr_index+1, target_index)
        
        
        

    def getValues(self) -> List[int]:
        return self.__generateList__(self.head)

    def __generateList__(self, start: Node) -> List[int]:
        if start == None:
            return []
        return [start.getValue()] + (self.__generateList__(start.getNext()))
        

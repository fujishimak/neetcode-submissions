class DynamicArray:

    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.base = [None] * capacity
        self.max_items = 0



    def get(self, i: int) -> int:
        if i in range(self.max_items):
            return self.base[i]


    def set(self, i: int, n: int) -> None:
        if i in range(self.max_items):
            self.base[i] = n
           


    def pushback(self, n: int) -> None:
        if self.max_items == self.capacity:
            self.resize()
        self.base[self.max_items] = n
        self.max_items+=1


    def popback(self) -> int:

        popped = self.base[self.max_items-1]
        self.base[self.max_items-1] = None
        self.max_items-=1
        return popped
 

    def resize(self) -> None:
        new_space = [None] * self.capacity
        self.base.extend(new_space)
        self.capacity *= 2


    def getCapacity(self) -> int:
        return self.capacity
    
    def getSize(self) -> int:
        return self.max_items
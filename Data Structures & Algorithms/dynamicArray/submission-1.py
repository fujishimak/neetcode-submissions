class DynamicArray:

    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.base = []



    def get(self, i: int) -> int:
        return self.base[i]


    def set(self, i: int, n: int) -> None:
        self.base[i] = n


    def pushback(self, n: int) -> None:
        if len(self.base) == self.capacity:
            self.resize()
        self.base.append(n)


    def popback(self) -> int:
        if self.base:
            return self.base.pop()
 

    def resize(self) -> None:
        self.capacity *= 2


    def getSize(self) -> int:
        return len(self.base)
        
    
    def getCapacity(self) -> int:
        return self.capacity
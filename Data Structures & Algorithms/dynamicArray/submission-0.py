class DynamicArray:
    
    def __init__(self, capacity: int):
        self.array = []
        self.capacity = capacity

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        self.array[i] = n

    def pushback(self, n: int) -> None:
        self.array.insert(len(self.array),n)
        if self.capacity < len(self.array):
            self.resize()

    def popback(self) -> int:
        elt = self.array[len(self.array) - 1]
        del self.array[len(self.array) - 1]
      
        return elt

    def resize(self) -> None:
        self.capacity *= 2

    def getSize(self) -> int:
        return len(self.array)
    
    def getCapacity(self) -> int:
        return self.capacity
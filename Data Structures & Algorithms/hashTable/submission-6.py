class Pair:
    def __init__(self, key, value):
        self.key = key
        self.value = value
    
    def __repr__(self):
        return f"{self.key}: {self.value}"

class HashTable:
    
    def __init__(self, capacity: int):
        self.size = 0
        self.capacity = capacity
        self.map = [None]*capacity

    def insert(self, key: int, value: int) -> None:
        index = key % self.capacity
        while True:
            if self.map[index] is None:
                self.map[index] = Pair(key, value)
                self.size += 1
                if self.size == self.capacity // 2:
                    self.resize()
                return
            elif self.map[index].key == key:
                self.map[index].value = value
                return
            index += 1
            index = index % self.capacity

    def get(self, key: int) -> int:
        index = key % self.capacity
        while self.map[index]:
            if self.map[index].key == key:
                return self.map[index].value
            else:
                index += 1
                index = index % self.capacity
        return -1

    def remove(self, key: int) -> bool:
        index = key % self.capacity
        while True:
            if self.map[index] is None:
                return False
            elif self.map[index].key == key:
                self.map[index] = None
                self.size -= 1
                return True
            index += 1
            index = index % self.capacity

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        self.capacity *= 2
        oldMap = self.map
        newMap = [None]*self.capacity
        self.size = 0
        self.map = newMap
        for pair in oldMap:
            if pair:
                self.insert(pair.key, pair.value)


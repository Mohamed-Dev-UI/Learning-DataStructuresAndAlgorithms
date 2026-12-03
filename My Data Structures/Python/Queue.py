class Queue:
    DEFAULT_SIZE = 10
    def __init__(self):
        self._data = [None] * Queue.DEFAULT_SIZE
        self._size = 0
        self._front = 0

    def __len__(self):
        return self._size
    
    def isEmpty(self):
        return self._size == 0
    
    def first(self):
        if self.isEmpty(): 
            raise Exception("Underflow Exception")
        return self._data[self._front]
    
    def _resize(self, newSize):
        oldData = self._data
        self._data = [None] * newSize
        oldFront = self._front

        for index in range(self._size):
            self._data[index] = oldData[oldFront]
            oldFront = (oldFront + 1) % len(oldData)
        self._front = 0

    def enqueue(self, value):
        if self._size == len(self._data):
            self._resize(2 * len(self._data))
        availableIndex = (self._front + self._size) % len(self._data)
        self._data[availableIndex] = value
        self._size += 1

    def dequeue(self):
        if self.isEmpty(): 
            raise Exception("Underflow Exception")
        dequeuedItem = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1

        if 0 < self._size < len(self._data) // 4: 
            self._resize(len(self._data) // 2)
        return dequeuedItem
    

queue = Queue()
queue.enqueue(4)
queue.enqueue(5)
queue.enqueue(6)
queue.dequeue()
print(queue._data)
print(queue.__len__())
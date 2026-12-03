class Stack:
    def __init__(self):
        self._data = []

    def push(self, value):
        self._data.append(value)
    
    def pop(self):
        if self.isEmpty(): raise Exception("Underflow Exception")
        return self._data.pop()

    def __len__(self):
        return len(self._data)

    def peek(self):
        if self.isEmpty(): raise Exception("Underflow Exception")
        return self._data[-1] 
    
    def isEmpty(self):
        return len(self._data) == 0


stack = Stack()
stack.push(4)
stack.push(5)
stack.push(3)
stack.pop()
print(stack.isEmpty())
print(stack._data)

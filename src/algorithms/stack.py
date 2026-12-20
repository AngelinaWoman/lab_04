from algorithms.errors import EmptyStackError


class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if len(self.stack) == 0:
            raise EmptyStackError("Стек пуст")
        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            raise EmptyStackError("Стек пуст")
        return self.stack[-1]

    def __len__(self):
        return len(self.stack)

    def __bool__(self):
        return bool(self.stack)

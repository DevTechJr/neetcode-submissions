class MyQueue:

    def __init__(self):
        self.qu = []

    def push(self, x: int) -> None:
        self.qu.append(x)

    def pop(self) -> int:
        return self.qu.pop(0)

    def peek(self) -> int:
        return self.qu[0]

    def empty(self) -> bool:
        return not self.qu
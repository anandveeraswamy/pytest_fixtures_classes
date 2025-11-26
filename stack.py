"""Implements a Stack data structure"""
from typing import Any


class Stack:
    """Implments a Stack data structure"""
    def __init__(self):
        """Constructor"""
        self.items = []

    def push(self, data:Any) -> None:
        """Places an item on the Stack"""
        self.items.append(data)

    def pop(self) -> Any:
        """Removes an item from the Stack and returns it"""
        return self.items.pop()

    def peek(self) -> Any:
        """Returns the item at the top of the Stack without removing it"""
        return self.items[-1]

    def is_empty(self) -> bool:
        """Returns True if the Stack is empty, otherwise returns False"""
        return len(self.items) == 0

    def size(self) -> int:
        """Return the number of elements currently in the stack.        
        Example:
            >>> s = Stack()
            >>> s.push(1)
            >>> s.push(2)
            >>> s.size()
            2
        """
        pass

    def clear(self) -> None:
        """Remove all elements from the stack, making it empty.        
        Example:
            >>> s = Stack()
            >>> s.push(10)
            >>> s.push(20)
            >>> s.clear()
            >>> s.is_empty()
            True
        """
        pass

    def contains(self, item: any) -> bool:
        """Return True if the given item exists in the stack, otherwise False.        
        Example:
            >>> s = Stack()
            >>> s.push('a')
            >>> s.push('b')
            >>> s.contains('a')
            True
            >>> s.contains('z')
            False
        """
        pass





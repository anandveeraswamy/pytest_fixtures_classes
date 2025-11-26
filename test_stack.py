from stack import Stack
import pytest


class TestStack():
    """Test cases for Stack"""
    def setup_method(self):
        """Setup before each test"""
        self.stack = Stack()

    def teardown_method(self):
        """Tear down after each test"""
        self.stack = None

    def test_push(self):
        """Test pushing an element into the Stack"""
        self.stack.push(1)
        assert self.stack.peek() == 1

    def test_pop(self):
        """Test popping an element from the Stack"""
        self.stack.push(1)
        popped = self.stack.pop()
        assert popped == 1
        assert self.stack.is_empty()

    def test_peek(self):
        """Test peek functionality"""
        self.stack.push(1)
        self.stack.push(2)
        assert self.stack.peek() == 2
        assert self.stack.peek() == 2 # still there

    def test_empty(self):
        """Test stack empty functionality"""
        assert self.stack.is_empty()

    def test_pop_empty_raises(self):
        """Test popping from empty stack raises error"""
        with pytest.raises(IndexError):
            self.stack.pop()

    def test_peek_empty_raises(self):
        """Test peeking empty stack raises error"""
        with pytest.raises(IndexError):
            self.stack.peek()

    @pytest.mark.skip(reason="Not implemented yet")
    def test_size(self):
        """Test the size method"""
        pass
    
    @pytest.mark.skip(reason="Not implemented yet")
    def test_clear(self):
        """Test the clear method"""
        pass
    
    @pytest.mark.skip(reason="Not implemented yet")
    def test_contains(self):
        """Test the contains method"""
        # self.stack.push('a')
        # self.stack.push('b')
        # assert self.stack.contains('a')
        # assert not self.stack.contains('z')

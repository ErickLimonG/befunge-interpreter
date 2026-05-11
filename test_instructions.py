from instructions import addition, division, greater_than, logical_not, modulo, multiplication, substraction
import pytest


class TestInstructions:
    stack = []

    @pytest.fixture(autouse=True)
    def setup_method(self):
        self.stack = []

    def test_addition(self):
        self.stack.append(1)
        self.stack.append(2)
        addition(self.stack)
        assert self.stack.pop() == 3

    def test_substraction(self):
        self.stack.append(1)
        self.stack.append(2)
        substraction(self.stack)
        assert self.stack.pop() == -1

    def test_multiplication(self):
        self.stack.append(3)
        self.stack.append(2)
        multiplication(self.stack)
        assert self.stack.pop() == 6

    def test_divition(self):
        self.stack.append(6)
        self.stack.append(2)
        division(self.stack)
        assert self.stack.pop() == 3

    def test_modulo(self):
        self.stack.append(6)
        self.stack.append(2)
        modulo(self.stack)
        assert self.stack.pop() == 0

    def test_logical_not(self):
        self.stack.append(1)
        logical_not(self.stack)
        assert self.stack.pop() == 0

        self.stack.append(0)
        logical_not(self.stack)
        assert self.stack.pop() == 1
    
    def test_greater_than(self):
        self.stack.append(6) # b
        self.stack.append(2) # a
        greater_than(self.stack) # b > a
        assert self.stack.pop() == 1
        
        self.stack.append(2) # b
        self.stack.append(6) # a
        greater_than(self.stack) # b > a
        assert self.stack.pop() == 0

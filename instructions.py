from typing import Any


def addition(stack):
    a = stack.pop()
    b = stack.pop()
    stack.append(a + b)


def substraction(stack):
    a = stack.pop()
    b = stack.pop()
    stack.append(b - a)


def multiplication(stack):
    a = stack.pop()
    b = stack.pop()
    stack.append(a * b)


def divition(stack):
    a = stack.pop()
    b = stack.pop()
    if a == 0:
        stack.append(0)
    else:
        stack.append(b // a)


def modulo(stack):
    a = stack.pop()
    b = stack.pop()
    if a == 0:
        stack.append(0)
    else:
        stack.append(b % a)


def logical_not(stack):
    a = stack.pop()
    if a == 0:
        stack.append(1)
    else:
        stack.append(0)


def greater_than(stack):
    a = stack.pop()
    b = stack.pop()
    if b > a:
        stack.append(1)
    else:
        stack.append(0)


def duplicate_top(stack: list[Any]):
    if len(stack) == 0:
        stack.append(0)
    else:
        top = stack.pop()
        stack.append(top)
        stack.append(top)


def underscore(stack: list[Any]):
    default_direction = ""
    # TODO: maybe reinstate value? 
    value = stack.pop()
    if value == 0:
        default_direction = ">"
    else:
        default_direction = "<"
    return default_direction


def handle_direction(direction, pointer):
    if direction == ">":
        pointer[1] += 1
    elif direction == "<":
        pointer[1] -= 1
    elif direction == "^":
        pointer[0] -= 1
    elif direction == "v":
        pointer[0] += 1


def right(pointer):
    pass


def left(pointer):
    pass


def up(pointer):
    pass


def down(pointer):
    pass


def moveRandomCardinalDirection(stack):
    pass

from ast import mod
from typing import Any
from instructions import (
    addition,
    division,
    duplicate_top,
    greater_than,
    handle_direction,
    modulo,
    multiplication,
    substraction,
    underscore,
)


def is_direction(instruction: str):
    return instruction in "><v^"


def is_operation(instruction: str):
    return instruction in "+-*%"


def execute_instruction(instruction: str, stack: list[Any]):
    match instruction:
        case "`":
            greater_than(stack)
        case ":":
            duplicate_top(stack)
        case ".":
            popped = stack.pop()
            return str(popped)
        case "@":
            return True
        case ",":
            popped = stack.pop()
            return chr(popped)
        case _:  # handle ' ' and more stuff
            pass


def execute_operation(operation: str, stack: list[Any]):
    match operation:
        case "+":
            addition(stack)
        case "-":
            substraction(stack)
        case "*":
            multiplication(stack)
        case "/":
            division(stack)
        case "%":
            modulo(stack)


def interpret(code: str):
    code_arr = code.split("\n")
    stack = []
    shouldContinue = True
    pointer = [0, 0]
    mode = "normal"
    output = ""
    default_direction = ">"

    while shouldContinue:
        current_instruction = code_arr[pointer[0]][pointer[1]]

        if current_instruction.isdigit():
            stack.append(int(current_instruction))
        elif is_direction(current_instruction):
            default_direction = current_instruction
        elif is_operation(current_instruction):
            execute_operation(current_instruction, stack)
        elif mode == "string" and current_instruction != '"':
            if current_instruction.isascii():
                stack.append(ord(current_instruction))
        elif current_instruction == '"':
            if mode == "normal":
                mode = "string"
            else:
                mode = "normal"
        elif current_instruction == "_":
            default_direction = underscore(stack)
        else:
            end = execute_instruction(current_instruction, stack)
            if isinstance(end, str):
                # shouldContinue = False
                output += end
            elif end:
                return output
        handle_direction(default_direction, pointer)

from typing import Any
from instructions import duplicate_top, greater_than, handle_direction, underscore


def is_direction(instruction: str):
    return instruction in "><v^"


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
        case _:  # handle ' ' and more stuff
            pass


def interpret(code: str):
    code_arr = code.split("\n")
    stack = []
    shouldContinue = True
    pointer = [0, 0]
    output = ""
    default_direction = ">"

    while shouldContinue:
        x = pointer[0]
        y = pointer[1]
        current_instruction = code_arr[x][y]
        if current_instruction.isdigit():
            stack.append(int(current_instruction))
        elif is_direction(current_instruction):
            default_direction = current_instruction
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

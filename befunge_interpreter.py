from instructions import duplicate_top, greater_than, handle_direction


def is_direction(instruction: str):
    return instruction in "><v^"


def interpret(code: str):
    output = ""
    code_arr = code.split("\n")
    stack = []
    shouldContinue = True
    pointer = [0, 0]

    default_direction = ">"

    while shouldContinue:
        x = pointer[0]
        y = pointer[1]
        current_instruction = code_arr[x][y]
        if current_instruction.isdigit():
            stack.append(int(current_instruction))
            handle_direction(default_direction, pointer)
        elif is_direction(current_instruction):
            default_direction = current_instruction
            handle_direction(default_direction, pointer)
        else:
            match current_instruction:
                case "`":
                    greater_than(stack)
                    handle_direction(default_direction, pointer)
                case "_":
                    value = stack.pop()
                    if value == 0:
                        default_direction = ">"
                        handle_direction(default_direction, pointer)
                    else:
                        default_direction = "<"
                        handle_direction(default_direction, pointer)
                case ":":
                    duplicate_top(stack)
                    handle_direction(default_direction, pointer)
                case ".":
                    popped = stack.pop()
                    output += str(popped)
                    handle_direction(default_direction, pointer)
                case "@":
                    return output
                case _: # handle ' ' and more shit 
                    handle_direction(default_direction, pointer)
    return output

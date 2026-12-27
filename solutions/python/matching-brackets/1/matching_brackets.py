def is_paired(input_string: str) -> bool:
    stack = []
    matching_brackets = {")": "(", "]": "[", "}": "{"}

    for char in input_string:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != matching_brackets[char]:
                return False

    return len(stack) == 0

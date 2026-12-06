import re
from collections.abc import Callable

def generate_button_list() -> list[str]:
    with open("input.txt") as f:
        data = f.read()
    return re.findall(r"\[(.*?)\]", data)

def number_function(input: str, number: str) -> str:
    if input == "0":
        return number
    if len(input) == 4:
        return input
    return f"{input}{number}"

def multiply_numbers(input: str, number: str) -> str:
    output = str(int(input) * int(number))
    if len(output) > 4:
        return input
    return output

def divide_numbers(input: str, number: str) -> str:
    output = str(int(input) // int(number))
    return output

def replace_numbers(input: str, replacee: str, replacer: str) -> str:
    output = ""
    for char in input:
        if char == replacee:
            output += replacer
        else:
            output += char
    return output

def octal_numbers(input: str) -> str:
    output = str(oct(int(input)))[2:]
    if len(output) > 4:
        return input
    return output

def backspace(input: str) -> str:
    if len(input) == 1:
        return "0"
    output = input[:-1]
    return output

def process_buttons_to_functions(buttons: list[str]) -> list[Callable[[str], str]]:
    functions = []
    for button in buttons:
        if button.isdigit():
            functions.append(lambda input, number=button: number_function(input, number))
        elif re.findall(r"\*(\d)", button):
            functions.append(lambda input, number=re.findall(r"\*(\d)", button)[0]: multiply_numbers(input, number))
        elif re.findall(r"/(\d)", button):
            functions.append(lambda input, number=re.findall(r"/(\d)", button)[0]: divide_numbers(input, number))
        elif re.findall(r"(\d)->(\d)", button):
            functions.append(lambda input, replacee=re.findall(r"(\d)->(\d)", button)[0][0], replacer=re.findall(r"(\d)->(\d)", button)[0][1]: replace_numbers(input, replacee, replacer))
        elif button == "oct":
            functions.append(lambda input: octal_numbers(input))
        elif button == "bksp":
            functions.append(lambda input: backspace(input))
    return functions


def main():
    button_list = generate_button_list()
    functions = process_buttons_to_functions(button_list)
    found_numbers = set()
    for function in functions:
        output = function("0")
        found_numbers.add(output)
    found_new_numbers = True
    while found_new_numbers:
        found_new_numbers = False
        new_numbers = set()
        for number in found_numbers:
            for function in functions:
                output = function(number)
                if output not in found_numbers:
                    new_numbers.add(output)
                    found_new_numbers = True
        found_numbers.update(new_numbers)
    total = sum(int(number) for number in found_numbers)
    print(total)

if __name__ == "__main__":
    main()
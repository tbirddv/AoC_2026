from collections import defaultdict

def create_dict(input: list[int]) -> dict[int, int]:
    output = defaultdict(int)
    for num in input:
        output[num] += 1
    return output

def sort_numbers(number_dict: dict[int, int]) -> list[tuple[int, int]]:
    return sorted(number_dict.items(), key=lambda item: item[1], reverse=False)

def main():
    with open("puzzle input.txt") as f:
        file_contents = f.read()
    numbers = []
    for number in file_contents.split("\n"):
        numbers.append(int(number))
    number_counts = create_dict(numbers)
    sorted_numbers = sort_numbers(number_counts)
    print(sorted_numbers[0][0] * sorted_numbers[1][0] * sorted_numbers[2][0])

if __name__ == "__main__":
    main()
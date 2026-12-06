import sys

def main():
    if len(sys.argv) >= 2:
        if sys.argv[1] == "-v":
            verbose = True
        else:
            verbose = False
    else:
        verbose = False
    with open("input.txt") as f:
        data = f.read()
    total = 0
    long_string = "".join(data.splitlines())
    sys.setrecursionlimit(10000)
    for line in data.splitlines():
        letters = set(c for c in line if c.isalpha())
        if len(letters) < 2:
            total += 1
            if verbose:
                print(f"line with less than 2 unique letters: {line.strip()}")
                print("adding 1 to total")
        else:
            total += recursive_helper(line[0], line[1:], line[1:], 0, verbose=verbose)
    print(f"multiple barcodes total: {total}")
    one_code = recursive_helper(long_string[0], long_string[1:], long_string[1:], 0, verbose=verbose)
    print(f"smallest length repeating pattern for one long string {one_code}")

def recursive_helper(test_pattern: str, remaining_line: str, source_of_truth: str, level: int, temp_pattern: str | None=None, verbose: bool =False) -> int:
    if not remaining_line:
        if verbose:
            print(f"final test pattern: {test_pattern}, adding {len(test_pattern)} to total")
        return len(test_pattern)
    if temp_pattern is not None:
        local_pattern = temp_pattern
        if verbose:
            print(f"testing pattern: {local_pattern} on remaining line: {remaining_line}")
    else:
        local_pattern = test_pattern
        if verbose:
            print(f"testing pattern: {local_pattern} on remaining line: {remaining_line}")
    temp_pattern = ""
    for i in range(min(len(local_pattern), len(remaining_line))):
        if local_pattern[i] == "?":
            if remaining_line[i] != "?":
                temp_pattern += remaining_line[i]
                if verbose:
                    print(f"working pattern: {temp_pattern}")
            else:
                temp_pattern += "?"
                if verbose:
                    print(f"working pattern: {temp_pattern}")
        elif remaining_line[i] == "?":
            temp_pattern += local_pattern[i]
            if verbose:
                print(f"working pattern: {temp_pattern}")
        elif local_pattern[i] == remaining_line[i]:
            temp_pattern += local_pattern[i]
            if verbose:
                print(f"working pattern: {temp_pattern}")
        else:
            if verbose:
                print(f"mismatch found: local_pattern[{i}] = {local_pattern[i]}, remaining_line[{i}] = {remaining_line[i]}")
                print(f"trying to extend test_pattern by 1")
            return recursive_helper(test_pattern + source_of_truth[level], source_of_truth[level+1:], source_of_truth, level+1, verbose=verbose)
    if verbose:
        print("either entire pattern matched or remaining line all used, moving to next segment")
    return recursive_helper(test_pattern, remaining_line[min(len(test_pattern), len(remaining_line)):], source_of_truth, level, temp_pattern, verbose=verbose)





if __name__ == "__main__":
    main()



def find_min_instructions(barcode: str) -> int:
    n = len(barcode)
    for length in range(1, n + 1):
        valid = True
        for offset in range(length):
            # Collect all known colors that fall at this phase:
            colors = {barcode[i] for i in range(offset, n, length) if barcode[i] != "?"}
            if len(colors) > 1:
                valid = False
                break
        if valid:
            return length
    return n

def main():
    with open("input.txt") as f:
        data = f.read()
    total = 0
    for line in data.splitlines():
        total += find_min_instructions(line)
    print(f"total instructions: {total}")
    long_string = "".join(data.splitlines())
    one_code = find_min_instructions(long_string)
    print(f"smallest length repeating pattern for one long string {one_code}")

main()
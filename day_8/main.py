def main():
    seed = "cnksbfmp"
    output = ""
    start = 1315
    pass_length = 16
    n = 1 
    length = len(seed)
    while length <= start + pass_length:
        length += n
        n += 1
    n -= 1
    for i in range(start - 1, start - 1 + pass_length):
        prevlength = length
        prevn = n
        while i > len(seed) - 1:
            prevlength -= prevn
            prevn -= 1
            if i < prevlength:
                continue
            offset = i - prevlength
            i = 2 * prevn - offset
        output += seed[i]
    print(output)

if __name__ == "__main__":
    main()
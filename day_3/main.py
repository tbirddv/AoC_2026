def main():
    with open("input.txt") as f:
        data = f.readlines()
    found_trees = [[i for i, c in enumerate(line) if c == "#"] for line in data]
    print(found_trees)
    squares = 0
    for i in range(len(found_trees)):
        for j in range(len(found_trees[i])):
            subsequent_trees = found_trees[i][j+1:]
            for tree in subsequent_trees:
                distance = tree - found_trees[i][j]
                try:
                    if found_trees[i][j] in found_trees[i + distance] and tree in found_trees[i + distance]:
                        squares += 1
                except IndexError:
                    pass
            subsequent_trees_on_subsequent_lines = [[tree for tree in row if tree > found_trees[i][j]] for row in found_trees[i+1:]]
            for k in range(len(subsequent_trees_on_subsequent_lines)):
                for tree in subsequent_trees_on_subsequent_lines[k]:
                    horizontal_distance = tree - found_trees[i][j]
                    try:
                        if found_trees[i][j] - (k + 1) in found_trees[i + horizontal_distance] and tree - (k + 1) in found_trees[i + k + 1 + horizontal_distance]:
                            squares += 1
                    except IndexError:
                        pass
    print(squares)


if __name__ == "__main__":
    main()
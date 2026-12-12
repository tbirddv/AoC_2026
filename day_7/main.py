import re
from collections import deque
from sympy import symbols, Eq, solve

def re_helper(target, line):
    if re.findall(r"^" + target + r" is (.*?) from (.*?)\n", line, re.M):
        found = re.findall(r"^" + target + r" is (.*?) from (.*?)\n", line, re.M)[0]
        return [found[1]]
    if re.findall(r"^" + target + r" is between (.*?) and (.*?)\n", line, re.M):
        found = re.findall(r"^" + target + r" is between (.*?) and (.*?)\n", line, re.M)[0]
        return[found[0], found[1]]
    if re.findall(r"^(.*?) is between (.*?) and " + target + r"\n", line, re.M):
        found = re.findall(r"^(.*?) is between (.*?) and " + target + r"\n", line, re.M)[0]
        return [found[0], found[1]]
    if re.findall(r"^(.*?) is (.*?) from " + target + r"\n", line, re.M):
        found = re.findall(r"^(.*?) is (.*?) from " + target + r"\n", line, re.M)[0]
        return [found[0]]
    if re.findall(r"^(.*?) is between " + target + r" and (.*?)\n", line, re.M):
        found = re.findall(r"^(.*?) is between " + target + r" and (.*?)\n", line, re.M)[0]
        return [found[0], found[1]]
    return []
    

def main():
    locations: dict[str, tuple[int, int]] = {}
    with open("input.txt") as f:
        data = f.readlines()
    target = "X"
    first_line = ""
    for i, line in enumerate(data):
        if line.startswith(f"{target} "):
            first_line = line
            break
    visited_lines = {first_line,}
    visited = [target]
    initial_to_visit = re_helper(target, first_line)
    to_visit = deque(re_helper(target, first_line))
    while len(to_visit) > 0:
        local_target = to_visit.popleft()
        lines_found = 0
        for i in range(len(data)):
            if data[i].startswith(f"{local_target} ") or data[i].endswith(f" {local_target}\n") or f" {local_target} " in data[i]:
                lines_found += 1
                line = data[i]
                visited_lines.add(line)
                potential_targets = re_helper(local_target, line)
                for found_target in potential_targets:
                    if str(found_target) in visited or str(found_target) in to_visit:
                        pass
                    else:
                        to_visit.append(str(found_target))
        visited.append(local_target)
    x_vars = {f"{location}": symbols(f"{location}") for location in visited}
    y_vars = {f"{location}": symbols(f"{location}") for location in visited}
    x_eqs = []
    y_eqs = []
    for line in visited_lines:
        if re.findall(r"(.*?) is at (.*?)\n", line):
            location, coordinates = re.findall(r"(.*?) is at (.*?)\n", line)[0]
            x, y = map(int, coordinates.strip().split(","))
            x_eqs.append(Eq(x_vars[location], x))
            y_eqs.append(Eq(y_vars[location], y))
    from_lines = set(line for line in visited_lines if re.findall(r"(.*?) is (.*?) from (.*?)\n", line))
    between_lines = set(line for line in visited_lines if re.findall(r"(.*?) is between (.*?) and (.*?)\n", line))
    for line in from_lines:
            first, coordinates, second = re.findall(r"(.*?) is (.*?) from (.*?)\n", line)[0]
            x, y = map(int, coordinates.strip().split(","))
            x_eqs.append(Eq(x_vars[first], x_vars[second] + x))
            y_eqs.append(Eq(y_vars[first], y_vars[second] + y))
    for line in between_lines:
        first, second, third = re.findall(r"(.*?) is between (.*?) and (.*?)\n", line)[0]
        x_eqs.append(Eq(2 * x_vars[first], x_vars[second] + x_vars[third]))
        y_eqs.append(Eq(2 * y_vars[first], y_vars[second] + y_vars[third]))
    x = solve(x_eqs, list(x_vars.values()), dict=True)
    y = solve(y_eqs, list(y_vars.values()), dict=True)
    print(x[0][x_vars["X"]])
    print(y[0][y_vars["X"]])
        

if __name__ == "__main__":
    main()
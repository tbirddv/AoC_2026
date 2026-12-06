def generate_connections() -> dict[str, set[str]]:
    connections = {}
    with open("input.txt") as f:
        for line in f:
            a, b = line.strip().split("-")
            if a not in connections:
                connections[a] = set()
            for node in b.split(","):
                if node not in connections:
                    connections[node] = set()
                connections[a].add(node)
                connections[node].add(a)
    return connections

def build_map(connections: dict[str, set[str]]) -> list[list[str]]:
    #find first node with two connections (starting point)
    start_node = None
    for node, neighbors in connections.items():
        if len(neighbors) == 2:
            start_node = node
            break
    if start_node is None:
        return []

    #build map starting from start_node
    result = [[start_node]]
    visited = {start_node}
    first_neighbor = connections[start_node].pop()
    remaining_neighbor = list(connections[start_node])
    result[0].append(first_neighbor)
    visited.add(first_neighbor)
    result.append(remaining_neighbor)
    visited.add(remaining_neighbor[0])
    all_visited = False
    current_level = 0
    while not all_visited:
        line_incomplete = True
        current_index = 1
        while line_incomplete:
            active_node = result[current_level][current_index]
            next_level_node = result[current_level + 1][-1]
            common_neighbor = connections[active_node].intersection(connections[next_level_node]).difference(visited)
            result[current_level + 1].extend(list(common_neighbor))
            visited.update(common_neighbor)
            remaining_neighbors_on_active = connections[active_node].difference(visited)
            if current_level == 0 and remaining_neighbors_on_active:
                result[current_level].append(remaining_neighbors_on_active.pop())
                visited.add(result[current_level][-1])
            else:
                if len(result[current_level+1]) == len(connections.keys()) ** 0.5:
                    line_incomplete = False
            current_index += 1
        potential_next_level = connections[result[current_level + 1][0]].difference(visited)
        if potential_next_level:
            result.append([potential_next_level.pop()])
            visited.update(result[-1])
            current_level += 1
        else:
            all_visited = True
    return result

def rotate_map_clockwise(map: list[list[str]]) -> list[list[str]]:
    if not map:
        return []
    rows = len(map)
    cols = len(map[0])
    rotated = [[None for _ in range(rows)] for _ in range(cols)]
    for r in range(rows):
        for c in range(cols):
            rotated[c][rows - 1 - r] = map[r][c]
    return rotated
        
   
    

def main():
    connections = generate_connections()
    map_result = build_map(connections)
    for line in map_result:
        print(line)
    middle_row = len(map_result) // 2
    middle_col = len(map_result[middle_row]) // 2
    print(map_result[middle_row])
    print(map_result[middle_row][middle_col])

    needed_coordinates = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    needed_1_2_distance = ((needed_coordinates["1"][0] - needed_coordinates["2"][0]), (needed_coordinates["1"][1] - needed_coordinates["2"][1]))
    needed_1_3_distance = ((needed_coordinates["1"][0] - needed_coordinates["3"][0]), (needed_coordinates["1"][1] - needed_coordinates["3"][1]))
    needed_2_3_distance = ((needed_coordinates["2"][0] - needed_coordinates["3"][0]), (needed_coordinates["2"][1] - needed_coordinates["3"][1]))
    
    local_1_coordinates = None
    local_2_coordinates = None
    local_3_coordinates = None
    for i, row in enumerate(map_result):
        if "1" in row:
            local_1_coordinates = (i, row.index("1"))
        if "2" in row:
            local_2_coordinates = (i, row.index("2"))
        if "3" in row:
            local_3_coordinates = (i, row.index("3"))
    local_1_2_distance = (local_1_coordinates[0] - local_2_coordinates[0], local_1_coordinates[1] - local_2_coordinates[1])
    local_1_3_distance = (local_1_coordinates[0] - local_3_coordinates[0], local_1_coordinates[1] - local_3_coordinates[1])
    local_2_3_distance = (local_2_coordinates[0] - local_3_coordinates[0], local_2_coordinates[1] - local_3_coordinates[1])
    Match = False
    i = 0
    while not Match and i < 5:
        if local_1_2_distance == needed_1_2_distance and local_1_3_distance == needed_1_3_distance and local_2_3_distance == needed_2_3_distance:
            Match = True
        else:
            map_result = rotate_map_clockwise(map_result)
            i += 1
            for i, row in enumerate(map_result):
                if "1" in row:
                    local_1_coordinates = (i, row.index("1"))
                if "2" in row:
                    local_2_coordinates = (i, row.index("2"))
                if "3" in row:
                    local_3_coordinates = (i, row.index("3"))
            local_1_2_distance = (local_1_coordinates[0] - local_2_coordinates[0], local_1_coordinates[1] - local_2_coordinates[1])
            local_1_3_distance = (local_1_coordinates[0] - local_3_coordinates[0], local_1_coordinates[1] - local_3_coordinates[1])
            local_2_3_distance = (local_2_coordinates[0] - local_3_coordinates[0], local_2_coordinates[1] - local_3_coordinates[1])
            if i == 4 and not Match:
                print("No match found after 4 rotations.")
    local_2026_coordinates = None
    for i, row in enumerate(map_result):
        if "2026" in row:
            local_2026_coordinates = (i, row.index("2026"))
    print(local_2026_coordinates)
    print(local_1_coordinates)
    print(local_2_coordinates)
    print(local_3_coordinates)
    local_1_2026_distance = (local_1_coordinates[0] - local_2026_coordinates[0], local_1_coordinates[1] - local_2026_coordinates[1])
    print(local_1_2026_distance)

if __name__ == "__main__":
    main()
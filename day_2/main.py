distances = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

#OOP approach
class Robot:
    COLOR_MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    def __init__(self, position: str = "r"):
        self.position = position
        self.distance_travelled = 0

    def move_to(self, target: str) -> None:
        curr = self.COLOR_MAP[self.position]
        nxt = self.COLOR_MAP[target]
        self.distance_travelled += (nxt - curr) % 6 or 6
        self.position = target

def main():
    with open("input.txt") as f:
        robot_path = f.read()
    robot = Robot("r")
    for color in robot_path:
        robot.move_to(color)
    print(robot.distance_travelled)

if __name__ == "__main__":
    main()
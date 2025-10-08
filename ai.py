def water_jug_problem(capacity_x, capacity_y, target):
    jug_x = 0
    jug_y = 0

    while jug_x != target and jug_y != target:
        print(f"Jug X: {jug_x}L, Jug Y: {jug_y}L")

        if jug_x == 0:
            jug_x = capacity_x
            print("Fill Jug X")

        elif jug_x > 0 and jug_y < capacity_y:
            transfer = min(jug_x, capacity_y - jug_y)
            jug_x -= transfer
            jug_y += transfer
            print("Transfer from Jug X to Jug Y")

        elif jug_y == capacity_y:
            jug_y = 0
            print("Empty Jug Y")

    print(f"Jug X: {jug_x}L, Jug Y: {jug_y}L")
    print("Solution Found!")

def main():
    capacity_x = 4
    capacity_y = 3
    target = 2

    print("Solving Water Jug Problem:")
    water_jug_problem(capacity_x, capacity_y, target)

if __name__ == '__main__':
    main()

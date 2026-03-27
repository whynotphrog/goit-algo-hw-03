def hanoi(n, source, target, auxiliary, state):
    if n == 1:
        disk = state[source].pop()
        state[target].append(disk)

        print(f"Move disk from {source} to {target}: {disk}")
        print(f"State: {state}")
        return

    hanoi(n - 1, source, auxiliary, target, state)

    disk = state[source].pop()
    state[target].append(disk)

    print(f"Move disk from {source} to {target}: {disk}")
    print(f"State: {state}")

    hanoi(n - 1, auxiliary, target, source, state)


if __name__ == "__main__":
    n = int(input("Enter number of disks: "))

    state = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": []
    }

    print(f"Start: {state}")
    hanoi(n, "A", "C", "B", state)
    print(f"End: {state}")
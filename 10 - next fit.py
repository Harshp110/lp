def next_fit(blocks, processes):
    allocation = [-1] * len(processes)
    memory = blocks[:]
    start_idx = 0

    for i, process in enumerate(processes):
        count = 0
        j = start_idx
        while count < len(memory):
            if memory[j] >= process:
                allocation[i] = j
                memory[j] -= process
                start_idx = j
                break
            j = (j + 1) % len(memory)
            count += 1
    return allocation, memory


def print_allocation(processes, allocation, memory, blocks):
    print("Process No. | Process Size | Block Allocated | Remaining Fragment")
    for i, block in enumerate(allocation):
        if block != -1:
            remaining = memory[block]
            print(f"{i+1:<11} | {processes[i]:<12} | {block+1:<15} | {remaining}")
        else:
            print(f"{i+1:<11} | {processes[i]:<12} | Not Allocated   | -")


if __name__ == "__main__":
    blocks = list(map(int, input("Enter memory block sizes (space separated): ").strip().split()))
    processes = list(map(int, input("Enter process sizes (space separated): ").strip().split()))

    allocation, memory = next_fit(blocks, processes)
    print("\n--- Next Fit Allocation ---")
    print_allocation(processes, allocation, memory, blocks)

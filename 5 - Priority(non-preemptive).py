# priority_super_easy.py

n = int(input("Enter number of processes: "))
processes = []

for i in range(n):
    pid = f"P{i+1}"
    bt = int(input(f"Burst time for {pid}: "))
    pr = int(input(f"Priority for {pid} (smaller = higher): "))
    processes.append([pid, bt, pr])

# Sort by priority (smaller = higher)
processes.sort(key=lambda x: x[2])

time = 0
print("\n--- Gantt Chart ---")
for p in processes:
    print(f"{time} -> {time + p[1]} : {p[0]}")
    time += p[1]

print(f"\nAll processes completed at time {time}.")

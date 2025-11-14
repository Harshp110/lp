# rr_super_easy.py
# Easiest Round Robin Scheduling Code

n = int(input("Enter number of processes: "))
processes = []
for i in range(n):
    bt = int(input(f"Burst time for P{i+1}: "))
    processes.append([f"P{i+1}", bt])

q = int(input("Enter Time Quantum: "))

time = 0
done = False

print("\n--- Gantt Chart ---")
while not done:
    done = True
    for p in processes:
        if p[1] > 0:
            done = False
            if p[1] > q:
                print(f"{time} -> {time+q}: {p[0]}")
                time += q
                p[1] -= q
            else:
                print(f"{time} -> {time+p[1]}: {p[0]}")
                time += p[1]
                p[1] = 0

print(f"\nAll processes completed at time {time}.")

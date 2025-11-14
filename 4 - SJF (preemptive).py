# sjf_super_easy.py

n = int(input("Enter number of processes: "))
procs = []

for i in range(n):
    bt = int(input(f"Burst time for P{i+1}: "))
    at = int(input(f"Arrival time for P{i+1}: "))
    procs.append([f"P{i+1}", at, bt, bt])  # pid, arrival, burst, remaining

time = 0
done = 0
print("\n--- Gantt Chart ---")

while done < n:
    # find process with least remaining time that has arrived
    current = None
    shortest = 9999
    for p in procs:
        if p[1] <= time and p[3] > 0 and p[3] < shortest:
            shortest = p[3]
            current = p
    if not current:
        time += 1
        continue
    print(f"Time {time}-{time+1}: {current[0]}")
    current[3] -= 1
    time += 1
    if current[3] == 0:
        done += 1

print(f"\nAll processes completed at time {time}.")

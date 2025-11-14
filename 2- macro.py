# macro_demo_userinput.py
# Fully dynamic simple macro processor demo

# ---------- Step 1: Take Macro Definition from User ----------
print("Enter your macro definition (type 'MEND' when done):")

macro_def = []
while True:
    line = input().strip()
    if line.upper() == "MEND":
        break
    macro_def.append(line)

# Example input:
# MACRO INCR &X
# LOAD &X
# ADD ONE
# STORE &X
# MEND

# ---------- Step 2: Create MDT and MNT ----------
first_line = macro_def[0].split()
macro_name = first_line[1]         # e.g., INCR
MNT = {macro_name: 0}              # Macro Name Table
MDT = macro_def[1:]                # Macro Definition Table (excluding MACRO line)

# ---------- Step 3: Take Program Input ----------
print("\nEnter your program (type 'END' when done):")
program = []
while True:
    line = input().strip()
    program.append(line)
    if line.upper() == "END":
        break

# Example input:
# START
# INCR A
# INCR B
# END

# ---------- Step 4: Expand Program ----------
expanded = []
for line in program:
    parts = line.split()
    if parts and parts[0] in MNT:
        arg = parts[1] if len(parts) > 1 else ""
        for mline in MDT:
            expanded.append(mline.replace("&X", arg))
    else:
        expanded.append(line)

# ---------- Step 5: Display Results ----------
print("\nOriginal Program:")
for l in program:
    print(" ", l)

print("\nExpanded Program:")
for l in expanded:
    print(" ", l)

print("\n--- Macro Name Table (MNT) ---")
print("Macro Name | MDT Index")
print("-----------------------")
for name, index in MNT.items():
    print(f"{name:<11} | {index}")

print("\n--- Macro Definition Table (MDT) ---")
print("Index | Definition")
print("------------------------")
for i, line in enumerate(MDT):
    print(f"{i:<5} | {line}")

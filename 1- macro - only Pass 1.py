# Tiny Pass-I Macro Processor

mnt, mdt, pntab = {}, [], {}
print("Enter program (END to stop):")
code = []
while True:
    l = input()
    if l.upper() == "END": break
    code.append(l)

i = 0
while i < len(code):
    if code[i].upper() == "MACRO":
        i += 1
        head = code[i].split()
        name = head[0]
        params = head[1].replace("&", "").split(",")
        mnt[name] = len(mdt)
        pntab[name] = params
        i += 1
        while code[i].upper() != "MEND":
            line = code[i]
            for n, p in enumerate(params, 1):
                line = line.replace("&"+p, f"#{n}")
            mdt.append(line)
            i += 1
        mdt.append("MEND")
    i += 1

print("\nMNT:", mnt)
print("PNTAB:", pntab)
print("MDT:")
for j, l in enumerate(mdt): print(j, l)

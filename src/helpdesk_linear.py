closed = int(input("Closed 0/1: "))
elapsed = int(input("Elapsed minutes: "))
limit = int(input("SLA minutes: "))
line = int(input("Support line 1..3: "))
if closed == 1:
    result = line
else:
    if elapsed > limit:
        if line < 3:
            result = line + 1
        else:
            result = line
    else:
        result = line
print(result)

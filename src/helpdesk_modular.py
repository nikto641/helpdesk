def next_line(line):
    if line < 3:
        return line + 1
    else:
        return line


def check_deadline(elapsed, limit, line):
    if elapsed > limit:
        return next_line(line)
    else:
        return line


def route(closed, elapsed, limit, line):
    if closed == 1:
        return line
    else:
        return check_deadline(elapsed, limit, line)


closed = int(input("Closed 0/1: "))
elapsed = int(input("Elapsed minutes: "))
limit = int(input("SLA minutes: "))
line = int(input("Support line 1..3: "))
result = route(closed, elapsed, limit, line)
print(result)

solutions = []

for h in range(1, 10):
    for o in range(10):
        if o == h:
            continue
        for d in range(10):
            if d in (h, o):
                continue

            hod = 100*h + 10*o + d
            mat = hod * 3

            if mat < 1000:
                m = mat // 100
                a = (mat // 10) % 10
                t = mat % 10

                if len({h, o, d, m, a, t}) == 6 and m != 0:
                    solutions.append((hod, mat))

solutions.sort()

for hod, mat in solutions:
    print(f"{hod}+{hod}+{hod}={mat}")

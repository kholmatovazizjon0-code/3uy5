n = int(input("n ni kiriting: "))
s = [int(input(f"{i + 1}-son: ")) for i in range(n)]

if len(s) != len(set(s)):
    takror = sorted({x for x in s if s.count(x) > 1})
    print("takrorlanuvchi son bor")
    print("takrorlangan sonlar:", *takror)
else:
    print("takrorlanuvchi son yo'q")
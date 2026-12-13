gap1 = input("1-gapni kiriting: ")
gap2 = input("2-gapni kiriting: ")

sozlar1 = set(gap1.lower().split())
sozlar2 = set(gap2.lower().split())

farq = sozlar1 ^ sozlar2

print("faqat bitta gapda uchraydigan so'zlar:", *sorted(farq))
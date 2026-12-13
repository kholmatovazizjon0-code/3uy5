gap = input("gapni kiriting: ").lower()

unlilar = {"a", "e", "i", "o", "u"}
ishlatilgan = set(gap) & unlilar
ishlatilmagan = unlilar - set(gap)

print("har xil unlilar soni:", len(ishlatilgan))
print("ishlatilmagan unlilar:", *sorted(ishlatilmagan))
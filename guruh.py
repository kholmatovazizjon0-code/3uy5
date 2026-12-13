n1 = int(input("1-guruhda nechta talaba: "))
guruh1 = {input(f"1-guruh, {i + 1}-talaba: ") for i in range(n1)}

n2 = int(input("2-guruhda nechta talaba: "))
guruh2 = {input(f"2-guruh, {i + 1}-talaba: ") for i in range(n2)}

ikkalasida = guruh1 & guruh2
faqat_birinchi = guruh1 - guruh2
jami = guruh1 | guruh2

print("ikkala guruhda ham o'qiydiganlar:", *sorted(ikkalasida))
print("faqat 1-guruhdagilar:", *sorted(faqat_birinchi))
print("jami noyob talabalar soni:", len(jami))
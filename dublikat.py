royxat = [3, 1, 3, 2, 1]

korilgan = set()
natija = []

for x in royxat:
    if x not in korilgan:
        korilgan.add(x)
        natija.append(x)

print(natija)
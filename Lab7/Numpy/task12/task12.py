import numpy as np

table = np.genfromtxt('ABBREV.csv', delimiter=';', dtype=None, names=True, encoding="utf8")

# самый калорийный (последний по названию при равенстве)
max_calories = np.max(table['Energ_Kcal'])
calorie_candidates = table[table['Energ_Kcal'] == max_calories]
most_caloric = max(calorie_candidates['Shrt_Desc'], key=lambda x: x.lower())

# самый полезный по сахару (минимальный сахар, первый по названию)
min_sugar = np.min(table['Sugar_Tot_g'])
sugar_candidates = table[table['Sugar_Tot_g'] == min_sugar]
healthiest_sugar = min(sugar_candidates['Shrt_Desc'], key=lambda x: x.lower())

# самый протеиновый (максимальный белок, младший по названию)
max_protein = np.max(table['Protein_g'])
protein_candidates = table[table['Protein_g'] == max_protein]
most_protein = min(protein_candidates['Shrt_Desc'], key=lambda x: x.lower())

# самый богатый витамином C (максимальный, точно один)
max_vitC = np.max(table['Vit_C_mg'])
vitC_product = table[table['Vit_C_mg'] == max_vitC]['Shrt_Desc'][0]

print(most_caloric, healthiest_sugar, most_protein, vitC_product, sep="\n")
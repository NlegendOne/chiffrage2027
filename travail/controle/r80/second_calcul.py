# Mesure 1 : AAH au niveau du SMIC net du candidat
smic_cible = 1700.00      # plan Abolir la pauvrete
aah_max = 1041.59         # page officielle, depuis le 01/04/2026
n_aah = 1_397_800         # DREES MS2025, fin 2024 (1 397,8 milliers)
delta = smic_cible - aah_max
cout_aah = n_aah * delta * 12 / 1e9
print(f"AAH delta mensuel {delta:.2f} EUR, annuel {delta*12:.2f} EUR, cout stock {cout_aah:.4f} Md")
print(f"plafond annuel actuel {aah_max*12:.2f}, nouveau {smic_cible*12:.2f}")
# Mesure 2 : conge d'accueil 20 semaines par parent
mat, pat = 3.2, 0.7       # Md EUR 2023, CR AN 15/10/2025
rec_m, rec_p = 0.93, 0.71 # 2021
d_m = 16*7; d_p = 25; d_new = 20*7
m_lo = mat*(d_new/d_m - 1); m_hi = mat*(d_new/d_m/rec_m - 1)
p_lo = pat*(d_new/d_p - 1); p_hi = pat*(d_new/d_p/rec_p - 1)
print(f"meres: {m_lo:.4f} a {m_hi:.4f}")
print(f"seconds parents: {p_lo:.4f} a {p_hi:.4f}")
print(f"total: {m_lo+p_lo:.4f} a {m_hi+p_hi:.4f}")
print(f"cout par semaine mere {mat/16:.4f}, rapporteur 0,4/2 = {0.4/2}")

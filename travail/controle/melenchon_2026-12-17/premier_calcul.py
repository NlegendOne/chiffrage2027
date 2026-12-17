# Premier calcul de la production (17/12/2026), lectures du registre A-2026-12-17-06 et 08.
part6 = 621_221 / 2_507_473
h_col = 100_994 * (1 - part6) * 1
h_segpa = 5_953 * (1 - part6) * 1
h_lgt = 41_102 * 2
for h_lp_par_classe, nom in ((1, 'retenu'), (1.5, 'autre hypothèse')):
    h_lp = 28_624 * h_lp_par_classe
    total = h_col + h_segpa + h_lgt + h_lp
    postes = total / 17
    cout = postes * 59_700
    print(f"EPS {nom}: part 6e {part6:.6f} ; heures collège {h_col:.1f}, Segpa {h_segpa:.1f}, LGT {h_lgt}, LP {h_lp} ; total {total:.1f} h ; postes {postes:.1f} ; coût {cout:,.0f} € = {cout/1e9:.3f} Md€")
for c, nom in ((32_335, 'retenu'), (59_700, 'autre hypothèse')):
    e = 1_125.58 * c + 1_160_000
    print(f"Concordat {nom}: {1_125.58} x {c} + 1 160 000 = {e:,.0f} € = {e/1e9:.3f} Md€")

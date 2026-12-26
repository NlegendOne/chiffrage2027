/* Moteur du simulateur « Et pour moi ? » : portage ligne à ligne de moteur.py.
   Barèmes : baremes_2026.md. Statique, année pleine, sans effet sur l'emploi ni sur les prix. */
(function (root) {
"use strict";
const INF = Infinity;
const P = {
  smic_h: 12.51, smic_net: 1501.94, smic_brut: 1897.35, pss: 4005.0, pass: 48060.0, inflation: 0.018, sal_moyen: 2733.0,
  csg_act: 0.092, csg_ded: 0.068, csg_nd: 0.024, crds: 0.005,
  tranches: [[11600, 0.0], [29579, 0.11], [84577, 0.30], [181917, 0.41], [INF, 0.45]],
  qf_plaf: 1807.0, decote: {1: [897.0, 1982.0], 2: [1483.0, 3277.0]}, decote_taux: 0.4525, recouv: 61.0,
  abt_sal: [509.0, 14555.0], abt_pens: [454.0, 4439.0], abt_age: [[17670.0, 2822.0], [28430.0, 1411.0]],
  ria_plafond: 1833.0, ria_taux: 0.30, ria_socle: 300.0,
  pa_mf: 638.28, pa_taux: 0.5985, bonif_max: 240.63, bonif_bas: 59, bonif_haut: 138, pa_min: 15.0,
  af: {2: [152.25, 76.13, 38.06, 79980.0, 106604.0], 3: [347.32, 173.66, 86.83, 86644.0, 113268.0]},
  csg_pens_seuils: [[13048.0, 3484.0], [17057.0, 4555.0], [26472.0, 7066.0]],
  csg_pens_taux: [[0.0, 0.0], [0.043, 0.038], [0.074, 0.042], [0.091, 0.059]],
  accise: {gazole: 0.6075, sp95e10: 0.6702}, prix_carb: {gazole: 2.06, sp95e10: 1.94}, carb_taxes: 610.0,
  logt_htva: 1872.0, part_elec_gaz: 1549.0 / 1851.0,
  dmtg: [[8072, .05], [12109, .10], [15932, .15], [552324, .20], [902838, .30], [1805677, .40], [INF, .45]],
  cantine_jours: 144, cantine_prix: 3.80
};

function bareme(r, tr) {
  let impot = 0.0, bas = 0.0;
  for (const [haut, t] of tr) { if (r > bas) impot += (Math.min(r, haut) - bas) * t; bas = haut; }
  return impot;
}
function parts_de(couple, enfants, qf_enfants, part2) {
  let p = couple ? 2.0 : 1.0;
  if (qf_enfants === undefined || qf_enfants) {
    p += 0.5 * Math.min(enfants, 2) + 1.0 * Math.max(enfants - 2, 0);
    if (part2 && enfants >= 2) p += 0.5;
  }
  return p;
}
function impot(rni, parts, couple, p) {
  const n0 = couple ? 2.0 : 1.0;
  let brut = Math.max(bareme(rni / parts, p.tranches) * parts, bareme(rni / n0, p.tranches) * n0 - p.qf_plaf * 2 * (parts - n0));
  const [forfait, seuil] = p.decote[couple ? 2 : 1];
  if (brut < seuil) brut = Math.max(0.0, brut - (forfait - p.decote_taux * brut));
  return brut >= p.recouv ? brut : 0.0;
}
function abt10(x, lo, hi) { return x > 0 ? Math.min(Math.max(x * 0.10, lo), hi, x) : 0.0; }

function sal_net_de_brut(b, cadre, p) {
  const pss = p.pss;
  const t1 = Math.min(b, pss), t2 = Math.min(Math.max(b - pss, 0.0), 7 * pss);
  let cot = 0.069 * t1 + 0.004 * b + 0.0315 * t1 + 0.0864 * t2 + 0.0086 * t1 + 0.0108 * t2;
  if (b > pss) cot += 0.0014 * b;
  if (cadre) cot += 0.00024 * Math.min(b, 4 * pss);
  const s = 0.9825 * Math.min(b, 4 * pss) + Math.max(b - 4 * pss, 0.0);
  return [b - cot - (p.csg_act + p.crds) * s, s];
}
function sal_brut_de_net(n, cadre, p) {
  let lo, hi;
  if (sal_net_de_brut(p.pss, cadre, p)[0] >= n) { lo = Math.min(n, p.pss); hi = p.pss; }
  else { lo = p.pss; hi = Math.max(n * 2.0, p.pss * 2.0); }
  for (let i = 0; i < 200; i++) {
    const mid = (lo + hi) / 2;
    if (sal_net_de_brut(mid, cadre, p)[0] < n) lo = mid; else hi = mid;
    if (hi - lo < 1e-9) break;
  }
  return (lo + hi) / 2;
}
function salarie(n, cadre, p) {
  const b = sal_brut_de_net(n, cadre, p);
  const s = sal_net_de_brut(b, cadre, p)[1];
  return {net: n, imp: n + (p.csg_nd + p.crds) * s, s: s, brut: b};
}
// Glucksmann (simulateur du candidat, lu le 28/11/2026 ; décision A3) : SMIC à 2 040,65 € brut ; jusqu'à 4 000 € net avant mesure,
// part de 6,8 % de la CSG remplacée par un barème par tranches ; au-delà, rien. Part restant déductible (lecture de l'auteur).
const GL_SMIC_BRUT = 2040.65;
const GL_SEUILS = [1.4, 1.6, 2.0, 2.2, 2.6, 3.0].map(k => k * 0.9825 * 22404.2 / 12);
const GL_TAUX = [0.026, 0.081, 0.091, 0.091, 0.093, 0.093];
function glucks_sal(n, cadre, p) {
  const b = Math.max(salarie(n, cadre, p).brut, GL_SMIC_BRUT);
  const [net0, s] = sal_net_de_brut(b, cadre, p);
  if (n > 4000.0) return [net0, net0 + (p.csg_nd + p.crds) * s];
  let l = 0.0, lo = 0.0;
  for (let i = 0; i < GL_SEUILS.length; i++) { l += Math.max(0.0, Math.min(s, GL_SEUILS[i]) - lo) * GL_TAUX[i]; lo = GL_SEUILS[i]; }
  l += Math.max(0.0, s - GL_SEUILS[GL_SEUILS.length - 1]) * GL_TAUX[GL_TAUX.length - 1];
  const net1 = net0 + Math.max(0.0, p.csg_ded * s - l);
  return [net1, net1 + (p.csg_nd + p.crds) * s];
}
function lin(x, x0, x1, y0, y1) { return y0 + (y1 - y0) * (x - x0) / (x1 - x0); }
function tns(r, p) {
  const pas = p.pass, a = 0.74 * r, x = a / pas;
  let tm;
  if (x < 0.2) tm = 0.0;
  else if (x < 0.4) tm = lin(x, 0.2, 0.4, 0.0, 0.015);
  else if (x < 0.6) tm = lin(x, 0.4, 0.6, 0.015, 0.04);
  else if (x < 1.1) tm = lin(x, 0.6, 1.1, 0.04, 0.065);
  else if (x < 2.0) tm = lin(x, 1.1, 2.0, 0.065, 0.077);
  else tm = lin(Math.min(x, 3.0), 2.0, 3.0, 0.077, 0.085);
  let ta;
  if (x <= 1.1) ta = 0.0; else if (x < 1.4) ta = lin(x, 1.1, 1.4, 0.0, 0.031); else ta = 0.031;
  let cot = tm * a + ta * a;
  cot += a >= 0.4 * pas ? 0.005 * a : 0.0;
  cot += 0.1787 * Math.min(a, pas) + 0.0072 * Math.max(a - pas, 0.0);
  cot += 0.081 * Math.min(a, pas) + 0.091 * Math.min(Math.max(a - pas, 0.0), 3 * pas);
  cot += 0.013 * Math.min(a, pas);
  cot += 0.0025 * pas;
  const csg = p.csg_act * a, crds = p.crds * a;
  return {a: a, cot: cot, dispo: r - cot - csg - crds, imp: r - cot - p.csg_ded * a};
}
function bonif(r, p) {
  const lo = p.bonif_bas * p.smic_h, hi = p.bonif_haut * p.smic_h;
  if (r <= lo) return 0.0;
  if (r >= hi) return p.bonif_max;
  return p.bonif_max * (r - lo) / (hi - lo);
}
function coef_pa(couple, enfants) { return (couple ? 1.5 : 1.0) + 0.3 * Math.min(enfants, 2) + 0.4 * Math.max(enfants - 2, 0); }
function prime_avant_crds(revenus, couple, enfants, autres, p) {   // autres : prestations avant CRDS ; seuil testé avant CRDS
  const mf = p.pa_mf * coef_pa(couple, enfants);
  let tot = 0, b = 0;
  for (const r of revenus) { tot += r; if (r > 0) b += bonif(r, p); }
  const pa = mf + p.pa_taux * tot + b - Math.max(mf, tot + autres);
  return pa >= p.pa_min ? pa : 0.0;
}
function prime_activite(revenus, couple, enfants, autres, p) { return prime_avant_crds(revenus, couple, enfants, autres, p) * (1 - p.crds); }   // prime versée, nette de CRDS
function alloc_fam(enfants, rni, p) {
  if (enfants < 2) return 0.0;
  const [t1, t2, t3, s1, s2] = p.af[Math.min(enfants, 3)];
  if (rni <= s1) return t1;
  if (rni <= s2) return t2 + Math.max(0.0, (s1 + 12 * t2 - rni) / 12);
  return t3 + Math.max(0.0, (s2 + 12 * t3 - rni) / 12);
}
function taux_pension(rfr, parts, p) {
  const d = 2 * (parts - 1);
  for (let i = 0; i < p.csg_pens_seuils.length; i++) {
    const [s, inc] = p.csg_pens_seuils[i];
    if (rfr <= s + inc * d) return p.csg_pens_taux[i];
  }
  return p.csg_pens_taux[3];
}

// assiette de CSG supprimée pour un salarié : toute l'assiette (sans_csg), ou limitée par un salaire brut mensuel (csg_plaf : [limite, "plafond" ou "seuil"]) (R36, 05/12/2026)
function _base_csg(f, s) {
  if (f.sans_csg) return s;
  const cp = f.csg_plaf;
  if (!cp) return 0.0;
  const lim = 0.9825 * cp[0];
  return cp[1] === "plafond" ? Math.min(s, lim) : (s < lim ? s : 0.0);
}

function foyer(f, p) {
  const sit = f.situation, couple = f.couple, enf = f.enfants;
  const parts = parts_de(couple, enf, f.qf_enfants === undefined ? true : f.qf_enfants, !!f.part2);
  const revs = [f.r1, f.r2].filter(r => r > 0);
  const act_mens = [];
  let net = 0.0, rni, rfr, rni_af;
  const pers = [];
  if (sit === "salarie_non_cadre" || sit === "salarie_cadre") {
    const cadre = sit === "salarie_cadre";
    let rnc = 0.0;
    revs.forEach((n, i) => {
      const s = salarie(n, cadre, p);
      const dn = i < f.dnet.length ? f.dnet[i] : 0.0;
      const bc = _base_csg(f, s.s);
      let net_m = n + dn + p.csg_act * bc;
      let imp_m = s.imp + dn + p.csg_ded * bc;
      if (f.glucks) { const [n1, i1] = glucks_sal(n, cadre, p); net_m = n1 + dn; imp_m = i1 + dn; }
      const imp = imp_m * 12;
      pers.push(imp - abt10(imp, p.abt_sal[0], p.abt_sal[1]));
      rnc += pers[pers.length - 1];
      net += net_m * 12;
      act_mens.push(net_m);
    });
    rni = rnc; rfr = rni;
  } else if (sit === "independant") {
    let rnc = 0.0;
    for (const r of revs) {
      const t = tns(r, p);
      const d = t.dispo + (f.sans_csg ? p.csg_act * t.a : 0.0);
      const imp = t.imp + (f.sans_csg ? p.csg_ded * t.a : 0.0);
      net += d; rnc += imp; pers.push(imp); act_mens.push(imp / 12);
    }
    rni = rnc; rfr = rni;
  } else {
    const coef = f.pens_coef === undefined ? 1.0 : f.pens_coef;
    const pens = revs.map(r => 12 * r * coef);
    const calc = t => {
      const imps = pens.map(x => x * (1 - t[1]));
      let abt = 0.0;
      if (imps.length && !f.sans_abt10) { for (const x of imps) abt += Math.min(Math.max(0.1 * x, p.abt_pens[0]), x); abt = Math.min(abt, p.abt_pens[1]); }
      const rn = imps.reduce((a, b) => a + b, 0) - abt;
      let aa = 0.0;
      if (f.age65) {
        for (const [plaf, m] of p.abt_age) { if (rn <= plaf) { aa = m; break; } }
        if (couple) aa *= 2;
      }
      return [rn, rn - aa];
    };
    const tl = p.csg_pens_taux;
    let taux = tl[3];
    for (let i = 0; i < tl.length; i++) {
      if (tl.indexOf(taux_pension(calc(tl[i])[1], parts, p)) <= i) { taux = tl[i]; break; }
    }
    if (f.csg_pens_bas) {   // aucun taux stable : l'autre état, le taux qu'implique le revenu obtenu (lissage, année suivante)
      const bas = taux_pension(calc(taux)[1], parts, p);
      if (tl.indexOf(bas) < tl.indexOf(taux)) taux = bas;
    }
    const c = calc(taux);
    rni_af = c[0]; rfr = c[1];
    net = pens.reduce((a, x) => a + x * (1 - taux[0]), 0);
    rni = rfr;
  }
  // af_univ : allocations familiales sans modulation selon les ressources (Dupont-Aignan, registre du 10/12/2026, H3)
  let af_m = alloc_fam(enf, f.af_univ ? 0.0 : (rni_af === undefined ? rni : rni_af), p) * (f.af_coef === undefined ? 1.0 : f.af_coef);
  let af_res = af_m / (1 - p.crds);   // allocations avant CRDS dans les ressources de la prime
  if (f.af_override !== undefined && f.af_override !== null) af_m = af_res = f.af_override;
  let pa_m = f.ria ? act_mens.reduce((a, x) => a + Math.max(0.0, p.ria_taux * (p.ria_plafond - x)), 0.0) : (act_mens.length ? prime_activite(act_mens, couple, enf, af_res, f.smic_h ? Object.assign({}, p, {smic_h: f.smic_h}) : p) : 0.0);   // R61 : seuils de la bonification au SMIC horaire du candidat
  // R94 : seconde lecture, RIA Socle (300 € par mois) pour l'adulte sans revenu d'activité d'un foyer d'actifs (livret Travail, p. 23)
  if (f.ria && f.ria_socle && sit !== "retraite" && act_mens.length) pa_m += p.ria_socle * Math.max(0, (couple ? 2 : 1) - act_mens.length);
  let rni_ir = rni;
  if (f.exo30 && sit !== "retraite") {
    const cap = 4 * (f.exo30 === "limite" ? p.smic_brut : p.smic_net) * 12;
    const ys = f.young.filter((y, i) => [f.r1, f.r2][i] > 0);
    ys.forEach((y, i) => { if (y) { const r = pers[i]; rni_ir -= f.exo30 === "limite" ? Math.min(r, cap) : (r <= cap ? r : 0.0); } });
  }
  const ir = impot(rni_ir, parts, couple, f.qf_plaf ? Object.assign({}, p, {qf_plaf: f.qf_plaf}) : p);   // qf_plaf : plafond du candidat (H3)
  return {parts: parts, net: net, af: af_m * 12, pa: pa_m * 12, ir: ir, rni: rni, rfr: rfr,
          dispo: net + af_m * 12 + pa_m * 12 - ir, act_mens: act_mens};
}
function normalise(inp) {
  const couple = !!inp.couple, enf = parseInt(inp.enfants || 0, 10);
  return {situation: inp.situation, couple: couple, enfants: enf, moins3: !!inp.moins3 && enf > 0,
          r1: +inp.revenu1, r2: couple ? +(inp.revenu2 || 0) : 0.0, age65: !!inp.age65, dnet: [0.0, 0.0],
          young: [!!inp.moins30_1, !!inp.moins30_2 && couple]};
}
function variante(f, kw) { const g = Object.assign({}, f); g.dnet = f.dnet.slice(); return Object.assign(g, kw); }

function energie(inp, p) {
  const acc = p.accise[inp.carburant || "gazole"];
  const prix_ht = p.prix_carb[inp.carburant || "gazole"] / 1.2;
  const litres = +(inp.litres || 0), facture = +(inp.facture || 0);
  return {tva_carb: 0.145 * litres * prix_ht, tva_elec: 0.145 * facture / 1.2, accises: litres * acc / 3 * 1.2, carb40: litres * 0.40,
          tva_accise: 0.20 * acc * litres,   // Dupont-Aignan (H2) : TVA sur l'accise, calcul de l'auteur
          // Roussel (registre A-2026-12-21-09 et 10) : 30 % de la facture d'électricité et de gaz, chiffre du candidat ; carburant plafonné à 1,60 € le litre
          elec30: 0.30 * facture, carb160: litres * Math.max(0.0, p.prix_carb[inp.carburant || "gazole"] - 1.60),
          // registre A-2026-12-22-02 et 05 : carburant à 1,70 € le litre (Mélenchon) ; gaz 20 % moins cher, électricité divisée par deux (Dupont-Aignan)
          carb170: litres * Math.max(0.0, p.prix_carb[inp.carburant || "gazole"] - 1.70), fact20: 0.20 * facture, fact50: 0.50 * facture};
}
function prefill(carburant, p) {
  p = p || P;
  return {litres: Math.round(p.carb_taxes / p.accise[carburant]), facture: Math.round(p.logt_htva * p.part_elec_gaz * 1.2)};
}
// Lisnard (registre A-2026-12-17-23) : part de l'État dans l'accise sur l'électricité, gain direct le même pour tous les foyers ;
// deux lectures : calcul de l'auteur et chiffre du candidat (300 € par an)
const LISNARD_ACCISE_ELEC = (144.6e6 / 35035000.0) * 30.62 * (5.3 / 10.3) * 1.2;
const SAL = ["salarie_non_cadre", "salarie_cadre"];
function _smic(f, seuil, smic_h) {
  // R61 : smic_h, SMIC horaire brut du candidat, déplace les seuils de la bonification pour tous les foyers (jamais sous le SMIC horaire actuel)
  if (smic_h !== undefined) f = variante(f, {smic_h: smic_h});
  if (SAL.indexOf(f.situation) < 0) return f;
  return variante(f, {r1: f.r1 > 0 ? Math.max(f.r1, seuil) : 0.0, r2: f.r2 > 0 ? Math.max(f.r2, seuil) : 0.0});
}
const ID = g => g;
function mesures_scenarios(f, e, p) {
  const sal = SAL.indexOf(f.situation) >= 0, ret = f.situation === "retraite", enf = f.enfants;
  const cant = enf > 0 ? (enf - (f.moins3 ? 1 : 0)) * p.cantine_jours * p.cantine_prix : 0.0;
  const M = {};
  const h_net = net => p.smic_h * Math.max(1.0, net / p.smic_net), h_brut = brut => p.smic_h * Math.max(1.0, brut / p.smic_brut);
  M["melenchon"] = {
    smic: [g => _smic(g, 1700.0, h_net(1700.0))],
    af10: [g => variante(g, {af_coef: (g.af_coef === undefined ? 1.0 : g.af_coef) * 1.1})],
    cantine: [["direct", cant]],
    pensions10: ret ? [g => variante(g, {pens_coef: 1.1}), ID] : [ID],
    carburant: [["direct", e.carb170]]
  };
  M["ruffin"] = {smic: [g => _smic(g, 1600.0, h_net(1600.0))]};
  M["glucksmann"] = {smic: [g => SAL.indexOf(g.situation) >= 0 ? variante(g, {glucks: true, smic_h: h_brut(GL_SMIC_BRUT)}) : variante(g, {smic_h: h_brut(GL_SMIC_BRUT)})]};   // R30 : SMIC brut et CSG
  M["zemmour"] = {csg: [g => g.situation !== "retraite" ? variante(g, {sans_csg: true}) : g], carburants: [["direct", e.carb40]]};
  const act = f.situation !== "retraite" && f.young.some((y, i) => y && [f.r1, f.r2][i] > 0);
  M["le-pen"] = {tva_carburants: [["direct", e.tva_carb]], tva_elec_gaz: [["direct", e.tva_elec]],
    ir_moins30: act ? [g => variante(g, {exo30: "limite"}), g => variante(g, {exo30: "condition"})] : [ID],
    part_entiere: enf >= 2 ? [g => variante(g, {part2: true})] : [ID]};
  const pct = k => g => SAL.indexOf(g.situation) >= 0 ? variante(g, {dnet: [k * g.r1, k * g.r2]}) : g;
  let rf;
  if (enf === 0) rf = [ID];
  else {
    const ms = [240.0 * enf];
    if (enf >= 3 && 1000.0 > 240.0 * enf) ms.push(1000.0);
    rf = ms.map(m => g => variante(g, {af_override: m, qf_enfants: false}));
  }
  M["retailleau"] = {revenu_familial: rf, cotisations: [pct(500.0 / 12 / 2238.0)], ria: [g => variante(g, {ria: true}), g => variante(g, {ria: true, ria_socle: true})]};
  M["philippe"] = {ir_jeunes_parents: f.moins3 ? [["ir_red", 2500.0], ["ir_red", 3000.0]] : [["direct", 0.0]]};
  M["lisnard"] = {salaire: [pct(0.10), pct(0.16)], accise_elec: [["direct", LISNARD_ACCISE_ELEC], ["direct", 300.0]]};
  M["villepin"] = {salaire: [pct(100.0 / 1501.94), pct(200.0 / 2797.0)]};
  // R36 (05/12/2026) : brochure du 02/12/2026, CSG supprimée jusqu'à 3 000 € bruts par mois (autre lecture retirée le 22/12/2026)
  M["attal"] = {droit_au_brut: [g => SAL.indexOf(g.situation) >= 0 ? variante(g, {csg_plaf: [3000.0, "plafond"]}) : g]};
  const smic2000 = sal_net_de_brut(2000.0, false, p)[0];
  M["tondelier"] = {smic: [g => _smic(g, smic2000, h_brut(2000.0))], abattement_pensions: ret ? [g => variante(g, {sans_abt10: true}), g => variante(g, {sans_abt10: true, csg_pens_bas: true})] : [ID]};
  // Roussel (registre A-2026-12-21-07 à 10) : SMIC à 2 200 € brut ; TVA à 5,5 % sur le gaz et l'électricité ou 30 % de la facture ; carburant plafonné à 1,60 €
  const smic2200 = sal_net_de_brut(2200.0, false, p)[0];
  M["roussel"] = {smic: [g => _smic(g, smic2200, h_brut(2200.0))], energie: [["direct", e.tva_elec], ["direct", e.elec30]], carburant: [["direct", e.carb160]]};
  // Dupont-Aignan (registre du 10/12/2026, H1 à H3)
  const nda_smic = g => SAL.indexOf(g.situation) < 0 ? g : variante(g, {dnet: [g.dnet[0] + (g.r1 > 0 ? Math.max(0.0, 1600.0 - g.r1) : 0.0),
                                                                          g.dnet[1] + (g.r2 > 0 ? Math.max(0.0, 1600.0 - g.r2) : 0.0)]});
  M["dupont-aignan"] = {smic: [nda_smic], carburants: [["direct", e.tva_accise], ["direct", e.carb40]], energie: [["direct", e.fact20], ["direct", e.fact50]],
                        qf_af: enf > 0 ? [g => variante(g, {qf_plaf: 2336.0, af_univ: true}), g => variante(g, {qf_plaf: 3000.0, af_univ: true})] : [ID]};
  // Polony (registre A-2026-12-17-21 ; S508, p. 4) : + 250 € nets par mois à brut inchangé si le brut mensuel est d'au plus 4 500 €
  const polony_sal = g => {
    if (SAL.indexOf(g.situation) < 0) return g;
    const cadre = g.situation === "salarie_cadre";
    const d = [g.r1, g.r2].map(r => (r > 0 && Math.round(sal_brut_de_net(r, cadre, p) * 100) / 100 <= 4500.0) ? 250.0 : 0.0);
    return variante(g, {dnet: [g.dnet[0] + d[0], g.dnet[1] + d[1]]});
  };
  M["polony"] = {salaire: [polony_sal]};
  return M;
}
function _attal(f, base, p) {
  const k = 1 + p.inflation;
  let pa = 0.0;
  if (base.act_mens.length) {
    const pa_gel = prime_activite(base.act_mens.map(r => r * k), f.couple, f.enfants, base.af / 12 / (1 - p.crds), p) * 12;
    pa = pa_gel - k * base.pa;
  }
  const af = -p.inflation * base.af;
  let pen = 0.0;
  if (f.situation === "retraite") pen = foyer(f, p).dispo - foyer(variante(f, {pens_coef: k}), p).dispo;
  return {pa: [pa, pa], af: [af, af], pensions: pen !== 0 ? [Math.min(pen, 0.0), Math.max(pen, 0.0)] : [0.0, 0.0]};
}
function _eval(f, base, lectures, p) {
  let g = f, direct = 0.0, ir_red = 0.0;
  for (const l of lectures) {
    if (typeof l === "function") g = l(g);
    else if (l[0] === "direct") direct += l[1];
    else if (l[0] === "ir_red") ir_red += l[1];
  }
  const r = g !== f ? foyer(g, p) : base;
  let d = r.dispo - base.dispo + direct;
  if (ir_red) d += Math.min(r.ir, ir_red);
  return [d, r];
}
function product(lists) {
  let out = [[]];
  for (const l of lists) { const nx = []; for (const a of out) for (const x of l) nx.push(a.concat([x])); out = nx; }
  return out;
}
function simulate(inp, p) {
  p = Object.assign({}, p || P);
  if (inp.smic_h_bonif !== undefined) p.smic_h = inp.smic_h_bonif;
  const f = normalise(inp), base = foyer(f, p), e = energie(inp, p);
  const M = mesures_scenarios(f, e, p);
  const mes = {}, cand = {};
  for (const cid of Object.keys(M)) {
    const ms = M[cid];
    mes[cid] = {};
    for (const k of Object.keys(ms)) {
      const vals = ms[k].map(l => _eval(f, base, [l], p)[0]);
      mes[cid][k] = {min: Math.min(...vals), max: Math.max(...vals)};
    }
    const combos = product(Object.keys(ms).map(k => ms[k])).map(c => _eval(f, base, c, p)[0]);
    cand[cid] = {min: Math.min(...combos), max: Math.max(...combos)};
  }
  const a = _attal(f, base, p);
  Object.assign(mes["attal"], {pa: {min: a.pa[0], max: a.pa[1]}, af: {min: a.af[0], max: a.af[1]}, pensions: {min: a.pensions[0], max: a.pensions[1]}});
  cand["attal"] = {min: cand["attal"].min + a.pa[0] + a.af[0] + a.pensions[0], max: cand["attal"].max + a.pa[1] + a.af[1] + a.pensions[1]};
  const b = {};
  for (const k of ["net", "pa", "af", "ir", "dispo", "parts", "rni", "rfr"]) b[k] = base[k];
  return {base: b, mesures: mes, candidats: cand};
}
function cascade(inp, cid, key, lecture, p) {
  p = Object.assign({}, p || P);
  if (inp.smic_h_bonif !== undefined) p.smic_h = inp.smic_h_bonif;
  const f = normalise(inp), base = foyer(f, p), e = energie(inp, p);
  if (cid === "attal" && key !== "droit_au_brut") return null;
  const l = mesures_scenarios(f, e, p)[cid][key][lecture || 0];
  const [d, r] = _eval(f, base, [l], p);
  if (typeof l !== "function") {
    if (l[0] === "ir_red") return {brut: Math.min(base.ir, l[1]), pa: 0.0, af: 0.0, ir: 0.0, net: d};
    return {brut: l[1], pa: 0.0, af: 0.0, ir: 0.0, net: d};
  }
  return {brut: r.net - base.net, pa: r.pa - base.pa, af: r.af - base.af, ir: -(r.ir - base.ir), net: d};
}
function lectures(inp, cid, key, p) {
  p = Object.assign({}, p || P);
  const f = normalise(inp), e = energie(inp, p);
  return mesures_scenarios(f, e, p)[cid][key].length;
}
function dmtg(x, p) { return bareme(Math.max(x, 0.0), (p || P).dmtg); }
function transmission(P_, n, p) {
  p = p || P;
  const s = P_ / n, base = n * dmtg(s - 100000, p);
  const r1 = n * dmtg(Math.min(s, 150000) - 131865, p), r2 = n * dmtg(Math.min(Math.max(s - 100000, 0), 150000), p);
  return {base_droits: base, zemmour: base, philippe: n * dmtg(Math.min(s, 200000) - 100000, p),
          retailleau_min: Math.min(r1, r2), retailleau_max: Math.max(r1, r2), villepin: s <= 1000000 ? base : null};
}
const API = {P: P, simulate: simulate, cascade: cascade, lectures: lectures, transmission: transmission, prefill: prefill, energie: energie, sal_net_de_brut: sal_net_de_brut};
if (typeof module !== "undefined" && module.exports) module.exports = API; else root.Moteur = API;
})(this);

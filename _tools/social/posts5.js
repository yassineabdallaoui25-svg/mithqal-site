module.exports = (T) => {
  const tbl = (rows, cls) => `<style>.opt td{text-align:left;font:500 34px/1.35 Plex;padding:20px 10px}.opt td:first-child{font:600 36px Mono;color:#C9A24A;width:70px}td.tot{color:#E2BD62;font-weight:600;border-top:2px solid rgba(201,162,74,.5)}</style><table${cls ? ` class="${cls}"` : ''}>${rows.map(r => `<tr>${r.map(c => `<td${r.cls ? ` class="${r.cls}"` : ''}>${c}</td>`).join('')}</tr>`).join('')}</table>`;
  const tot = (a) => { a.cls = 'tot'; return a; };
  const quiz = (k, h, opts, q) => T.raw(`<div class="k">${k}</div><h2 style="font-size:58px">${h}</h2>${tbl(opts, 'opt')}<p>${q}</p>`);
  return [
  { id: '29-quiz-amortissement-prorata', slides: [
    quiz('Quiz · Clôture', 'Machine de <em>120 000 MAD HT</em> mise en service le 1<sup>er</sup> avril 2026, amortie sur 5 ans en linéaire. Dotation 2026 ?', [
      ['A', '24 000 MAD'],
      ['B', '18 000 MAD'],
      ['C', '6 000 MAD'],
    ], 'A, B ou C ? Réponds en commentaire avant de lire la légende.'),
  ]},
  { id: '30-fisc-cadeaux', slides: [
    T.cover('Le fisc ne reconnaît pas…', '200 coffrets cadeaux à 300 MAD. <em>Le fisc n’en reconnaît aucun.</em>', 'Cadeaux de fin d’année : le piège des 100 MAD.'),
    T.text('La règle', 'Déductible seulement <em>jusqu’à 100 MAD</em> par cadeau', 'Et seulement s’il porte le nom, le sigle ou la marque de l’entreprise. CGI, article 10-I-B-1°.'),
    T.text('Le piège', 'Au-delà de 100 MAD, <em>tout</em> est rejeté', 'Pas seulement la partie au-dessus du plafond : le coût entier du cadeau est réintégré au résultat fiscal.'),
    T.raw(`<div class="k">Le cas chiffré, en MAD</div><h2>Atlas Négoce, PME fictive</h2>${tbl([['200 coffrets × 300', '60 000'], ['Part déductible', '0'], tot(['À réintégrer', '60 000']), tot(['IS en plus (20 %)', '12 000'])])}`),
    T.stat('12 000', 'MAD d’IS en plus', 'Et la TVA sur les cadeaux n’est pas récupérable, même sous 100 MAD (CGI, article 106).', 'L’addition', true),
    T.text('Avant d’acheter', 'Des objets à ton logo, <em>100 MAD maximum</em>', '200 agendas à 90 MAD : 18 000 MAD déductibles, soit 3 600 MAD d’IS en moins.'),
    T.cta('Tague un entrepreneur qui prépare ses cadeaux', 'La fiscalité des charges est dans l’Académie Mithqal. Lien en bio.', 'Source : CGI 2026, articles 10-I-B-1°, 11-IV et 106. Entreprise fictive, IS à 20 %.'),
  ]},
  { id: '31-quiz-interets-courus', slides: [
    quiz('Quiz · Clôture', 'Emprunt de <em>200 000 MAD</em> à 6 % reçu le 1<sup>er</sup> octobre 2026. Intérêts payés chaque 1<sup>er</sup> octobre. Charge d’intérêts 2026 ?', [
      ['A', '12 000 MAD'],
      ['B', '3 000 MAD'],
      ['C', '0 MAD : rien n’est payé'],
    ], 'A, B ou C ? Réponds en commentaire avant de lire la légende.'),
  ]},
  ];
};

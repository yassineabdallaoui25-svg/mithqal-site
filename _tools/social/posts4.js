module.exports = (T) => {
  const tbl = (rows, cls) => `<style>.opt td{text-align:left;font:500 34px/1.35 Plex;padding:20px 10px}.opt td:first-child{font:600 36px Mono;color:#C9A24A;width:70px}</style><table class="${cls}">${rows.map(r => `<tr>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</table>`;
  const quiz = (k, h, opts, q) => T.raw(`<div class="k">${k}</div><h2 style="font-size:58px">${h}</h2>${tbl(opts, 'opt')}<p>${q}</p>`);
  return [
  { id: '28-quiz-stock-final', slides: [
    quiz('Quiz · Inventaire', 'Stock final 2026 <em>surévalué de 50 000 MAD</em>. Effet sur le résultat 2026 ?', [
      ['A', '+50 000 MAD : résultat trop élevé'],
      ['B', '−50 000 MAD : résultat trop faible'],
      ['C', 'Aucun effet sur le résultat'],
    ], 'A, B ou C ? Réponds en commentaire avant de lire la légende.'),
  ]},
  ];
};

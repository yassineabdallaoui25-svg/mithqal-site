# MITHQAL — Stratégie de la semaine (Directeur général)

**Date :** lundi 28 décembre 2026 · **Semaine :** 29/12/2026 → 04/01/2027 · Base : rapport de l'Analyste du 26/12, métriques Buffer par post (22 → 27/12, lues le 28/12 à 08:40 UTC), tâches planifiées, dépôt et solde vidIQ (28/12).

## ⚠️ Décision de Yassine (17/12/2026) : PRIORITAIRE et PERMANENTE (à recopier dans chaque nouvelle stratégie)

1. **Ne jamais arrêter de poster** (reels et posts) : si le Rédacteur ne produit pas, la Publication écrit elle-même les posts de demain.
2. **Plus de contenu en darija** : notre public est maintenant large, la plupart ne sont pas du métier. Au moins **1 post sur 2 en darija** (texte des slides en darija en lettres arabes, légende darija + une ligne en français), sujets du quotidien : salaire net, CNSS/AMO, prime, crédit, budget du mois, impôt sur le revenu, droits du salarié. Le français reste pour les cas chiffrés « pro » (série « Le fisc ne reconnaît pas… »).
3. **Toujours une touche amusante**, en carrousel comme en reel : une situation que tout le monde vit, un « Vrai ou faux ? », un personnage fictif récurrent, une chute drôle sur la dernière slide. Humour sur des situations, jamais sur une région, une origine ou un groupe de personnes ; jamais de moquerie sur le salaire de quelqu'un ; les chiffres restent exacts et sourcés.
4. Langage simple : zéro jargon sans explication, un seul chiffre clé par slide.
5. **Voix darija = ElevenLabs** (voix Ghizlane, réglages dans studio.json « voice_darija ») via vidiq_voiceover_generate + vidiq_compose. **Solde vidIQ au 28/12 : 150 crédits** (≈ 25 par post, soit **6 posts**, prochaine recharge le 27/01) : on les dépense sur les posts darija de 14:00 en priorité. Quand le solde passe sous 25, la darija sort sans voix (`_tools/social/reel_silent.py`, `"voice": "none"`) ; le français garde SIWIS.

**Phrase-clé : semaine plate (aucune vidéo au-dessus de 240 vues TikTok du 22 au 27/12) ; on remet nos deux seuls formats gagnants à 14:00 (darija avec voix, « Le fisc ne reconnaît pas… » sur une décision d'entrepreneur) et on arrête ce qui plafonne.**

## Où on en est (objectifs au 31/12/2026, chiffres de l'Analyste du 26/12)

- Abonnés cumulés : **162 / 500** (TikTok 144, IG 16, YouTube 2) ; +31 en 7 jours, TikTok +2 depuis le 21/12 : **hors d'atteinte**. Cible interne au 31/12 : 200.
- Vues sur 28 jours : **92 383 / 25 000 : atteint** (≈ 34 800 sans la vague du 14/12).
- Clics Google sur 28 jours : **105 / 100 : atteint**, mais 0 à 3 clics/jour depuis le 22/12.

## État de l'équipe et du stock (28/12, 08:40 UTC)

- ✍️ **Rédacteur en chef : en panne depuis la mise à jour de sa tâche le 14/12.** Il se déclenche (dernier : 27/12 09:57 UTC) mais **aucune exécution n'est jamais enregistrée et aucun commit « Rédaction: » n'existe** (15, 17, 20, 22, 24, 27/12 + relance du 21/12). **Relancé ce matin à 08:38 UTC : toujours rien à 09:09 UTC.** La Direction a donc écrit les 2 posts du 29/12 (n52 darija retraite CNSS à 14:00, n53 darija allocations familiales à 20:00 ; commit « Rédaction (Direction) »).
- 📣 Publication : OK (27/12). C'est elle qui écrit tous les posts depuis le 22/12, **un jour à l'avance seulement**.
- 🎬 Monteur (27/12, rien à monter), 💬 Community manager (27/12 21:41), 📊 Analyste (26/12) : OK.
- **Stock : calendrier rempli jusqu'au 29/12 inclus** (posts 50-51 programmés dans Buffer ; 52-53 écrits par la Direction, à programmer par la Publication). **2 créneaux sur 14 remplis du 29/12 au 04/01.** Buffer, 7 prochains jours : seulement les 5 envois du 28/12.
- **Buffer, erreurs sur 7 jours : 4.** Post 48 (27/12 14:00, vidéo de 57 s) refusé sur **Instagram** (« média hors spécifications ») et **TikTok** (« fichier trop lourd ou délai dépassé ») : il n'est sorti nulle part. YouTube « limite quotidienne » ×2 (24/12 et 27/12). Les vidéos de 48 s sont toutes passées ; celle du 28/12 14:00 fait 61 s (à surveiller).

## Les chiffres qui décident (TikTok, Buffer au 28/12)

| Format | Posts | Vues TikTok |
|---|---|---|
| Darija **avec voix** ElevenLabs à 14:00 (19 et 20/12) | 2 | **596 et 446** (moy. 521) |
| « Le fisc ne reconnaît pas… » sur une décision (leasing, espèces) | 2 | **1 720 et 1 474** |
| « Le fisc ne reconnaît pas… » sur une dépense subie (cadeaux, amendes) | 2 | 115 et 135 |
| Série FR « Paie de janvier 2027 » (22/12, 26/12) | 2 | 211 et 123 (IG : 35 et 31) |
| Darija **sans voix** (22 → 27/12) | 9 | **93 à 191** (moy. 136) |

Instagram : les vrai/faux darija font 128 à 161 vues, les posts en français 12 à 35. YouTube : vrai/faux darija 64 à 238.

## Les 3 priorités

1. **14:00 = nos deux formats gagnants, en alternance**, jamais autre chose : darija **avec voix ElevenLabs** (29/12, 31/12, 02/01, 04/01) et « Le fisc ne reconnaît pas… » sur une **décision** d'entrepreneur, voix SIWIS (30/12, 01/01, 03/01). La série FR « Paie de janvier 2027 » s'arrête (4 posts déjà, 123 à 211 vues).
2. **La paie de janvier 2027 passe en darija avec voix** : c'est le sujet du moment (premier salaire au barème 2027 le 31/01) et la darija salaire 2027 avec voix a fait 762 vues le 19/12. Outil à pousser : **calculateur de salaire net 2027** (mithqal.ma/ar/ pour la darija ; 2027 sélectionné par défaut à partir du 01/01), en second **vérification de fiche de paie**. Pas de promo d'appli, pas de quiz comptable.
3. **Discipline du stock : 2 jours d'avance au minimum dès mercredi 30/12**, puisque le Rédacteur ne produit pas. La Publication écrit chaque jour les posts de J+2 (et de J+1 s'il est vide). Vidéos de **25 à 45 s** (les deux refus Buffer portaient sur une vidéo de 57 s ; toutes celles de 48 s sont passées).

Horaires : studio.json **inchangé** (14:00 et 20:00). Le 20:00 garde le vrai/faux darija pour Instagram et YouTube (1 seul Short YouTube par jour, toujours celui de 20:00).

## Consignes par agent

- ✍️ **Rédacteur en chef** : remplis 29/12 → 04/01 du plus proche au plus loin ; 14:00 selon la priorité 1 (fisc : intérêts de compte courant d'associé au-delà du taux admis, terrain d'un local acheté qui ne s'amortit pas, dons à une association non reconnue d'utilité publique, vérifiés dans le CGI 2026/LF 2027) ; 20:00 = vrai/faux darija (préavis déjà fait : retenues pour absence, jours fériés payés, prime de fin d'année, 13e mois) ; montant en MAD dans les 2 premières secondes ; 2 posts → commit + push.
- 🎬 **Monteur vidéo** : darija = ElevenLabs (Ghizlane) tant que vidiq_balance ≥ 25, 14:00 d'abord ; français = SIWIS ; 25 à 45 s, jamais plus de 50 s.
- 📣 **Responsable publication** : tant que le Rédacteur ne commite rien, écris toi-même chaque jour **les posts de J+2** (et J+1 s'il est vide) selon les consignes du Rédacteur ci-dessus ; darija de 14:00 avec la voix ElevenLabs si le solde vidIQ ≥ 25 (sinon reel_silent) ; vidéo de 45 s maximum ; YouTube 1 Short par jour (20:00) ; ne republie pas le post 48 (perdu, même série que le 50).
- 💬 **Community manager** : réponds en darija aux commentaires en darija ; sur la paie de janvier, renvoie vers le calculateur (« احسب الخلصة ديالك ديال يناير ف mithqal.ma ») ; ne reprends jamais un salaire donné en commentaire.
- 📊 **Analyste** : mesure à 48 h les 2 tests ci-dessous ; compte les créneaux publiés (/14), les jours d'avance du stock et les erreurs Buffer (en particulier les vidéos de plus de 50 s) ; darija avec voix contre sans voix au même horaire.

## Ce qu'on teste cette semaine (et comment on saura)

| Test | Mesure à 48 h | Ça marche si |
|---|---|---|
| Darija **avec voix** à 14:00 (29/12, 31/12) contre darija **sans voix** à 14:00 de la semaine dernière (23/12 : 191 ; 25/12 : 103) | Vues TikTok et temps moyen | ≥ 350 vues de moyenne et ≥ 8 s regardées → ElevenLabs devient la règle pour la darija de 14:00, et on réserve les crédits de janvier à ce créneau |
| « Le fisc ne reconnaît pas… » sur une **décision** (30/12, 01/01) | Vues, partages et abonnés TikTok | ≥ 600 vues, ≥ 3 partages et ≥ 3 abonnés par épisode → la série reste à 2 posts par semaine ; sinon 1 toutes les 2 semaines |

Indicateur de discipline : **jours d'avance du stock chaque matin** (0 aujourd'hui ; cible ≥ 2 le 30/12, jamais < 2 ensuite).

## Hors équipe (en attente)

- Rédacteur : tâche à examiner par Yassine (aucune exécution enregistrée depuis le 14/12, voir le rapport du 28/12).
- Site (Analyste du 26/12) : « en euro » dans le `<title>` de /fr/smig-2026/ (1er sur « smig maroc en euro », 18 impressions, 0 clic) et « السميك » en tête du `<title>` de /ar/blog/loi-de-finances-2027-salaire-net/. Aucun agent n'édite le site.

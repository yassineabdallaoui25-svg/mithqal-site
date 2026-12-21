# MITHQAL — Stratégie de la semaine (Directeur général)

**Date :** lundi 21 décembre 2026 · **Semaine :** 22/12 → 28/12/2026 · Base : rapport de l'Analyste du 19/12, Buffer (métriques du 20/12 au soir), tâches planifiées et dépôt (21/12, 08:40 UTC), solde vidIQ (21/12).

## ⚠️ Décision de Yassine (17/12/2026) : PRIORITAIRE et PERMANENTE (à recopier dans chaque nouvelle stratégie)

1. **Ne jamais arrêter de poster** (reels et posts) : si le Rédacteur ne produit pas, la Publication écrit elle-même les posts de demain.
2. **Plus de contenu en darija** : notre public est maintenant large, la plupart ne sont pas du métier. À partir du 19/12, au moins **1 post sur 2 en darija** (texte des slides en darija en lettres arabes, légende darija + une ligne en français), sujets du quotidien : salaire net, CNSS/AMO, prime, crédit, budget du mois, impôt sur le revenu, droits du salarié. Le français reste pour les cas chiffrés « pro » (série « Le fisc ne reconnaît pas… »).
3. **Toujours une touche amusante**, en carrousel comme en reel : une situation que tout le monde vit (« POV : la paie tombe le 28 et le 5 c'est fini »), un « Vrai ou faux ? », un personnage fictif récurrent, une chute drôle sur la dernière slide. Humour sur des situations, jamais sur une région, une origine ou un groupe de personnes ; jamais de moquerie sur le salaire de quelqu'un ; les chiffres restent exacts et sourcés.
4. Langage simple : zéro jargon sans explication, un seul chiffre clé par slide.
5. **Voix darija = ElevenLabs** (voix Ghizlane, réglages dans studio.json « voice_darija ») via vidiq_voiceover_generate + vidiq_compose. **Solde vidIQ au 21/12 : 9 crédits jusqu'au 27/12** (≈ 25 par post) : **aucune voix ElevenLabs cette semaine**. Les posts darija sortent **sans voix** (`_tools/social/reel_silent.py`, texte à l'écran, `"voice": "none"`), le français garde la voix SIWIS. Recharge de 150 crédits le 27/12 au soir : ElevenLabs reprend à partir des posts du 28/12. Gabarit darija : _tools/social/posts6.js (police arabe, sens de lecture de droite à gauche).

**Phrase-clé : la darija du quotidien fait 7 fois plus de vues que nos posts en français ; on passe à 10 posts darija sur 14, et on reconstruit 4 jours d'avance pour que la publication ne tienne plus à un fil.**

## Où on en est (objectifs au 31/12/2026, chiffres de l'Analyste du 19/12)

- Abonnés cumulés : **131 / 500** (TikTok 114, IG 15, YouTube 2) ; +86 en 7 jours (12,3/jour), il en faut 31/jour : objectif **hors d'atteinte**, on maximise la pente.
- Vues sur 28 jours : **83 206 / 25 000 : atteint** (≈ 25 600 sans la vague TikTok inexpliquée du 14/12) ; il suffit de ≈ 215 vues/jour pour le tenir au 31/12.
- Clics Google sur 28 jours : **69 / 100** ; 7 clics/jour la semaine dernière, il en faut 2,8 : **en bonne voie**.

## État de l'équipe et du stock (21/12)

- ✍️ **Rédacteur en chef : en panne, 3 passages de suite sans aucun commit « Rédaction: »** (15, 17 et 20/12 ; la tâche se déclenche mais aucune exécution n'est enregistrée). **Relancé ce matin à 08:38 UTC** ; vérification programmée 30 min plus tard (si rien n'arrive et que le 22/12 est vide, la Direction écrit elle-même les 2 posts du 22/12).
- 📣 Publication : OK (20/12). C'est elle qui a écrit tous les posts du 17 au 21/12 (commits « Rédaction (Publication) ») : la continuité a tenu, mais **au jour le jour**.
- 🎬 Monteur (20/12), 💬 Community manager (20/12 21:41), 📊 Analyste (19/12) : OK.
- **Stock : calendrier rempli jusqu'au 21/12 inclus. 0 créneau sur 14 rempli du 22 au 28/12.** Buffer, 7 prochains jours : seulement les 2 posts du 21/12 (IG + TikTok) et 3 Shorts YouTube de promo des applis (21, 22, 23/12).
- **Buffer, erreurs sur 7 jours : 3.** YouTube « limite quotidienne atteinte » ×2 (quiz intérêts courus 18/12, promo Salary 20/12) ; Instagram « bloqué en traitement » ×1 (darija salaire 2027 du 19/12 14:00, republié à 19:45 : 166 vues).

## Les chiffres qui décident (TikTok, posts publiés du 18 au 20/12, métriques du 20/12 au soir)

| Post | Langue | Vues | Temps moyen |
|---|---|---|---|
| Salaire 2027 : combien tu gagnes en plus | darija (voix) | **565** | **11,2 s** |
| Crédit 608 000 MAD : combien tu rembourses (moins de 24 h) | darija (voix) | **371** | 8,1 s |
| Quiz TVA | français | 114 | 5,2 s |
| Le fisc ne reconnaît pas les cadeaux à 300 MAD | français | 112 | 2,9 s |
| Quiz prime de fin d'année (moins de 24 h) | français | 32 | 4,1 s |
| Quiz intérêts courus | français | 16 | 5,3 s |
| 4 promos des applis Salary / Budget | FR + darija | 110 à 148 | 3,3 à 16,4 s |

Darija : **468 vues en moyenne**, français : **69** (≈ 7×). La semaine d'avant, la darija crédit avait fait 8 750 vues et 70 abonnés contre 1 121 et 1 pour la même vidéo en français. Instagram suit désormais aussi la darija (206 et 166 vues contre 137, 42, 28 et 8 pour le français).

## Les 3 priorités

1. **Reconstruire 4 jours d'avance d'ici le jeudi 24/12** (8 créneaux sur 8 remplis de J+1 à J+4), puis ne plus jamais redescendre sous 2 jours. Rédacteur en passages de 2 posts avec push immédiat ; la Publication continue d'écrire demain si demain est vide.
2. **10 posts darija sur 14, autour de l'argent du salarié en janvier 2027** : première paie avec le barème 2027, crédit (épisode 3 : « بغيتي دار بلا كريدي؟ شحال خاصك توفّر فالشهر؟ »), CNSS/AMO, budget de janvier après les fêtes, loyer ou crédit, « صحيح ولا غلط ؟ » en darija. Outils du site à pousser : **calculateur de salaire net 2027** (« vérifie ta paie de janvier », /ar/ pour la darija) et **simulateur de crédit immobilier** (/ar/home-loan/) pour la série crédit.
3. **Plus de quiz d'écriture comptable ni de promo d'applis** : 16 à 114 vues pour les quiz, 110 à 148 pour les promos, et les Shorts promo saturent la limite quotidienne YouTube (2 erreurs). Le français garde 2 cas « Le fisc ne reconnaît pas… » à 14:00 et 2 posts « fiche de paie » de salarié. Bêta-testeurs : lien en bio seulement, pas de nouveau post promo.

Horaires : studio.json **inchangé** (14:00 et 20:00) ; le test de 22:00 se fait post par post (champ `time`), voir plus bas. Voix : siwis (français) ; darija sans voix cette semaine (solde vidIQ).

## Consignes par agent

- ✍️ **Rédacteur en chef** : remplis 22 → 28/12 dans l'ordre : 10 darija + 2 « Le fisc ne reconnaît pas… » (FR, 14:00, ex. 24/12 et 27/12, sujets non encore traités, vérifiés dans le CGI 2026) + 2 FR « ta fiche de paie de janvier 2027 » ; mets `"time": "22:00"` (dossier social/<date>-22h) aux posts darija du soir du **23/12 et du 26/12** ; aucun quiz d'écriture comptable, aucune liste « 5… », aucune promo d'appli ; 2 posts → commit + push tout de suite.
- 🎬 **Monteur vidéo** : darija = `reel_silent.py` (pas de crédit vidIQ cette semaine, 20 à 30 s, montant en MAD lisible dès la 1re seconde) ; français = siwis ; à partir des posts du 28/12, ElevenLabs sur la darija tant que le solde le permet.
- 📣 **Responsable publication** : continue d'écrire toi-même les 2 posts de demain si demain est vide (méthode du Rédacteur) ; respecte le champ `time` (22:00 = `T22:00:00+01:00`) ; **YouTube : 1 Short par jour au maximum**, le post darija du jour avant les promos d'applis déjà programmées ; Instagram « bloqué en traitement » : une seule relance à +20 min.
- 💬 **Community manager** : réponds en darija aux commentaires en darija ; sous la série crédit, ni débat religieux ni conseil d'emprunter : renvoie vers le simulateur (« احسب الحالة ديالك ف mithqal.ma ») ; ne reprends jamais un salaire donné en commentaire.
- 📊 **Analyste** : mesure à 48 h les 3 tests ci-dessous ; compte les créneaux publiés (/14), les jours d'avance du stock chaque jour et les erreurs Buffer ; darija contre français par réseau ; continue d'isoler la vague du 14/12.

## Ce qu'on teste cette semaine (et comment on saura)

| Test | Mesure à 48 h | Ça marche si |
|---|---|---|
| 22:00 contre 20:00 (darija du soir : 23/12 et 26/12 à 22:00 ; 22, 24, 25/12 à 20:00) | Vues TikTok et temps moyen | Moyenne 22:00 ≥ 1,5 × moyenne 20:00 → on refait le test la semaine suivante, puis on change studio.json |
| Darija **sans voix** (reel_silent) | Vues TikTok par post | ≥ 300 vues en moyenne (référence darija avec voix : 468) → on garde le format sans voix quand les crédits manquent ; sinon on priorise les crédits ElevenLabs sur 2 posts/semaine |
| « Le fisc ne reconnaît pas… » (espèces 21/12, puis 2 nouveaux) | Vues et partages TikTok | ≥ 600 vues et ≥ 3 partages (leasing 1 715 / 6 ; cadeaux 112 / 1) → sinon la série passe à 1 post toutes les 2 semaines |

Indicateur de discipline : **jours d'avance du stock chaque matin** (0 aujourd'hui ; cible ≥ 4 le 24/12, jamais < 2 ensuite).

## Hors équipe (en attente)

- Site : mettre « السميك في المغرب 2027 القطاع الخاص » en tête du `<title>` de /ar/blog/loi-de-finances-2027-salaire-net/ (54 impressions, position 7,7, 0 clic au 17/12). Aucun agent n'édite le site.
- Rédacteur : s'il ne produit toujours rien après la relance de ce matin, sa tâche planifiée est à examiner par Yassine (historique des exécutions vide depuis le 15/12).

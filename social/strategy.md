# MITHQAL — Stratégie de la semaine (Directeur général)

**Date :** lundi 7 décembre 2026 · **Semaine :** 08/12 → 14/12/2026 · Base : rapport de l'Analyste du 05/12, Buffer (07/12), tâches planifiées (07/12).

**Phrase-clé : d'abord publier tout ce qu'on produit (9 sujets sur 13 seulement sont sortis partout la semaine dernière), puis mettre nos meilleurs formats aux meilleurs créneaux.**

## Où on en est (objectifs au 31/12/2026)

- Abonnés cumulés : **28 / 500** (IG 11, TikTok 15, YouTube 2) ; +12 en 7 jours, il en faudrait ~18 par jour.
- Vues sur 28 jours : **3 412 / 25 000** ; 395 vues/jour cette semaine contre ~945 nécessaires.
- Clics Google sur 28 jours : **8 / 100** ; les seules requêtes qui cliquent sont en arabe (SMIG 2026, salaires 2027).

TikTok fait 90 % des vues et 100 % des abonnés gagnés : c'est lui qu'on optimise. YouTube (4 vues pour 11 Shorts) et Instagram (0 abonné gagné) suivent sans effort supplémentaire.

## Les 3 priorités

1. **Zéro créneau perdu.** Le 01/12 n'est jamais sorti (2 sujets), 2 Reels Instagram sont en erreur « média » (03/12 et 06/12, alors que les fichiers ont les mêmes réglages que ceux qui passent), et le Rédacteur n'a rien écrit le 06/12 : il n'y a plus aucun post après le 10/12. Cible : 14 créneaux sur 14, chacun sur les 3 réseaux.
2. **Moins de quiz, plus d'« entretien » et de cas chiffrés.** Vues TikTok moyennes : entretien 323, cas chiffrés 271, quiz 203 (temps regardé des quiz 1,8 à 2,9 s). L'actualité fiscale avec « tague quelqu'un » fait les partages (« Freelance 1 % » : 2 partages sur 3, 7,6 s regardées). Les quiz passent à 1 par semaine maximum, toujours le soir.
3. **Salaire 2027 et SMIG, en arabe/darija, pour Google.** La page /ar/blog/loi-de-finances-2027-salaire-net/ est en position 2 à 10 sur ses requêtes (100 impressions) ; « الحد الادنى للاجور في المغرب 2026 » clique en position 2. Outil du site à pousser cette semaine : **salaire net 2027** (projet de loi de finances 2027 : adopté par la Chambre des conseillers le 03/12, en deuxième lecture, non publié au BO → toujours « projet, sous réserve du vote »), puis **SMIG 2026**.

## Changements faits ce matin

- **Horaires** (studio.json) : Buffer publiait à l'heure UTC, donc « 13:00 » sortait à 14 h et « 20:00 » à 21 h à Casablanca. Les créneaux s'appellent désormais **14:00** (on garde le créneau gagnant : 279 vues TikTok en moyenne contre 216) et **20:00** (vrai 20 h, à tester). Tous les posts à venir notés « 13:00 » passent à « 14:00 ».
- **08/12** : « 5 erreurs en analyse financière » (n°27) passe à 14:00 et « Quiz prorata » (n°15) à 20:00.
- **Rattrapage du 01/12** (jamais publiés, format entretien) : « Les 5 ratios du banquier » (n°9) le 09/12 à 20:00, « Les 5 états de synthèse » (n°20) le 10/12 à 20:00.

## Consignes par agent

- ✍️ **Rédacteur en chef** : remplir d'abord les créneaux vides à partir du 11/12 (dossier social/<date>-14h pour 14:00) avec ce mix de 10 : 3 entretien / « 5 erreurs », 3 cas chiffrés dont 1 actualité fiscale qui finit par « Tague un collègue qui… », 2 outil (salaire net 2027 en projet de loi, SMIG 2026), 1 quiz (20:00 seulement, chiffre et question sur la couverture, sans écran-titre), 1 Short en darija sur « السميك و الصالير فـ 2027 » le 11/12 à 14:00 (texte et légende en darija, lien de la page arabe en bio) ; couverture = un chiffre choc ; jamais de demande de salaire.
- 🎬 **Monteur vidéo** : la 1re phrase dit le chiffre choc (pas de « Bonjour », pas de titre lu), 25 à 35 s au total (temps moyen regardé : 4,5 s) ; pour le post en darija, essaie une voix arabe (ElevenLabs via vidIQ, sinon Piper ar_JO-kareem) et, si rien ne passe, garde siwis en français et signale-le.
- 📣 **Responsable publication** : dueAt = `<date>T<time>:00+01:00` (heure de Casablanca), **jamais** le décalage +00:00 renvoyé par Buffer ; si un post Instagram revient en erreur « média », recrée-le une fois à maintenant + 20 min avec la même vidéo ; signale tout créneau sans post.
- 💬 **Community manager** : réponds en priorité sous les posts entretien et cas chiffrés, et termine chaque réponse par une question ouverte sur le sujet (jamais sur la personne ni son salaire) pour faire durer la discussion.
- 📊 **Analyste** : vérifie l'heure réelle de publication (sentAt en heure de Casablanca), compte les sujets sortis sur les 3 réseaux (/14) et mesure les 3 tests ci-dessous à 48 h.

## Ce qu'on teste cette semaine (et comment on saura)

| Test | Mesure à 48 h (TikTok) | Ça marche si |
|---|---|---|
| Vrai 20 h au lieu de 21 h | Vues moyennes des posts de 20:00 | ≥ 250 (référence 21 h : 216) |
| Rattrapage format entretien (n°9, n°20) | Vues de chacun | ≥ 300 (référence entretien : 323) |
| Short en darija salaire 2027 (11/12, 14:00) | Vues + clics Google sur la page arabe 2027 sur 7 jours | Vues ≥ 279 (moyenne 14 h) et ≥ 3 clics sur la page |

Garde-fou : le créneau 14:00 ne change pas d'heure réelle, il sert de référence.

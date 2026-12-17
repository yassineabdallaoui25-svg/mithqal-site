# MITHQAL — Stratégie de la semaine (Directeur général)

**Date :** lundi 14 décembre 2026 · **Semaine :** 15/12 → 21/12/2026 · Base : rapport de l'Analyste du 12/12, Buffer (14/12, 08:40 heure de Casablanca), tâches planifiées (14/12).

## ⚠️ Décision de Yassine (17/12/2026) : PRIORITAIRE et PERMANENTE (à recopier dans chaque nouvelle stratégie)

1. **Ne jamais arrêter de poster** (reels et posts) : si le Rédacteur ne produit pas, la Publication écrit elle-même les posts de demain.
2. **Plus de contenu en darija** : notre public est maintenant large, la plupart ne sont pas du métier. À partir du 19/12, au moins **1 post sur 2 en darija** (texte des slides en darija en lettres arabes, légende darija + une ligne en français), sujets du quotidien : salaire net, CNSS/AMO, prime, crédit, budget du mois, impôt sur le revenu, droits du salarié. Le français reste pour les cas chiffrés « pro » (série « Le fisc ne reconnaît pas… »).
3. **Toujours une touche amusante**, en carrousel comme en reel : une situation que tout le monde vit (« POV : la paie tombe le 28 et le 5 c'est fini »), un « Vrai ou faux ? », un personnage fictif récurrent, une chute drôle sur la dernière slide. Humour sur des situations, jamais sur une région, une origine ou un groupe de personnes ; jamais de moquerie sur le salaire de quelqu'un ; les chiffres restent exacts et sourcés.
4. Langage simple : zéro jargon sans explication, un seul chiffre clé par slide.
5. **Voix darija = ElevenLabs** (voix Ghizlane, réglages dans studio.json « voice_darija »). Le cloud ne peut pas télécharger l'audio vidIQ : génère la voix avec vidiq_voiceover_generate puis monte la vidéo avec vidiq_compose (slides de mithqal.ma). Environ 25 crédits vidIQ par post : il en reste 61 jusqu'au 27/12, soit 2 posts en darija d'ici là ; au-delà, les posts darija sortent sans voix (slides + musique) et le français garde la voix SIWIS gratuite. Gabarit darija : _tools/social/posts6.js (police arabe, sens de lecture de droite à gauche).

**Phrase-clé : on n'a plus rien à publier depuis le 11/12. Tant que le stock est vide, aucune autre priorité ne compte. Ensuite, on refait « la voiture » en série.**

## Où on en est (objectifs au 31/12/2026)

- Abonnés cumulés : **45 / 500** (TikTok 30, IG 13, YouTube 2). +17 en 7 jours, il en faudrait 24 par jour : **l'objectif ne sera pas atteint**, on vise la meilleure pente possible.
- Vues sur 28 jours : **10 449 / 25 000**. 911 vues/jour la semaine dernière (532 sans le post viral), il en faut ≈ 933 : c'est atteignable **seulement si on publie**.
- Clics Google sur 28 jours : **20 / 100**. 1,7 clic/jour, il en faut 4,2. Tous les clics viennent de requêtes en arabe (SMIG, salaires 2027).

## État de l'équipe (14/12)

- ✍️ Rédacteur en chef : **en panne 2 dimanches de suite** (06/12 et 13/12 : la tâche se déclenche mais aucune exécution n'est enregistrée, aucun commit). Résultat : 0 post dans social/index.json après le 10/12.
- 📣 Publication : tourne (13/12 OK), mais n'a rien à programmer. **Buffer : 0 post programmé sur les 7 prochains jours (0 créneau sur 14).**
- 🎬 Monteur (13/12), 💬 Community manager (13/12 21:41), 📊 Analyste (12/12) : OK.
- Buffer, erreurs : 4 Reels Instagram en erreur « média » (07/12 → 10/12 ; déjà comptés par l'Analyste). Les fichiers refusés ont exactement les mêmes réglages que ceux qui passent (H.264 High, 1080×1920, 30 i/s, AAC 44,1 kHz, ~0,9 Mb/s) : ce n'est pas l'export, c'est Buffer/Instagram. Règle : une seule relance à +20 min, puis on laisse.

## Les 3 priorités

1. **Rétablir le stock : 14 créneaux sur 14 du 15/12 au 21/12.** Chaque jour sans post coûte ~530 vues de rythme. Le Responsable publication sait monter lui-même la vidéo parlée si le Monteur n'est pas passé : il suffit que le Rédacteur écrive.
2. **Série « Le fisc ne reconnaît pas… » à 14:00, et fin des listes « 5 … ».** Vues TikTok moyennes : cas chiffrés 1 103 (350 sans la voiture), quiz 298, listes « 5 … » 247, mémos 238. « La voiture de tourisme » : 2 610 vues TikTok, 16 partages sur 17, 10,7 s regardées (2,5× la moyenne), +8 abonnés TikTok le lendemain.
3. **Arabe/darija pour Google : SMIG et salaire net 2027.** Requête « السميك في المغرب 2027 القطاع الخاص » : 82 impressions, position 6,8, 0 clic. Outil du site à pousser : **salaire net 2027** (/ar/blog/loi-de-finances-2027-salaire-net/), en vérifiant d'abord le statut de la loi de finances 2027 (votée ? publiée au BO ?) ; tant qu'elle n'est pas publiée : « projet, sous réserve du vote ».

Horaires : **inchangés** (14:00 et 20:00, studio.json non modifié). Hors post viral, 14:00 fait 267 vues TikTok et 20:00 en fait 266 : aucune raison chiffrée de bouger. Voix : siwis (elevenlabs jamais testé, pas cette semaine : le stock passe avant).

## Consignes par agent

- ✍️ **Rédacteur en chef** : dès ta prochaine exécution, remplis les créneaux à partir de demain avec ce mix de 10 : 4 cas chiffrés « Le fisc ne reconnaît pas… » à 14:00 (n°1 : voiture en leasing/LLD, puis d'autres charges plafonnées ou réintégrées vérifiées dans le CGI 2026, ex. paiements en espèces, cadeaux publicitaires ; couverture = prix d'achat → montant reconnu → coût annuel en MAD ; légende « Tague un entrepreneur qui… »), 3 quiz d'une slide à 20:00, 1 Short en darija sur le SMIG / salaire net 2027 (statut de la loi vérifié), 1 « 1 chiffre, 1 piège », 1 outil (salaire net 2027 ou vérification de fiche de paie) ; **plus aucune liste « 5 … »**.
- 🎬 **Monteur vidéo** : cas chiffrés de 30 à 40 s, quiz de 20 s maximum ; la 1re phrase dit le montant (« Quatre cent mille dirhams de voiture… »), jamais de titre lu.
- 📣 **Responsable publication** : programme aussi les posts d'aujourd'hui encore à venir dès qu'ils apparaissent ; si le Monteur n'est pas passé, monte la vidéo toi-même (siwis) ; Instagram « média » : une relance à +20 min, pas plus ; « STOCK VIDE » en première ligne de ton rapport tant qu'il l'est.
- 💬 **Community manager** : priorité aux commentaires sous les cas chiffrés ; termine par une question ouverte sur le sujet (jamais sur la personne, son salaire ou ses chiffres).
- 📊 **Analyste** : compte les créneaux publiés (/14) et les jours sans post ; mesure les 3 tests ci-dessous à 48 h ; pour chaque post, partages et temps moyen regardé TikTok.

## Ce qu'on teste cette semaine (et comment on saura)

| Test | Mesure à 48 h | Ça marche si |
|---|---|---|
| Série « Le fisc ne reconnaît pas… » (14:00) | Vues et partages TikTok par post | ≥ 600 vues et ≥ 3 partages (référence cas chiffrés hors viral : 350 vues, 0 partage) |
| Quiz courts (≤ 20 s) à 20:00 | Vues TikTok + vues YouTube | Moyenne ≥ 300 sur TikTok (référence 266) et ≥ 50 vues YouTube sur au moins 2 Shorts |
| Short en darija SMIG / salaire 2027 | Vues TikTok à 48 h + clics Google de la page arabe sur 7 jours | ≥ 267 vues et ≥ 3 clics, CTR > 0 sur « السميك في المغرب 2027 القطاع الخاص » |

Si le stock n'est pas rétabli, aucun de ces tests n'est mesurable : le seul indicateur de la semaine devient « créneaux publiés / 14 ».

## Rattrapage et discipline (décidé le 14/12 avec Yassine)

- Cause des pannes du Rédacteur : **limite d'utilisation du compte atteinte** (USAGE_LIMIT_REACHED à la relance du 14/12 ; mêmes symptômes les 06/12 et 13/12). Les passages de 10 posts sont trop lourds.
- Nouveau rythme : **4 posts par passage, dimanche, mardi et jeudi à 9 h 57**, envoi sur le dépôt dès 2 posts prêts.
- Garde-fou : chaque jour à 10 h 13, la Publication compte les créneaux des 4 prochains jours ; s'il y en a moins de 6 sur 8, elle relance le Rédacteur et prévient Yassine.
- Rattrapage : les jours du 11 au 14/12 ne peuvent pas être publiés après coup. On compense en remettant nos formats les plus forts en tête : 15/12 « Voiture, partie 2 : leasing / LLD » (14:00) + quiz (20:00) ; 16/12 Short en darija SMIG / salaire 2027 (14:00) + quiz (20:00). Ensuite, plus aucun jour vide.

## Hors équipe (en attente)

- Site : mettre « السميك في المغرب 2027 القطاع الخاص » en tête du `<title>` et de la meta description de /ar/blog/loi-de-finances-2027-salaire-net/ (82 impressions, 0 clic). Aucun agent n'édite le site : à faire lors d'une prochaine session site.

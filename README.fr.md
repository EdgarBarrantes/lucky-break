# lucky-break

[English](README.md) | [Español](README.es.md) | Français | [Deutsch](README.de.md)

Un kit de recherche d'emploi piloté par Claude pour vous. Vous discutez ; Claude vous interroge sur votre travail, tient une banque de faits avec tout ce que vous avez fait et, à partir d'elle, prépare des CV sur mesure, des réponses de formulaires et des lettres de motivation, suit vos candidatures, trouve des offres et vous aide à préparer vos entretiens. Chaque affirmation repose sur quelque chose que vous avez dit : rien dans votre CV n'est inventé.

J'ai créé ce kit pendant ma propre recherche d'emploi en 2026. Il m'a aidé à décrocher une offre en moins de trois semaines, dans le marché actuel. J'espère qu'il vous portera chance aussi. (Edgar)

## Ce qu'il vous faut

- Un abonnement payant à Claude qui inclut [Claude Code](https://claude.com/claude-code).
- Un compte GitHub gratuit (github.com). C'est là que vit votre copie privée du kit.
- Environ 30 minutes pour la première conversation. Votre CV actuel ou un export PDF de LinkedIn aide, mais vous pouvez commencer sans.

Pas besoin de savoir programmer, et pour commencer sur le web il n'y a rien à installer.

## Démarrer en trois étapes

1. **Créez votre copie privée.** Sur cette page, cliquez sur le bouton vert **Use this template** (utiliser ce modèle), puis sur **Create a new repository** (créer un nouveau dépôt). Donnez-lui le nom que vous voulez, choisissez **Private** (privé) et cliquez sur **Create repository** (créer le dépôt). N'utilisez pas **Fork** : un fork d'un dépôt public ne peut pas être rendu privé, et cette copie contiendra vos données personnelles (votre téléphone, vos prétentions salariales, vos notes privées).
2. **Ouvrez votre copie dans Claude Code.** L'une de ces options convient :
   - Sur le web : allez sur claude.ai/code et choisissez votre nouveau dépôt (il vous demandera de connecter votre compte GitHub).
   - Dans l'application de bureau Claude : ouvrez l'onglet Code et choisissez votre dépôt ou son dossier.
   - Dans un terminal : faites un `git clone` de votre dépôt, entrez-y avec `cd` et lancez `claude`.
3. **Dites « aide-moi à démarrer »** (dans votre langue). Claude prend le relais.

Après environ 30 minutes de discussion, vous aurez un profil, une banque de faits et un premier CV. Ensuite, collez le lien d'une offre et dites « aide-moi à postuler », ou demandez à quelles offres postuler aujourd'hui.

Sur le web, et dans certains autres environnements, le travail de Claude peut être enregistré sur une branche à part (une version parallèle de vos fichiers). À la fin de la conversation, Claude vous le dira et vous demandera de la fusionner (ou d'ouvrir et de fusionner une pull request), pour que votre prochaine conversation reparte de là.

## Langues

Claude vous parle dans la langue dans laquelle vous lui écrivez. Il rédige votre CV, vos lettres et vos réponses de formulaires dans la langue de chaque offre, sauf indication contraire, et peut tenir un CV de base par langue. Les titres de rubriques du CV existent déjà en anglais, espagnol, français et allemand ; pour toute autre langue, ils peuvent être définis à la main. Le kit contient aussi des notes sur les usages de chaque pays pour le CV (photo, données personnelles, longueur, lettres) ; Claude les prend comme des indications, pas comme des règles.

## Ce que vous pouvez demander

| Dites | Ce qui se passe |
|---|---|
| « aide-moi à démarrer » / « mets à jour mon profil » | L'entretien de départ (`setup`) |
| un lien d'offre, ou « aide-moi à postuler chez X » | Verdict d'adéquation, ligne dans le suivi, CV sur mesure, réponses rédigées, formulaire rempli jusqu'au bouton d'envoi (`apply`) |
| « fais-moi un CV pour cette offre » | Un CV sur mesure, vérifié par rapport à l'offre (`cv`) |
| « trouve-moi des offres » | Des offres qui correspondent à votre profil, ajoutées au suivi (`scout`) |
| « j'ai un entretien mardi » | Recherches, questions probables reliées à vos exemples concrets, entretien simulé (`prep`) |
| « j'ai aussi dirigé le projet X... » | Enregistré dans votre banque de faits pour la prochaine fois |

## Ce que Claude ne fera jamais

- Cliquer sur le bouton d'envoi à votre place, envoyer un message ou un e-mail pour vous, ni accepter une offre. Ça, c'est à vous de le faire.
- Inventer une compétence, un chiffre, un intitulé de poste ou une date. Si un fait n'est pas dans votre banque de faits, il ne figure pas dans votre CV.
- Modifier votre LinkedIn ou d'autres profils publics sans que vous ayez approuvé le texte exact.
- Envoyer vos données vers un dépôt public. Avant d'enregistrer votre travail sur GitHub, Claude vérifie que votre dépôt est privé. S'il ne peut pas le confirmer, il n'envoie rien et vous explique comment corriger cela ; il peut vous demander de regarder la page de votre dépôt et de lui dire ce que vous y voyez. Sur le web, le travail qui n'a pas été envoyé est perdu à la fin de la session : Claude règle donc ce point au début, avant l'entretien.

## Confidentialité

Vos données ne vivent que dans votre propre dépôt privé, dans les dossiers `me/` et `jobs/`. Rien n'est envoyé à l'auteur de ce kit. Claude lit vos fichiers dans votre session Claude, avec vos propres comptes Claude et GitHub, comme dans n'importe quelle autre conversation avec lui.

## Ce que vous obtenez

```
me/          vos données : profil, banque de faits, style d'écriture, CV de base (cv.json), leçons, fichiers que vous avez partagés
jobs/        STATUS.md (notes entre deux conversations), CSV de suivi, variantes de CV et PDF, offres, notes sur les entreprises, préparation
kit/         les scripts (cv, check, recherche de faits, suivi) et le guide que suit Claude
.claude/     les skills : setup, apply, cv, scout, prep
examples/    des exemples complets et fictifs : Maya (ingénieure backend, anglais), Lucía (infirmière, espagnol), Claire (assistante de direction, français), Jonas (mécanicien industriel, allemand)
```

Les scripts sont du Python simple (`pip install -r requirements.txt` ; Claude le fait pour vous) : `kit/scripts/cv.py` produit un PDF à une colonne, compatible avec les logiciels de recrutement (ATS), et une copie texte ; `check.py` vérifie les points sur lesquels les logiciels ATS et les filtres IA butent souvent ; `facts.py` cherche dans votre banque de faits ce que demande une offre ; `tracker.py` tient les CSV des candidatures et des offres à regarder, que vous pouvez aussi ouvrir dans un tableur (gardez la ligne d'en-tête et enregistrez au format CSV). Vous préférez Google Sheets pour le suivi ? Dites-le pendant la configuration.

## Mises à jour

De nouvelles versions du kit sont publiées de temps en temps (voir `CHANGELOG.md`). Pour en obtenir une, demandez à Claude de mettre le kit à jour, ou lancez vous-même `sh kit/update.sh`. La commande télécharge la dernière version du kit et remplace les fichiers propres au kit (instructions, skills, scripts, guide, exemples et ce README) par la nouvelle version, et supprime les fichiers du kit que la nouvelle version ne contient plus. Les fichiers que vous avez ajoutés vous-même sont conservés, et vos dossiers `me/` et `jobs/` ne sont jamais touchés. Elle s'arrête si des fichiers du kit ont des modifications non enregistrées. Les modifications que vous avez validées par un commit dans des fichiers du kit (comme `CLAUDE.md` ou les skills) sont remplacées par la nouvelle version : écrivez vos propres règles dans `me/profile.md`. Le résultat est préparé mais pas validé : demandez à Claude, ou lancez `git diff --cached`, pour voir ce qui a changé, puis faites un commit. Si votre copie ne vient pas de ce dépôt, vous pouvez donner l'adresse (ou le chemin d'un dossier) après la commande : `sh kit/update.sh <adresse>`.

## Comme plugin

Vous pouvez aussi ajouter ce dépôt comme marketplace de plugins Claude Code, ce qui rend les skills (`setup`, `apply`, `cv`, `scout`, `prep`) disponibles dans n'importe quelle session Claude Code :

```
/plugin marketplace add EdgarBarrantes/lucky-break
/plugin install lucky-break@lucky-break
```

Ensuite, `/lucky-break:setup`, `/lucky-break:apply`, etc. Sachez bien ce que cela fait et ne fait pas : le plugin ne vous donne que les skills. Vos données restent dans votre propre copie du modèle, et le guide et les scripts sont dans cette copie. Dans votre copie, vous n'avez pas besoin du plugin, car les skills y sont déjà. Chaque skill porte elle-même les règles de base (rien d'inventé, rien envoyé vers un dépôt public, c'est vous qui cliquez sur le bouton d'envoi), mais les règles complètes sont dans `CLAUDE.md` de votre copie : faites donc votre recherche d'emploi dans votre copie.

## Licence

MIT

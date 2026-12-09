# lucky-break

[English](README.md) | [Español](README.es.md) | Français | [Deutsch](README.de.md)

Un kit de recherche d'emploi que Claude mène pour vous. Vous discutez ; Claude vous interroge sur votre travail, tient une banque de faits avec tout ce que vous avez fait et, à partir d'elle, prépare des CV sur mesure, des réponses de formulaires et des lettres de motivation, suit vos candidatures, trouve des offres et vous aide à préparer vos entretiens. Chaque affirmation repose sur quelque chose que vous avez dit : rien dans votre CV n'est inventé.

J'ai construit ceci pendant ma propre recherche d'emploi en 2026, et cela m'a aidé à décrocher une offre. Je partage la chance. (Edgar)

## Ce qu'il vous faut

- Un abonnement payant à Claude qui inclut [Claude Code](https://claude.com/claude-code).
- Un compte GitHub gratuit (github.com). C'est là que vit votre copie privée du kit.
- Environ 30 minutes pour la première conversation. Votre CV actuel ou un export PDF de LinkedIn aide, mais vous pouvez commencer sans.

Pas besoin de savoir programmer, et pour commencer sur le web il n'y a rien à installer.

## Démarrer en trois étapes

1. **Créez votre copie privée.** Sur cette page, cliquez sur le bouton vert **Use this template** (utiliser ce modèle), puis sur **Create a new repository** (créer un nouveau dépôt). Donnez-lui le nom que vous voulez, choisissez **Private** (privé) et cliquez sur **Create repository** (créer le dépôt). N'utilisez pas **Fork** : un fork d'un dépôt public ne peut pas être rendu privé, et cette copie contiendra vos données personnelles (votre téléphone, vos prétentions salariales, vos notes privées).
2. **Ouvrez votre copie dans Claude Code.** L'une de ces options convient :
   - Sur le web : allez sur claude.ai/code et choisissez votre nouveau dépôt (il vous demandera de connecter votre compte GitHub).
   - Dans l'application de bureau Claude : lancez une session Code et choisissez votre dépôt.
   - Dans un terminal : faites un `git clone` de votre dépôt, entrez-y avec `cd` et lancez `claude`.
3. **Dites « configure-moi »** (ou « set me up » ; vous pouvez écrire dans votre langue). Claude prend le relais.

Après environ 30 minutes de discussion, vous aurez un profil, une banque de faits et un premier CV. Ensuite, collez le lien d'une offre et dites « postule », ou demandez à quoi candidater aujourd'hui.

## Langues

Claude vous parle dans la langue dans laquelle vous lui écrivez. Il rédige votre CV, vos lettres et vos réponses de formulaires dans la langue de chaque offre, sauf indication contraire, et peut tenir un CV de base par langue. Les titres de rubriques du CV existent déjà en anglais, espagnol, français et allemand ; pour toute autre langue, ils peuvent être définis à la main. Le kit contient aussi des notes sur les usages de chaque pays pour le CV (photo, données personnelles, longueur, lettres) ; Claude les prend comme des indications, pas comme des règles.

## Ce que vous pouvez demander

| Dites | Ce qui se passe |
|---|---|
| « configure-moi » / « mets à jour mon profil » | L'entretien de départ (`setup`) |
| un lien d'offre, ou « aide-moi à postuler chez X » | Verdict d'adéquation, ligne dans le suivi, CV sur mesure, réponses rédigées, formulaire rempli jusqu'au bouton d'envoi (`apply`) |
| « fais-moi un CV pour cette offre » | Un CV sur mesure, vérifié par rapport à l'offre (`cv`) |
| « trouve-moi des offres » | Des offres qui correspondent à votre profil, ajoutées au suivi (`scout`) |
| « j'ai un entretien mardi » | Recherches, questions probables reliées à vos histoires, entretien simulé (`prep`) |
| « j'ai aussi dirigé le projet X... » | Enregistré dans votre banque de faits pour la prochaine fois |

## Ce que Claude ne fera jamais

- Cliquer sur le bouton d'envoi à votre place, envoyer un message ou un e-mail pour vous, ni accepter une offre. Cela, c'est vous.
- Inventer une compétence, un chiffre, un intitulé de poste ou une date. Si un fait n'est pas dans votre banque de faits, il ne figure pas dans votre CV.
- Modifier votre LinkedIn ou d'autres profils publics sans que vous ayez approuvé le texte exact.
- Envoyer vos données vers un dépôt public. Avant d'enregistrer votre travail sur GitHub, Claude vérifie que votre dépôt est privé ; s'il ne l'est pas, il garde les modifications sur votre ordinateur uniquement et vous explique comment corriger cela.

## Confidentialité

Vos données ne vivent que dans votre propre dépôt privé, dans les dossiers `me/` et `jobs/`. Rien n'est envoyé à l'auteur de ce kit. Claude lit vos fichiers dans votre session Claude, avec vos propres comptes Claude et GitHub, comme dans n'importe quelle autre conversation avec lui.

## Ce que vous obtenez

```
me/          vos données : profil, banque de faits, voix, CV de base (cv.json), leçons, fichiers que vous avez partagés
jobs/        STATUS.md (notes entre deux conversations), CSV de suivi, variantes de CV et PDF, offres, notes sur les entreprises, préparation
kit/         les scripts (cv, check, recherche de faits, suivi) et le guide que suit Claude
.claude/     les skills : setup, apply, cv, scout, prep
examples/    des exemples complets et fictifs : Maya (ingénieure backend, anglais), Lucía (infirmière, espagnol), Claire (assistante de direction, français), Jonas (mécanicien industriel, allemand)
```

Les scripts sont du Python simple (`pip install -r requirements.txt` ; Claude le fait pour vous) : `kit/scripts/cv.py` produit un PDF à une colonne, compatible avec les logiciels de recrutement (ATS), et une copie texte ; `check.py` le vérifie comme le ferait un logiciel de suivi des candidatures et un filtre IA ; `facts.py` cherche dans votre banque de faits ce que demande une offre ; `tracker.py` tient les CSV des candidatures et des offres à regarder. Vous préférez Google Sheets pour le suivi ? Dites-le pendant la configuration.

## Mises à jour

De nouvelles versions du kit sont publiées de temps en temps (voir `CHANGELOG.md`). Pour en obtenir une, demandez à Claude de mettre le kit à jour, ou lancez vous-même `sh kit/update.sh`. La commande télécharge la dernière version du kit (instructions, skills, scripts, exemples et ce README) et remplace vos fichiers du kit par elle. Elle ne touche jamais à vos dossiers `me/` et `jobs/`. Elle s'arrête si vous avez modifié des fichiers du kit sans avoir enregistré ces modifications, pour qu'aucun de vos fichiers ne soit écrasé par surprise. Une fois terminé, relisez ce qui a changé et faites un commit. Si votre copie ne vient pas de ce dépôt, vous pouvez donner l'adresse (ou le chemin d'un dossier) après la commande : `sh kit/update.sh <adresse>`.

## Comme plugin

Vous pouvez aussi ajouter ce dépôt comme marketplace de plugins Claude Code, ce qui rend les skills (`setup`, `apply`, `cv`, `scout`, `prep`) disponibles dans n'importe quelle session Claude Code :

```
/plugin marketplace add EdgarBarrantes/lucky-break
/plugin install lucky-break@lucky-break
```

Ensuite, `/lucky-break:setup`, `/lucky-break:apply`, etc. Soyez clair sur ce que cela fait et ne fait pas : le plugin ne vous donne que les skills. Vos données restent dans votre propre copie du modèle, et le guide et les scripts sont dans cette copie. Dans votre copie, vous n'avez pas besoin du plugin, car les skills y sont déjà.

## Licence

MIT

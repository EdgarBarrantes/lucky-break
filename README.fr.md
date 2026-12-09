# lucky-break

[English](README.md) | [Español](README.es.md) | Français | [Deutsch](README.de.md)

Un kit de recherche d'emploi piloté par Claude pour vous. Vous discutez ; Claude vous interroge sur votre travail, tient une banque de faits avec tout ce que vous avez fait et, à partir d'elle, prépare des CV sur mesure, des réponses de formulaires et des lettres de motivation, suit vos candidatures, trouve des offres et vous aide à préparer vos entretiens. Claude a pour consigne de n'utiliser que ce que vous avez dit : chaque affirmation de votre CV devrait donc remonter à vos propres mots.

J'ai créé ce kit pendant ma propre recherche d'emploi en 2026. Il m'a aidé à décrocher une offre en moins de trois semaines, dans le marché actuel. J'espère qu'il vous portera chance aussi. (Edgar)

## Ce qu'il vous faut

- Un abonnement payant à Claude qui inclut [Claude Code](https://claude.com/claude-code).
- Environ 30 minutes pour la première conversation. Votre CV actuel ou un export PDF de LinkedIn aide, mais vous pouvez commencer sans.
- Python sur votre ordinateur, pour fabriquer le PDF de votre CV. Claude installe lui-même les deux petits paquets nécessaires. Si Python lui-même manque, Claude fabrique quand même votre CV (il s'ouvre dans votre navigateur, où vous pouvez l'enregistrer en PDF) et, sous Windows, peut proposer d'installer Python pour vous (pas sur tous les ordinateurs).
- Un compte GitHub gratuit (github.com), mais seulement pour la deuxième voie ci-dessous.

Pas besoin de savoir programmer.

## Démarrer (la voie facile) : le plugin

1. **Ajoutez le plugin.**
   - Dans l'application de bureau Claude ou sur claude.ai : **Customize** (personnaliser), puis **Plugins**, puis **Add** (ajouter), puis **Add marketplace** (ajouter une marketplace). Saisissez `EdgarBarrantes/lucky-break`, puis installez **lucky-break**.
   - Dans Claude Code, dans un terminal : `/plugin marketplace add EdgarBarrantes/lucky-break`, puis `/plugin install lucky-break@lucky-break`.
   - Les noms des menus peuvent changer ; vous retrouverez toujours le plugin grâce au nom de ce dépôt, EdgarBarrantes/lucky-break.
2. **Créez un dossier neuf et vide** pour votre recherche d'emploi (par exemple « job-search » dans Documents) et ouvrez-le dans Claude. Pas un dossier qui contient d'autres projets, ni tout votre dossier personnel (sinon Claude vous demandera un dossier vide). Dans l'application de bureau : l'onglet Code, puis choisissez le dossier. Dans un terminal : placez-vous dans le dossier avec `cd` et lancez `claude`.
3. **Dites « aide-moi à démarrer »** (dans votre langue). Claude met dans ce dossier tout ce dont il a besoin et prend le relais.

Après environ 30 minutes de discussion, vous aurez un profil, une banque de faits et un premier CV. Ensuite, collez le lien d'une offre et dites « aide-moi à postuler », ou demandez à quelles offres postuler aujourd'hui.

Ce qui a été testé : Claude Code dans un terminal sous Linux, et des tests automatiques sous Windows et Linux. Cowork et l'application de bureau utilisent le même système de plugins, mais ont été moins testés. Vos retours sont les bienvenus sur la [page des issues](https://github.com/EdgarBarrantes/lucky-break/issues).

## L'autre voie : votre copie privée sur GitHub (modèle)

Choisissez-la si vous voulez utiliser Claude Code sur le web (il lui faut un dépôt GitHub, c'est-à-dire un dossier de projet stocké sur GitHub), ou si vous voulez que votre recherche d'emploi soit sauvegardée dans votre propre dépôt GitHub privé.

1. **Créez votre copie privée.** Sur cette page, cliquez sur le bouton vert **Use this template** (utiliser ce modèle), puis sur **Create a new repository** (créer un nouveau dépôt). Donnez-lui le nom que vous voulez, choisissez **Private** (privé) et cliquez sur **Create repository** (créer le dépôt). N'utilisez pas **Fork** : un fork d'un dépôt public ne peut pas être rendu privé, et cette copie contiendra vos données personnelles (votre numéro de téléphone, vos prétentions salariales, vos notes privées).
2. **Ouvrez votre copie dans Claude Code** : sur le web, à l'adresse claude.ai/code (il vous demandera de connecter votre compte GitHub), dans l'application de bureau (onglet Code), ou dans un terminal (`git clone` de votre dépôt, `cd`, puis `claude`).
3. **Dites « aide-moi à démarrer »** (dans votre langue).

Sur le web, et dans certains autres environnements, le travail de Claude peut être enregistré sur une branche à part (une version parallèle de vos fichiers). À la fin de la conversation, Claude vous le dira et vous demandera de la fusionner (ou d'ouvrir et de fusionner une pull request), pour que votre prochaine conversation parte de là.

## Langues

Claude vous parle dans la langue dans laquelle vous lui écrivez. Il rédige votre CV, vos lettres et vos réponses de formulaires dans la langue de chaque offre, sauf indication contraire, et peut tenir un CV de base par langue. Les titres de rubriques du CV existent déjà en anglais, espagnol, français, allemand, italien, portugais et néerlandais ; pour toute autre langue, ils peuvent être définis à la main. Le kit contient aussi des notes sur les usages de chaque pays pour le CV (photo, données personnelles, longueur, lettres) ; Claude les prend comme des indications, pas comme des règles.

## Ce que vous pouvez demander

| Dites | Ce qui se passe |
|---|---|
| « aide-moi à démarrer » / « mets à jour mon profil » | L'entretien de départ (`setup`) |
| un lien d'offre, ou « aide-moi à postuler chez X » | Verdict d'adéquation, ligne dans le suivi, CV sur mesure, réponses rédigées, formulaire rempli jusqu'au bouton d'envoi (`apply`) |
| « fais-moi un CV pour cette offre » | Un CV sur mesure, vérifié par rapport à l'offre (`cv`) |
| « trouve-moi des offres » | Des offres qui correspondent à votre profil, ajoutées au suivi (`scout`) |
| « j'ai un entretien mardi » | Recherches, questions probables reliées à vos exemples concrets, entretien simulé (`prep`) |
| « j'ai aussi dirigé le projet X... » | Enregistré dans votre banque de faits pour la prochaine fois |

## Ce que Claude a pour consigne de ne jamais faire

Ce sont les règles du kit pour Claude. Claude peut quand même se tromper : relisez ce qu'il rédige avant de l'utiliser.

- Cliquer sur le bouton d'envoi à votre place, envoyer un message ou un e-mail pour vous, ni accepter une offre. Ça, c'est à vous de le faire.
- Inventer une compétence, un chiffre, un intitulé de poste ou une date. La règle : si un fait n'est pas dans votre banque de faits, il ne figure pas dans votre CV.
- Modifier votre LinkedIn ou d'autres profils publics sans que vous ayez approuvé le texte exact.
- Envoyer vos données vers un dépôt public. Avant d'enregistrer votre travail sur GitHub, Claude a pour consigne de vérifier que votre dépôt est privé et, s'il ne peut pas le confirmer, de ne rien envoyer et de vous expliquer comment corriger cela ; il peut vous demander de regarder la page de votre dépôt et de lui dire ce que vous y voyez. Sur le web, le travail qui n'a pas été envoyé est perdu à la fin de la session : Claude règle donc ce point au début, avant l'entretien.

## Où vivent vos données

Tout se trouve dans `me/` et `jobs/` : dans le dossier que vous avez ouvert (voie plugin) ou dans votre dépôt privé (voie modèle). Rien n'est envoyé à l'auteur de ce kit. Claude lit vos fichiers dans votre propre session Claude, selon les conditions d'Anthropic pour votre abonnement, comme dans n'importe quelle autre conversation avec lui. Avec la voie plugin, rien ne quitte votre ordinateur sauf par cette session Claude. Il n'y a pas de sauvegarde automatique : copiez le dossier dans un endroit sûr de temps en temps. Plus de détails dans [PRIVACY.md](PRIVACY.md) (en anglais).

## Ce que vous obtenez

```
me/          vos données : profil, banque de faits, style d'écriture, CV de base (cv.json), leçons, fichiers que vous avez partagés
jobs/        STATUS.md (notes entre deux conversations), CSV de suivi, variantes de CV et PDF, offres, notes sur les entreprises, préparation
kit/         les scripts (cv, letter, check, recherche de faits, suivi) et le guide que suit Claude
.claude/     les skills : setup, apply, cv, scout, prep (copie issue du modèle uniquement)
examples/    des exemples complets et fictifs : Maya (ingénieure backend, anglais), Lucía (infirmière, espagnol), Claire (assistante de direction, français), Jonas (mécanicien industriel, allemand)
```

Dans un dossier de plugin, il n'y a pas de `.claude/` : les skills viennent du plugin. Si le dossier que vous ouvrez contient déjà d'autres fichiers, tout va dans un dossier `job-search` à l'intérieur, et une courte note `CLAUDE.md` est placée dans le dossier que vous avez ouvert et renvoie au dossier `job-search` qu'il contient.

Les scripts sont du Python simple (`pip install -r requirements.txt` ; Claude le fait pour vous) : `kit/scripts/cv.py` produit un PDF à une colonne, compatible avec les logiciels de recrutement (ATS), et une copie texte ; `letter.py` met une lettre de motivation en PDF d'une page ; `check.py` vérifie les points sur lesquels les logiciels ATS et les filtres IA butent souvent ; `facts.py` cherche dans votre banque de faits ce que demande une offre ; `tracker.py` tient les CSV des candidatures et des offres à regarder, que vous pouvez aussi ouvrir dans un tableur (gardez la ligne d'en-tête et enregistrez au format CSV). Vous préférez Google Sheets pour le suivi ? Dites-le pendant la configuration.

## Mises à jour

De nouvelles versions du kit sont publiées de temps en temps (voir `CHANGELOG.md`).

- **Voie plugin :** mettez le plugin à jour dans Claude (**Customize**, puis **Plugins**, ou `/plugin update lucky-break@lucky-break` dans le terminal). La prochaine fois que vous discutez dans votre dossier, Claude met lui-même à jour les fichiers du kit. Vos dossiers `me/` et `jobs/` ne sont jamais touchés.
- **Voie modèle :** demandez à Claude de mettre le kit à jour, ou lancez vous-même `sh kit/update.sh`. La commande remplace les fichiers propres au kit par la dernière version et conserve ceux que vous avez ajoutés. Vos dossiers `me/` et `jobs/` ne sont jamais touchés. Les modifications que vous avez faites dans des fichiers du kit (comme `CLAUDE.md` ou les skills) sont remplacées : mettez vos propres règles dans `me/profile.md`. La commande s'arrête si des fichiers du kit ont des modifications non enregistrées, et laisse le résultat prêt à être relu et validé (demandez à Claude, ou lancez `git diff --cached`). Si votre copie vient d'ailleurs, indiquez l'adresse après la commande : `sh kit/update.sh <adresse>`.

## Est-ce pour moi ?

- Il faut un abonnement payant à Claude qui inclut Claude Code.
- Claude peut se tromper. Relisez tout ce qu'il rédige avant de l'envoyer.
- Il ne postule pas à votre place et ne clique pas sur le bouton d'envoi. Cela, c'est à vous de le faire.
- Les titres de rubriques du CV existent déjà en sept langues (anglais, espagnol, français, allemand, italien, portugais, néerlandais) ; pour les autres langues, ils peuvent être fixés à la main.

## Questions, problèmes, idées

Ouvrez une issue sur la [page des issues](https://github.com/EdgarBarrantes/lucky-break/issues). Les issues sont publiques : ne collez ni votre CV ni aucune donnée personnelle. Pour signaler un problème de sécurité en privé, voir [SECURITY.md](SECURITY.md).

## Contribuer

Voir [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Licence

MIT

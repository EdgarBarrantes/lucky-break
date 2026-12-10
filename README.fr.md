# lucky-break

[English](README.md) | [Español](README.es.md) | Français | [Deutsch](README.de.md)

Un assistant de recherche d'emploi piloté par Claude pour vous, conçu pour les personnes qui ne sont pas programmeuses : n'importe quel métier, n'importe quel domaine. Vous discutez ; Claude fait le travail. Il vous interroge sur votre travail, tient une liste privée de tout ce que vous avez fait et, à partir d'elle, prépare des CV et des lettres de motivation pour chaque offre, remplit les formulaires de candidature (c'est vous qui appuyez sur Envoyer), suit vos candidatures, trouve des offres et vous aide à préparer vos entretiens. Claude a pour consigne de n'utiliser que ce que vous avez dit : chaque affirmation de votre CV devrait donc remonter à vos propres mots.

J'ai créé ce kit pendant ma propre recherche d'emploi en 2026. Il m'a aidé à décrocher une offre en moins de trois semaines, dans le marché actuel. J'espère qu'il vous portera chance aussi. (Edgar)

Site web : [edgarbarrantes.github.io/lucky-break/fr/](https://edgarbarrantes.github.io/lucky-break/fr/)

## Ce qu'il vous faut

- L'application de bureau Claude, avec un abonnement payant à Claude.
- Environ 30 minutes pour la première conversation. Votre ancien CV aide si vous en avez un, mais vous pouvez commencer sans.

Rien d'autre, et rien de technique à savoir. (Claude utilise Python sur votre ordinateur pour le PDF et installe ce qu'il lui faut ; sans Python, votre CV s'ouvre dans votre navigateur et vous l'enregistrez en PDF. Un compte GitHub n'est utile que pour l'autre voie, tout en bas.)

## Démarrer

1. **Téléchargez le dossier.** [Télécharger job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip). C'est un seul fichier : un dossier prêt à l'emploi pour votre recherche d'emploi, sans rien de personnel dedans.
2. **Décompressez-le.** Windows : clic droit sur le fichier, puis **Extraire tout**. Mac : double-clic sur le fichier. Déplacez ensuite le dossier `job-search` sur le Bureau ou dans Documents. Si, en l'ouvrant, vous ne voyez qu'un autre dossier `job-search`, utilisez celui qui est à l'intérieur.
3. **Ouvrez-le dans Claude et dites bonjour.** Dans l'application de bureau Claude, cliquez sur l'onglet **Code**, choisissez le dossier `job-search` et écrivez bonjour ou « aidez-moi à trouver un emploi », dans votre langue. Claude prend le relais.

**Vous préférez l'ajouter comme plugin ?** Dans l'application de bureau Claude, cliquez sur **Customize** (personnaliser), puis sur **Plugins**, puis sur **Add** (ajouter) et **Add marketplace** (ajouter une marketplace). Saisissez `EdgarBarrantes/lucky-break` et validez. Cliquez ensuite sur **Install** (installer) à côté de **lucky-break**. Avec le plugin, vous partez d'un dossier vide : créez un nouveau dossier appelé `job-search`, choisissez-le dans l'onglet **Code** et dites bonjour.

- Si l'ajout par nom n'est pas proposé sur votre ordinateur : sur cette page, ouvrez **Releases** (à droite), téléchargez le fichier `lucky-break.zip`, puis cliquez sur **Customize**, **Plugins**, **Add**, **Upload plugin** (téléverser un plugin) et choisissez ce fichier.

Ce qui a été testé : Claude Code dans un terminal sous Linux, et des tests automatiques sous Windows et Linux. L'application de bureau et Cowork utilisent le même système de plugins, mais ont été moins testés. Si vous l'essayez là, les notes d'un premier testeur sont très bienvenues sur la [page des issues](https://github.com/EdgarBarrantes/lucky-break/issues).

## Et ensuite

La première fois, Claude discute avec vous environ 30 minutes : votre travail, ce que vous cherchez, ce dont vous êtes fier ou fière. À la fin, vous avez un premier CV. Ensuite, une journée ordinaire est courte : collez le lien d'une offre et dites « aide-moi à postuler », et vous recevez une évaluation de l'adéquation, un CV fait pour cette offre et des réponses rédigées à relire. Ou demandez à quelles offres postuler aujourd'hui. Vos CV et lettres terminés sont dans le dossier `jobs`, puis `cv`, puis `pdf`.

## Langues

Claude vous parle dans la langue dans laquelle vous écrivez. Il rédige votre CV, vos lettres et vos réponses de formulaires dans la langue de chaque offre, sauf si vous dites autre chose. Les titres de sections du CV existent déjà en anglais, espagnol, français, allemand, italien, portugais et néerlandais ; pour toute autre langue, ils peuvent être réglés à la main. Claude a aussi des notes sur les usages du CV par pays (photo, longueur, lettres) et les traite comme des indices, pas comme des règles.

## Ce que vous pouvez demander

| Vous dites | Ce qui se passe |
|---|---|
| « aidez-moi à trouver un emploi » / « mets à jour mon profil » | L'entretien qui construit votre profil |
| le lien d'une offre, ou « aide-moi à postuler chez X » | Avis sur l'adéquation, entrée dans votre liste, CV sur mesure, réponses rédigées, formulaire rempli jusqu'au bouton d'envoi |
| « fais-moi un CV pour cette offre » | Un CV sur mesure, vérifié par rapport à l'offre |
| « trouve-moi des offres » | Des offres qui correspondent à votre profil, ajoutées à votre liste |
| « cherche-moi de nouvelles offres tous les lundis et jeudis » | Une recherche régulière qui vous laisse une courte liste prête (demande les tâches planifiées de l'application de bureau Claude ; Claude la propose une seule fois) |
| « j'ai un entretien mardi » | Recherches, questions probables reliées à vos histoires, un entretien d'entraînement |
| « j'ai aussi dirigé le projet X... » | Enregistré pour la prochaine fois |

## Ce que Claude a pour consigne de ne jamais faire

Ce sont les règles du kit pour Claude. Il peut quand même se tromper : relisez ce qu'il rédige.

- Appuyer sur Envoyer à votre place, envoyer un message ou un e-mail pour vous, ou accepter une offre. Cela, c'est vous.
- Inventer une compétence, un chiffre, un titre de poste ou une date. La règle : si ce n'est pas dans votre liste privée de faits, cela ne va pas dans votre CV.
- Modifier votre LinkedIn ou d'autres profils publics sans que vous ayez approuvé le texte exact.
- Mettre vos données quelque part de public. Avant d'enregistrer une copie en ligne (seulement si vous le mettez un jour en place), Claude a pour consigne de vérifier que l'endroit est privé et, s'il ne peut pas le confirmer, de ne pas l'enregistrer et de vous dire comment corriger.

## Où vivent vos données

Dans le dossier que vous avez ouvert, sur votre ordinateur, que vous utilisiez le dossier prêt à l'emploi (`job-search.zip`), le plugin ou le modèle : votre profil et vos faits dans `me`, vos candidatures et CV dans `jobs`. Rien n'est envoyé à l'auteur de ce kit. Claude lit vos fichiers dans votre propre conversation avec Claude, selon les conditions d'Anthropic pour votre abonnement, comme dans n'importe quelle conversation avec lui. Il n'y a pas de sauvegarde automatique : copiez le dossier ailleurs, en lieu sûr, de temps en temps. Plus de détails dans [PRIVACY.md](PRIVACY.md).

## Mises à jour

De nouvelles versions sortent de temps en temps (voir `CHANGELOG.md`). Mettez le plugin à jour dans Claude (**Customize**, puis **Plugins**) ; la prochaine fois que vous discutez dans votre dossier, Claude met ses propres fichiers à jour. Vos fichiers ne sont jamais touchés. Dans un dossier prêt à l'emploi, ouvrez-le dans Claude et dites « update lucky-break » (Claude demande d'abord), ou téléchargez de nouveau `job-search.zip`, décompressez-le et copiez vos dossiers `me` et `jobs` dans le nouveau dossier. Une mise à jour ne remplace jamais `me` ni `jobs`.

## Est-ce pour moi ?

C'est pour vous si vous cherchez du travail dans presque n'importe quel domaine (infirmerie, mécanique, assistanat, enseignement, design), si vous voulez discuter et laisser Claude s'occuper de la rédaction et de la paperasse, et si cela ne vous gêne pas de tout relire avant l'envoi. Il faut l'application de bureau Claude et un abonnement payant à Claude.

Ce n'est pas pour vous si vous êtes développeur ou développeuse et voulez balayer beaucoup de sites d'emploi en masse ou travailler avec des tableaux de bord et des scripts : les outils pour développeurs vous serviront mieux. Il ne postule pas non plus à votre place : Claude rédige, vous appuyez sur Envoyer.

## Questions, problèmes, idées

Ouvrez une issue sur la [page des issues](https://github.com/EdgarBarrantes/lucky-break/issues). Les issues sont publiques : ne collez pas votre CV ni de données personnelles. Pour signaler un problème de sécurité en privé, voir [SECURITY.md](SECURITY.md).

## Pour les curieux de technique

**Ce que le plugin exécute tout seul.** Au début de chaque conversation, il affiche une note fixe (un simple `echo` : aucun programme, aucun réseau) qui indique à Claude ce que signifie un dossier vide ou un dossier de recherche d'emploi. Dans les autres dossiers, la note dit qu'elle ne s'applique pas.

**Dans un terminal.** Dans Claude Code : `/plugin marketplace add EdgarBarrantes/lucky-break`, puis `/plugin install lucky-break@lucky-break`. Créez un dossier vide, faites `cd` dedans, lancez `claude` et dites « aidez-moi à trouver un emploi ». Mise à jour avec `/plugin update lucky-break@lucky-break`. Si le dossier que vous ouvrez contient déjà d'autres fichiers, tout va dans un dossier `job-search` à l'intérieur, avec une courte note `CLAUDE.md` à l'extérieur qui le désigne.

**L'autre voie : votre copie privée sur GitHub (modèle).** Pour Claude Code sur le web (il lui faut un dépôt GitHub, un dossier de projet stocké sur GitHub), ou une sauvegarde dans votre propre dépôt privé.

1. Sur cette page, cliquez sur le bouton vert **Use this template** (utiliser ce modèle), puis sur **Create a new repository** (créer un nouveau dépôt). Donnez-lui un nom, choisissez **Private** (privé) et cliquez sur **Create repository**. N'utilisez pas **Fork** : un fork d'un dépôt public ne peut pas être rendu privé, et cette copie contiendra vos données personnelles (téléphone, prétentions salariales, notes privées).
2. Ouvrez votre copie dans Claude Code : sur le web à l'adresse claude.ai/code (il vous demandera de connecter votre compte GitHub), dans l'application de bureau (onglet Code), ou dans un terminal (`git clone` de votre dépôt, `cd`, puis `claude`).
3. Dites « aidez-moi à trouver un emploi ».

Sur le web, le travail de Claude peut être enregistré sur une branche à part (une version parallèle de vos fichiers) ; à la fin de la conversation, Claude vous demande de la fusionner. Avant de pousser quoi que ce soit, Claude a pour consigne de vérifier que votre dépôt est privé. Sur le web, le travail non poussé est perdu à la fin de la session.

**Mettre à jour la voie modèle.** Demandez à Claude de mettre le kit à jour, ou lancez vous-même `sh kit/update.sh`. Il remplace les fichiers propres au kit et garde ceux que vous avez ajoutés ; `me/` et `jobs/` ne sont jamais touchés. Les modifications que vous faites aux fichiers du kit sont remplacées : mettez vos propres règles dans `me/profile.md`. Il s'arrête si des fichiers du kit ont des modifications non enregistrées et laisse le résultat préparé pour relecture (`git diff --cached`). Si votre copie vient d'ailleurs : `sh kit/update.sh <adresse>`.

**Ce que contient le dossier.**

```
me/          vos données : profil, banque de faits, voix, CV de base, leçons, fichiers partagés
jobs/        notes d'état, CSV de suivi, variantes de CV et PDF, offres, notes sur les entreprises, préparation
kit/         les scripts et le guide que suit Claude
.claude/     les skills : setup, apply, cv, scout, prep (copie modèle seulement)
examples/    exemples fictifs : Maya, Lucía, Claire, Jonas (copie modèle seulement)
```

Un dossier de plugin ne contient que `CLAUDE.md`, `AGENTS.md`, `requirements.txt`, `READ ME.txt`, `kit/`, `me/` et `jobs/` ; les skills et `examples/` restent dans le plugin.

**Les scripts** sont du Python simple (`pip install -r requirements.txt` ; Claude le fait pour vous) : `cv.py` fabrique un PDF d'une colonne que les systèmes de suivi des candidatures (ATS, les logiciels avec lesquels les employeurs trient les CV) lisent bien ; `letter.py` une lettre d'une page ; `check.py` vérifie ce qui fait trébucher les analyseurs ATS et les filtres IA ; `facts.py` cherche dans votre banque de faits selon une offre ; `tracker.py` tient les CSV des candidatures et des pistes (ouvrez-les dans un tableur, gardez la ligne d'en-tête). Vous préférez Google Sheets pour le suivi ? Dites-le pendant la mise en route.

**Contribuer.** Voir [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Licence

MIT

# lucky-break

[English](README.md) | [Español](README.es.md) | Français | [Deutsch](README.de.md)

Un assistant de recherche d'emploi piloté par Claude pour vous. Il est conçu pour les personnes qui ne sont pas programmeuses : n'importe quel métier, n'importe quel domaine.

J'ai créé ce kit pendant ma propre recherche d'emploi en 2026. Il m'a aidé à décrocher une offre en moins de trois semaines, dans le marché actuel. J'espère qu'il vous portera chance aussi. (Edgar)

Site web : [edgarbarrantes.github.io/lucky-break](https://edgarbarrantes.github.io/lucky-break/)

## Démarrer

Il vous faut Claude (l'application de bureau ou Claude Code) avec un abonnement Claude payant, et environ 30 minutes.

1. **Ajoutez le plugin.** Dans l'application Claude : **Customize**, **Plugins**, **Add**, **Add marketplace**, saisissez `EdgarBarrantes/lucky-break`, puis **Install** à côté de lucky-break. Dans Claude Code, saisissez ceci (version 2.1.275 ou plus récente) :

   ```
   /plugin install lucky-break --marketplace EdgarBarrantes/lucky-break
   ```
2. **Ouvrez un dossier.** Un dossier vide est idéal, par exemple un nouveau dossier `job-search` sur le Bureau. Dans l'application Claude, cliquez sur l'onglet **Code** et choisissez-le.
3. **Dites "aide-moi à trouver un emploi"**, dans votre langue.

Vous préférez un dossier tout prêt ? [Obtenez job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip), décompressez-le, ouvrez ce dossier dans Claude et dites bonjour. Plus d'aide, en quatre langues : [le site web](https://edgarbarrantes.github.io/lucky-break/).

## Ce que vous pouvez dire

- Un lien vers une offre, ou "aidez-moi à postuler"
- "Fais-moi un CV pour cette offre"
- "Trouve-moi des offres"
- "J'ai un entretien mardi"

## Bon à savoir

- Rien n'est installé ni exécuté sur votre ordinateur. Claude lit et écrit seulement des fichiers dans votre dossier. Votre CV est un fichier qui s'ouvre dans votre navigateur : vous l'enregistrez en PDF depuis là (Ctrl+P, ou Cmd+P sur Mac, puis "Enregistrer au format PDF").
- Claude n'appuie jamais sur Envoyer et n'envoie rien à votre place, et il a pour consigne de ne rien inventer dans votre CV. Relisez tout de même ce qu'il écrit.
- Vos données restent dans ce dossier, sur votre ordinateur. Plus de détails dans [PRIVACY.md](PRIVACY.md).
- Les CV sont prêts en anglais, espagnol, français, allemand, italien, portugais et néerlandais.
- C'est gratuit et open source ([MIT](LICENSE)).

## Aide

Questions ou problèmes : la [page des issues](https://github.com/EdgarBarrantes/lucky-break/issues). Elle est publique : ne collez pas de données personnelles.

Comment c'est fait, contribuer : [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md)

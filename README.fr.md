# lucky-break

[English](README.md) | [Español](README.es.md) | Français | [Deutsch](README.de.md)

Un assistant de recherche d'emploi piloté par Claude pour vous. Il est conçu pour les personnes qui ne sont pas programmeuses : n'importe quel métier, n'importe quel domaine.

J'ai créé ce kit pendant une recherche et il m'a aidé à obtenir des offres dans le marché actuel. J'espère qu'il vous portera chance aussi. :)

Site web : [edgarbarrantes.github.io/lucky-break](https://edgarbarrantes.github.io/lucky-break/)

## Démarrer

Il vous faut Claude et environ 30 minutes. Deux façons de faire.

**Avec un dossier** (abonnement Claude payant ; rien à gérer) :

1. **Ajoutez le plugin.** Dans l'application Claude : **Customize**, **Plugins**, **Add**, **Add marketplace**, saisissez `EdgarBarrantes/lucky-break`, puis **Install** à côté de lucky-break. Dans Claude Code, saisissez ceci (version 2.1.275 ou plus récente) :

   ```
   /plugin install lucky-break --marketplace EdgarBarrantes/lucky-break
   ```
2. **Ouvrez un dossier.** Un dossier vide est idéal, par exemple un nouveau dossier `job-search` sur le Bureau. Dans l'application Claude, cliquez sur l'onglet **Code** et choisissez-le.
3. **Dites "aide-moi à trouver un emploi"**, dans votre langue.

**Dans le chat Claude ordinaire** (nouveau) : selon la documentation d'Anthropic, le chat gratuit accepte les plugins. Importez [lucky-break-plugin.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/lucky-break-plugin.zip) sous **Customize**, **Plugins** (ou ajoutez le plugin comme ci-dessus). Jamais essayé sur un vrai compte gratuit (simulation seulement). Puis dites "aide-moi à trouver un emploi". Vous gardez un seul fichier, `my-job-search.txt` : Claude vous le remet à la fin, vous le joignez la fois suivante. Pour le CV en fichier, activez "Code execution and file creation" dans Settings, Capabilities.

Ou un dossier tout prêt : [job-search.zip](https://github.com/EdgarBarrantes/lucky-break/releases/latest/download/job-search.zip).

## Bon à savoir

- Rien n'est installé sur votre ordinateur. Votre CV est un fichier qui s'ouvre dans votre navigateur : vous l'enregistrez en PDF depuis là (Ctrl+P, ou Cmd+P sur Mac, puis "Enregistrer au format PDF").
- Claude n'appuie jamais sur Envoyer et n'envoie rien à votre place, et il a pour consigne de ne rien inventer dans votre CV. Relisez tout de même ce qu'il écrit.
- Vos données restent dans votre dossier, ou dans le fichier que vous gardez et l'historique de vos chats Claude (conditions d'Anthropic). Plus dans [PRIVACY.md](PRIVACY.md).
- C'est gratuit et open source ([MIT](LICENSE)).

## Aide

Questions ou problèmes : la [page des issues](https://github.com/EdgarBarrantes/lucky-break/issues). Elle est publique : ne collez pas de données personnelles.

Comment c'est fait, contribuer : [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md)

# Project Mapper — instructions en français

[English instructions](../SKILL.md)

## Délimiter la demande

Identifie le périmètre demandé (projet, dossier, module ou flux) et le dossier documentaire de sortie. Pour un flux précis, suis ses étapes jusqu’à sa réponse ou son résultat, en respectant les branches et les appels conditionnels du code. Utilise `docs/diagrams/` à la racine du projet par défaut. Un dossier explicitement demandé le remplace. Si une ambiguïté empêche de choisir le périmètre, pose une seule question ciblée.

## Lire les sources

- Pars des points d’entrée, des routes, des imports, des modèles et de la configuration utile. Vérifie les liens et les cardinalités avant de les représenter. Annote « déduit » (ou son équivalent dans la langue de la demande) tout détail inféré et indique brièvement sur quoi il repose.
- Exclue `.git/`, `node_modules/`, `vendor/`, `dist/`, `build/`, `target/` et `.venv/`, ainsi que les fichiers `.env*` sauf `.env.example`, `*.pem`, `*.key`, `id_rsa*`, `*credentials*` et `*secret*`. Applique ces exclusions dès la recherche et aux lectures directes.
- Si le périmètre est vide ou illisible, signale-le sans créer de fichier ni de dossier. Pour un très gros projet, commence par une vue d’ensemble et approfondis sur demande.
- Écarte toute valeur sensible, y compris lue dans un fichier ordinaire ou dans `.env.example`. Dans la documentation et le compte rendu, cite le nom de la variable ou du service sans recopier de mot de passe, jeton, clé ou chaîne de connexion.

## Choisir et écrire les diagrammes

Lis le [catalogue des diagrammes](diagram-catalog.fr.md) avant de choisir le type Mermaid. Résous ce lien depuis le dossier contenant ces instructions, y compris en installation globale. Le projet cible détermine uniquement les chemins des sources et des livrables.

Produis de 1 à 5 diagrammes par demande, avec environ 15 nœuds au plus par diagramme. Utilise un seul diagramme pour un sujet qui tient dans cette limite. Découpe par sous-système si nécessaire. Rédige dans la langue de la demande. Consacre un fichier Markdown par sujet, par exemple `architecture.md`, avec les éléments suivants.

- Un titre et 2 à 4 phrases expliquant les éléments et les liens essentiels.
- Un bloc clôturé `mermaid` et, si la forme ou la couleur encode une information, une légende. Double chaque indication de couleur par un libellé ou une forme.
- Donne aux nœuds et aux flèches des libellés courts et précis. Si le nom d’un composant prête à confusion, conserve son nom dans les sources et précise le rôle vérifié dans le code. Nomme l’opération sur chaque flèche et précise le mode ou la condition si cela change son sens.
- Si les croisements de flèches ou les libellés répétés rendent le chemin principal difficile à suivre, répartis les éléments par sous-système ou par flux. Explique dans le texte les relations secondaires utiles au périmètre demandé.
- Les chemins des sources effectivement consultées, relatifs à la racine du projet.

Limite les écritures persistantes au dossier de sortie. Préserve les sources et la configuration du projet, même si elles se trouvent dans ce dossier. Vérifie que les chemins résolus des fichiers à écrire restent dans la sortie, y compris en présence de liens ou de jonctions.

Relis l’index et les diagrammes existants pour retrouver un sujet déjà traité. Mets à jour son fichier sur place. Crée ou mets à jour `<sortie>/README.md` avec un lien relatif et une phrase par diagramme. Conserve les entrées valides, ajoute les entrées manquantes et supprime les doublons.

## Validation

Relis les sources citées, les liens de l’index et les limites d’écriture. Vérifie aussi que le texte permet de comprendre chaque diagramme sans le voir.

1. Cherche un `mmdc` installé avec `Get-Command mmdc -ErrorAction SilentlyContinue` (PowerShell), `where.exe mmdc` (`cmd`) ou `command -v mmdc` (POSIX). Une recherche vide ou un code non nul indique une absence. Si `npx` est disponible et que l’utilisateur accepte le téléchargement, utilise `npx -y @mermaid-js/mermaid-cli@12.2.0` en remplacement de `mmdc`.
2. Crée un dossier temporaire hors du dépôt avant le rendu. Lance `mmdc -i <fichier.md> -o <tmp>/out.md` pour chaque fichier produit. Cite les chemins qui contiennent des espaces. Le fichier `out.md` et les SVG qui l’accompagnent restent dans ce dossier temporaire. Si un ancien fichier contient plusieurs blocs Mermaid, copie chaque bloc dans un Markdown temporaire et valide-les un par un dans l’ordre. Mermaid CLI peut traiter plusieurs blocs en parallèle.
3. Un code 0 confirme le rendu des blocs traités (`$LASTEXITCODE` dans PowerShell). En cas de code non nul, lis le diagnostic. Si le premier bloc en erreur contient un défaut de syntaxe, corrige-le dans le Markdown source et relance. Compte au plus deux corrections pour ce bloc au cours de la validation. S’il échoue encore, arrête le rendu et rapporte le fichier, le bloc et le diagnostic, en indiquant que les blocs suivants restent à vérifier.
4. Si le moteur est indisponible (outil absent, téléchargement refusé, réseau inaccessible, Chromium indisponible), relis chaque bloc avec le catalogue et indique « rendu non vérifié » dans le compte rendu.
5. Nettoie le dossier temporaire sur succès, erreur ou interruption normale. Les exemples ci-dessous montrent un passage. Garde le même nettoyage si tu enchaînes des rendus ou des reprises.

PowerShell (`$fichier` contient le chemin du Markdown) :

```powershell
$tmp = $null
try {
    $tmp = (New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ("project-mapper-" + [guid]::NewGuid())) -ErrorAction Stop).FullName
    # Vérifier que $tmp est hors du dépôt avant de lancer le rendu.
    mmdc -i $fichier -o (Join-Path $tmp 'out.md')
    $codeRendu = $LASTEXITCODE
} finally {
    if ($tmp -and (Test-Path -LiteralPath $tmp)) {
        Remove-Item -LiteralPath $tmp -Recurse -Force
    }
}
```

Shell POSIX (`fichier` contient le chemin du Markdown) :

```sh
(
    tmp=$(mktemp -d) || exit 1
    trap 'rm -rf -- "$tmp"' EXIT
    trap 'exit 130' INT
    trap 'exit 143' TERM
    # Vérifier que $tmp est hors du dépôt avant de lancer le rendu.
    mmdc -i "$fichier" -o "$tmp/out.md"
)
```

Le lecteur ouvre les fichiers dans un aperçu Markdown compatible Mermaid. Si le public cible ne dispose pas d’un tel aperçu, utilise `mmdc` pour joindre un SVG ou un PNG dans le dossier de sortie et relie-le au Markdown.

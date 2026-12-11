# Claude Code gratuit avec Qwen 4

Tout ce qui a servi au test de la vidéo « Claude Code gratuit : j'ai remplacé Opus par Qwen 4 » sur la chaîne YouTube
Boris Engineering. Le même Claude Code a fait trois travaux d'étudiant, une fois avec Opus 5.5 (abonnement Claude Pro), une
fois avec Qwen 4 en local sur une RTX 3060 de 12 Go. Un seul essai chacun, rien corrigé à la main. Testé les 10 et
11 décembre 2026 sous Linux, avec Ollama 0.40.21 et Claude Code 2.1.337.

## Ce que chaque IA a rendu

Les fichiers sont tels qu'ils sont sortis, sans retouche. Les pages HTML s'ouvrent d'un double-clic dans le navigateur.

| Travail | Opus 5.5 | Qwen 4 |
|---|---|---|
| L'exposé sur les hallucinations des IA | [PowerPoint](expose/opus/Hallucinations_IA_expose.pptx), [PDF](expose/opus/Hallucinations_IA_expose.pdf) | [PowerPoint](expose/qwen/Hallucinations-IA.pptx), [PDF](expose/qwen/Hallucinations-IA.pdf) |
| La fiche de révision | [fiche.html](revisions/opus/fiche.html) | [fiche.html](revisions/qwen/fiche.html) |
| Le QCM de quinze questions | [qcm.html](revisions/opus/qcm.html) | [qcm.html](revisions/qwen/qcm.html) |
| L'appli pour suivre ses notes | [index.html](appli/opus/index.html) | [index.html](appli/qwen/index.html) |
| Temps total | 9 minutes | 1 h 21 |

Le cours de statistiques donné aux deux IA est dans [cours/notes_de_cours.pdf](cours/notes_de_cours.pdf). C'est celui de
Sébastien Leurent (statistiques en L1 de psychologie), sous licence CC BY-SA 3.0. La fiche et le QCM qui en sont tirés
suivent la même licence.

## Les trois demandes, mot pour mot

**L'exposé**

> Je dois présenter un exposé de dix minutes sur les hallucinations des IA devant ma classe. Fais-moi le support en PowerPoint (un fichier .pptx) qui raconte ça comme une histoire : d'où viennent les hallucinations, pourquoi elles arrivent, et les cas célèbres, comme l'avocat américain qui a cité de fausses décisions de justice ou l'erreur de Google Bard pendant sa démonstration. Cherche sur Internet pour vérifier chaque fait, mets des images, et cite tes sources sur les diapos. Explique simplement, pour une classe qui n'y connaît rien.

**Le cours**

> J'ai un partiel de statistiques mercredi sur les chapitres 1 et 2 de mon cours (le fichier notes_de_cours.pdf dans ce dossier), et je n'y comprends rien. Fais-moi une fiche de révision claire dans fiche.html, qui tienne sur deux pages imprimées, puis un QCM interactif dans qcm.html : quinze questions tirées de ces deux chapitres, je clique sur une réponse, la page me dit si c'est juste avec une courte explication, et j'ai mon score à la fin.

**L'appli**

> Fais-moi une appli dans le navigateur pour suivre mes études, dans un seul fichier index.html que j'ouvre en double-cliquant. Je veux y mettre mes matières avec leur coefficient, mes notes avec leur coefficient, et voir ma moyenne par matière et ma moyenne générale se calculer toutes seules. Je veux aussi la liste de mes examens à venir avec le nombre de jours qui restent, et des séances de révision que je coche quand je les ai faites. Tout doit rester enregistré quand je ferme la page.

## L'installer chez toi

Il faut une carte graphique avec 12 Go de mémoire, comme la RTX 3060 du test.

**1. Ollama.** Télécharge-le sur https://ollama.com/download : un installateur pour Windows et pour Mac, une ligne à
copier pour Linux. Puis télécharge le modèle :

    ollama pull qwen4

**2. Claude Code.** Suis https://code.claude.com/docs/en/setup : une ligne pour Mac et Linux, une ligne PowerShell pour
Windows.

**3. Le contexte.** Par défaut, Ollama ne laisse que 4 096 tokens au modèle et Claude Code s'arrête sur une erreur. Le test
a tourné avec 131 072.

- Windows : dans PowerShell, `setx OLLAMA_CONTEXT_LENGTH 131072`, puis quitte Ollama depuis l'icône près de l'horloge et
  relance-le.
- Mac : dans le Terminal, `launchctl setenv OLLAMA_CONTEXT_LENGTH 131072`, puis quitte l'application Ollama et relance-la.
- Linux : `sudo systemctl edit ollama`, ajoute `Environment="OLLAMA_CONTEXT_LENGTH=131072"` sous `[Service]`, puis
  `sudo systemctl restart ollama`.

**4. Les deux délais.** Sans eux, Claude Code abandonne une réponse qui met plus de cinq minutes à venir et recommence :
l'exposé a tourné 55 minutes sans rendre de fichier. Copie [reglages/claude-settings.json](reglages/claude-settings.json)
dans le fichier `settings.json` du dossier `.claude` de ton dossier personnel (`C:\Users\<toi>\.claude\` sous Windows,
`~/.claude/` sur Mac et Linux). S'il existe déjà, ajoute seulement ses lignes.

**5. Lancer Claude Code branché sur Qwen 4.**

    ollama launch claude --model qwen4

**6. Internet sans compte.** La recherche intégrée de Claude Code ne répond pas avec un modèle local. Installe SearXNG
(https://docs.searxng.org/admin/installation.html) pour qu'il réponde sur `127.0.0.1:8888`, ajoute `json` dans
`search.formats` de son `settings.yml`, puis copie [reglages/CLAUDE.md](reglages/CLAUDE.md) dans le même dossier
`.claude` que plus haut. Ce fichier dit à Qwen 4 de passer par SearXNG.

**Dans VS Code**, les mêmes réglages vont dans les paramètres de l'extension Claude Code : copie
[reglages/vscode-settings.json](reglages/vscode-settings.json) dans ton `settings.json` de VS Code (Ctrl+Maj+P, puis
« Preferences: Open User Settings (JSON) », Cmd+Maj+P sur Mac).

Anthropic ne prend pas en charge Claude Code branché sur un autre modèle que les siens. Une mise à jour peut casser ces
réglages.

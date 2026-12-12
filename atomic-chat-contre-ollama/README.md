# Atomic Chat contre Ollama

Les fichiers du test de la vidéo « Atomic Chat vs Ollama : 3 fois plus rapide sur une carte de 12 Go ? » sur la chaîne
YouTube Boris Engineering. Même modèle des deux côtés (Qwen4-35B-A3B, fichier UD-Q4_K_M d'Unsloth), même carte (RTX 3060
12 Go, 32 Go de RAM), Linux, sans mot de passe administrateur. Atomic Chat 2.6.11, Ollama 0.40.22, Claude Code 2.1.346 côté
Atomic Chat et 2.1.337 côté Ollama. Testé le 12 décembre 2026, trois essais par mesure quand c'est écrit, un seul essai
pour le jeu. Tout est tel que c'est sorti.

## Ce qu'il y a dedans

| Dossier | Contenu |
|---|---|
| [demandes/](demandes/) | la demande courte (le minuteur) et la demande du jeu de serpent, mot pour mot |
| [journal-de-plantage/](journal-de-plantage/) | le générateur du journal de plantage d'un jeu fictif, sa vérification, et deux journaux prêts |
| [jeux/](jeux/) | le serpent rendu par Qwen 4 dans Atomic Chat et dans Ollama, sans retouche (s'ouvrent d'un double-clic) |
| [reglages/](reglages/) | ce que le clic de Claude Code écrit dans Atomic Chat |

## Refaire le test chez toi

Il faut une carte graphique avec 12 Go de mémoire pour ce fichier (environ 22 Go à télécharger) et 32 Go de RAM.

**1. Les deux logiciels.**
- Ollama : https://ollama.com/download (Windows, Mac, Linux).
- Atomic Chat : https://atomic.chat, ou la page Releases du projet AtomicBot-ai/Atomic-Chat sur GitHub. Sous Linux, c'est un
  fichier AppImage : `chmod +x` puis double-clic, aucun mot de passe. Au premier lancement, l'appli télécharge seule son
  moteur pour carte NVIDIA (874 Mo, 2 min 28 s chez nous).

**2. Le même fichier des deux côtés.** Télécharge le Qwen4-35B-A3B en UD-Q4_K_M d'Unsloth (deux morceaux GGUF). Dans
Atomic Chat, importe-le. Dans Ollama, crée un modèle qui pointe dessus : un fichier `Modelfile` d'une ligne,
`FROM /chemin/vers/le/dossier/UD-Q4_K_M`, puis `ollama create qwen4-unsloth -f Modelfile`.

**3. La longueur de conversation d'Ollama.** D'usine, Ollama ne donne que 4 096 tokens : le journal de 6 000 tokens est
refusé. Règle-la avant de lancer le serveur :

- Windows (PowerShell) : `setx OLLAMA_CONTEXT_LENGTH 17152`, puis quitte Ollama depuis l'icône près de l'horloge et relance-le.
- Mac : `launchctl setenv OLLAMA_CONTEXT_LENGTH 17152`, puis quitte et relance l'application.
- Linux : `OLLAMA_CONTEXT_LENGTH=17152 ollama serve`.

17 152 est la taille qu'Atomic Chat a choisie seul sur cette carte (10,86 Go de VRAM côté Ollama). Pour les très longs
journaux, monte à 131 072, comme pour Claude Code.

**4. Les mesures.** Donne la demande du fichier `demandes/minuteur.txt` au modèle dans chaque logiciel, trois fois, et note
les tokens par seconde. Pour la conversation longue, colle `journal-de-plantage/journal-10-minutes.txt` (6 000 tokens
environ) puis `journal-30-minutes.txt` (12 000 tokens environ), et demande de résumer, puis quelle est la cause du
plantage. La bonne réponse est dans `long-verite.json` (le mod StreetPack désactivé par la mise à jour 1.9.0, pas la
carte ni le pilote). Pour fabriquer d'autres longueurs : `python3 -I long-generer.py MINUTES sortie.txt`, puis
`python3 -I verifier-journal.py sortie.txt`.

**5. Claude Code.**
- Atomic Chat : onglet Server (l'icône d'antenne), carte Claude Code, Install, Configure, puis Configure and start. Le
  fichier écrit est dans `reglages/`.
- Ollama : installe Claude Code (https://code.claude.com/docs/en/setup), lance Ollama avec
  `OLLAMA_CONTEXT_LENGTH=131072`, puis `ollama launch claude --model qwen4-unsloth`.
- Dans les deux cas, ajoute `CLAUDE_STREAM_IDLE_TIMEOUT_MS=1800000` et `API_TIMEOUT_MS=3600000` dans l'environnement : le
  clic d'Atomic Chat ne les pose pas.
- Donne ensuite la demande de `demandes/serpent.txt`, dans un dossier vide, en mode « accept edits ».

**6. Les statistiques d'Atomic Chat.** Dans les réglages, l'interrupteur « Analytics » est allumé d'usine. Coupé, les
envois vers PostHog s'arrêtent dans notre relevé.

## Ce qu'on a mesuré

| | Ollama | Atomic Chat |
|---|---|---|
| Demande courte, même fichier | 31,9 tokens par seconde | 25,5 |
| Journal de 6 000 tokens | 30,4 | 24,5 |
| Jeu de serpent avec Claude Code | 42 min 51 s, 809 lignes, 8 règles sur 8 | 25 min 09 s, 352 lignes, 8 règles sur 8 |

Les versions changent vite : refais la mesure avant de décider.

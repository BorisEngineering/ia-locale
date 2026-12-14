# Hermes Agent en local : les demandes et les réglages du test

Ce dossier accompagne la vidéo « J'ai confié 4 corvées à Hermes Agent (100 % local) » de Boris Engineering. Test fait
sous Linux, avec Hermes Agent 1.0.3, sur une RTX 3060 de 12 Go et 32 Go de RAM, avec deux cerveaux : Qwen3.5 9B (le petit)
et Qwen4 35B-A3B (le gros).

Rien ici n'est un mot de passe ni un fichier personnel : les comptes du test étaient des comptes de démonstration.

## Ce qu'il y a

- `demandes/demandes.txt` : toutes les demandes envoyées à l'agent, mot pour mot.
- `commandes/lancer-le-moteur.sh` : la commande llama.cpp qui sert le petit ou le gros cerveau sur le port 8082.
- `reglages/env-exemple.txt` : le fichier `.env` du test, sans secret (enfermement dans un dossier, Matrix).
- `reglages/config-modele.txt` : comment brancher Hermes sur ton moteur.

## Suivre le test chez toi

1. Installe Hermes avec la ligne de la page officielle (Linux, Mac et Windows y sont tous), puis lance `hermes`.
2. Installe llama.cpp et télécharge un modèle au format GGUF (Qwen3.5 9B Q4_K_M pour commencer).
3. Lance le moteur : `./commandes/lancer-le-moteur.sh petit /chemin/vers/Qwen3.5-9B-Q4_K_M.gguf`
4. Dans `hermes model`, choisis « Custom endpoint » et l'adresse `http://127.0.0.1:8082/v1`.
5. Pour l'enfermement, copie les lignes de `reglages/env-exemple.txt` dans ton `.env`.
6. Colle les demandes de `demandes/demandes.txt`.

Attention : sur la configuration rapide, Hermes branche par défaut un modèle en ligne, chez Nous Research. Pour que tes
messages restent chez toi, passe par `hermes model`.

## La messagerie Matrix chez soi

Le test utilise le serveur Matrix open source Tuwunel, deux comptes (le tien et celui de l'agent), et Element dans le
navigateur. Les variables `MATRIX_*` sont dans `reglages/env-exemple.txt` ; la passerelle se lance avec
`hermes gateway run`. Un piège vu au test : lancée telle quelle, la passerelle donne à l'agent ton vrai dossier
personnel. Redonne-lui le dossier choisi avant de la lancer. Pour écrire à l'agent hors de chez toi, Tailscale relie
ton téléphone à ton PC ; ce chemin n'a pas été essayé sur un vrai téléphone.

## Ce que le test a donné, en bref

Le gros cerveau range le dossier, lit le bon prix et résume une vidéo correctement la plupart du temps. Le petit regarde
au lieu de ranger. Les longues recherches programmées ne tiennent pas sur une carte de 12 Go. Le détail est dans la vidéo.

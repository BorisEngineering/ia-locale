#!/usr/bin/env bash
# Lance un cerveau local pour Hermes avec llama.cpp (llama-server), sur le port 8082.
# Usage : ./lancer-le-moteur.sh petit|gros /chemin/vers/le/modele.gguf
# petit = Qwen3.5 9B Q4_K_M, tient entièrement sur une carte de 12 Go (-ngl 99).
# gros  = Qwen4 35B-A3B UD-Q4_K_M (environ 35 Go) : la carte est pleine, llama.cpp range le reste dans la RAM (--fit on).
#         Il demande une version récente de llama.cpp ; une version plus ancienne a refusé de le charger au test.
# La mémoire de travail (--ctx-size 65536) est large exprès : Hermes envoie environ 11 000 jetons d'instructions
# avant ta première question.
set -euo pipefail
cas="$1"; modele="$2"
case "$cas" in
  petit) place=(-ngl 99); alias=qwen3.5-9b ;;
  gros)  place=(--fit on --fit-target 512 --threads 6); alias=qwen4-35b-a3b ;;
  *) echo "petit ou gros"; exit 1 ;;
esac
exec llama-server -m "$modele" --alias "$alias" --host 127.0.0.1 --port 8082 --jinja --reasoning off \
  "${place[@]}" --ctx-size 65536 --parallel 1 -fa on -ctk q8_0 -ctv q8_0 \
  --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5

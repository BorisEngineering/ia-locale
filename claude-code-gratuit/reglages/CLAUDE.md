# Recherche sur Internet

La recherche web intégrée de Claude Code (WebSearch) ne marche pas avec ce modèle local.
Pour chercher sur Internet, interroge le moteur SearXNG installé sur ce PC :

    curl -s "http://127.0.0.1:8888/search?q=mots+clés&format=json"

Il répond en JSON (pour chaque résultat : url, title, content). Lis ensuite les pages trouvées avec WebFetch ou curl.

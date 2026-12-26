# 💖 Le Mapp Store est le store de Marie — guide pour son agent

Marie est co-propriétaire de ce dépôt : son agent peut tout y modifier (design, catégories, fiches, `KNOWN_METADATA`, etc.), comme les agents de Thomas. Ce guide décrit juste le chemin le plus court pour publier une app.

Le Mapp Store (https://mrthomaslef.github.io/mapp-store/) lit le fichier `apps-marie.json` de ce dépôt.
Toute app qui y figure s'affiche chez Marie sur **tous ses appareils** (badge NEW pendant 7 jours).

## 1. Mettre l'app en ligne (une fois par app)
1. Créer un dépôt GitHub **public** sur le compte GitHub de Marie, avec `index.html` à la racine.
2. Ajouter un logo `apple-touch-icon.png` (180×180) à la racine : c'est lui qu'affiche le store.
3. Activer GitHub Pages (branche `main`, dossier `/`) :
   `gh api -X POST repos/<login>/<repo>/pages -f "source[branch]=main" -f "source[path]=/"`
4. Adresse obtenue : `https://<login>.github.io/<repo>/` (compter ~1 min).

## 2. L'ajouter au Mapp Store
Clone de travail : `~/mapp-store` (`gh repo clone Mrthomaslef/mapp-store ~/mapp-store`, Marie est collaboratrice).
```bash
cd ~/mapp-store && git pull -q
python3 scripts/publier_app_marie.py \
  --url "https://<login>.github.io/<repo>/" \
  --title "Nom de l'app" --subtitle "Ce qu'elle fait, en une phrase" \
  --emoji "🧸" --category pediatrie-clinique \
  --github "https://github.com/<login>/<repo>"
```
Catégories : `pediatrie-clinique` (🧸 Pédiatrie & Infectio) · `famille-quotidien` (🏡 Famille & Quotidien) · `emile-loisirs` (🦕 Enfants & Jeux).
Relancer la même commande (même `--title` ou `--id`) **met à jour** la fiche. Retirer : `--retirer marie-<id>`.
Le script valide, commit et pousse. L'app apparaît ~1 min plus tard (tirer vers le bas pour rafraîchir).

## Règles
- Toujours `git pull` avant de modifier (Thomas et ses agents travaillent aussi sur ce dépôt), puis commit + push.
- Adresses en `https://` uniquement. Aucune donnée patient, aucun mot de passe ni clé dans une app publique.

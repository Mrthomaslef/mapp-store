<p align="center">
  <img src="assets/icon.svg" width="96" height="96" alt="Mapp Store Logo" />
</p>

<h1 align="center">💖 Mapp Store • Le Store d'Apps de Marie</h1>

<p align="center">
  Le portail PWA fun et coloré regroupant exclusivement les <strong>9 applications</strong> utiles à <strong>Marie</strong> : Pédiatrie &amp; Infectiologie, Organisation familiale, Émile &amp; Jeux en famille.<br/>
  Reprend le design et l'ergonomie du <strong>Tapp Store</strong> sans les applications de radiologie Cochin, d'internes, de calculateurs, de suivi de colis ou de cloud gaming.
</p>

---

## ✨ Applications incluses (9 apps)

### 🧸 Pédiatrie & Infectio (1)
1. **BiblioMarie — Infectiologie pédiatrique** (`biblio-marie`) — Le Carnet de Marie : veille bibliographique pédiatrie & infectiologie, résumés en français.

### 🏡 Famille & Quotidien (3)
2. **Agenda Famille — Marie & Thomas** (`agenda-famille`) — Planning partagé, gardes, relais Émile & indisponibilités à la maison.
3. **Resto en Amoureux — Marie & Thomas** (`restaurant`) — Créneaux libres M&T + Émile chez les grands-parents & Réservation auto.
4. **AssMat — Paie & Pajemploi** (`assistante-maternelle`) — Calculateur de salaire, présence d'Émile chez Mabrouka, congés & fiche de paie.

### 🦕 Émile & Jeux (5)
5. **DinoCiel — Petit Dino** (`dinociel-app-educative`) — App éducative interactive pour Émile (3 ans) avec Petit Dino animé.
6. **milTCG — Pocket Family** (`pocket-tcg-family`) — Ouverture de boosters & collection de cartes personnalisées en famille.
7. **QUIZ du 7TER** (`quiz-trentenaires`) — Grand Quiz Show multijoueur (2 couples / 4 joueurs).
8. **Jolly Roger's — Monopoly 3D** (`monopoly`) — Jeu de plateau Monopoly 3D des Caraïbes.
9. **PokéQuiz — Attrape-les tous !** (`quiz-pokemon`) — Quiz interactif Pokémon (Générations 1 à 3).

---

## 🛠️ Synchronisation

Pour mettre à jour `projects.json` avec les dépôts GitHub de `@Mrthomaslef` (en excluant automatiquement les dépôts non destinés à Marie) :

```bash
python3 scripts/sync_projects.py
```

## ➕ Ajouter une app (Marie)

Bouton **＋ Ajouter** en haut du store : choisir une app du Tapp Store de Thomas ou coller n'importe quel lien (nom, emoji, catégorie). L'app apparaît aussitôt (épinglée en favori) et se retire avec 🗑. Les ajouts sont enregistrés sur l'appareil (`localStorage`, clé `mapp_store_custom_apps_v1`).

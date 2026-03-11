# mini-chess

Un petit jeu d'échec en Python — interface CLI pour deux joueurs sur le même terminal.

Fonctionnalités:
- Affichage ASCII du plateau
- Saisie des coups au format e.g. `e2e4`
- Mouvements de base pour toutes les pièces (pions, tours, cavaliers, fous, dame, roi)
- Captures
- Promotion automatique en dame quand un pion atteint la dernière rangée
- Gestion du tour (blancs / noirs)

Limitations:
- Pas de vérification de mise en échec ni d'échec et mat
- Pas de roque, ni d'en passant

Installation

1. Installer Python 3.8+.
2. Lancer le jeu :

```bash
python3 main.py
```

Usage

- Entrez un coup au format `e2e4` (origine+destination).
- Pour quitter: `quit` ou `exit`.

Licence: MIT

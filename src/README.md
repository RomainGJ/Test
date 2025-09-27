# 🎨 FLUX.1 Image Generator - Guide d'Utilisation

Ce projet utilise **FLUX.1-schnell**, le modèle de génération d'images le plus populaire de Hugging Face, pour créer et modifier des images de haute qualité.

## 🚀 Installation Rapide

1. **Installer les dépendances:**
```bash
pip install -r requirements.txt
```

2. **Test rapide:**
```bash
python quick_start.py
```

## 💡 Utilisation Simple

### Générer une Libellule (votre demande)
```bash
python flux_cli.py generate "A beautiful detailed dragonfly with iridescent wings, macro photography"
```

### Modifier une Image Existante
```bash
python flux_cli.py modify votre_image.jpg "make it more colorful and vibrant"
```

### Mode Interactif (Recommandé)
```bash
python flux_cli.py interactive
```
Puis utilisez les commandes:
- `generate une belle libellule aux ailes brillantes`
- `modify image.jpg rendre plus coloré`
- `history` pour voir l'historique
- `quit` pour quitter

## 🔧 Options Avancées

### Génération avec Paramètres
```bash
python flux_image_generator.py --prompt "A dragonfly" --seed 42 --width 1024 --height 768
```

### Modification d'Image
```bash
python flux_image_generator.py --mode modify --input photo.jpg --prompt "add magical effects" --strength 0.8
```

### Traitement par Lot
```bash
# Créer des exemples de prompts
python quick_start.py --examples

# Traiter tous les prompts
python flux_cli.py batch example_prompts.txt
```

## 📋 Commandes Disponibles

| Commande | Description | Exemple |
|----------|-------------|---------|
| `generate "prompt"` | Créer une nouvelle image | `generate "libellule bleue"` |
| `modify image.jpg "prompt"` | Modifier une image | `modify photo.jpg "style manga"` |
| `batch fichier.txt` | Traitement en lot | `batch prompts.txt` |
| `interactive` | Mode interactif | `interactive` |
| `history` | Voir l'historique | `history` |

## 🎯 Exemples de Prompts pour Images de Qualité

### Libellules (votre demande)
```bash
python flux_cli.py generate "A stunning dragonfly with translucent wings, sitting on a water lily, golden hour lighting, macro photography, highly detailed"

python flux_cli.py generate "A blue dragonfly in flight, motion blur background, nature photography, vibrant colors"
```

### Modification d'Images
```bash
# Rendre une photo plus artistique
python flux_cli.py modify ma_photo.jpg "transform into a painting style, add artistic effects"

# Changer la météo
python flux_cli.py modify paysage.jpg "change to sunset lighting, add dramatic clouds"

# Style artistique
python flux_cli.py modify portrait.jpg "anime style, colorful hair, fantasy elements"
```

## 📁 Structure des Fichiers

```
src/
├── flux_image_generator.py    # Module principal avec toutes les fonctionnalités
├── flux_cli.py               # Interface en ligne de commande simplifiée
├── quick_start.py            # Script de démarrage rapide
├── examples.py               # Exemples d'utilisation programmée
├── gui_app.py               # Interface graphique (optionnel)
├── requirements.txt          # Dépendances Python
└── output/                   # Dossier des images générées
    ├── generation_history.json  # Historique des générations
    └── *.png                    # Images générées
```

## 🔄 Workflow Recommandé

1. **Premier test:**
   ```bash
   python quick_start.py
   ```

2. **Générer votre libellule:**
   ```bash
   python flux_cli.py generate "A magical dragonfly with glowing wings in an enchanted forest"
   ```

3. **Modifier l'image si nécessaire:**
   ```bash
   python flux_cli.py modify output/generated_image.png "make wings more iridescent"
   ```

4. **Mode interactif pour exploration:**
   ```bash
   python flux_cli.py interactive
   ```

## ⚙️ Options de Configuration

### Paramètres de Génération
- `--seed NUMBER`: Reproductibilité (même seed = même image)
- `--size WIDTHxHEIGHT`: Taille de l'image (ex: `1024x768`)
- `--steps NUMBER`: Qualité vs vitesse (défaut: 4, optimisé pour FLUX.1)

### Paramètres de Modification
- `--strength 0.1-1.0`: Force de modification (0.1=léger, 1.0=complet)

## 🎨 Conseils pour de Meilleurs Résultats

### Prompts Efficaces
- **Détaillé:** "A beautiful dragonfly with iridescent blue wings, sitting on a pink lotus flower, soft morning light, macro photography, highly detailed"
- **Style:** "digital art", "oil painting", "photography", "anime style"
- **Éclairage:** "golden hour", "dramatic lighting", "soft light"
- **Qualité:** "highly detailed", "8k resolution", "professional photography"

### Modification d'Images
- Utilisez `--strength 0.3-0.5` pour des changements subtils
- Utilisez `--strength 0.7-0.9` pour des transformations importantes
- Testez différentes valeurs pour le résultat désiré

## 📚 Historique et Suivi

Le système garde automatiquement l'historique de toutes vos générations dans `output/generation_history.json`.

Voir l'historique:
```bash
python flux_cli.py history
```

## 🐛 Résolution de Problèmes

### Erreur "Module not found"
```bash
pip install torch diffusers transformers accelerate pillow
```

### Erreur de mémoire
- Utilisez un GPU si disponible
- Réduisez la taille d'image: `--size 512x512`

### Modèle ne se charge pas
- Vérifiez la connexion internet (première utilisation télécharge ~5-10GB)
- Vérifiez l'espace disque disponible

---

## 🎉 Vous êtes prêt!

Pour générer votre libellule maintenant:
```bash
python flux_cli.py generate "A stunning dragonfly with rainbow iridescent wings, perched on a dewdrop-covered leaf, morning sunlight, macro photography, extremely detailed"
```

Pour toute question, consultez les exemples dans `examples.py` ou utilisez le mode interactif!
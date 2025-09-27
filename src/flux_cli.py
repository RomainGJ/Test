#!/usr/bin/env python3
"""
Interface en ligne de commande simplifiée pour FLUX.1
Permet une utilisation facile et réutilisable
"""

import sys
import os
from flux_image_generator import FluxImageGenerator

def print_help():
    """Affiche l'aide"""
    print("""
🎨 FLUX.1 CLI - Interface simplifiée

Usage:
  python flux_cli.py generate "prompt"                    # Générer une image
  python flux_cli.py modify image.jpg "prompt"           # Modifier une image
  python flux_cli.py batch prompts.txt                   # Traitement par lot
  python flux_cli.py interactive                         # Mode interactif

Exemples:
  python flux_cli.py generate "A beautiful dragonfly"
  python flux_cli.py modify photo.jpg "add rainbow colors"
  python flux_cli.py interactive

Options:
  --seed NUMBER     Graine pour reproductibilité
  --strength 0.75   Force de modification (0-1)
  --size 1024x768   Taille de l'image (largeurxhauteur)
""")

def parse_size(size_str):
    """Parse une chaîne de taille comme '1024x768'"""
    try:
        if 'x' in size_str:
            width, height = map(int, size_str.split('x'))
            return width, height
        else:
            size = int(size_str)
            return size, size
    except:
        return 1024, 1024

def main():
    """Fonction principale CLI simplifiée"""
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1].lower()

    # Parser les options globales
    seed = None
    strength = 0.75
    width, height = 1024, 1024

    # Parser les arguments optionnels
    args = sys.argv[2:]
    i = 0
    while i < len(args):
        if args[i] == '--seed' and i + 1 < len(args):
            seed = int(args[i + 1])
            args.pop(i)
            args.pop(i)
        elif args[i] == '--strength' and i + 1 < len(args):
            strength = float(args[i + 1])
            args.pop(i)
            args.pop(i)
        elif args[i] == '--size' and i + 1 < len(args):
            width, height = parse_size(args[i + 1])
            args.pop(i)
            args.pop(i)
        else:
            i += 1

    # Initialiser le générateur
    generator = FluxImageGenerator()
    generator.load_history()

    if command == "generate":
        if len(args) < 1:
            print("❌ Usage: python flux_cli.py generate \"prompt\"")
            return

        prompt = args[0]
        print(f"🎨 Génération: '{prompt}'")

        if not generator.load_model(load_img2img=False):
            print("❌ Impossible de charger le modèle")
            return

        image = generator.generate_image(
            prompt=prompt,
            width=width,
            height=height,
            seed=seed
        )

        if image:
            filepath = generator.save_image(image, prompt)
            print(f"✅ Sauvegardé: {filepath}")
            generator.save_history()

    elif command == "modify":
        if len(args) < 2:
            print("❌ Usage: python flux_cli.py modify image.jpg \"prompt\"")
            return

        image_path, prompt = args[0], args[1]

        if not os.path.exists(image_path):
            print(f"❌ Image non trouvée: {image_path}")
            return

        print(f"🔄 Modification: '{image_path}' -> '{prompt}'")

        if not generator.load_model(load_img2img=True):
            print("❌ Impossible de charger le modèle")
            return

        image = generator.modify_image(
            input_image_path=image_path,
            prompt=prompt,
            strength=strength,
            seed=seed
        )

        if image:
            filepath = generator.save_image(image, f"modified_{prompt}")
            print(f"✅ Sauvegardé: {filepath}")
            generator.save_history()

    elif command == "batch":
        if len(args) < 1:
            print("❌ Usage: python flux_cli.py batch prompts.txt")
            return

        prompts_file = args[0]

        if not os.path.exists(prompts_file):
            print(f"❌ Fichier non trouvé: {prompts_file}")
            return

        # Lire les prompts
        try:
            with open(prompts_file, 'r', encoding='utf-8') as f:
                prompts = [line.strip() for line in f.readlines() if line.strip()]
        except Exception as e:
            print(f"❌ Erreur lecture fichier: {e}")
            return

        print(f"📦 Traitement par lot: {len(prompts)} prompts")

        if not generator.load_model(load_img2img=False):
            print("❌ Impossible de charger le modèle")
            return

        for i, prompt in enumerate(prompts, 1):
            print(f"\n🎨 [{i}/{len(prompts)}] {prompt}")
            image = generator.generate_image(prompt, seed=seed)
            if image:
                filepath = generator.save_image(image, f"batch_{i}_{prompt}")
                print(f"✅ Sauvegardé: {filepath}")

        generator.save_history()
        print(f"\n🎉 Traitement terminé: {len(prompts)} images générées")

    elif command == "interactive":
        from flux_image_generator import interactive_mode
        interactive_mode()

    elif command == "history":
        generator.load_history()
        if generator.generation_history:
            print(f"\n📚 Historique ({len(generator.generation_history)} entrées):")
            for i, entry in enumerate(generator.generation_history[-10:], 1):
                entry_type = entry.get('type', 'generation')
                prompt = entry.get('prompt', 'N/A')[:60]
                timestamp = entry.get('timestamp', 'N/A')[:19]
                print(f"  {i:2d}. [{entry_type}] {prompt}... ({timestamp})")
        else:
            print("📚 Aucun historique trouvé")

    else:
        print(f"❌ Commande inconnue: {command}")
        print_help()

if __name__ == "__main__":
    main()
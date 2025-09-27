#!/usr/bin/env python3
"""
Script de démarrage rapide pour tester FLUX.1
Démonstration des fonctionnalités principales
"""

from flux_image_generator import FluxImageGenerator
import os

def quick_demo():
    """Démonstration rapide des fonctionnalités"""
    print("🚀 FLUX.1 - Démarrage rapide")
    print("=" * 40)

    # Initialiser le générateur
    generator = FluxImageGenerator()

    print("\n📦 Chargement du modèle...")
    print("(Première utilisation: téléchargement ~5-10GB)")

    if not generator.load_model(load_img2img=True):
        print("❌ Erreur lors du chargement")
        print("\n💡 Solutions possibles:")
        print("1. Installer les dépendances: pip install -r requirements.txt")
        print("2. Vérifier l'espace disque disponible")
        print("3. Vérifier la connexion internet")
        return

    print("✅ Modèle chargé!")

    # Créer le dossier de sortie
    os.makedirs("../output", exist_ok=True)

    # Test 1: Génération simple
    print("\n🎨 Test 1: Génération d'une libellule")
    dragonfly_prompt = "A beautiful detailed dragonfly with iridescent wings, sitting on a flower, macro photography, highly detailed, nature"

    image = generator.generate_image(dragonfly_prompt, seed=42)
    if image:
        filepath = generator.save_image(image, "test_libellule")
        print(f"✅ Libellule générée: {filepath}")
    else:
        print("❌ Échec génération libellule")

    # Proposer les prochaines étapes
    print("\n🎯 Prochaines étapes:")
    print("1. Générer d'autres images:")
    print("   python flux_cli.py generate \"votre prompt\"")
    print()
    print("2. Modifier une image existante:")
    print("   python flux_cli.py modify image.jpg \"modifications\"")
    print()
    print("3. Mode interactif:")
    print("   python flux_cli.py interactive")
    print()
    print("4. Voir l'historique:")
    print("   python flux_cli.py history")

    print(f"\n📁 Images sauvegardées dans: {os.path.abspath('../output')}")

def create_example_prompts():
    """Crée un fichier d'exemples de prompts"""
    prompts = [
        "A majestic dragon flying over a medieval castle",
        "A futuristic city with flying cars and neon lights",
        "A peaceful zen garden with cherry blossoms",
        "A steampunk robot reading a book in a library",
        "A magical forest with glowing mushrooms and fairy lights",
        "A vintage car driving through a desert landscape",
        "A space station orbiting a colorful nebula",
        "A cute cat wearing a wizard hat, digital art",
        "A beautiful lighthouse on a rocky cliff during sunset",
        "A cyberpunk street scene with rain and neon reflections"
    ]

    with open("example_prompts.txt", "w", encoding="utf-8") as f:
        for prompt in prompts:
            f.write(prompt + "\n")

    print(f"✅ Fichier d'exemples créé: example_prompts.txt")
    print("Usage: python flux_cli.py batch example_prompts.txt")

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--examples":
        create_example_prompts()
    else:
        quick_demo()
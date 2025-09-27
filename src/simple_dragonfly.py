#!/usr/bin/env python3
"""
Version simplifiée pour générer une libellule avec Stable Diffusion (plus léger)
"""

try:
    from diffusers import StableDiffusionPipeline
    import torch
    from PIL import Image
    import os

    print("🎨 Génération d'une libellule avec Stable Diffusion...")
    print("📦 Chargement du modèle (plus léger que FLUX)...")

    # Modèle plus léger
    model_id = "runwayml/stable-diffusion-v1-5"

    # Utiliser CPU si pas assez de mémoire GPU
    device = "cpu"  # Force CPU pour éviter les problèmes de mémoire

    pipe = StableDiffusionPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.float32,  # float32 pour CPU
        safety_checker=None,
        requires_safety_checker=False
    )
    pipe = pipe.to(device)

    print("✅ Modèle chargé!")
    print("🦋 Génération de la libellule...")

    prompt = "A beautiful dragonfly with iridescent wings, sitting on a flower, macro photography, highly detailed, nature"

    # Générer l'image
    image = pipe(
        prompt,
        num_inference_steps=20,  # Moins d'étapes = plus rapide
        height=512,
        width=512
    ).images[0]

    # Sauvegarder
    output_dir = "../output"
    os.makedirs(output_dir, exist_ok=True)

    filename = "dragonfly_stable_diffusion.png"
    filepath = os.path.join(output_dir, filename)

    image.save(filepath)

    print(f"✅ Libellule générée avec succès!")
    print(f"📁 Fichier: {os.path.abspath(filepath)}")
    print("🎉 Terminé!")

except ImportError as e:
    print(f"❌ Dépendance manquante: {e}")
    print("Installez avec: pip install diffusers torch pillow")
except Exception as e:
    print(f"❌ Erreur: {e}")
    print("💡 Essayez de fermer d'autres applications pour libérer de la mémoire")
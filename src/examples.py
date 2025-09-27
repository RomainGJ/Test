"""
Exemples d'utilisation du générateur d'images FLUX.1
"""

from flux_image_generator import FluxImageGenerator
import os

def example_basic_generation():
    """Exemple de génération basique"""
    print("=== Exemple 1: Génération basique ===")

    generator = FluxImageGenerator()

    # Charger le modèle
    if not generator.load_model():
        print("Erreur lors du chargement du modèle")
        return

    # Générer une image
    prompt = "A beautiful landscape with mountains and a lake at sunset"
    image = generator.generate_image(prompt)

    # Sauvegarder
    if image:
        generator.save_image(image, prompt)
        print("✅ Image générée avec succès!")

def example_batch_generation():
    """Exemple de génération en lot"""
    print("\n=== Exemple 2: Génération en lot ===")

    generator = FluxImageGenerator()

    if not generator.load_model():
        print("Erreur lors du chargement du modèle")
        return

    # Liste de prompts
    prompts = [
        "A cyberpunk city with neon lights and flying cars",
        "A medieval castle on a hill surrounded by forest",
        "A futuristic robot reading a book in a library",
        "A magical garden with glowing flowers and butterflies",
        "A steampunk airship flying through clouds"
    ]

    # Générer toutes les images
    images = generator.generate_batch(prompts, seed=42)
    print(f"✅ {len(images)} images générées avec succès!")

def example_custom_parameters():
    """Exemple avec paramètres personnalisés"""
    print("\n=== Exemple 3: Paramètres personnalisés ===")

    generator = FluxImageGenerator()

    if not generator.load_model():
        print("Erreur lors du chargement du modèle")
        return

    # Génération avec paramètres spécifiques
    prompt = "A cute cartoon character playing guitar on stage"
    image = generator.generate_image(
        prompt=prompt,
        num_inference_steps=4,  # Optimisé pour FLUX.1-schnell
        width=768,
        height=1024,  # Format portrait
        seed=123456  # Pour la reproductibilité
    )

    if image:
        generator.save_image(image, prompt)
        print("✅ Image avec paramètres personnalisés générée!")

def example_artistic_styles():
    """Exemples de différents styles artistiques"""
    print("\n=== Exemple 4: Styles artistiques ===")

    generator = FluxImageGenerator()

    if not generator.load_model():
        print("Erreur lors du chargement du modèle")
        return

    # Différents styles artistiques
    style_prompts = [
        "A portrait of a woman in the style of Van Gogh, oil painting, swirling brushstrokes",
        "A landscape in watercolor style, soft colors, dreamy atmosphere",
        "A digital art illustration of a dragon, vibrant colors, fantasy art",
        "A black and white photograph of a city street, film noir style, dramatic lighting",
        "An anime-style character with large eyes, colorful hair, manga artwork"
    ]

    for prompt in style_prompts:
        print(f"\nGénération: {prompt[:50]}...")
        image = generator.generate_image(prompt, seed=42)
        if image:
            generator.save_image(image, prompt)

    print("✅ Toutes les images artistiques générées!")

def example_detailed_prompts():
    """Exemples avec des prompts très détaillés"""
    print("\n=== Exemple 5: Prompts détaillés ===")

    generator = FluxImageGenerator()

    if not generator.load_model():
        print("Erreur lors du chargement du modèle")
        return

    detailed_prompts = [
        """A hyperrealistic portrait of an elderly wizard with a long white beard,
        wearing a deep blue robe with golden embroidery, holding a glowing crystal staff,
        wise eyes, wrinkled face, mystical atmosphere, fantasy art, 8k resolution""",

        """A bustling cyberpunk marketplace at night, neon signs in multiple languages,
        rain-soaked streets reflecting colorful lights, people in futuristic clothing,
        flying drones, holographic advertisements, dark atmosphere with bright accents""",

        """A serene Japanese garden in spring, cherry blossoms in full bloom,
        traditional wooden bridge over a koi pond, stone lanterns, raked gravel patterns,
        morning mist, peaceful atmosphere, traditional architecture in background"""
    ]

    for i, prompt in enumerate(detailed_prompts):
        print(f"\nGénération détaillée {i+1}/3...")
        image = generator.generate_image(prompt, seed=i*111)
        if image:
            generator.save_image(image, f"detailed_prompt_{i+1}")

    print("✅ Images détaillées générées!")

def run_all_examples():
    """Exécute tous les exemples"""
    print("🎨 FLUX.1 Image Generator - Exemples d'utilisation")
    print("=" * 50)

    # Créer le dossier de sortie
    os.makedirs("../output", exist_ok=True)

    try:
        example_basic_generation()
        example_batch_generation()
        example_custom_parameters()
        example_artistic_styles()
        example_detailed_prompts()

        print("\n" + "=" * 50)
        print("🎉 Tous les exemples terminés!")
        print("📁 Vérifiez le dossier 'output' pour voir toutes les images générées")

    except Exception as e:
        print(f"❌ Erreur lors de l'exécution des exemples: {e}")

if __name__ == "__main__":
    run_all_examples()
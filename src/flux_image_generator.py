"""
Générateur d'images utilisant FLUX.1 de Black Forest Labs
Le modèle le plus téléchargé pour la génération d'images sur Hugging Face en 2024-2025
Supporte la génération text-to-image et image-to-image
"""

import torch
from diffusers import FluxPipeline, FluxImg2ImgPipeline
from PIL import Image
import os
from datetime import datetime
import argparse
import json

class FluxImageGenerator:
    def __init__(self, model_name="black-forest-labs/FLUX.1-dev"):
        """
        Initialise le générateur d'images FLUX

        Args:
            model_name (str): Nom du modèle FLUX à utiliser
        """
        self.model_name = model_name
        self.pipeline = None
        self.img2img_pipeline = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.generation_history = []

    def load_model(self, load_img2img=True):
        """Charge le modèle FLUX pour text-to-image et optionnellement image-to-image"""
        print(f"Chargement du modèle {self.model_name}...")
        print(f"Utilisation du device: {self.device}")

        try:
            # Charger le pipeline text-to-image
            self.pipeline = FluxPipeline.from_pretrained(
                self.model_name,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                device_map="auto" if self.device == "cuda" else None
            )

            if self.device == "cuda":
                self.pipeline = self.pipeline.to(self.device)

            print("✅ Pipeline text-to-image chargé!")

            # Charger le pipeline image-to-image si demandé
            if load_img2img:
                try:
                    self.img2img_pipeline = FluxImg2ImgPipeline.from_pretrained(
                        self.model_name,
                        torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                        device_map="auto" if self.device == "cuda" else None
                    )

                    if self.device == "cuda":
                        self.img2img_pipeline = self.img2img_pipeline.to(self.device)

                    print("✅ Pipeline image-to-image chargé!")
                except Exception as e:
                    print(f"⚠️  Pipeline image-to-image non disponible: {e}")
                    self.img2img_pipeline = None

        except Exception as e:
            print(f"❌ Erreur lors du chargement du modèle: {e}")
            print("Assurez-vous d'avoir installé les dépendances et d'avoir accès au modèle")
            return False

        return True

    def generate_image(self, prompt, num_inference_steps=4, guidance_scale=0.0,
                      width=1024, height=1024, seed=None):
        """
        Génère une image à partir d'un prompt

        Args:
            prompt (str): Description de l'image à générer
            num_inference_steps (int): Nombre d'étapes d'inférence (FLUX.1-schnell optimisé pour 4 étapes)
            guidance_scale (float): Scale de guidance (0.0 pour FLUX.1-schnell)
            width (int): Largeur de l'image
            height (int): Hauteur de l'image
            seed (int): Graine pour la reproductibilité

        Returns:
            PIL.Image: Image générée
        """
        if self.pipeline is None:
            print("Le modèle n'est pas chargé. Appelez load_model() d'abord.")
            return None

        print(f"Génération d'image: '{prompt}'")
        print(f"Paramètres: {num_inference_steps} étapes, {width}x{height}")

        # Configuration du générateur pour la reproductibilité
        generator = None
        if seed is not None:
            generator = torch.Generator(device=self.device).manual_seed(seed)
            print(f"Utilisation de la graine: {seed}")

        try:
            with torch.autocast(self.device):
                image = self.pipeline(
                    prompt=prompt,
                    num_inference_steps=num_inference_steps,
                    guidance_scale=guidance_scale,
                    width=width,
                    height=height,
                    generator=generator,
                ).images[0]

            print("Image générée avec succès!")
            return image

        except Exception as e:
            print(f"Erreur lors de la génération: {e}")
            return None

    def save_image(self, image, prompt, output_dir="../output"):
        """
        Sauvegarde une image avec un nom basé sur le prompt et timestamp

        Args:
            image (PIL.Image): Image à sauvegarder
            prompt (str): Prompt utilisé pour la génération
            output_dir (str): Répertoire de sortie

        Returns:
            str: Chemin du fichier sauvegardé
        """
        if image is None:
            return None

        # Créer le répertoire de sortie s'il n'existe pas
        os.makedirs(output_dir, exist_ok=True)

        # Générer un nom de fichier basé sur le prompt et timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Nettoyer le prompt pour le nom de fichier
        safe_prompt = "".join(c for c in prompt if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_prompt = safe_prompt.replace(' ', '_')[:50]  # Limiter la longueur

        filename = f"{timestamp}_{safe_prompt}.png"
        filepath = os.path.join(output_dir, filename)

        try:
            image.save(filepath, "PNG")
            print(f"Image sauvegardée: {filepath}")
            return filepath
        except Exception as e:
            print(f"Erreur lors de la sauvegarde: {e}")
            return None

    def generate_batch(self, prompts, **kwargs):
        """
        Génère plusieurs images à partir d'une liste de prompts

        Args:
            prompts (list): Liste des prompts
            **kwargs: Arguments pour generate_image()

        Returns:
            list: Liste des images générées
        """
        images = []
        for i, prompt in enumerate(prompts):
            print(f"\n--- Génération {i+1}/{len(prompts)} ---")
            image = self.generate_image(prompt, **kwargs)
            if image:
                images.append(image)
                self.save_image(image, prompt)

        return images

    def modify_image(self, input_image_path, prompt, strength=0.75, num_inference_steps=4,
                    guidance_scale=0.0, seed=None):
        """
        Modifie une image existante selon un prompt

        Args:
            input_image_path (str): Chemin vers l'image à modifier
            prompt (str): Description des modifications à apporter
            strength (float): Force de la modification (0-1, plus élevé = plus de changements)
            num_inference_steps (int): Nombre d'étapes d'inférence
            guidance_scale (float): Scale de guidance
            seed (int): Graine pour la reproductibilité

        Returns:
            PIL.Image: Image modifiée
        """
        if self.img2img_pipeline is None:
            print("❌ Pipeline image-to-image non disponible. Rechargez le modèle avec load_img2img=True")
            return None

        print(f"🔄 Modification d'image: '{input_image_path}'")
        print(f"📝 Prompt: '{prompt}'")
        print(f"💪 Force: {strength}")

        try:
            # Charger l'image d'entrée
            input_image = Image.open(input_image_path).convert("RGB")
            print(f"✅ Image chargée: {input_image.size}")

            # Configuration du générateur
            generator = None
            if seed is not None:
                generator = torch.Generator(device=self.device).manual_seed(seed)
                print(f"🎲 Utilisation de la graine: {seed}")

            # Modifier l'image
            with torch.autocast(self.device):
                modified_image = self.img2img_pipeline(
                    prompt=prompt,
                    image=input_image,
                    strength=strength,
                    num_inference_steps=num_inference_steps,
                    guidance_scale=guidance_scale,
                    generator=generator,
                ).images[0]

            print("✅ Image modifiée avec succès!")

            # Ajouter à l'historique
            self.generation_history.append({
                'type': 'image_modification',
                'input_image': input_image_path,
                'prompt': prompt,
                'strength': strength,
                'seed': seed,
                'timestamp': datetime.now().isoformat()
            })

            return modified_image

        except Exception as e:
            print(f"❌ Erreur lors de la modification: {e}")
            return None

    def save_history(self, output_dir="../output"):
        """Sauvegarde l'historique des générations"""
        history_file = os.path.join(output_dir, "generation_history.json")
        os.makedirs(output_dir, exist_ok=True)

        try:
            with open(history_file, 'w', encoding='utf-8') as f:
                json.dump(self.generation_history, f, indent=2, ensure_ascii=False)
            print(f"📚 Historique sauvegardé: {history_file}")
        except Exception as e:
            print(f"⚠️  Erreur sauvegarde historique: {e}")

    def load_history(self, output_dir="../output"):
        """Charge l'historique des générations précédentes"""
        history_file = os.path.join(output_dir, "generation_history.json")

        try:
            if os.path.exists(history_file):
                with open(history_file, 'r', encoding='utf-8') as f:
                    self.generation_history = json.load(f)
                print(f"📚 Historique chargé: {len(self.generation_history)} entrées")
        except Exception as e:
            print(f"⚠️  Erreur chargement historique: {e}")

def main():
    """Fonction principale avec interface en ligne de commande"""
    parser = argparse.ArgumentParser(description="Générateur d'images FLUX.1")

    # Mode de fonctionnement
    parser.add_argument("--mode", type=str, choices=["generate", "modify"], default="generate",
                       help="Mode: 'generate' pour créer ou 'modify' pour modifier une image")

    # Paramètres communs
    parser.add_argument("--prompt", type=str, required=True,
                       help="Prompt pour la génération/modification d'image")
    parser.add_argument("--steps", type=int, default=4,
                       help="Nombre d'étapes d'inférence (défaut: 4)")
    parser.add_argument("--seed", type=int, default=None,
                       help="Graine pour la reproductibilité")
    parser.add_argument("--output", type=str, default="../output",
                       help="Répertoire de sortie (défaut: ../output)")

    # Paramètres pour génération
    parser.add_argument("--width", type=int, default=1024,
                       help="Largeur de l'image (défaut: 1024)")
    parser.add_argument("--height", type=int, default=1024,
                       help="Hauteur de l'image (défaut: 1024)")

    # Paramètres pour modification
    parser.add_argument("--input", type=str,
                       help="Chemin vers l'image à modifier (requis pour mode 'modify')")
    parser.add_argument("--strength", type=float, default=0.75,
                       help="Force de modification 0-1 (défaut: 0.75)")

    args = parser.parse_args()

    # Validation des arguments
    if args.mode == "modify" and not args.input:
        print("❌ Mode 'modify' nécessite --input avec le chemin de l'image")
        return

    # Initialiser le générateur
    generator = FluxImageGenerator()
    generator.load_history(args.output)

    # Charger le modèle
    load_img2img = (args.mode == "modify")
    if not generator.load_model(load_img2img=load_img2img):
        print("❌ Impossible de charger le modèle. Arrêt du programme.")
        return

    result_image = None

    if args.mode == "generate":
        # Générer une nouvelle image
        print(f"🎨 Mode génération: '{args.prompt}'")
        result_image = generator.generate_image(
            prompt=args.prompt,
            num_inference_steps=args.steps,
            width=args.width,
            height=args.height,
            seed=args.seed
        )

    elif args.mode == "modify":
        # Modifier une image existante
        print(f"🔄 Mode modification: '{args.input}' -> '{args.prompt}'")
        result_image = generator.modify_image(
            input_image_path=args.input,
            prompt=args.prompt,
            strength=args.strength,
            num_inference_steps=args.steps,
            seed=args.seed
        )

    # Sauvegarder le résultat
    if result_image:
        # Créer un nom de fichier descriptif
        mode_prefix = "modified" if args.mode == "modify" else "generated"
        prompt_for_name = f"{mode_prefix}_{args.prompt}"

        filepath = generator.save_image(result_image, prompt_for_name, args.output)
        if filepath:
            print(f"\n✅ Image {mode_prefix} et sauvegardée avec succès!")
            print(f"📁 Fichier: {filepath}")

        # Sauvegarder l'historique
        generator.save_history(args.output)
    else:
        print(f"❌ Échec de la {args.mode}")

def interactive_mode():
    """Mode interactif pour utilisation continue"""
    print("🎨 FLUX.1 Generator - Mode Interactif")
    print("=" * 50)

    generator = FluxImageGenerator()
    generator.load_history()

    # Charger le modèle une seule fois
    print("Chargement des modèles (peut prendre quelques minutes)...")
    if not generator.load_model(load_img2img=True):
        print("❌ Impossible de charger les modèles")
        return

    print("\n✅ Modèles chargés! Vous pouvez maintenant générer et modifier des images.")
    print("\nCommandes disponibles:")
    print("  generate <prompt> - Générer une nouvelle image")
    print("  modify <chemin_image> <prompt> - Modifier une image existante")
    print("  history - Voir l'historique")
    print("  quit - Quitter")
    print()

    while True:
        try:
            command = input("FLUX> ").strip()

            if command.lower() in ['quit', 'exit', 'q']:
                break

            elif command.lower() == 'history':
                print(f"\n📚 Historique ({len(generator.generation_history)} entrées):")
                for i, entry in enumerate(generator.generation_history[-5:], 1):
                    print(f"  {i}. [{entry['type']}] {entry['prompt'][:50]}...")
                print()

            elif command.startswith('generate '):
                prompt = command[9:].strip()
                if prompt:
                    print(f"\n🎨 Génération: '{prompt}'")
                    image = generator.generate_image(prompt)
                    if image:
                        filepath = generator.save_image(image, prompt)
                        print(f"✅ Sauvegardé: {filepath}")
                        generator.save_history()

            elif command.startswith('modify '):
                parts = command[7:].strip().split(' ', 1)
                if len(parts) == 2:
                    image_path, prompt = parts
                    print(f"\n🔄 Modification: '{image_path}' -> '{prompt}'")
                    image = generator.modify_image(image_path, prompt)
                    if image:
                        filepath = generator.save_image(image, f"modified_{prompt}")
                        print(f"✅ Sauvegardé: {filepath}")
                        generator.save_history()
                else:
                    print("❌ Usage: modify <chemin_image> <prompt>")

            else:
                print("❌ Commande inconnue. Tapez 'quit' pour quitter.")

        except KeyboardInterrupt:
            print("\n👋 Au revoir!")
            break
        except Exception as e:
            print(f"❌ Erreur: {e}")

    print("Session terminée.")

if __name__ == "__main__":
    # Vérifier les arguments pour le mode interactif
    if len(os.sys.argv) == 1:
        print("🎨 === Générateur d'Images FLUX.1 ===")
        print("\n📋 Options disponibles:")
        print("1. Mode interactif: python flux_image_generator.py --interactive")
        print("2. Génération simple: python flux_image_generator.py --prompt 'description'")
        print("3. Modification d'image: python flux_image_generator.py --mode modify --input image.jpg --prompt 'changements'")
        print("\n🔥 Exemples:")
        print("python flux_image_generator.py --prompt 'A beautiful dragonfly with iridescent wings'")
        print("python flux_image_generator.py --mode modify --input photo.jpg --prompt 'make it more colorful'")
        print("python flux_image_generator.py --interactive")

    elif len(os.sys.argv) == 2 and os.sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        main()
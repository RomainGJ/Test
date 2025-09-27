"""
Interface graphique simple pour le générateur d'images FLUX.1
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import threading
import os
from flux_image_generator import FluxImageGenerator

class FluxGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("FLUX.1 Image Generator")
        self.root.geometry("800x600")

        self.generator = FluxImageGenerator()
        self.current_image = None
        self.model_loaded = False

        self.setup_ui()

    def setup_ui(self):
        """Configure l'interface utilisateur"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configuration du grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # Section de chargement du modèle
        model_frame = ttk.LabelFrame(main_frame, text="Modèle", padding="5")
        model_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        self.load_button = ttk.Button(model_frame, text="Charger le modèle FLUX.1", command=self.load_model)
        self.load_button.pack(side=tk.LEFT)

        self.status_label = ttk.Label(model_frame, text="Modèle non chargé", foreground="red")
        self.status_label.pack(side=tk.LEFT, padx=(10, 0))

        # Section de génération
        generation_frame = ttk.LabelFrame(main_frame, text="Génération d'image", padding="5")
        generation_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        generation_frame.columnconfigure(1, weight=1)

        # Prompt
        ttk.Label(generation_frame, text="Prompt:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.prompt_text = tk.Text(generation_frame, height=3, wrap=tk.WORD)
        self.prompt_text.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=(0, 5), padx=(10, 0))

        # Paramètres
        params_frame = ttk.Frame(generation_frame)
        params_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))

        # Largeur
        ttk.Label(params_frame, text="Largeur:").grid(row=0, column=0, sticky=tk.W)
        self.width_var = tk.StringVar(value="1024")
        width_spinbox = ttk.Spinbox(params_frame, from_=256, to=2048, increment=256,
                                  textvariable=self.width_var, width=10)
        width_spinbox.grid(row=0, column=1, padx=(5, 20))

        # Hauteur
        ttk.Label(params_frame, text="Hauteur:").grid(row=0, column=2, sticky=tk.W)
        self.height_var = tk.StringVar(value="1024")
        height_spinbox = ttk.Spinbox(params_frame, from_=256, to=2048, increment=256,
                                   textvariable=self.height_var, width=10)
        height_spinbox.grid(row=0, column=3, padx=(5, 20))

        # Graine
        ttk.Label(params_frame, text="Graine (optionnel):").grid(row=0, column=4, sticky=tk.W)
        self.seed_var = tk.StringVar()
        seed_entry = ttk.Entry(params_frame, textvariable=self.seed_var, width=10)
        seed_entry.grid(row=0, column=5, padx=(5, 0))

        # Bouton de génération
        self.generate_button = ttk.Button(generation_frame, text="Générer l'image",
                                        command=self.generate_image, state="disabled")
        self.generate_button.grid(row=2, column=0, columnspan=2, pady=(10, 0))

        # Barre de progression
        self.progress_var = tk.StringVar(value="Prêt")
        self.progress_label = ttk.Label(generation_frame, textvariable=self.progress_var)
        self.progress_label.grid(row=3, column=0, columnspan=2, pady=(5, 0))

        # Section d'affichage de l'image
        image_frame = ttk.LabelFrame(main_frame, text="Image générée", padding="5")
        image_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        image_frame.columnconfigure(0, weight=1)
        image_frame.rowconfigure(0, weight=1)

        # Canvas pour l'image
        self.image_canvas = tk.Canvas(image_frame, bg="white", width=400, height=400)
        self.image_canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Scrollbars pour le canvas
        h_scrollbar = ttk.Scrollbar(image_frame, orient=tk.HORIZONTAL, command=self.image_canvas.xview)
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        v_scrollbar = ttk.Scrollbar(image_frame, orient=tk.VERTICAL, command=self.image_canvas.yview)
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        self.image_canvas.configure(xscrollcommand=h_scrollbar.set, yscrollcommand=v_scrollbar.set)

        # Section de sauvegarde
        save_frame = ttk.Frame(main_frame)
        save_frame.grid(row=3, column=0, columnspan=2, pady=(0, 10))

        self.save_button = ttk.Button(save_frame, text="Sauvegarder l'image",
                                    command=self.save_image, state="disabled")
        self.save_button.pack(side=tk.LEFT)

        ttk.Button(save_frame, text="Ouvrir dossier de sortie",
                 command=self.open_output_folder).pack(side=tk.LEFT, padx=(10, 0))

        # Configuration du redimensionnement
        main_frame.rowconfigure(2, weight=1)

    def load_model(self):
        """Charge le modèle FLUX.1 en arrière-plan"""
        def load_model_thread():
            self.load_button.config(state="disabled")
            self.status_label.config(text="Chargement en cours...", foreground="orange")
            self.progress_var.set("Chargement du modèle...")

            try:
                if self.generator.load_model():
                    self.model_loaded = True
                    self.status_label.config(text="Modèle chargé", foreground="green")
                    self.generate_button.config(state="normal")
                    self.progress_var.set("Modèle prêt à utiliser")
                else:
                    self.status_label.config(text="Erreur de chargement", foreground="red")
                    self.progress_var.set("Erreur lors du chargement")
            except Exception as e:
                self.status_label.config(text="Erreur de chargement", foreground="red")
                self.progress_var.set(f"Erreur: {str(e)}")
                messagebox.showerror("Erreur", f"Impossible de charger le modèle:\n{str(e)}")

            self.load_button.config(state="normal")

        threading.Thread(target=load_model_thread, daemon=True).start()

    def generate_image(self):
        """Génère une image en arrière-plan"""
        prompt = self.prompt_text.get("1.0", tk.END).strip()
        if not prompt:
            messagebox.showwarning("Attention", "Veuillez entrer un prompt")
            return

        def generate_thread():
            self.generate_button.config(state="disabled")
            self.progress_var.set("Génération en cours...")

            try:
                # Récupérer les paramètres
                width = int(self.width_var.get())
                height = int(self.height_var.get())
                seed = None
                if self.seed_var.get().strip():
                    try:
                        seed = int(self.seed_var.get())
                    except ValueError:
                        pass

                # Générer l'image
                image = self.generator.generate_image(
                    prompt=prompt,
                    width=width,
                    height=height,
                    seed=seed
                )

                if image:
                    self.current_image = image
                    self.display_image(image)
                    self.save_button.config(state="normal")
                    self.progress_var.set("Image générée avec succès!")
                else:
                    self.progress_var.set("Erreur lors de la génération")
                    messagebox.showerror("Erreur", "Impossible de générer l'image")

            except Exception as e:
                self.progress_var.set(f"Erreur: {str(e)}")
                messagebox.showerror("Erreur", f"Erreur lors de la génération:\n{str(e)}")

            self.generate_button.config(state="normal")

        threading.Thread(target=generate_thread, daemon=True).start()

    def display_image(self, pil_image):
        """Affiche l'image dans le canvas"""
        # Redimensionner l'image pour l'affichage si nécessaire
        display_image = pil_image.copy()
        canvas_width = self.image_canvas.winfo_width()
        canvas_height = self.image_canvas.winfo_height()

        if canvas_width > 1 and canvas_height > 1:  # Canvas initialisé
            # Calculer le ratio pour conserver les proportions
            img_width, img_height = display_image.size
            ratio = min(canvas_width / img_width, canvas_height / img_height, 1.0)

            if ratio < 1.0:
                new_width = int(img_width * ratio)
                new_height = int(img_height * ratio)
                display_image = display_image.resize((new_width, new_height), Image.Resampling.LANCZOS)

        # Convertir pour Tkinter
        self.photo = ImageTk.PhotoImage(display_image)

        # Effacer le canvas et afficher l'image
        self.image_canvas.delete("all")
        self.image_canvas.create_image(
            self.image_canvas.winfo_width() // 2,
            self.image_canvas.winfo_height() // 2,
            image=self.photo
        )

        # Ajuster la région de scroll
        self.image_canvas.configure(scrollregion=self.image_canvas.bbox("all"))

    def save_image(self):
        """Sauvegarde l'image générée"""
        if self.current_image is None:
            return

        # Dialogue de sauvegarde
        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
        )

        if filename:
            try:
                self.current_image.save(filename)
                messagebox.showinfo("Succès", f"Image sauvegardée:\n{filename}")
            except Exception as e:
                messagebox.showerror("Erreur", f"Impossible de sauvegarder:\n{str(e)}")

    def open_output_folder(self):
        """Ouvre le dossier de sortie par défaut"""
        output_dir = os.path.abspath("../output")
        os.makedirs(output_dir, exist_ok=True)

        try:
            import subprocess
            import platform

            if platform.system() == "Windows":
                subprocess.run(["explorer", output_dir])
            elif platform.system() == "Darwin":  # macOS
                subprocess.run(["open", output_dir])
            else:  # Linux
                subprocess.run(["xdg-open", output_dir])
        except Exception as e:
            messagebox.showinfo("Dossier de sortie", f"Ouvrez manuellement:\n{output_dir}")

def main():
    """Lance l'application GUI"""
    root = tk.Tk()
    app = FluxGUI(root)

    # Exemples de prompts
    example_prompts = [
        "A beautiful landscape with mountains and a lake at sunset",
        "A cyberpunk city with neon lights and flying cars",
        "A cute robot reading a book in a library",
        "A magical forest with glowing mushrooms and fairy lights",
        "A steampunk airship flying through cloudy skies"
    ]

    # Ajouter un prompt d'exemple au démarrage
    app.prompt_text.insert("1.0", example_prompts[0])

    root.mainloop()

if __name__ == "__main__":
    main()
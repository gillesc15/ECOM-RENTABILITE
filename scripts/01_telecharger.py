"""Télécharge le jeu de données depuis Kaggle et le copie dans data/.

À lancer depuis la racine du dépôt :
    python scripts/01_telecharger.py
"""
import os
import shutil

import kagglehub

DATASET = "mmumairkhattak/e-commerce-orders-dataset-2026-scra"

os.makedirs("data", exist_ok=True)
chemin = kagglehub.dataset_download(DATASET)

for nom in os.listdir(chemin):
    if nom.endswith(".csv"):
        shutil.copy(os.path.join(chemin, nom), os.path.join("data", nom))

print("Fichiers copiés dans data/ :", sorted(os.listdir("data")))

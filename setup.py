#!/usr/bin/env python3
"""Télécharge les modèles Qwen3-TTS nécessaires pour le clonage de voix"""

from huggingface_hub import snapshot_download

print("="*60)
print("Téléchargement des modèles Qwen3-TTS")
print("="*60)
print("\nCeci peut prendre quelques minutes (~3.5 Go)...")

# Tokenizer (requis)
print("\n1/2 Téléchargement du tokenizer...")
snapshot_download(
    repo_id="Qwen/Qwen3-TTS-Tokenizer-12Hz",
    local_dir="./Qwen3-TTS-Tokenizer-12Hz",
)

# Modèle Base (supporte le clonage de voix)
print("\n2/2 Téléchargement du modèle Base...")
snapshot_download(
    repo_id="Qwen/Qwen3-TTS-12Hz-1.7B-Base",
    local_dir="./Qwen3-TTS-12Hz-1.7B-Base",
)

print("\n" + "="*60)
print("✓ Téléchargement terminé!")
print("="*60)
print("\nVous pouvez maintenant utiliser: python clone.py votre_video.mp4")

#!/usr/bin/env python3
"""Clonage de voix en français avec Qwen3-TTS"""

import sys
import os
import subprocess
import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel

# Configuration par défaut
TEXTE_FRANCAIS = """
Bonjour! Ceci est ma voix clonée parlant en français.
La technologie de synthèse vocale permet de reproduire n'importe quelle voix
à partir de seulement quelques secondes d'audio.
C'est vraiment impressionnant!
""".strip()

def extraire_audio(video_path, output="audio_extrait.wav"):
    """Extrait l'audio d'une vidéo MP4"""
    print(f"\n📹 Extraction audio depuis: {video_path}")

    if not os.path.exists(video_path):
        print(f"❌ Fichier introuvable: {video_path}")
        sys.exit(1)

    cmd = ["ffmpeg", "-i", video_path, "-ar", "24000", "-ac", "1", "-vn", "-y", output]

    subprocess.run(cmd, capture_output=True, check=True)

    # Vérifier la durée
    data, sr = sf.read(output)
    duree = len(data) / sr

    print(f"✓ Audio extrait: {output} ({duree:.1f}s)")

    if duree < 3:
        print(f"⚠️  L'audio est court ({duree:.1f}s). Minimum recommandé: 3s")

    return output

def cloner_voix(audio_ref, texte, output="ma_voix_fr.wav"):
    """Clone la voix et génère de la parole en français"""
    print(f"\n🎙️  Clonage de voix...")
    print(f"📝 Texte: {texte[:80]}...")

    # Charger le modèle
    print("\n⏳ Chargement du modèle (peut prendre 30s)...")
    modele = Qwen3TTSModel.from_pretrained(
        "./Qwen3-TTS-12Hz-1.7B-Base",
        device_map="auto",
        dtype=torch.float32,
    )

    # Générer avec voix clonée
    print("🔊 Génération de la parole...")
    wavs, sr = modele.generate_voice_clone(
        text=texte,
        language="French",
        ref_audio=audio_ref,
        x_vector_only_mode=True,
        instruct="Parlez clairement et naturellement en français.",
    )

    # Sauvegarder
    sf.write(output, wavs[0], sr)
    duree = len(wavs[0]) / sr

    print(f"\n✅ Succès!")
    print(f"📂 Fichier: {output}")
    print(f"⏱️  Durée: {duree:.1f}s")
    print(f"🔊 Écouter: open {output}")

    return output

def main():
    print("="*60)
    print("🎤 Clonage de Voix en Français - Qwen3-TTS")
    print("="*60)

    # Vérifier arguments
    if len(sys.argv) < 2:
        print("\n❌ Usage: python clone.py VIDEO.mp4 [\"texte optionnel\"]")
        print("\nExemple:")
        print('  python clone.py ma_video.mp4')
        print('  python clone.py ma_video.mp4 "Bonjour le monde!"')
        sys.exit(1)

    video_path = sys.argv[1]
    texte = sys.argv[2] if len(sys.argv) > 2 else TEXTE_FRANCAIS

    # GPU ou CPU
    device = "GPU" if torch.cuda.is_available() else "CPU"
    print(f"\n💻 Dispositif: {device}")
    if device == "CPU":
        print("   (Sera plus lent qu'avec un GPU)")

    # Pipeline
    audio_ref = extraire_audio(video_path)
    fichier_sortie = cloner_voix(audio_ref, texte)

    print("\n" + "="*60)
    print("🎉 Terminé!")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrompu par l'utilisateur")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

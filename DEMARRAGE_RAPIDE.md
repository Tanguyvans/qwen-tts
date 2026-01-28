# Démarrage Rapide

> ✨ **Fonctionne sur Mac (Apple Silicon M1/M2/M3) - Pas besoin de GPU NVIDIA!**

## 🚀 Installation en 4 étapes

```bash
# 1. Cloner le repo
git clone https://github.com/tanguyvans/qwen-tts.git
cd qwen-tts

# 2. Créer environnement
python3 -m venv venv
source venv/bin/activate

# 3. Installer dépendances
pip install -r requirements.txt

# 4. Télécharger modèles (~3.5 Go)
python setup.py
```

## 🎤 Utilisation

```bash
# Cloner votre voix depuis une vidéo
python clone.py ma_video.mp4

# Ou avec texte personnalisé
python clone.py ma_video.mp4 "Votre texte ici"
```

## 📋 Prérequis

- RAM: 8 Go minimum
- Espace disque: ~5 Go
- Python 3.11+
- FFmpeg (déjà installé sur macOS)

## 📂 Fichiers générés

- `audio_extrait.wav` - Audio de votre vidéo
- `ma_voix_fr.wav` - Votre voix clonée en français

## ⚡ Performances

- CPU: ~45s pour générer 10s d'audio
- GPU: ~10s pour générer 10s d'audio

C'est tout! 🎉

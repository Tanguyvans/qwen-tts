# Clonage de Voix en Français avec Qwen3-TTS

Clonez votre voix et générez de la parole en français à partir d'une vidéo.

## Prérequis

- **RAM**: 8 Go minimum (12 Go recommandé)
- **Espace disque**: ~5 Go pour les modèles
- **Python**: 3.11+
- **FFmpeg**: Pour extraire l'audio de la vidéo

## Installation

```bash
# 1. Cloner le repository
git clone https://github.com/tanguyvans/qwen-tts.git
cd qwen-tts

# 2. Créer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Télécharger le modèle (première fois uniquement, ~3.5 Go)
python setup.py
```

## Utilisation

### 1. Préparer votre vidéo

Placez votre fichier `.mp4` dans ce dossier. Le modèle nécessite au moins 3 secondes de parole claire.

### 2. Cloner votre voix

```bash
python clone.py votre_video.mp4
```

Le script va:

- Extraire l'audio de votre vidéo
- Cloner votre voix
- Générer un fichier `ma_voix_fr.wav` en français

### 3. Texte personnalisé

```bash
python clone.py votre_video.mp4 "Votre texte en français ici"
```

Ou modifiez la variable `TEXTE_FRANCAIS` dans `clone.py`.

## Exemple

```bash
python clone.py export.MP4 "Bonjour, ceci est ma voix clonée!"
```

Résultat: `ma_voix_fr.wav` avec votre voix disant le texte en français.

## Fichiers générés

- `audio_extrait.wav` - Audio extrait de votre vidéo
- `ma_voix_fr.wav` - Votre voix clonée parlant français

## Performances

- **CPU**: 30-60 secondes pour 10 secondes d'audio
- **GPU**: 5-15 secondes pour 10 secondes d'audio

## Langues supportées

Français, Anglais, Chinois, Japonais, Coréen, Allemand, Russe, Portugais, Espagnol, Italien

## Licence

Apache 2.0

## Ressources

- [GitHub Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)
- [HuggingFace Space](https://huggingface.co/spaces/Qwen/Qwen3-TTS)

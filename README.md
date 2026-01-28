# Clonage de Voix en Français avec Qwen3-TTS

Clonez votre voix et générez de la parole en français à partir d'une vidéo.

> **✨ Testé sur Mac (Apple Silicon M1/M2/M3). Pas besoin de GPU NVIDIA.**
> Contrairement à 90% des tutos IA/TTS, ce projet fonctionne parfaitement sur Mac sans carte graphique dédiée.

## Pourquoi ce projet?

La plupart des tutoriels de synthèse vocale supposent que vous avez un GPU NVIDIA. Ce projet prouve que vous pouvez cloner votre voix et générer de la parole de qualité **directement sur votre Mac**, sans GPU externe.

**Temps réels sur Mac M1 (CPU uniquement)**:
- Génération de 3 secondes d'audio: ~45 secondes
- Génération de 10 secondes d'audio: ~60 secondes

C'est tout à fait utilisable pour des projets personnels, des prototypes ou des vidéos.

## Prérequis

- **Système**: Mac (Apple Silicon M1/M2/M3) ou Linux/Windows
- **RAM**: 8 Go minimum (12 Go recommandé)
- **Espace disque**: ~5 Go pour les modèles
- **Python**: 3.11+
- **FFmpeg**: Pour extraire l'audio de la vidéo (déjà installé sur macOS)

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

## Performances (testées sur Mac M1)

### CPU (Apple Silicon M1)

- **3 secondes d'audio**: ~45 secondes de génération
- **10 secondes d'audio**: ~60 secondes de génération

### GPU (si disponible)

- **10 secondes d'audio**: ~10-15 secondes de génération

**Verdict**: Même sur CPU Mac, c'est largement utilisable! Pas besoin de GPU NVIDIA.

## Langues supportées

Français, Anglais, Chinois, Japonais, Coréen, Allemand, Russe, Portugais, Espagnol, Italien

## Pour aller plus loin

- **Essayer en ligne**: [HuggingFace Space - Qwen3-TTS](https://huggingface.co/spaces/Qwen/Qwen3-TTS) - Testez sans rien installer
- **Documentation officielle**: [GitHub Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS)
- **Qualité vocale**: Speaker similarity score de 0.95 (quasi-humain)

## Licence

Apache 2.0 - Libre d'utilisation, modification et distribution

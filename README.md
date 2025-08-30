# 🎵 Spotify Playlist Downloader

Une solution **gratuite** et **open source** pour télécharger des playlists Spotify en MP3 de haute qualité.

## ⚠️ Avertissement Légal

Cette application est destinée à un usage **éducatif uniquement**. Elle télécharge de la musique depuis des sources publiques (YouTube) et respecte les conditions d'utilisation. L'utilisateur est responsable du respect des droits d'auteur dans sa juridiction.

## ✨ Fonctionnalités

- 🎵 **Téléchargement de playlists complètes** depuis Spotify
- 🎧 **Qualité MP3 320kbps** 
- 🔍 **Recherche automatique** sur YouTube
- 📱 **Interface simple** en ligne de commande
- 🆓 **Totalement gratuit** et open source
- 🚀 **Installation facile** avec script automatique

## 🚀 Installation Rapide

### 1. Cloner le Projet
```bash
git clone https://github.com/VOTRE_USERNAME/spotify-downloader.git
cd spotify-downloader
```

### 2. Installation Automatique
```bash
python setup.py
```

### 3. Configuration Spotify API
1. Allez sur [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/)
2. Créez une nouvelle application
3. Copiez votre `Client ID` et `Client Secret`
4. Lancez le script et entrez vos identifiants

## 📖 Utilisation

### Démarrage Simple
```bash
python main.py
```

### Options Disponibles
1. **Télécharger une playlist complète** - Entrez l'URL de votre playlist
2. **Télécharger une piste unique** - Recherche par titre/artiste
3. **Quitter** - Ferme l'application

### Exemple d'URL de Playlist
```
https://open.spotify.com/playlist/37i9dQZEVXbMDoHDwVN2tF
```

## 📁 Structure du Projet

```
spotify-downloader/
├── main.py                 # Application principale
├── spotify_extractor.py    # Extraction des données Spotify
├── youtube_downloader.py   # Téléchargement YouTube
├── setup.py               # Script d'installation
├── requirements.txt       # Dépendances Python
├── .env.example          # Exemple de configuration
├── downloads/            # Dossier des téléchargements
└── README.md            # Documentation
```

## 🔧 Configuration Avancée

### Variables d'Environnement
Créez un fichier `.env` :
```env
SPOTIFY_CLIENT_ID=votre_client_id
SPOTIFY_CLIENT_SECRET=votre_client_secret
```

### Personnalisation de la Qualité
Modifiez dans `youtube_downloader.py` :
```python
'preferredquality': '320',  # 128, 192, 256, 320
'preferredcodec': 'mp3',    # mp3, m4a, wav
```

## 🛠️ Prérequis

- **Python 3.8+**
- **FFmpeg** (installé automatiquement)
- **Connexion Internet**
- **Compte Spotify Developer** (gratuit)

## 📦 Dépendances

- `spotipy` - API Spotify
- `yt-dlp` - Téléchargement YouTube
- `requests` - Requêtes HTTP

## 🐛 Dépannage

### Erreur 404 Playlist
- Vérifiez que la playlist est **publique**
- Copiez l'URL depuis l'application Spotify

### Erreur de Téléchargement
- Vérifiez votre connexion Internet
- Certaines vidéos peuvent être restreintes géographiquement

### FFmpeg non trouvé
```bash
python setup.py  # Réinstalle FFmpeg automatiquement
```

## 🤝 Contribution

Les contributions sont les bienvenues !

1. Fork le projet
2. Créez une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit vos changements (`git commit -m 'Add some AmazingFeature'`)
4. Push sur la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

## 📄 Licence

Ce projet est sous licence MIT - voir le fichier [LICENSE](LICENSE) pour plus de détails.

## ⭐ Support

Si ce projet vous aide, n'hésitez pas à lui donner une ⭐ !

## 📞 Contact

- **Issues** : [GitHub Issues](https://github.com/VOTRE_USERNAME/spotify-downloader/issues)
- **Discussions** : [GitHub Discussions](https://github.com/VOTRE_USERNAME/spotify-downloader/discussions)

---

**⚡ Fait avec ❤️ par la communauté open source**
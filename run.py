import subprocess
import sys
import os
from pathlib import Path

def test_python_packages():
    """Teste si tous les packages Python nécessaires sont installés"""
    required_packages = ['spotipy', 'yt_dlp', 'requests', 'dotenv', 'mutagen']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    return missing_packages

def test_ffmpeg():
    """Teste si FFmpeg est accessible"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, text=True, timeout=5)
        return result.returncode == 0
    except:
        return False

def test_spotify_config():
    """Teste si la configuration Spotify est présente"""
    env_file = Path('.env')
    if not env_file.exists():
        return False
    
    with open(env_file, 'r') as f:
        content = f.read()
        return 'SPOTIFY_CLIENT_ID' in content and 'SPOTIFY_CLIENT_SECRET' in content

def main():
    """Fonction principale de test et lancement"""
    print("🚀 SPOTIFY PLAYLIST DOWNLOADER - LANCEUR 🚀")
    print("="*60)
    
    all_ok = True
    
    # 1. Test des packages Python
    print("1️⃣ Vérification des packages Python...")
    missing_packages = test_python_packages()
    if missing_packages:
        print(f"❌ Packages manquants: {', '.join(missing_packages)}")
        print("   Lancez: python install_ffmpeg.py pour installer")
        all_ok = False
    else:
        print("✅ Tous les packages Python sont installés")
    
    # 2. Test de FFmpeg
    print("\n2️⃣ Vérification de FFmpeg...")
    if test_ffmpeg():
        print("✅ FFmpeg est installé et accessible")
    else:
        print("❌ FFmpeg n'est pas accessible")
        print("   Lancez: python install_ffmpeg.py pour installer")
        
        # Vérifier s'il y a une installation locale
        local_ffmpeg = Path('ffmpeg')
        if local_ffmpeg.exists():
            print("   Ou utilisez: run_with_ffmpeg.bat")
        all_ok = False
    
    # 3. Test de la configuration Spotify
    print("\n3️⃣ Vérification de la configuration Spotify...")
    if test_spotify_config():
        print("✅ Configuration Spotify trouvée")
    else:
        print("❌ Configuration Spotify manquante")
        print("   Lancez: python setup.py pour configurer")
        all_ok = False
    
    print("\n" + "="*60)
    
    if all_ok:
        print("🎉 Tout est prêt! Lancement de l'application...")
        try:
            from main import main as run_main
            run_main()
        except KeyboardInterrupt:
            print("\n\nApplication interrompue par l'utilisateur.")
        except Exception as e:
            print(f"\nErreur lors du lancement: {e}")
    else:
        print("⚠️ Configuration incomplète détectée")
        print("\n📋 Actions recommandées:")
        
        if missing_packages:
            print("   1. Installez les packages: python install_ffmpeg.py")
        
        if not test_ffmpeg():
            print("   2. Installez FFmpeg: python install_ffmpeg.py")
        
        if not test_spotify_config():
            print("   3. Configurez Spotify: python setup.py")
        
        print("\nOu lancez le processus d'installation complet:")
        print("   python install_ffmpeg.py")
        
        # Proposer de lancer l'installation
        choice = input("\nVoulez-vous lancer l'installation maintenant? (o/n): ").lower().strip()
        if choice in ['o', 'oui', 'y', 'yes']:
            try:
                import install_ffmpeg
                install_ffmpeg.main()
            except Exception as e:
                print(f"Erreur lors de l'installation: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nLanceur interrompu par l'utilisateur.")
    except Exception as e:
        print(f"\nErreur: {e}")

import os
import sys
import subprocess
import requests
import zipfile
import shutil
from pathlib import Path

def check_ffmpeg():
    """Vérifie si FFmpeg est installé"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, text=True, timeout=10)
        return result.returncode == 0
    except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.SubprocessError):
        return False

def download_ffmpeg_windows():
    """Télécharge et installe FFmpeg pour Windows"""
    print("📦 Téléchargement de FFmpeg pour Windows...")
    
    # URL de FFmpeg pour Windows (version statique)
    ffmpeg_url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
    
    # Créer un dossier temporaire
    temp_dir = Path("temp_ffmpeg")
    temp_dir.mkdir(exist_ok=True)
    
    try:
        # Télécharger FFmpeg
        print("⬇️ Téléchargement en cours...")
        response = requests.get(ffmpeg_url, stream=True)
        response.raise_for_status()
        
        zip_path = temp_dir / "ffmpeg.zip"
        
        with open(zip_path, 'wb') as f:
            total_length = int(response.headers.get('content-length', 0))
            downloaded = 0
            
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_length > 0:
                        percent = (downloaded / total_length) * 100
                        print(f"\rTéléchargement: {percent:.1f}%", end="", flush=True)
        
        print(f"\n✅ Téléchargement terminé: {zip_path}")
        
        # Extraire l'archive
        print("📂 Extraction en cours...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(temp_dir)
        
        # Trouver le dossier FFmpeg extrait
        ffmpeg_folder = None
        for item in temp_dir.iterdir():
            if item.is_dir() and "ffmpeg" in item.name.lower():
                ffmpeg_folder = item
                break
        
        if not ffmpeg_folder:
            raise Exception("Dossier FFmpeg non trouvé après extraction")
        
        # Créer le dossier FFmpeg local
        local_ffmpeg_dir = Path("ffmpeg")
        if local_ffmpeg_dir.exists():
            shutil.rmtree(local_ffmpeg_dir)
        
        # Copier les fichiers essentiels
        shutil.copytree(ffmpeg_folder / "bin", local_ffmpeg_dir)
        
        print(f"✅ FFmpeg installé localement dans: {local_ffmpeg_dir.absolute()}")
        
        # Nettoyer les fichiers temporaires
        shutil.rmtree(temp_dir)
        
        return str(local_ffmpeg_dir.absolute())
        
    except Exception as e:
        print(f"❌ Erreur lors de l'installation de FFmpeg: {e}")
        # Nettoyer en cas d'erreur
        if temp_dir.exists():
            shutil.rmtree(temp_dir)
        return None

def add_to_path(ffmpeg_path):
    """Ajoute FFmpeg au PATH temporairement"""
    current_path = os.environ.get('PATH', '')
    if ffmpeg_path not in current_path:
        os.environ['PATH'] = f"{ffmpeg_path};{current_path}"
        print(f"✅ FFmpeg ajouté au PATH pour cette session")

def create_ffmpeg_bat():
    """Crée un fichier batch pour ajouter FFmpeg au PATH"""
    bat_content = f'''@echo off
set FFMPEG_PATH={Path("ffmpeg").absolute()}
set PATH=%FFMPEG_PATH%;%PATH%
echo FFmpeg ajouté au PATH pour cette session
python main.py
pause
'''
    
    with open("run_with_ffmpeg.bat", "w") as f:
        f.write(bat_content)
    
    print("✅ Fichier 'run_with_ffmpeg.bat' créé pour lancer l'application")

def install_ffmpeg():
    """Installation principale de FFmpeg"""
    print("🎬 INSTALLATION DE FFMPEG 🎬")
    print("="*50)
    
    # Vérifier si FFmpeg est déjà installé
    if check_ffmpeg():
        print("✅ FFmpeg est déjà installé et accessible")
        return True
    
    print("❌ FFmpeg n'est pas installé ou pas accessible")
    print("\nOptions d'installation:")
    print("1. Installation automatique (recommandé)")
    print("2. Installation manuelle (instructions)")
    print("3. Ignorer (peut causer des erreurs)")
    
    choice = input("\nChoisissez une option (1-3): ").strip()
    
    if choice == "1":
        print("\n🚀 Installation automatique de FFmpeg...")
        
        if sys.platform.startswith('win'):
            ffmpeg_path = download_ffmpeg_windows()
            if ffmpeg_path:
                add_to_path(ffmpeg_path)
                create_ffmpeg_bat()
                
                # Tester l'installation
                if check_ffmpeg():
                    print("✅ FFmpeg installé et configuré avec succès!")
                    return True
                else:
                    print("⚠️ FFmpeg installé mais pas encore accessible")
                    print("Utilisez 'run_with_ffmpeg.bat' pour lancer l'application")
                    return True
            else:
                print("❌ Échec de l'installation automatique")
                return False
        else:
            print("❌ Installation automatique non supportée sur ce système")
            return False
    
    elif choice == "2":
        print("\n📋 INSTALLATION MANUELLE DE FFMPEG")
        print("="*40)
        print("Windows:")
        print("1. Allez sur: https://ffmpeg.org/download.html")
        print("2. Téléchargez la version Windows")
        print("3. Extrayez l'archive")
        print("4. Ajoutez le dossier 'bin' au PATH système")
        print("\nOu utilisez Chocolatey:")
        print("   choco install ffmpeg")
        print("\nOu utilisez Winget:")
        print("   winget install ffmpeg")
        print("="*40)
        return False
    
    else:
        print("⚠️ Installation ignorée")
        print("Les téléchargements peuvent échouer sans FFmpeg")
        return False

def main():
    """Fonction principale"""
    try:
        success = install_ffmpeg()
        
        if success:
            print("\n🎉 Installation terminée!")
            
            # Proposer de lancer la configuration
            choice = input("\nVoulez-vous configurer l'application maintenant? (o/n): ").lower().strip()
            if choice in ['o', 'oui', 'y', 'yes']:
                print("\n" + "="*60)
                try:
                    import setup
                    setup.main()
                except Exception as e:
                    print(f"Erreur lors de la configuration: {e}")
        else:
            print("\n❌ Installation échouée")
            print("Veuillez installer FFmpeg manuellement avant de continuer")
            
    except KeyboardInterrupt:
        print("\n\nInstallation interrompue par l'utilisateur.")
    except Exception as e:
        print(f"\nErreur: {e}")

if __name__ == "__main__":
    main()

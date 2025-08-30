import os
from dotenv import load_dotenv, set_key

def setup_spotify_credentials():
    """Configure les identifiants Spotify API"""
    print("🎵 CONFIGURATION SPOTIFY API 🎵")
    print("="*50)
    print("Pour utiliser cette application, vous devez créer une application Spotify Developer.")
    print("\n📋 Étapes:")
    print("1. Allez sur: https://developer.spotify.com/dashboard/")
    print("2. Connectez-vous avec votre compte Spotify")
    print("3. Cliquez sur 'Create an App'")
    print("4. Donnez un nom à votre app (ex: 'My Playlist Downloader')")
    print("5. Copiez le 'Client ID' et 'Client Secret'")
    print("="*50)
    
    env_path = '.env'
    
    # Vérifier si le fichier .env existe et a déjà des identifiants
    if os.path.exists(env_path):
        load_dotenv(env_path)
        existing_client_id = os.getenv('SPOTIFY_CLIENT_ID')
        existing_client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
        
        if existing_client_id and existing_client_secret:
            print(f"✅ Identifiants existants trouvés:")
            print(f"   Client ID: {existing_client_id[:8]}...")
            print(f"   Client Secret: {existing_client_secret[:8]}...")
            
            choice = input("\nVoulez-vous les modifier? (o/n): ").lower().strip()
            if choice not in ['o', 'oui', 'y', 'yes']:
                print("Configuration conservée.")
                return True
    
    # Demander les nouveaux identifiants
    print("\n🔑 Entrez vos identifiants Spotify:")
    
    while True:
        client_id = input("Client ID: ").strip()
        if client_id:
            break
        print("❌ Le Client ID ne peut pas être vide")
    
    while True:
        client_secret = input("Client Secret: ").strip()
        if client_secret:
            break
        print("❌ Le Client Secret ne peut pas être vide")
    
    download_folder = input("Dossier de téléchargement (par défaut: downloads): ").strip()
    if not download_folder:
        download_folder = "downloads"
    
    # Sauvegarder dans le fichier .env
    try:
        set_key(env_path, 'SPOTIFY_CLIENT_ID', client_id)
        set_key(env_path, 'SPOTIFY_CLIENT_SECRET', client_secret)
        set_key(env_path, 'DOWNLOAD_FOLDER', download_folder)
        
        print(f"\n✅ Configuration sauvegardée dans {env_path}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la sauvegarde: {e}")
        return False

def test_spotify_connection():
    """Teste la connexion à l'API Spotify"""
    try:
        from spotify_extractor import SpotifyExtractor
        
        print("\n🔍 Test de connexion à l'API Spotify...")
        extractor = SpotifyExtractor()
        
        # Test avec la playlist fournie par l'utilisateur
        test_url = "https://open.spotify.com/playlist/5lcqJmtEDExqeiTXnry7pY?si=11707b5ddc494403"
        
        playlist_info = extractor.get_playlist_info(test_url)
        
        if playlist_info:
            print("✅ Connexion réussie!")
            print(f"   Test avec la playlist: {playlist_info['name']}")
            return True
        else:
            print("❌ Échec de la connexion")
            return False
            
    except Exception as e:
        print(f"❌ Erreur de connexion: {e}")
        print("\n💡 Vérifiez:")
        print("   - Que vos identifiants sont corrects")
        print("   - Que votre application Spotify Developer est active")
        print("   - Votre connexion internet")
        return False

def main():
    """Fonction principale de configuration"""
    print("🚀 CONFIGURATION SPOTIFY PLAYLIST DOWNLOADER 🚀\n")
    
    # 1. Configuration des identifiants
    if setup_spotify_credentials():
        print("\n" + "="*50)
        
        # 2. Test de connexion
        if test_spotify_connection():
            print("\n🎉 Configuration terminée avec succès!")
            print("\nVous pouvez maintenant lancer l'application avec:")
            print("   python main.py")
            
            # Demander si on veut lancer directement
            choice = input("\nVoulez-vous lancer l'application maintenant? (o/n): ").lower().strip()
            if choice in ['o', 'oui', 'y', 'yes']:
                print("\n" + "="*60)
                try:
                    from main import main as run_main
                    run_main()
                except KeyboardInterrupt:
                    print("\n\nApplication interrompue par l'utilisateur.")
                except Exception as e:
                    print(f"\nErreur lors du lancement: {e}")
        else:
            print("\n❌ Configuration échouée.")
            print("Veuillez vérifier vos identifiants et réessayer.")
    else:
        print("\n❌ Configuration échouée.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nConfiguration interrompue par l'utilisateur.")
    except Exception as e:
        print(f"\nErreur: {e}")

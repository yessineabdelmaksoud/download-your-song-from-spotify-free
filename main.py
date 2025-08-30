import os
import sys
from pathlib import Path
from spotify_extractor import SpotifyExtractor
from youtube_downloader import YouTubeDownloader
import json
from datetime import datetime

class PlaylistDownloader:
    def __init__(self):
        self.spotify_extractor = SpotifyExtractor()
        self.youtube_downloader = YouTubeDownloader()
        
    def save_playlist_info(self, playlist_info, tracks, filename="playlist_info.json"):
        """Sauvegarde les informations de la playlist"""
        data = {
            'playlist_info': playlist_info,
            'tracks_count': len(tracks),
            'extraction_date': datetime.now().isoformat(),
            'tracks': tracks
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"Informations sauvegardées dans: {filename}")
    
    def download_playlist(self, playlist_url, save_info=True):
        """Télécharge complètement une playlist Spotify"""
        print("🎵 SPOTIFY PLAYLIST DOWNLOADER 🎵")
        print("="*50)
        
        try:
            # 1. Extraire les informations de la playlist
            print("1️⃣ Extraction des informations de la playlist...")
            playlist_info = self.spotify_extractor.get_playlist_info(playlist_url)
            
            if not playlist_info:
                print("❌ Impossible de récupérer les informations de la playlist")
                return
            
            print(f"📋 Playlist: {playlist_info['name']}")
            print(f"👤 Propriétaire: {playlist_info['owner']}")
            print(f"🎶 Nombre de pistes: {playlist_info['total_tracks']}")
            
            # 2. Extraire toutes les pistes
            print("\n2️⃣ Extraction des pistes...")
            tracks = self.spotify_extractor.get_playlist_tracks(playlist_url)
            
            if not tracks:
                print("❌ Aucune piste trouvée dans la playlist")
                return
            
            print(f"✅ {len(tracks)} pistes extraites avec succès")
            
            # 3. Sauvegarder les informations (optionnel)
            if save_info:
                safe_name = playlist_info['name'].replace('/', '_').replace('\\', '_')
                info_filename = f"playlist_{safe_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                self.save_playlist_info(playlist_info, tracks, info_filename)
            
            # 4. Afficher les pistes
            print("\n3️⃣ Pistes à télécharger:")
            self.spotify_extractor.display_tracks(tracks[:5])  # Afficher les 5 premières
            if len(tracks) > 5:
                print(f"... et {len(tracks) - 5} autres pistes")
            
            # 5. Demander confirmation
            print(f"\n4️⃣ Prêt à télécharger {len(tracks)} pistes")
            choice = input("Continuer? (o/n): ").lower().strip()
            
            if choice not in ['o', 'oui', 'y', 'yes']:
                print("Téléchargement annulé.")
                return
            
            # 6. Télécharger toutes les pistes
            print("\n5️⃣ Début du téléchargement...")
            download_results = self.youtube_downloader.batch_download(tracks)
            
            # 7. Résumé final
            print("\n🎉 TÉLÉCHARGEMENT TERMINÉ!")
            print(f"✅ Réussis: {download_results['successful']}")
            print(f"❌ Échecs: {len(download_results['failed'])}")
            print(f"📁 Dossier: {self.youtube_downloader.download_folder}")
            
            return download_results
            
        except Exception as e:
            print(f"❌ Erreur lors du téléchargement de la playlist: {e}")
            return None
    
    def download_single_track(self, track_name, artist_name):
        """Télécharge une seule piste"""
        track_info = {
            'name': track_name,
            'artist_main': artist_name,
            'artists': [artist_name]
        }
        
        print(f"Téléchargement de: {track_name} - {artist_name}")
        result = self.youtube_downloader.download_best_match(track_info)
        return result

def main():
    """Fonction principale"""
    downloader = PlaylistDownloader()
    
    print("🎵 SPOTIFY PLAYLIST DOWNLOADER 🎵")
    print("="*50)
    print("ATTENTION: Cette application télécharge depuis YouTube")
    print("Assurez-vous de respecter les droits d'auteur")
    print("="*50)
    
    while True:
        print("\nOptions:")
        print("1. Télécharger une playlist complète")
        print("2. Télécharger une piste unique")
        print("3. Quitter")
        
        choice = input("\nChoisissez une option (1-3): ").strip()
        
        if choice == "1":
            playlist_url = input("\nEntrez l'URL de la playlist Spotify: ").strip()
            if playlist_url:
                downloader.download_playlist(playlist_url)
            else:
                print("URL invalide")
        
        elif choice == "2":
            track_name = input("Nom de la piste: ").strip()
            artist_name = input("Nom de l'artiste: ").strip()
            if track_name and artist_name:
                downloader.download_single_track(track_name, artist_name)
            else:
                print("Informations manquantes")
        
        elif choice == "3":
            print("Au revoir!")
            break
        
        else:
            print("Option invalide")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterruption par l'utilisateur. Au revoir!")
    except Exception as e:
        print(f"\nErreur fatale: {e}")
        sys.exit(1)

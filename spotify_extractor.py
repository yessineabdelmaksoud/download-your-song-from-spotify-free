import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import os
from dotenv import load_dotenv
import re

class SpotifyExtractor:
    def __init__(self):
        load_dotenv()
        self.client_id = os.getenv('SPOTIFY_CLIENT_ID')
        self.client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
        
        if not self.client_id or not self.client_secret:
            raise ValueError("Les identifiants Spotify ne sont pas configurés. Vérifiez le fichier .env")
        
        self.sp = spotipy.Spotify(client_credentials_manager=SpotifyClientCredentials(
            client_id=self.client_id,
            client_secret=self.client_secret
        ))
    
    def extract_playlist_id(self, playlist_url):
        """Extrait l'ID de la playlist depuis l'URL"""
        pattern = r'playlist/([a-zA-Z0-9]+)'
        match = re.search(pattern, playlist_url)
        if match:
            return match.group(1)
        else:
            raise ValueError("URL de playlist invalide")
    
    def get_playlist_info(self, playlist_url):
        """Récupère les informations de la playlist"""
        try:
            playlist_id = self.extract_playlist_id(playlist_url)
            playlist = self.sp.playlist(playlist_id)
            
            return {
                'name': playlist['name'],
                'description': playlist['description'],
                'total_tracks': playlist['tracks']['total'],
                'owner': playlist['owner']['display_name']
            }
        except Exception as e:
            print(f"Erreur lors de la récupération des infos de playlist: {e}")
            return None
    
    def get_playlist_tracks(self, playlist_url):
        """Extrait toutes les pistes d'une playlist Spotify"""
        try:
            playlist_id = self.extract_playlist_id(playlist_url)
            
            tracks = []
            results = self.sp.playlist_tracks(playlist_id)
            
            # Récupérer toutes les pistes (pagination)
            while results:
                for item in results['items']:
                    if item['track'] and item['track']['type'] == 'track':
                        track = item['track']
                        
                        # Extraire les artistes
                        artists = [artist['name'] for artist in track['artists']]
                        
                        track_info = {
                            'name': track['name'],
                            'artists': artists,
                            'artist_main': artists[0] if artists else 'Unknown',
                            'album': track['album']['name'],
                            'duration_ms': track['duration_ms'],
                            'popularity': track['popularity'],
                            'explicit': track['explicit'],
                            'external_urls': track['external_urls'],
                            'preview_url': track['preview_url']
                        }
                        
                        tracks.append(track_info)
                
                # Vérifier s'il y a plus de résultats
                if results['next']:
                    results = self.sp.next(results)
                else:
                    break
            
            return tracks
            
        except Exception as e:
            print(f"Erreur lors de l'extraction des pistes: {e}")
            return []
    
    def format_search_query(self, track):
        """Formate une requête de recherche pour YouTube"""
        artists_str = " ".join(track['artists'])
        query = f"{track['name']} {artists_str}"
        
        # Nettoyer la requête
        query = re.sub(r'[^\w\s]', '', query)
        query = re.sub(r'\s+', ' ', query).strip()
        
        return query
    
    def display_tracks(self, tracks):
        """Affiche la liste des pistes"""
        print(f"\n{'='*60}")
        print(f"PISTES TROUVÉES ({len(tracks)} morceaux)")
        print(f"{'='*60}")
        
        for i, track in enumerate(tracks, 1):
            duration_ms = int(track['duration_ms']) if track['duration_ms'] else 0
            duration_min = duration_ms // 60000
            duration_sec = (duration_ms % 60000) // 1000
            
            print(f"{i:3d}. {track['name']}")
            print(f"     Artiste(s): {', '.join(track['artists'])}")
            print(f"     Album: {track['album']}")
            print(f"     Durée: {duration_min}:{duration_sec:02d}")
            print(f"     Popularité: {track['popularity']}/100")
            print()

if __name__ == "__main__":
    # Test de la classe
    try:
        extractor = SpotifyExtractor()
        
        # URL d'exemple
        test_url = "https://open.spotify.com/playlist/5lcqJmtEDExqeiTXnry7pY?si=11707b5ddc494403"
        
        print("Extraction des informations de la playlist...")
        playlist_info = extractor.get_playlist_info(test_url)
        
        if playlist_info:
            print(f"Nom: {playlist_info['name']}")
            print(f"Propriétaire: {playlist_info['owner']}")
            print(f"Nombre total de pistes: {playlist_info['total_tracks']}")
        
        print("Extraction des pistes...")
        tracks = extractor.get_playlist_tracks(test_url)
        
        if tracks:
            extractor.display_tracks(tracks)
        else:
            print("Aucune piste trouvée.")
            
    except Exception as e:
        print(f"Erreur: {e}")
        print("Assurez-vous d'avoir configuré vos identifiants Spotify dans le fichier .env")

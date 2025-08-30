import yt_dlp
import os
import glob
from pathlib import Path
import re
import json
from dotenv import load_dotenv

class YouTubeDownloader:
    def __init__(self):
        load_dotenv()
        self.download_folder = os.getenv('DOWNLOAD_FOLDER', 'downloads')
        
        # Créer le dossier de téléchargement s'il n'existe pas
        Path(self.download_folder).mkdir(exist_ok=True)
        
        # Configuration yt-dlp pour la meilleure qualité audio
        self.ydl_opts = {
            'format': 'bestaudio[ext=m4a]/bestaudio[ext=mp3]/bestaudio/best[height<=720]',
            'outtmpl': f'{self.download_folder}/%(title)s.%(ext)s',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '320',
            }],
            'extractaudio': True,
            'audioformat': 'mp3',
            'noplaylist': True,
            'ignoreerrors': True,
            'quiet': False,
            'no_warnings': False,
            'cookiefile': None,
            'extractor_args': {
                'youtube': {
                    'skip': ['dash', 'hls'],
                    'player_client': ['android', 'web']
                }
            }
        }
    
    def sanitize_filename(self, filename):
        """Nettoie le nom de fichier pour éviter les caractères problématiques"""
        # Remplacer les caractères problématiques
        filename = re.sub(r'[<>:"/\\|?*]', '', filename)
        filename = re.sub(r'\s+', ' ', filename).strip()
        return filename
    
    def search_youtube(self, query, max_results=5):
        """Recherche des vidéos sur YouTube"""
        search_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': True,
        }
        
        try:
            with yt_dlp.YoutubeDL(search_opts) as ydl:
                # Recherche sur YouTube
                search_url = f"ytsearch{max_results}:{query}"
                search_results = ydl.extract_info(search_url, download=False)
                
                if search_results and 'entries' in search_results:
                    results = []
                    for entry in search_results['entries']:
                        if entry:
                            results.append({
                                'id': entry.get('id'),
                                'title': entry.get('title'),
                                'url': f"https://www.youtube.com/watch?v={entry.get('id')}",
                                'duration': entry.get('duration'),
                                'uploader': entry.get('uploader', 'Unknown')
                            })
                    return results
                
        except Exception as e:
            print(f"Erreur lors de la recherche YouTube pour '{query}': {e}")
        
        return []
    
    def download_audio(self, url, custom_filename=None):
        """Télécharge l'audio depuis une URL YouTube"""
        try:
            opts = self.ydl_opts.copy()
            
            if custom_filename:
                safe_filename = self.sanitize_filename(custom_filename)
                opts['outtmpl'] = f'{self.download_folder}/{safe_filename}.%(ext)s'
            
            with yt_dlp.YoutubeDL(opts) as ydl:
                # Obtenir les infos de la vidéo
                info = ydl.extract_info(url, download=False)
                title = info.get('title', 'Unknown')
                duration = info.get('duration', 0)
                
                # Vérifier si des formats audio sont disponibles
                available_formats = info.get('formats', [])
                audio_formats = [f for f in available_formats if f.get('acodec') and f.get('acodec') != 'none']
                
                if not audio_formats:
                    # Essayer une approche alternative
                    print(f"⚠️ Aucun format audio direct trouvé, tentative d'extraction...")
                    opts_fallback = opts.copy()
                    opts_fallback['format'] = 'worst[height<=480]/worst'
                    
                    with yt_dlp.YoutubeDL(opts_fallback) as ydl_fallback:
                        ydl_fallback.download([url])
                else:
                    print(f"Téléchargement: {title}")
                    if duration:
                        duration_int = int(duration)
                        print(f"Durée: {duration_int//60}:{duration_int%60:02d}")
                    else:
                        print("Durée: N/A")
                    
                    # Télécharger
                    ydl.download([url])
                
                # Vérifier si le fichier MP3 a été créé
                expected_mp3 = f"{self.download_folder}/{self.sanitize_filename(custom_filename or title)}.mp3"
                
                if os.path.exists(expected_mp3):
                    return {
                        'success': True,
                        'title': title,
                        'duration': duration,
                        'filename': custom_filename or title,
                        'filepath': expected_mp3
                    }
                else:
                    # Chercher d'autres fichiers créés
                    import glob
                    pattern = f"{self.download_folder}/{self.sanitize_filename(custom_filename or title)}.*"
                    files = glob.glob(pattern)
                    
                    if files:
                        return {
                            'success': True,
                            'title': title,
                            'duration': duration,
                            'filename': custom_filename or title,
                            'filepath': files[0],
                            'warning': f'Fichier créé avec extension différente: {os.path.splitext(files[0])[1]}'
                        }
                    else:
                        return {
                            'success': False,
                            'error': 'Fichier non créé après téléchargement',
                            'url': url
                        }
                
        except Exception as e:
            print(f"❌ Erreur lors du téléchargement de {url}: {e}")
            return {
                'success': False,
                'error': str(e),
                'url': url
            }
    
    def download_best_match(self, track_info, max_search_results=3):
        """Trouve et télécharge la meilleure correspondance pour une piste"""
        try:
            # Créer la requête de recherche
            query = f"{track_info['name']} {track_info['artist_main']}"
            
            print(f"\n🔍 Recherche: {query}")
            
            # Rechercher sur YouTube
            search_results = self.search_youtube(query, max_search_results)
            
            if not search_results:
                print(f"❌ Aucun résultat trouvé pour: {query}")
                return {
                    'success': False,
                    'error': 'Aucun résultat trouvé',
                    'query': query
                }
            
            # Afficher les résultats
            print(f"Trouvé {len(search_results)} résultat(s):")
            for i, result in enumerate(search_results, 1):
                if result['duration']:
                    duration_int = int(result['duration'])
                    duration_str = f"{duration_int//60}:{duration_int%60:02d}"
                else:
                    duration_str = "N/A"
                print(f"  {i}. {result['title']} ({duration_str})")
            
            # Prendre le premier résultat (généralement le plus pertinent)
            best_match = search_results[0]
            
            # Créer un nom de fichier personnalisé
            custom_filename = f"{track_info['artist_main']} - {track_info['name']}"
            
            print(f"📥 Téléchargement du meilleur résultat: {best_match['title']}")
            
            # Télécharger
            result = self.download_audio(best_match['url'], custom_filename)
            
            if result['success']:
                print(f"✅ Téléchargé avec succès: {result['filename']}")
            else:
                print(f"❌ Échec du téléchargement: {result['error']}")
            
            return result
            
        except Exception as e:
            error_msg = f"Erreur lors du téléchargement: {str(e)}"
            print(f"❌ {error_msg}")
            return {
                'success': False,
                'error': error_msg,
                'track': track_info
            }
    
    def batch_download(self, tracks_list, start_index=0):
        """Télécharge une liste de pistes"""
        total_tracks = len(tracks_list)
        successful_downloads = 0
        failed_downloads = []
        
        print(f"\n{'='*60}")
        print(f"DÉBUT DU TÉLÉCHARGEMENT - {total_tracks} pistes")
        print(f"{'='*60}")
        
        for i, track in enumerate(tracks_list[start_index:], start_index + 1):
            print(f"\n[{i}/{total_tracks}] Processing: {track['name']} - {track['artist_main']}")
            
            result = self.download_best_match(track)
            
            if result and result['success']:
                successful_downloads += 1
            else:
                failed_downloads.append({
                    'track': track,
                    'error': result['error'] if result else 'No results found'
                })
        
        # Résumé
        print(f"\n{'='*60}")
        print(f"RÉSUMÉ DU TÉLÉCHARGEMENT")
        print(f"{'='*60}")
        print(f"✅ Réussis: {successful_downloads}/{total_tracks}")
        print(f"❌ Échecs: {len(failed_downloads)}/{total_tracks}")
        
        if failed_downloads:
            print(f"\nPistes échouées:")
            for item in failed_downloads:
                print(f"  - {item['track']['name']} - {item['track']['artist_main']}")
                print(f"    Erreur: {item['error']}")
        
        return {
            'successful': successful_downloads,
            'failed': failed_downloads,
            'total': total_tracks
        }

if __name__ == "__main__":
    # Test de la classe
    downloader = YouTubeDownloader()
    
    # Test avec une recherche simple
    test_query = "Imagine Dragons Believer"
    print(f"Test de recherche: {test_query}")
    
    results = downloader.search_youtube(test_query, 3)
    for i, result in enumerate(results, 1):
        print(f"{i}. {result['title']} - {result['url']}")
    
    # Test de téléchargement (commenté pour éviter le téléchargement automatique)
    # if results:
    #     downloader.download_audio(results[0]['url'], "Test Download")

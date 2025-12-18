import spotipy
import time
from spotipy.oauth2 import SpotifyOAuth
import os
import google_auth_oauthlib.flow
import googleapiclient.discovery

# USER SETTINGS (Fill these in)
SPOTIFY_CLIENT_ID = 'YOUR_SPOTIFY_ID_HERE'       
SPOTIFY_CLIENT_SECRET = 'YOUR_SPOTIFY_SECRET_HERE'   

# Youtube Settings
CLIENT_SECRETS_FILE = "client_secret.json"
SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]

def extract_id(link):
    try:
        if "playlist/" in link:
            return link.split("playlist/")[1].split("?")[0]
        return link
    except:
        return None

def connect_spotify(playlist_id):
    print("--- Connecting to Spotify... ---")
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=SPOTIFY_CLIENT_ID,
                                                   client_secret=SPOTIFY_CLIENT_SECRET,
                                                   redirect_uri="http://127.0.0.1:8888/callback",
                                                   scope="user-library-read"))
    playlist = sp.playlist(playlist_id)
    tracks = sp.playlist_tracks(playlist_id)
    all_tracks = tracks['items']
    while tracks['next']:
        tracks = sp.next(tracks)
        all_tracks.extend(tracks['items'])
    
    songs = []
    for item in all_tracks:
        try:
            track = item['track']
            songs.append(f"{track['artists'][0]['name']} - {track['name']}")
        except: continue
    return songs, playlist['name']

def connect_youtube():
    print("--- Connecting to YouTube... ---")
    if not os.path.exists(CLIENT_SECRETS_FILE):
        print("ERROR: client_secret.json not found! Please read the README.")
        return None
    flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(CLIENT_SECRETS_FILE, SCOPES)
    creds = flow.run_local_server(port=0)
    return googleapiclient.discovery.build("youtube", "v3", credentials=creds)

if __name__ == "__main__":
    link = input("Paste Spotify Playlist Link: ")
    pid = extract_id(link)
    songs, name = connect_spotify(pid)
    youtube = connect_youtube()
    
    if youtube and songs:
        pl_response = youtube.playlists().insert(part="snippet,status", body={"snippet":{"title":name},"status":{"privacyStatus":"private"}}).execute()
        pl_id = pl_response['id']
        print(f"Transferring {len(songs)} songs...")
        
        for song in songs:
            vid = youtube.search().list(part="snippet", q=song, type="video", maxResults=1).execute()
            if vid['items']:
                vid_id = vid['items'][0]['id']['videoId']
                youtube.playlistItems().insert(part="snippet", body={"snippet":{"playlistId":pl_id,"resourceId":{"kind":"youtube#video","videoId":vid_id}}}).execute()
                print(f"Added: {song}")
                time.sleep(2)
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

# Load Spotify API credentials
load_dotenv()

# Define Spotify permissions
scope = "user-read-playback-state user-modify-playback-state user-read-currently-playing"

# Connect to Spotify
sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(scope=scope)
)

# Test the connection
user = sp.current_user()

print("Successfully connected to Spotify!")
print("Logged in as:", user["display_name"])

# Retrieve currently playing song
def get_current_song():
    playback = sp.current_user_playing_track()

    if playback and playback["item"] and playback["currently_playing_type"] == "track":
        song = playback["item"]["name"]
        artist = playback["item"]["artists"][0]["name"]

        print("Song:", song)
        print("Artist:", artist)
    else:
        print("No song currently playing")


get_current_song()

#  playback controls
def play_music():
    devices = sp.devices()["devices"]

    if devices:
        sp.start_playback(device_id=devices[0]["id"])
        print("Music resumed")
    else:
        print("No Spotify device found")

def pause_music():
    sp.pause_playback()
    print("Music paused")


# Test playback controls
command = input("Enter play or pause: ").lower()

if command == "play":
    play_music()
elif command == "pause":
    pause_music()
else:
    print("Invalid command")
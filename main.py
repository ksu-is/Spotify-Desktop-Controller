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
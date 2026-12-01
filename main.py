import spotipy
import tkinter as tk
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

def next_song():
    sp.next_track()
    print("Skipped to next song")


def previous_song():
    sp.previous_track()
    print("Returned to previous song")
# # Test playback controls
# while True:
#     command = input("Enter play, pause, next, previous or exit: ").lower()

#     if command == "play":
#         play_music()
#     elif command == "pause":
#         pause_music()
#     elif command == "next":
#         next_song()
#     elif command == "previous":
#         previous_song()
#     elif command == "exit":
#         break
#     else:
#         print("Invalid command")
# Graphical user interface
root = tk.Tk()
root.title("Spotify Desktop Controller")
root.geometry("400x400")
# Display current song information
song_label = tk.Label(root, text="Song", font=("Menlo", 16))
song_label.pack(pady=15)

artist_label = tk.Label(root, text="Artist", font=("Menlo", 12))
artist_label.pack(pady=5)

def update_song():
    playback = sp.current_user_playing_track()

    if playback and playback["item"] and playback["currently_playing_type"] == "track":
        song_label.config(text=playback["item"]["name"])
        artist_label.config(text=playback["item"]["artists"][0]["name"])
    else:
        song_label.config(text="No song playing")
        artist_label.config(text="")
    root.after(2000, update_song)
update_song()
# Playback buttons
tk.Button(root, text="Play", command=play_music).pack(pady=5)
tk.Button(root, text="Pause", command=pause_music).pack(pady=5)
tk.Button(root, text="Next", command=next_song).pack(pady=5)
tk.Button(root, text="Previous", command=previous_song).pack(pady=5)
root.mainloop()
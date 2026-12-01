
# Spotify Desktop Controller - Project Roadmap

## Sprint 1
- [x] Select project idea
- [x] Create GitHub repository
- [x] Update README.md
- [x] Research existing Python code
- [x] Install and test Spotipy
- [x] Document testing results

## Research and Testing
I looked through the Spotipy repository and reviewed client.py to understand how it interacts with Spotify's API.

I cloned the repository and installed it using:
`python3 -m pip install -e .`

I tested importing Spotipy and creating a Spotify client in Python. The test ran successfully without any errors. Playback has not been tested yet.

Source: https://github.com/spotipy-dev/spotipy

## Sprint 2 - Planned Tasks

Assigned to: shaf1703 (Shafir Hossain)

- [x] Continue researching Spotipy and its functions
- [x] Set up and test Spotify API authentication
- [x] Begin working on playback controls
- [x] Explore options for the user interface
- [x] Document progress and any issues


## Sprint 2 - Progress

I was able to connect to Spotify's API and get the playback
functions working. I also used Tkinter to create a basic UI
that displays the song and artist. I ran into an issue with
Spotify not detecting an active device, which I fixed by
retrieving the available devices.

import os
import requests


def add_song(youtube_url: str) -> dict:
    
    # set the url to the url used in predict_song.py
    url = "http://localhost:5003/add_song"
    url = "http://localhost:5003/add"

    # Initialize the package to send to the flask endpoint
    files = {'youtube_url': (None, youtube_url, 'text/plain')}
    response = requests.post(url, files=files)
    
    if response.status_code == 200:
        result = response.json()
        return result['status']
    else:
        print(f"Failed to get prediction: {response.status_code}")
        return None



youtube_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# print metadata from the prediction
print(add_song(youtube_url))

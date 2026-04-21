import requests
from pprint import pprint


url = "https://api.themoviedb.org/3/movie/top_rated?language=ru-RU&page=1"

headers = {
    "accept": "application/json",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJlYTFhOTRjZTdlZDBkYWUwOWI5YzUzYTllYzQ0YjI0MSIsIm5iZiI6MTc3NjYyMzM0Ny44MzUsInN1YiI6IjY5ZTUxZWYzNzMzNzFlNzUxZjg0ZjI2MiIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.ZBpJnzhLOCDxZ4IY6RMEEGkO0cdwIebQloehtjKFiNc"
}

response = requests.get(url, headers=headers)

pprint(response.json()['results'][0])
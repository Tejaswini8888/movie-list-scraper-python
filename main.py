import requests
from bs4 import BeautifulSoup

URL = "https://www.themoviedb.org/movie/top-rated"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# TMDB stores movie titles in <h2> tags inside "title" classes
movie_tags = soup.select("h2 a")

movie_titles = [tag.getText().strip() for tag in movie_tags]

with open("movies.txt", "w", encoding="utf-8") as file:
    for movie in movie_titles:
        file.write(movie + "\n")

print("🎉 TMDB Movies saved successfully!")

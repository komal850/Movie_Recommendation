# Movies database
movies = [
    {"title": "Inception", "genre": "Sci-Fi", "year": 2010, "rating": 8.8},
    {"title": "Interstellar", "genre": "Sci-Fi", "year": 2014, "rating": 8.6},
    {"title": "The Dark Knight", "genre": "Action", "year": 2008, "rating": 9.0},
    {"title": "Joker", "genre": "Drama", "year": 2019, "rating": 8.4},
    {"title": "Parasite", "genre": "Thriller", "year": 2019, "rating": 8.6},
    {"title": "Avengers: Endgame", "genre": "Action", "year": 2019, "rating": 8.4},
    {"title": "The Shawshank Redemption", "genre": "Drama", "year": 1994, "rating": 9.3},
    {"title": "The Godfather", "genre": "Crime", "year": 1972, "rating": 9.2},
    {"title": "The Conjuring", "genre": "Horror", "year": 2013, "rating": 7.5},
    {"title": "Toy Story 4", "genre": "Animation", "year": 2019, "rating": 7.8},
    {"title": "Dune", "genre": "Sci-Fi", "year": 2021, "rating": 8.1},
    {"title": "Dune: Part Two", "genre": "Sci-Fi", "year": 2024, "rating": 8.8},
    {"title": "Tenet", "genre": "Sci-Fi", "year": 2020, "rating": 7.4},
    {"title": "Avatar", "genre": "Sci-Fi", "year": 2009, "rating": 7.8},
    {"title": "Avatar: The Way of Water", "genre": "Sci-Fi", "year": 2022, "rating": 7.6},

    {"title": "John Wick", "genre": "Action", "year": 2014, "rating": 7.4},
    {"title": "John Wick: Chapter 2", "genre": "Action", "year": 2017, "rating": 7.5},
    {"title": "John Wick: Chapter 3", "genre": "Action", "year": 2019, "rating": 7.4},
    {"title": "Mad Max: Fury Road", "genre": "Action", "year": 2015, "rating": 8.1},
    {"title": "Gladiator", "genre": "Action", "year": 2000, "rating": 8.5},

    {"title": "Titanic", "genre": "Drama", "year": 1997, "rating": 7.9},
    {"title": "Forrest Gump", "genre": "Drama", "year": 1994, "rating": 8.8},
    {"title": "La La Land", "genre": "Drama", "year": 2016, "rating": 8.0},
    {"title": "The Pursuit of Happyness", "genre": "Drama", "year": 2006, "rating": 8.0},
    {"title": "The Green Mile", "genre": "Drama", "year": 1999, "rating": 8.6},

    {"title": "Se7en", "genre": "Thriller", "year": 1995, "rating": 8.6},
    {"title": "Shutter Island", "genre": "Thriller", "year": 2010, "rating": 8.2},
    {"title": "Gone Girl", "genre": "Thriller", "year": 2014, "rating": 8.1},
    {"title": "Prisoners", "genre": "Thriller", "year": 2013, "rating": 8.1},
    {"title": "The Silence of the Lambs", "genre": "Thriller", "year": 1991, "rating": 8.6},

    {"title": "IT", "genre": "Horror", "year": 2017, "rating": 7.3},
    {"title": "IT Chapter Two", "genre": "Horror", "year": 2019, "rating": 6.5},
    {"title": "A Quiet Place", "genre": "Horror", "year": 2018, "rating": 7.5},
    {"title": "Hereditary", "genre": "Horror", "year": 2018, "rating": 7.3},
    {"title": "Annabelle", "genre": "Horror", "year": 2014, "rating": 5.4},

    {"title": "Inside Out", "genre": "Animation", "year": 2015, "rating": 8.1},
    {"title": "Frozen", "genre": "Animation", "year": 2013, "rating": 7.4},
    {"title": "Coco", "genre": "Animation", "year": 2017, "rating": 8.4},
    {"title": "Zootopia", "genre": "Animation", "year": 2016, "rating": 8.0},
    {"title": "Moana", "genre": "Animation", "year": 2016, "rating": 7.6}
]

# Filter by genre
def filter_genre(movies, genre):
    result = []
    for movie in movies:
        if movie["genre"].strip().lower() == genre.strip().lower():
            result.append(movie)
    return result

# Filter by year
def filter_year(movies, year):
    result = []
    for movie in movies:
        if movie["year"] == year:
            result.append(movie)
    return result

# Filter by rating (FIXED)
def filter_rating(movies, min_rating):
    result = []
    for movie in movies:
        if movie["rating"] >= min_rating:
            result.append(movie)
    return result

# Recommendation function
def recommend_movies(movies, genre=None, year=None, min_rating=None):
    filtered = movies

    if genre:
        filtered = filter_genre(filtered, genre)

    if year:
        filtered = filter_year(filtered, year)

    if min_rating:
        filtered = filter_rating(filtered, min_rating)

    return filtered

# User Input
print("🎬 Movie Recommendation System 🎥")

genre_input = input("Enter genre (or press Enter to skip): ")
if genre_input == "":
    genre_input = None

year_input = input("Enter year (or press Enter to skip): ")
if year_input == "":
    year_input = None
else:
    year_input = int(year_input)

rating_input = input("Enter minimum rating (or press Enter to skip): ")
if rating_input == "":
    rating_input = None
else:
    rating_input = float(rating_input)

# Get recommendations
recommended = recommend_movies(movies, genre_input, year_input, rating_input)

# Display Output
if recommended:
    print("\n📌 Recommended Movies:")
    for movie in recommended:
        print(f"- {movie['title']} ({movie['year']}) | {movie['genre']} | Rating: {movie['rating']}")
else:
    print("\n❌ No movies match your criteria.")
